# Simulateur fiscal 2027 — retraités

**Auteur : ChatGPT (OpenAI)**  
**Version : 0.9.0 — 18 décembre 2026**  
**Statut : provisoire, avant promulgation de la loi de finances pour 2027.**

Ce programme Python estime l'incidence de la réduction envisagée du plafond de l'abattement de 10 % sur les pensions de retraite pour l'impôt sur le revenu de 2027, portant sur les revenus perçus en 2026.

Il a été conçu pour permettre aux retraités d'anticiper leurs dépenses et de comprendre les différentes étapes du calcul, avec leurs propres chiffres, et sans transmettre de données personnelles à un service distant.

> **Important :** ce programme est un outil pédagogique et de simulation indépendant, non officiel. Ses résultats ne constituent pas une liquidation fiscale opposable. Les dispositions du projet de loi et certains montants dérivés restent à confirmer après promulgation et publication du barème officiel. Ne pas modifier un prélèvement ni établir un budget définitif sur ce seul résultat.

## 1. Pourquoi ce programme ?

Le projet de loi de finances pour 2027 a évolué au cours des débats parlementaires. La proposition initiale prévoyait un plafond de 3 000 €, puis le Sénat a retenu un sous-plafond de 1 000 € pour les pensions de retraite.

Le texte sur lequel le Gouvernement a engagé sa responsabilité en lecture définitive le 16 décembre 2026 (document de l'Assemblée nationale n° 3663, articles 2 et 3) conserve ce dernier montant et prévoit une protection spécifique pour certains foyers jusqu'alors non imposables.

Au moment de la vérification, le 18 décembre 2026, les dernières motions de censure sont annoncées pour 16 heures. La promulgation n'a pas été constatée. Le programme porte donc sur ce scénario parlementaire, et non sur une loi dont l'entrée en vigueur serait déjà vérifiée.

Attention à ne pas confondre :

- **Le projet de loi de finances (PLF)** : il encadre notamment l'impôt sur le revenu. La mesure d'abattement étudiée figure dans son article 3.
- **Le projet de loi de financement de la sécurité sociale (PLFSS)** : il concerne notamment le financement des retraites et les prélèvements sociaux. Les revalorisations de pensions et les cotisations sociales ne sont pas simulées ici.

## 2. Année des revenus, année de l'impôt et prélèvement à la source

| Année des revenus | Déclaration et avis d'impôt | Rôle |
| --- | --- | --- |
| 2025 | 2026 | Barème actuellement connu et avis servant à vérifier la protection |
| 2026 | 2027 | Revenus utilisés dans la simulation |
| 2027 | 2028 | Hors périmètre ; les règles de 2028 ne sont pas connues |

Le prélèvement à la source (PAS) est un mode de paiement de l'impôt, pas un impôt supplémentaire. Une hausse de l'impôt dû pour 2026 ne signifie pas automatiquement une hausse mensuelle identique dès janvier 2027. L'avis émis en 2027, le taux de PAS et les acomptes déjà versés interviennent dans la régularisation.

L'équivalent mensuel affiché est simplement la variation annuelle divisée par douze.

## 3. Installation

Le programme est compatible avec Python 3.8 ou ultérieur et utilise exclusivement la bibliothèque standard. Il ne nécessite aucun compte, aucune connexion Internet et aucune installation de bibliothèque tierce.

Placer le fichier `simulateur_fiscal_2027.py` dans un dossier de votre choix.

Sous Linux ou macOS :

```bash
python3 --version
python3 simulateur_fiscal_2027.py
```

Sous Windows, avec Python installé :

```powershell
py -3 --version
py -3 simulateur_fiscal_2027.py
```

Utiliser le terminal ouvert dans le dossier contenant le programme. Les réponses se saisissent au clavier ; la touche Entrée valide chaque réponse. Quand une valeur par défaut apparaît entre crochets, Entrée permet de la conserver.

Les invitations acceptent la virgule décimale ou le point et les espaces séparant les milliers. Ctrl+C permet d'interrompre le programme.

## 4. Informations à réunir avant la simulation

Pour chacun des déclarants :

- Le montant annuel **net imposable** des pensions de retraite perçues en 2026, avant l'abattement fiscal de 10 %, tel que communiqué par la caisse de retraite. Si le montant annuel n'est pas encore connu, saisir une estimation.
- La situation familiale (imposition individuelle ou commune) et le nombre de parts fiscales.
- Le nombre de déclarants remplissant les conditions d'âge (nés avant le 1er janvier 1962 pour la simulation) ou d'invalidité au sens fiscal.
- Les autres revenus nets soumis au barème, après déductions propres à chaque catégorie de revenus.
- Les charges déductibles du revenu global.
- Les montants des réductions et des crédits d'impôt déjà calculés, si vous en bénéficiez.
- L'avis d'impôt de 2026 sur les revenus 2025 : il permet de vérifier si le foyer était concerné par la protection prévue dans le projet de loi.

Pour l'estimation facultative du solde : montant du prélèvement à la source versé au titre des revenus 2026 et montant des avances de crédits ou réductions d'impôt perçues en 2027.

Ne pas saisir :

- le montant brut des pensions ;
- le montant bancaire effectivement reçu, qui peut différer du net imposable ;
- le revenu fiscal de référence (RFR) à la place du revenu net imposable ;
- un montant de pension déjà diminué de l'abattement de 10 % ;
- l'impôt restant à payer après PAS comme preuve que le foyer était non imposable.

Lorsque les deux membres du couple perçoivent des pensions, indiquer un montant distinct pour chacun. Le plafond de l'abattement est commun au foyer, mais le minimum s'apprécie par titulaire.

## 5. Les scénarios comparés

Pour les mêmes revenus saisis, le programme calcule :

| Scénario | Signification |
| --- | --- |
| Règles 2026 | Barème et paramètres connus de l'impôt sur les revenus 2025, appliqués fictivement aux revenus saisis |
| 2027 sans baisse | Barème 2027 proposé et règles d'abattement antérieures, avec un plafond indexé estimatif à 4 537 € |
| 2027 plafond 1000 | Scénario du projet de loi pour un foyer non protégé |
| 2027 protection | Scénario dérogatoire pour un foyer remplissant les conditions de protection |

Le scénario « 2027 sans baisse » est un **contre-factuel** : il ne correspond pas à un régime fiscal en vigueur. Il sert à isoler l'effet du changement de plafond, en neutralisant notamment l'évolution du barème.

L'écart avec « Règles 2026 » compare les règles de deux années *à revenus identiques*. Il n'est pas nécessairement égal à l'évolution entre l'impôt réellement payé en 2026 et celui de 2027, puisque les pensions, revenus, parts et dépenses ont pu changer.

Si l'utilisateur répond « inconnu » à la question relative à sa protection, les deux scénarios 2027 sont présentés. Le programme ne prend pas de décision à sa place.

## 6. L'abattement de 10 % sur les pensions

Il s'agit d'une diminution de la base imposable, et non d'une réduction de 10 % du montant de l'impôt.

Pour chaque titulaire d'une pension ordinaire, le calcul est :

```text
abattement individuel = min(pension, max(minimum individuel, pension × 0,10))
abattement du foyer = min(plafond, somme des abattements individuels)
```

| Paramètre | Règles 2026 (connues) | 2027 sans baisse (simulation) | Projet 2027 |
| --- | ---: | ---: | ---: |
| Taux | 10 % | 10 % | 10 % |
| Minimum par titulaire | 454 € | 464 € estimés | 464 € estimés |
| Plafond sur les pensions de retraite du foyer | 4 439 € | 4 537 € estimés | 1 000 € |

Les montants de 2026 sont issus de la documentation fiscale. Le minimum de 464 € et le plafond fictif de 4 537 € sont estimés par indexation de 2,2 % et arrondi à l'euro ; ils ne sont pas des montants 2027 officiellement publiés.

Le nouveau plafond de 1 000 € n'est pas un abattement forfaitaire de 1 000 € pour tous. Une pension de 8 000 € ouvre normalement droit à un abattement de 800 €, non de 1 000 €. Pour un couple, le plafond est commun : il n'est pas de 1 000 € par personne.

### Protection des foyers non imposables

Le texte en lecture définitive prévoit une protection pour la taxation des revenus 2026 si les deux conditions suivantes sont remplies :

1. Le foyer fiscal a perçu des pensions de retraite en 2025.
2. Son impôt dû au titre des revenus 2025 est inférieur au seuil légal de mise en recouvrement (61 €), apprécié avant les crédits d'impôt.

Le texte se réfère à la rédaction applicable pour les revenus 2025 de l'article 158 du CGI. Le programme conserve dans ce scénario les valeurs de 4 439 € et 454 € ; c'est une interprétation provisoire, à confirmer notamment quant à leur indexation.

Cette protection ne signifie pas que tout retraité qui n'aurait aucune somme à régler après PAS est concerné. Elle ne garantit pas non plus une absence totale d'impôt si les revenus 2026 ont augmenté. Pour les changements de composition du foyer ou autres situations ambiguës, interroger l'administration fiscale.

## 7. Abattement supplémentaire pour l'âge ou l'invalidité

Cet abattement, prévu par l'article 157 bis du CGI, est distinct de celui de 10 % sur les pensions.

Il est calculé à partir du revenu net global, après charges déductibles et abattement sur les pensions, et avant l'abattement lié à l'âge.

| Revenu net global | Montant 2026 connu, par déclarant éligible | Montant 2027 estimé |
| --- | ---: | ---: |
| Jusqu'à 17 670 € en 2026 / 18 059 € en 2027 | 2 822 € | 2 884 € |
| Au-delà, jusqu'à 28 430 € en 2026 / 29 055 € en 2027 | 1 411 € | 1 442 € |
| Au-delà du second seuil | 0 € | 0 € |

Pour un couple dont les deux déclarants remplissent les conditions, le montant de l'abattement est doublé. Une même personne ne cumule pas deux abattements du fait de son âge et de son invalidité.

Les montants et seuils 2027 de ce tableau sont **des estimations** par indexation de 2,2 %. Le programme les centralise dans les paramètres fiscaux pour permettre une correction ultérieure.

Le changement de plafond des pensions peut faire franchir un seuil de l'abattement lié à l'âge. C'est pourquoi celui-ci est recalculé séparément pour chaque scénario.

## 8. Le quotient familial et le barème progressif

Le revenu net imposable est divisé par le nombre de parts fiscales. Le barème s'applique à ce quotient, puis le résultat est multiplié par le nombre de parts.

| Taux marginal | Limite supérieure par part, impôt 2026 | Limite supérieure par part, projet 2027 |
| ---: | ---: | ---: |
| 0 % | 11 600 € | 11 855 € |
| 11 % | 29 579 € | 30 230 € |
| 30 % | 84 577 € | 86 438 € |
| 41 % | 181 917 € | 185 919 € |
| 45 % | Au-delà | Au-delà |

Chaque taux s'applique uniquement à la fraction du revenu située dans sa tranche.

Le programme limite ensuite l'avantage du quotient familial ordinaire à 1 807 € par demi-part supplémentaire pour le barème 2026 et à 1 847 € dans le projet 2027. Les plafonds particuliers et les réductions complémentaires de quotient familial (parent isolé, certaines demi-parts d'invalides, d'anciens combattants, veufs, etc.) ne sont pas gérés : ne pas utiliser ce simulateur pour ces situations.

## 9. Décote, réductions et crédits d'impôt

La décote est un mécanisme atténuant les faibles cotisations d'impôt.

```text
décote = maximum(0, constante - impôt brut × 45,25 %)
```

Elle est limitée au montant de l'impôt brut.

| Situation | Constante 2026 | Constante du projet 2027 |
| --- | ---: | ---: |
| Personne seule | 897 € | 915 € |
| Couple imposé conjointement | 1 483 € | 1 513 € |

L'outil applique ensuite les réductions d'impôt, limitées à l'impôt restant, puis le seuil de mise en recouvrement de 61 € avant crédits d'impôt (article 1657 du CGI). Les crédits remboursables saisis sont déduits ensuite.

Un impôt net négatif représente un crédit remboursable estimé. Le programme ne calcule pas lui-même les dépenses ouvrant droit aux avantages fiscaux, leurs plafonds propres, leurs reports ou les interactions avec d'autres dispositifs.

## 10. Lecture du résultat : quelques exemples

Hypothèses communes : revenus entièrement constitués de pensions de retraite, aucune charge, réduction ni crédit d'impôt, une part pour une personne seule ou deux parts pour un couple. Les chiffres ci-dessous proviennent du programme ; le statut de protection est supposé non applicable dans la colonne « plafond 1 000 € ».

| Situation | Pensions annuelles nettes imposables | Règles 2026 | 2027 sans baisse | 2027 plafond 1 000 € | Effet du changement d'abattement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Personne seule éligible âge | 15 000 € | 0 € | 0 € | 0 € | 0 € |
| Personne seule éligible âge | 26 000 € | 763 € | 699 € | 954 € | +255 € |
| Personne seule éligible âge | 30 000 € | 1 338 € | 1 274 € | 1 593 € | +319 € |
| Personne seule non éligible âge | 50 000 € | 6 772 € | 6 591 € | 7 652 € | +1 061 € |
| Couple, deux personnes éligibles âge | 24 000 € + 24 000 € | 1 771 € | 1 643 € | 2 208 € | +565 € |
| Couple, deux personnes éligibles âge | 35 000 € + 25 000 € | 3 560 € | 3 493 € | 3 882 € | +389 € |

Exemple : dans le dernier cas, l'effet du changement de plafond, à barème 2027 identique, représente 389 € par an, soit 32,42 € par mois en moyenne. La différence avec le barème 2026 appliqué aux mêmes revenus est quant à elle de 322 €. Ce sont deux comparaisons différentes.

L'effet du plafond ne se résume pas à multiplier sa variation par le taux marginal : les tranches, la décote, le plafonnement du quotient familial et l'abattement lié à l'âge peuvent également intervenir.

## 11. Estimation facultative du solde

Si le PAS total au titre des revenus 2026 est connu, le simulateur peut calculer :

```text
solde estimé = impôt net - PAS déjà payé + avances de crédits/réductions reçues en 2027
```

- Positif : montant estimé à régler.
- Négatif : montant estimé à rembourser.

Il ne prévoit ni le futur taux de prélèvement, ni la date, ni le fractionnement des paiements. Il suppose notamment que les réductions, crédits et avances renseignés sont les seuls à prendre en compte.

## 12. Organisation du programme

Les valeurs fiscales sont centralisées dans la structure `Regles`. Les principales fonctions sont :

| Fonction | Rôle |
| --- | --- |
| `abattement_pensions()` | Minimum individuel, taux de 10 % et plafond du foyer |
| `impot_progressif()` | Calcul par tranches du quotient familial |
| `calcul()` | Calcul complet d'un scénario fiscal |
| `afficher()` | Comparaison des scénarios, variation et solde facultatif |
| `main()` | Dialogue avec l'utilisateur |

Les calculs décimaux utilisent `decimal.Decimal`, plutôt que les nombres flottants binaires. Les arrondis intermédiaires sont effectués à l'euro selon une méthode explicite ; ils peuvent différer de certains arrondis de la DGFiP.

Aucune donnée saisie n'est enregistrée par le programme, et aucun appel réseau n'est effectué.

## 13. Tests intégrés

```bash
python3 simulateur_fiscal_2027.py --tests
```

Sous Windows : `py -3 simulateur_fiscal_2027.py --tests`.

Quatorze tests automatiques ont été exécutés avec succès sous Python 3.12. Ils couvrent notamment :

- le plafond commun aux pensions et les minima individuels ;
- l'application du barème progressif et le quotient familial ;
- la décote, les réductions et crédits, le seuil de mise en recouvrement ;
- l'abattement lié à l'âge, y compris pour un couple ;
- le scénario de protection ;
- la non-diminution de l'impôt simulé du fait de l'abaissement du plafond dans une série de cas.

Une simulation interactive d'un couple a également été réalisée. Ces tests vérifient le comportement mathématique du programme, pas la validation réglementaire par l'administration fiscale.

## 14. Périmètre et limites

Le simulateur est conçu pour les retraités fiscalement domiciliés en France métropolitaine, dont les pensions ordinaires sont imposées au barème progressif et dont la situation familiale est stable.

Il n'est pas un calculateur universel. Ne sont notamment pas pris en charge :

- CSG, CRDS, CASA, contributions sociales et effets du niveau de RFR ;
- revalorisation future des pensions et impôt sur les revenus perçus en 2027 ;
- pensions d'invalidité, pensions alimentaires perçues, rentes viagères à titre onéreux, régimes particuliers et versements en capital ;
- revenus étrangers, non-résidents, territoires d'outre-mer ;
- revenus imposés au PFU, revenus exceptionnels, système du quotient, déficits particuliers ;
- plafonds et avantages spécifiques du quotient familial ;
- contributions sur les hauts revenus (le programme interrompt la simulation au-delà de seuils indicatifs ; le RFR légal peut être différent du revenu saisi) ;
- cas particuliers liés au changement de foyer entre 2025 et 2026 ;
- calcul des plafonds propres aux dépenses ouvrant droit à réductions ou crédits.

Une révision après promulgation et publication de la documentation fiscale 2027 est indispensable. Les données dérivées par indexation et la portée de l'exception de l'article 3 pourront alors être validées, et des comparaisons avec le simulateur officiel seront à réaliser.

## 15. Sources officielles

Sources consultées le 18 décembre 2026 :

- [Assemblée nationale — PLF 2027, texte n° 3663 de lecture définitive](https://www.assemblee-nationale.fr/dyn/docs/DECLANR5L17B3663-N0.raw) : articles 2 et 3 (barème, décote, plafond, protection).
- [Assemblée nationale — dossier législatif et motions de censure](https://www.assemblee-nationale.fr/dyn/17/dossiers/engagement_responsabilite_Gouvernement_vote_lecture_definitive_plf_2027) : état de la procédure.
- [Assemblée nationale — amendement gouvernemental n° 1869](https://www.assemblee-nationale.fr/dyn/17/amendements/3609/AN/1869) : origine et objectif du mécanisme de protection.
- [DGFiP — pensions de retraite](https://www.impots.gouv.fr/particulier/pensions-de-retraite) : régime fiscal de référence.
- [DGFiP — brochure pratique 2026, pensions et retraites](https://www.impots.gouv.fr/sites/default/files/media/3_Documentation/brochures/ir/ir_2026/pdf_integral/Brochure-IR-2026.pdf#page=118) : abattement de 10 %, minimum et plafond.
- [DGFiP — calcul de l'impôt 2026](https://www.impots.gouv.fr/www2/fichiers/documentation/brochure/ir_2026/pdf_som/21-calcul_impot_369a382.pdf) : abattement âge/invalidité, quotient familial, décote, réductions/crédits.
- [BOFiP — abattements spéciaux (article 157 bis)](https://bofip.impots.gouv.fr/bofip/2036-PGP.html/identifiant%3DBOI-IR-BASE-40-20260407) : abattement âge/invalidité et indexation.
- [BOFiP — décote](https://bofip.impots.gouv.fr/bofip/2495-PGP.html/identifiant%3DBOI-IR-LIQ-20-20-30-20260407) : modalités applicables pour la référence 2026.
- [Légifrance — CGI, article 1657](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041464766/) : seuil de mise en recouvrement.
- [Impôts.gouv.fr](https://www.impots.gouv.fr/) : simulateur officiel et espace particulier pour vérifier les chiffres après publication du millésime 2027.

## 16. Attribution

Programme, tests et documentation réalisés par **ChatGPT (OpenAI)**, pour faciliter la compréhension et la simulation des conséquences fiscales du projet de loi chez les retraités.

La transparence des hypothèses et la possibilité de vérifier les calculs priment sur une précision apparente. Cette version est destinée à être relue, testée et actualisée lorsque les textes définitifs seront disponibles.
