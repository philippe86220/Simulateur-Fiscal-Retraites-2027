# Simulateur fiscal 2027 — retraités

**Auteur : ChatGPT (OpenAI)**  
**Version : 0.9.2 — 19 décembre 2026 (documentation enrichie)**  
**Statut : provisoire, avant promulgation de la loi de finances pour 2027.**

Ce programme Python estime l'incidence de la réduction envisagée du plafond de l'abattement de 10 % sur les pensions de retraite pour l'impôt sur le revenu de 2027, portant sur les revenus perçus en 2026.

Il a été conçu pour permettre aux retraités d'anticiper leurs dépenses et de comprendre les différentes étapes du calcul, avec leurs propres chiffres, et sans transmettre de données personnelles à un service distant.

> **Important :** ce programme est un outil pédagogique et de simulation indépendant, non officiel. Ses résultats ne constituent pas une liquidation fiscale opposable. Les dispositions du projet de loi et certains montants dérivés restent à confirmer après promulgation et publication du barème officiel. Ne pas modifier un prélèvement ni établir un budget définitif sur ce seul résultat.

## 1. Pourquoi ce programme ?

Le projet de loi de finances pour 2027 a évolué au cours des débats parlementaires. La proposition initiale prévoyait un plafond de 3 000 €, puis le Sénat a retenu un sous-plafond de 1 000 € pour les pensions de retraite.

Le texte sur lequel le Gouvernement a engagé sa responsabilité en lecture définitive le 16 décembre 2026 (document de l'Assemblée nationale n° 3663, articles 2 et 3) conserve ce dernier montant et prévoit une protection spécifique pour certains foyers jusqu'alors non imposables.

Le 18 décembre 2026, les deux dernières motions de censure concernant le PLF ont été rejetées. Le texte est considéré comme adopté en lecture définitive. Au 19 décembre, la promulgation n'a pas été vérifiée. Le calcul de l'impôt demeure donc provisoire.

Attention à ne pas confondre :

- **Le projet de loi de finances (PLF)** : il encadre notamment l'impôt sur le revenu. La mesure d'abattement étudiée figure dans son article 3.
- **Le projet de loi de financement de la sécurité sociale (PLFSS)** : il concerne notamment le financement des retraites et les prélèvements sociaux. Les revalorisations de pensions ne sont pas calculées ici. Un module facultatif estime séparément quatre prélèvements sociaux sur les pensions brutes.

## 2. Année des revenus, année de l'impôt et prélèvement à la source

| Année des revenus | Déclaration et avis d'impôt | Rôle |
| --- | --- | --- |
| 2025 | 2026 | Barème actuellement connu et avis servant à vérifier la protection |
| 2026 | 2027 | Revenus utilisés dans la simulation |
| 2027 | 2028 | Hors périmètre ; les règles de 2028 ne sont pas connues |

Le prélèvement à la source (PAS) est un mode de paiement de l'impôt, pas un impôt supplémentaire. Une hausse de l'impôt dû pour 2026 ne signifie pas automatiquement une hausse mensuelle identique dès janvier 2027. L'avis émis en 2027, le taux de PAS et les acomptes déjà versés interviennent dans la régularisation.

L'équivalent mensuel affiché est simplement la variation annuelle divisée par douze.

### 2.1. Le principe : payer au moment où l'on perçoit sa retraite

Depuis le 1er janvier 2019, le prélèvement à la source (PAS) permet de payer l'impôt sur le revenu au fur et à mesure de la perception des revenus. Une caisse de retraite applique le taux que lui communique la Direction générale des finances publiques (DGFiP), retient la somme correspondante sur la pension et la reverse à l'administration fiscale.

Si un retraité reçoit plusieurs pensions (retraite de base, complémentaire, pension de l'État, etc.), chaque organisme applique le taux qui lui a été transmis sur la pension imposable qu'il verse.

**Il faut distinguer l'année des revenus, l'année de leur déclaration et l'année de leur paiement définitif.** Le prélèvement mensuel concerne les revenus de l'année en cours, même lorsque son taux est calculé à partir de revenus d'une année antérieure. La déclaration annuelle permet ensuite de déterminer l'impôt définitif et de comparer celui-ci aux sommes déjà payées.

La déclaration de revenus n'a donc pas disparu avec le prélèvement à la source.

### 2.2. Chronologie : que se passe-t-il en 2026 et en 2027 ?

En l'absence de changement de situation ou de modulation volontaire du taux, et dans le calendrier habituel :

| Période | Événement | Revenus concernés |
| --- | --- | --- |
| Janvier à août 2026 | PAS sur les pensions versées, au taux issu en principe de la déclaration du printemps 2025 | 2026 (taux calculé avec les revenus 2024) |
| Printemps 2026 | Déclaration de revenus | 2025 |
| Été 2026 | Avis d'impôt et régularisation des prélèvements de 2025 | 2025 |
| Septembre à décembre 2026 | PAS sur les pensions, au taux actualisé suivant la déclaration du printemps 2026 | 2026 (taux calculé avec les revenus 2025) |
| Janvier à août 2027 | PAS sur les pensions versées, généralement au taux issu de la déclaration 2026 | 2027 (taux calculé avec les revenus 2025) |
| Printemps 2027 | Déclaration des pensions et autres revenus perçus en 2026 | 2026 |
| Été 2027 | Avis d'impôt : calcul définitif et comparaison avec le PAS payé en 2026 | 2026 |
| Septembre à décembre 2027 | PAS sur les pensions 2027, au taux issu de la déclaration 2027 ; éventuel solde dû pour 2026 en parallèle | 2027 et, pour le solde seulement, 2026 |
| Printemps 2028 | Déclaration des revenus 2027 | 2027 |

Ainsi, les retenues des caisses de retraite pendant 2027 ne règlent pas le solde de 2026. Elles constituent des paiements au titre des revenus 2027.

### 2.3. Quel est le rôle de la déclaration du printemps ?

La déclaration permet à l'administration de vérifier les revenus préremplis, de tenir compte des autres revenus, de la situation familiale, des charges, abattements et avantages fiscaux, puis de calculer le montant définitif de l'impôt de l'année précédente.

Elle a deux conséquences distinctes :

1. **Régularisation de l'année précédente** : le montant définitif est comparé aux prélèvements déjà effectués, en tenant également compte des crédits d'impôt et des avances déjà reçues.
2. **Actualisation du taux de PAS** : le nouveau taux est normalement appliqué à partir de septembre, et jusqu'à août de l'année suivante (sauf situation particulière ou actualisation).

Trois situations peuvent se présenter lors de la régularisation :

- Prélèvements insuffisants : un complément d'impôt est dû.
- Prélèvements exactement suffisants : aucun solde n'est dû.
- Prélèvements trop importants : un remboursement intervient.

Selon le fonctionnement habituel, pour un avis émis en été, un remboursement a lieu vers la fin juillet ou le début août. Un solde inférieur ou égal à 300 € est réglé en une fois en septembre. Au-delà de 300 €, il est réparti en quatre échéances de septembre à décembre. Un avis tardif suit un autre calendrier. Les dates exactes de 2027 devront être vérifiées sur l'avis d'impôt.

#### Exemple fictif : régularisation en 2027

Supposons un foyer fiscal sans réductions ni crédits d'impôt, avec les montants suivants :

| Opération | Montant |
| --- | ---: |
| Impôt déjà prélevé en 2026 | 3 600 € |
| Impôt définitif sur les revenus 2026, calculé en 2027 | 4 500 € |
| Solde restant à payer en 2027 | **900 €** |
| Chaque échéance de septembre à décembre 2027 | **225 €** |

Si ce foyer supporte en outre un PAS de 350 € par mois en septembre 2027, sa charge liée à l'impôt sur le revenu ce mois-là atteint 575 € : 350 € pour 2027 et 225 € pour 2026. Il ne paie pas deux fois le même impôt.

### 2.4. Que signifie le taux d'imposition ?

L'expression « taux d'imposition » est ambiguë. Il convient de distinguer :

| Terme | Signification |
| --- | --- |
| Taux marginal d'imposition (TMI) | Taux de la dernière tranche atteinte du barème progressif. Il ne s'applique pas à l'intégralité des revenus. |
| Taux moyen d'imposition | Rapport entre l'impôt et le revenu net imposable du foyer, en pourcentage (selon la convention retenue pour l'impôt). |
| Taux de prélèvement à la source (PAS) | Pourcentage utilisé par les caisses pour calculer la retenue sur le montant net fiscal de chaque pension. |
| Taux de CSG | Prélèvement social distinct de l'impôt sur le revenu, principalement déterminé par le revenu fiscal de référence, le nombre de parts et les règles propres à la CSG. Voir section 12. |

Ces pourcentages ne sont pas interchangeables. Un foyer peut atteindre une tranche à 30 % sans que 30 % de ses pensions soient prélevés chaque mois.

Pour déterminer les tranches, le fisc calcule le revenu net imposable après les abattements et déductions applicables, le divise par le nombre de parts, applique le barème à chaque fraction du revenu puis reconstitue l'impôt du foyer, sous réserve des corrections prévues par la loi. Les sections 6 à 9 détaillent ce calcul.

### 2.5. Comment le taux de prélèvement à la source est-il calculé ?

L'administration fiscale calcule le taux à partir des informations déclarées. Dans le cas simplifié d'un foyer dont les seuls revenus sont des pensions ordinaires imposables, sans cas particulier, on peut résumer le calcul du taux commun du foyer ainsi :

```text
Taux de PAS du foyer (%) = impôt après décote éventuelle,
                           avant réductions et crédits d'impôt
                           / total des pensions nettes fiscales
                             avant l'abattement fiscal de 10 %
                           × 100
```

Le numérateur tient compte du barème, du quotient familial, des abattements et des règles applicables. Le dénominateur correspond à la base sur laquelle les caisses effectuent la retenue, sans soustraire l'abattement fiscal de 10 % une deuxième fois.

Exemple purement arithmétique : si les pensions nettes fiscales annuelles du foyer s'élèvent à 50 000 € et que l'impôt retenu pour calculer le taux est de 4 000 €, le taux commun est de 8,0 %. Les montants sont fictifs et ne sont pas le résultat d'une simulation du barème 2027.

Le calcul réglementaire comporte des ajustements pour les revenus qui ne relèvent pas du PAS, certains crédits d'impôt et les cas de taux nul. Le taux est arrondi au dixième de point. Le rapport ci-dessus ne permet pas de retrouver exactement un taux individualisé.

**Pour un couple marié ou pacsé imposé en commun :** depuis le 1er septembre 2025, le taux individualisé est appliqué par défaut. Chaque conjoint peut avoir un taux différent en fonction de ses revenus. Il reste possible d'opter pour un taux commun. Ce choix modifie la répartition des retenues entre conjoints, mais non le montant définitif de leur impôt commun à revenus et situation identiques.

Le taux réellement appliqué figure sur le bulletin de pension. Les taux courants et futurs, ainsi que l'historique des prélèvements et des transmissions aux caisses, peuvent être consultés sur impots.gouv.fr, dans l'espace particulier, rubrique « Gérer mon prélèvement à la source ».

### 2.6. Peut-on modifier le taux pour anticiper ?

Oui. Une actualisation du PAS peut être demandée lorsque les revenus, les charges ou la situation du foyer changent. Il ne s'agit pas de choisir librement une nouvelle tranche d'imposition ni de négocier l'impôt définitif.

Sur [impots.gouv.fr](https://www.impots.gouv.fr/) :

1. Se connecter à son espace particulier.
2. Ouvrir « Gérer mon prélèvement à la source ».
3. Choisir « Actualiser suite à une hausse ou une baisse de vos revenus ».
4. Renseigner une estimation sincère des revenus et charges de l'ensemble de l'année concernée, puis contrôler le résultat proposé par l'administration avant de valider.

Une hausse est possible sans condition d'écart minimal. Une baisse n'est autorisée que si le montant estimé du PAS diminue de plus de 5 % par rapport à celui qui serait dû sans actualisation. Il ne s'agit pas d'une diminution de cinq points du taux.

Le nouveau taux est généralement pris en compte par les caisses dans un délai de un à trois mois. Une modulation est en principe valable jusqu'à la fin de l'année civile (le taux issu de la déclaration peut, notamment en cas de modulation à la hausse, s'y substituer s'il est supérieur). Elle doit au besoin être renouvelée pour l'année suivante. Pour 2027, l'actualisation peut être demandée à partir de fin novembre 2026, selon la documentation de la DGFiP.

**Attention :** actualiser en 2027 agit sur les prélèvements des revenus de 2027. Cela ne modifie pas les sommes déjà retenues en 2026 et ne supprime pas le solde éventuellement dû au titre de 2026. Pour anticiper ce dernier, il est possible de prévoir une réserve sur son budget.

Le simulateur de ce dépôt ne calcule pas le taux officiel de PAS, ni le taux à demander à l'administration. Ne pas ajouter directement le montant de la hausse d'impôt calculée par le programme, en euros, au taux affiché sur son bulletin, en pourcentage. En cas de doute, utiliser les services officiels ou contacter son service des impôts.

### 2.7. Pension brute, pension nette et pension nette imposable

Ces montants répondent à des questions différentes. Sur un bulletin de pension, le brut correspond au montant avant retenues. Le net fiscal (ou net imposable) tient compte des retenues fiscalement déductibles, mais pas des retenues non déductibles, ni du PAS.

Exemple fictif d'une pension mensuelle de 3 000 € bruts, entièrement soumise aux prélèvements sociaux au taux normal et sans autre retenue :

| Élément | Calcul | Montant mensuel |
| --- | --- | ---: |
| Pension brute | | 3 000,00 € |
| CSG déductible | 3 000 × 5,9 % | −177,00 € |
| CSG non déductible | 3 000 × 2,4 % | −72,00 € |
| CRDS | 3 000 × 0,5 % | −15,00 € |
| CASA | 3 000 × 0,3 % | −9,00 € |
| **Total des retenues sociales** | | **−273,00 €** |
| Net avant PAS | 3 000 − 273 | 2 727,00 € |
| **Net fiscal avant abattement de 10 %** | 3 000 − 177 | **2 823,00 €** |
| PAS (taux fictif de 8 %) | 2 823 × 8 % | −225,84 € |
| **Net effectivement versé** | 2 727 − 225,84 | **2 501,16 €** |

La CSG non déductible, la CRDS et la CASA diminuent la somme reçue mais ne diminuent pas ici le montant imposable. C'est pourquoi le net fiscal est supérieur au net avant impôt. D'autres cotisations ou éléments de pension peuvent intervenir dans des situations particulières.

Si ces montants restent stables douze mois :

| Montant annuel | Valeur | Utilisation dans le programme |
| --- | ---: | --- |
| Brut | 36 000,00 € | Module facultatif des prélèvements sociaux, pour l'année 2027 |
| Net avant PAS | 32 724,00 € | Non demandé |
| Net fiscal avant abattement de 10 % | 33 876,00 € | Calcul principal de l'impôt, pour l'année 2026 |
| PAS | 2 710,08 € | Estimation facultative du solde, pour l'année 2026 |
| Net effectivement versé | 30 013,92 € | Non demandé |

Cet exemple n'assimile pas les revenus réels des deux années : il faut recueillir les montants de l'année demandée pour chaque saisie. En présence de plusieurs pensions, additionner les montants de même nature pour chaque déclarant. Pour les données annuelles réelles, utiliser les attestations fiscales des caisses, les montants préremplis vérifiés et les prélèvements effectivement réalisés. Ne pas multiplier arbitrairement un bulletin par douze lorsque les montants varient au cours de l'année.

L'abattement de 10 % sur les pensions est une déduction fiscale, pas une retenue sur la pension. Il intervient dans le calcul annuel de l'impôt et est pris en compte dans le calcul du taux de PAS. Le montant prérempli des pensions, avant abattement, ne doit donc pas être diminué de 10 % avant sa saisie dans le simulateur.

### 2.8. Conséquences de la réforme étudiée par ce programme

Si le nouveau plafond de l'abattement s'applique aux revenus 2026, il affectera leur impôt définitif calculé en 2027. Les prélèvements opérés en 2026 ont généralement été établis avec des taux ne tenant pas encore compte de cette réforme. Il peut donc en résulter un complément en 2027.

Le nouveau calcul peut aussi se répercuter sur le taux de PAS normalement actualisé en septembre 2027. Les deux conséquences sont distinctes : le solde régularise 2026, le taux actualisé s'applique aux pensions de 2027.

Le montant annuel supplémentaire calculé par le simulateur correspond à une comparaison entre scénarios, pas nécessairement au solde à payer. L'équivalent mensuel affiché est une moyenne budgétaire ; ce n'est ni une nouvelle retenue garantie sur chaque pension, ni une échéance de paiement. La section 11 permet d'estimer le solde en renseignant les prélèvements 2026 réellement payés.

Enfin, les règles concernant les revenus perçus en 2027 devront être confirmées pour l'impôt établi en 2028. Le programme conserve son objectif initial : mesurer l'impact de la réforme de l'abattement envisagée pour l'impôt 2027, non se substituer à l'ensemble des services fiscaux.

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

### Détail du calcul par tranche (nouveauté 0.9.2)

Le compte-rendu affiche automatiquement, pour chaque scénario fiscal retenu :

- le revenu net imposable du foyer, le nombre de parts et le revenu imposable par part (quotient familial) ;
- le taux de la dernière tranche atteinte par ce quotient ;
- la fraction du revenu par part taxée à chacun des cinq taux, l'impôt correspondant par part et pour le foyer ;
- la multiplication par le nombre de parts, le plafonnement éventuel du quotient familial, la décote, les réductions, le seuil de mise en recouvrement, les crédits et l'impôt net.

Aucune nouvelle saisie n'est nécessaire. L'impôt est commun au foyer en cas d'imposition commune ; il n'est pas réparti artificiellement par déclarant, contrairement aux cotisations sociales.

#### Exemple fictif : couple, deux parts, 65 000 € de revenu net imposable

Quotient familial : 65 000 / 2 = 32 500 €. Barème du PLF 2027, sans correction de quotient familial, décote, réduction ni crédit.

| Tranche marginale | Fraction par part | Calcul de l'impôt par part | Impôt correspondant au foyer |
| ---: | ---: | ---: | ---: |
| 0 % | 11 855 € | 11 855 × 0 % = 0 € | 0 € |
| 11 % | 18 375 € | 18 375 × 11 % = 2 021,25 € | 4 042,50 € |
| 30 % | 2 270 € | 2 270 × 30 % = 681,00 € | 1 362,00 € |
| 41 % | 0 € | 0 € | 0 € |
| 45 % | 0 € | 0 € | 0 € |
| Total | 32 500 € | 2 702,25 € | 5 404,50 € |

L'impôt brut du foyer est arrondi à 5 405 €. Le taux de la dernière tranche atteinte est de 30 %, mais seule une fraction des revenus est taxée à ce taux. Lorsque le quotient familial est plafonné, le taux marginal effectif peut différer du taux de la tranche affichée. Les totaux sont calculés avant arrondi des montants affichés.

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

## 12. Estimation facultative des prélèvements sociaux par déclarant (nouveauté 0.9.1)

Après le compte-rendu fiscal, le programme propose d'afficher les retenues sociales moyennes pour chaque déclarant séparément. Pour une imposition commune, il affiche donc deux tableaux.

Pour chacun, renseigner :

- le total **brut annuel** des pensions ordinaires 2027, avant cotisations sociales et prélèvement à la source (estimation si l'année n'est pas terminée) ;
- le taux **total** de CSG applicable à ces pensions : 0 %, 3,8 %, 6,6 % ou 8,3 %. Le taux doit être vérifié auprès de la caisse de retraite ou sur un bulletin de pension. Si le taux 2026 est utilisé, on suppose qu'il restera identique en 2027.

| Contribution | Exonéré | Taux réduit | Taux médian | Taux normal |
| --- | ---: | ---: | ---: | ---: |
| CSG déductible | 0 % | 3,8 % | 4,2 % | 5,9 % |
| CSG non déductible | 0 % | 0 % | 2,4 % | 2,4 % |
| CRDS | 0 % | 0,5 % | 0,5 % | 0,5 % |
| CASA | 0 % | 0 % | 0,3 % | 0,3 % |
| Total (4 retenues) | 0 % | 4,3 % | 7,4 % | 9,1 % |

Le total de CSG (déductible + non déductible) est également affiché comme sous-total. Il n'est pas ajouté une seconde fois.

Calcul de chaque retenue :

```text
moyenne mensuelle = pension brute annuelle × taux en pourcentage / 100 / 12
```

### Exemple fictif : deux déclarants au taux normal

| Retenue moyenne mensuelle | Déclarant 1 (36 000 € bruts/an) | Déclarant 2 (24 000 € bruts/an) |
| --- | ---: | ---: |
| CSG déductible (5,9 %) | 177,00 € | 118,00 € |
| CSG non déductible (2,4 %) | 72,00 € | 48,00 € |
| CRDS (0,5 %) | 15,00 € | 10,00 € |
| CASA (0,3 %) | 9,00 € | 6,00 € |
| **Total mensuel moyen** | **273,00 €** | **182,00 €** |
| Total annuel estimé | 3 276,00 € | 2 184,00 € |

Le module n'établit pas le taux par calcul du revenu fiscal de référence (RFR) et ne gère pas les changements de taux en cours d'année, les rappels, les cotisations maladie spécifiques ni les autres retenues. Il suppose des pensions intégralement soumises au taux choisi ; les taux 2027 sont estimés à législation constante. Les résultats sont des moyennes annuelles, non des montants exacts prélevés à chaque échéance.

**Important :** les pensions nettes imposables 2026 renseignées pour le calcul de l'impôt et les pensions brutes 2027 du module social sont deux données indépendantes. La CSG déductible est déjà prise en compte dans le net fiscal : ne jamais déduire une seconde fois les cotisations calculées ici. Ce module n'affecte ni l'impôt calculé ni le solde de régularisation.

## 13. Organisation du programme

Les valeurs fiscales sont centralisées dans la structure `Regles`. Les principales fonctions sont :

| Fonction | Rôle |
| --- | --- |
| `abattement_pensions()` | Minimum individuel, taux de 10 % et plafond du foyer |
| `detail_tranches()` | Décomposition du quotient familial par tranches, utilisée à la fois pour le calcul et le compte-rendu |
| `impot_progressif()` | Calcul par tranches du quotient familial |
| `afficher_detail_impot()` | Détail du barème et des corrections jusqu'à l'impôt net |
| `calcul()` | Calcul complet d'un scénario fiscal |
| `afficher()` | Comparaison des scénarios, variation et solde facultatif |
| `prelevements_sociaux()` | Retenues sociales mensuelles moyennes sur le brut annuel |
| `afficher_prelevements_sociaux()` | Tableau facultatif distinct pour chaque déclarant |
| `main()` | Dialogue avec l'utilisateur |

Les calculs décimaux utilisent `decimal.Decimal`, plutôt que les nombres flottants binaires. Les arrondis intermédiaires sont effectués à l'euro selon une méthode explicite ; ils peuvent différer de certains arrondis de la DGFiP.

Aucune donnée saisie n'est enregistrée par le programme, et aucun appel réseau n'est effectué.

## 14. Tests intégrés

```bash
python3 simulateur_fiscal_2027.py --tests
```

Sous Windows : `py -3 simulateur_fiscal_2027.py --tests`.

Vingt-deux tests automatiques ont été exécutés avec succès sous Python 3.12. Ils couvrent notamment :

- le plafond commun aux pensions et les minima individuels ;
- l'application du barème progressif et le quotient familial ;
- la décomposition détaillée des tranches, le seuil exact et le revenu nul ;
- la décote, les réductions et crédits, le seuil de mise en recouvrement ;
- l'abattement lié à l'âge, y compris pour un couple ;
- le scénario de protection ;
- les quatre régimes de prélèvements sociaux et la validation du brut ;
- la non-diminution de l'impôt simulé du fait de l'abaissement du plafond dans une série de cas.

Une simulation interactive d'un couple avec les deux tableaux de retenues sociales a également été réalisée. Ces tests vérifient le comportement mathématique du programme, pas la validation réglementaire par l'administration fiscale.

## 15. Périmètre et limites

Le simulateur est conçu pour les retraités fiscalement domiciliés en France métropolitaine, dont les pensions ordinaires sont imposées au barème progressif et dont la situation familiale est stable.

Il n'est pas un calculateur universel. Ne sont notamment pas pris en charge :

- détermination automatique des taux sociaux à partir du RFR, autres contributions sociales et cotisations spécifiques ; le module facultatif se limite aux quatre retenues décrites en section 12 ;
- revalorisation future des pensions et impôt sur les revenus perçus en 2027 ;
- pensions d'invalidité, pensions alimentaires perçues, rentes viagères à titre onéreux, régimes particuliers et versements en capital ;
- revenus étrangers, non-résidents, territoires d'outre-mer ;
- revenus imposés au PFU, revenus exceptionnels, système du quotient, déficits particuliers ;
- plafonds et avantages spécifiques du quotient familial ;
- contributions sur les hauts revenus (le programme interrompt la simulation au-delà de seuils indicatifs ; le RFR légal peut être différent du revenu saisi) ;
- cas particuliers liés au changement de foyer entre 2025 et 2026 ;
- calcul des plafonds propres aux dépenses ouvrant droit à réductions ou crédits.

Une révision après promulgation et publication de la documentation fiscale 2027 est indispensable. Les données dérivées par indexation et la portée de l'exception de l'article 3 pourront alors être validées, et des comparaisons avec le simulateur officiel seront à réaliser.

## 16. Sources officielles

Sources fiscales consultées les 18 et 19 décembre 2026 :

- [Assemblée nationale — adoption en lecture définitive du PLF 2027](https://www.assemblee-nationale.fr/dyn/actualites-accueil-hub/adoption-du-plf-2027-apres-le-rejet-de-deux-motions-de-censure-deposees-suite-a-l-engagement-de-la-responsabilite-du-gouvernement-49-al.3-en-lec).
- [Service Public — CSG et CRDS sur les pensions](https://www.service-public.gouv.fr/particuliers/vosdroits/F2971) : taux et fraction déductible.
- [Service des retraites de l'État — prélèvements sociaux et exonérations](https://retraitesdeletat.gouv.fr/retraite/le-paiement-de-ma-retraite/les-prelevements-sociaux-et-les-exonerations) : assiette brute et taux.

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

### Prélèvement à la source et lecture des pensions (section 2)

- [DGFiP — avis d'impôt et régularisation](https://www.impots.gouv.fr/particulier/lavis-dimpot-sur-les-revenus).
- [DGFiP — actualisation automatique du taux en septembre](https://www.impots.gouv.fr/particulier/questions/mon-taux-de-prelevement-la-source-ete-modifie-en-septembre-2020-sans-que).
- [DGFiP — calcul du taux de PAS (documentation du simulateur officiel 2026)](https://simulateur-ir-ifi.impots.gouv.fr/calcul_impot/2026/taux/taux_pas.php).
- [DGFiP — différents types de taux de PAS](https://www.impots.gouv.fr/particulier/questions/comment-gerer-mon-prelevement-la-source).
- [DGFiP — augmenter son taux](https://www.impots.gouv.fr/particulier/questions/comment-puis-je-augmenter-mon-taux-de-prelevement-la-source).
- [DGFiP — diminuer son taux](https://www.impots.gouv.fr/particulier/questions/comment-puis-je-diminuer-mon-taux-de-prelevement-la-source-jusqua-quand-ce).
- [DGFiP — calendrier de paiement du solde](https://www.impots.gouv.fr/particulier/questions/jai-recu-mon-avis-dimpot-et-constate-une-somme-payer-quand-et-comment-devrais).
- [DGFiP — remboursement de l'impôt](https://www.impots.gouv.fr/particulier/questions/sur-mon-avis-dimpot-jai-droit-un-remboursement-que-dois-je-faire-pour-lobtenir).
- [Service des retraites de l'État — prélèvement à la source et montant imposable de la pension](https://retraitesdeletat.gouv.fr/retraite/la-fiscalite-de-ma-retraite/le-prelevement-a-la-source-de-limpot-sur-le-revenu).
- [BOFiP — assiette de la retenue à la source](https://bofip.impots.gouv.fr/bofip/11249-PGP.html/identifiant%3DBOI-IR-PAS-20-10-10-20190903).

## 17. Attribution

Programme, tests et documentation réalisés par **ChatGPT (OpenAI)**, pour faciliter la compréhension et la simulation des conséquences fiscales du projet de loi chez les retraités.

La transparence des hypothèses et la possibilité de vérifier les calculs priment sur une précision apparente. Cette version est destinée à être relue, testée et actualisée lorsque les textes définitifs seront disponibles.
