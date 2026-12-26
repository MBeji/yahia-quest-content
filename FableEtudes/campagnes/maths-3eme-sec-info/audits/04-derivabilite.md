# Audit indépendant — 04-derivabilite

Méthode : 33 questions (5 quiz + 28) extraites sans clé ni explication, résolues à la main, contrôlées avec sympy, puis comparées aux clés. Les 10 figures ont été rendues en PNG et regardées, et leurs pentes recalculées depuis les coordonnées SVG. Quasi-doublons : recherche par motifs dans les questions de tous les `content/math-*` (énoncés, options pour certains motifs), et lecture question par question des chapitres « nombre dérivé » des trois autres sections de 3ᵉ et de `math-bac-info/04`. Numéros 1-based.

**Clés : 33/33 conformes à ma résolution.** Une question (quiz n° 3) a cependant un énoncé incomplet : M1.
**Rangement** (pratique n° 4) : pentes −2 < 0 < 1/2 < 2, un seul ordre valide (C, B, D, A).
**Chapitre 5** : aucune fonction dérivée, variation ni extremum n'est exigé. Le nombre dérivé de (f)² et la limite f(h)/g(h) se traitent par la définition.

## BLOCKER

Aucun.

## MAJOR

### M1 — `quiz.json` n° 3, et cours : la continuité manque
« Le quotient tend vers −∞ en 2 » n'entraîne pas que f est continue en 2. Contre-exemple : f(2) = 0, f(x) = 1 si x < 2, f(x) = −1 si x > 2. Le quotient tend vers −∞ des deux côtés, f saute, et l'option d (« f non continue en 2 ») décrit ce cas. Le manuel a la même omission. Dans le cours, elle contredit le piège « si la courbe saute » et le boss n° 1 : pour x² puis 2x + 3, le quotient tend vers +∞ à droite de 1 sans demi-tangente.

- `prompt` ancien : « Le quotient (f(x) − f(2))/(x − 2) tend vers −∞ quand x tend vers 2. Que peut-on dire au point d'abscisse 2 ? »
- `prompt` nouveau : « f est continue en 2, et le quotient (f(x) − f(2))/(x − 2) tend vers −∞ quand x tend vers 2. Que peut-on dire au point d'abscisse 2 ? »
- option d : « Aucune tangente, f non continue en 2 » → « Aucune tangente, f non dérivable en 2 »
- `explanation`, ajouter à la fin : « Ne pas être dérivable n'empêche donc pas d'avoir une tangente. »
- `03-revision.json` n° 3, `prompt` : « Au point d'abscisse x₀, le quotient » → « f est continue en x₀. Au point d'abscisse x₀, le quotient »
- `cours.md`, section Tangente : « Si le quotient (f(x) − f(x₀))/(x − x₀) tend vers +∞ » → « Si f est continue en x₀ et si le quotient (f(x) − f(x₀))/(x − x₀) tend vers +∞ »
- `cours.md`, section Demi-tangentes verticales : « Si (f(x) − f(x₀))/(x − x₀) tend vers +∞ ou −∞ quand » → « Soit f continue en x₀. Si (f(x) − f(x₀))/(x − x₀) tend vers +∞ ou −∞ quand »

### M2 — `cours.md` : le nombre dérivé d'une racine √(ax + b) n'est pas enseigné
C'est une tâche récurrente du manuel (Act. 1 p.88, Auto-éval. 1, Act. 3 p.99, Ex. 6, 11, 14). Le chapitre l'exige (révision n° 5, défi n° 2), et l'explication du défi n° 2 emploie « quantité conjuguée », expression absente de ce cours et de celui du chapitre 3. Ajouter dans « Nombres dérivés des fonctions usuelles », juste avant « Une limite peut ainsi se **reconnaître** » (la section passe de 44 à environ 53 lignes, sous la limite de 60) :

```
::: exemple Calculer f'(4) pour f(x) = √(x + 5)

1. f(4) = 3. Cette fonction n'est pas dans le tableau : on revient à la définition.
2. On multiplie √(x + 5) − 3 par sa **quantité conjuguée** √(x + 5) + 3 : le produit vaut x + 5 − 9 = x − 4.
3. Pour x ≠ 4, le quotient (√(x + 5) − 3)/(x − 4) vaut donc 1/(√(x + 5) + 3).
4. Quand x tend vers 4, il tend vers 1/6 : f'(4) = 1/6.

:::
```

### M3 — `03-revision.json` n° 1 : quasi-doublon, et miroir du n° 2
x|x − 3| en 3 refait `math-bac-info/04-derivation-primitives/exercices/04-defi.json` n° 1, (x + 2)|x − 1| en 1, avec les mêmes réponses −3 et 3. Le n° 2 de la même mission, (x + 1)|x − 2|, demande le même calcul et trouve encore −3 et 3. Garder le n° 2, remplacer le n° 1 (d2, sur le modèle de l'Ex. 18) :

- `prompt` : « La fonction f est définie sur IR par :\nf(x) = 2 − x si x ≤ 1, et f(x) = 1/x si x > 1\nQuel est son domaine de dérivabilité ? »
- options : a « IR − {1} » ; b « IR − {0} » ; c « IR » ; d « ]−∞ ; 1] » (sans étiquette) ; `correctOption` : c
- `explanation` : « En 1, f(1) = 1. À gauche, (2 − x − 1)/(x − 1) = −1 ; à droite, (1/x − 1)/(x − 1) = −1/x, de limite −1. Les deux nombres dérivés sont égaux : f'(1) = −1. Changer de formule en 1 n'empêche donc pas f d'y être dérivable. En 0, on utilise 2 − x et non 1/x : f y est dérivable. Le domaine est IR. »
- Conséquence : `math.ana.valeur-absolue-simplifiee-sans-signe` doit rester portée. L'ajouter en `misconceptionTag` sur l'option c du n° 2, « y = 3x − 6, avec x ≤ 2 » : remplacer |x − 2| par x − 2 donne exactement cette droite. `chapter.json` ne change pas.

### M4 — `03-revision.json` n° 4 : quasi-doublon ; la rubrique informatique y trouve sa place
« f(3) = m, (x² + x − 12)/(x − 3) » se résout par la seule continuité. C'est `math-bac-math/01-continuite-limites/exercices/01-pratique.json` n° 4, (x² − 9)/(x − 3) et f(3) = m, et la tâche du boss n° 1 du chapitre 3 de ce même sujet. Remplacer par la sécante mobile de la p.104 (`numeric`, d2) :

- `prompt` : « Dans un logiciel de géométrie, on trace la courbe (C) de f(x) = x² − 5x + 2, le point A(4 ; −2) de (C) et un point M mobile sur (C). Le logiciel affiche la pente de la droite (AM). Quelle est l'abscisse de M quand il affiche 3,5 ? »
- `answerKey` : `{"value": 4.5}`
- `explanation` : « Pour x ≠ 4, la pente de (AM) est (f(x) − f(4))/(x − 4) = (x² − 5x + 4)/(x − 4) = x − 1. Elle vaut 3,5 pour x = 4,5. Quand M se rapproche de A, x tend vers 4 et la pente tend vers f'(4) = 3, la pente de la tangente en A. »

### M5 — `03-revision.json` n° 7 : quasi-doublon
Tangente horizontale d'une parabole : même tâche que `math-bac-info/04-derivation-primitives/exercices/01-pratique.json` n° 2 (x² − 4x + 1). Remplacer par le sens inverse de l'Ex. 9 (`numeric`, d2) :

- `prompt` : « Soit a un réel et f(x) = 1/(x − a). On admet que, pour tout x₀ ≠ a, f'(x₀) = −1/(x₀ − a)². Les tangentes à la courbe de f aux points d'abscisses 0 et 6 sont parallèles. Que vaut a ? »
- `answerKey` : `{"value": 3}`
- `explanation` : « Deux tangentes parallèles ont la même pente : f'(0) = f'(6), donc a² = (6 − a)². On développe : a² = 36 − 12a + a², d'où 12a = 36 et a = 3. »
- L'étiquette `math.deriv.valeur-et-nombre-derive-confondus` reste portée par la pratique n° 2.

### M6 — `04-defi.json` n° 1 : quasi-doublon
Le nombre dérivé de (f(x))² par la définition est la limite de ((f(x))² − 9)/(x − 2) déjà posée dans `math-3eme-sec-sciences-exp/03-limites-continuite/exercices/04-defi.json` n° 6 : même factorisation, même usage de la continuité. Supprimer le n° 1. Insérer la question suivante **juste après l'actuel n° 2** (`numeric`, d3 ; la difficulté reste non décroissante : 2, 3, 3, 3, 3, 3). Elle reprend l'Ex. 14, question 4 :

- `prompt` : « Soit f(x) = √(5 − 4x), pour x ≤ 5/4. Calcule f'(a) par la définition, pour a < 5/4, puis trouve le réel a tel que f'(a) = −2/3. »
- `answerKey` : `{"value": -1}`
- `explanation` : « √(5 − 4x) − √(5 − 4a) = −4(x − a)/(√(5 − 4x) + √(5 − 4a)), par la quantité conjuguée. On divise par x − a et on fait tendre x vers a : f'(a) = −4/(2√(5 − 4a)) = −2/√(5 − 4a). L'égalité −2/√(5 − 4a) = −2/3 donne √(5 − 4a) = 3, donc 5 − 4a = 9 et a = −1. »

## MINOR

- **m1 — `cours.md`, définition de la dérivabilité à droite.** Domaine absent et pronom fautif. « f est **dérivable à droite** en x₀ si (f(x) − f(x₀))/(x − x₀) a une limite finie à droite en x₀ ; on la note f'_d(x₀). De même à gauche, avec f'_g(x₀). » → « Soit f définie sur un intervalle [x₀ ; b[. f est **dérivable à droite** en x₀ si (f(x) − f(x₀))/(x − x₀) a une limite finie à droite en x₀ ; cette limite se note f'_d(x₀). De même à gauche, sur ]a ; x₀], avec f'_g(x₀). »
- **m2 — Figures, graduations barrées par un tracé** (les tracés sont justes) : boss n° 6, le « 3 » de l'axe des abscisses est coupé par la courbe et le « 1 » des ordonnées touche deux pointes de flèche ; demi-cercle du cours, le « 2 » des ordonnées ; x² − 2|x|, le « −2 » des abscisses et le « −1 » des ordonnées. Placer ces étiquettes de l'autre côté de l'axe. Première figure du cours : le « T » est posé sur la tangente, l'écarter vers le bas.
- **m3 — `03-revision.json` n° 3** recopie les quatre lignes du tableau du cours : question de mémoire, juste, acceptable en l'état.

## Points à trancher (mandat)

- **Sécantes et outil informatique** : une seule question de tableur ne suffisait pas, car la p.104 porte sur la sécante mobile et sa pente affichée. M4 la reprend.
- **TP1 et TP2 sans la majoration de l'erreur** : acceptable. Elle ne figure pas dans « L'essentiel du cours », et le cours donne les deux approximations encadrées.
- **TP3 sans le terme « coût marginal »** : acceptable. La révision n° 6 décrit la grandeur en toutes lettres, donc aucun mot non défini n'est exigé.
- **Tâche importante manquante** : le nombre dérivé d'une racine par la définition (M2, exercé par M6). Les autres familles d'exercices du manuel sont représentées.

## Contrôles sans constat

- Figures : pentes recalculées conformes aux légendes et aux clés. Pratique n° 4 : 2 ; 0 ; −2 ; 1/2 en A, B, C, D. Boss n° 6 : 0 en −3 ; −2 et 1 en −1 ; 1/2 à gauche en 2. Cours : sécantes 2 et 1,5 et tangente 1 ; tangentes 0 et 2 ; demi-tangentes −1 et 1, 2 et −1, 2 et −2.
- Exemples, tableaux, pièges et `::: verifie` du cours, puces du résumé : calculs refaits, justes, hors M1.
- Remplacements : clés recalculées (sympy) ; recherche par motifs dans tout le corpus de maths, aucune question de même tâche trouvée. Le plus proche de M3 est `math-bac-techniques/02-derivabilite` boss n° 4 (1/x à droite de 1, mais on y cherche a et b).
- `content:check` et `content:figures:check` passent ; `content:qa:strict` ne signale rien sur ce chapitre.

## Verdict

33 questions re-résolues, 33 clés justes. 0 BLOCKER, 6 MAJOR, 3 MINOR. **À corriger avant livraison** (M1 à M6), puis contre-vérification des quatre questions remplacées, du quiz n° 3 et de l'exemple ajouté.

## Contre-vérification

Périmètre : `git diff 1537a0c81` sur le chapitre, dans l'arbre de travail. Les numéros sont ceux du chapitre corrigé. Les remplacements viennent de mon propre audit : leurs clés sont recalculées, mais leur choix n'a pas eu de second regard indépendant.

- **M1** : la continuité est dans le quiz n° 3, la révision n° 3, les deux passages du cours et le résumé. Quiz n° 3 : clé a unique ; l'option d est fausse, puisque f est continue et que la limite infinie donne une tangente verticale.
- **M2** : exemple √(x + 5) refait, f(4) = 3, produit x − 4, quotient 1/(√(x + 5) + 3), limite 1/6. Juste. « Quantité conjuguée » a été remplacée par une formulation explicite, sans terme non défini.
- **M3**, révision n° 1 : les deux nombres dérivés en 1 valent −1, domaine IR, clé c unique. IR − {1} vient du changement de formule, IR − {0} de 1/x en 0. Révision n° 2 : retirer la valeur absolue donne bien y = 3x − 6 ; l'étiquette est juste, et les six `coursePitfalls` sont portées.
- **M4**, révision n° 4 : f(4) = −2, pente x − 1, abscisse 4,5. Juste.
- **M5**, révision n° 7 : a² = (6 − a)² a pour seule solution 3. Juste.
- **M6**, défi n° 2 : f'(a) = −2/√(5 − 4a), a = −1. Juste. Difficultés du défi : 2, 3, 3, 3, 3, 3.
- **Retouches d'affichage** : pratique n° 2 (quatre lignes, mêmes valeurs, explication adaptée) et boss n° 1 (une ligne par formule) : sens et clés inchangés, c et c.
- **Figures** : les quatre SVG modifiés ont été regardés en PNG. Courbes et pentes sont inchangées ; dans x² − 2|x|, les demi-tangentes raccourcies gardent les pentes 2 et −2. Plus aucune graduation signalée en m2 n'est barrée.
- **375 px** : 33 questions et 2 textes, 228 éléments mesurés, 0 débordement.
- **Gates** : `content:check` et `content:figures:check` passent ; `content:qa:strict` ne signale rien sur ce chapitre.

Deux remarques facultatives, non bloquantes :
- Figure x² − 2|x| : les étiquettes « −2 » et « 2 » des abscisses sont décalées d'environ un quart d'unité par rapport à leur graduation.
- Cours et défi n° 2 : « la même expression à signe changé » peut se lire comme l'opposé de toute l'expression. Plus net : « la même expression, avec + au lieu de − au milieu ». La formule écrite à côté lève le doute.

Mise en forme : `prettier --check` signale `cours.md` et les quatre fichiers d'exercices (alignement des tableaux, listes d'`answerKey` à mettre sur une ligne). Ces écarts existaient avant les corrections et ne touchent pas au contenu ; les chapitres 01 et 02 passent. À régler avec `prettier --write` sur les `.json` et à la main sur `cours.md`, comme le demande la consigne de l'auteur.

**Verdict : publiable.** 0 BLOCKER, 0 MAJOR restant.
