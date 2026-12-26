# Audit — `math-3eme-sec-info/15-probabilite` (2026-12-26)

Méthode : 34 questions extraites sans leurs clés et re-résolues par énumération (itertools, fractions), puis comparées ; chaque distracteur recalculé d'après l'erreur que l'explication lui attribue. Cours, tableaux, exemples et `::: verifie` refaits. Les 3 figures rendues en PNG et regardées. Question « programme » rendue à 375 px avec le composant du lecteur (`QuestionPrompt`). Quasi-doublons cherchés parmi les 500 énoncés de probabilités de tous les `content/math-*`, et dans le chapitre 14.

**Clés : 34/34 exactes, une seule option juste partout.** Les défauts sont ailleurs.

## BLOCKER

### B1 — `exercices/02-boss.json` n° 3 : exécuté, le programme n'affiche pas la clé
En Pascal, `readln(m, n, rep)` avec `rep : char` lit le caractère qui suit immédiatement le second entier. Si l'on tape `3 2 s`, `rep` reçoit l'espace : la branche `else` s'exécute et la valeur est 0,52, pas 0,4. (Raisonné sur la règle de lecture du langage ; aucun compilateur Pascal sur ce poste pour l'exécuter.)

Lisibilité à 375 px : **médiocre**. Pas de débordement, mais l'indentation disparaît, la première affectation est coupée après `/`, et `p` reste seul sur sa ligne, séparé de `:= (m*m + …`. De plus, `writeln(p)` affiche un réel en notation scientifique. La version ci-dessous a été rendue à 375 px : une instruction par ligne, aucune coupure.
- nouveau prompt : `Avec ce programme, on tire deux boules d'une urne de m boules blanches et n boules noires, indiscernables au toucher. La réponse 1 signifie sans remise, la réponse 2 avec remise. La valeur p est la probabilité que les deux boules soient de même couleur.\nreadln(m, n);\nreadln(rep);\nt := m + n;\na := m*(m-1) + n*(n-1);\nb := m*m + n*n;\nif rep = 1 then p := a/(t*(t-1))\nelse p := b/(t*t);\nwriteln(p:4:2);\nOn saisit 3 pour m, 2 pour n, puis la réponse 1. Quelle valeur est affichée ? Donne un nombre décimal.`
- clé inchangée : 0.4
- nouvelle explication : `Ici t = 5 et a = 3 × 2 + 2 × 1 = 8. La réponse 1 choisit la branche « sans remise » : p = 8/(5 × 4) = 0,4. La branche « avec remise » aurait donné (9 + 4)/25 = 0,52.`

## MAJOR — quasi-doublons (6)

Chaque remplacement a été calculé par énumération et cherché dans tout le corpus de maths : aucun équivalent trouvé.

### M1 — `02-boss.json` n° 1 (dé pipé, numéro pair)
Même tâche que l'exemple « Le dé pipé » du cours (faces en proportion, puis p(pair)), et que `math-3eme-sec-math/12` boss n° 1 et `math-bac-sciences-exp/15` pratique n° 3.
- prompt : `Les issues d'une expérience aléatoire sont a, b, c et d. On sait que :\np({a ; b}) = 0,6 ; p({b ; c}) = 0,45 ; p(d) = 0,2\nQue vaut p(b) ?`
- options : `0,15` · `0,25` · `0,2` · `0,35` ; clé `0,25` ; difficulté 2 ; aucune étiquette
- explication : `Le total vaut 1, donc p(a) + p(b) + p(c) = 1 − 0,2 = 0,8. Or 0,6 + 0,45 = 1,05 compte b deux fois : p(b) = 1,05 − 0,8 = 0,25. La valeur 0,15 est la différence 0,6 − 0,45, 0,2 est p(c) = 0,8 − 0,6, et 0,35 est p(a) = 0,8 − 0,45.`

### M2 — `02-boss.json` n° 2 (trois objets, un de chaque couleur)
Même question que `math-bac-sciences-exp/15` boss n° 6 (3, 4 et 5 jetons, trois tirés, un de chaque couleur). En plus, 48 et 220 sont chacun repris par des distracteurs : la clé 48/220 se devine en croisant les options.
- prompt : `Une trousse contient 6 stylos bleus, 4 noirs et 2 verts, indiscernables au toucher. On en prend 3 à la fois. Quelle est la probabilité que ces 3 stylos soient d'exactement deux couleurs ?`
- options : `12/55` · `43/55` · `37/55` · `49/55` ; clé `37/55` ; difficulté 2 ; aucune étiquette
- explication : `card(E) = C₁₂³ = 220. Une seule couleur : C₆³ + C₄³ = 20 + 4 = 24 tirages. Trois couleurs : 6 × 4 × 2 = 48 tirages. Deux couleurs : 220 − 24 − 48 = 148, donc p = 148/220 = 37/55. La valeur 12/55 est celle de trois couleurs, 43/55 oublie d'enlever les tirages d'une seule couleur, 49/55 oublie d'enlever ceux de trois couleurs.`

### M3 — `03-revision.json` n° 3 (matching, urne de 4 rouges et 6 autres)
Même urne et mêmes valeurs 2/15 et 4/25 que `math-bac-info/13` pratique n° 4. Garder la tâche, changer l'urne, et dire l'hypothèse qui manque.
- ancien : `Une urne contient 4 boules rouges et 6 bleues. On en tire deux.` → nouveau : `Une urne contient 4 boules rouges et 5 bleues, indiscernables au toucher. On en tire deux.`
- réponses : `2/15` → `1/6` ; `4/25` → `16/81` ; `4/15` → `5/18` ; `6/25` → `20/81` (paires inchangées)
- explication : `C₄²/C₉² = 6/36 = 1/6. Avec remise : 4/9 × 4/9 = 16/81. Sans remise, rouge puis bleue : 4/9 × 5/8 = 5/18. Avec remise : 4/9 × 5/9 = 20/81.`

### M4 — `03-revision.json` n° 4 (quatre clés, deux à leur place)
C'est l'exercice 13, 2) B du manuel avec les mêmes données (4 objets, 4 places, réponse 1/4), et le même modèle que le défi n° 4 du chapitre 14. L'explication de 1/6 (« ne choisit qu'une paire sur six avec une seule clé fixée ») ne décrit aucun calcul.
- prompt : `Un sac contient six jetons numérotés de 1 à 6, indiscernables au toucher. On en tire trois, l'un après l'autre, sans remise. Quelle est la probabilité que les trois numéros sortent dans l'ordre croissant ?`
- options : `1/20` · `5/54` · `1/120` · `1/6` ; clé `1/6` ; difficulté 2 ; étiquette `math.prob.tirage-avec-et-sans-remise-confondus` sur `5/54`
- explication : `card(E) = A₆³ = 120. Chaque choix de trois numéros donne un seul ordre croissant : C₆³ = 20 cas favorables. p = 20/120 = 1/6. La valeur 1/120 ne compte qu'un tirage favorable, 1/20 divise 1 par le nombre de choix de trois numéros, 5/54 divise 20 par 6³ = 216, comme avec remise.`

### M5 — `03-revision.json` n° 7 (exactement deux blanches sur trois)
Même calcul que l'exemple « Deux lancers réussis sur trois » du cours (probabilités 0,7 et 0,3 comprises), et que `math-bac-info/13` quiz n° 5.
- prompt : `La touche Random affiche trois chiffres après la virgule, choisis au hasard de 0 à 9, indépendamment les uns des autres. Quelle est la probabilité que le plus grand de ces trois chiffres soit au plus égal à 6 ? Donne un nombre décimal.`
- clé : 0.343 ; difficulté 2
- explication : `Le plus grand est au plus 6 quand les trois chiffres sont au plus 6. Il y a 7 chiffres de 0 à 6, donc chacun convient avec la probabilité 7/10. Par indépendance : 0,7 × 0,7 × 0,7 = 0,343. Oublier le 0 donnerait 0,6³ = 0,216.`

### M6 — `04-defi.json` n° 4 (plus petit n, « au moins une fois »)
Même tâche que `math-bac-sciences-exp/16` boss n° 3 (même seuil 0,99), `math-bac-math/18` boss n° 3, `math-bac-eco-gestion/09` défi n° 5 et `math-bac-techniques/15` défi n° 5.
- prompt : `Dans ce programme, random(n) donne au hasard un entier de 0 à n − 1, tous avec la même chance, et les deux appels sont indépendants.\na := random(4);\nb := random(5);\nif a > b then writeln('gagné')\nelse writeln('perdu');\nQuelle est la probabilité que le programme affiche « gagné » ? Donne un nombre décimal.`
- clé : 0.3 ; difficulté 2 ; rendu vérifié à 375 px
- explication : `a va de 0 à 3 et b de 0 à 4 : 4 × 5 = 20 couples équiprobables. a > b donne 0 couple pour a = 0, 1 pour a = 1, 2 pour a = 2 et 3 pour a = 3, soit 6 couples. p = 6/20 = 0,3. Compter aussi les égalités donnerait 10/20 = 0,5.`

## MAJOR — hypothèses non dites

### M7 — équiprobabilité absente de l'énoncé
Sans elle, `card(A)/card(E)` ne s'applique pas (la pratique n° 4 a justement des jetons de tailles différentes). Insérer `, indiscernables au toucher` :
- `02-boss.json` n° 4 : `Un sac contient 3 jetons blancs et 2 noirs.` → `Un sac contient 3 jetons blancs et 2 noirs ; tous les jetons, ajoutés compris, sont indiscernables au toucher.`
- `02-boss.json` n° 5 : `2 boules rouges et 4 noires.` → `2 boules rouges et 4 noires, indiscernables au toucher.`
- `02-boss.json` n° 7 : `Une urne contient 2 boules rouges et 3 vertes.` → `Une urne contient 2 boules rouges et 3 vertes ; toutes les boules, ajoutées comprises, sont indiscernables au toucher.`
- `03-revision.json` n° 5 : `On tire un jeton de chaque boîte` → `On tire au hasard un jeton de chaque boîte, tous étant indiscernables au toucher,`
- `04-defi.json` n° 3 : `2 jetons gagnants et 3 perdants.` → `2 jetons gagnants et 3 perdants, indiscernables au toucher.`
- `04-defi.json` n° 7 : `4 jetons verts numérotés de 1 à 4.` → `4 jetons verts numérotés de 1 à 4, tous indiscernables au toucher.`

## MINOR

### m1 — `03-revision.json` n° 5 : erreur invraisemblable attribuée à 1/3
- ancien : `1/3 compte le couple (3 ; 0) en plus.` → nouveau : `1/3 est la probabilité de tirer le jeton 2 dans une seule boîte.`

### m2 — `03-revision.json` n° 6 : 5/36 ne vient pas de l'erreur étiquetée
36 = 6² est un tirage avec remise ; l'étiquette « simultané et successif confondus » correspond à A₆² = 30.
- option : `5/36` → `1/6`
- explication : `et 5/36 compte 36 couples ordonnés en bas.` → `et 1/6 divise les 5 tirages par A₆² = 30, ordre compté en bas seulement.`

## Signalé, à garder
- `04-defi.json` n° 2 (un seul défectueux sur 20) : proche de `math-bac-info/13`, mission 05 n° 3 (deux sur 20), mais c'est l'exercice 18 du manuel, avec d'autres données, traité par produit.
- `03-revision.json` n° 6 (somme de deux jetons) : proche de `math-bac-info/13`, mission 06 n° 1 ; exercice 16 du manuel, données et somme différentes.
- `02-boss.json` n° 5 et 7 : proches de `math-3eme-sec-math/12` défi n° 2 et n° 1, mais l'un est sans remise et l'autre ajoute des boules ; raisonnement différent.

## Vérifié sans défaut
- **Cours et résumé** : tous les calculs exacts, règles données avec leurs conditions, pₙ défini correctement (la fiche signalait l'imprécision du manuel). `random(2)` donne bien 0 ou 1.
- **Périmètre** : E, Cₙᵖ, Aₙᵖ ; aucun des termes ou symboles interdits ; l'indépendance n'est dite que d'expériences, de lancers, de parties ou de moteurs.
- **Figures** : les 50 points de la simulation correspondent à des nombres entiers de piles possibles (1 030 piles sur 2 000, soit 0,515) ; les deux diagrammes sont justes (total 0,63 + 0,12 + 0,08 + 0,17 = 1) ; aucune étiquette coupée, aucune clé révélée.
- **`coursePitfalls`** : les cinq étiquettes restent portées par un distracteur après les remplacements.

## Verdict
**À corriger avant merge** : 1 BLOCKER, 7 MAJOR, 2 MINOR. 34 questions re-résolues, 34 clés exactes. Contre-vérification à faire sur les questions remplacées.

## Contre-vérification (2026-12-26, commit bfa4e9c1c)

Relu : tout le diff. Recalculé par énumération : boss 1, 2, 3, 4, 5, 7 ; révision 3 à 7 ; défi 2, 3, 4, 5, 7, 8. **17/17 clés exactes et uniques** ; chaque erreur citée redonne son distracteur.

- **B1 : corrigé.** `readln(m, n)` reçoit 3 et 2 (séparés par une espace ou par Entrée) et vide la ligne ; `readln(rep)` reçoit 1. Puis t = 5, a = 8, b = 13, branche `rep = 1`, p = 8/20, affiché 0.40. Suivi à la main, sans compilateur. À 375 px : une instruction par ligne, aucune coupure.
- **M1 à M6 : corrigés**, avec un défaut d'affichage en M1 (voir C1). Révision n° 4 (ordre croissant, 20/120 = 1/6) : aucune question équivalente au chapitre 14 ni dans les `content/math-*`.
- **M7, m1, m2 : corrigés.**
- **Ajouts : justes.** Défi 2 (un par un, avec remise), 5 (même chance pour chaque parfum), 8 (cartons indiscernables). Cours : `writeln(s / 1000 : 5 : 3)` est correct et affiche trois décimales.
- Gates : `content:check` vert ; `content:tranche` vert (0 clé la plus longue, 0 paire proche).

### C1 — MAJOR : des données de l'énoncé sont hors écran à 375 px
Une ligne faite seulement de notation devient un bloc qui défile sans passer à la ligne. Sur téléphone, `p(d) = 0,2` du boss n° 1 est invisible sans défilement latéral, et rien ne le signale. Ce texte vient de ma proposition M1. Le même défaut existait dans deux questions que je n'avais pas relevées au premier passage. Mesuré (largeur du texte / largeur disponible) : 418/309, 417/309 et 749/309. Ce sont les trois seules lignes du chapitre dans ce cas. Seuls des retours à la ligne changent ; les trois versions corrigées tiennent dans la largeur (mesuré).
- `exercices/02-boss.json` n° 1 : `p({a ; b}) = 0,6 ; p({b ; c}) = 0,45 ; p(d) = 0,2` → `p({a ; b}) = 0,6\np({b ; c}) = 0,45\np(d) = 0,2`
- `quiz.json` n° 3 : `p(a) = 0,1 ; p(b) = 0,4 ; p(c) = 0,2 ; p(d) = 0,3` → `p(a) = 0,1 ; p(b) = 0,4\np(c) = 0,2 ; p(d) = 0,3`
- `exercices/01-pratique.json` n° 4 : `p(20) = 0,1 ; p(21) = 0,25 ; p(22) = 0,15 ; p(23) = 0,2 ; p(24) = 0,05 ; p(25) = 0,25` → `p(20) = 0,1 ; p(21) = 0,25\np(22) = 0,15 ; p(23) = 0,2\np(24) = 0,05 ; p(25) = 0,25`

### Verdict
**Publiable dès que C1 est appliqué** (trois retours à la ligne, textes ci-dessus déjà vérifiés ; pas de troisième passage nécessaire). Aucun autre défaut ouvert.
