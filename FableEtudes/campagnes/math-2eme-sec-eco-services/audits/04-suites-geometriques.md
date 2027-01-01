# Audit : 04-suites-geometriques

34 questions re-résolues à l'aveugle (23 QCM, 9 numériques, 1 association, 1 multi) : 34 clés justes. Toutes les options testées, une seule juste par QCM. Explications, cours, tableaux, `::: verifie` et résumé recalculés : aucune erreur de calcul. 5 figures recalculées et regardées : conformes, aucune fuite.

Bilan : 0 BLOCKER, 5 MAJOR, 2 MINOR, tous corrigés.

| Gravité | Fichier           | Défaut                                                                                                     | Ancien → nouveau                                                                                                                                      |
| ------- | ----------------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| MAJOR   | 01-pratique n° 5  | L'association redonnait la liste du cours (6 × 2ⁿ⁺¹, 7/4ⁿ, 3²ⁿ, (−1)ⁿ) avec d'autres nombres               | Formule ↔ raison → situation ↔ formule transformée (2ⁿ⁺³ ; 8/2ⁿ ; 2³ⁿ), avec une intruse arithmétique 8 + 2n                                          |
| MAJOR   | 02-boss n° 2      | Rejeu des « modes A et B » et du `::: verifie` des placements ; sixième comparaison de deux évolutions     | Salles de sport (4 ans) → objectif de baisse d'au moins 60 % à raison de 15 % par an, sans valeur de départ : clé 6 ans ; 4 = taux additionnés        |
| MAJOR   | 02-boss n° 5      | Rejeu de « la banque en ligne » : différences, quotients, modèle, prévision                                | Cotes annuelles, prévoir à 6 ans (6 300 DT) → cotes tous les 2 ans, prévoir à 7 ans : q² = 0,64, clé 5 000 DT ; distracteurs 3 400, 4 000 et 5 200 DT |
| MAJOR   | 03-revision n° 5  | Rejeu de l'exemple de l'imprimerie : somme depuis le premier terme                                         | Puits de 5 m → approfondir un puits de 3 m à 6 m : clé 628,992 DT ; 364, 524,160 et 992,992 DT                                                        |
| MAJOR   | 03-revision n° 7  | Rejeu de l'exemple des clients (deux termes, q, recul de 2 pas), plus facile que lui, et classé d3         | « Capital de départ ? » (4 000 DT) → sa valeur à 3 ans, au même taux mais à intérêt simple : clé 4 600 DT ; 4 400, 4 661,500 et 4 830 DT              |
| MINOR   | quiz n° 2         | Le même piège « ce qui reste ou ce qui part » revenait dans quatre questions ; aucune ne lisait une hausse | vₙ₊₁ = 0,88 × vₙ → vₙ₊₁ = 1,03 × vₙ (loyer) : clé 3 % par an ; 30 %, 103 %, 3 % du loyer de départ                                                    |
| MINOR   | cours.md, clients | « la 2e année » notée u₂ alors que le départ est l'année 0                                                 | « au bout de 2 ans », « au bout de 5 ans »                                                                                                            |

## Points de l'auteur

- Comparaisons de deux évolutions : il en reste cinq, de tâches différentes (coût total, lecture de graphique, deux villes à taux constant, hausse fixe à trouver, location ou achat). Le manuel en pose autant.
- 01-pratique n° 6 et 03-revision n° 4 du chapitre 3 : pas un doublon (cas limite q = 0 contre équation du premier degré).

## Laissé en l'état

- quiz n° 4 : même situation que l'imprimerie, mais on y choisit une expression sans rien calculer.
- 04-defi n° 5 : reprend les modes A et B avec l'inconnue inversée. Gardé, car il faut en plus une inégalité et un arrondi au-dessus.
- Plusieurs doublements successifs dans le chapitre (abonnés, vidéos, collecte, millimes) : calculs différents.
