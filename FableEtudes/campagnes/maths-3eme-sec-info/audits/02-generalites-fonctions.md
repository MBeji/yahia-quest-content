# Audit indépendant — 02-generalites-fonctions

Méthode : 32 questions (5 quiz + 27) extraites sans clé ni explication, résolues, contrôlées par script (sympy, numpy ; points relus dans les coordonnées SVG), puis comparées aux clés. 16 figures rendues en PNG et regardées. Quasi-doublons : comparaison automatique aux 14 164 questions de `content/math-*`, puis recherche ciblée ; même contrôle pour chaque question de remplacement. Numéros 1-based.

**Clés : 31/32 justes et uniques.** La 32ᵉ (boss n° 2, rangement) admet deux ordres corrects : B1.
**Mots interdits** (injective, surjective, bijective, prolongement, tableau de variation, périodique, réciproque, dérivée, composée) : aucune occurrence.

## BLOCKER

### B1 — `02-boss.json` n° 2 : deux ordres sont valides
« On écrit f(x) = 2 − 7/(x + 4) » ne dépend pas de « Pour −4 < x₁ < x₂ : 0 < x₁ + 4 < x₂ + 4 ». L'ordre b, a, c, d, e est une preuve aussi juste que a, b, c, d, e, et l'élève serait compté faux. Correction : donner la réécriture dans l'énoncé, pour que chaque étape dépende de la précédente.

- `prompt` ancien : « Pour x > −4, on pose f(x) = (2x + 1)/(x + 4). Range les étapes qui prouvent que f est strictement croissante sur ]−4 ; +∞[. »
- `prompt` nouveau : « Pour x > −4, on pose :\nf(x) = (2x + 1)/(x + 4) = 2 − 7/(x + 4)\nRange les étapes qui prouvent que f est strictement croissante sur ]−4 ; +∞[. »
- option a : « On écrit f(x) = 2 − 7/(x + 4) » → « On prend x₁ < x₂ dans ]−4 ; +∞[ »
- option b : « Pour −4 < x₁ < x₂ : 0 < x₁ + 4 < x₂ + 4 » → « On ajoute 4 : 0 < x₁ + 4 < x₂ + 4 »
- option c : « On en tire 1/(x₁ + 4) > 1/(x₂ + 4) » → « On prend les inverses : 1/(x₁ + 4) > 1/(x₂ + 4) »
- option d : « On multiplie par −7 : l'ordre s'inverse » → « On multiplie par −7 : −7/(x₁ + 4) < −7/(x₂ + 4) »
- option e et `answerKey` (a, b, c, d, e) : inchangées.
- `explanation`, début : « On transforme d'abord f, puis on part de x₁ < x₂ : les dénominateurs » → « On part de x₁ < x₂ : les dénominateurs »

## MAJOR

### M1 — `quiz.json` n° 1 : quasi-doublon
√(x − 2)/(x − 5) refait `math-2eme-sec-sciences-info/12-generalites-fonctions/exercices/03-revision.json` n° 1, √(x + 1)/(x − 3) : même tâche, mêmes formes d'options. La même tâche est aussi l'exemple du cours, √(6 − x)/(x − 2). Remplacer par (d1) :

- `prompt` : « On pose f(x) = √(4 − x)/(x + 1). Lequel de ces réels **n'a pas** d'image par f ? »
- options : a « −5 » ; b « −1 » ; c « 0 » ; d « 4 » (sans étiquette) ; `correctOption` : b
- `explanation` : « En −1, le dénominateur x + 1 vaut 0 : f(−1) n'existe pas. En 4, la racine vaut √0 = 0, donc f(4) = 0/5 = 0. En −5, 4 − x = 9 : la racine existe et f(−5) = 3/(−4) = −3/4. En 0, f(0) = 2/1 = 2. »

L'étiquette `condition-de-definition-oubliee` reste portée par la pratique n° 3 et le défi n° 6.

### M2 — `quiz.json` n° 2 : quasi-doublon
Même tâche que `math-3eme-sec-techniques/01-generalites-fonctions/quiz.json` n° 2 (taux de x² + 3x entre 1 et 4). Remplacer par le sens inverse (d1) :

- `prompt` : « Entre −2 et 6, le taux de variation d'une fonction f vaut 3. On sait que f(−2) = 4. Que vaut f(6) ? »
- options : a « 7 » ; b « 16 » ; c « 24 » ; d « 28 » ; `correctOption` : d
- `explanation` : « T = (f(6) − f(−2))/(6 − (−2)) = 3, donc f(6) − f(−2) = 3 × 8 = 24 et f(6) = 4 + 24 = 28. Le nombre 24 est seulement la différence des images ; 16 vient de 6 − 2 = 4 au lieu de 6 − (−2) = 8 ; 7 ajoute le taux sans le multiplier par l'écart. »

### M3 — `quiz.json` n° 4 : quasi-doublon
Même question que `math-3eme-sec-math/07-exemples-etude-fonctions/exercices/01-pratique.json` n° 2 (« Quelle égalité […] prouve que I(2, 5) est un centre »), avec la même abscisse 2 et trois formes d'options communes. Remplacer par (d2) :

- `prompt` : « Dans un repère orthogonal, la courbe d'une fonction f a pour centre de symétrie I(2 ; 1). On sait que f(5) n'existe pas. Quel autre réel n'a, à coup sûr, pas d'image par f ? »
- options : a « −5 » ; b « −3 » ; c « −1 » ; d « 3 » ; `correctOption` : c
- `explanation` : « Si x est dans D, alors 2a − x = 4 − x y est aussi. Si −1 était dans D, 4 − (−1) = 5 y serait : c'est faux, donc f(−1) n'existe pas. Le réel −5 est le symétrique de 5 par rapport à 0, pas à 2 ; −3 vient de 2 − 5, et 3 de 5 − 2. »
- Conséquence dans `chapter.json` : retirer `"math.ana.centre-symetrie-ordonnee-oubliee"` de `coursePitfalls`, car aucun autre distracteur ne la porte.

### M4 — `03-revision.json` n° 6 : quasi-doublon
Même tâche que `math-bac-techniques/04-etude-de-fonctions/exercices/03-revision.json` n° 3 (axe de 5/(x² − 8x + 20)). Remplacer par (d2) :

- `prompt` : « Dans un repère orthogonal, la courbe de f, définie sur IR, a pour axe de symétrie la droite x = 2. De plus, f est strictement décroissante sur ]−∞ ; 2]. Quelle relation est vraie ? »
- options : a « f(0) = f(2) » avec `misconceptionTag` `math.ana.axe-symetrie-formule-a-moins-x` ; b « f(−3) = f(3) » ; c « f(5) < f(3) » ; d « f(−1) > f(4) » ; `correctOption` : d
- `explanation` : « L'axe x = 2 donne f(4 − x) = f(x), donc f(4) = f(0). Comme −1 < 0 ≤ 2 et que f est strictement décroissante sur ]−∞ ; 2], f(−1) > f(0) = f(4). De même f(5) = f(−1) et f(3) = f(1), donc f(5) > f(3). Écrire f(0) = f(2) utilise 2 − x au lieu de 4 − x, et f(−3) = f(3) suppose l'axe des ordonnées. »

### M5 — `04-defi.json` n° 4 : quasi-doublon
x³ + ax² + 5x + 7 de centre I(2 ; b) refait `math-3eme-sec-sciences-exp/07-etude-de-fonctions/exercices/04-defi.json` n° 1 et `math-bac-techniques/04-etude-de-fonctions/exercices/04-defi.json` n° 2. La tâche est aussi proche du boss n° 7. Remplacer par (`numeric`, d3) :

- `prompt` : « Les fonctions f et g sont définies sur IR par :\nf(x) = x² − 6x + 11\ng(x) = x² + 4x + 9\nLa courbe de g se déduit de celle de f par la translation de vecteur u i⃗ + v j⃗. Donne la valeur de u + v. »
- `answerKey` : `{"value": -2}`
- `explanation` : « f(x) = (x − 3)² + 2 et g(x) = (x + 2)² + 5. Or x + 2 = (x + 5) − 3, donc g(x) = f(x + 5) + 3. La courbe de f(x + a) + b se déduit par le vecteur −a i⃗ + b j⃗ : ici −5 i⃗ + 3 j⃗, donc u + v = −5 + 3 = −2. Répondre 8, c'est prendre u = +5 et inverser le sens de la translation. »

### M6 — `cours.md` : croissance de x³ et de x² admise sans preuve, puis utilisée
Le `::: verifie` de « Variations et opérations » affirme « x³ et x sont croissantes », l'exemple affirme que x² l'est sur ]0 ; +∞[, et le défi n° 1 s'appuie sur x³. Ni ce cours ni celui de 2ᵉ (chapitres 12 et 13) n'établit x³. Une phrase suffit :

- Section « Sens de variation », ancien : « 4. f est strictement croissante sur [3 ; +∞[. » suivi du `:::` fermant → ajouter après ce `:::` le paragraphe : « Deux résultats utiles, par le même calcul : pour x ↦ x², T = x₁ + x₂, positif sur [0 ; +∞[ ; pour x ↦ x³, T = x₁² + x₁x₂ + x₂² = (x₁ + x₂/2)² + 3x₂²/4 ≥ 0. Donc x² est croissante sur [0 ; +∞[ et x³ est croissante sur IR. »
- Section « Variations et opérations », `::: verifie`, ancien : « x³ et x sont croissantes ; les multiplier » → « x³ et x sont croissantes sur IR (vu avec le taux de variation) ; les multiplier »

## MINOR

- **m1 — `04-defi.json` n° 1** (point signalé par l'auteur). Question recevable : c'est l'Ex. 12 du manuel, et l'explication passe par la définition sans la règle absente. Trois retouches :
  - `explanation` ne réfute pas x ↦ f(−x). Ancien : « pour f(x) = x, x f(x) = x² n'est pas monotone. » → « pour f(x) = x, f(−x) = −x décroît et x f(x) = x² n'est pas monotone. »
  - Cours, `::: methode` de « Variations et opérations ». Ancien : « Si les sens diffèrent, revenir au taux de variation. » → « Si aucune règle ne s'applique, revenir au taux de variation ou à la définition : partir de x₁ ≤ x₂ et comparer les images. »
  - `difficulty` 2 → 3 (six preuves ou contre-exemples) et déplacer la question après le n° 3 pour garder la rampe.
- **m2 — `02-boss.json` n° 7** : « On suppose 3a + 1 ≠ 0. » est inutile (D symétrique donne b = −3, puis a = 2) et souffle b = −3. Ancien : « On suppose 3a + 1 ≠ 0. Donne la valeur de a + b. » → « Donne la valeur de a + b. »
- **m3 — `cours.md`, légende de la figure des extremums** : B est un minimum, il ne « domine » pas. Ancien : « B et D ne dominent que leurs voisins » → « B et D ne se comparent qu'à leurs voisins ».
- **m4 — `03-revision.json` n° 2** : 2x + 1, x², 1/(x + 1) sur [0 ; 1] et x + 1/x sont les quatre fonctions de l'Ex. 17 du manuel, sans changement de données (le brief demande d'autres données). Option a : « x ↦ 2x + 1 sur [0 ; 5] » → « x ↦ 7 − 3x sur [0 ; 4] » ; option c : « x ↦ 1/(x + 1) sur [0 ; 1] » → « x ↦ 1/(x − 2) sur [3 ; 6] ». Explication : « 2x + 1 reste entre 1 et 11 sur [0 ; 5] ; 1/(x + 1) entre 1/2 et 1 sur [0 ; 1] » → « 7 − 3x reste entre −5 et 7 sur [0 ; 4] ; 1/(x − 2) entre 1/4 et 1 sur [3 ; 6] ». Clé inchangée.
- **m5 — `01-pratique.json` n° 6** : l'explication ne dit rien de [−3 ; −2] ∪ [3 ; 5]. Ajouter à la fin : « Sur [3 ; 5] la courbe monte, mais elle passe au-dessus de l'axe après 4. »
- **m6 — graduations traversées par une courbe** (lisibles, à dégager) :
  - `04-defi.json` n° 2 : `<text x="83" y="80.1"` → `<text x="92" y="80.1"` (le 1) et `<text x="217" y="80.1"` → `<text x="208" y="80.1"` (le 5) ;
  - `03-revision.json` n° 7 : `<text x="83" y="168.7"` → `<text x="96" y="168.7"` (le −2) et `<text x="217" y="168.7"` → `<text x="208" y="168.7"` (le 2).

## Figures

Les 16 sont vraies : sommets, extrémités, zéros et points communs recalculés depuis le SVG. Aucune étiquette coupée par le bord, aucune clé écrite sur le dessin.

- **Translation (`03-revision` n° 1)** : bonne après retouche. (C) : (−3 ; −1), (−1 ; 2), (0 ; 0), (1 ; −1). (C′) : (1 ; 1), (3 ; 4), (4 ; 2), (5 ; 1). Chaque point est décalé de (4 ; 2), donc f(x − 4) + 2. Les deux courbes ne se chevauchent pas et leurs noms sont lisibles.
- **Trinôme (`04-defi` n° 2)** : l'élève peut répondre. L'énoncé donne les trois points et prévient que la figure est partielle : a = −2, axe x = 3, maximum f(3) = 8. La coupure, vers y = 3,7, empêche de lire la réponse sans induire en erreur.

## Points signalés par l'auteur

1. Défi n° 1, opposé d'une fonction décroissante : acceptable, voir m1.
2. Croissance de x³ et de x² admise : à corriger, voir M6. Celle de x ↦ x (affine) peut rester admise.

## Verdict

32 questions re-résolues, 16 figures vérifiées. **1 BLOCKER, 6 MAJOR, 6 MINOR. À corriger avant livraison** ; contre-vérification à limiter à B1, M1 à M6 et aux questions réécrites.

## Contre-vérification

Portée : les endroits modifiés par le commit `9942e05d2`, avec les nouveaux numéros. Calculs refaits par script, figures retouchées rendues en PNG et regardées, gates relancés.

| Point | Où (nouveau n°) | Résultat |
| ----- | --------------- | -------- |
| B1 | boss n° 2 | Corrigé. Énumération des 120 ordres sous les dépendances logiques : un seul reste valide, a, b, c, d, e, qui est la clé. L'ancienne version en admettait quatre (et non deux, comme écrit plus haut) : abcde, bacde, bcade, bcdae. Chaque inégalité affichée a été contrôlée sur des couples tirés au hasard dans ]−4 ; +∞[. |
| M1 | quiz n° 1 | Juste. Seul −1 n'a pas d'image ; f(−5) = −3/4, f(0) = 2, f(4) = 0. |
| M2 | quiz n° 2 | Juste. f(6) = 28 ; les erreurs citées redonnent 24, 16 et 7. |
| M3 | quiz n° 5 | Juste. 4 − 5 = −1. Un exemple où seuls 5 et −1 manquent montre que −5, −3 et 3 peuvent avoir une image : clé unique. Étiquette retirée de `coursePitfalls`. |
| M4 | révision n° 6 | Juste. Testé sur trois fonctions : seule f(−1) > f(4) est vraie. f(0) = f(2) vient bien de a − x. |
| M5 | défi n° 4 | Juste. Solution unique u = −5, v = 3, donc −2 ; l'erreur de sens donne bien 8. |
| M6 | cours, deux endroits | Juste. T = x₁ + x₂ pour x², et l'identité de T pour x³ est vérifiée. La somme de carrés est ≥ 0, donc la conclusion « croissante » convient. |
| m1 | défi n° 3, cours | Fait : f(−x) réfutée, phrase de méthode ajoutée, difficulté 3, rampe 2-2-3-3-3-3. |
| m2 | boss n° 7 | Fait. Sans l'hypothèse, a = 2 et b = −3 restent uniques : −1. |
| m3 | cours | Fait. |
| m4 | révision n° 2 | Fait. Bornes −5 et 7, puis 1/4 et 1 ; clé a, c, e inchangée. |
| m5 | pratique n° 6 | Fait, phrase exacte. |
| m6 | défi n° 1, révision n° 7 | Fait. Les quatre étiquettes sont dégagées et rien d'autre n'a changé dans ces dessins. |

**Quasi-doublons** : les questions remplacées n'ont pas de voisin de même tâche dans les 14 164 questions de maths (ressemblance maximale 0,40, avec des tâches différentes).

**Gates** : `content:check`, `content:qa:strict`, `content:figures:check` et `content:tranche` sur le chapitre 02 sont verts ; clé la plus longue 0/18.

**Reste, facultatif (MINOR)** — révision n° 7 : le décalage que j'avais proposé pour « −2 » est un peu fort, l'étiquette se rapproche de « −1 ». La lecture reste possible, car le point est marqué. `<text x="96" y="168.7"` → `<text x="91" y="168.7"`.

**Verdict : publiable.** 0 BLOCKER, 0 MAJOR, 1 MINOR facultatif.
