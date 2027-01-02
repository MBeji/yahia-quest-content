# Audit : 06-denombrement-simulation

34 questions re-résolues à l'aveugle (23 QCM, 7 numériques, 2 multi, 1 association, 1 remise en ordre), chaque dénombrement par énumération complète : 34 clés justes. Toutes les options testées, une seule juste par QCM. Graphes relus depuis les coordonnées des figures. Cours recalculé : aucun écart. 9 figures regardées : conformes, aucune fuite. Ordre, répétition et objets distincts : précisés partout où il le faut.

Bilan : 0 BLOCKER, 5 MAJOR, 1 MINOR, tous corrigés. Les questions réécrites ont été recalculées par script.

| Gravité | Fichier                    | Défaut                                                                                             | Ancien → nouveau                                                                                                                       |
| ------- | -------------------------- | -------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| MAJOR   | 02-boss n° 1               | Rejeu de l'exemple des huit zones et de son `::: verifie` (mêmes données, même suite, pourcentage) | Part d'un seul service, 48 % → recette à partir des zones « aucun, exactement deux, trois ». Clé c, 10 050 DT                          |
| MAJOR   | 03-revision n° 4           | Rejeu de la propriété « on ajoute les n doubles » (glaces), avec un prix                           | Coût d'une boîte, 6,6 DT → somme des nombres inscrits sur les dominos de 0 à 4 (ex. 19 du manuel). Clé c, 60                           |
| MAJOR   | 03-revision n° 6           | Doublon confirmé de 01-pourcentages, boss n° 2 (part d'un groupe, reste, taux)                     | Retards en point relais, 20 % → plus petit effectif commun possible (65 et 50 sur 80). Clé c, 35                                       |
| MAJOR   | 04-defi n° 3               | Rejeu de l'exemple « Le centre est inconnu » (x au centre, somme des zones)                        | Exactement deux cartes, 30 → total de contrats, avec « au moins deux » et une zone vide à traduire. Clé 210                            |
| MAJOR   | 04-defi n° 4, chapter.json | Le libellé de math.prob.reunion-intersection-non-retranchee écrit A ∩ B, absent du cours           | Étiquette → math.prob.denombrement-cas-comptes-plusieurs-fois (les deux gagnants sont comptés deux fois) ; retirée de `coursePitfalls` |
| MINOR   | 04-defi n° 2               | « n premières lettres de l'alphabet » : le distracteur 37 s'éliminait seul (26 lettres)            | « une couleur, prise parmi n couleurs », énoncé et explication                                                                         |

## Laissé en l'état

- Boss n° 6 : part du même cumul que l'exemple « Cumuler deux séries », en sens inverse. Trois étapes de plus (fréquences → sorties, différence, quotient), et il porte seul le piège de la moyenne des fréquences.
- Boss n° 3 : finit comme le `::: verifie` des poignées de main, après le coût, la phase finale et les deux groupes.
- Lettres de clé : a 5, b 3, c 9, d 6. Options mélangées à l'affichage.
