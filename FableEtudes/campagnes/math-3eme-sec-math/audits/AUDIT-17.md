# AUDIT-17 : Nombres complexes

**Verdict : À CORRIGER. 0 BLOCKER, 3 MAJOR (doublons), 7 MINOR.** 30 clés sur 30 confirmées : résolues sans voir les clés, puis recalculées par script
(sympy, `scratchpad/audit-17/calc.py`). Exemples et `::: verifie` du cours tous recalculés, tous justes. Le chapitre n'a pas été modifié.

## MAJOR

**M1. `exercices/04-defi.json` Q4 : question identique au bac.** `math-bac-math/10-nombres-complexes`, `16-devoir-racines-unite-module…` Q6 :
« |z| = |1/z| = |1 − z| », mêmes nombres, mêmes solutions, écrites là-bas en exponentielle. Remplacer par (QCM, clé **c**, difficulté 3) :

- Énoncé : « Dans le plan complexe rapporté à un repère orthonormé direct (O, u⃗, v⃗), quel est l'ensemble des points M d'affixe z non nulle tels que
  z + 1/z soit réel ? »
- a « L'axe (O, u⃗) privé de O, et lui seul » ; b « Le cercle de centre O et de rayon 1, et lui seul » ;
  **c « L'axe (O, u⃗) privé de O et le cercle de centre O, de rayon 1 »** ; d « L'axe (O, v⃗) privé de O et le cercle de centre O, de rayon 1 ».
- Explication : « Avec z = x + iy, 1/z = (x − iy)/(x² + y²). La partie imaginaire de z + 1/z est y(1 − 1/(x² + y²)). Elle est nulle si y = 0 ou si
  x² + y² = 1. »
- c et d ont la même longueur : la clé n'est pas strictement la plus longue. Pas d'étiquette nécessaire.

**M2. `exercices/04-defi.json` Q1 : re-chiffrage du chapitre 13.** `13-produit-scalaire-plan/04-defi` Q4 : « MA = 2MB, AB = 6 », centre et rayon
demandés. Ici, MA = 2MB avec AB = 3 : même figure à l'échelle 1/2. Remplacer par (QCM, clé **c**, difficulté 3) :

- Énoncé : « Dans le plan complexe rapporté à un repère orthonormé direct (O, u⃗, v⃗), que forment les points M d'affixe z tels que
  z z̄ = 3(z + z̄) + 16 ? »
- a « Un cercle de rayon 5, centré au point d'affixe −3 » (`math.cplx.centre-cercle-signe`) ; b « Un cercle de rayon 4, centré au point d'affixe 6 » ;
  **c « Un cercle de rayon 5, centré au point d'affixe 3 »** ; d « Un cercle de rayon 4, centré au point d'affixe 3 ».
- Explication : « Avec z = x + iy : x² + y² = 6x + 16, soit (x − 3)² + y² = 25. C'est |z − 3| = 5. »

**M3. `exercices/01-pratique.json` Q4 : re-chiffrage d'une annale du bac.** `math-bac-math/10-nombres-complexes`, `20-examen-2009-controle…` Q1 :
« z de module 2. Que vaut z z̄ ? ». Ici, module 7. Remplacer par (numérique, difficulté 1) :

- Énoncé : « Soit z = a + 6i, où a est un réel strictement positif. Le module de z est 10. Calcule a. » `answerKey` : `{"value": 8}`.
- Explication : « |z|² = a² + 6² = 100, donc a² = 64. Comme a > 0, a = 8. »
- zz̄ reste travaillé par la question M2 et par le défi Q2.

## MINOR

**m1. `cours.md`, figure 3 (argument de −2 − 2i√3) : « v⃗ » et « O » se chevauchent.** Remonter le libellé v et sa flèche : `y="73.4"` → `y="60.4"` et
`M 148.0 61.4` → `M 148.0 48.4`. Correction rendue en image : plus de chevauchement.

**m2. `resume.md`, ligne « Rotation », et `cours.md` : rotation à garder comme conséquence, pas comme résultat.** Voir « Rotation » plus bas.
Résumé : fondre la ligne dans « Produit » : « **Produit** : modules multipliés, arguments ajoutés. Donc multiplier par cos θ + i sin θ fait tourner M(z)
autour de O de l'angle θ. » Cours : « Multiplier z **non nul** par cos θ + i sin θ… » (0 n'a pas d'argument).

**m3. `cours.md` : exposants négatifs jamais posés.** Le quiz Q3 demande i⁻⁹ ; le cours ne montre que i²² et 1/zⁿ (le manuel le fait p.95, activité 5).
Après l'encadré de l'inverse, ajouter : « On note z⁻ⁿ = 1/zⁿ. Par exemple, i⁻³ = 1/i³ = 1/(−i) = i. »

**m4. `cours.md`, section Argument : « La forme polaire de M ».** Le manuel (p.101) parle de la forme polaire de **z**. Écrire « La forme polaire de z ».

**m5. `cours.md`, encadré « Ensembles de points » : un seul sens.** « M est sur le cercle » n'énonce pas l'ensemble. Écrire « l'ensemble des points M(z)
tels que |z − a| = r est le **cercle** de centre A et de rayon r » ; de même « … tels que |z − b| = |z − c| est la **médiatrice** de [BC] ».

**m6. `exercices/01-pratique.json` Q3 : étiquettes interverties.** Lire z_A − z_B = −5 + 3i (mauvais ordre) donne 7 − 2i, l'option a ; soustraire au lieu
d'ajouter donne −7 + 2i, l'option b. Mettre `math.vec.coordonnees-vecteur-inversees` sur **a** et `math.num.operation-inverse-appliquee` sur **b**.

**m7. Deux étiquettes manquantes.** `03-revision` Q1, option c, 3 − (4/3)i : résoudre 3z = 9 − 4i, c'est prendre z̄ pour z ; ajouter
`math.cplx.conjugue-confondu` (elle reste juste sur b). `02-boss` Q1, option b, {−2 ; 2 ; −1 ; 1} : z² = −1 résolu par ±1 ; ajouter
`math.cplx.carre-negatif-sans-i`.

## Points demandés

- **Rotation : dans les bornes, justifiée.** La fiche inclut « rotation de centre O illustrée (p.102) » et exclut « l'écriture complexe des transformations
  comme résultat de cours ». Le cours reste du bon côté : phrase hors encadré, déduite du produit (module gardé, argument augmenté de θ), centre O seul, rien
  d'attribué au manuel. Le manuel s'en sert aussi p.106 (ex. 13, 15 c) et p.107. Le boss Q5 se résout par module et argument. Seul le résumé la met au rang
  des résultats : m2.
- **Autres bornes : respectées.** Pas d'exponentielle, pas de Moivre pour n quelconque ((1 + i)⁸ passe par (2i)⁴), aucune équation à coefficients complexes ;
  le boss Q1 se ramène à z² = α, α réel.
- **Doublons avec `math-bac-math/10`** : toutes les questions lues, missions d'annales et devoirs compris : M1 et M3. Proches mais admis : défi Q3 et
  annales Q4 (triangle équilatéral, aire, mais ici A quelconque et j donné) ; révision Q4 et annales Q5 (médiatrice, là-bas par |Z| = 1).
- **Autres chapitres du bac** (recherche par motifs, pas une lecture complète) : défi Q5 (i z̄) voisin de `14-coniques/10-devoir…` Q3-4 (2i z̄, rapport et
  axe d'une similitude) ; admis, la tâche ici est de reconnaître une symétrie.
- **Doublons avec 14, 15, 16** : aucun. Avec 13 : M2. Avec `math-2eme-sec-sciences-info` (par motifs) : la médiatrice et la bicarrée y sont dans ℝ, sans
  affixe ni solution non réelle ; admis.
- **Paires proches** (8 au `content:tranche`, toutes internes) : boss Q3 (cercle après factorisation de 1 + i), boss Q6 (distance maximale par
  l'inégalité triangulaire) et révision Q4 (équation d'une médiatrice) partagent la phrase du repère, pas la tâche. Les cinq autres paires aussi. Admises.
- **Options** : dans chaque QCM, quatre objets différents ; distracteurs tous faux.
- **Figures** : les 4 rendues. 1, 2 et 4 conformes (coordonnées, angles, libellés sans chevauchement, y compris les libellés changés) ; 3 : m1.
- **Indices de forme** : clé strictement la plus longue 0 sur 14, positions 3/4/4/3, aucune explication qui cite un rang.
- **Gates** : `content:check` et `content:figures:check` passent ; `content:qa:strict` : 12 erreurs, toutes au chapitre 18, aucune ligne sur le 17.
