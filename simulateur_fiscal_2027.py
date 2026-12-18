#!/usr/bin/env python3
"""Comparaison de l'impôt français sur les pensions de retraite.
Version provisoire du 18 décembre 2026 — auteur : ChatGPT.
Les montants saisis et les résultats restent sur l'ordinateur.
"""
from dataclasses import dataclass
from decimal import Decimal as D, ROUND_HALF_UP, InvalidOperation
import argparse
import unittest

ZERO = D(0)
TAUX = tuple(map(D, ("0", "0.11", "0.30", "0.41", "0.45")))
SEUIL_RECOUVREMENT = D(61)
VERSION = "0.9.0 — 18/12/2026 — PROVISOIRE"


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


def impot_progressif(revenu, parts, regles):
    """Application marginale du barème sur le quotient familial."""
    quotient = max(ZERO, revenu) / parts
    total, bas = ZERO, ZERO
    for haut, taux in zip((*regles.seuils, None), TAUX):
        borne = quotient if haut is None else min(quotient, D(haut))
        total += max(ZERO, borne - bas) * taux
        if haut is None or quotient <= haut:
            break
        bas = D(haut)
    return total * parts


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


def main():
    print("\nSIMULATEUR FISCAL — IMPÔT 2027 SUR LES REVENUS 2026")
    print(VERSION)
    print("Outil indépendant, non officiel. Aucune donnée transmise ni enregistrée.")
    print("Calcul de l'impôt sur le revenu, pas des cotisations sociales.")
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
