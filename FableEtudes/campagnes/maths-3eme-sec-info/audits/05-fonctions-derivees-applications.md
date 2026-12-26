# Audit indépendant — 05-fonctions-derivees-applications

Méthode : 32 questions (5 quiz + 27) extraites sans clé ni explication, résolues à la main, contrôlées avec sympy, puis comparées aux clés. Les 10 figures sont rendues en PNG et regardées ; pour les 6 courbes, les points ont été recalculés depuis les coordonnées SVG. Quasi-doublons : questions des chapitres de dérivées et variations des trois autres sections de 3ᵉ, de `math-bac-info/04` et `05`, des autres bacs et de `02`, `04` du même sujet, lues une par une ; recherches par motifs dans les questions, cours et résumés de tous les `content/math*`. Numéros 1-based.

**Clés : 32/32 conformes.** Rangement (pratique n° 7) : un seul ordre valide.
**Mesure à 375 px** : 0 débordement, sur le chapitre actuel et avec les corrections ci-dessous appliquées en mémoire.

## BLOCKER

Aucun.

## MAJOR

### M1 — boss n° 7 : quasi-doublon
Aire minimale du triangle découpé par la tangente à y = 27 − x² : c'est `math-bac-sciences-exp/03-derivabilite/exercices/04-defi.json` n° 5 (y = 12 − x², même aire (k + a²)²/(4a)), et l'Ex. 13 du manuel. Remplacer par le sens inverse du TP2 (p.127), absent du corpus. `answerKey` : `{"value": 108}` → `{"value": 40}` ; type et difficulté inchangés.

- `exercices/02-boss.json` n° 7, énoncé
  - ancien : « La parabole P a pour équation y = 27 − x². En un point de P d'abscisse t > 0, la tangente coupe les axes du repère, d'origine O, en A et B. Quelle est la plus petite aire possible du triangle OAB ? »
  - nouveau : « Un terrain a la forme d'un triangle équilatéral de côté c mètres. On y construit une maison rectangulaire : un de ses côtés est posé sur un côté du terrain, et ses deux autres sommets sont sur les deux autres côtés. La plus grande surface possible de la maison est 200√3 m². Combien vaut c ? »
- `exercices/02-boss.json` n° 7, explication
  - ancien : « La tangente est y = −2tx + t² + 27, d'où A((t² + 27)/(2t) ; 0) et B(0 ; t² + 27). L'aire est g(t) = (t² + 27)²/(4t). g′ a le signe de 3t² − 27, qui change en t = 3. g(3) = 36²/12 = 108. »
  - nouveau : « Soit x la distance entre un sommet du terrain et la maison, sur le côté qui la porte, avec 0 < x < c/2. La maison mesure c − 2x sur x√3, car l'angle du terrain vaut 60° et tg 60° = √3. Sa surface est S(x) = √3(cx − 2x²), et S′(x) = √3(c − 4x) est positive avant c/4, négative après. Le maximum est S(c/4) = √3 × c²/8. On résout c²/8 = 200 : c² = 1600, donc c = 40. »

### M2 — boss n° 6 : quasi-doublon
Maximum de a²b à somme fixée : même calcul que `math-3eme-sec-math/06-fonction-derivee/exercices/02-boss.json` n° 6 (volume x²h avec 4x + h = 90). Le remplacement fait en plus rejeter une racine hors de l'intervalle, piège du cours. `answerKey` : `{"value": 500}` → `{"value": 256}`.

- `exercices/02-boss.json` n° 6, énoncé
  - ancien : « Deux réels positifs a et b ont pour somme 15. Quelle est la plus grande valeur possible du produit suivant ?\na² × b »
  - nouveau : « Deux réels positifs a et b ont pour somme 12. Quelle est la plus petite valeur possible de l'expression suivante ?\na³ + 3b² »
- `exercices/02-boss.json` n° 6, explication
  - ancien : « Avec b = 15 − a et 0 ≤ a ≤ 15, on étudie p(a) = a²(15 − a). p′(a) = 30a − 3a² = 3a(10 − a), positive avant 10 et négative après. Le maximum est p(10) = 100 × 5 = 500. »
  - nouveau : « Avec b = 12 − a et 0 ≤ a ≤ 12, on étudie p(a) = a³ + 3(12 − a)². p′(a) = 3a² − 6(12 − a) = 3(a² + 2a − 24) = 3(a − 4)(a + 6). La racine −6 est hors de l'intervalle ; p′ est négative avant 4 et positive après. Le minimum est p(4) = 64 + 3 × 64 = 256. »

### M3 — boss n° 3 : fonction déjà employée
2x³ − 9x² + 12x − 1 sur [0 ; 3] : à la constante près, c'est la fonction de `math-3eme-sec-math/06-fonction-derivee/exercices/02-boss.json` n° 3 (même intervalle) et celle du cours `math-bac-techniques/02-derivabilite`, qui en tire la même leçon (f(1) maximum local, dépassé par f(3)). Clé inchangée (d), étiquette de l'option a conservée.

- `exercices/02-boss.json` n° 3, énoncé
  - ancien : « On considère f sur [0 ; 3] :\nf(x) = 2x³ − 9x² + 12x − 1\nQuels sont son maximum et son minimum sur [0 ; 3] ? »
  - nouveau : « On considère f sur [−4 ; 2] :\nf(x) = x³ + 3x² − 12\nQuels sont son maximum et son minimum sur [−4 ; 2] ? »
- `exercices/02-boss.json` n° 3, option a
  - ancien : « maximum 4, minimum 3 »
  - nouveau : « maximum −8, minimum −12 »
- `exercices/02-boss.json` n° 3, option b
  - ancien : « maximum 8, minimum 3 »
  - nouveau : « maximum 8, minimum −12 »
- `exercices/02-boss.json` n° 3, option c
  - ancien : « maximum 4, minimum −1 »
  - nouveau : « maximum −8, minimum −28 »
- `exercices/02-boss.json` n° 3, option d
  - ancien : « maximum 8, minimum −1 »
  - nouveau : « maximum 8, minimum −28 »
- `exercices/02-boss.json` n° 3, explication
  - ancien : « f′(x) = 6(x − 1)(x − 2). On compare :\nf(0) = −1 ; f(1) = 4\nf(2) = 3 ; f(3) = 8\nSur [0 ; 3], le maximum est 8 et le minimum −1. 4 et 3 sont seulement des extremums locaux. »
  - nouveau : « f′(x) = 3x² + 6x = 3x(x + 2), nulle en −2 et en 0. On compare :\nf(−4) = −28 ; f(−2) = −8\nf(0) = −12 ; f(2) = 8\nSur [−4 ; 2], le maximum est 8 et le minimum −28, tous deux atteints aux bornes. −8 et −12 sont seulement des extremums locaux. »

### M4 — boss n° 1 : la clé se devine sans calcul
Chaque élément de la clé (1 ; 2 ; 4) est le plus fréquent de sa colonne : a = 1 deux fois, b = 2 deux fois, c = 4 deux fois. Trois distracteurs à remplacer ; clé inchangée (c).

- `exercices/02-boss.json` n° 1, option a
  - ancien : « (1 ; 2 ; 2) »
  - nouveau : « (2 ; −1 ; 4) »
- `exercices/02-boss.json` n° 1, option b
  - ancien : « (2 ; −1 ; 8) »
  - nouveau : « (2 ; 5 ; 8) »
- `exercices/02-boss.json` n° 1, option d
  - ancien : « (−1 ; 4 ; 4) »
  - nouveau : « (−1 ; 4 ; −4) »
- `exercices/02-boss.json` n° 1, explication
  - ancien : « Avec c = 2, on oublie d'élever l'écart 2 au carré ; (2 ; −1 ; 8) donne f(3) = 9 ; avec a = −1 et c = 4, f′ ne s'annule jamais. »
  - nouveau : « (2 ; −1 ; 4) vient de c = 2a, l'écart 2 n'étant pas mis au carré ; (2 ; 5 ; 8) donne f(3) = 15 ; (−1 ; 4 ; −4) échange f(−1) et f(3). »

## MINOR

### m1 — boss n° 2 (oranges) : même réponse que le manuel
L'Ex. 15 est cité et les données changent, mais la réponse reste 10 jours. Clé inchangée (a).

- `exercices/02-boss.json` n° 2, énoncé
  - ancien : « Un producteur d'oranges cueille toute sa récolte en une fois. Aujourd'hui il a 40 t, vendues 900 D la tonne. Chaque jour d'attente ajoute 1 t et retire 15 D au prix de la tonne. Après combien de jours la recette est-elle maximale ? »
  - nouveau : « Un producteur d'oranges cueille toute sa récolte en une fois. Aujourd'hui il a 36 t, vendues 900 D la tonne. Chaque jour d'attente ajoute 1 t et retire 15 D au prix de la tonne. Après combien de jours la recette est-elle maximale ? »
- `exercices/02-boss.json` n° 2, option a
  - ancien : « 10 jours »
  - nouveau : « 12 jours »
- `exercices/02-boss.json` n° 2, option b
  - ancien : « 20 jours »
  - nouveau : « 24 jours »
- `exercices/02-boss.json` n° 2, option c
  - ancien : « 30 jours »
  - nouveau : « 30 jours »
- `exercices/02-boss.json` n° 2, option d
  - ancien : « 60 jours »
  - nouveau : « 48 jours »
- `exercices/02-boss.json` n° 2, explication
  - ancien : « R(x) = (900 − 15x)(40 + x), donc R′(x) = 300 − 30x, positive avant 10 et négative après : maximum à x = 10. À 60 jours le prix est nul ; 20 vient de 300/15 ; 30 est la moitié de 60. »
  - nouveau : « R(x) = (900 − 15x)(36 + x), donc R′(x) = 360 − 30x, positive avant 12 et négative après : maximum à x = 12. 24 vient de 360/15, en oubliant le 2 de la dérivée de x² ; 30 est la moitié des 60 jours qui annulent le prix ; 48 est le nombre de tonnes vendues ce jour-là. »

### m2 — boss n° 5 : même forme et même a = 1 que l'Ex. 6 du manuel
Clé inchangée (c).

- `exercices/02-boss.json` n° 5, énoncé
  - ancien : « y = −8x + 3 »
  - nouveau : « y = −16x + 3 »
- `exercices/02-boss.json` n° 5, option a
  - ancien : « (1/2 ; −8 ; 3) »
  - nouveau : « (1 ; −16 ; 3) »
- `exercices/02-boss.json` n° 5, option b
  - ancien : « (4/5 ; −8 ; 3) »
  - nouveau : « (8/5 ; −16 ; 3) »
- `exercices/02-boss.json` n° 5, option c
  - ancien : « (1 ; −8 ; 3) »
  - nouveau : « (2 ; −16 ; 3) »
- `exercices/02-boss.json` n° 5, option d
  - ancien : « (−3/8 ; 3 ; −8) »
  - nouveau : « (−3/8 ; 3 ; −16) »
- `exercices/02-boss.json` n° 5, explication
  - ancien : « La tangente donne c = f(0) = 3 et b = f′(0) = −8. f′(x) = 3ax² + 2ax + b, et f′(−2) = 8a − 8 = 0 : a = 1. Un signe perdu en −2 donne 16a = 8 ; dériver ax² en ax donne 10a = 8 ; échanger b et c donne a = −3/8. »
  - nouveau : « La tangente donne c = f(0) = 3 et b = f′(0) = −16. f′(x) = 3ax² + 2ax + b, et f′(−2) = 8a − 16 = 0 : a = 2. Alors f′(x) = 2(x + 2)(3x − 4) change bien de signe en −2. Un signe perdu en −2 donne 16a = 16 ; dériver ax² en ax donne 10a = 16 ; échanger b et c donne a = −3/8. »

### m3 — quiz n° 1, 2 et 4 : ils donnent la réponse du n° 5
« Sur un intervalle » y figure, et c'est la clé du n° 5. Les nouveaux énoncés restent exacts sans employer le mot. Clés inchangées.

- `quiz.json` n° 1, énoncé
  - ancien : « La fonction f est dérivable sur un intervalle I et f′ est nulle sur I. Que peut-on affirmer ? »
  - nouveau : « La fonction f est dérivable sur [2 ; 7] et f′ est nulle sur [2 ; 7]. Que peut-on affirmer sur [2 ; 7] ? »
- `quiz.json` n° 1, option a
  - ancien : « f prend seulement la valeur 0 sur I »
  - nouveau : « f prend seulement la valeur 0 »
- `quiz.json` n° 1, option b
  - ancien : « f prend une seule valeur sur I »
  - nouveau : « f prend une seule valeur »
- `quiz.json` n° 1, option c
  - ancien : « f(x) = x + c, avec c constant, sur I »
  - nouveau : « f(x) = x + c, avec c constant »
- `quiz.json` n° 1, option d
  - ancien : « f(x) = cx, avec c constant, sur I »
  - nouveau : « f(x) = cx, avec c constant et non nul »
- `quiz.json` n° 1, explication
  - ancien : « ont pour dérivées 1 et c, qui ne sont pas nulles en général »
  - nouveau : « ont pour dérivées 1 et c, qui ne sont pas nulles »
- `quiz.json` n° 2, énoncé
  - ancien : « f et g sont dérivables sur un intervalle I. »
  - nouveau : « f et g sont dérivables sur IR. »
- `quiz.json` n° 4, énoncé
  - ancien : « f est dérivable sur un intervalle ouvert contenant 2 et f′(2) = 0. »
  - nouveau : « f est dérivable sur IR et f′(2) = 0. »

### m4 — pratique n° 1 : √(6 − 2x) redonne ]−∞ ; 3[, réponse de `04-derivabilite` révision n° 5
Les appariements restent les mêmes.

- `exercices/01-pratique.json` n° 1, option l2
  - ancien : « √(6 − 2x) »
  - nouveau : « √(15 − 3x) »
- `exercices/01-pratique.json` n° 1, option r2
  - ancien : « ]−∞ ; 3[ »
  - nouveau : « ]−∞ ; 5[ »
- `exercices/01-pratique.json` n° 1, explication
  - ancien : « √(6 − 2x) : 6 − 2x > 0 donne x < 3 »
  - nouveau : « √(15 − 3x) : 15 − 3x > 0 donne x < 5 »

### m5 — résumé et cours : trois formulations

- `resume.md`, texte
  - ancien : « sur un intervalle ouvert, extremum local ⇒ f′(x₀) = 0 »
  - nouveau : « f dérivable sur un intervalle ouvert : extremum local en x₀ ⇒ f′(x₀) = 0 »
  - motif : sans « dérivable », |x| en 0 est un contre-exemple.
- `cours.md`, texte
  - ancien : « sans changement de signe, et chaque réel est à la fois un maximum et un minimum local »
  - nouveau : « sans changement de signe, et admet pourtant en chaque réel à la fois un maximum et un minimum local »
  - motif : un extremum est une valeur, pas le réel où il est atteint.
- `cours.md`, texte
  - ancien : « Dériver un polynôme baisse le degré de 1 ; au-delà du degré, la dérivée est nulle. »
  - nouveau : « Dériver un polynôme non constant baisse son degré de 1 ; la dérivée p-ème est nulle dès que p dépasse le degré. »
  - motif : faux pour une constante non nulle.

### m6 — deux étiquettes de figure
Courbes f et f′ du cours : « (C) » est posé sur la courbe en tirets (C′). Révision n° 5 : le « 3 » des ordonnées, valeur à lire, est barré par la courbe. Rendu des deux corrections vérifié.

- `cours.md`, texte
  - ancien : « <text x="247.4" y="48.7" »
  - nouveau : « <text x="64" y="215" »
- `exercices/03-revision.json` n° 5, énoncé
  - ancien : « <text x="144" y="98" »
  - nouveau : « <text x="144" y="88" »

## Points à trancher (mandat)

- **Oranges (Ex. 15)** : à garder, avec les données de m1. **Tangente à une parabole (Ex. 13)** : à remplacer, à cause du voisin publié et non du manuel (M1).
- **Appariement des ensembles de dérivabilité** : à garder ; quatre fonctions, une seule trop proche du chapitre 04 (m4).
- **Parité de f′** : à garder. Énoncé juste, avec « f dérivable sur IR » ; c'est l'Ex. 3 du manuel, et le défi n° 6 l'utilise.
- **Théorèmes** : sens de variation sur un intervalle, théorème 1 sur un intervalle ouvert, théorème 2 avec changement de signe : hypothèses présentes. La remarque p.124 n'est pas reprise comme règle générale ; le cours donne le contre-exemple de la constante.
- **Turbo Pascal** : juste. Après p tours, c[i] est multiplié par (i − 1)(i − 2)…(i − p), nul si i ≤ p ; l'indice i ≥ p + 1 et la puissance xⁱ⁻¹⁻ᵖ sont exacts. Si p > n, tout est nul.
- **Chapitre 6** : rien n'en est exigé (ni point d'inflexion, ni étude complète).

## Ressemblances examinées et acceptées

- Pratique n° 7 (ranger les étapes) : même genre que `math-bac-eco-gestion/02` pratique n° 4 et `math-bac-math/03` mission n° 4, mais sur une fonction et une question différentes.
- Révision n° 1, zéros de la dérivée de (x² − 6x)⁵ : `math-bac-math/03` mission n° 2 fait chercher une erreur dans la dérivée de (x² − 3x)⁵.
- Défi n° 4 : TP4 du manuel, avec d'autres données ; aucun équivalent trouvé dans les questions du corpus.

## Verdict

32 questions re-résolues, 32 clés justes. 0 BLOCKER, 4 MAJOR, 6 MINOR. **À corriger avant publication (M1 à M4)** ; le cours est juste, aux trois formulations de m5 près. Les remplacements ont été calculés avec sympy et cherchés dans le corpus ; aucune clé ne devient l'option la plus longue. Après application, relancer les gates : elles n'ont pas été lancées pendant cet audit.

## Contre-vérification

Portée : diff `7b776fc6d` → état courant du chapitre. Les 42 corrections sont en place, plus les deux `answerKey` (boss n° 6 : 256 ; boss n° 7 : 40).

- **Questions refaites** : pratique n° 1, boss n° 1, 2, 3, 5, 6, 7, quiz n° 1, 2, 4 ; révision n° 5, dont seule la figure change. Les clés sont justes et uniques ; les erreurs citées redonnent leur distracteur. Hypothèses complètes : intervalle de a au boss n° 6, position du rectangle au boss n° 7, changement de signe vérifié au boss n° 5.
- **Cours voisins** : aucun remplacement n'est déjà résolu dans un cours de `content/math*`. Le plus proche est x³ + 3x² − 4 (`math-bac-techniques/04-etude-de-fonctions`), étudié pour son centre de symétrie, et non pour ses extremums sur un intervalle.
- **Figures** : les deux étiquettes déplacées sont lisibles, près de leur courbe ou de leur graduation.
- **Mesure à 375 px** : 0 débordement, aussi avec C1 appliquée en mémoire.

### C1 (MINOR) — exemple de cours x³ + 3x² − 9x + 1 : à remplacer
`math-3eme-sec-math/06-fonction-derivee/cours.md` résout x³ + 3x² − 9x + 2 : même dérivée, même factorisation, mêmes intervalles. Ce n'est pas une erreur, et le public diffère ; mais le remplacement ne coûte que six retouches. Nouvelle fonction : x³ + 9x² + 15x + 3, absente du corpus. f′(x) = 3(x + 5)(x + 1), f(−5) = 28, f(−1) = −4 : les images et les signes du tableau restent, seules les deux abscisses changent. L'étape 3 et la légende sont inchangées. Dans `cours.md` :

- ancien : « Variations de f(x) = x³ + 3x² − 9x + 1 »
  - nouveau : « Variations de f(x) = x³ + 9x² + 15x + 3 »
- ancien : « avec f′(x) = 3x² + 6x − 9. »
  - nouveau : « avec f′(x) = 3x² + 18x + 15. »
- ancien : « f′(x) = 3(x + 3)(x − 1), ce qui donne les zéros −3 et 1. »
  - nouveau : « f′(x) = 3(x + 5)(x + 1), ce qui donne les zéros −5 et −1. »
- ancien : « On calcule f(−3) = 28 et f(1) = −4 »
  - nouveau : « On calcule f(−5) = 28 et f(−1) = −4 »
- ancien : « <text x="138" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−3</text> »
  - nouveau : « <text x="138" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−5</text> »
- ancien : « <text x="222" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">1</text> »
  - nouveau : « <text x="222" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−1</text> »

### Verdict
**Publiable** : 0 BLOCKER, 0 MAJOR restant. C1 est conseillée, sans bloquer. Gates non lancées pendant cette contre-vérification.
