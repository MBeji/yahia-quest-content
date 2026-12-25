## 2.6 Chapitre 6 — Fonctions circulaires (manuel 222351, p.100–107)

*1ʳᵉ partie, chapitre 6.* Pas de page de garde ni de plan : le chapitre s'ouvre par « INTRODUCTION » (p.100). Titres du manuel : Introduction (Act. 1 à 4) ; Cours (Act. 5 à 7) ; « Etude de la fonction sinus » (Act. 8–9) ; « Etude de la fonction cosinus » (Act. 10–12) ; « Etude de fonctions de type : x ↦ cos(ax+b) ou : x ↦ sin(ax+b) » (Act. 13 à 16) ; Exercices et Problèmes (14). Le chapitre est bâti **uniquement sur des activités** : un seul encadré (la sinusoïde, p.102), aucun théorème encadré.

### Introduction (p.100)

- **Activité 1** : « Nous avons établi que T = 2π est la période de la fonction sinus ». 1) donner trois intervalles de ℝ pouvant être domaine d'étude de la fonction sinus ; 2) même question pour cosinus. (Complément du lecteur : tout intervalle d'amplitude 2π convient, p. ex. [0, 2π], [−π, π], [π, 3π].)
- **Activité 2** : 1) montrer que la fonction cosinus est paire et qu'on peut réduire le domaine d'étude à [0, π] ; 2) montrer que la fonction sinus est impaire et qu'on peut réduire le domaine d'étude à [0, π].
- **Activité 3** : plan muni d'un repère orthonormé (o, i⃗, j⃗), points M(x, sinx) et M'(x+2π, sinx). 1) a) vérifier que M et M' sont des points de la courbe S de la fonction sinus ; b) montrer que MM'⃗ = 2π i⃗ ; interpréter géométriquement ce résultat. 2) Quel lien déduit-on entre la partie de S correspondant à [a, a + 2π] et celle correspondant à [a − 2π, a] ? (a réel quelconque). (Complément du lecteur : M' est l'image de M par la translation de vecteur 2π i⃗ ; la partie sur [a, a+2π] est l'image de celle sur [a−2π, a] par cette translation.)
- **Activité 4** : faire le même travail que l'activité 3 pour la fonction cosinus et sa courbe C dans (o, i⃗, j⃗).

### Cours — activités

**Dérivées et limites (p.101)**

- **Activité 5** : a et b réels, a ≠ 0 ; recopier et compléter : 1) la fonction u : x ↦ sin(ax+b) est dérivable sur ℝ et pour tout réel x, u'(x) = … ; 2) la fonction v : x ↦ cos(ax+b) est dérivable sur ℝ et pour tout réel x, v'(x) = … ; 3) lim_{x→0} sinx/x = … (Complément du lecteur : a cos(ax+b) ; −a sin(ax+b) ; 1.)
- **Activité 6** : calculer a) lim_{t→0} sin wt / t (w ∈ ℝ*) ; b) lim_{t→0} sin αt / sin βt (α et β deux réels non nuls) ; c) lim_{t→π/2} cos t / (t − π/2). (Complément du lecteur : w ; α/β ; −1.)
- **Activité 7** : déterminer la fonction dérivée de : f : t ↦ sin(wt + φ), w ∈ ℝ*, φ ∈ ℝ ; g : t ↦ cos(wt + φ), w ∈ ℝ*, φ ∈ ℝ ; h : x ↦ cos[½(π − 3x)] ; k : x ↦ sin(2x − 1) ; u : x ↦ 2 sin3x ; v : x ↦ ⅓ cos3x. (Complément du lecteur : w cos(wt+φ) ; −w sin(wt+φ) ; (3/2) sin[½(π−3x)] ; 2cos(2x−1) ; 6cos3x ; −sin3x.)

**Étude de la fonction sinus (p.102)**

- **Activité 8** : u : [0, π] → ℝ, x ↦ sinx, S sa courbe dans un repère orthogonal (o, i⃗, j⃗). 1) en utilisant le cercle trigonométrique, recopier et compléter le tableau de signe de sinx (0 en x = 0 et en x = π) ; 2) utiliser le résultat pour dresser le tableau de variation de u ; 3) a) équation cartésienne de la tangente à S au point K(π/2, 1), qu'en déduit-on ? b) montrer que Δ₁ : y = x est la tangente à S en O ; montrer que Δ₂ : y = −x est la tangente à (S) en L(π, 0) **[sic]**. Version juste (complément du lecteur) : u'(π) = cos π = −1 et u(π) = 0, donc la tangente en L est y = −(x − π) = **−x + π**, non y = −x (qui ne passe pas par L).
  Remarque (complément du lecteur) : le tableau de signe demandé est celui de **sinx**, alors que les variations de u se lisent sur u'(x) = **cosx** ; les deux activités 8 et 10 se complètent.
  - Figure : cercle trigonométrique de centre O, demi-cercle supérieur surligné (de 0 à π, π/2 en haut), point M dans le 2ᵉ quadrant (environ 3π/4), angle x marqué depuis le demi-axe [O, 0), projection de M sur l'axe vertical notée « sinx ».
  - Tableau de variation (complément du lecteur) : u croissante sur [0, π/2] de 0 à 1, décroissante sur [π/2, π] de 1 à 0 ; tangente en K : y = 1, horizontale (maximum).
- **Activité 9** : 1) reproduire la représentation graphique de sinus sur [0, π] et la compléter sur [−π, π] sans faire une autre étude ; 2) refaire dans un nouveau repère la représentation graphique de sinus sur [−3π, 3π] ; 3) sans faire de calcul, donner une équation cartésienne de la tangente à C [sic : la courbe de sinus est nommée S dans ce chapitre] en chacun des points d'abscisse 3π, 7π/2 et −2π. (Complément du lecteur : y = −x + 3π ; y = −1 ; y = x + 2π.)
  - Figure : arche de sinus de O(0, 0) à (π, 0), maximum 1 en π/2 avec tangente horizontale (double flèche), demi-tangente de pente 1 en O et de pente −1 en (π, 0) ; axes gradués −π, π, 1, −1.

**Étude de la fonction cosinus (p.103–104)**

- **Activité 10** : v : [0, π] → ℝ, x ↦ cosx, C sa courbe dans un repère orthogonal (o, i⃗, j⃗). 1) en utilisant le cercle trigonométrique, recopier et compléter le tableau de signe de cosx (0 en π/2) ; 2) dresser le tableau de variation de v ; 3) équation cartésienne de la tangente à C « en O » **[sic]**, au point R d'abscisse π et au point T d'abscisse π/2. Version juste (complément du lecteur) : C ne passe pas par O ; il s'agit du point **d'abscisse 0**, soit (0, 1). Tangentes : y = 1 en (0, 1) ; y = −1 en R(π, −1) ; y = −x + π/2 en T(π/2, 0).
  - Figure : même cercle trigonométrique, projection de M sur l'axe horizontal notée « cosx ».
  - Tableau de variation (complément du lecteur) : v décroissante sur [0, π] de 1 à −1.
- **Activité 11** : on donne la représentation graphique de cosinus sur [0, π] ; la reproduire et la compléter d'abord sur [−π, π], puis sur [−3π, 3π].
  - Figure : courbe de (0, 1) à (π, −1) coupant l'axe des abscisses en π/2 ; demi-tangentes horizontales en 0 et en π, tangente de pente −1 en π/2.
- **Activité 12** (p.103–104) : courbes C (cosinus) et S (sinus) dans un même repère orthonormé (o, i⃗, j⃗) ; t la translation de vecteur (π/2) i⃗. a) M(x, cosx) un point de C ; déterminer son image M' par t et montrer que M' est un point de S ; b) N(x, sinx) un point de S ; montrer que N est l'image par t d'un point de C ; c) conclure. (Complément du lecteur : M'(x + π/2, cosx) et sin(x + π/2) = cosx ; donc S = t(C).)
  - Figure p.104 : C en bleu, S en rouge, sur environ [−3π, 3π] ; graduations −2π, −π, −π/2, π/2, π, 2π ; ordonnées 1 et −1.

**Étude de fonctions de type x ↦ cos(ax+b) ou x ↦ sin(ax+b) (p.104–105)**

- **Activité 13** (p.104) : g(x) = sin(2x − π/6) sur ℝ, (C) sa courbe dans un repère orthogonal (O, i⃗, j⃗). 1) a) période de g et domaine d'étude D ; b) calculer g'(x) pour tout x ∈ D ; 2) a) montrer : { cos(2x − π/6) = 0 et x ∈ [0, π] } ⇔ x ∈ {π/3, 5π/6} ; b) tableau de variation de g sur [0, π] ; 3) a) tracer la partie (C₀) de (C) correspondant à D ; b) en déduire la construction de (C) en précisant les étapes.
  - (Complément du lecteur, équivalence vérifiée : période π, D = [0, π] ; g'(x) = 2cos(2x − π/6) ; g(0) = −1/2, croissante jusqu'à g(π/3) = 1, décroissante jusqu'à g(5π/6) = −1, croissante jusqu'à g(π) = −1/2 ; (C) s'obtient par les translations de vecteurs kπ i⃗, k ∈ ℤ.)
- **Activité 14** (p.104–105) : h(x) = cos(−(2/3)x + π/3) sur ℝ, (H) sa courbe dans un repère orthogonal. 1) a) période de h et domaine d'étude D ; b) calculer h'(x) sur D ; 2) a) montrer : { sin(−(2/3)x + π/3) = 0 et x ∈ [0, 3π] } ⇔ x ∈ {π/2, 2π} ; b) tableau de variation de h sur [0, 3π] ; 3) a) tracer la partie (H₀) correspondant à D ; b) en déduire la construction de H en précisant les étapes.
  - (Complément du lecteur, équivalence vérifiée : période 3π ; h'(x) = (2/3) sin(−(2/3)x + π/3) ; h(0) = 1/2, croissante jusqu'à h(π/2) = 1, décroissante jusqu'à h(2π) = −1, croissante jusqu'à h(3π) = 1/2.)
- **Activité 15** (p.105) : 1) f : t ↦ sin(−t + 2π/3) ; étudier f et tracer sa courbe sur [−2π, 2π] dans un repère orthonormé (O, i⃗, j⃗). 2) étudier f et tracer sa courbe (C) dans le repère orthonormé dans chacun des cas : a) f : x ↦ cos(−2x − π/3) ; b) f : x ↦ sin(½x + π/6) ; c) f : x ↦ cos3x.
- **Activité 16** (p.105) : sur le graphique sont tracées les courbes C₁ et C₂ de deux tensions U₁(θ) et U₂(θ) définies sur [0, +∞[, de la forme U(θ) = a sin(θ + φ), a ∈ ℝ*, φ ∈ ℝ. Déterminer pour chacune a et φ par lecture graphique.
  - Figure (lu sur la figure) : abscisses graduées 0,5π ; π ; 1,5π ; … ; 3,5π, ordonnées de −2 à 3. C₁ (bleu-gris) : part de O, maximum 2 en 0,5π et 2,5π, zéros en π, 2π, 3π, minimum −2 en 1,5π et 3,5π. C₂ (rouge) : U₂(0) ≈ −0,7 ; premier zéro ≈ π/6 ; maximum ≈ 1,4 vers 2π/3 ; zéro vers 7π/6 ; minimum ≈ −1,4 vers 5π/3.
  - (Complément du lecteur : C₁ : a = 2, φ = 0 ; C₂ : a ≈ 1,4, φ ≈ −π/6, cohérent avec 1,4 × sin(−π/6) = −0,7.)

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Sinusoïde** (p.102, note en marge, filet rose) — « Une courbe d'équation : y=b sin(ax+ c) avec ab ≠ 0 s'appelle une sinusoïde »

**C'est le seul encadré du chapitre.** Autres énoncés affirmés dans les activités (verbatim) :
- (p.100) « Nous avons établi que T=2 π est la période de la fonction sinus ».
- (p.107, ex. 14) « On dit qu'un mobile a un mouvement vibratoire simple lorsqu'il est animé d'un mouvement rectiligne dont la loi horaire est définie par x(t) = a.cos(wt+φ) où a, w et φ sont des réels avec w ≠ 0. La représentation graphique de la fonction : t ↦ x(t) est appelée diagramme des espaces celle de la fonction : t ↦ x'(t) est appelée diagramme des vitesses et celle de la fonction t ↦ x''(t) est appelée diagramme des accélérations. »

Résultats que les activités font établir, non encadrés par le manuel (complément du lecteur, déduits des activités 1 à 15) : sinus et cosinus de période 2π ; sinus impaire, cosinus paire ; (sin(ax+b))' = a cos(ax+b), (cos(ax+b))' = −a sin(ax+b) ; lim_{x→0} sinx/x = 1 ; S image de C par la translation de vecteur (π/2) i⃗ ; x ↦ sin(ax+b) et x ↦ cos(ax+b), a ≠ 0, de période 2π/|a|.

### Exemples et exercices résolus

Néant : aucun exemple ni exercice résolu dans le chapitre.

### Activités calculatrice / logiciel

Néant.

### Résumé du chapitre

Néant : le chapitre passe des activités (p.105) aux exercices (p.106).

### Exercices et problèmes (p.106–107) — 14 exercices

- **Ex. 1** (p.106) : f : t ↦ sin(wt + φ), w ∈ ℝ*, φ ∈ [0, π/2]. 1) déterminer w et φ pour que la période de f soit égale à π et que f(0) = 1/2 ; 2) étudier la fonction f obtenue et tracer sa courbe dans un repère orthonormé (O, i⃗, j⃗). (Complément du lecteur : φ = π/6 ; mais w ∈ ℝ* laisse **deux** valeurs, w = 2 ou w = −2 ; préciser w > 0 pour une réponse unique.)
- **Ex. 2** (p.106) : g : x ↦ 2cos²x − 1. 1) trouver deux réels a et b tels que pour tout réel x, g(x) = sin(ax+b) ; 2) étudier g et tracer sa courbe dans un repère orthonormé.
- **Ex. 3 à 8** (p.106), consigne commune : étudier les variations de f et construire sa courbe dans un repère orthonormé (O, i⃗, j⃗) :
  - **Ex. 3** : f(x) = sin(½x)
  - **Ex. 4** : f(x) = sin(−2x)
  - **Ex. 5** : f(x) = cos(π/3 − x)
  - **Ex. 6** : f(x) = cos(2x − π/4)
  - **Ex. 7** : f(x) = cos(3x − 3π/4)
  - **Ex. 8** : f(x) = cos((π/2)x)
- **Ex. 9** (p.106) : 1) tracer dans un repère orthonormé la courbe C d'équation y = sinx ; 2) montrer que la courbe C' d'équation y = sin(x + 2π/3) se déduit de C par une translation que l'on précisera ; 3) construire C' dans le repère.
- **Ex. 10** (p.106) : la courbe C₁ d'équation y = cosx étant tracée dans un repère orthonormé, tracer dans ce repère la courbe d'équation y = |cosx|.
- **Ex. 11** (p.106) : h : x ↦ cosx + |cosx| ; construire la courbe de h dans un repère orthonormé.
- **Ex. 12** (p.106) : 1) étudier f : x ↦ 2sin2x et construire sa courbe dans un repère orthonormé ; 2) en déduire la courbe de g : x ↦ 2sin2x − 1.
- **Ex. 13** (p.106) : g : [0, π] → ℝ, x ↦ a sin2x + b(1 + cos2x). 1) déterminer a et b sachant que « f » [sic : lire g] admet un extremum au point x₀ = 5π/12 et g(0) = 2√3 ; 2) a) montrer que pour tout x de [0, π], g(x) = 2cos(2x + π/6) + √3 ; b) étudier les variations de g ; 3) h : [0, π] → ℝ, x ↦ (1 + cos2x)/(√3 + 2cos(2x + π/6)) : déterminer le domaine de définition de h. (Complément du lecteur : données cohérentes, a = −1, b = √3 ; dénominateur nul en π/3 et π/2.)
- **Ex. 14** (p.107) : mouvement vibratoire simple (définition verbatim ci-dessus). 1) loi horaire x(t) = 2cos(−t + π/3) : construire le diagramme des espaces ; 2) loi horaire z(t) = sin(t − π/4) : a) montrer qu'il s'agit d'un mouvement vibratoire simple ; b) construire les diagrammes des espaces, des vitesses et des accélérations.

### Math et culture

Néant dans ce chapitre.

### Vocabulaire et notations du manuel

- Vocabulaire : période, domaine d'étude, fonction paire / impaire, tableau de signe, tableau de variation, tangente, translation, sinusoïde, extremum, tension, loi horaire, mouvement vibratoire simple, diagramme des espaces / des vitesses / des accélérations.
- Notations : courbes S (sinus) et C (cosinus), puis (C), (H), parties (C₀), (H₀) ; repère (o, i⃗, j⃗) ou (O, i⃗, j⃗) ; f : x ↦ … ; pulsation imprimée « w » (non ω), phase φ ; sinx, cosx sans parenthèses, majuscule irrégulière (« Sinx », « Cosx ») ; intervalles à crochets français [0, π], [0, +∞[ ; ℝ* ; dérivées f', x'' ; a.cos(wt+φ).

### Bornes de scope observées

- ✅ INCLUS : périodicité 2π, parité, réduction du domaine d'étude ; étude et courbes de sinus et cosinus ; passage de C à S par translation ; dérivées de sin(ax+b), cos(ax+b) ; limites déduites de sinx/x ; étude complète de x ↦ sin(ax+b), x ↦ cos(ax+b) (période, variations, courbe, prolongement par translations) ; courbes déduites (|cosx|, cosx + |cosx|, 2sin2x − 1) ; lecture de a et φ sur un graphique ; oscillation simple (ex. 14).
- ⛔ EXCLU : fonction tangente (absente du chapitre) ; formule générale de la période 2π/|a| (jamais énoncée, seulement à trouver sur des exemples) ; fonctions réciproques ; équations trigonométriques en général (seulement les annulations de la dérivée sur un intervalle).

### Sondage et incertitudes

Pages 100 à 107 toutes lues sur image. `[sic]` : 4 — p.102 (tangente en L : y = −x au lieu de y = −x + π) ; p.102 (courbe C au lieu de S, Act. 9) ; p.103 (tangente à C « en O », lire au point d'abscisse 0) ; p.106 (« f » au lieu de g, ex. 13). Signalé sans `[sic]` : ex. 1, w non unique. `[?]` : 0. Coquilles de langue du manuel (« Monter que », « repaire ») rectifiées dans l'énoncé.

---

## 2.7 Chapitre 7 — Suites réelles (manuel 222351, p.108–131)

*1ʳᵉ partie, chapitre 7.* Titres du manuel : Introduction (Act. 1–3) ; Suites arithmétiques (Act. 4–12) ; Suites géométriques (Act. 13–18) ; Raisonnement par récurrence (Act. 19–24) ; Suites monotones (Act. 25–28) ; Limite d'une suite (Act. 29–37) ; Suites de type U_{n+1} = aU_n + b (Act. 38–42) ; Suites homographiques (Act. 43–46) ; Résumé (p.124) ; Exercices et Problèmes (33, p.125–130) ; Math et Culture (p.131).

### Introduction (p.108)

- **Activité 1** : calculer les cinq premiers termes de : a) (U_n) définie sur ℕ par U_n = 2ⁿ − 1 ; b) V₀ = −2, V_{n+1} = 2V_n + 5 pour n ≥ 0 ; c) W₀ = 0, W_n = (2W_{n−1} + 1)/(W_{n−1} + 1) pour n ≥ 1 ; d) t_n = (3n² − 2)/n, n ∈ ℕ*. (Complément du lecteur : 0, 1, 3, 7, 15 ; −2, 1, 7, 19, 43 ; 0, 1, 3/2, 8/5, 21/13 ; 1, 5, 25/3, 23/2, 73/5.)
- **Activité 2** : dire si la suite est finie ou infinie : a) U_n = √(n² + 1) sur ℕ ; b) V_n = (−1)ⁿ, n ∈ {0, 1, 2, 3, 4, 5} ; c) S_n = (−1)ⁿ, n ∈ ℕ ; d) T_n = 1/n, n ∈ {1, 2, 3}. (Complément du lecteur : infinie, finie, infinie, finie.)
- **Activité 3** : W définie sur ℕ* par W_n = E(3/n) (E désigne la partie entière). a) quatre premiers termes ; b) W_n pour n ≥ 4. (Complément du lecteur : 3, 1, 1, 0 ; W_n = 0 pour n ≥ 4 : suite stationnaire.)

### Cours — activités

**Suites arithmétiques (p.109–111)**

- **Activité 4** (p.109) : lesquelles sont arithmétiques ? a) U_n = 3n + 2, n ∈ ℕ ; b) U_n = n², n ∈ ℕ ; c) U₀ = √2, U_{n+1} = U_n + n pour n ≥ 0 ; d) U₀ = 1, U_{n+1} = U_n − 2 pour n ≥ 0 ; e) U₀ = 0, U_n = U_{n−1} + 3 pour n ≥ 1 ; f) U₀ = −2, U_{n+1} = 2U_n + 5 pour n ≥ 0. (Complément du lecteur : a, d, e.)
- **Activité 5** (p.109) : 1) (U_n) arithmétique de premier terme U₀ et de raison r : rappeler l'expression de U_n en fonction de U₀ et r ; 2) (U_n) arithmétique sur ℕ, U₃ = 13 et U₈ = −7 : déterminer r et U₀. (Complément du lecteur : U_n = U₀ + nr ; r = −4, U₀ = 25.)
- **Activité 6** (p.109) : a, b réels donnés, U_n = an + b sur ℕ (« suite affine ») ; montrer que (U_n) est arithmétique et déterminer la raison.
- **Activité 7** (p.110) : calculer a) S₁ = 1 + 2 + … + n, n ∈ ℕ ; b) S₂ = 3 + 7 + 11 + … + 99 + 103 ; c) S₃ = Σ_{k=0}^{21} (2k − 3). (Complément du lecteur : n(n+1)/2 ; 26 termes, 1378 ; 22 termes, 396.)
- **Activité 8** (p.110) : (U_n) arithmétique de premier terme U₀ et de raison r, S_n = U₀ + U₁ + … + U_n. Calculer : 1) r et S_n lorsque n = 21, U₀ = 4, U_n = 67 ; 2) U₀ et U_n lorsque n = 15, r = −2, S_n = −192 ; 3) U₀ et S_n lorsque n = 10, U_n = 19, r = 2. (Complément du lecteur, n + 1 termes : r = 3, S = 781 ; U₀ = 3, U₁₅ = −27 ; U₀ = −1, S = 99.)
- **Activité 9** (p.110) : Ali est en train de lire un livre (qui commence à la page 1). La somme des numéros de toutes les pages déjà lues est 276 ; la somme des numéros des pages qui restent à lire est 805. 1) à quelle page en est Ali ? 2) combien de pages comporte ce livre ? (Complément du lecteur : 23 ; 46.)
- **Activité 10** (p.110) : les marches d'un escalier ont une hauteur de 18 cm, la première marche est située à 7 cm au-dessus du sol. 1) h_n : hauteur séparant le sol et la marche numéro n ; montrer que (h_n) est arithmétique, raison et premier terme ; 2) Ghassen doit monter 100 marches : à quelle hauteur se situe son appartement ? (Complément du lecteur : h₁ = 7, r = 18, h₁₀₀ = 1789 cm = 17,89 m.)
- **Activité 11** (p.111) : exprimer en fonction de n la somme des n premiers nombres entiers pairs ; comparer à la somme des n premiers nombres entiers ; expliquer.
- **Activité 12** (p.111) : D est la droite contenant les points A_n(n, U_n) ; montrer que (U_n) est arithmétique, premier terme et raison.
  - Figure (lu sur la figure) : droite passant par A₀(0, 1), A₁(1, 3), A₂(2, 5), A₃(3, 7). (Complément du lecteur : U₀ = 1, r = 2.)

**Suites géométriques (p.111–113)**

- **Activité 13** (p.111) : lesquelles sont géométriques ? a) U_n = 3ⁿ, n ∈ ℕ ; b) U_n = n², n ∈ ℕ ; c) U_n = 3/2ⁿ ; d) U₀ = 1, U_{n+1} = 3U_n pour n ≥ 0 ; e) U₀ = −2, U_{n+1} = 2U_n + 5 pour n ≥ 0. (Complément du lecteur : a, c, d.)
- **Activité 14** (p.111) : 1) rappeler l'expression de U_n en fonction de U₀ et q ; 2) (U_n) géométrique sur ℕ, U₃ = 3 et U₆ = 24 : déterminer q. (Complément du lecteur : q³ = 8, q = 2.)
- **Activité 15** (p.112) : U_n = aⁿ b sur ℕ, a et b réels non nuls ; montrer que (U_n) est géométrique et déterminer la raison.
- **Activité 16** (p.112) : calculer a) S₁ = x + x² + x³ + … + xⁿ, x ∈ ℝ ; b) S₂ = 1 + 10⁻¹ + 10⁻² + … + 10⁻ⁿ, n ∈ ℕ ; c) S₃ = Σ_{k=1}^{5} 3(1/2)^k ; d) S₄ = √2 − 2 + 2√2 − … − 32 + 32√2. (Complément du lecteur : a) distinguer x = 1 (S₁ = n) et x ≠ 1 ; b) (10/9)(1 − 10^{−(n+1)}) ; c) 93/32 ; d) raison −√2, 11 termes, S₄ = 63√2 − 62.)
- **Activité 17** (p.112) : ruban de papier de 0,1 mm d'épaisseur, plié en deux, puis encore en deux, etc., 8 pliages ; épaisseur (en mètres) obtenue ? (Complément du lecteur : 0,1 × 2⁸ = 25,6 mm = 0,0256 m.)
- **Activité 18** (p.112–113) : creuser un puits. Société 1 : 15 dinars pour le premier mètre, 20 dinars pour le deuxième, et chaque mètre supplémentaire coûte 5 dinars de plus que le précédent. Société 2 : 10 dinars pour le premier mètre, chaque mètre supplémentaire coûte 10 % de plus que le précédent. 1) exprimer en fonction de n les coûts C_n et C'_n du forage d'un puits de n mètres ; 2) a) contrat le plus avantageux pour l'agriculteur à 20 m ? b) à 50 m ? (Complément du lecteur : C_n = n(5n + 25)/2, C'_n = 100(1,1ⁿ − 1) ; 20 m : 1250 contre ≈ 572,75, société 2 ; 50 m : 6875 contre ≈ 11 639, société 1.)

**Raisonnement par récurrence (p.113–114)**

- **Activité 19** (p.113) : U₀ = 0, U_{n+1} = (1/3)U_n + 4 sur ℕ. On se propose de montrer que pour tout n ∈ ℕ, U_n < 6 ; propriété notée P_n. 1) énoncer P₀, est-elle vraie ? 2) a) énoncer P_{n+1} ; b) montrer que si P_n est vraie alors P_{n+1} est vraie ; 3) conclure.
- **Activité 20** (p.114) : 1) (U_n) arithmétique sur ℕ de raison r et de premier terme U₀ : montrer par récurrence que pour tout n ∈ ℕ, U_n = U₀ + nr ; 2) (U_n) géométrique sur ℕ « de raison r » [sic : lire raison q] et de premier terme U₀ : montrer par récurrence que U_n = qⁿU₀.
- **Activité 21** (p.114) : U₁ = 1, U_{n+1} = U_n/(1 + U_n) sur ℕ*. a) calculer U₂, U₃, U₄ ; b) conjecturer une expression de U_n pour n ≥ 1 et la montrer par récurrence. (Complément du lecteur : 1/n.)
- **Activité 22** (p.114) : montrer par récurrence : a) 1 + 2 + 3 + … + n = n(n+1)/2 pour tout n ∈ ℕ* ; b) 9ⁿ − 1 est un multiple de 8 pour tout n ∈ ℕ.
- **Activité 23** « étape indispensable » (p.114) : Q_n : « 4ⁿ + 1 est un multiple de 3 ». a) vérifier que 4^{n+1} + 1 = 3·4ⁿ + 4ⁿ + 1 ; b) en déduire que Q_n a un caractère héréditaire ; c) peut-on conclure que Q_n est vraie pour tout entier naturel n ? Note en marge : « Avec L'image de l'échelle : Il est indispensable de pouvoir mettre le pied sur le premier barreau ». (Complément du lecteur : non ; Q₀ est fausse, 4⁰ + 1 = 2, et Q_n est même fausse pour tout n.)
- **Activité 24** (p.114, Excel) : voir « Activités calculatrice / logiciel ».

**Suites monotones (p.115–116)**

- **Activité 25** (p.115) : 1) (U_n) arithmétique de raison r : étudier sa monotonie selon le signe de r ; 2) V_n = aⁿ : étudier, suivant les valeurs de a, la monotonie de V. (Complément du lecteur : a > 1 croissante ; a = 1 constante ; 0 < a < 1 décroissante ; a < 0 non monotone.)
- **Activité 26** (p.115) : U_n = n/2ⁿ sur ℕ*. 1) calculer U_{n+1} − U_n, en déduire le sens de variation ; 2) retrouver le résultat avec le rapport U_{n+1}/U_n. (Complément du lecteur : U_{n+1} − U_n = (1 − n)/2^{n+1} ≤ 0 ; décroissante, U₁ = U₂ = 1/2.)
- **Activité 27** (p.115) : U₀ = 0, U_{n+1} = √(U_n + 1) sur ℕ ; montrer par récurrence que U est croissante.
- **Activité 28** (p.115) : U_n = (2n − 1)/(n + 1) ; en étudiant les variations de f(x) = (2x − 1)/(x + 1), déduire le sens de variation de U. (Complément du lecteur : f'(x) = 3/(x+1)² > 0 ; croissante.)

**Limite d'une suite (p.116–120)**

- **Activité 29** (p.116) : cinq nuages de points ; indiquer les suites dont les termes généraux se rapprochent d'un nombre fini lorsque n augmente.
  - Figures (lu sur la figure ; formules = complément du lecteur, compatibles avec les points) : a) 1 ; 2,5 ; 3 ; 3,25 ; 3,4 ; … se rapproche de 4 [(4n+1)/(n+1)] ; b) 0 ; 0,2 ; 0,7 ; 1,5 ; 2,7 ; 4,2 ; 6 ; 8,2 ; 10,7 [n²/6] ; c) à partir de n = 1 : 6 ; 4 ; 3 ; 2,4 ; 2 ; … se rapproche de 0 [12/(n+1)] ; d) 5,3 ; 5 ; 4 ; 2,3 ; 0 ; −3 ; −6,7 ; −11 ; −16 [(16 − n²)/3] ; e) termes de signes alternés et d'amplitude croissante : 1 ; −1,2 ; 1,4 ; −1,7 ; 2,1 ; … ; 6,2 en n = 10 [(−1,2)ⁿ]. (Réponse, complément du lecteur : a et c.)
- **Activité 30** (p.117) : U_n = n² (n ∈ ℕ), V_n = 1/n (n ∈ ℕ*). a) reproduire et compléter un tableau pour n = 10, 10³, 10⁶, 10¹⁰ ; b) que peut-on dire de U_n et V_n lorsque n devient de plus en plus grand ? (Commentaire : voir encadrés.)
- **Activité 31** (p.117) : limites éventuelles de U_n = (4n + 1)/(n + 1) ; V_n = (n² − 1)/(2n + 3) ; W_n = 1 − 3n ; t_n = (−3)ⁿ. (Complément du lecteur : 4 ; +∞ ; −∞ ; pas de limite.)
- **Activité 32** (p.118) : quatre représentations graphiques de U_n = qⁿ ; conjecturer la limite pour q = 1,5 ; q = 0,5 ; q = −0,6 ; q = −1,3.
  - Figures : q = 1,5 : points montant jusqu'à environ 38 en n = 9 ; q = 0,5 : de 1 vers 0 en décroissant ; q = −0,6 : alternance autour de l'axe, 1 ; −0,6 ; 0,36 ; −0,2 ; … vers 0 ; q = −1,3 : alternance d'amplitude croissante, environ 14 en n = 10.
- **Activité 33** « A l'aide de la calculatrice » (p.118) : voir « Activités calculatrice / logiciel ».
- **Activité 34** (p.119) : étudier la limite de : a) U_n = 2 − (1/3)ⁿ ; b) U_n = −3·2ⁿ ; c) U_n = 1/(2 − 3ⁿ) ; d) U_n = (1 − (1/2)ⁿ)/(3 + (1/2)ⁿ). (Complément du lecteur : 2 ; −∞ ; 0 ; 1/3.)
- **Activité 35** (p.119) : U_n = 2(1/3)ⁿ sur ℕ, S_n = U₀ + U₁ + … + U_n ; limites éventuelles de (U_n) et (S_n). (Complément du lecteur : 0 ; 3.)
- **Activité 36** (p.119) : un escargot est placé à 8 mètres d'un mur, position initiale d₀ = 8. Il se dirige vers le mur. Dans la 1ʳᵉ heure il parcourt 4 mètres, puis chaque heure la moitié de la distance parcourue à l'heure précédente. d_n : distance parcourue à la nᵉ heure. a) montrer que (d_n)_{n≥1} est géométrique, raison et 1ᵉʳ terme ; b) montrer qu'elle converge vers 0 ; c) S_n : distance parcourue après n heures ; calculer S₂₄ puis lim_{n→+∞} S_n. (Complément du lecteur : d₁ = 4, q = 1/2 ; S_n = 8(1 − (1/2)ⁿ) ; S₂₄ ≈ 7,9999995 m ; limite 8 : il n'atteint jamais le mur.)
- **Activité 37** « Développement décimal périodique » (p.120) : 1) r = 0,333…3… ; U₁ = 0,3 ; U₂ = 0,33 ; … ; U_n = 0,33…3 (n chiffres 3). a) montrer que U_n est la somme de n termes consécutifs d'une suite géométrique ; b) limite éventuelle de (U_n) ; c) écriture fractionnaire de r. 2) écriture fractionnaire de a = 1,272727…27… (Complément du lecteur : 1/3 ; 14/11.)

**Suites de type U_{n+1} = aU_n + b (p.120–121)**

- **Activité 38** (p.120) : U₀ = 5, U_{n+1} = (2/5)U_n + 3/5. 1) repère orthonormé : construire Δ : y = x et D : y = (2/5)x + 3/5 ; en utilisant D et Δ, représenter les 4 premiers termes de (U_n) sur l'axe des abscisses. 2) V_n = U_n − 1 : a) calculer V_n pour n ∈ {0, 1, 2} ; b) montrer que (V_n) est géométrique ; c) V_n en fonction de n ; d) en déduire U_n en fonction de n et calculer lim U_n. (Complément du lecteur : V_n = 4(2/5)ⁿ ; U_n = 1 + 4(2/5)ⁿ → 1.)
- **Activité 39** (p.121) : U₀ = 1, U_{n+1} = 2U_n − 3 ; V_n = U_n − 3. 1) a) représenter sur l'axe des abscisses les 4 premiers termes de U ; b) conjecturer graphiquement lim U_n ; 2) montrer que (V_n) est géométrique ; 3) V_n, puis U_n, en fonction de n ; 4) limite éventuelle de (V_n), en déduire celle de (U_n) ; 5) S = V₀ + V₁ + … + V₉₉ et S' = U₀ + U₁ + … + U₉₉ : calculer S et S'. (Complément du lecteur : V_n = −2^{n+1}, U_n = 3 − 2^{n+1} → −∞ ; S = 2 − 2¹⁰¹ ; S' = 302 − 2¹⁰¹.)
- **Activité 40** (p.121, tableur) : U₀ = 2, U_{n+1} = 10U_n − 8. 1) a) à l'aide d'un tableur, conjecturer une expression de U_n ; b) la démontrer par récurrence ; 2) limite de U. (Complément du lecteur : 2, 12, 112, 1112, … ; U_n = (10^{n+1} + 8)/9 → +∞.)
- **Activité 41** (p.121) : à l'ouverture, un lycée a 800 élèves ; chaque année 25 % quittent le lycée et 140 élèves le joignent. e_n : nombre d'élèves au bout de n années. 1) e_{n+1} en fonction de e_n ; 2) U_n = e_n − 560 : a) montrer que U est géométrique ; b) e_n en fonction de n ; c) calculer e₁₆ et e₂₂ ; sur quelle valeur se stabilise le nombre des élèves ? (Complément du lecteur : e_{n+1} = 0,75e_n + 140 ; e_n = 560 + 240(0,75)ⁿ ; e₁₆ ≈ 562,4 ; e₂₂ ≈ 560,4 ; 560.)
- **Activité 42** « Point méthode » (p.121) : a réel différent de 1, U_{n+1} = aU_n + b, U₀ donné ; α la solution de l'équation ax + b = x. Montrer que la suite V définie sur ℕ par V_n = U_n − α est géométrique. (Complément du lecteur : raison a, α = b/(1 − a).)

**Suites homographiques (p.122–123)**

- **Activité 43** (p.122) : U₀ = 1, U_{n+1} = (2 + 3U_n)/(2 + U_n). 1) calculer U₁ et U₂, en déduire que U n'est ni arithmétique ni géométrique ; 2) a) représenter dans un repère orthonormé les 4 premiers termes ; b) que conjecturer sur la convergence ? 3) V_n = (U_n − 1)/(U_n + 1), n ∈ ℕ **[sic]** : a) montrer que V est géométrique, raison et premier terme ; b) V_n puis U_n en fonction de n ; c) limite de U_n.
  - **Version juste** (complément du lecteur) : V_n = **(U_n − 2)**/(U_n + 1). Telle qu'imprimée, V₀ = 0 et V₁ = 1/4 : V n'est pas géométrique. Les solutions de x = (2 + 3x)/(2 + x) sont 2 et −1. Avec la bonne formule : V₀ = −1/2, raison 1/4, U_n = (2 + V_n)/(1 − V_n) → 2. U₁ = 5/3, U₂ = 21/11.
- **Activité 44** (p.122) : U₀ = 0, U_{n+1} = 1/(2 − U_n). 1) montrer que pour tout n ∈ ℕ, 0 ≤ U_n ≤ 1 ; 2) calculer U₁, U₂, U₃, U₄ ; conjecturer U_n pour n ≥ 0 et la montrer par récurrence ; 3) V_n = 1/(U_n − 1) : a) montrer que V est arithmétique, raison et premier terme ; b) U_n en fonction de n puis lim U_n. (Complément du lecteur : U_n = n/(n+1) ; V₀ = −1, raison −1 ; limite 1.)
- **Activité 45** (p.122–123) : U₀ = 1/2, U_{n+1} = (1 + U_n)/U_n. 1) montrer par récurrence que U est à termes strictement positifs ; 2) on donne la courbe sur ℝ*₊ de f(x) = (1 + x)/x, la demi-droite Δ : { y = x ; x ≥ 0 } et la représentation des premiers termes. a) coordonnées du point d'intersection de la courbe de f et de Δ ; b) que dire de la monotonie de U ? c) peut-on induire, à partir de la représentation, la convergence de U et sa limite éventuelle ?
  - Figure (p.123) : C_f décroissante, asymptote verticale x = 0, tend vers 1 ; Δ ; toile d'araignée partant de U₀ = 0,5 (hauteur 3), U₁ = 3, U₂ ≈ 1,33, U₃ = 1,75, spirale se refermant sur le point commun (≈ 1,6 ; 1,6). (Complément du lecteur : intersection (Φ, Φ), Φ = (1 + √5)/2 ; U n'est pas monotone.)
- **Activité 46** (p.123, Excel) : voir ci-dessous.

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Encadré** (p.108) — « Une suite peut être définie : • Par une formule explicite (terme général) • Par récurrence : Par la donnée du premier terme et d'une relation de récurrence U_{n+1} = f (U_n) où f est une fonction »

> **Définition** (p.109) — « Soit n₀ un entier naturel, I = { n ∈ ℕ ; n ≥ n₀ } et U une suite définie sur I. On dit que U est une suite arithmétique si, et seulement si, il existe un réel r tel que U_{n+1} = U_n + r pour tout entier n ∈ I. r est appelé la raison de la suite arithmétique »

> **Théorème** (p.109) — « (U_n) est une suite arithmétique si, et seulement si, il existe deux réels a et b tels que U_n = an + b »

> **Encadré** (p.110) — « La somme S de termes consécutifs d'une suite arithmétique est : S = [nombre de termes] x (1er terme + dernier terme)/2 »

> **Encadré** (p.110) — « La somme U₀ + U₁ + ··· + U_n est notée Σ_{k=0}^{n} U_k (lire : somme des U_k, k allant de 0 à n) »

> **Définition** (p.111) — « Soit n₀ un entier naturel, I = { n ∈ ℕ ; n ≥ n₀ } et U une suite définie sur I. On dit que U est une suite géométrique si, et seulement si, il existe un réel q tel que U_{n+1} = qU_n pour tout entier n de I. q est appelé la raison de la suite géométrique »

> **Théorème** (p.112) — « (U_n) est une suite géométrique si, et seulement si, il existe deux réels a et b tels que : U_n = aⁿb » — suivi, hors cadre, de : « Evidemment, a est la raison de la suite géométrique (Un) »

> **Encadré** (p.112) — « La somme S de termes consécutifs d'une suite géométrique de raison q (q ≠ 1) est : S = [premier terme] (1 − q^{nombre de termes})/(1 − q) »

> **LE PRINCIPE** (p.113) — « Soit n₀ un entier naturel donné. Pour démontrer par récurrence q'une [sic] propriété P_n relative à un entier naturel n est vraie pour tout n ≥ n₀ on doit : • Démontrer que la propriété est vraie pour n₀ (initialisation) • Démontrer que si la propriété est vraie pour un rang n ≥ n₀ alors elle reste vraie pour le rang suivant (n+1) (la propriété est héréditaire) »

> **Remarque** (p.113) — « On peut illustrer le principe de raisonnement par récurrence à l'aide de l'image d'une échelle : Si l'on peut • se placer sur le premier barreau de l'échelle et • passer d'un barreau quelconque à son suivant Alors on peut gravir tous les barreaux de cette échelle »

> **Définition** (p.115) — « Soit n₀ ∈ ℕ et I = { n ∈ ℕ ; n ≥ n₀ } et (U_n) une suite définie sur I. On dit que : - La suite (U_n) est croissante (respectivement strictement croissante) sur I si, et seulement si, pour tout n ∈ I, U_{n+1} ≥ U_n (respectivement U_{n+1} > U_n). - La suite (U_n) est décroissante (respectivement strictement décroissante) sur I si, et seulement si, pour tout n ∈ I, U_{n+1} ≤ U_n (respectivement U_{n+1} < U_n). - La suite (U_n) est une suite constante sur I si et seulement si pour tout n ∈ I, U_{n+1} = U_n - La suite (U_n) est dite stationnaire si tous les termes sont égaux à partir d'un certain rang p de I. - Une suite croissante ou décroissante est dite monotone »

> **Remarque** (p.115) — « Les termes d'une suite monotone sur ℕ sont rangés comme suit : • U₀ ≤ U₁ ≤ ··· ≤ U_n ≤ U_{n+1} ≤ ··· pour une suite croissante. • U₀ ≥ U₁ ≥ ··· ≥ U_n ≥ U_{n+1} ≥ ··· pour une suite décroissante. »

> **Point méthode** (p.116) — « Pour étudier la monotonie d'une suite On peut : 1. Etudier le signe de la différence U_{n+1} - U_n 2. Comparer U_{n+1}/U_n et 1, dans le cas où tous les termes sont non nuls et de même signe 3. Utiliser le raisonnement par récurrence. 4. S'il existe une fonction f telle que, U_n = f (n), étudier les variations de f. » (Complément du lecteur : pour le point 2, si les termes sont **négatifs**, le sens s'inverse : U_{n+1}/U_n > 1 donne une suite décroissante.)

> **Commentaires** (p.117) — « Comme pour les fonctions On remarque que la suite U tend vers +∞, quand n tend vers +∞ et on note : lim_{n→+∞} U_n = +∞. Pour la suite V, on dit qu'elle tend vers 0, quand n tend vers +∞ et on note : lim_{n→+∞} V_n = 0 »

> **Définition** (p.117) — « Une suite qui admet une limite finie ℓ (ℓ ∈ ℝ), est dite convergente. Dans le cas contraire elle est dite divergente » — note en marge : « Une suite est divergente si : -elle tend vers +∞ ou vers -∞ Ou - elle n'admet pas de limite »

> **Remarque** (p.117) — « On parle de la limite d'une suite seulement lorsque n tend vers +∞ »

> **Théorème** (p.117, « Théorèmes sur les Limites ») — « Soit f une fonction définie sur un intervalle de la forme [a, +∞[ et (U_n) la suite définie par : U_n = f(n). Si f a pour limite ℓ en +∞, alors (U_n) a pour limite ℓ. »

> **En particulier** (p.117) — « . Les suites de termes généraux a/√n et a/n^p (p ∈ ℕ* et a ∈ ℝ) convergent vers 0 . Les suites de termes généraux √n, n² et n^p (p ∈ ℕ) [sic] ont pour limite +∞ » — **version juste** (complément du lecteur) : p ∈ **ℕ*** ; pour p = 0, n⁰ = 1 et la limite est 1.

> **Remarque** (p.118) — « Les théorèmes sur la limite d'une somme, d'un produit et d'un quotient énoncés pour les fonctions restent valables pour les suites réelles »

> **Théorème (admis)** (p.119, « Limite d'une suite géométrique ») — « Soit q un réel non nul • Si -1 < q < 1, alors lim_{n→+∞} qⁿ = 0 • Si q>1, alors lim_{n→+∞} qⁿ = +∞ • Si q < -1, alors qⁿ n'admet pas de limite »

> **Remarque** (p.119) — « Si q = 1, on a : qⁿ = 1 pour tout n ∈ ℕ d'où lim_{n→+∞} qⁿ = 1 » (Complément du lecteur : le cas q = −1 n'est pas traité ; (−1)ⁿ n'a pas de limite.)

> **Point méthode** (p.120) — « Pour représenter les termes d'une suite de type U_{n+1} = f ( U_n ) sur l'axe des abscisses : • Tracer la courbe de f ainsi que la droite Δ : y= x. • Placer U₀ sur l'axe des abscisses. • Construire U₁ = f ( U₀ ) sur l'axe des ordonnées. • A l'aide de Δ, reporter U₁ sur l'axe des abscisses. • Réitérer le procédé afin d'obtenir les termes U₂, U₃, U₄ … Il y a deux allures classiques » — figures légendées « L'escalier (f est croissante) » et « La spirale ou toile d'araignée (f est décroissante) ».
> Figures (lu sur la figure) : escalier : C_f croissante passant par (0, 2), au-dessus de Δ jusqu'à leur intersection vers 5 ; U₀ ≈ 2,5, U₁ ≈ 3,7, U₂ ≈ 4,3. Spirale : C_f décroissante ; U₀ ≈ 0,5, U₁ ≈ 6,7, U₂ ≈ 1,3, U₃ ≈ 4,4, se resserre vers x ≈ 2,7.

> **Point méthode** (p.121) — énoncé de l'activité 42 ci-dessus : V_n = U_n − α, avec α solution de ax + b = x (a ≠ 1), est géométrique.

> **Commentaires** (p.123) — « On peut conjecturer que U converge vers le réel Φ ≈ 1,61803399 Φ est le nombre d'or (Φ = (1+√5)/2) »

### Exemples et exercices résolus

Néant : aucun exemple entièrement résolu. Seule résolution partielle imprimée : le tableau de valeurs et la conjecture de l'activité 46 (ci-dessous).

### Activités calculatrice / logiciel

- **Activité 24** (p.114, Excel) : établir une formule explicite de S_n = 1 + 3 + 5 + 7 + … + (2n − 1), somme des n premiers entiers naturels impairs. a) générer dans la colonne A la suite des premiers entiers impairs ; b) générer dans la colonne B la somme des n premiers entiers impairs (fonction « somme ») ; c) quelle conjecture ? la démontrer. Capture : A1 à A11 = 1, 3, 5, …, 21 ; B1 : `=SOMME($A$1:A1)`. (Complément du lecteur : S_n = n².)
- **Activité 33** (p.118, calculatrice) : a) compléter le tableau de (1/2)ⁿ, (1,3)ⁿ, (−2)ⁿ pour n = 3, 10, 25, 40 ; b) conjecturer dans chaque cas la limite éventuelle.
- **Activité 40** (p.121, tableur) : capture : A1 « n », B1 « U_n », A2 = 0, B2 = 2, A3 = 1, B3 : `=PRODUIT(B2;10)-8`.
- **Activité 46** (p.123, Excel) : suite de l'activité 45 ; conjecturer la convergence et donner une valeur approchée de la limite. Tableau imprimé (n : U_n) : 0 : 0,5 ; 1 : 3 ; 2 : 1,3333333 ; 3 : 1,75 ; 4 : 1,57142857 ; … ; 16 : 1,61803353 ; 17 : 1,61803416 ; 18 : 1,61803392 ; 19 : 1,61803401 ; 20 : 1,61803398 ; 21, 22, 23 et 25 : 1,61803399 (la ligne 24 n'est pas imprimée). Valeurs recalculées : exactes.
- La calculatrice est aussi demandée aux exercices 14 et 25.

### Résumé du chapitre (p.124, VERBATIM)

« • Suites arithmétiques - Suites géométriques. Le tableau suivant résume les principaux résultats concernant les suites arithmétiques et les suites géométriques »

| | Suite arithmétique de raison r | Suite géométrique de raison q |
|---|---|---|
| Relation de récurrence | U_{n+1} = U_n + r | U_{n+1} = qU_n |
| Formule explicite | U_n = b + nr | U_n = b qⁿ , b ∈ ℝ |
| Relations entre deux termes (p et n ∈ ℕ) | U_n = U_p + (n−p)r | U_n = q^{n−p} U_p |
| S = Somme de m termes consécutifs | S = m·((1er terme + dernier terme)/2) | S = 1er terme·((1 − q^m)/(1 − q)) ; q ≠ 1 |
| Somme particulière | 1 + 2 + ··· + n = n(n+1)/2 | 1 + a + a² + ··· + aⁿ = (1 − a^{n+1})/(1 − a), a ≠ 1 |
| Comportement a l'infini | lim_{n→+∞} U_n = +∞ si r > 0 ; lim_{n→+∞} U_n = −∞ si r < 0 | U est convergente vers 0, pour −1 < q < 1 |

> « • Raisonnement par récurrence. Soit n₀ un entier naturel fixé Soit P_n une propriété relative à un entier naturel n et telle que : (i) la propriété P est vraie pour n₀ (ii) Pour tout entier naturel p supérieur ou égal à n₀, on a « si P est vraie pour l'entier p, elle est vraie pour l'entier p+1 » La propriété P est alors vraie pour tout entier n supérieur ou égal à n₀ »

> « • Monotonie d'une suite réelle. Soit n₀ un entier naturel et I = { n ∈ ℕ ; n ≥ n₀ } et U une suite définie sur I. - La suite U est strictement croissante sur I si et seulement si pour tout n ∈ I, U_{n+1} > U_n - La suite U est strictement décroissante sur I si et seulement si pour tout n ∈ I, U_{n+1} < U_n - La suite U est une suite constante sur I si et seulement si pour tout n ∈ I, U_{n+1} = U_n »

Apports propres au résumé, non encadrés dans le cours : U_n = U_p + (n − p)r ; U_n = q^{n−p}U_p ; limites d'une suite arithmétique selon le signe de r. (Complément du lecteur : U_n = q^{n−p}U_p suppose q ≠ 0 si n < p.)

### Exercices et problèmes (p.125–130) — 33 exercices

- **Ex. 1 « Suite de Lamé »** (p.125) : U₁ = 1, U₂ = 2 et U_n = U_{n−1} + U_{n−2} « pour tout n ≥ 2 » [sic : lire n ≥ 3, U₀ n'étant pas défini]. Donner les dix premiers termes.
- **Ex. 2** (p.125) : calculer les cinq premiers termes : a) U_n = n², n ∈ ℕ ; b) U_n = −2ⁿ, n ∈ ℕ* ; c) U_n = 2/(n − 3), n ≥ 4 ; d) U₀ = 0, U_{n+1} = 2U_n + n − 1 ; e) U₁ = 0, U_{n+1} = 3U_n + (−1)ⁿ « pour n ≥ 0 » [sic : lire n ≥ 1, le premier terme étant U₁].
- **Ex. 3** (p.125, imprimé « 02 » une seconde fois [sic : 03]) : t_n = 1/(n(n+1)) sur ℕ*. a) montrer que pour tout n ∈ ℕ*, t_n = 1/n − 1/(n+1) ; b) exprimer en fonction de n la somme S_n des n premiers termes ; c) en déduire la valeur de Σ_{k=1}^{10} 1/(k(k+1)).
- **Ex. 4** (p.125) : U₁ = 1, U₂ = 11, U₃ = 111, U₄ = 1111, …, U_n = 11…1 (n chiffres). Définir (U_n) par une relation de récurrence.
- **Ex. 5** (p.125) : le 7ᵉ terme d'une suite arithmétique est 111 et le 39ᵉ terme est 15. Calculer le 68ᵉ terme.
- **Ex. 6** (p.125) : « Trois réels donnés sont dits en progression arithmétique (respectivement géométrique) s'ils sont trois termes consécutifs d'une suite arithmétique (respectivement géométrique). » 1) si a, b et c sont en progression arithmétique, montrer qu'il en est de même pour : (i) a² − bc, b² − ac et c² − ab ; (ii) b² + bc + c², c² + ac + a² et « a² + b + b² » **[sic : lire a² + ab + b²]** ; 2) étudier la réciproque.
- **Ex. 7** (p.125) : U₁, U_n et r : 1ᵉʳ terme, nᵉ terme et raison d'une suite arithmétique. Calculer : a) U_n : U₁ = 2, r = 4, n = 57 ; b) U_n : U₁ = 97, r = −2, n = 100 ; c) U_n : U₁ = −15/7, r = −2/3, n = 125 ; d) U₁ : U_n = 326, r = 2, n = 72 ; e) U₁ : U_n = −115, r = −3, n = 1000 ; f) r : U₁ = −4, U_n = −378, n = 188 ; g) r : U₁ = 212, U_n = −528, n = 1111 ; h) n : U₁ = 2, U_n = 3617, r = 5 ; i) n : U₁ = 378, U_n = 4, r = −2/5. (Données vérifiées, cohérentes.)
- **Ex. 8** (p.125) : 1) exprimer en fonction de n la somme des n premiers nombres entiers impairs ; 2) expliquer le résultat en s'inspirant de la figure ; 3) application : calculer la somme des nombres impairs de 101 à 999.
  - Figure : carré 4 × 4 découpé en équerres emboîtées depuis le coin inférieur gauche : 1 case jaune, puis 3 bleues, 5 bleu clair, 7 vertes.
- **Ex. 9** (p.126) : U₁, U_n, q : 1ᵉʳ terme, nᵉ terme, raison d'une suite géométrique. Calculer : a) U_n : U₁ = 3, q = −10, n = 11 ; b) U₁ : U_n = 12, q = 3/2, n = 6 ; c) q : U₁ = 162, U_n = 32, n = 5 ; d) n : U₁ = 160, U_n = 1215, q = 3/2. (Complément du lecteur : au c, q⁴ = 16/81 donne q = 2/3 **ou** −2/3.)
- **Ex. 10** (p.126) : 1) si a, b et c sont en progression géométrique, montrer que : i) (a + b + c)(a − b + c) = a² + b² + c² ; ii) (bc + ca + ab)² = « abc (a + b + c)² » **[sic : lire ac(a + b + c)²]** ; 2) étudier la réciproque ; 3) application : trouver trois nombres en progression géométrique, somme 91, somme des carrés 4459. (Complément du lecteur, sur le [sic] : b² = ac donne ab + bc + ca = b(a + b + c), donc le carré vaut b²(a + b + c)² = ac(a + b + c)². Application : 7, 21, 63.)
- **Ex. 11** (p.126) : U₁, U_n, q, S : 1ᵉʳ terme, nᵉ terme, raison, somme des n premiers termes d'une suite géométrique. Calculer :
  - a) U_n et S : U₁ = 2, q = 3, n = 5 ; b) q et S : U₁ = 162, U_n = 32, n = 5 ; c) U₁ et S : U_n = 54, q = 3, n = 4 ;
  - d) « U₁ et U_n connaissant U₁ = 0,5 ; q = 7 et S = 571,5 » **[sic]** : la demande doit être « **n** et U_n », et les données sont incompatibles : 0,5(7ⁿ − 1)/6 = 571,5 donne 7ⁿ = 6859, qui n'est pas une puissance de 7 (7⁴ = 2401, 7⁵ = 16 807). Correction non déterminable ; **à ne pas reprendre** (à titre d'exemple cohérent, complément du lecteur : n = 4, S = 200) ;
  - e) « n et q connaissant U₁ = 48 ; U_n = 243 et n = 633 » **[sic : lire S = 633]** (alors q = 3/2, n = 5) ;
  - f) n et U_n : U₁ = 2, q = 4, S = 682 (n = 5, U_n = 512) ;
  - g) « n et U₁ connaissant U_n = 7 ; q = 1/3 et n = 2548 » **[sic : lire S = 2548]** (alors U₁ = 1701, n = 6). (Valeurs entre parenthèses : complément du lecteur.)
- **Ex. 12** (p.126) : a, b et c trois termes consécutifs d'une suite arithmétique ; a, c et b trois termes consécutifs d'une suite géométrique ; a + b + c = 99. Déterminer a, b et c. (Complément du lecteur : (33, 33, 33) ou (132, 33, −66).)
- **Ex. 13** (p.126) : le gagnant d'un jeu reçoit le double de la somme misée. Un joueur mise p dinars à la première partie, perd ; mise 2p à la seconde, perd ; continue en doublant sa mise jusqu'à la nᵉ partie qu'il gagne. Montrer que le bénéfice du joueur est, quel que soit n, égal à sa première mise « a » [sic : lire p]. Application : « A = 1 dinar » [sic : lire p = 1], n = 15. Un tel jeu présente-t-il un intérêt ?
- **Ex. 14** (p.126) : un marteau-pilon frappe toutes les secondes un morceau de métal d'épaisseur de départ U₀ = 15 mm ; à chaque coup l'épaisseur diminue de 1 %. U_n : épaisseur après n coups. 1) relation entre U₁ et U₀ ; 2) relation entre U_{n+1} et U_n, nature de (U_n) ; 3) épaisseur après 20 coups ; 4) à l'aide de la calculatrice, nombre minimal de coups pour que l'épaisseur soit inférieure à 4,5 mm. (Complément du lecteur : ≈ 12,27 mm ; 120 coups.)
- **Ex. 15** (p.127) : légende du jeu d'échecs : 1 grain de blé pour la 1ʳᵉ case, 2 pour la seconde, 4 pour la troisième… en doublant jusqu'à la 64ᵉ. Sachant que 2¹⁰ = 1024 grains ont une masse de 0,050 kg, calculer la masse de ce blé. Remarque : « La production mondiale annuelle du blé est en moyenne de 556348000 tonnes en 2003 (d'après FAO) ». (Complément du lecteur : (2⁶⁴ − 1)/1024 × 0,05 ≈ 9,0 × 10¹⁴ kg = 9,0 × 10¹¹ tonnes, environ 1600 années de production.)
- **Ex. 16** (p.127) : calculer les premiers termes, conjecturer une formule explicite et la démontrer par récurrence : a) U₀ = 0, U_{n+1} = 2U_n + 1 − n ; b) U₀ = 0, U_{n+1} = 1/(2 − U_n) ; c) U₀ = 1, U_{n+1} = 2U_n − 1 ; d) U₀ = 1/4, U_{n+1} = 1 − U_n.
- **Ex. 17** (p.127) : montrer que pour tout n ∈ ℕ, n³ − n est un multiple de 3.
- **Ex. 18** (p.127) : étudier la monotonie : a) U_n = 1 + 1/2 + … + 1/n, n ∈ ℕ* ; b) U_n = n + (−1)ⁿ, n ∈ ℕ ; c) U_n = 2·(1/3)ⁿ, n ∈ ℕ ; d) U_n = 2ⁿ/n, n ∈ ℕ* ; e) U₀ = 1, U_{n+1} = √(U_n + 1) ; f) U_n = 2n/(n + 1), n ∈ ℕ. (Complément du lecteur : b) n'est pas monotone : 1, 0, 3, 2, …)
- **Ex. 19** (p.127) : U₀ = 1, U_{n+1} = (1/2)U_n + 1. a) démontrer par récurrence que pour tout n ∈ ℕ, U_n ≤ 2 ; b) en déduire le sens de variation de U.
- **Ex. 20** (p.127) : limite de : a) U_n = n² − 2n + 5 ; b) U_n = (1 − (2/3)ⁿ)/n ; c) U_n = −n·2ⁿ ; d) U_n = (3n + 4)/(2n − 1) ; e) U_n = 1 − 3/5 + 9/25 + … + (−3/5)ⁿ.
- **Ex. 21** (p.127) : f(x) = x² sur [0, +∞[, C sa courbe. α₀ = 4 et, pour tout n, α_{n+1} est l'abscisse du point d'intersection de l'axe des abscisses et de la tangente à C au point d'abscisse α_n. 1) représenter α₀, α₁, α₂ ; 2) nature de (α_n) ; 3) limite. (Complément du lecteur : α_{n+1} = α_n/2.)
- **Ex. 22** (p.127–128) : r = 1,16666…6… ; U₀ = 1,1, U₁ = 1,16, U_n = 1,166…6 (n chiffres 6). 1) vérifier que pour tout k ≥ 1, U_k = U_{k−1} + 6/10^{k+1} ; 2) en déduire que pour tout n ∈ ℕ, U_n = 1,1 + 6·(1/10² + 1/10³ + … + 1/10^{n+1}) ; 3) en déduire la limite de (U_n) et une écriture fractionnaire de r. (Complément du lecteur : 7/6 ; la somme du 2) commence à n = 1.)
- **Ex. 23** (p.128) : limite de (U_n) : i) U_n = 2,777…7… ; ii) U_n = 1,04545…45…
- **Ex. 24 « Où est l'erreur ? »** (p.128) : on pose 1 + 4/3 + (4/3)² + … + (4/3)ⁿ + … = α ; alors (4/3)α = 4/3 + (4/3)² + … + (4/3)^{n+1} + … = α − 1 ; on obtient ainsi α = −3, or α > 1 !! (Complément du lecteur : la raison 4/3 > 1, la somme tend vers +∞ ; α n'est pas un réel.)
- **Ex. 25 « Rebondissement d'une balle »** (p.128) : balle lâchée d'une hauteur de un mètre ; à chaque rebond elle s'élève à la moitié de son altitude précédente. 1) à partir de combien de rebonds la balle s'élèvera-t-elle à moins de 1 cm du sol (calculatrice) ? 2) distance totale parcourue avant de s'arrêter au sol ? (Complément du lecteur : 7 rebonds ; 3 m.)
- **Ex. 26** (p.128) : 1) ABC triangle équilatéral de côté a ; A'B'C' a pour sommets les milieux de [BC], [CA], [AB] ; A''B''C'' les milieux de [B'C'], [C'A'], [A'B'], et ainsi de suite. Limites de la somme des périmètres et de la somme des aires des triangles lorsqu'on poursuit indéfiniment ; 2) même question à partir d'un carré ABCD.
- **Ex. 27** (p.128) : (U_n) sur ℕ, U₀ donné, U_{n+1} = (1/2)U_n + 4. 1) déterminer U₀ pour que (U_n) soit constante ; 2) dans la suite U₀ = 5, V_n = U_n − 8 : a) montrer que (V_n) est géométrique de raison 1/2 ; b) V_n en fonction de n, terme général de (U_n) ; c) lim V_n, en déduire lim U_n.
- **Ex. 28** (p.128) : U₀ = 1, U_{n+1} = −(1/2)U_n + 3. 1) 4 premiers termes ; 2) montrer qu'il existe un réel α tel que V_n = U_n + α soit géométrique ; 3) V_n en fonction de n et sa limite ; 4) U_n en fonction de n et lim U_n ; 5) tracer dans un repère orthonormé y = x et y = −(1/2)x + 3, puis interpréter graphiquement la convergence de U vers sa limite. (Complément du lecteur : α = −2, attention au signe « + α » contrairement à l'activité 42 ; limite 2.)
- **Ex. 29** (p.129) : U₀ = 1, U_{n+1} = (1/2)U_n + 2n + 3. 1) calculer U₁, U₂, U₃ ; 2) V_n = U_n + 2 − 4n : a) montrer que V est géométrique ; b) S₁ = Σ_{k=0}^{n} V_k en fonction de n ; c) V_n puis U_n en fonction de n ; d) limite de U_n ; 3) W_n = 4n − 2, n ∈ ℕ : a) nature de W ; b) S₂ = Σ_{k=0}^{n} W_k en fonction de n ; 4) en déduire, en fonction de n, la valeur de S = « Σ_{k=0}^{n} V_k » **[sic : lire Σ_{k=0}^{n} U_k]**. (Complément du lecteur : V₀ = 3, raison 1/2 ; U_n = V_n + W_n, donc S = S₁ + S₂.)
- **Ex. 30** (p.129) : U₀ = 0, U_{n+1} = (2U_n + 1)/(2 + U_n). 1) a) montrer que pour tout n ∈ ℕ, 0 ≤ U_n ≤ 1 ; b) en déduire le sens de variation de U ; 2) V_n = (U_n − 1)/(U_n + 1) : a) montrer que V est géométrique ; b) V_n puis U_n en fonction de n ; c) lim U_n. (Complément du lecteur : ici la formule est juste, raison 1/3, V₀ = −1, limite 1.)
- **Ex. 31** (p.129) : (U_n) définie par U₁ et U_{n+1} = (6 + U_n)/(2 + U_n). 1) montrer qu'il existe deux valeurs a et b de U₁ (a < b) pour lesquelles la suite est constante ; 2) montrer que si U₁ ≠ a et U₁ ≠ b, il en est de même pour U_n ; calculer alors (U_{n+1} − a)/(U_{n+1} − b) en fonction de (U_n − a)/(U_n − b) ; 3) en déduire que V_n = (U_n − a)/(U_n − b) est géométrique ; calculer lim |V_n| et en déduire la limite de (U_n). (Complément du lecteur : a = −3, b = 2, raison −4, limite 2.)
- **Ex. 32** (p.129) : U₀ donné, U_{n+1} = −3/(U_n − 2√3). 1) pour quelle valeur de U₀ la suite est-elle constante ? 2) U₀ = −2√3 : a) montrer que V_n = 1/(U_n − 3) **[sic : lire 1/(U_n − √3)]** est arithmétique de raison −1/√3 ; b) V_n en fonction de n, terme général de (U_n) ; c) lim U_n. (Complément du lecteur : la valeur constante est √3, et V_{n+1} = V_n − 1/√3 n'est vrai qu'avec √3 au dénominateur ; limite √3.)
- **Ex. 33** (p.129–130) : U₀ = 3, U_{n+1} = (3U_n − 1)/(1 + U_n). 1) conjecturer graphiquement la limite de U et sa monotonie ; 2) montrer que pour tout n ∈ ℕ, U_n ≥ 1 ; 3) étudier la monotonie de U ; 4) V_n = (U_n − 1)/(U_n + 1) **[sic : lire (U_n + 1)/(U_n − 1)]** : a) exprimer V_{n+1} en fonction de U_n, en déduire que V est arithmétique ; b) termes généraux de V et U ; c) lim U_n ; 5) S_n = Σ_{k=0}^{n} V_k : a) S_n en fonction de n ; b) déterminer n pour que S_n soit égale à 252.
  - (Complément du lecteur : telle qu'imprimée, V₀ = 1/2, V₁ = 1/3, V₂ = 1/4, non arithmétique. Avec la fraction inversée : V₀ = 2, raison 1, V_n = n + 2, U_n = (n + 3)/(n + 1) → 1, S_n = (n + 1)(n + 4)/2, et S_n = 252 donne n = 20, ce qui confirme la correction.)

### Math et culture (p.131)

Histoire des suites : tablette d'argile du Louvre donnant 1 + 2 + 2² + … + 2⁹ = 2⁹ + (2⁹ − 1) = 2¹⁰ − 1 et 1² + 2² + … + 10² = [1·(1/3) + 2·(10/3)]·55 = 385 ; Archimède, Liu Hui, Fibonacci (lapins) ; mathématiciens arabes : Ibn Badr, El Kalsadi, El Korkhi, El Khashi (sommes des n premiers entiers, des carrés, des puissances quatrièmes). La notation U_n apparaît, selon le manuel, dans les travaux de Lagrange (1736–1813).

### Vocabulaire et notations du manuel

- Vocabulaire : terme général, formule explicite, relation de récurrence, premier terme, raison, suite finie / infinie, suite affine, arithmétique, géométrique, « en progression arithmétique / géométrique », initialisation, propriété héréditaire, croissante, décroissante, monotone, constante, stationnaire, convergente, divergente, escalier, spirale ou toile d'araignée, suite homographique, nombre d'or, partie entière.
- Notations : suite notée U, (U_n) ou (U_n)_{n∈ℕ}, majuscules U, V, W ; ℕ imprimé « IN » ; indices de départ U₀ ou U₁ ; I = { n ∈ ℕ ; n ≥ n₀ } ; Σ_{k=0}^{n} U_k ; lim_{n→+∞} U_n, abrégé « lim U_n » ; limite finie ℓ ; E(x) partie entière ; P_n, Q_n propriétés ; Φ nombre d'or ; C_f, Δ : y = x. Le théorème géométrique s'écrit U_n = aⁿb, le résumé U_n = bqⁿ.

### Bornes de scope observées

- ✅ INCLUS : modes de définition ; suites arithmétiques et géométriques (caractérisation, terme général, sommes) ; récurrence (égalités, inégalités, divisibilité) ; monotonie (quatre méthodes) ; convergence et divergence, limite de f(n), opérations sur les limites, limite de qⁿ (admis) ; sommes géométriques infinies par passage à la limite, développements décimaux périodiques ; U_{n+1} = aU_n + b et suites homographiques par suite auxiliaire ; représentation en escalier et en spirale ; tableur.
- ⛔ EXCLU : définition formelle (ε, N) de la limite ; suites majorées / minorées / bornées (mots absents du cours, seulement des inégalités à montrer) ; théorème de convergence monotone ; théorème des gendarmes et comparaison pour les suites ; suites adjacentes ; théorème du point fixe (ℓ = f(ℓ)) énoncé ; récurrences d'ordre 2 (sauf calcul de termes, ex. 1).

### Sondage et incertitudes

Pages 108 à 131 toutes lues sur image ; zooms p.120, 122, 125, 126, 129, 130. `[sic]` mathématiques : p.117 (n^p, p ∈ ℕ) ; p.122 Act. 43 (V_n) ; p.125 ex. 1, ex. 2 e), ex. 6 (ii) ; p.126 ex. 10 ii), ex. 11 d), e), g), ex. 13 (mise a / A / p) ; p.129 ex. 29 (4), ex. 32 (V_n) ; p.130 ex. 33 (V_n). `[sic]` de forme : p.113 (« q'une ») ; p.114 Act. 20 (raison r / q) ; p.125 (ex. 3 numéroté 02). `[?]` : p.131, la raison de la suite géométrique évoquée par Archimède est **absente** du texte imprimé (blanc après « de raison ») ; p.126 ex. 11 d), donnée correcte non déterminable.

---

## 2.8 Chapitre 8 — Dénombrement (manuel 222351, p.132–148)

*1ʳᵉ partie, chapitre 8.* Exergue (p.132) : « Le poète dort le jour pour compter les étoiles la nuit, le mathématicien dort la nuit pour compter le soleil le jour », « Aphorisme contemporain ». Titres du manuel : Introduction (Act. 1–7) ; Nombre d'applications d'un ensemble fini dans un ensemble fini (Act. 8–13) ; Nombre d'arrangements (Act. 14–18) ; Permutations (Act. 19–23) ; Nombre de combinaisons (Act. 24–28, propriétés, triangle de Pascal, Act. 29–30) ; Formule du binôme de Newton (Act. 31–34) ; Résumé (p.143) ; Exercices et Problèmes (18, p.144–146) ; Math et Culture (p.147–148). Le numéro « Activité 24 » est imprimé **deux fois** (p.139).

### Introduction (p.132–133)

- **Activité 1** (p.132) : classe de 25 élèves : 14 s'intéressent à la musique, 9 à la danse, 3 à la fois à la musique et à la danse. Combien ne s'intéressent ni à la musique ni à la danse ? (Complément du lecteur : 25 − (14 + 9 − 3) = 5.)
- **Activité 2** (p.132) : dénombrer tous les carrés contenus dans la figure. Figure : grille carrée 5 × 5. (Complément du lecteur : 25 + 16 + 9 + 4 + 1 = 55.)
- **Activité 3** (p.132) : menu d'un restaurant : une entrée parmi deux (E₁, E₂), un plat parmi trois (P₁, P₂, P₃), un dessert parmi trois (D₁, D₂, D₃). a) combien de menus différents ? b) combien comportant le plat P₂ ? (Complément du lecteur : 18 ; 6.)
- **Activité 4** (p.132) : 1) combien peut-on former de nombres à deux chiffres distincts avec 1 ; 2 ; 3 ? 2) est-il simple de dénombrer les nombres à 5 chiffres distincts en utilisant 1 ; 2 ; … ; 9 ? (Repris à l'activité 18. Complément du lecteur : 6.)
- **Activité 5** (p.132–133) : 1) quatre enfants d'une famille veulent participer à une excursion : a) combien de choix si les revenus du père ne permettent qu'à un seul de participer ? b) à deux enfants seulement ? 2) dans une classe de 30 élèves on permet seulement à 7 élèves de participer : pouvez-vous compter le nombre de choix possibles ? (Repris à l'activité 27. Complément du lecteur : 4 ; 6.)
- **Activité 6** (p.133) : 30 élèves d'une classe de 3ᵉ sciences techniques : 16 aiment le Real Madrid et détestent le F.C Barcelone, 14 aiment le F.C Barcelone et détestent le Real Madrid ; aucun n'aime les deux. 1) Ziad, Hafedh et Taher sont 3 élèves de cette classe : combien peut-on faire de schémas décrivant les relations de ces 3 élèves avec les deux équipes ? 2) est-il simple de trouver le nombre de schémas pour les 30 élèves ? Schéma donné en exemple : Z → Real, H → Real, T → Barcelone. (Repris à l'activité 12. Complément du lecteur : 2³ = 8.)
- **Activité 7** (p.133) : urne de 5 boules numérotées de 1 à 5. 1) tirer **successivement avec remise** deux boules : a) dénombrer les tirages ; b) B₁B₃ et B₃B₁ désignent-ils un même tirage ? c) peut-on donner dans chacun des cas précédents le nombre total d'échantillons ? Note en marge : « Voila un tirage possible B₃B₁ : on tire une première boule on obtient B₃, on la remet dans l'urne puis on tire une deuxième boule on obtient B₁ ». 2) **successivement sans remise** : a) dénombrer et comparer avec le résultat précédent ; b) B₁B₁ est-il un tirage possible ? c) nombre total d'échantillons ? 3) **simultanément** : a) dénombrer ; b) B₂B₄ et B₄B₂ désignent-ils un même tirage ? (Complément du lecteur : 25, non ; 20, non ; 10, oui.)

### Cours — activités

**Nombre d'applications d'un ensemble fini dans un ensemble fini (p.134–136)**

- **Activité 8** (p.134) : le numéro gagnant d'une loterie est désigné en faisant tourner 3 roues divisées en secteurs numérotés de 1 à 5 (1ᵉʳ chiffre : centaines ; 2ᵉ : dizaines ; 3ᵉ : unités). Déterminer le nombre de résultats possibles à l'aide d'un arbre de choix incomplet ; combien de nombres à trois chiffres peut-on obtenir ? (Complément du lecteur : 5³ = 125.)
  - Figure : trois disques à 5 secteurs ; tableau-arbre à 4 colonnes « 1er chiffre (5 choix) », « 2ème chiffre (5 choix) », « 3ème chiffre (5 choix) », « Résultats » : de 2 partent 5 flèches vers 1…5, de 3 partent 5 flèches vers 1…5, résultats 231, 232, 233, 234, 235.
- **Activité 9** (p.135) : 1) représenter par une application de E dans F les résultats 241, 535, 444 ; 2) déterminer les résultats correspondant aux applications : (C1 → 2, C2 → 4, C3 → 1) et (C1 → 1, C2 → 1, C3 → 1). (Complément du lecteur : 241 ; 111.)
- **Activité 10** (p.135) : montrer à l'aide d'un arbre de choix que le nombre d'applications d'un ensemble à 3 éléments dans un ensemble à 2 éléments est 8 (c'est-à-dire 2³).
- **Activité 11** (p.135) : montrer que le nombre de p-uplets d'un ensemble à n éléments est égal à n^p.
- **Activité 12** (p.136) : reprendre l'activité 6 (p.133) et répondre à la dernière question. (Complément du lecteur : 2³⁰ = 1 073 741 824.)
- **Activité 13** (p.136) : on lance 4 fois de suite un dé cubique dont les faces sont numérotées de 1 à 6. Trouver le nombre de « triplets » **[sic]** possibles. Version juste (complément du lecteur) : 4 lancers donnent des **quadruplets**, 6⁴ = 1296 (6³ = 216 vaudrait pour 3 lancers).

**Nombre d'arrangements (p.136–137)**

- **Activité 14** (p.136) : quatre chevaux numérotés de 1 à 4 prennent le départ ; déterminer le nombre de tiercés dans l'ordre en complétant l'arbre de choix. Avec 13 chevaux, dénombrer les tiercés par une démarche analogue. Marge : « Problème équivalent : Tirer successivement et sans remise 3 boules d'une urne qui en contient 4 ». (Complément du lecteur : 4 × 3 × 2 = 24 ; 13 × 12 × 11 = 1716.)
  - Figure : tableau-arbre « 1er cheval (4 choix) », « 2ème cheval (3 choix) », « 3ème cheval (2 choix) », « Résultats » : 1 → 2, 3, 4 ; 3 → 2, 4 ; résultats (1, 3, 2), (1, 3, 4).
- **Activité 15** (p.137) : calculer A_6^3, A_11^2, A_4^4. (Complément du lecteur : 120 ; 110 ; 24.)
- **Activité 16** (p.137) : nombre des arrangements de six lettres de l'alphabet français. (Complément du lecteur : A_26^6 = 165 765 600.)
- **Activité 17** (p.137) : bureau régional de l'Association Tunisienne des Sciences Mathématiques (ATSM), 13 membres ; former un comité comprenant un président, un secrétaire général et un trésorier : combien de comités ? (Complément du lecteur : 1716.)
- **Activité 18** (p.137) : reprendre l'activité 4, question 2 (nombres à 5 chiffres distincts avec 1, 2, …, 9). (Complément du lecteur : A_9^5 = 15 120.)

**Permutations (p.137–139)**

- **Activité 19** (p.137) : une revue propose une liste de 4 chanteurs et demande un classement par ordre de préférence : combien de classements ? « Commentaire: Si on note E = {C₁ , C₂ , C₃ , C₄} l'ensemble des quatre chanteurs. Chaque classement des quatre chanteurs est considéré comme un arrangement de 4 éléments d'un ensemble E à 4 éléments. On l'appelle permutation de l'ensemble E. » (Complément du lecteur : 24.)
- **Activité 20** (p.138) : a) calculer 5! ; 7! ; 13!/12! ; 12!/10! ; b) simplifier n!/(n − 1)! ; n!/(n − 2)!, n ≥ 2 ; c) montrer que pour tout n ∈ ℕ* et tout entier p vérifiant 1 ≤ p ≤ n, A_n^p = n!/(n − p)!. (Complément du lecteur : 120 ; 5040 ; 13 ; 132 ; n ; n(n − 1).)
- **Activité 21** (p.138) : a) déterminer les permutations de F = {1, 2} et de G = {1, 2, 3} ; b) dénombrer les permutations de H = {a, b, c, d, e, f} ; c) nombre des mots ayant un sens ou non qu'on peut former à partir du mot MATHS. (Complément du lecteur : 2 et 6 ; 720 ; 120.)
- **Activité 22** (p.138) : urne de 20 boules numérotées de 1 à 20 ; on tire successivement et sans remise les vingt boules en notant chaque numéro : nombre de tirages. (Complément du lecteur : 20!.)
- **Activité 23** (p.139) : championnat tunisien de première division de football, 14 équipes : nombre de classements possibles à la fin. (Complément du lecteur : 14!, sans ex æquo.)

**Nombre de combinaisons (p.139–141)**

- **Activité 24** (p.139) : une société emploie 7 techniciens, en choisir 3 pour un stage à l'étranger. 1) T = {a, b, c, d, e, f, g}, H = {a, b, c} partie de 3 éléments parmi 7 : a) H est-elle différente de {c, b, a} et de {b, a, c} ? b) de combien de façons peut-on arranger la partie H ? 2) N : nombre de parties de 3 éléments parmi 7 : a) montrer que 3!·N = A_7^3 ; b) en déduire N. (Complément du lecteur : non ; 6 ; 35.)
- **Activité 24 (bis)** (p.139, numéro répété par le manuel) : montrer que pour tous entiers naturels n et p tels que 0 ≤ p ≤ n, C_n^p = n!/(p!(n − p)!).
- **Activité 25** (p.140) : montrer en appliquant la formule puis en revenant à la définition : C_n^1 = n, C_n^0 = 1 et C_n^n = 1 pour tout n ∈ ℕ*.
- **Activité 26** (p.140) : urne de 12 boules numérotées de 1 à 12 ; on tire simultanément 7 boules : nombre de tirages. (Complément du lecteur : 792.)
- **Activité 27** (p.140) : répondre à la question 2 de l'activité 5 (7 élèves parmi 30). (Complément du lecteur : C_30^7 = 2 035 800.)
- **Activité 28** (p.140) : 32 équipes qualifiées pour la phase finale de la coupe du monde ; tirage au sort pour former des groupes de quatre équipes : de combien de façons peut-on former ces groupes ? (Complément du lecteur : énoncé ambigu. Groupes nommés A à H : C_32^4 × C_28^4 × … × C_4^4 = 32!/(4!)⁸ ; groupes non nommés : diviser par 8!. À préciser avant toute reprise.)
- **Activité 29** (p.141) : 1) calculer C_10^8, C_10^2 et C_2006^2003 ; 2) montrer que C_n^p = C_{n−2}^p + 2C_{n−2}^{p−1} + C_{n−2}^{p−2}. (Complément du lecteur : 45 ; 45 ; C_2006^3 = 1 343 358 020 ; le 2) suppose 2 ≤ p ≤ n − 2, condition que le manuel n'écrit pas.)
- **Activité 30** (p.141) : a) expliquer la symétrie des coefficients sur chaque ligne du triangle ; b) recopier ce triangle et terminer les lignes 7 et 8 ; c) donner directement du tableau C_7^3 et C_8^4. (Complément du lecteur : 1 7 21 35 35 21 7 1 ; 1 8 28 56 70 56 28 8 1 ; 35 et 70.)

**Formule du binôme de Newton (p.141–142)**

- **Activité 31** (p.141) : vérifier que (a+b)² = C_2^0 a² + C_2^1 ab + C_2^2 b² ; (a+b)³ = C_3^0 a³ + C_3^1 a²b + C_3^2 ab² + C_3^3 b³.
- **Activité 32** (p.142) : 1) développer (a+b)⁵, (1+x)⁵, (1−x)⁵, (1+x)ⁿ (n ∈ ℕ*) ; 2) en appliquant la formule du binôme et en s'aidant du triangle de Pascal, calculer (a+b)⁶ puis (a+b)⁷.
- **Activité 33** (p.142) : E = {a₁, a₂, …, a_n}, n ∈ ℕ* ; déterminer le nombre de parties de E. 1) a) quelle est la partie contenant 0 élément ? b) n éléments ? c) déterminer toutes les parties contenant un élément ; combien sont-elles ? d) citer deux parties contenant chacune 3 éléments ; combien a-t-on de parties contenant exactement trois éléments ? 2) montrer que le nombre N de parties de E est N = C_n^0 + C_n^1 + … + C_n^p + … + C_n^n ; 3) a) développer (1+1)ⁿ par la formule du binôme ; b) en déduire N. (Complément du lecteur : N = 2ⁿ ; la question 1 d) suppose n ≥ 4 pour citer deux parties distinctes.)
- **Activité 34** (p.142) : x réel strictement positif, n entier naturel supérieur ou égal à 2. a) développer (1 + x)ⁿ ; b) en déduire que (1 + x)ⁿ > 1 + nx.

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Remarque** (p.134) — « On constate que chaque résultat peut être représenté par une application d'un ensemble à 3 éléments E = { C₁ , C₂ , C₃ } dans un ensemble à 5 éléments F = { 1, 2, 3, 4, 5} où Ci désigne le chiffre n° i ( i ∈ {1,2,3} ) » — « Exemple: Le nombre 123 est représenté par l'application suivante : » C₁ → 1, C₂ → 2, C₃ → 3 (schéma fléché).

> **Théorème** (p.135) — « Soit E un ensemble de p éléments (p ∈ ℕ*) et F un ensemble de n éléments (n ∈ ℕ*) le nombre d'applications de E dans F est égal à n^p »

> **Remarques** (p.135) — « ❖ Soit E un ensemble non vide • On sait qu'un élément de E x E s'appelle un couple. • On sait qu'un élément de E x E x E s'appelle un triplet • Plus généralement un élément de E × E × ··· × E (p fois) s'appelle un p-uplet. Exemple : Soit E = {a, b, c} L'élément (a, b, c, b) de E x E x E x E est un quadruplet ❖ Une application de l'ensemble E = {1, 2, ... , p} dans un ensemble F de n éléments est représentée par un p-uplet d'éléments de F »

> **Définition** (p.136) — « Soit E un ensemble non vide à n éléments (n ∈ ℕ*) et p un entier vérifiant 1 ≤ p ≤ n On appelle arrangement de p éléments de E tout p-uplet formé de p éléments distincts de E »

> **Théorème** (p.136) — « Soit n un entier naturel non nul et p un entier vérifiant 1 ≤ p ≤ n Le nombre d'arrangements de p éléments d'un ensemble à n éléments est égal à n (n - 1) ... (n - p + 1) et noté A_n^p » — marge : « Le symbole A_n^p se lit « A, n, p » »

> **Remarque** (p.137) — « (a , b , c ,d ) est un arrangement de quatre lettres dans l'ensemble des lettres de l'alphabet français, (b , a , c ,d ) est un autre arrangement distinct du premier . »

> **Définition** (p.138) — « Soit E un ensemble de n éléments (n ∈ ℕ) On appelle permutation de E, tout arrangement des n éléments de E. »

> **Théorème** (p.138) — « Soit E un ensemble de n éléments (n ∈ ℕ) Le nombre des permutations de E est A_n^n = n(n − 1) × ··· × 1 » (Complément du lecteur : les deux encadrés impriment n ∈ ℕ ; l'arrangement n'étant défini que pour n ∈ ℕ*, lire n ∈ ℕ*, le cas n = 0 relevant de la convention 0! = 1.)

> **Notation** (p.138) — « Pour tout n ∈ ℕ*, l'entier n(n - 1) x ... x 1 est noté n! (on lit factorielle n) Exemple : 1! = 1 2! = 2 x 1 3! = 3 x 2 x 1 = 6 **Par convention :** 0! = 1 »

> **Définition** (p.139) — « Soit p et n deux entiers naturels vérifiant : p ≤ n. On appelle Combinaison de p éléments d'un ensemble E de n éléments, toute partie de p éléments de E. Le nombre de ces combinaisons est noté C_n^p (on lit "Cnp"). »

> **Théorème** (p.139) — « Soit n et p deux entiers naturels vérifiant p ≤ n. C_n^p = A_n^p / p! » (Complément du lecteur : A_n^p n'ayant été défini que pour p ≥ 1, le cas p = 0 se lit sur la formule à factorielles : C_n^0 = 1.)

> **Propriétés des nombres C_n^p** (p.141) — « Soit n et p deux entiers naturels, montrer les propriétés suivantes: P₁ pour 0 ≤ p ≤ n, C_n^p = C_n^{n−p} P₂ pour 0 < p < n, C_n^p = C_{n−1}^{p−1} + C_{n−1}^p (dite relation de Pascal). »

> **Triangle de Pascal** (p.141) — « La relation de Pascal permet de calculer C_n^p connaissant C_{n−1}^{p−1} et C_{n−1}^p On peut donc calculer tous les C_n^p en utilisant le schéma : [C_{n−1}^{p−1} + C_{n−1}^p, au-dessous à droite = C_n^p] On dépose les calculs de la manière suivante : »

| n \ p | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 0 | 1 | | | | | | |
| 1 | 1 | 1 | | | | | |
| 2 | 1 | 2 | 1 | | | | |
| 3 | 1 | 3 | 3 | 1 | | | |
| 4 | 1 | 4 | 6 | 4 | 1 | | |
| 5 | 1 | 5 | 10 | 10 | 5 | 1 | |
| 6 | 1 | 6 | 15 | 20 | 1 **[sic : lire 15]** | 6 | 1 |

  Ligne 6, colonne 4 : le manuel imprime « 1 » ; **version juste** C_6^4 = 10 + 5 = **15**. Équerres surlignées : 1 + 2 = 3 et 5 + 10 = 15, celle-ci légendée « C_5^1 + C_5^2 = C_6^2 ».

> **Note en marge** (p.141) — « Ce tableau est appelé triangle de Pascal en hommage à Blaise Pascal qui écrivit en 1654 son traité du triangle arithmétique dans lequel il expose d'innombrables applications du ''triangle'' Ce triangle semble être connu des Arabes dès le XIIIᵉ siècle »

> **Théorème (admis : « On admet le théorème suivant »)** (p.142) — « Pour tous réels a et b et pour tout entier naturel non nul n on a : (a+b)ⁿ = C_n^0 aⁿ + C_n^1 a^{n−1}b + ··· + C_n^p a^{n−p}b^p + ··· + C_n^n bⁿ »

> **Note en marge** (p.142) — « Cette formule est appelée formule du binôme de Newton ou simplement la formule du binôme. On l'écrit aussi (a+b)ⁿ = Σ_{k=0}^{n} C_n^p · a^{n−k} · b^k » **[sic]** — **version juste** (complément du lecteur) : Σ_{k=0}^{n} **C_n^k** a^{n−k} b^k.

> **Remarque** (p.142) — « Les coefficients de la formule du binôme sont fournis par le triangle de Pascal : (a + b)¹ → 1 1 ; (a + b)² → 1 2 1 ; (a + b)³ → 1 3 3 1 ; (a + b)⁴ → 1 4 6 4 1 ; ... »

### Exemples et exercices résolus

- **Exercice résolu 1** (p.135) : « De combien de manières, peut-on ranger 4 livres dans 3 tiroirs ? Un rangement sera réalisé lorsque chacun des 4 livres sera mis dans l'un des tiroirs. » Solution imprimée : « Il y a autant de manières possibles que d'applications de l'ensemble L des 4 livres vers l'ensemble T des tiroirs. Or il y a 3⁴ applications de L vers T. Il y a donc 81 manières de ranger 4 livres dans 3 tiroirs. » (Calcul refait : exact.)
- **Exercice résolu 2** (p.137) : urne de 12 boules indiscernables au toucher numérotées de 1 à 12 ; on tire 4 boules successivement et sans remise ; nombre de résultats possibles ? Solution : « Un tirage successif sans remise de 4 boules parmi 12 peut être considéré comme un arrangement de 4 éléments parmi 12. Le nombre de possibilités est donc A_12^4 = 12 × 11 × 10 × 9 = 11880 ». (Exact.)
- **Exercice résolu 3** (p.140–141) : urne de 4 boules rouges et 7 boules noires ; on tire simultanément 3 boules. Nombre de tirages : a) possibles ; b) contenant 3 boules de même couleur ; c) contenant exactement 2 boules noires ; d) contenant au moins 2 boules noires. Solution :
  - a) un tirage est une partie de 3 boules parmi 11 : N = C_11^3 = 11!/(3!(11 − 3)!) = 165 ;
  - b) 3 boules rouges parmi 4 : C_4^3 ; « 3 boules rouges parmi 7 » **[sic : lire 3 boules noires parmi 7]** : C_7^3 ; d'où C_4^3 + C_7^3 = 39 (4 + 35) ;
  - c) un tirage contenant 2 boules noires contient nécessairement une boule rouge : C_7^2 choix de 2 noires, à chacun correspond C_4^1 choix d'une rouge : C_7^2 × C_4^1 = 21 × 4 = 84 ;
  - d) (2 noires et 1 rouge) ou (3 noires) : C_7^2 × C_4^1 + C_7^3 × C_4^0 = 84 + 35 = 119. (Calculs refaits : exacts.)

### Activités calculatrice / logiciel

Néant.

### Résumé du chapitre (p.143, VERBATIM)

> « le nombre d'applications d'un ensemble à p éléments dans un ensemble à n éléments ou le nombre de p-uplet d'un ensemble à n éléments est égal à n^p ( n ∈ ℕ* ; p ∈ ℕ*) »

> « le nombre d'arrangements de p éléments d'un ensemble à n éléments est A_n^p = n(n−1)...(n−p+1) = n!/(n−p)! , 1 ≤ p ≤ n »

> « le nombre de permutations d'un ensemble à n éléments est égal à n! »

> « le nombre de combinaisons de p éléments d'un ensemble à n éléments (ou le nombre de parties de p éléments d'un ensemble à n éléments) est égal à C_n^p , 0 ≤ p ≤ n »

> « C_n^p = n!/(p!(n−p)!) ; 0 ≤ p ≤ n — C_n^0 = 1 ; C_n^1 = 1 **[sic]** ; C_n^p = C_n^{n−p} — C_{n−1}^{p−1} + C_{n−1}^p = C_n^p , 1 ≤ p < n » — **version juste** (complément du lecteur) : **C_n^1 = n** (et C_n^n = 1), comme à l'activité 25.

> « Pour tous réels a et b et pour tout entier naturel non nul n (a+b)ⁿ = C_n^0 aⁿ + C_n^1 a^{n−1}b + ··· + C_n^p a^{n−p}b^p + ··· + C_n^n bⁿ »

### Exercices et problèmes (p.144–146) — 18 exercices

(Réponses entre parenthèses : complément du lecteur, recalculées par énumération pour les ex. 5, 6 et 15 à 18.)

- **Ex. 1** (p.144) : nombre de codes de cadenas à 4 roues à 10 chiffres chacune ? (10⁴)
- **Ex. 2** (p.144) : test d'aptitude de quatre questions auxquelles on répond par « Oui » ou « Non » ; un candidat répond au hasard : dénombrer toutes les possibilités. (16)
- **Ex. 3** (p.144) : un octet est une liste de 8 éléments pris dans {0 ; 1} (exemples : 01001110 ; 11100101). 1) nombre d'octets possibles ; 2) commençant par 0 ; 3) contenant exactement trois 0. (256 ; 128 ; 56)
- **Ex. 4** (p.144) : numéro de téléphone à 8 chiffres ; nombre de numéros : 1) avec 8 chiffres pairs ; 2) avec au moins un chiffre 9. (5⁸ = 390 625 ; 10⁸ − 9⁸ = 56 953 279)
- **Ex. 5** (p.144) : 1) combien de nombres de trois chiffres distincts avec les six chiffres 2, 3, 5, 6, 7 et 9 ? 2) combien sont : (i) inférieurs à 500 ; (ii) pairs ; (iii) impairs ; (iv) multiples de cinq ? (120 ; 40 ; 40 ; 80 ; 20)
- **Ex. 6** (p.144) : huit jetons portent chacun un chiffre ; on en dispose quatre en ligne pour former un nombre. Exemples : 1960 est un nombre à quatre chiffres, 0196 à trois chiffres, 0060 à deux chiffres, 0006 à un chiffre. Nombre de nombres distincts de quatre chiffres avec les jetons : a) 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 ; b) 0 ; 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; c) 1 ; 1 ; 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; d) 0 ; 1 ; 1 ; 2 ; 1 ; 3 ; 4 ; 5 ; e) 0 ; 0 ; 0 ; 1 ; 1 ; 1 ; 2 ; 2. (Le premier chiffre étant non nul : 1680 ; 1470 ; 500 ; 427 ; 45)
- **Ex. 7** (p.144) : la fabrication d'une pièce nécessite de passer sur quatre machines A, B, C, D. Nombre de trajets : a) ordre de passage indifférent ; b) la pièce doit d'abord passer par A ; c) elle doit passer en B avant C et D. (24 ; 6 ; 8)
- **Ex. 8** (p.144–145) : « Les initiales d'une personne sont le couple formé par la première lettre de son prénom et la première lettre de son nom. » Dans un lycée d'au moins 677 élèves, montrer qu'il y a toujours des élèves ayant les mêmes initiales. (26² = 676 couples)
- **Ex. 9** (p.145) : résoudre dans ℕ : a) C_n^2 = 190 ; b) C_n^8 = C_n^4 ; c) A_n^3 = 90n. (20 ; 12 ; 11)
- **Ex. 10** (p.145) : classe comptant 15 filles ; une équipe de basket-ball est formée de 5 joueurs : combien d'équipes féminines ? (C_15^5 = 3003)
- **Ex. 11** (p.145) : a) de combien de façons trois contremaîtres et deux ingénieurs peuvent-ils prendre place sur un banc ? b) si les ingénieurs s'assoient l'un à côté de l'autre ? c) si les contremaîtres **seulement** s'assoient l'un à côté de l'autre ? (120 ; 48 ; c) ambigu : 12 si les ingénieurs ne doivent pas être voisins, 36 si l'on demande seulement que les contremaîtres soient groupés)
- **Ex. 12** (p.145) : lot de 20 petits moteurs électriques, on en prélève quatre. a) nombre de prélèvements ; b) quatre des 20 moteurs sont défectueux ; nombre de façons d'avoir : i) les 4 moteurs choisis non défectueux ; ii) un au moins défectueux ; iii) un et un seul défectueux ; iv) deux au moins défectueux. (4845 ; 1820 ; 3025 ; 2240 ; 785)
- **Ex. 13** (p.145) : à l'écrit d'un examen, on doit traiter 8 exercices au choix parmi 10. a) nombre de choix ; b) même question si les deux premiers exercices sont obligatoires. (45 ; 28)
- **Ex. 14** (p.145) : pour 0 ≤ p ≤ 51, u_p = C_51^p. a) montrer que pour 0 ≤ p ≤ 50, u_{p+1}/u_p = (51 − p)/(p + 1) ; b) en déduire que u₀ < u₁ < u₂ < … < u₂₅ et u₅₁ < u₅₀ < u₄₉ < … < u₂₆. (u₂₅ = u₂₆)
- **Ex. 15** (p.145) : sac de 5 boules rouges (numéros 1, 1, 2, 2, 3), 7 blanches (numéros 1 à 7) et 10 noires (numéros 1, 1, 1, 2, 2, 2, 3, 4, 4, 5). On tire simultanément 5 boules. 1) nombre de tirages ; 2) nombre de tirages où : a) les 5 boules sont de même couleur ; b) aucune ne porte le numéro 1 ; c) au plus 2 portent le numéro 1 ; d) au moins 3 portent le numéro 1 ; e) les 5 boules sont de même couleur et portent des numéros différents. (26 334 ; 274 ; 4368 ; 23 688 ; 2646 ; 39)
- **Ex. 16** (p.145–146) : jeu de 32 cartes, « main » de 5 cartes ; nombre de mains distinctes contenant : exactement un roi ; exactement 2 rois ; aucun roi ; au moins un roi ; 2 cœurs et 3 piques ; « 2 carreaux ; 3 piques et 1 cœur » **[sic : 6 cartes, impossible dans une main de 5]** ; 2 cœurs et trois dames. (81 900 ; 19 656 ; 98 280 ; 103 096 ; 1568 ; 0 tel qu'imprimé, correction non déterminable, à ne pas reprendre ; 462 pour exactement 2 cœurs et exactement 3 dames)
- **Ex. 17** (p.146) : sac de 10 boules : 1 porte le numéro 1, 2 le numéro 2, 3 le numéro 3, 4 le numéro 4. On tire simultanément 3 boules. a) nombre de façons ; b) 3 boules portant le numéro 4 ; c) 3 boules portant le même numéro ; d) 3 boules portant des numéros distincts. (120 ; 4 ; 5 ; 50)
- **Ex. 18** (p.146) : boîte de 8 jetons : 4 rouges (1, 2, 3, 4), 2 verts (1 et 5), 2 noirs (1 et 6). 1) on tire simultanément 3 jetons ; nombre de façons : a) aucun jeton noir ; b) les trois jetons sont d'une même parité ; c) un seul jeton porte le numéro 1 et un seul jeton est rouge ; d) somme égale à 6. 2) on place en ligne trois jetons et on lit le numéro obtenu ; combien de nombres peut-on lire : a) sans aucun chiffre 1 ; b) avec un seul chiffre 1 ; c) avec deux fois le chiffre 1 ; d) en déduire le nombre de résultats qu'on peut lire. (1 : 20 ; 11 ; 13 ; 6. 2 : 60 ; 60 ; 15 ; total 136, en ajoutant le nombre 111 que les questions a à c ne comptent pas)

### Math et culture (p.147–148)

« Pascal et les combinaisons » : extrait commenté de Blaise Pascal, « Usage de triangle arithmétique pour les combinaisons » (choisir 1, 2, 3 ou 4 lettres parmi A, B, C, D : 4, 6, 4, 1, total 15 ; l'ordre et la répétition ne comptent pas).
Commentaires du manuel : une combinaison est un échantillon sans remise et non ordonné ; Pascal ne pense pas à C_n^0, il obtient Σ_{p=1}^{n} C_n^p = 2ⁿ − 1 au lieu de Σ_{p=0}^{n} C_n^p = 2ⁿ.

### Vocabulaire et notations du manuel

- Vocabulaire : dénombrer, application d'un ensemble dans un autre, arbre de choix, couple, triplet, quadruplet, p-uplet, arrangement, permutation, factorielle, combinaison, partie, tirage successif avec remise / sans remise, tirage simultané, échantillon, relation de Pascal, triangle de Pascal, formule du binôme (de Newton).
- Notations : **A_n^p** et **C_n^p**, n en indice (bas), p en exposant (haut), lus « A, n, p » et « Cnp » ; jamais la notation (n p) en colonne ; n! « factorielle n » ; 0! = 1 ; produit cartésien E x E ; p-uplet entre parenthèses (a, b, c, d), partie entre accolades {a, b, c}. Le mot « cardinal » et la notation card ne figurent pas dans le chapitre.
- Correspondance tirages / modèles (complément du lecteur, d'après les activités 7, 14, 22, 26 et les exercices résolus) : successif avec remise → p-uplets, n^p ; successif sans remise → arrangements, A_n^p ; simultané → combinaisons, C_n^p.

### Bornes de scope observées

- ✅ INCLUS : dénombrement par arbre et principe multiplicatif (utilisé, non énoncé) ; applications et p-uplets ; arrangements ; permutations et factorielle ; combinaisons ; symétrie et relation de Pascal ; triangle de Pascal ; binôme de Newton (admis) ; nombre de parties 2ⁿ (activité 33) ; tirages dans une urne, « au moins / au plus / exactement », passage au complémentaire en exercice.
- ⛔ EXCLU : probabilités (absentes de ce chapitre) ; énoncé formel du principe additif, du principe multiplicatif et de card(A∪B) ; permutations avec répétition (formule) ; combinaisons avec répétition ; vocabulaire injection / bijection.

### Sondage et incertitudes

Pages 132 à 148 toutes lues sur image ; zooms p.141 (triangle) et p.143 (C_n^1). `[sic]` mathématiques : p.136 Act. 13 (triplets / quadruplets) ; p.140 exercice résolu 3 b) (rouges / noires) ; p.141 triangle, C_6^4 = 1 au lieu de 15 ; p.142 (C_n^p au lieu de C_n^k sous Σ) ; p.143 (C_n^1 = 1 au lieu de n) ; p.146 ex. 16 (main de 6 cartes). Numérotation : « Activité 24 » deux fois (p.139). Énoncés ambigus signalés : Act. 28, ex. 11 c), ex. 16 (dernier cas). `[?]` : 0.
