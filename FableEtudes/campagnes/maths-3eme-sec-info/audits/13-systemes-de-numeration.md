# Audit — `13-systemes-de-numeration` (2026-12-26)

Auditeur indépendant. 34 questions re-résolues par script sans les clés (5 quiz, 7 pratique, 8 boss, 7 révision, 7 défi) : **34/34 clés justes**, une seule option juste à chaque fois, bases inconnues cherchées de façon exhaustive (solution unique). Tous les exemples, tables, pièges et `::: verifie` du cours refaits par script : **aucune erreur de calcul**.

**0 BLOCKER · 2 MAJOR · 6 MINOR**

## MAJOR

### M1 — `cours.md`, section « Écrire un nombre en base a » : l'exposant n'est jamais distingué d'une puissance
Le manuel a une barre qui lève l'ambiguïté ; ici elle est absente. (10)ᵃ, (11)ᵃ, (121)ᵃ se lisent littéralement « 10 puissance a », et le cours emploie dans les mêmes phrases aⁿ et a². Le chapitre pose même des équations de cette forme (boss 8, défi 4). À dire une fois dans le cours.

- ancien : `Le compteur affiche donc les trois coefficients de 453 : (705)ʰᵘⁱᵗ, qu'on lit « sept, zéro, cinq en base huit ».`
- nouveau : `Le compteur affiche donc les trois coefficients de 453 : (705)ʰᵘⁱᵗ, qu'on lit « sept, zéro, cinq en base huit ». Le petit mot en haut est le nom de la base, pas une puissance : (10)ᵃ se lit « un, zéro en base a », et non « 10 puissance a ». À la main, on trace aussi une barre au-dessus des chiffres.`

Et `02-boss.json` n° 8 :
- ancien : `Une base a vérifie l'égalité suivante.\n(13)ᵃ × (24)ᵃ = (334)ᵃ\nDéterminer a.`
- nouveau : `Dans l'égalité suivante, les trois nombres sont écrits en base a.\n(13)ᵃ × (24)ᵃ = (334)ᵃ\nDéterminer a.`

### M2 — Quasi-doublons du voisin publié `informatique-bac-info/05b`
Même tâche, autres nombres.

**a) `01-pratique.json` n° 4** ((1101011)ᵈᵉᵘˣ → base huit) ↔ 05b boss 2 (1101101 → octal) et quiz 3. Remplacer par :
- type `numeric`, difficulté 1, réponse **11**
- énoncé : `Sans passer par la base dix, trouver combien de chiffres compte l'écriture en base deux de (2035)ʰᵘⁱᵗ.`
- explication : `On éclate chaque chiffre en bloc de trois : 2 donne 010, 0 donne 000, 3 donne 011 et 5 donne 101. Le zéro de tête s'efface : (10000011101)ᵈᵉᵘˣ, soit 2 + 3 × 3 = 11 chiffres. Compter 12 garde le zéro de tête ; les zéros intérieurs, eux, restent.`

**b) `03-revision.json` n° 4** ((2535)ʰᵘⁱᵗ → base seize) ↔ 05b défi 6 (1273 octal → hexadécimal par le binaire) ; c'est aussi la tâche inverse du boss 1. Remplacer par :
- type `numeric`, difficulté 2, réponse **6**
- énoncé : `Un chiffre est effacé dans l'égalité suivante.\n(1□3)ʰᵘⁱᵗ = (73)ˢᵉⁱᶻᵉ\nQuel chiffre faut-il écrire à la place de □ ?`
- explication : `On éclate (73)ˢᵉⁱᶻᵉ en blocs de quatre : 0111 0011, soit 1110011. Par blocs de trois depuis la droite : 1 · 110 · 011, c'est-à-dire 1, 6 et 3. Le chiffre effacé est 6. Contrôle : 64 + 48 + 3 = 115 = 7 × 16 + 3.`

Les étiquettes retirées restent portées ailleurs (groupement par la gauche : quiz 4, boss 1 et 4) : `coursePitfalls` est inchangé.

Proches mais acceptables (gestes de base du programme) : pratique 5 ↔ 05b pratique 2 ; révision 6 ↔ 05b examen 2019 n° 2 ; boss 6 ↔ 05b défi 1. Aucun quasi-doublon avec les chapitres 11 et 12.

## MINOR

**m1 — `cours.md`, « Multiplier en base a », `::: propriete`** : la règle oublie d'ajouter la retenue, que l'exemple utilise pourtant (6 × 3 + 3).
- ancien : `Pour chaque produit, on écrit le reste de sa division par a et on retient le quotient.`
- nouveau : `À chaque produit, on ajoute la retenue précédente ; on divise le total par a, on écrit le reste et on retient le quotient.`

**m2 — `cours.md`, « divisions successives », `::: verifie`** : 300 → 12C, mêmes nombres et même réponse que 05b boss 4.
- ancien : `Écris 300 en base seize.`
- nouveau : `Écris 428 en base seize.`
- ancien : `300 = 16 × 18 + 12, et 12 s'écrit C. Puis 18 = 16 × 1 + 2, et 1 < 16. En remontant : 300 = (12C)ˢᵉⁱᶻᵉ.`
- nouveau : `428 = 16 × 26 + 12, et 12 s'écrit C. Puis 26 = 16 × 1 + 10, et 10 s'écrit A ; enfin 1 < 16. En remontant : 428 = (1AC)ˢᵉⁱᶻᵉ.`

**m3 — `04-defi.json` n° 7** : le seul chiffre des unités donne la clé (une seule option finit par F), et 4BB ne correspond à aucune erreur précise.
- option b, ancien : `4BB` → nouveau : `43F`
- explication, ancien : `4BB se trompe sur le dernier chiffre (D × B se termine par F)` → nouveau : `43F oublie la retenue 8 dans 2D × B (16F au lieu de 1EF)`

**m4 — `02-boss.json` n° 7** : même défaut, une seule option finit par 6.
- option a, ancien : `1102` → nouveau : `1666`
- explication, ancien : `L'écriture 1102 est le produit en base dix, 1610 pose tout` → nouveau : `L'écriture 1666 oublie les retenues des produits (246 + 1420), 1610 pose tout`

**m5 — `03-revision.json` n° 2** : le nombre 200 et son écriture 310 sont aussi dans le boss 3 (option et explication) ; de plus « quelle somme doit-on former » convient aussi au distracteur 2×8² + 8×8 + 8, qui vaut 200. Reprendre le terme du cours et changer le nombre :
- énoncé : `Quel est le développement de 346 suivant les puissances de 8 ?`
- a : `4×8² + 11×8 + 2` · b (clé) : `5×8² + 3×8 + 2` · c : `5×8³ + 3×8² + 2×8` · d : `2×8² + 3×8 + 5` (étiquettes inchangées)
- explication : `346 = 8×43 + 2, puis 43 = 8×5 + 3, et 5 < 8 : 346 = 5×8² + 3×8 + 2. La somme 4×8² + 11×8 + 2 vaut bien 346, mais son coefficient 11 n'est pas strictement plus petit que 8. 5×8³ + … décale les puissances et 2×8² + 3×8 + 5 range les restes dans l'ordre du calcul.`

**m6 — `04-defi.json` n° 3** : (xy) se lit aussi « x fois y ».
- ancien : `sont tels que le nombre écrit (xy) en base sept s'écrit (yx) en base cinq.`
- nouveau : `sont tels qu'un même nombre s'écrit avec les chiffres x puis y en base sept, et avec les chiffres y puis x en base cinq.`

## Points demandés

- **Notation à 375 px : lisible, à garder** (avec M1). Rendu fait avec le vrai moteur de leçon (`renderLesson`), le découpage des formules des questions (`splitMathRuns`) et les polices de l'app ; la mise en page des cartes de question est approchée. « huit », « seize », « deux » et « a » se lisent sans zoom, dans le cours, les tables et les options ; aucun débordement horizontal. La barre combinante a été essayée : elle change de police, se décale et touche l'exposant ; à écarter. Pas de notation de remplacement nécessaire.
- **Soustraction absente : acceptable.** Le manuel n'en a qu'un calcul (ex. 10.2), sans méthode ; le chapitre ne la teste nulle part, donc rien n'est testé sans être enseigné.
- **Figure : juste** (453 = 8 × 56 + 5 ; 56 = 8 × 7 + 0 ; sens de lecture correct), rien de coupé, légende conforme.
- **Programmes** : celui du cours vérifié en équivalent Python pour q de 0 à 1999 (q = 0 donne « 0 »), ord('A') → 1000001 ; celui du boss 3 affiche 013. Pas d'exécution sous un compilateur Pascal.
- **Bornes ⛔** respectées ; erreurs imprimées du manuel (F × 4 = 4C, 3 → 101) non reprises.
- **Gates** : `content:check`, `content:qa:strict` (rien sur ce chapitre), `content:figures:check`, `content:tranche --strict-lessons` verts ; clé la plus longue 0/20.

## Verdict

**À corriger puis publiable** : aucune clé fausse ; appliquer M1 et M2, les MINOR dans la même passe, puis contre-vérifier les questions réécrites (pratique 4, révision 2 et 4, boss 7, défi 7).

## Contre-vérification

Commit relu : `059e06f36` (2026-12-26). Seuls les endroits modifiés ont été repris.

- **M1, M2, m1 à m6 : tous appliqués**, textes conformes aux corrections demandées.
- **Recalcul par script** : pratique 4 → 11 ; révision 2 → 5×8² + 3×8 + 2 ; révision 4 → 6 (seul chiffre possible de 0 à 7) ; boss 7 → 2116 ; boss 8 → 8 (seule base possible) ; défi 3 → 17 (seul couple : x = 2, y = 3) ; défi 7 → 4BF ; `::: verifie` 428 → 1AC. Toutes les clés sont justes et uniques.
- **Erreurs citées, refaites** : boss 7 : 1666 (246 + 1420 en base huit), 1610 (46 × 35 en base dix), 460 (276 + 162 sans décalage) ; défi 7 : 43F (16F + 2D0), 21C (1EF + 2D), 1215 (valeur décimale) ; révision 2 : 4×8² + 11×8 + 2 vaut bien 346, les deux autres viennent du décalage et de l'ordre des restes. Chacune redonne son distracteur.
- **Doublons** : recherche par script dans les énoncés de tous les sujets de maths, d'informatique et de technologie (bases, binaire, octal, hexadécimal, chiffre effacé, nombre de chiffres), puis `grep -r` de la numération octale sur tout le corpus. Aucun quasi-doublon des questions remplacées. Les plus proches, de tâche différente : pratique 4 ↔ 05b examen 2009 n° 1 (nombre de bits de 32, donné en décimal) ; révision 2 ↔ 05b défi 2 (écriture de 1000 en base 8, sans développement à choisir). Aucun chiffre effacé à retrouver ailleurs.
- **Gates** : `content:check`, `content:qa:strict` (rien sur ce chapitre) et `content:tranche --strict-lessons` verts ; clé la plus longue 0/18, positions 5/6/3/4.

**Verdict : publiable.** Aucun point ouvert, aucun nouveau défaut.
