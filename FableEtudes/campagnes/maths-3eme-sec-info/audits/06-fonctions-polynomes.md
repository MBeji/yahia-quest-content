# Audit indépendant — 06-fonctions-polynomes

Méthode : 30 questions (5 quiz + 25) résolues à la main sans clé ni explication, contrôlées avec sympy, puis comparées. Exemples, pièges, `::: verifie` et résumé recalculés. 11 figures rendues en PNG et regardées, points lus recalculés depuis les coordonnées SVG. Quasi-doublons : motifs (expressions et tâches) dans les questions, cours et résumés de tous les `content/math-*`, et lecture des énoncés de `3eme-sec-math/07`, `3eme-sec-sciences-exp/07`, `3eme-sec-techniques/05`, `bac-info/05` et des chapitres 02 à 05 du sujet. Numéros 1-based.

**Clés : 30/30 conformes.** `ordering` (révision n° 5) : un seul ordre valide. `multi` (défi n° 4) : a, c, d. `matching` : appariements uniques.
**375 px** : 0 débordement. **Chapitre 7** : rien n'en est exigé ici. **Bornes ⛔** : aucun mot interdit.

## BLOCKER

Aucun.

## MAJOR

### M1 — `01-pratique.json` n° 4 : explication fausse, lecture au ras du bord
La courbe est celle de x³ − 3x² + 3 (retrouvée depuis le SVG). f(x) = −1 a pour solutions −1 et 2 **exactement** ; l'explication place la première « entre −1 et 0 ». De plus la courbe s'arrête en x ≈ −1,02 (y ≈ −1,18) : le croisement est à 6 px du bout du tracé. La clé 2 reste juste.
- explication : « la coupe une fois à gauche, entre −1 et 0 : deux solutions » → « la coupe une fois à gauche, en x = −1 : deux solutions »
- figure : prolonger le tracé jusqu'à x = −1,1 (f(−1,1) ≈ −1,96), axe des y jusqu'à −2,3 environ, graduation −1 sur l'axe des x.

### M2 — `cours.md` (section « Étudier une fonction du troisième degré ») et `resume.md` : théorème absent de la fiche (point 1 de l'auteur)
La phrase est vraie, mais la fiche ne l'énonce pas. La ramener à une lecture du tableau. L'appui existe : le chapitre 3 enseigne « l'image d'un intervalle par une fonction continue est un intervalle », et le manuel conclut ainsi p.154, act. 2.
- cours, ancien : « Si f est continue et strictement monotone sur un intervalle J, et α dans l'image f(J), alors f(x) = α a une solution et une seule dans J. Ici, »
- cours, nouveau : « On lit le tableau flèche par flèche. Sur un intervalle où f est strictement monotone, une valeur α est prise au plus une fois. Comme f est continue, toutes les valeurs situées entre les deux bouts de la flèche sont prises. Ici, »
- cours, `::: retenir` : « α n'est pris qu'une fois » → « α est pris au plus une fois » (pour α = 5, deux flèches ne le prennent pas)
- résumé, ancien : « f continue et strictement monotone sur J, α dans f(J) : une solution et une seule de f(x) = α. »
- résumé, nouveau : « Solutions de f(x) = α : une par flèche du tableau qui passe par la valeur α ; un extremum égal à α compte une seule fois. »

### M3 — `cours.md`, section trinôme : la forme utilisée par le quiz n'y est pas écrite
Quiz n° 1 et explication de la révision n° 2 utilisent y = a(x − p)² + q. Le cours s'arrête à Y = aX². (Forme vue en 2ᵉ ; ne pas la nommer, le nom est absent du manuel.)
- ancien : « Dans le repère (S, i⃗, j⃗), l'équation est Y = aX². »
- nouveau : « Dans le repère (S, i⃗, j⃗), l'équation est Y = aX². Si S a pour coordonnées (p ; q), alors X = x − p et Y = y − q, donc y = a(x − p)² + q. »

### M4 — `01-pratique.json` n° 3 : quasi-doublon de `math-3eme-sec-math/01-generalites-fonctions/exercices/01-pratique.json` n° 4
Même consigne (« Associe chaque fonction à la façon d'obtenir sa courbe à partir de C »), même format, lignes −f et f + k communes. Remplacer, `difficulty` 2, et placer après le n° 4 pour garder la rampe :
- `prompt` : « f est une fonction trinôme de minimum −5 sur IR, et sa courbe coupe l'axe des abscisses en deux points. Associe chaque fonction à son extremum sur IR. »
- l1 « x ↦ −f(x) » – « Un maximum égal à 5 » ; l2 « x ↦ f(x) + 2 » – « Un minimum égal à −3 » ; l3 « x ↦ |f(x)| » – « Un minimum égal à 0 » ; l4 « x ↦ f(x) − 2 » – « Un minimum égal à −7 » (mélanger la colonne de droite)
- `explanation` : « −f change le signe des ordonnées : le minimum −5 devient le maximum 5. Ajouter 2 donne −5 + 2 = −3, retrancher 2 donne −5 − 2 = −7. |f| n'est jamais négative et vaut 0 là où f s'annule : son minimum est 0, et non 5. »

### M5 — `01-pratique.json` n° 5 : quasi-doublon de `math-2eme-sec-sciences-info/03-notion-polynomes/exercices/03-revision.json` n° 4
Même tâche (équation de degré 3, une solution donnée, trouver les deux autres). Remplacer par le sens inverse (Auto-éval. 2 p.145), `numeric`, `difficulty` 2 :
- `prompt` : « Une fonction polynôme f du troisième degré a pour zéros −1, 2 et 3. De plus, f(0) = 12. Quel est le coefficient de x³ dans f(x) ? »
- `answerKey` : 2
- `explanation` : « Les trois zéros donnent f(x) = a(x + 1)(x − 2)(x − 3). En 0 : a × 1 × (−2) × (−3) = 6a. Comme f(0) = 12, a = 2. Toutes les fonctions du troisième degré ayant ces zéros sont de cette forme ; f(0) fixe a. »

### M6 — `01-pratique.json` n° 6 : quasi-doublon multiple
Point d'inflexion d'une cubique : `math-bac-info/04` pratique n° 6, `math-bac-eco-gestion/02` révision n° 5, et le `::: verifie` de la section. Remplacer par un QCM, `difficulty` 2, clé **c** :
- `prompt` : « Une seule de ces fonctions a une courbe sans point d'inflexion. Laquelle ? »
- a « x ↦ x³ + x » ; b « x ↦ x⁴ − x² » ; c « x ↦ x⁴ + 5x² » ; d « x ↦ (x − 1)³ »
- `explanation` : « Pour x⁴ + 5x², f″(x) = 12x² + 10 est toujours positive : pas d'inflexion. Pour x³ + x, f″(x) = 6x change de signe en 0, même si f n'a aucun extremum. Pour x⁴ − x², f″(x) = 12x² − 2 change de signe deux fois. Pour (x − 1)³, f″(x) = 6(x − 1) change de signe en 1. »

### M7 — `01-pratique.json` n° 7 : même question que le quiz n° 4 et que le `::: verifie` du cours
Trois fois « deux valeurs de X, dont −2 à rejeter », avec les mêmes distracteurs (valeurs de X ; ±√2 ajoutés). Remplacer par le sens inverse, `difficulty` 2, clé **c** :
- `prompt` : « Quelle équation a pour ensemble de solutions {−√6 ; −√2 ; √2 ; √6} ? »
- a « x⁴ + 8x² + 12 = 0 » ; b « x⁴ − 4x² − 12 = 0 » ; c « x⁴ − 8x² + 12 = 0 » ; d « x⁴ + 4x² − 12 = 0 »
- `explanation` : « x² doit valoir 2 ou 6 : (X − 2)(X − 6) = X² − 8X + 12. x⁴ + 8x² + 12 = 0 donne X = −2 ou −6, donc aucune solution. x⁴ − 4x² − 12 = 0 donne X = 6 ou −2, donc seulement ±√6. x⁴ + 4x² − 12 = 0 donne X = 2 ou −6, donc seulement ±√2. »

### M8 — `02-boss.json` n° 4 : jumelle de l'exemple du cours, étiquetée d3
L'exemple de la section inflexion calcule f(x) − T = (x − 1)³ et conclut ; la question donne (x + 1)³ et la même conclusion. Le défi n° 4 (b) la repose une troisième fois. Remplacer, `difficulty` 3, clé **c** :
- `prompt` : « Pour quels réels m la droite y = mx coupe-t-elle la courbe de la fonction suivante en exactement trois points ?\nf(x) = x³ − 4x² »
- a « ]−4 ; +∞[ » ; b « [−4 ; 0[ ∪ ]0 ; +∞[ » ; c « ]−4 ; 0[ ∪ ]0 ; +∞[ » ; d « ]−∞ ; 0[ ∪ ]0 ; +∞[ » (b, c, d de même longueur)
- `explanation` : « x³ − 4x² = mx s'écrit x(x² − 4x − m) = 0 : 0 est solution. Il faut deux autres solutions, non nulles, de x² − 4x = m. La parabole y = x² − 4x a pour sommet (2 ; −4) : il y en a deux si m > −4. Pour m = 0, l'une d'elles est 0, d'où l'exclusion ; garder ]−4 ; +∞[ l'oublie. Pour m = −4, on n'a que x = 0 et x = 2. Exclure seulement 0 oublie la condition m > −4. »

Contrôles des remplacements M4 à M8 : résolus par sympy (m = −5, −4, −3, 0, 1 testés pour M8) ; aucun équivalent trouvé dans le corpus. Le plus proche de M8 est `3eme-sec-sciences-exp/07` boss n° 6 (y = mx, un seul point commun, fonction rationnelle) : autre fonction, autre raisonnement.

## MINOR

- **`cours.md`, « Fonctions affines par intervalles »**
  - `::: verifie` : une courbe n'est pas dérivable, et f n'est pas définie. « La courbe de x ↦ |x − 3| est-elle dérivable en 3 ? » → « La fonction f : x ↦ |x − 3| est-elle dérivable en 3 ? »
  - définition : « sur chacun des intervalles d'un découpage, f(x) = ax + b. » → « sur chacun des intervalles d'un découpage, f(x) = ax + b, avec a et b qui peuvent changer d'un intervalle à l'autre. »
  - « la courbe a un point anguleux » : terme jamais défini dans le sujet, non nommé par la fiche → « la courbe a en A deux demi-tangentes de directions différentes »
- **`cours.md`, trinôme** : condition manquante. « Sa courbe (C) est une **parabole**. » → « Sa courbe (C), dans un repère orthogonal, est une **parabole**. »
- **`cours.md`, courbes déduites**
  - « Résoudre f(x) ≤ g(x) : chercher où (C) est sous (C′). » → « Résoudre f(x) ≤ g(x) : chercher où (C) est au-dessous de la courbe (C′) de g, points communs compris. »
  - légende : « En tirets la courbe (C) de f, en trait plein celle de la valeur absolue de f » → ajouter « ; elles sont confondues hors de [1 ; 3] »
- **`cours.md`, troisième degré**
  - « Aucune formule connue. » (faux : la fiche cite Cardan, p.161) → « Aucune formule n'est au programme. »
  - `::: verifie` f(x) = 3 : « et un réel de la première branche décroissante, avant 0 » → « et x = −1, car f(−1) = 1 + 3 − 1 = 3 »
- **`cours.md`, bicarrée, piège** : −1 est bien l'unique valeur minimale. « **Erreur : annoncer un seul minimum.** » → « **Erreur : dire que le minimum est atteint en un seul point.** »
- **`quiz.json` n° 1** : données miroir de `math-2eme-sec-sciences-info/13` quiz n° 1 ((x + 3)² − 4). Prendre le vecteur −2 i⃗ + 5 j⃗ : a « y = (x − 2)² + 5 » (étiquette conservée), b « y = (x + 2)² + 5 » (clé), c « y = (x + 2)² − 5 », d « y = (x − 2)² − 5 ». Explication : « Le sommet (0 ; 0) va en (−2 ; 5). La courbe est donc y = (x + 2)² + 5 : on retranche −2 à x et on ajoute 5 à l'ordonnée. Écrire x − 2 déplace le sommet vers la droite, et − 5 le fait descendre au lieu de monter. »
- **`03-revision.json` n° 1** : deux cas et une réunion, ce n'est pas d1. `difficulty` 1 → 2.
- **`03-revision.json` n° 6**, explication : (C) n'est pas définie dans l'énoncé. « est l'endroit où (C) est au-dessous » → « est l'ensemble où f(x) < g(x) »
- **`04-defi.json` n° 4**, option b : « (C) est au-dessous de sa tangente en I après −2 » → « (C) est au-dessous de sa tangente en I pour x > −2 »

Gardé, à titre d'information : le boss n° 3 ressemble à `math-2eme-sec-sciences-info/03` défi n° 3 (inéquation de degré 3), mais le coefficient −1 et l'absence d'indice changent le travail, et la fiche demande cette tâche.

## Points signalés par l'auteur

1. **« Une solution et une seule »** : à ramener à la lecture du tableau, texte en M2.
2. **Notation des branches paraboliques** : retenir « de direction (y'Oy) », celle du chapitre 3 (définition, résumé, exercices), et donner l'équivalence une fois. La fiche emploie les deux.
   - section troisième degré : « branches paraboliques de direction (O, j⃗) » → « branches paraboliques de direction (y'Oy), c'est-à-dire celle de l'axe (O, j⃗) »
   - section bicarrée : « branche parabolique de direction (O, j⃗) » → « branche parabolique de direction (y'Oy) »
   - (O, i⃗) et (O, j⃗) restent pour les symétries, nommés à la première occurrence : « −f : symétrie d'axe (O, i⃗) » → « −f : symétrie d'axe (O, i⃗), l'axe des abscisses » ; « (O, j⃗) est un axe de symétrie de (C) » → « (O, j⃗), l'axe des ordonnées, est un axe de symétrie de (C) »
3. **TP2 non repris** : à laisser ainsi. L'exemple d'optimisation du cours 05 est déjà cette boîte (feuille 8 × 5, maximum en 1, soit le TP2 à l'échelle 1/10).

## Clés après remplacement

Avant : a 6, b 4, c 2, d 5 (17 QCM). Après M5 à M8 : a 4, b 4, c 5, d 4 (17 QCM). La clé n'est jamais strictement l'option la plus longue, remplacements compris. Restent 13 questions non QCM.

## Figures

Les 11 rendus sont lisibles, sans étiquette coupée ni fuite de clé. Coordonnées exactes : A(2 ; 2) ; S(2 ; −2) ; I(1 ; 1) et T ; tableaux ; I et J(±1 ; 3) ; S(3 ; −2) et A(1 ; 6). Seule la figure de la pratique n° 4 est à reprendre (M1).

## Verdict

30 questions re-résolues. **0 BLOCKER, 8 MAJOR, 13 MINOR.** Publiable après correction des MAJOR ; contre-vérifier les cinq questions remplacées (M4 à M8) et la figure de M1.

## Contre-vérification

Portée : seulement les endroits modifiés depuis `660927f5f`. Les numéros sont ceux du fichier corrigé (pratique : l'ancien n° 4 est devenu n° 3, l'appariement est n° 4).

- **Corrections** : M1 à M8 et les 13 MINOR sont en place.
- **Questions remplacées ou retouchées** (quiz 1 ; pratique 3, 4, 5, 6, 7 ; boss 4 ; révision 1 et 6 ; défi 4) : clés justes et uniques, chaque erreur citée redonne son distracteur.
  - Quiz 1 (écart voulu) : sommet (−5 ; 2), donc y = (x + 5)² + 2 ; x − 5 va à droite, − 2 descend. Expression et vecteur introuvables ailleurs dans `content/math-*`.
  - Boss 4 : m = −4 donne {0 ; 2}, m = 0 donne {0 ; 4}, m = −3 donne {0 ; 1 ; 3}, m = −5 donne {0}. Clé confirmée.
- **Cours et résumé** : lecture du tableau, forme a(x − p)² + q et direction (y'Oy) relues ; justes, cohérentes entre elles et avec le chapitre 03. Plus de f(J) ni de « point anguleux ».
- **Doublons** : recherche par motifs (expressions et tâches), cours et résumés de `content/math-*` compris : aucun remplacement déjà résolu dans un cours.
- **Figure de la pratique 3** : courbe de x³ − 3x² + 3 (écart maximal 0,02), prolongée jusqu'à (−1,1 ; −1,96) ; le croisement avec y = −1 en x = −1 est net, graduations −1 et −2 lisibles, rien de coupé.
- **Forme** : difficultés non décroissantes ; clés a 4, b 4, c 5, d 4 ; aucune clé strictement la plus longue. 375 px : 0 débordement.

Aucun nouveau défaut. Gates du moteur non lancés par l'auditeur.

**Verdict : publiable** (0 BLOCKER, 0 MAJOR, 0 MINOR restant).
