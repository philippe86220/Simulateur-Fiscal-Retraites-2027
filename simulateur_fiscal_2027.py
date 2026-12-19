#!/usr/bin/env python3
"""Comparaison de l'impôt français sur les pensions de retraite.
Version provisoire du 19 décembre 2026 — auteur : ChatGPT.
Les montants saisis et les résultats restent sur l'ordinateur.
"""
from dataclasses import dataclass
from decimal import Decimal as D, ROUND_HALF_UP, InvalidOperation
import argparse
import unittest

ZERO = D(0)
TAUX = tuple(map(D, ("0", "0.11", "0.30", "0.41", "0.45")))
SEUIL_RECOUVREMENT = D(61)
VERSION = "0.9.2 — 19/12/2026 — PROVISOIRE"


def arrondi(x):
    """Arrondi à l'euro le plus proche."""
    return D(x).quantize(D("1"), rounding=ROUND_HALF_UP)


def indexer(x):
    # Indexation de 2,2 % annoncée. Montants dérivés à confirmer
    # sur la documentation fiscale 2027, notamment les arrondis.
    return int(arrondi(D(x) * D("1.022")))


@dataclass(frozen=True)
class Regles:
    seuils: tuple
    decote_seul: int
    decote_couple: int
    plafond_demi_part: int
    plafond_pensions: int
    minimum_pension: int
    seuil_age_1: int
    seuil_age_2: int
    abattement_age_1: int
    abattement_age_2: int


# Impôt 2026 (revenus 2025) : documentation DGFiP.
REGLES_2026 = Regles((11600, 29579, 84577, 181917),
                     897, 1483, 1807, 4439, 454,
                     17670, 28430, 2822, 1411)

# Projet de loi de finances 2027, lecture définitive, articles 2 et 3.
# Pour isoler la réforme, le scénario sans baisse de plafond conserve
# le plafond antérieur indexé à titre d'hypothèse.
REGLES_2027_SANS_BAISSE = Regles(
    (11855, 30230, 86438, 185919), 915, 1513, 1847,
    indexer(4439), indexer(454), indexer(17670), indexer(28430),
    indexer(2822), indexer(1411))

# Le plafond de 1000 € est celui prévu par le texte.
# Le minimum individuel reste soumis à confirmation des montants 2027.
from dataclasses import replace
REGLES_2027_PROJET = replace(REGLES_2027_SANS_BAISSE, plafond_pensions=1000)

# Hypothèse prudente pour les foyers protégés : application des
# montants 2025 de l'article 158 (4439 € / 454 €).
# La portée de l'indexation de cette exception sera à confirmer.
REGLES_2027_PROTEGE = replace(REGLES_2027_SANS_BAISSE,
                              plafond_pensions=4439, minimum_pension=454)


@dataclass(frozen=True)
class Foyer:
    pensions: tuple
    couple: bool
    parts: D
    personnes_age_invalidite: int
    autres: D = ZERO
    charges: D = ZERO
    reductions: D = ZERO
    credits: D = ZERO


@dataclass(frozen=True)
class Resultat:
    abattement_pensions: D
    revenu_global: D
    abattement_age: D
    revenu_imposable: D
    impot_brut: D
    decote: D
    impot_avant_credits: D
    impot_net: D


def abattement_pensions(pensions, regles):
    """10 %, minimum par titulaire, puis plafond commun au foyer."""
    total = sum((min(p, max(D(regles.minimum_pension), p * D("0.10")))
                 for p in pensions), ZERO)
    return arrondi(min(D(regles.plafond_pensions), total))


def detail_tranches(revenu, parts, regles):
    """Quotient, fractions par tranche et impôts par part, sans arrondi."""
    quotient = max(ZERO, revenu) / parts
    bas, lignes = ZERO, []
    for haut, taux in zip((*regles.seuils, None), TAUX):
        borne = quotient if haut is None else min(quotient, D(haut))
        fraction = max(ZERO, borne - bas)
        lignes.append((bas, haut, taux, fraction, fraction * taux))
        if haut is not None:
            bas = D(haut)
    return quotient, lignes


def impot_progressif(revenu, parts, regles):
    """Application marginale du barème sur le quotient familial."""
    _, lignes = detail_tranches(revenu, parts, regles)
    return sum((ligne[4] for ligne in lignes), ZERO) * parts


def taux_marginal(lignes):
    """Taux de la dernière tranche effectivement atteinte par le quotient."""
    return max((taux for _, _, taux, fraction, _ in lignes if fraction > 0),
               default=ZERO)


def calcul(foyer, regles):
    """Calcul simplifié : pensions ordinaires, France métropolitaine."""
    ab = abattement_pensions(foyer.pensions, regles)
    global_net = arrondi(max(ZERO, sum(foyer.pensions) - ab
                             + foyer.autres - foyer.charges))
    # Article 157 bis : recalcul de l'abattement dans chaque scénario.
    if global_net <= regles.seuil_age_1:
        age = D(regles.abattement_age_1) * foyer.personnes_age_invalidite
    elif global_net <= regles.seuil_age_2:
        age = D(regles.abattement_age_2) * foyer.personnes_age_invalidite
    else:
        age = ZERO
    age = min(age, global_net)
    revenu = global_net - age

    # Plafonnement du quotient familial ordinaire uniquement.
    base = D(2 if foyer.couple else 1)
    avantage = (foyer.parts - base) * 2 * regles.plafond_demi_part
    brut = arrondi(max(impot_progressif(revenu, foyer.parts, regles),
                       impot_progressif(revenu, base, regles) - avantage))
    constante = regles.decote_couple if foyer.couple else regles.decote_seul
    decote = min(brut, arrondi(max(ZERO, D(constante) - brut * D("0.4525"))))
    apres_reductions = max(ZERO, brut - decote - foyer.reductions)
    # Seuil de 61 € avant crédits, article 1657, 1 bis.
    avant_credits = ZERO if apres_reductions < SEUIL_RECOUVREMENT else apres_reductions
    net = arrondi(avant_credits - foyer.credits)
    return Resultat(ab, global_net, age, revenu, brut, decote, avant_credits, net)


def saisir_montant(question, defaut=None, minimum=ZERO, maximum=None):
    """Accepte la virgule décimale et les espaces de groupement."""
    while True:
        invite = question + (f" [{defaut}]" if defaut is not None else "") + " : "
        texte = input(invite).strip().replace(" ", "").replace("\u202f", "").replace("\xa0", "").replace(",", ".")
        if not texte and defaut is not None:
            texte = str(defaut)
        try:
            v = D(texte)
            if (v.is_finite() and v >= minimum
                    and (maximum is None or v <= maximum)
                    and v <= D(1000000000)):
                return v
        except (InvalidOperation, ValueError):
            pass
        print("Montant invalide. Saisissez une valeur numérique dans les limites indiquées.")


def choix(question, options):
    while True:
        reponse = input(question + " (" + "/".join(options) + ") : ").strip().lower()
        if reponse in options:
            return reponse
        print("Réponse non reconnue.")


def euros(montant, signe=False, centimes=False):
    fmt = ("+" if signe else "") + (",.2f" if centimes else ",.0f")
    return format(montant, fmt).replace(",", " ").replace(".", ",") + " €"


def afficher_detail_impot(foyer, resultat, regles, nom):
    quotient, lignes = detail_tranches(resultat.revenu_imposable, foyer.parts, regles)
    print(f"\n--- {nom} ---")
    print("Revenu net imposable du foyer :", euros(resultat.revenu_imposable))
    print("Nombre de parts :", foyer.parts)
    print("Quotient familial (revenu par part) :", euros(quotient, centimes=True))
    tmi = taux_marginal(lignes)
    print(f"Tranche marginale du barème sur ce quotient : {int(tmi * 100)} %")
    print("Tranche par part".ljust(33) + "Taux".rjust(6)
          + "Fraction / part".rjust(19) + "Impôt / part".rjust(17)
          + "Impôt foyer".rjust(17))
    print("-" * 92)
    for bas, haut, taux, fraction, taxe in lignes:
        intervalle = (f"Au-delà de {euros(bas)}" if haut is None
                      else (f"Jusqu'à {euros(D(haut))}" if bas == 0
                            else f"> {euros(bas)} à {euros(D(haut))}"))
        print(intervalle.ljust(33) + f"{int(taux * 100)} %".rjust(6)
              + euros(fraction, centimes=True).rjust(19)
              + euros(taxe, centimes=True).rjust(17)
              + euros(taxe * foyer.parts, centimes=True).rjust(17))

    total_part = sum((ligne[4] for ligne in lignes), ZERO)
    brut_non_plafonne = arrondi(total_part * foyer.parts)
    correction_qf = resultat.impot_brut - brut_non_plafonne
    apres_decote = resultat.impot_brut - resultat.decote
    reduction_utilisee = min(foyer.reductions, apres_decote)
    apres_reduction = apres_decote - reduction_utilisee
    correction_seuil = apres_reduction - resultat.impot_avant_credits
    print("Impôt par part (avant arrondi) :", euros(total_part, centimes=True))
    print(f"Impôt du foyer après multiplication par {foyer.parts} part(s), arrondi :",
          euros(brut_non_plafonne))
    print("Correction du plafonnement du quotient familial :", euros(correction_qf, True))
    print("Impôt brut après plafonnement :", euros(resultat.impot_brut))
    print("Décote :", euros(-resultat.decote, True))
    print("Réductions d'impôt effectivement imputées :", euros(-reduction_utilisee, True))
    print("Effet du seuil de mise en recouvrement :", euros(-correction_seuil, True))
    print("Impôt avant crédits :", euros(resultat.impot_avant_credits))
    print("Crédits d'impôt :", euros(-foyer.credits, True))
    print("IMPÔT NET :", euros(resultat.impot_net))
    if correction_qf:
        print("Le plafonnement peut modifier le taux marginal effectif du foyer.")
    print("Les montants des tranches sont affichés au centime ; le total est")
    print("calculé sans arrondis intermédiaires, puis arrondi à l'euro.")


def afficher(foyer, protection, pas=None, avance=ZERO):
    a = calcul(foyer, REGLES_2026)
    b = calcul(foyer, REGLES_2027_SANS_BAISSE)
    c = calcul(foyer, REGLES_2027_PROJET)
    d = calcul(foyer, REGLES_2027_PROTEGE)
    scenarios = [("Règles 2026", a), ("2027 sans baisse", b)]
    if protection != "oui":
        scenarios.append(("2027 plafond 1000", c))
    if protection != "non":
        scenarios.append(("2027 protection", d))

    champs = (
        ("Abattement pensions", "abattement_pensions"),
        ("Revenu net global", "revenu_global"),
        ("Abattement âge/invalidité", "abattement_age"),
        ("Revenu net imposable", "revenu_imposable"),
        ("Impôt brut (QF plafonné)", "impot_brut"),
        ("Décote", "decote"),
        ("Impôt avant crédits", "impot_avant_credits"),
        ("Impôt net*", "impot_net"),
    )
    print("\n" + "Indicateur".ljust(28) + "".join(nom.rjust(20) for nom, _ in scenarios))
    print("-" * (28 + 20 * len(scenarios)))
    for titre, champ in champs:
        print(titre.ljust(28) + "".join(euros(getattr(res, champ)).rjust(20)
                                        for _, res in scenarios))
    print("* Un impôt net négatif correspond à un crédit remboursable estimé.")
    print("\nDÉTAIL DU BARÈME PROGRESSIF — POUR CHAQUE SCÉNARIO AFFICHÉ")
    regles_par_nom = {
        "Règles 2026": REGLES_2026,
        "2027 sans baisse": REGLES_2027_SANS_BAISSE,
        "2027 plafond 1000": REGLES_2027_PROJET,
        "2027 protection": REGLES_2027_PROTEGE,
    }
    for nom, res in scenarios:
        afficher_detail_impot(foyer, res, regles_par_nom[nom], nom)


    for nom, res in scenarios[2:]:
        delta = res.impot_net - b.impot_net
        print(f"\n{nom} :")
        print("  Écart avec les règles 2026 à revenu identique :", euros(res.impot_net - a.impot_net, True))
        print("  Effet estimé de la modification de l'abattement :", euros(delta, True))
        print("  Équivalent mensuel (écart annuel / 12) :", euros(delta / 12, True, True))
        if pas is not None:
            solde = res.impot_net - pas + avance
            print("  Solde estimé à régulariser en 2027 :", euros(solde, True, True))
            print("  Positif : à payer ; négatif : remboursement estimé.")
    if protection == "inconnu":
        print("\nProtection non déterminée : les deux scénarios sont affichés.")
    elif protection == "oui":
        print("\nProtection retenue sous réserve de vérification des conditions légales.")
        print("  La différence éventuelle avec le scénario sans baisse vient notamment")
        print("  de l'hypothèse de maintien des montants 2025, au lieu de leur indexation.")
    print("\nLes scénarios utilisent tous les mêmes revenus 2026.")
    print("La moyenne mensuelle ne prédit pas le prélèvement à la source mensuel.")


# Taux usuels sur pensions ordinaires, à législation constante.
# Ordre : CSG déductible, CSG non déductible, CRDS, CASA (en %).
TAUX_SOCIAUX = {
    "0": ("0", "0", "0", "0"),
    "3.8": ("3.8", "0", "0.5", "0"),
    "6.6": ("4.2", "2.4", "0.5", "0.3"),
    "8.3": ("5.9", "2.4", "0.5", "0.3"),
}


def prelevements_sociaux(brut_annuel, taux_csg):
    """Renvoie les taux et montants mensuels moyens, avant arrondi.
    
    Ce calcul est indépendant du revenu net imposable utilisé pour l'IR.
    Le taux est fourni par l'utilisateur, non déterminé par le RFR.
    """
    brut = D(brut_annuel)
    if not brut.is_finite() or brut < 0:
        raise ValueError("Pension brute invalide")
    taux = tuple(map(D, TAUX_SOCIAUX[taux_csg]))
    mensuels = tuple(brut * t / D(1200) for t in taux)
    return taux, mensuels


def saisir_taux_csg():
    while True:
        t = input("Taux TOTAL de CSG applicable (0 / 3,8 / 6,6 / 8,3 %) : ").strip().replace(",", ".")
        if t in TAUX_SOCIAUX:
            return t
        print("Choisissez l'un des quatre taux proposés (sans le signe %).")


def afficher_prelevements_sociaux(nb_declarants):
    if choix("\nAfficher aussi les prélèvements sociaux par déclarant ?", ("o", "n")) == "n":
        return
    print("\nPRÉLÈVEMENTS SOCIAUX — ESTIMATION MENSUELLE MOYENNE 2027")
    print("Saisissez les pensions BRUTES annuelles 2027 (estimées si nécessaire),")
    print("avant toute retenue sociale ou fiscale, et le taux CSG prévu.")
    print("Le taux doit être vérifié sur le bulletin de pension / auprès de la caisse.")
    print("Si vous utilisez le taux 2026, supposez qu'il reste inchangé en 2027.")
    print("Si vous ne connaissez pas le taux, ne validez pas cette option.")
    noms = ("CSG déductible", "CSG non déductible", "CRDS", "CASA")
    for n in range(1, nb_declarants + 1):
        print(f"\n--- Déclarant {n} ---")
        brut = saisir_montant("Pensions annuelles brutes 2027", 0)
        taux_csg = saisir_taux_csg() if brut else "0"
        taux, mensuels = prelevements_sociaux(brut, taux_csg)
        print(f"\nPension brute annuelle : {euros(brut, centimes=True)}")
        print(f"Pension brute mensuelle moyenne : {euros(brut / 12, centimes=True)}")
        print("Retenue".ljust(25) + "Taux".rjust(10) + "Moyenne / mois".rjust(20))
        print("-" * 55)
        for nom, t, montant in zip(noms, taux, mensuels):
            print(nom.ljust(25) + (str(t).replace(".", ",") + " %").rjust(10)
                  + euros(montant, centimes=True).rjust(20))
        csg = mensuels[0] + mensuels[1]
        print("Total CSG (sous-total)".ljust(25)
              + (str(taux[0] + taux[1]).replace(".", ",") + " %").rjust(10)
              + euros(csg, centimes=True).rjust(20))
        print("TOTAL des 4 retenues".ljust(25)
              + (str(sum(taux)).replace(".", ",") + " %").rjust(10)
              + euros(sum(mensuels), centimes=True).rjust(20))
        print("Total annuel estimé :", euros(brut * sum(taux) / 100, centimes=True))
    print("\nMoyennes annuelles divisées par 12, non des retenues réelles mois par mois.")
    print("Hors cotisations maladie spécifiques et autres retenues.")
    print("Ces montants ne sont PAS déduits à nouveau du revenu net imposable.")
    print("Les totaux sont calculés avant arrondi ; un écart d'un centime est possible.")


def main():
    print("\nSIMULATEUR FISCAL — IMPÔT 2027 SUR LES REVENUS 2026")
    print(VERSION)
    print("Outil indépendant, non officiel. Aucune donnée transmise ni enregistrée.")
    print("Calcul de l’impôt sur le revenu et estimation facultative des prélèvements sociaux.")
    print("Pensions ordinaires, France métropolitaine, situation familiale stable,")
    print("quotient familial ordinaire. Cas particuliers : consulter le README.")
    if choix("Souhaitez-vous poursuivre cette simulation provisoire ?", ("o", "n")) == "n":
        return

    print("\nVérifiez votre situation : pas de plafond spécial du quotient familial,")
    print("pas de revenus exceptionnels, étrangers, de pensions en capital ni de PFU.")
    if choix("Votre situation relève-t-elle du périmètre simplifié décrit ?", ("o", "n")) == "n":
        print("Ce calculateur ne couvre pas votre situation. Consultez le simulateur officiel.")
        return

    couple = choix("Mariés ou pacsés avec imposition commune ?", ("o", "n")) == "o"
    nb = 2 if couple else 1
    pensions = tuple(arrondi(saisir_montant(
        f"Pensions annuelles NETTES IMPOSABLES 2026 du déclarant {i+1}, avant abattement fiscal",
        0 if i else None)) for i in range(nb))
    base = D(nb)
    while True:
        parts = saisir_montant("Nombre de parts fiscales (quotient familial ordinaire)", base, base, D(20))
        if parts * 4 == (parts * 4).to_integral_value():
            break
        print("Saisissez un nombre de parts multiple de 0,25.")
    while True:
        age = saisir_montant("Nombre de déclarants âgés de PLUS de 65 ans au 31/12/2026 (nés avant le 01/01/1962) ou invalides au sens fiscal",
                             0, ZERO, base)
        if age == age.to_integral_value():
            break
        print("Saisissez un nombre entier.")
    autres = arrondi(saisir_montant("Autres revenus annuels nets soumis au barème, après frais et abattements catégoriels", 0))
    charges = arrondi(saisir_montant("Charges déductibles du revenu global (hors abattements pensions et âge)", 0))
    reductions = arrondi(saisir_montant("Réductions d'impôt déjà calculées et plafonnées", 0))
    credits = arrondi(saisir_montant("Crédits d'impôt remboursables déjà calculés et plafonnés", 0))
    if sum(pensions) + autres >= (500000 if couple else 250000):
        print("Attention : revenus élevés, contributions spécifiques non calculées. Simulation non adaptée.")
        return
    print("\nProtection prévue à l'article 3 du PLF 2027 :")
    print("Votre foyer a-t-il perçu des pensions de retraite en 2025 ET")
    print("son impôt sur les revenus 2025 (avis 2026), avant crédits, était-il inférieur à 61 € ?")
    print("Ne pas confondre cet impôt avec le solde après prélèvement à la source.")
    protection = choix("Les deux conditions sont-elles remplies ?", ("oui", "non", "inconnu"))
    pas, avance = None, ZERO
    if choix("Estimer aussi le solde après prélèvement à la source ?", ("o", "n")) == "o":
        pas = saisir_montant("Total du prélèvement à la source au titre des revenus 2026", 0)
        avance = saisir_montant("Avances de réductions/crédits reçues en 2027", 0)
    foyer = Foyer(pensions, couple, parts, int(age), autres, charges, reductions, credits)
    afficher(foyer, protection, pas, avance)
    afficher_prelevements_sociaux(nb)


class Tests(unittest.TestCase):
    def foyer(self, pensions, age=0, parts=None, **kw):
        couple = len(pensions) == 2
        return Foyer(tuple(map(D, pensions)), couple,
                     D(parts if parts is not None else (2 if couple else 1)), age, **kw)

    def test_plafond_foyer(self):
        f = self.foyer((30000, 30000))
        self.assertEqual(calcul(f, REGLES_2026).abattement_pensions, 4439)
        self.assertEqual(calcul(f, REGLES_2027_PROJET).abattement_pensions, 1000)

    def test_minimum_individuel(self):
        self.assertEqual(abattement_pensions((D(100), D(1000)), REGLES_2026), 554)
        self.assertEqual(abattement_pensions((D(0), D(100)), REGLES_2026), 100)

    def test_pas_de_pension(self):
        self.assertEqual(abattement_pensions((D(0),), REGLES_2027_PROJET), 0)

    def test_bareme(self):
        self.assertEqual(impot_progressif(D(11855), D(1), REGLES_2027_PROJET), 0)
        self.assertEqual(impot_progressif(D(21855), D(1), REGLES_2027_PROJET), 1100)
        self.assertEqual(impot_progressif(D(31230), D(1), REGLES_2027_PROJET), D("2321.25"))

    def test_couple(self):
        self.assertEqual(impot_progressif(D(43710), D(2), REGLES_2027_PROJET), 2200)

    def test_age_recalcule(self):
        f = self.foyer((19000,), age=1)
        self.assertEqual(calcul(f, REGLES_2027_SANS_BAISSE).abattement_age, 2884)
        self.assertEqual(calcul(f, REGLES_2027_PROJET).abattement_age, 2884)
        f = self.foyer((20000,), age=1)
        self.assertEqual(calcul(f, REGLES_2027_PROJET).abattement_age, 1442)

    def test_age_double(self):
        f = self.foyer((8000, 8000), age=2)
        self.assertEqual(calcul(f, REGLES_2027_PROJET).abattement_age, 5768)

    def test_protection(self):
        f = self.foyer((30000,))
        self.assertEqual(calcul(f, REGLES_2027_PROTEGE).abattement_pensions, 3000)
        self.assertGreater(calcul(f, REGLES_2027_PROJET).impot_net,
                           calcul(f, REGLES_2027_PROTEGE).impot_net)

    def test_credit_remboursable(self):
        f = self.foyer((10000,), credits=D(200))
        self.assertEqual(calcul(f, REGLES_2027_PROJET).impot_net, -200)

    def test_reduction_non_remboursable(self):
        f = self.foyer((10000,), reductions=D(200))
        self.assertEqual(calcul(f, REGLES_2027_PROJET).impot_net, 0)

    def test_decote(self):
        f = self.foyer((22855,))
        r = calcul(f, REGLES_2027_PROJET)
        self.assertEqual(r.impot_brut, 1100)
        self.assertEqual(r.decote, 417)
        self.assertEqual(r.impot_net, 683)

    def test_qf_plafonne(self):
        f = self.foyer((80000,), parts=2)
        r = calcul(f, REGLES_2027_PROJET)
        self.assertEqual(r.impot_brut,
                         arrondi(impot_progressif(r.revenu_imposable, D(1), REGLES_2027_PROJET) - 3694))

    def test_seuil_recouvrement(self):
        f = self.foyer((22855,), reductions=D(623))
        self.assertEqual(calcul(f, REGLES_2027_PROJET).impot_net, 0)
        f = self.foyer((22855,), reductions=D(622))
        self.assertEqual(calcul(f, REGLES_2027_PROJET).impot_net, 61)

    def test_detail_tranches(self):
        q, lignes = detail_tranches(D(65000), D(2), REGLES_2027_PROJET)
        self.assertEqual(q, D(32500))
        self.assertEqual([x[3] for x in lignes], list(map(D, (11855, 18375, 2270, 0, 0))))
        self.assertEqual(sum(x[4] for x in lignes) * 2, D("5404.50"))
        self.assertEqual(taux_marginal(lignes), D("0.30"))

    def test_detail_seuil_exact(self):
        _, lignes = detail_tranches(D(30230), D(1), REGLES_2027_PROJET)
        self.assertEqual(taux_marginal(lignes), D("0.11"))

    def test_detail_revenu_nul(self):
        _, lignes = detail_tranches(ZERO, D(1), REGLES_2027_PROJET)
        self.assertEqual(taux_marginal(lignes), ZERO)
        self.assertEqual(sum(x[4] for x in lignes), ZERO)

    def test_sociaux_taux_normal(self):
        taux, montants = prelevements_sociaux(D(36000), "8.3")
        self.assertEqual(taux, tuple(map(D, ("5.9", "2.4", "0.5", "0.3"))))
        self.assertEqual(montants, tuple(map(D, ("177", "72", "15", "9"))))
        self.assertEqual(sum(montants), D(273))

    def test_sociaux_taux_median(self):
        _, montants = prelevements_sociaux(D(24000), "6.6")
        self.assertEqual(montants, tuple(map(D, ("84", "48", "10", "6"))))

    def test_sociaux_taux_reduit(self):
        _, montants = prelevements_sociaux(D(12000), "3.8")
        self.assertEqual(montants, tuple(map(D, ("38", "0", "5", "0"))))

    def test_sociaux_exonere(self):
        _, montants = prelevements_sociaux(D(12000), "0")
        self.assertEqual(sum(montants), ZERO)

    def test_sociaux_brut_invalide(self):
        with self.assertRaises(ValueError):
            prelevements_sociaux(D(-1), "8.3")

    def test_impact_monotone(self):
        for p in range(0, 100001, 1000):
            f = self.foyer((p,), age=1)
            self.assertGreaterEqual(calcul(f, REGLES_2027_PROJET).impot_net,
                                    calcul(f, REGLES_2027_SANS_BAISSE).impot_net)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tests", action="store_true", help="Exécuter les tests intégrés")
    args = parser.parse_args()
    if args.tests:
        unittest.main(argv=["simulateur_fiscal_2027"], verbosity=2)
    else:
        try:
            main()
        except (EOFError, KeyboardInterrupt):
            print("\nSimulation interrompue.")
