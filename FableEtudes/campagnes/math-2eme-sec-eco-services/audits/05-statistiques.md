# Audit : 05-statistiques

34 questions re-résolues à l'aveugle (23 QCM, 7 numériques, 2 multi, 1 association, 1 remise en ordre) : 34 clés justes. Toutes les options testées, une seule juste par QCM. Explications, exemples, tableaux et `::: verifie` du cours recalculés : aucun écart. Quartiles : partout la règle de L'essentiel p.81. 10 figures recalculées et regardées : conformes, aucune fuite.

Bilan : 0 BLOCKER, 4 MAJOR, 2 MINOR, tous corrigés. Les 4 questions réécrites ont été recalculées par script.

| Gravité | Fichier                     | Défaut                                                                                                                | Ancien → nouveau                                                                                                                                                  |
| ------- | --------------------------- | --------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| MAJOR   | 01-pratique n° 1            | Rejeu du `::: verifie` « des données en désordre » (=QUARTILE(… ; 2) sur une liste non rangée)                        | Valeur affichée, 85 → effet d'une faute de frappe sur le maximum (125 devient 1 250) : lesquels changent ? Clé d, « La moyenne et l'écart type »                  |
| MAJOR   | 01-pratique n° 3            | Rejeu de la propriété X̄ = f₁x₁ + … (60 % à 10 DT, 40 % à 20 DT), et moyenne de trop                                   | Addition moyenne, 7,8 DT → étendue : retrouver le maximum (57), ajouter une valeur, nouvelle étendue. Clé 58 DT                                                   |
| MAJOR   | 03-revision n° 3            | `::: verifie` « deux groupes de magasins » en sens inverse ; même tâche que math-2eme-sec-sciences-info/19, boss n° 6 | Recette à atteindre, 700 → dépense moyenne par client, effectifs à construire (jours × clients). Clé c, 46 DT. Porte toujours le piège de la moyenne des moyennes |
| MAJOR   | 03-revision n° 2            | Association formule ↔ nom : c'est le tableau du cours                                                                 | Formule ↔ propriété du résultat (× 40 donne le total, nul si tout est égal, 20/20, 30/10) ; salaires tous différents ; d1 → d2                                    |
| MINOR   | cours.md, série statistique | L'exemple « un moyen de paiement » donnait la clé du quiz n° 1                                                        | « un moyen de transport » (exemple du manuel)                                                                                                                     |
| MINOR   | cours.md, classes inégales  | « histogramme » employé sans être décrit                                                                              | « un **histogramme** (un rectangle par classe) qui ne trompe pas »                                                                                                |

## Point signalé : la moyenne sous plusieurs formes

Restent l'âge (défi n° 1), les cadres (défi n° 3), la valeur effacée (défi n° 4) et la hausse par Q₁ (boss n° 4). Gestes distincts : variation d'une somme, seuil, deux inconnues dont une par la médiane, total des hausses. La recette à atteindre, qui refaisait l'âge, a disparu.

## Laissé en l'état

- Médiane inversée deux fois (pratique n° 4, défi n° 4) : le défi y ajoute la moyenne.
- Défi n° 2 et n° 5, révision n° 5 : trois interpolations, avec trois suites différentes.
