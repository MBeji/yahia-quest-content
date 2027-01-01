# Audit : 10-regionnement-optimisation

34 questions re-résolues à l'aveugle (22 QCM, 9 numériques, 1 multi, 1 association, 1 remise en ordre) : 34 clés justes. Chaque optimum vérifié par énumération complète des couples entiers, unicité comprise. « Entiers » est écrit partout où la réponse en dépend, « réels » au boss n° 5. Cours recalculé : aucun écart (savonnerie 195 et 270, menuisier 370, cantine 250 et 260, chute 0,1 m, huit commandes). 15 figures regardées : conformes, aucune fuite.

Bilan : 0 BLOCKER, 4 MAJOR, 2 MINOR, tous corrigés. Questions et exemples réécrits : énumérés par script.

| Gravité | Fichier          | Défaut                                                                                             | Ancien → nouveau                                                                                                                                                                                              |
| ------- | ---------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| MAJOR   | cours, résumé    | Section « Rendre un bénéfice maximal » de 67 lignes                                                | Coupée en deux sections complètes de 50 lignes au plus : croisement entier (savonnerie), puis croisement non entier (menuisier), avec son piège, sa méthode et son `::: verifie` ; une puce de plus au résumé |
| MAJOR   | 02-boss n° 2     | Rejeu de l'exemple du menuisier (croisement non entier, arrondi, voisin meilleur, multiples de 10) | → nombre de productions maximales quand la droite de bénéfice est parallèle à une frontière, cas limite jamais testé. Clé c, 4                                                                                |
| MAJOR   | 02-boss n° 6     | Rejeu de l'exemple de la cantine (deux « au moins », deux stocks, coût minimal)                    | Coût minimal → prix du petit camion au-dessous duquel le choix change. Clé 105 DT                                                                                                                             |
| MAJOR   | 03-revision n° 8 | Rejeu du menuisier : mêmes coefficients 5, 1, 2 et 2, même métier                                  | → imprimeur, avec « strictement moins de catalogues que d'affiches » (x < y). Clé b, 710 DT                                                                                                                   |
| MINOR   | 03-revision n° 1 | Étiquette « une seule équation » sur un cas à trois contraintes                                    | Étiquette retirée                                                                                                                                                                                             |
| MINOR   | cours, menuisier | La droite en tirets de la figure n'était pas expliquée                                             | « La droite en tirets réunit les points qui rapportent 370 DT. »                                                                                                                                              |

## Points signalés

- Le cas limite « droite parallèle à une frontière » a maintenant un exemple chiffré : (15 ; 20) et (30 ; 0), 120 DT.
- math.alg.systeme-verification-partielle : gardée en pratique n° 3 seulement (deux conditions, une seule vérifiée). Son libellé dit « équation » et non « inéquation » : une étiquette propre aux systèmes d'inéquations serait plus juste, à créer dans le registre.

## Laissé en l'état

- Révision n° 5 (barre de 12 m) ressemble à l'exemple de la chute, mais les minimums imposés changent la réponse (20 cm sans eux, 60 cm avec eux).
- Le chapitre a neuf sections, une de plus que la fourchette de la consigne.
