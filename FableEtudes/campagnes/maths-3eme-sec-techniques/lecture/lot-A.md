## 2.1 Chapitre 1 — Généralités sur les fonctions (manuel 222351, p.7–22)

1ʳᵉ partie, chapitre 1. Plan constaté : Introduction (p.7–8), Cours (p.9–16 : « Généralités » ; « Fonctions affines par intervalles »), Résumé (p.17–18), Exercices et Problèmes (p.19–22). Pas de page « Math et culture » ni de page calculatrice/logiciel dans ce chapitre.

### Introduction / activités préliminaires (p.7–8)

Texte d'introduction (p.7) : « La notion de fonction numérique d'une variable réelle a été étudiée en classe de 2ième année sciences. Les différentes activités qui suivent ont pour objectifs de rappeler, de consolider et de compléter les acquis des élèves dans ce domaine. »

- **Activité 1** (p.7) : dans le graphique, la parabole (P) est la courbe représentative d'une fonction f : x ↦ ax² + b, la droite D est celle d'une fonction affine g : x ↦ cx + d. 1°) Déterminer les réels a, b, c et d. 2°) Déterminer, graphiquement puis par le calcul, les coordonnées des points d'intersection de (P) et D. 3°) Utiliser le graphique pour résoudre l'inéquation −2x² + x + 1 ≥ 0.
  - Figure : parabole tournée vers le bas, sommet (0, 2), coupe l'axe des abscisses en −1 et 1 ; droite D décroissante passant par (0, 1) et (1, 0) (lu sur la figure).
  - Réponses (complément du lecteur) : a = −2, b = 2, c = −1, d = 1 ; points (1, 0) et (−1/2, 3/2) ; −2x² + x + 1 ≥ 0 équivaut à f(x) ≥ g(x), soit x ∈ [−1/2, 1].
- **Activité 2** (p.7–8) : un appareil électrique consomme une puissance P = 600 watts, alimenté sous une tension variable v (en volts) et parcouru par un courant i (en ampères). Formule rappelée : i = P/v ou P = v.i. La courbe (C) donne i (ordonnées) en fonction de v (abscisses).
  - 1) a- Compléter l'écriture : (C) est la courbe représentative de la fonction f : ℝ₊* → ℝ, x ↦ … b- Vrai ou faux : • (C) est une branche d'une parabole. • (C) est une branche d'une hyperbole. • f est croissante sur ]0, 100] et décroissante sur [100, +∞[. • f est décroissante sur ℝ₊*.
  - 2) a- Calculer l'intensité du courant si la tension est de 220 volts. b- L'appareil ne peut supporter une intensité supérieure à 6 ampères. Quelle est la tension minimale permise ?
  - Figure (p.8) : branche d'hyperbole décroissante dans le premier quadrant ; pointillés aux points (100, 6) et (200, 3) ; passe par (300, 2) ; axe « en volts » gradué de −200 à 900, axe « en ampères » de −2 à 10 ; un triangle bleu plein de sommets (0, 2), (300, 2), (300, 0) est dessiné sans être commenté (lu sur la figure).
  - Réponses (complément du lecteur) : f(x) = 600/x ; faux, vrai, faux, vrai ; i = 600/220 = 30/11 ≈ 2,73 A ; tension minimale 100 V.

### Cours — activités (p.9–16)

**GÉNÉRALITÉS** (p.9–15)

- **Activité 3** (p.9) : déterminer l'ensemble de définition D_f de f, à variable réelle, dans chacun des cas : f(x) = x² + x − 4 ; f(x) = 1/(x² − x) ; f(x) = x/(|x| − 2) ; f(x) = (x + 1)/(√(x + 1) − 1).
  - (complément du lecteur) ℝ ; ℝ \ {0, 1} ; ℝ \ {−2, 2} ; [−1, 0[ ∪ ]0, +∞[.
- **Activité 4** (p.9) : f définie sur [0, 3] par f(x) = 2x³ − 9x² + 12x − 5, représentée dans un repère (O, i⃗, j⃗). 1°) Vrai ou faux : a. f est croissante dans l'intervalle [0, 2] ; b. f est croissante dans l'intervalle [2, 3] ; c. f est décroissante dans l'intervalle [1, 2] ; d. f est monotone dans l'intervalle [1, 3] ; e. f admet un maximum égal à 0 au point 1 ; f. f admet un maximum en x = 3 ; g. dans l'intervalle [1, 5/2], f admet un minimum en 2 égal à −1. 2°) Résumer dans un tableau les variations de f.
  - Figure : part de (0, −5), monte jusqu'à (1, 0), descend jusqu'à (2, −1), remonte jusqu'à (3, 4) (valeurs recalculées, exactes).
  - (complément du lecteur) a. faux ; b. vrai ; c. vrai ; d. faux ; e. vrai seulement comme maximum **local** (le maximum absolu sur [0, 3] est 4) ; f. vrai ; g. vrai. L'item e est ambigu tel qu'imprimé, la distinction local/absolu n'arrivant qu'en p.13.
- **Activité 5** (p.10) : f(x) = (1/2)x² − |x|. 1) a- domaine de définition ; b- montrer que f est paire ; c- a et b deux réels positifs tels que a < b : vérifier que f(b) − f(a) = (1/2)(b − a)(b + a − 2) ; d- déduire que f est croissante sur [1, +∞[ et décroissante sur [0, 1]. 2) a- tracer la partie de la courbe correspondante à [0, +∞[ ; b- en utilisant la parité, compléter la courbe sur le domaine de définition. 3) f admet-elle des minimums, des maximums ? Pour quelles valeurs de x sont-ils atteints ? 4) f admet-elle un maximum pour x = 0 ? Donner un intervalle ouvert contenant 0 dans lequel f(0) = 0 est un maximum pour f.
  - (complément du lecteur) D_f = ℝ ; minimum absolu −1/2 atteint en −1 et en 1 ; pas de maximum absolu ; 0 est maximum local en 0, par exemple sur ]−2, 2[.
- **Activité 6** (p.10) : montrer que a) f est croissante sur I signifie que b − a et f(b) − f(a) ont le même signe pour tous réels a et b distincts de I ; b) f est décroissante sur I signifie que b − a et f(b) − f(a) ont des signes contraires. (Précision du lecteur : au sens large, f(b) − f(a) peut être nul.)
- **Activité 7** (p.11) : montrer que • f est croissante sur I si et seulement si pour tous réels a et b distincts de I, (f(b) − f(a))/(b − a) ≥ 0 ; • f est décroissante sur I si et seulement si pour tous réels a et b distincts de I, (f(b) − f(a))/(b − a) ≤ 0 ; • f est constante sur I si et seulement si pour tous réels a et b distincts de I, (f(b) − f(a))/(b − a) = 0.
- **Activité 8** (p.11) : f(x) = x² − 2x + 5. a- a et b réels distincts : vérifier que f(b) − f(a) = b² − a² − 2(b − a) ; b- montrer que (f(b) − f(a))/(b − a) = b + a − 2 ; c- en déduire que f est croissante sur [1, +∞[ et décroissante sur ]−∞, 1].
- **Activité 9** (p.12) : le graphique représente une partie de la courbe (ζ) d'une fonction f paire dans un repère orthogonal (O, OI⃗, OJ⃗). Terminer la courbe de f.
  - Figure : partie x ≥ 0 seulement ; part de (0, 0), petit maximum d'environ 0,6 vers x = 0,9, coupe l'axe vers 1,6, minimum d'environ −3,3 vers x = 3,4, coupe l'axe vers 4,7, maximum d'environ 6,3 vers x = 6,4, coupe l'axe vers 7,8 puis descend sous −7 (lu sur la figure ; allure compatible avec x cos x, non dit par le manuel).
- **Activité 10** (p.12) : f impaire, de courbe ζ dans un repère (O, OI⃗, OJ⃗). Montrer que pour tout réel x de D_f : a) les points M(x, f(x)) et M'(−x, −f(x)) appartiennent à ζ ; b) les points M(x, f(x)) et M'(−x, −f(x)) sont symétriques par rapport à O.
- **Activité 11** (p.12) : f définie sur [−2, 2] par f(x) = x|x|. a- montrer que f est impaire ; b- tracer sa courbe (C) dans un repère (O, i⃗, j⃗). (complément du lecteur : f(x) = x² sur [0, 2], −x² sur [−2, 0] ; extrémités (2, 4) et (−2, −4).)
- **Activité 12** (p.13) : graphique d'une fonction f définie sur ℝ ; vrai ou faux : • f admet un maximum en 0 égal à 2 • f admet un minimum local en 2 égal −2 • f admet un maximum local en −1 égal à −2 • f admet un minimum local en 1 égal à 0.
  - Figure : monte de −∞ jusqu'à (0, 2), descend par (1, 0) jusqu'à (2, −2), remonte vers +∞ ; coupe l'axe vers −0,7, en 1, vers 2,7 ; passe par (−1, −2) et (3, 2) (lu sur la figure ; compatible avec x³ − 3x² + 2, non dit par le manuel).
  - (complément du lecteur) 1ᵉʳ item : vrai comme maximum local, faux comme maximum absolu (formulation ambiguë du manuel) ; 2ᵉ vrai ; 3ᵉ faux ; 4ᵉ faux.
- **Activité 13** (p.13) : (C) représente dans un repère (O, i⃗, j⃗) une fonction f définie sur ℝ. 1) a) comparer f(x + 2) et f(x) ; b) compléter : k ∈ ℤ, f(x + 2k) = … 2) a) pour tout réel x, le point M(x, f(x)) est un point de (C) : montrer que M'(x + 2, f(x)) est aussi un point de (C) ; b- montrer que MM'⃗ = 2.i⃗ ; c- en déduire que M' est l'image de M par une transformation que l'on caractérisera ; d- expliquer comment la connaissance de la partie de (C) correspondante à l'intervalle [0, 2] permet d'obtenir toute la courbe (C).
  - Figure : ligne brisée « en dents de scie » : sommets (−1 ; 1,5), (0, 0), (1 ; 1,5), (2, 0), (3 ; 1,5), (4, 0), puis pointillés ; points M, M', M'' à la même hauteur (0,75) aux abscisses x = 0,5, x + 2, x + 4 (lu sur la figure).
  - (complément du lecteur) f(x + 2) = f(x) ; f(x + 2k) = f(x) ; translation de vecteur 2i⃗.
- **Activité 14** (p.15) : f définie sur ℝ, périodique de période 4 et impaire ; la figure donne la partie de (C_f) relative à [0, 2]. 1) reproduire la figure ; 2) a- en utilisant la parité, construire la partie de (C_f) relative à [−2, 0] ; b- terminer la construction de la partie relative à [−4, 5] ; 3) déterminer f(2005) et f(2006).
  - Figure : ligne brisée (0, 0), (0,5 ; 1), (1,5 ; 1), (2, 0) (lu sur la figure).
  - (complément du lecteur) 2005 = 4 × 501 + 1 donc f(2005) = f(1) = 1 ; 2006 = 4 × 501 + 2 donc f(2006) = f(2) = 0.
- **Activité 15** (p.15) : a) montrer que f : x ↦ sin(2x − 1) est périodique de période π ; b) montrer que les fonctions x ↦ sin(ax + b) et x ↦ cos(ax + b), a ≠ 0, sont périodiques de période 2π/|a|.

**FONCTIONS AFFINES PAR INTERVALLES** (p.15–16)

- **Activité 16** (p.15) : f définie sur ℝ par f(x) = x + 3 − |2x − 2|. 1) a- montrer que f(x) = −x + 5 si x ∈ [1, +∞[ et f(x) = 3x + 1 si x ∈ ]−∞, 1] ; b- montrer que f est strictement décroissante sur [1, +∞[ et strictement croissante sur ]−∞, 1], résumer les variations dans un tableau ; d- (le manuel saute la lettre c) que représente 4 pour f ? 2) a- tracer (C) dans un repère (O, i⃗, j⃗) ; b- m réel donné : déterminer, suivant les valeurs de m, le nombre de solutions de l'équation f(x) = m. « Commentaire : La fonction f est une fonction affine par intervalles. »
  - (complément du lecteur) 4 = f(1) est le maximum absolu de f ; m < 4 : deux solutions ; m = 4 : une ; m > 4 : aucune.
- **Activité 17** (p.16) : la figure représente la courbe d'une fonction définie sur [−1, +∞[. 1) Peut-on déterminer f(π) ? 2) a) montrer que f(x) = 2x + 2 pour x ∈ [−1, 0] ; 2 pour x ∈ [0, 2] ; −x + 4 pour x ∈ [2, +∞[ ; b) déterminer f(π), f(−1/2) et f(√2).
  - Figure : (−1, 0), (0, 2), (2, 2), puis demi-droite descendante par (4, 0) et (6, −2) (lu sur la figure).
  - (complément du lecteur) f(π) = 4 − π ; f(−1/2) = 1 ; f(√2) = 2.

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Définition** (p.9) — « Soit f une fonction numérique à variable réelle. L'ensemble des réels x tels que f(x) existe s'appelle **ensemble de définition** de f ou **domaine de définition** de f, noté D_f. »

> **Définition** (p.10) — « Soit f une fonction définie sur un intervalle I de IR. On dit que : • f est croissante sur I si et seulement si pour tous réels a et b de I, si a < b alors f(a) ≤ f(b) • f est décroissante sur I si et seulement si pour tous réels a et b de I, si a < b alors f(a) ≥ f(b) • f est strictement croissante sur I si et seulement si pour tous réels a et b de I, si a < b alors f(a) < f(b) • f est strictement décroissante sur I si et seulement si pour tous réels a et b de I, si a < b alors f(a) > f(b) »

> **Définition** (p.10) — « Soit a et b deux réels distincts de I. Le réel (f(b) − f(a))/(b − a) s'appelle le taux d'accroissement de f entre a et b. »

> **Définition** (p.11) — « Une fonction f est dite paire si : Pour tout réel x de D_f, ona : −x ∈ D_f et f(−x) = f(x). »

> **Conséquences** (p.11, hors encadré) — « Soit f une fonction paire de courbe représentative ζ dans un repère (O, i⃗, j⃗) • Pour tout réel x de D_f, les points M(x,f(x)) et M'(−x,f(−x)) appartiennent à ζ • Si le repère est orthogonal alors les points M et M' sont symétriques par rapport à (O, j⃗). » (Figure : courbe en deux morceaux symétriques par rapport à l'axe des ordonnées, M' et M à la même hauteur reliés par un pointillé.)

> **Point méthode** (p.12) — « Pour tracer la courbe représentative ζ d'une fonction paire, dans un repère orthogonal (O, OI⃗, OJ⃗) on trace la partie correspondante à x ≥ 0 ou à x ≤ 0 puis on termine par symétrie par rapport à (OJ). »

> **Définition** (p.12) — « Une fonction f est dite impaire si : Pour tout réel x de D_f, ona : −x ∈ D_f et f(−x) = −f(x). »

> **Point méthode** (p.12) — « Pour tracer la courbe représentative ζ d'une fonction impaire, dans un repère (O, OI⃗, OJ⃗) on trace la partie correspondante à x ≥ 0 ou à x ≤ 0 puis on termine par symétrie par rapport à O. »

> **Définition** (p.13) — « Soit f une fonction définie sur une partie D de IR et x₀ un réel de D. • Lorsque f(x₀) est la plus grande valeur de f sur D, on dit que f admet un maximum absolu en x₀. c'est-à-dire pour tout réel x de D, f(x) ≤ f(x₀). • Lorsque f(x₀) est la plus petite valeur de f sur D, on dit que f admet un minimum absolu en x₀. c'est-à-dire pour tout réel x de D, f(x) ≥ f(x₀). • on dit que f admet un maximum local (ou relatif) en x₀ s'il existe un intervalle ouvert I inclus dans D où f(x₀) est la plus grande valeur de f sur I. • on dit que f admet un minimum local (ou relatif) en x₀ s'il existe un intervalle ouvert I inclus dans D où f(x₀) est la plus petite valeur de f sur I. » (Précision du lecteur : il faut que I **contienne x₀** ; le résumé p.18 le dit.)

> **Encadré** (p.14, suite de l'activité 13) — « On a : Pour tout réel x, f(x + 2) = f(x). On dit que f est périodique de période 2. On a aussi : pour tout k ∈ ℤ, 2k est une période de f. » (Précision du lecteur : k ≠ 0, une période étant non nulle d'après la définition qui suit.)

> **Définition** (p.14) — « Soit f une fonction définie sur ℝ et T un réel non nul. f est périodique de période T si pour tout réel x, f(x + T) = f(x). »

> **Encadré** (p.14) — « Les fonctions x ↦ sin x et x ↦ cos x sont périodiques de période 2π »

> **Conséquences** (p.14, hors encadré) — « Soit f une fonction périodique de période T et de courbe représentative (C). • Pour tout k ∈ ℤ, kT est une période de f. • Pour tout réel x et pour tout k ∈ ℤ, les points M(x, f(x)) et M'(x + kT, f(x)) appartiennent à (C) et on a : M' = t_{kT i⃗}(M) »

> **Point méthode** (p.14) — « Pour tracer la courbe représentative (C) d'une fonction périodique f de période T, On commence par tracer la partie C₁ correspondante à un intervalle de longueur T (généralement [0, T] ou [−T/2, T/2]) puis on complète la courbe à l'aide de translations successives de vecteurs T.i⃗ et −T.i⃗ » (Figure : une arche au-dessus de [0 ; ≈ 2,25], de hauteur ≈ 1,1, puis flèche « f périodique de période T » et la même arche répétée de part et d'autre.)

> **Remarque** (p.14, hors encadré) — « • Chacun des intervalles [0, T], [−T/2, T/2] s'appelle intervalle d'étude de f. • Si de plus f est paire ou impaire l'intervalle d'étude de f sera [0, T/2] »

> **Définition** (p.16) — « La fonction f est dite **fonction affine par intervalles** si son domaine de définition est une réunion d'intervalles sur chacun des quels f(x) est de la forme ax + b »

> **Conséquence** (p.16, hors encadré) — « f est une fonction affine par intervalles signifie la courbe représentative de f est une réunion de demi-droites ou de segments de droite. »

### Exemples et exercices résolus

- **Exemple** (p.9) : « Soit f : x ↦ √(1 − x²). Montrer que D_f = [−1, 1] ». Pas de résolution imprimée. (complément du lecteur : f(x) existe ssi 1 − x² ≥ 0, soit x² ≤ 1, soit −1 ≤ x ≤ 1.)
- Aucun exercice résolu dans ce chapitre.

### Activités calculatrice / logiciel

Aucune.

### Résumé du chapitre (p.17–18, VERBATIM)

> (p.17) « Soit f une fonction numérique d'une variable réelle. Le domaine de définition de f est l'ensemble des réels x tels que f(x) existe. »

> (p.17) « Soit f une fonction définie sur un intervalle I de ℝ. Pour tous réels a et b distincts de I : Si (f(b) − f(a))/(b − a) ≥ 0 alors f est croissante sur I. Si (f(b) − f(a))/(b − a) ≤ 0 alors f est décroissante sur I »

> (p.17) « Soit f une fonction définie sur une partie D de IR. f est **paire** si : pour tout réel x de D on a : −x ∈ D et f(−x) = f(x). Dans ce cas la courbe représentative de f dans un repère **orthogonal** (O, i⃗, j⃗) admet l'axe (O, j⃗) comme axe de symétrie. »

> (p.17) « f est impaire si pour tout réel x de D on a : −x ∈ D et f(−x) = −f(x). Dans ce cas la courbe représentative de f dans un repère (O, i⃗, j⃗) admet l'origine O comme centre de symétrie. »

> (p.17) « Soit f une fonction définie sur IR et T un réel **strictement positif**. f est périodique de période T si pour tout réel x, f(x+T) = f(x). Les fonctions : x → sin(ax + b) et x → cos(ax + b), (a ≠ 0) sont périodiques de période 2π/|a| »

> (p.18) « Soit f une fonction définie sur une partie D de IR et x₀ ∈ D. • Si pour tout x de D, f(x) ≤ f(x₀), on dit que f admet un maximum absolu en x₀ • Si pour tout x de D, f(x) ≥ f(x₀), on dit que f admet un minimum absolu en x₀ • S'il existe un intervalle ouvert I de D contenant x₀ tel que pour tout x de I, f(x) ≤ f(x₀), on dit que f admet un maximum local en x₀. • S'il existe un intervalle ouvert I de D contenant x₀ tel que pour tout x de I, f(x) ≥ f(x₀), on dit que f admet un minimum local en x₀. • f est une fonction affine par intervalles si son domaine de définition est réunion d'intervalles sur chacun desquels f(x) est de la forme ax + b. • La représentation graphique d'une fonction affine par intervalles est une réunion de demi-droites ou de segments de droites. »

### Exercices et problèmes (p.19–22) — 13 exercices, 2 problèmes

- **Ex. 01** (p.19) : déterminer le domaine de définition (résultat sous la forme d'une réunion d'intervalles) : f₁ : x ↦ −x² + 3x + 4 ; f₂ : x ↦ (2x + 1)/(x² − 3x + 2) ; f₃ : x ↦ √(x² − 1) ; f₄ : x ↦ −2x + 1 si x ≤ 1, 2/(x − 1) si x > 1.
- **Ex. 02** (p.19) : préciser le sens de variation de f et construire sa courbe : • f(x) = |x + 1| + |x − 1| • f(x) = |2x − 4| + x • f(x) = |x − 1| + |x| + |x + 1|.
- **Ex. 03** (p.19) : la figure est la représentation graphique d'une fonction f définie sur ℝ. 1) a) dresser le tableau de variation ; b) exprimer f(x) dans chacun des intervalles ]−∞ ; 2], [2 ; 5] et [5 ; +∞[ [sic : la figure change de pente en x = 4, non en 5 ; il faut ]−∞ ; 2], [2 ; 4] et [4 ; +∞[]. 2) résoudre l'équation f(x) = 1 a- graphiquement ; b- par le calcul.
  - Figure : demi-droite descendante passant par (−2, 4), (0, 2) jusqu'à (2, 0) ; segment montant de (2, 0) à (4, 3) ; demi-droite descendante de (4, 3) par (5, 0) et (6, −3) ; pointillés de (4, 3) vers les axes (lu sur la figure).
- **Ex. 04** (p.19) : dans un magasin de matériaux de construction on vend en promotion un produit : • si le poids acheté est inférieur ou égal à 20 kg, le prix du kilogramme est 15 dinars ; • si le poids dépasse 20 kg, le prix du kilo est 12 dinars. x : poids en kg de la quantité achetée ; f(x) : prix. 1) exprimer f(x) en fonction de x pour 0 ≤ x ≤ 20 et pour x > 20 ; 2) a- tracer la courbe de f dans un repère (O, i⃗, j⃗) (unités à choisir, feuille entière) ; b- déterminer le prix de 50 kg, graphiquement puis avec l'expression de f(x).
- **Ex. 05** (p.19–20) : de f on ne connaît que son tableau de variation : x de −∞ à +∞ ; f décroît de +∞ à −21/4 sur ]−∞, 1/2] en prenant la valeur 0 en −1 ; f croît de −21/4 à +∞ sur [1/2, +∞[ en prenant la valeur 0 en 2. 1) a- donner, pour chaque intervalle où elle est monotone, le sens de variation de f ; b- comparer f(−1) et f(−2), puis f(3) et f(5). 2) a- résoudre f(x) = 0 ; b- déterminer le signe de f(x) pour tout x de ℝ (tableau). 3) tracer une courbe qui pourrait être celle de f.
- **Ex. 06** (p.20) : f définie sur ℝ par la courbe (C). 1) f est-elle une fonction affine par intervalles ? 2) dresser le tableau de variation ; 3) f admet-elle un minimum local ? un maximum local ? en quels points ? 4) a- résoudre graphiquement f(x) = 0 ; b- déterminer le signe de f(x) pour x ∈ ℝ ; 5) construire sur le même graphique la courbe de x ↦ −f(x).
  - Figure : monte de −∞ en passant par (0, 0) jusqu'à (1, 4), descend par (2, 2) jusqu'à (3, 0) (tangente à l'axe), remonte par (4, 4) (lu sur la figure ; compatible avec x(x − 3)², non dit par le manuel).
- **Ex. 07** (p.20) : étudier la parité de f : f : x ↦ x²/(x² + 1) ; x ↦ 2x/(x² + 1) ; x ↦ x/(|x| + 1) ; x ↦ (x − 2)/(x + 3) ; x ↦ x²/(x − 1) ; x ↦ |x − 1| − |x + 1|.
- **Ex. 08** (p.20) : le graphique représente une partie de la représentation graphique d'une fonction f paire. 1) a- déterminer le domaine de définition D de f ; b- compléter la courbe ; 2) a- résumer le sens de variation de f dans un tableau ; b- que représente f(2) pour f ? 3) résumer dans un tableau les sens de variation de f sur ℝ [sic : la courbe ne coupe pas l'axe des ordonnées, f n'est pas définie en 0 ; lire « sur D »] et préciser ses extremums.
  - Figure : partie x > 0 ; la courbe monte depuis −∞ près de l'axe des ordonnées, passe par (1, 0), atteint son maximum (2, 1), puis décroît lentement en restant positive : environ 0,75 en 4 et 0,55 en 6 (lu sur la figure ; compatible avec 4(x − 1)/x², non dit par le manuel).
- **Ex. 09** (p.20) : même exercice que le précédent avec f impaire.
- **Ex. 10** (p.21) : f(x) = x³ − 3x sur ℝ. 1) montrer que f est impaire ; 2) a- a et b réels distincts : montrer que (f(b) − f(a))/(b − a) = b² + ab + a² − 3 ; b- en déduire que f est croissante sur [1, +∞[ et décroissante sur [−1, 1].
- **Ex. 11** (p.21) : f définie sur ℝ par trois conditions : • f(x) = 2x pour x ∈ [0, 1] ; • f est paire ; • f est périodique de période 2. 1) construire la partie de la courbe relative à [0, 1] dans un repère orthonormé ; 2) compléter pour x ∈ [−1, 1] en utilisant la parité ; 3) compléter C_f pour x ∈ [−4, 4].
- **Ex. 12** (p.21) : le même exercice que le précédent avec f impaire. [sic : énoncé contradictoire — avec f impaire de période 2, f(−1) = −f(1) = −2 et f(−1) = f(1) = 2 ; il faut par exemple f(x) = 2x sur [0, 1[ et f(1) = 0.]
- **Ex. 13** (p.21) : déterminer la plus petite période strictement positive des fonctions : x ↦ sin(2x + 1) ; x ↦ cos(−2x + 3) ; x ↦ |sin x| ; x ↦ −sin² x + 2 ; x ↦ |cos(2x + 3)|. Préciser le domaine d'étude le plus réduit pour chaque fonction.
- **Problème 1** (p.21) : un agriculteur choisit les dimensions d'une parcelle rectangulaire (ou carrée) de surface constante S (S ∈ ℝ₊*) ; il a intérêt à ce que le périmètre P soit le plus petit possible. 1) x désigne l'un des côtés : montrer que P = 2(x + S/x), x ∈ ℝ₊*. 2) sens de variation de P : ℝ₊* → ℝ, x ↦ 2(x + S/x) : a- a et b strictement positifs distincts : montrer que le taux d'accroissement T = (P(b) − P(a))/(b − a) = 2(1 − S/(ab)) ; b- montrer que pour tous a et b de ]0, √S], T ≤ 0 et pour tous a et b de [√S, +∞[, T ≥ 0 ; c- résumer dans un tableau les variations de P. 3) en déduire que P est minimum pour x = √S et que dans ce cas le terrain est carré.
- **Problème 2 : Fonction partie entière** (p.22) : « On sait que tout nombre rationnel x possède une partie entière qui est un entier relatif noté E(x) et une partie décimale, qu'on notera d(x) et qui appartient à [0, 1[ ». Exemples imprimés : x = 2,37 : E(x) = 2, d(x) = 0,37 ; x = −3,4 = −4 + 0,6 : E(x) = −4, d(x) = 0,6 ; x = 2 : E(x) = 2, d(x) = 0 ; x = 31/8 = 3,875 : E(x) = 3, d(x) = 0,875. « On admet que pour tout réel x il existe un entier relatif n unique tel que n ≤ x < n + 1. Cet entier n s'appelle la partie entière de x et noté E(x). »
  - A) 1) remplir le tableau de E(x) pour x = −2,5 ; −2 ; −1,5 ; −1 ; −1/10⁵ ; 0 ; 0,7 ; π ; 11/3 ; √35. 2) déterminer E(x) pour x ∈ [−1, 0[ ; x ∈ [0, 1[ ; x ∈ [1, 2[ ; x ∈ [n, n + 1[, n ∈ ℤ.
  - Commentaire : « La fonction : x → E(x) est appelée partie entière. Le graphique suivant donne sa représentation graphique » : paliers horizontaux de hauteur n sur [n, n + 1[, point plein à l'extrémité gauche, de n = −2 à n = 3, puis le point (4, 4) (lu sur la figure).
  - B) 1) n entier relatif et x réel tel que n ≤ x < n + 1 : a- donner un encadrement de x + 1 ; b- en déduire que pour tout réel x, E(x + 1) = E(x) + 1. 2) f : ℝ → ℝ, x ↦ − E(x) [sic : cette fonction n'est pas périodique ; lire x ↦ x − E(x)] : a- montrer que f est périodique de période 1 ; b- montrer que pour tout réel x de [0, 1[, f(x) = 0 [sic : avec x ↦ x − E(x), on a f(x) = x sur [0, 1[] ; c- en utilisant la question précédente et la périodicité, tracer la courbe de f dans un repère (O, i⃗, j⃗).

### Math et culture

Pas de page « Math et culture » dans ce chapitre.

### Vocabulaire et notations du manuel

- Vocabulaire : fonction numérique à variable réelle, ensemble (ou domaine) de définition, croissante / décroissante / strictement, monotone, taux d'accroissement, paire / impaire, maximum / minimum absolu, local (ou relatif), extremum, périodique, période, intervalle (ou domaine) d'étude, fonction affine par intervalles, partie entière, partie décimale, tableau de variation, courbe représentative.
- Ensembles : IR (ou ℝ), ℝ₊*, ℤ ; intervalles à crochets avec **virgule** [0 , 3], ]−∞ , 1] (point-virgule seulement à l'exercice 03).
- f : x ↦ …, D_f ; courbe notée (C), (C_f), ζ ou (P) ; repère (O, i⃗, j⃗) ou (O, OI⃗, OJ⃗) ; axe des ordonnées (O, j⃗) ou (OJ).
- Translation de vecteur kT i⃗ : t_{kT i⃗} ; partie entière E(x), partie décimale d(x).
- « Ona » et « si est seulement si » sont des coquilles du manuel (p.11–12), à ne pas reproduire.

### Bornes de scope

- ✅ INCLUS : ensemble de définition (polynôme, quotient, racine, valeur absolue, fonction définie par morceaux) ; sens de variation par la définition et par le signe du taux d'accroissement ; parité et symétries de la courbe ; extremums absolus et locaux ; périodicité, y compris sin(ax + b), cos(ax + b) de période 2π/|a| ; fonctions affines par intervalles, valeurs absolues ; lecture graphique (équations, inéquations, nombre de solutions de f(x) = m) ; modélisation (tarif, puissance électrique, périmètre minimal) ; partie entière (en problème).
- ⛔ EXCLU : dérivée ; limites et asymptotes ; composée de fonctions ; opérations sur les fonctions et leurs variations ; axe x = a ou centre de symétrie quelconques ; majorant / minorant / fonction bornée ; tangente (tan) ; démonstration de l'existence de la partie entière (admise).

### Sondage et incertitudes

- Pages 7 à 22 toutes lues sur image ; zoom sur p.19 (figure de l'ex. 03, tableau de l'ex. 05) et p.22 (tableaux, B 2).
- Erreurs `[sic]` : p.19 ex. 03 (intervalles) ; p.20 ex. 08 (« sur ℝ ») ; p.21 ex. 12 (énoncé contradictoire) ; p.22 pb 2 B 2 (−E(x) au lieu de x − E(x), et f(x) = 0).
- Imprécisions : p.13 (extremum local sans « contenant x₀ ») ; p.14 (k = 0 donnerait une période nulle) ; p.14 « T non nul » contre p.17 « T strictement positif » ; p.9 act. 4 e et p.13 act. 12 (maximum sans préciser local ou absolu) ; p.15 act. 16 (lettre c absente).
- `[?]` : aucun.

## 2.2 Chapitre 2 — Notion de limite (manuel 222351, p.23–40)

1ʳᵉ partie, chapitre 2. Plan constaté : Introduction (p.23), Cours (p.24–36 : « Limite d'une fonction en +∞, en −∞ » ; « Règles de calculs sur les limites » ; « Limite d'une fonction en x₀, (x₀ ∈ ℝ) » ; « Limite à droite, limite à gauche d'une fonction en x₀, (x₀ ∈ ℝ) » ; « Limite infinie d'une fonction en x₀, (x₀ ∈ ℝ) »), Résumé (p.37), Exercices et Problèmes (p.38–39), Math et Culture (p.40).

### Introduction / activités préliminaires (p.23)

Pas d'activité préliminaire. Épigraphe : « Le fini ne se distingue de l'infini que par l'imperfection » PIERE REVELDY [sic : Pierre Reverdy]. Texte : « La notion de limite d'une fonction est une notion subtile. Sa définition rigoureuse présente peu d'intérêt à ce niveau d'étude. Par contre le calcul des limites ne présente pas trop de difficultés et est facilité par l'utilisation des règles pratiques et précises. Pour ces raisons, on se contentera sagement d'introduire cette notion intuitivement à l'aide d'expériences et de graphiques ».

### Cours — activités (p.24–36)

**LIMITE D'UNE FONCTION EN +∞, en −∞** (p.24–27)

- **Activité 1** (p.24) : les points A et H sont fixes avec AH = 2 ; M varie sur la perpendiculaire à (AH) en H ; on pose AM = x avec x ≥ 2. 1) Montrer que MH = √(x² − 4). 2) f définie sur [2, +∞[ par f(x) = √(x² − 4) ; comportement de MH = f(x) lorsque x prend des valeurs positives de plus en plus grandes : remplir à la calculatrice le tableau pour x = 10 ; 100 ; 1000 ; 100000000. 3) a- trouver un réel positif a tel que : si x > a alors f(x) > 100 ; b- compléter : pour que f(x) soit plus grand que 1000 il suffit que x soit plus grand que … « On voit que f(x) dépasse n'importe quel nombre strictement positif fixé à l'avance pourvu que x devienne assez grand. »
  - Figure : A et H sur une horizontale, angle droit en H, M au-dessus de H sur la verticale, [AM] noté x.
  - (complément du lecteur) f(10) = √96 ≈ 9,80 ; f(100) = √9996 ≈ 99,98 ; f(1000) ≈ 999,998 ; f(10⁸) ≈ 10⁸ ; a = √10004 ≈ 100,02 ; √1000004 ≈ 1000,002.
- **Activité 2** (p.25) : repère orthonormé (O, i⃗, j⃗), A(0, 1), B(−2, 0) ; Δ perpendiculaire à (ox) en B. À tout point M de la demi-droite [ox) privée de O, on associe le point d'intersection N des droites (AM) et Δ ; OM = x. 1) Montrer que BN = (x + 2)/x (on pourra utiliser le théorème de Thalès). 2) f définie sur ]0, +∞[ par f(x) = (x + 2)/x : a- montrer que f(x) ≥ 1 ; b- remplir à la calculatrice le tableau pour x = 10 ; 100 ; 1000 ; 100000000 ; c- déterminer un réel strictement positif A tel que si x > A alors |f(x) − 1| < 10⁻² ; d- compléter : pour avoir |f(x) − 1| < 10⁻³ il suffit que x soit plus grand que …
  - (complément du lecteur) 1,2 ; 1,02 ; 1,002 ; 1,00000002 ; |f(x) − 1| = 2/x, donc A = 200 et 2000.
- **Activité 3** (p.26) : repère orthonormé (O, i⃗, j⃗) ; (C) représente une fonction f définie sur ]−∞, 0] ; D : y = 3 ; à tout point M de (C) d'abscisse x on associe son projeté orthogonal N sur D. a) Montrer que MN = |f(x) − 3|. b) Que devient MN quand x tend vers −∞ ?
  - Figure : courbe issue de l'origine, décroissante sur ]−∞, 0], croissant quand on va vers la gauche en s'approchant de la droite y = 3 par-dessous ; en x = −6, M est à hauteur 2,5 environ (lu sur la figure). (complément du lecteur : MN tend vers 0.)
- **Activité 4** (p.26) : f : x ↦ (x − 3)/x. a) Montrer que lim_{x→+∞} (f(x) − 1) = lim_{x→−∞} (f(x) − 1) = 0. b) En déduire lim_{x→+∞} f(x) et lim_{x→−∞} f(x). (complément du lecteur : 1 et 1.)
- **Activité 5** (p.27) : f : x ↦ (2x + 3)/x. 1°) Domaine de définition ? 2°) Vérifier que pour tout x ∈ ℝ*, f(x) = 2 + 3/x. En déduire lim_{x→−∞} f(x) et lim_{x→+∞} f(x). (complément du lecteur : 2 et 2.)

**RÈGLES DE CALCULS SUR LES LIMITES** (p.27–29) : tableau (voir plus bas), trois exercices résolus, puis :

- **Activité 6** (p.29) : calculer lim_{x→+∞} f(x) et lim_{x→−∞} f(x) : f(x) = −3x + 4 ; f(x) = −2x² + 4x − 7 ; f(x) = (2x − 1)/(x + 1) ; f(x) = (x² + 3x + 1)/(2x + 1) ; f(x) = (x² + 3x − 1)/(x² + 2x − 3) ; f(x) = (2x + 1)·((x − 1)/(x² + 1)).
  - (complément du lecteur, en +∞ puis −∞) −∞, +∞ ; −∞, −∞ ; 2, 2 ; +∞, −∞ ; 1, 1 ; 2, 2.

**LIMITE D'UNE FONCTION EN x₀, (x₀ ∈ ℝ)** (p.29–30)

- **Activité 7** (p.29) : f définie sur ]−∞, 0[ ∪ ]0, +∞[ par f : x ↦ sin x / x ; x **exprimé en radian**, prend des valeurs de plus en plus proches de 0. Compléter le tableau de sin x / x pour x(rd) = −0,01 ; −0,001 ; −0,0001 ; 0 ; 0,0001 ; 0,001 ; 0,1 (valeur imprimée pour 0,1 : 0,998334). « On constate que f(x) prend des valeurs aussi proche de 1 que l'on veut pourvu que x soit assez proche de 0. On traduit ce fait en disant que : **f(x) tend vers 1 lorsque x tend vers 0 et on écrit** lim_{x→0} f(x) = 1 ».
  - (complément du lecteur) f(±0,01) ≈ 0,999983 ; f(±0,001) ≈ 0,9999998 ; f n'est pas définie en 0 (case à barrer).
- **Activité 8** (p.29) : f définie sur ℝ par f(x) = x² − 2x + 3 si x > 1 ; f(x) = x + 1 si x ≤ 1 ; courbe donnée dans un repère orthonormé. Remplir le tableau pour x = 0,9 ; 0,99 ; 0,999 ; 1 (f(1) = 2 imprimé) ; 1,001 ; 1,01. « On constate que f(x) prend des valeurs aussi proches que l'on veut de 2 pourvu que x s'approche suffisamment de 1. On écrit lim_{x→1} f(x) = 2 ».
  - Figure : demi-droite y = x + 1 jusqu'à (1, 2), prolongée sans saut par un arc de parabole croissant. (complément du lecteur : 1,9 ; 1,99 ; 1,999 ; 2 ; 2,000001 ; 2,0001.)
- **Activité 9** (p.30) : déterminer la limite de f en x₀ : f(x) = −2x + 4, x₀ = 3 ; f(x) = (x + 3)/(−2x + 1), x₀ = 4 ; f(x) = 3x² + 2x + 6, x₀ = −2 ; f(x) = (1/(x + 2))·(x − √(x + 1)), x₀ = 6 ; f(x) = √(3x − 2), x₀ = 1.
  - (complément du lecteur) −2 ; −1 ; 14 ; (6 − √7)/8 ; 1.

**LIMITE À DROITE, LIMITE À GAUCHE D'UNE FONCTION EN x₀, (x₀ ∈ ℝ)** (p.30–32)

- **Activité 10** (p.30) : courbe d'une fonction f définie sur ]−∞, 1[ ∪ ]1, +∞[. • À l'aide du graphique, déterminer le réel ℓ vers lequel tend f(x) lorsque x tend vers 1 en étant supérieur à 1. • Déterminer aussi le réel ℓ' vers lequel tend f(x) lorsque x tend vers 1 en étant inférieur à 1.
  - Figure : à gauche de 1, demi-droite passant par l'origine et aboutissant à (1 ; 0,5), équation y = x/2 ; à droite de 1, arc de parabole partant de (1, 2), minimum (2, 0), repassant par (3, 2) (lu sur la figure). ℓ = 2, ℓ' = 1/2 (donnés par le commentaire du manuel).
- **Activité 11** (p.31) : f définie sur ℝ par f(x) = 2/x + x si x ≥ 2 ; f(x) = x + 1 si x < 2. Déterminer les limites de f à droite et à gauche en 2. Que remarquez-vous ? Commentaire imprimé : « On remarque que lim_{x→2⁺} f(x) = lim_{x→2⁻} f(x) = 3, ce qui nous conduit à dire que f admet une limite en 2 égale à 3. »
- **Activité 12** (p.32) : compléter par la valeur manquante ou par « n'existe pas » le tableau (lignes lim_{x→x₀⁺} f(x) ; lim_{x→x₀⁻} f(x) ; lim_{x→x₀} f(x)) : colonne 1 : 1 ; −1 ; … — colonne 2 : n'existe pas ; 3 ; … — colonne 3 : … ; … ; −2 — colonne 4 : −1 ; −1 ; …
  - (complément du lecteur) col. 1 : n'existe pas ; col. 2 : n'existe pas ; col. 3 : −2 et −2 ; col. 4 : −1.
- **Activité 13** (p.32) : f définie sur ℝ − {1} par f(x) = (x² − 2x + 1)/|x − 1| + 2x. a- Déterminer lim_{x→1⁺} f(x) et lim_{x→1⁻} f(x). b- Que peut-on conclure ?
  - (complément du lecteur) f(x) = |x − 1| + 2x ; les deux limites valent 2, donc lim_{x→1} f(x) = 2.

**LIMITE INFINIE D'UNE FONCTION EN x₀, (x₀ ∈ ℝ)** (p.32–36)

- **Activité 14** (p.32–33) : f définie sur ℝ* par f(x) = 1/x, courbe (C) en repère orthonormé (hyperbole, deux branches). 1) M(x, f(x)) point de (C) avec x > 0 : comment se comporte l'ordonnée f(x) lorsque x prend des valeurs de plus en plus proches de 0 ? « On traduit cette situation en disant : **la limite à droite de f(x) en 0 est +∞ et on écrit** lim_{x→0⁺} f(x) = +∞ ». 2) N(x, f(x)) point de (C) avec x < 0 : même question. « […] **la limite à gauche de f(x) en 0 est −∞ et on écrit** lim_{x→0⁻} f(x) = −∞ ».
- **Activité 15** (p.34) : déterminer le domaine de définition de f et les limites à droite et à gauche de f en x₀ : a) f(x) = (x − 3)/(−x + 2), x₀ = 2 ; b) f(x) = (x + 3)/(x² − x), x₀ = 0 et x₀ = 1 ; c) f(x) = (x² − 1)/(2x² − x − 1), x₀ = 1 et x₀ = −1/2 ; d) f(x) = (√(x + 1) − 2)/(x − 3)², x₀ = 3.
  - (complément du lecteur, droite puis gauche) a) +∞, −∞ ; b) en 0 : −∞, +∞ ; en 1 : +∞, −∞ ; c) en 1 : 2/3 des deux côtés (forme 0/0) ; en −1/2 : +∞, −∞ ; d) forme 0/0, f(x) = 1/((x − 3)(√(x + 1) + 2)) : +∞, −∞.
- **Activité 16** (p.34) : f définie sur ℝ par f(x) = x³ − 2x + 1. 1) Déterminer lim_{x→+∞} x³ et lim_{x→+∞} (−2x + 1) ; « On remarque que le calcul direct de lim_{x→+∞} f(x) donne une forme indéterminée +∞−∞ ». 2) a) Vérifier que, pour tout x ≠ 0, f(x) = x³(1 − 2/x² + 1/x³) ; b) montrer que lim_{x→+∞} (1 − 2/x² + 1/x³) = 1 ; c) en déduire la limite de f en +∞. 3) Montrer, par la même démarche, que lim_{x→−∞} f(x) = −∞.
- **Activité 17** (p.35) : déterminer lim_{x→+∞} f(x) et lim_{x→−∞} f(x) pour f(x) = −x² + 3x + 1 ; f(x) = x⁵ − 2x⁴ + x + 7. (complément du lecteur : −∞, −∞ ; +∞, −∞.)
- **Activité 18** (p.35) : f(x) = (x² − x + 3)/(2x + 1). a) Domaine de définition ; b) montrer que pour tout x ≠ −1/2 et x ≠ 0, f(x) = x·(1 − 1/x + 3/x²)/(2 + 1/x) ; c) montrer que lim_{x→+∞} (1 − 1/x + 3/x²)/(2 + 1/x) = 1/2, en déduire que lim_{x→+∞} f(x) = +∞ ; d) déterminer lim_{x→−∞} f(x) = +∞ [sic : la limite est −∞, puisque x → −∞ et le quotient → 1/2].
- **Activité 19** (p.35) : limite de f(x) en +∞ et en −∞ : a) f(x) = (x² − x − 1)/(2x² + x + 1) ; b) f(x) = (2x − 3)/(x² + x + 1). (complément du lecteur : a) 1/2 et 1/2 ; b) 0 et 0.)
- **Activité 20** (p.35) : f(x) = (1/x)(x + √x). 1) Domaine de définition ; 2) a) calculer lim_{x→+∞} 1/x et lim_{x→+∞} (x + √x) ; « On remarque que le calcul direct de lim_{x→+∞} f(x) donne une forme indéterminée 0 × ∞ » ; b) montrer que f(x) = 1 + 1/√x ; c) en déduire lim_{x→+∞} f(x) = +∞ [sic : la limite est 1, puisque 1/√x → 0]. (complément du lecteur : D_f = ]0, +∞[.)
- **Activité 21** (p.36) : f(x) = (x² − 4)/(x² + 3x − 10). 1) Domaine de définition ; 2) a) calculer lim_{x→2} (x² − 4) et lim_{x→2} (x² + 3x − 10) ; b) peut-on déduire lim_{x→2} f(x) ? 3) a) montrer que pour tout réel x ≠ 2 et x ≠ 5 [sic : x ≠ −5] on a f(x) = (x + 2)/(x + 5) ; c) (lettre b absente) en déduire lim_{x→2} f(x). (complément du lecteur : D_f = ℝ \ {−5, 2} ; limite 4/7.)
- **Activité 22** (p.36) : déterminer lim_{x→x₀} f(x) : a) f(x) = (x² − 3x + 2)/(x − 1), x₀ = 1 ; b) f(x) = (√(x + 2) − 2)/(x − 2), x₀ = 2 ; c) f(x) = (8x³ − 27)/(4x² − 9), x₀ = 3/2, x₀ = −3/2.
  - (complément du lecteur) a) −1 ; b) 1/4 (quantité conjuguée) ; c) en 3/2 : 9/2 ; en −3/2 : pas de limite (+∞ à droite, −∞ à gauche).
- **Activité 23** (p.36) : « On sait déjà que lim_{x→0} sin x / x = 1 c'est-à-dire que pour des petites valeurs de x en radian, sinx est très voisin de x. (Vous pouvez le vérifier à l'aide d'une calculatrice) ». Déterminer lim_{x→0} (1 − cos x)/x² et lim_{x→0} (1 − cos x)/x : a) vérifier que (1 − cos x)(1 + cos x) = sin² x ; b) montrer que pour tout x ∈ [−π/2, π/2] − {0}, (1 − cos x)/x² = (1/(1 + cos x))·(sin x / x)² ; c) en déduire que lim_{x→0} (1 − cos x)/x² = 1/2 ; d) montrer alors que lim_{x→0} (1 − cos x)/x = 0.

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Encadré** (p.24) — « Nous traduisons ce fait en disant que : f(x) tend vers +∞ lorsque x tend vers +∞ et on écrit lim_{x→+∞} f(x) = +∞ »

> **Encadré** (p.24) — « De la même manière on peut s'assurer que chacune des fonctions suivantes tend vers +∞ lorsque x tend vers +∞ : x ↦ x , x ↦ x² , x ↦ xⁿ (n ∈ IN*) , x ↦ √x »

> **Commentaires** (p.25, hors encadré) — « On voit que |f(x) − 1| devient plus petit que tout nombre strictement positif fixé à l'avance pourvu que x devient assez grand. On traduit ce fait en disant que : **f(x) tend vers 1 lorsque x tend vers +∞ et on écrit** lim_{x→+∞} f(x) = 1. On établi en suivant la même démarche que : »

> **Encadré** (p.25) — « lim_{x→+∞} a/x = 0 , lim_{x→+∞} a/x² = 0 , lim_{x→+∞} a/xⁿ = 0 (n ∈ IN*) , lim_{x→+∞} a/√x = 0 , (a ∈ ℝ) »

> **Autres situations** (p.25–26, hors encadré) — « • lim_{x→+∞} f(x) = −∞ signifie que lim_{x→+∞} (−f(x)) = +∞ • On suppose que le domaine de définition de f contient un intervalle de type ]−∞, a[. Lorsque f(x) dépasse tout nombre strictement positif fixé à l'avance pourvu que le réel négatif x devient assez grand en valeur absolue, on traduit cette situation en disant que: f(x) tend vers +∞ lorsque x tend vers −∞ et on écrit : lim_{x→−∞} f(x) = +∞. lim_{x→−∞} f(x) = −∞ signifie que lim_{x→−∞} (−f(x)) = +∞. lim_{x→−∞} x² = +∞ , lim_{x→−∞} x²ⁿ = +∞ (n ∈ IN*). lim_{x→−∞} xⁿ = −∞ (n est impair) »

> **Commentaires** (p.26, hors encadré) — « Soit a [sic : ℓ] un réel. Lorsque |f(x) − ℓ| devient plus petit que tout réel strictement positif fixé à l'avance pourvu que le réel négatif x devient assez grand en valeur absolue, on traduit cette situation en disant que : f(x) tend vers ℓ lorsque x tend vers −∞ et on écrit lim_{x→−∞} f(x) = ℓ »

> **Encadré** (p.26) — « Chacune des fonctions suivantes tend vers 0 lorsque x tend vers −∞ : x ↦ a/x , x ↦ a/xⁿ (n ∈ IN*), a ∈ ℝ »

> **Généralement** (p.27, hors encadré) — « • lim_{x→+∞} f(x) = ℓ équivaut à lim_{x→+∞} (f(x) − ℓ) = 0. • lim_{x→−∞} f(x) = ℓ équivaut à lim_{x→−∞} (f(x) − ℓ) = 0. • Soit f la fonction constante définie par : f(x) = k. on a : lim_{x→−∞} f(x) = lim_{x→+∞} f(x) = k »

> **Règles de calcul** (p.27) — « On admet les théorèmes suivants donnant la limite de f(x) + g(x) , f(x).g(x) et f(x)/g(x) en connaissant les limites de f(x) et de g(x) lorsque x tend vers +∞ ou vers −∞. Les résultats sont consignés dans un tableau où le symbole ? désigne "une forme indéterminée" c'est-à-dire un cas où la limite ne peut pas être déduite directement, dans ce cas une étude spéciale doit être faite pour lever l'indétermination. On introduira certains de ces cas en exercices. »
>
> | lim f(x) | ℓ | +∞ | −∞ | +∞ | ℓ ≠ 0 | ℓ ≠ 0 |
> |---|---|---|---|---|---|---|
> | lim g(x) | ℓ' | +∞ | −∞ | −∞ | +∞ | −∞ |
> | lim (f(x)+g(x)) | ℓ + ℓ' | +∞ | −∞ | ? | +∞ | −∞ |
> | lim (f(x).g(x)) | ℓ.ℓ' | +∞ | +∞ | −∞ | ±∞ (signe de ℓ) | ±∞ (signe de ℓ) [sic : signe **contraire** de ℓ, puisque g → −∞] |
> | lim f(x)/g(x) | ℓ/ℓ' (ℓ' ≠ 0) | ? | ? | ? | 0 | 0 |
>
> (Précision du lecteur : la condition ℓ ≠ 0 ne sert que pour le produit — 0.∞ est indéterminée ; somme et quotient restent valables pour ℓ = 0.)

> **Encadré** (p.30) — « On admet les résultats suivants : lim_{x→x₀} (ax + b) = ax₀ + b , lim_{x→x₀} √(ax + b) = √(ax₀ + b) (pour ax₀ + b positif) et lim_{x→0} sin x / x = 1 »

> **Règles en x₀** (p.30) — « On utilise les régles suivantes : » tableau : lim f(x) = ℓ ; lim g(x) = ℓ [sic : ℓ'] ; lim (f(x)+g(x)) = ℓ + ℓ' ; lim (f(x).g(x)) = ℓ.ℓ' ; lim f(x)/g(x) = ℓ/ℓ' (ℓ' ≠ 0).

> **Commentaire — limite à droite, à gauche** (p.30–31, hors encadré) — « • Pour traduire le fait que f(x) prend des valeurs aussi proches que l'on veut de 2 pourvu que x s'approche suffisamment de 1, en étant supérieur à 1 on dit que : 2 est la **limite à droite** de f en 1 et on écrit lim_{x→1, x>1} f(x) = 2 ou lim_{x→1⁺} f(x) = 2 • le fait que f(x) prend des valeurs aussi proches que l'on veut de 1/2 pourvu que x s'approche suffisamment de 1, en étant inférieur à 1 on dit que : 2 [sic : 1/2] est la **limite à gauche** de f en 1 et on écrit lim_{x→1, x<1} f(x) = 1/2 ou lim_{x→1⁻} f(x) = 1/2 »

> **Théorème** (p.31, admis) — « f admet une limite en x₀ égale à ℓ si et seulement si f admet une limite à droite et une limite à gauche en x₀ égale à ℓ. Ainsi : lim_{x→x₀} f(x) = ℓ équivaut à lim_{x→x₀⁺} f(x) = lim_{x→x₀⁻} f(x) = ℓ »

> **Encadrés** (p.33) — « On a donc : lim_{x→0⁺} 1/x = +∞ et lim_{x→0⁻} 1/x = −∞ » / « On établi de même que : lim_{x→0} 1/x² = +∞ et lim_{x→0⁺} 1/√x = +∞ »

> **Tableau** (p.33) — « Plus généralement on admet les résultats suivants : »
>
> | lim f(x) | ℓ > 0 | ℓ > 0 | ℓ < 0 | ℓ < 0 | 0 |
> |---|---|---|---|---|---|
> | lim g(x) | 0 (g(x) > 0) | 0 (g(x) < 0) | 0 (g(x) > 0) | 0 (g(x) < 0) | 0 |
> | lim f(x)/g(x) | +∞ | −∞ | −∞ | +∞ | ? |
>
> « Remarques : Dans le tableau précedent : • lim f(x) désigne lim_{x→x₀} f(x), lim_{x→x₀⁺} f(x), lim_{x→x₀⁻} f(x), lim_{x→+∞} f(x) ou lim_{x→−∞} f(x) • lim_{x→x₀} g(x) = 0 avec g(x) > 0 peut être notée lim_{x→x₀} g(x) = 0⁺ • lim_{x→x₀} g(x) = 0 avec g(x) < 0 peut être notée lim_{x→x₀} g(x) = 0⁻ »

> **Point méthode** (p.34) — « Dans le cas où lim_{x→x₀} f(x) = ℓ avec ℓ ≠ 0 et lim_{x→x₀} g(x) = 0 pour calculer lim_{x→x₀} f(x)/g(x) il est souvent utile d'établir le tableau de signe de g(x). »

> **Encadré** (p.34) — « Dans les règles de calcul des limites, on a rencontré quatre formes indéterminées qu'on a notées symboliquement par : ∞ − ∞ , 0 . ∞ , ∞/∞ , 0/0 »

> **Point méthode** (p.34) — « Pour déterminer la limite d'une fonction polynôme de degré n en +∞ ou en −∞, on met xⁿ en facteur »

> **Point méthode** (p.36) — « Si lim_{x→2} [sic : x→x₀] f(x) présente une forme indéterminée 0/0, une simplification par (x − x₀) permet dans certains cas de lever l'indétermination »

> **Retenons** (p.36) — « lim_{x→0} (1 − cos x)/x² = 1/2 et lim_{x→0} (1 − cos x)/x = 0 »

### Exemples et exercices résolus (calculs refaits, exacts)

- **Exercice n° 1** (p.27–28) : déterminer lim_{x→+∞} (x³ + x + 4) et lim_{x→−∞} (x³ + x + 4). Solution : lim_{x→+∞} x³ = +∞ et lim_{x→+∞} (x + 4) = +∞ alors lim_{x→+∞} (x³ + x + 4) = +∞ ; lim_{x→−∞} x³ = −∞ et lim_{x→−∞} (x + 4) = −∞ alors lim_{x→−∞} (x³ + x + 4) = −∞.
- **Exercice n° 2** (p.28) : f définie sur ℝ par f(x) = x³ − x + 4 ; limites en +∞ et −∞. Solution : lim_{x→+∞} x³ = +∞ et lim_{x→+∞} (−x + 4) = −∞ : forme indéterminée +∞ − ∞. « Pour lever l'indétermination, on met x³ en facteur » : f(x) = x³[1 − 1/x² + 4/x³] ; lim 1/x² = 0 et lim 4/x³ = 0, d'où lim_{x→+∞} [1 − 1/x² + 4/x³] = 1 ; d'autre part lim_{x→+∞} x³ = +∞, alors lim_{x→+∞} f(x) = +∞. « On démontre de même que lim_{x→−∞} f(x) = −∞ ».
- **Exercice n° 3** (p.28) : f définie sur ℝ par f : x ↦ (2x² − 3x + 4)/(−3x² + x − 2). 1) Calculer lim_{x→+∞} (2x² − 3x + 4) et lim_{x→+∞} (−3x² + x − 2) ; 2) limite de f(x) en +∞. Solution : 1) forme indéterminée ; 2x² − 3x + 4 = x²(2 − 3/x + 4/x²), lim x² = +∞ et lim (2 − 3/x + 4/x²) = 2 ⇒ lim_{x→+∞} (2x² − 3x + 4) = +∞ ; « On établi de même que lim_{x→+∞} (−3x² + x − 2) = −∞ ». 2) Forme indéterminée ∞/∞ : f(x) = x²(2 − 3/x + 4/x²) / [x²(−3 + 1/x − 2/x²)] = (2 − 3/x + 4/x²)/(−3 + 1/x − 2/x²), d'où lim_{x→+∞} f(x) = −2/3. (complément du lecteur : le discriminant de −3x² + x − 2 vaut −23, f est bien définie sur ℝ.)
- **Exercice résolu** (p.31) : f définie sur ℝ* par f(x) = (x² − 2|x|)/x ; limite à droite et limite à gauche en 0. Solution : pour x > 0, f(x) = (x² − 2x)/x = x − 2, alors lim_{x→0⁺} f(x) = lim_{x→0⁺} (x − 2) = −2 ; pour x < 0, f(x) = (x² + 2x)/x = x + 2, alors lim_{x→0⁻} f(x) = 2. Commentaire : « On voit dans cet exercice que lim_{x→0⁺} f(x) ≠ lim_{x→0⁻} f(x). Cette fonction admet une limite à droite en 0 et une limite à gauche en 0, **mais n'admet pas de limite en 0.** »
- **Exercice résolu** (p.33) : f : x ↦ (2x − 5)/(x − 2). 1) Domaine de définition ; 2) lim_{x→2⁺} f(x), lim_{x→2⁻} f(x). Solution : 1) Df = ℝ \ {2} = ]−∞, 2[ ∪ ]2, +∞[ ; 2) lim_{x→2⁺} (2x − 5) = −1, lim_{x→2⁺} (x − 2) = 0⁺ (pour x > 2, x − 2 > 0) alors lim_{x→2⁺} f(x) = −∞ ; lim_{x→2⁻} (2x − 5) = −1, lim_{x→2⁻} (x − 2) = 0⁻ (pour x < 2, x − 2 < 0) alors lim_{x→2⁻} f(x) = +∞.

### Activités calculatrice / logiciel

Pas de rubrique dédiée ; la calculatrice sert à remplir les tableaux de valeurs des activités 1, 2, 7 (radians) et 23.

### Résumé du chapitre (p.37, VERBATIM)

> • « Soit n ∈ IN*, lim_{x→+∞} xⁿ = +∞, lim_{x→−∞} xⁿ = +∞ si n est pair non nul ; −∞ si n est impair • lim_{x→+∞} √x = +∞ »

> • « a ∈ IR, n ∈ IN*, lim_{x→+∞} a/xⁿ = 0 , lim_{x→−∞} a/xⁿ = 0 , lim_{x→+∞} a/√x = 0 »

> • « x₀ ∈ IR, lim_{x→x₀} (ax + b) = ax₀ + b, lim_{x→x₀} √(ax + b) = √(ax₀ + b) , ax₀ + b > 0 • lim_{x→0} sin x / x = 1 (x exprimé en radian) • lim_{x→0⁺} 1/x = +∞ , lim_{x→0⁻} 1/x = −∞, lim_{x→0⁺} 1/√x = +∞ »

> • « On a quatre formes indéterminées : ∞ − ∞ , ∞/∞ , 0 . ∞ , 0/0 »

### Exercices et problèmes (p.38–39) — 17 exercices

Consigne commune 01–10 : « Dans chacun des exercices de 1 à 10 préciser le domaine de définition de f et déterminer la limite de f en +∞ et en −∞ ».

- **Ex. 01** : f : x ↦ −3x + 2. **Ex. 02** : x ↦ 2x² + x − 2. **Ex. 03** : x ↦ −x² + 2x + 3. **Ex. 04** : x ↦ 3x⁴ − 2x³ + x + 1. **Ex. 05** : x ↦ −x³ + 3x² − x + 2. (p.38)
- **Ex. 06** : x ↦ (4x − 5)/(2x − 3). **Ex. 07** : x ↦ (2x² + x − 3)/(2x − 3). **Ex. 08** : x ↦ (x − 1)(2/(x − 1) − 1/(x − 1)²). **Ex. 09** : x ↦ (x² − 4)/(−2x² + x − 1). **Ex. 10** : x ↦ (3x + 1)/(x² + 1). (p.38)
- **Ex. 11** (p.38) : f : x ↦ √(2x + 1) − √(x − 1). a) Domaine de définition D ; b) montrer que pour x ∈ D, f(x) = √x(√(2 + 1/x) − √(1 − 1/x)) ; c) en déduire lim_{x→+∞} f(x).
- **Ex. 12** (p.38) : f : x ↦ √(x + 1) − √(x − 2). a) Domaine de définition D ; b) déterminer lim_{x→+∞} f(x).
- **Ex. 13** (p.38) : f : x ↦ (x + 1)/(3x² − 2x − 5). a) Domaine de définition D (sous forme d'une réunion d'intervalles) ; b) montrer que pour x ∈ D, f(x) = 1/(3x − 5) ; c) déterminer la limite de f en +∞, −∞, 1, (5/3)⁺ et en (5/3)⁻. (Précision du lecteur : « 1 » est bien imprimé et l'exercice se tient ainsi ; la valeur exclue du domaine est toutefois −1, peut-être visée.)
- **Ex. 14** (p.38) : f définie sur ℝ* par f(x) = (x² − 1)/x. Limites en +∞, −∞, 2, 0⁺ et 0⁻.
- **Ex. 15** (p.38) : f définie sur ℝ \ {3} par f(x) = (x² − 9)/|x − 3|. Limites en +∞, −∞, 3⁺ et 3⁻.
- **Ex. 16** (p.38) : f : x ↦ (x² + 3x − 2)/(x² − 1). a) Domaine de définition D ; b) montrer qu'il existe deux réels a et b que l'on déterminera tels que pour tout x de D, f(x) = 1 + a/(x − 1) + b/(x + 1) ; c) limites de f en +∞, −∞, 1⁺, 1⁻, −1⁺ et −1⁻.
- **Ex. 17** (p.39) : dans un circuit électrique, deux résistances R₁ et R₂ en parallèle équivalent à une résistance R : 1/R = 1/R₁ + 1/R₂. R₁ constante, R₂ = x variable (x ∈ ℝ₊*). a) Montrer que R = R₁x/(R₁ + x) ; b) calculer lim_{x→+∞} R ; interpréter le résultat obtenu. Figure : deux branches en parallèle portant les rectangles R₁ (haut) et R₂ (bas).

### Math et culture (p.40)

Zénon d'Élée (−490 ; −425) et les paradoxes de l'infini : Achille parcourt 1 km par moitiés successives, 1/2 + 1/4 + 1/8 + 1/16 + … se rapproche de 1, somme infinie de résultat fini.
Aristote (−384 ; −322) réfute ces paradoxes en opposant l'infini en acte à l'infini potentiel.

### Vocabulaire et notations du manuel

- « f(x) tend vers … lorsque x tend vers … » ; limite en +∞, en −∞, en x₀ ; limite à droite, limite à gauche ; limite finie / infinie ; forme indéterminée, notée **?** dans les tableaux ; « lever l'indétermination ».
- lim_{x→+∞} f(x), lim_{x→x₀} f(x) ; à droite : lim_{x→x₀⁺} ou lim_{x→x₀, x>x₀} (sur deux lignes) ; à gauche : lim_{x→x₀⁻} ou lim_{x→x₀, x<x₀} ; limites réelles ℓ et ℓ' ; 0⁺ et 0⁻ comme **valeurs** de limite.
- Ensembles : IN*, ℝ*, ℝ − {1} ou ℝ \ {2} ; x exprimé en radian (rd).
- Le mot « asymptote » n'apparaît pas dans ce chapitre.

### Bornes de scope

- ✅ INCLUS : approche intuitive (tableaux de valeurs, graphiques, « pourvu que ») ; limites de référence (xⁿ, √x, a/xⁿ, a/√x, 1/x, 1/x², 1/√x, sin x/x, (1 − cos x)/x, (1 − cos x)/x²) ; opérations (admises) ; formes indéterminées levées par factorisation du terme de plus haut degré, simplification par (x − x₀), quantité conjuguée (act. 22 b, ex. 12 — méthode non énoncée) ; limites à droite et à gauche ; fonctions définies par morceaux et valeurs absolues.
- ⛔ EXCLU : définition rigoureuse (ε, δ) ; asymptotes et branches infinies (non traitées dans ce chapitre) ; théorèmes de comparaison et d'encadrement ; limite d'une fonction composée ; « limite d'un polynôme = celle de son monôme de plus haut degré » n'est **pas** énoncé comme théorème (seul le point méthode de factorisation l'est) ; démonstration de lim sin x/x (admise).

### Sondage et incertitudes

- Pages 23 à 40 toutes lues sur image.
- Erreurs `[sic]` : p.23 (nom de Pierre Reverdy) ; p.26 (« Soit a un réel » pour ℓ) ; p.27 tableau (signe du produit quand g → −∞) ; p.30 tableau (lim g = ℓ au lieu de ℓ') ; p.31 (« 2 est la limite à gauche » au lieu de 1/2) ; p.35 act. 18 d (+∞ au lieu de −∞) ; p.35 act. 20 c (+∞ au lieu de 1) ; p.36 act. 21 (x ≠ 5 au lieu de x ≠ −5) ; p.36 point méthode (x → 2 au lieu de x → x₀).
- Imprécisions : ex. 13 c (limite en 1, peut-être −1) ; act. 21 (lettre b absente) ; act. 7 (tableau dissymétrique : −0,01 à gauche, 0,1 à droite).
- `[?]` : aucun.

## 2.3 Chapitre 3 — Continuité (manuel 222351, p.41–53)

1ʳᵉ partie, chapitre 3. Plan imprimé (p.41) : « Introduction ; Continuité en un point ; Continuité à gauche, continuité à droite ; Continuité sur un intervalle ». Constaté : Introduction (p.41–42), Cours (p.43–50), Résumé (p.51), Exercices et Problèmes (p.52–53). Pas de page « Math et culture ».

### Introduction / activités préliminaires (p.41–42)

Épigraphe : « La vie n'est bonne qu'à étudier et à enseigner les mathématiques. », attribuée par le manuel à Blaise PASCAL (1623–1662) [attribution douteuse : le mot est d'ordinaire prêté à Siméon Denis Poisson — complément du lecteur, non vérifié ; à ne pas reprendre]. Encadré illustré (sinusoïde, axe v(t)) : « Le courant continu est bien sûr "continu" mais le courant alternatif est aussi "continu" ».

- **Activité 1** (p.41) : f définie sur [0, 2[ par f(x) = x − E[x], où E est la fonction partie entière. a) Montrer que f(x) = x si x ∈ [0, 1[ et f(x) = x − 1 si x ∈ [1, 2[. b) Déterminer lim_{x→1⁻} f(x) et lim_{x→1⁺} f(x). f admet-elle une limite en 1 ? c) Tracer la courbe (C) de f dans un repère (O, i⃗, j⃗). d) La courbe (C) présente-t-elle une « rupture » ou une discontinuité ?
  - (complément du lecteur) 1 à gauche, 0 à droite ; pas de limite en 1 ; rupture en x = 1 (deux segments parallèles : de (0, 0) à (1, 1) exclu, puis de (1, 0) inclus à (2, 1) exclu).
- **Activité 2** (p.42) : à tout réel m on associe f_m définie sur ℝ par f_m(x) = x² + m pour x ≤ 1 ; f_m(x) = 3x − m pour x > 1. 1) a) Calculer, en fonction de m, lim_{x→1⁻} f_m(x) et lim_{x→1⁺} f_m(x). b) Montrer qu'il existe une valeur m₀ de m pour laquelle f_{m₀} possède une limite en 1. Comparer cette limite à f_{m₀}(1). 2) a) Tracer les courbes C₁ et C₂ respectivement de f₁ et de f₋₁ dans deux repères différents. b) • La courbe C₁ présente-t-elle une « rupture » ou « discontinuité » ? • La même question pour C₂.
  - (complément du lecteur) 1 + m et 3 − m ; m₀ = 1, limite 2 = f₁(1) ; C₁ sans rupture ; C₂ : rupture en 1 (0 à gauche, 4 à droite).

### Cours — activités (p.43–50)

**CONTINUITÉ D'UNE FONCTION EN UN POINT** (p.43–44)

- **Activité 3** (p.43) : (C) est la courbe de f définie sur ℝ par f(x) = x|x| + 1. 1) a) À l'aide de (C), quelle conjecture peut-on faire concernant lim_{x→0} f(x) ? b) Comparer cette limite à f(0). 2) Démontrer que f admet une limite en 0 et que cette limite est égale à f(0).
  - Figure : courbe croissante sans rupture par (−1, 0), (0, 1) à tangente horizontale, (1, 2) : f(x) = 1 − x² pour x ≤ 0, 1 + x² pour x ≥ 0. (complément du lecteur : limite 1 = f(0).)
- **Activité 4** (p.44) : f définie sur ℝ par f(x) = (x³ − 1)/(x − 1) pour x ≠ 1 ; f(1) = 3. Montrer que f est continue en 1. (complément du lecteur : f(x) = x² + x + 1 pour x ≠ 1, limite 3.)
- **Activité 5** (p.44) : vrai ou faux, en justifiant : • f admet une limite en x₀ alors f est continue en x₀ • f n'est pas continue en x₀ alors f n'admet pas une limite en x₀ • lim_{x→x₀⁺} f(x) = lim_{x→x₀⁻} f(x) alors f est continue en x₀ • f est continue en x₀ alors f admet une limite en x₀.
  - (complément du lecteur) faux ; faux ; faux (il faut en plus que la limite commune soit f(x₀)) ; vrai.
- **Activité 6** (p.44) : f définie sur ℝ par f(x) = (x² + 3x)/x si x ≠ 0 ; f(0) = a, a ∈ ℝ. Montrer qu'il existe une valeur de a pour laquelle f est continue en 0. (complément du lecteur : a = 3.)

**CONTINUITÉ À DROITE, CONTINUITÉ À GAUCHE** (p.44–46)

- **Activité 7** (p.44) : f définie sur ℝ par sa représentation graphique (C). a) f est-elle continue en 2 ? b) Comparer lim_{x→2⁺} f(x) et f(2). c) Comparer lim_{x→2⁻} f(x) et f(2).
  - Figure : à gauche de 2, arc de parabole décroissant par (−2, 9), (0, 3), aboutissant à (2, 1) ; à droite, demi-droite d'origine le point plein (2, 2) passant par (6, 4) et (10, 6) (lu sur la figure ; compatible avec (1/2)(x − 2)² + 1 et x/2 + 1, non dit par le manuel).
  - (complément du lecteur) a) non ; b) les deux valent 2 ; c) 1 ≠ 2 : f est continue à droite, non à gauche, en 2.
- **Activité 8** (p.45) : mêmes questions pour la fonction g dont la représentation graphique est donnée.
  - Figure : même arc de parabole par (0, 3) jusqu'au point plein (2, 1), puis demi-droite partant de (2, 1) par (6, 3) et (10, 5) (lu sur la figure). (complément du lecteur : g est continue en 2, les deux limites valent g(2) = 1.)
- **Activité 9** (p.45) : f : x ↦ √(2 − x). a) Déterminer D_f. b) Calculer lim_{x→2⁻} f(x). c) Comparer la valeur trouvée avec f(2). (complément du lecteur : D_f = ]−∞, 2] ; 0 = f(2).)
- **Activité 10** (p.45) : f définie sur ℝ par f(x) = −2x/|x| si x ≠ 0 ; f(0) = 2. a) Étudier la continuité à droite de f en 0. b) Étudier la continuité à gauche de f en 0. c) f est-elle continue en 0 ?
  - (complément du lecteur) limite à droite −2 ≠ 2 : non continue à droite ; limite à gauche 2 = f(0) : continue à gauche ; donc non continue en 0.
- **Activité 11** (p.46) : f définie dans un intervalle ouvert I contenant x₀ ; démontrer la propriété « f est continue en x₀, si et seulement si, f est continue à droite en x₀ et à gauche en x₀ ».
- **Activité 12** (p.46) : f : x ↦ −3x|x| + 2. a) Étudier la continuité de f à droite et à gauche en 0. b) Que peut-on conclure ? (complément du lecteur : les deux limites valent 2 = f(0), f est continue en 0.)

**CONTINUITÉ SUR UN INTERVALLE** (p.46–50)

- **Activité 13** (p.46) : f : x ↦ 1/√(−x² − x + 2). a) Montrer que f est définie sur l'intervalle I = ]−2, 1[. b) Soit x₀ ∈ ]−2, 1[, calculer lim_{x→x₀} f(x). c) En déduire que f est continue en x₀. (complément du lecteur : −x² − x + 2 = (1 − x)(x + 2) ; limite 1/√(−x₀² − x₀ + 2).)
- **Activité 14** (p.46) : g : x ↦ √(−x² − x + 2). a) Montrer que g est définie sur l'intervalle fini [−2, 1]. b) Montrer que g est continue sur ]−2, 1[. c) Montrer que g est continue à droite en −2. d) Montrer que g est continue à gauche en 1.
- **Activité 15** (p.47) : donner la définition d'une fonction continue sur l'intervalle I : a) I = ]a, b] ; b) I = [a, b[ ; c) I = ]−∞, a] ; d) I = [a, +∞[ ; e) I = ℝ.
  - (complément du lecteur) a) continue sur ]a, b[ et à gauche en b ; b) continue sur ]a, b[ et à droite en a ; c) continue sur ]−∞, a[ et à gauche en a ; d) continue sur ]a, +∞[ et à droite en a ; e) continue en tout réel.
- **Activité 16** (p.47) : démontrer les propriétés : • La fonction x ↦ ax + b est continue sur ℝ. • La fonction x ↦ √(ax + b) est continue sur son domaine de définition.
- **Activité 17** (p.47) : domaine de continuité de f : x ↦ −2x² + 3x − 5 ; g : x ↦ (3x − 1)/(x + 3) ; h : x ↦ √(x − 2). (complément du lecteur : ℝ ; ℝ \ {−3} ; [2, +∞[, avec continuité à droite en 2 — voir « Sondage et incertitudes ».)
- **Activité 18** (p.47) : démontrer, en utilisant les opérations sur les limites, le théorème de la p.48.
- **Activité 19** (p.48) : domaine de continuité de f : x ↦ (x² − 3x + 6)/(x² − 2x − 3) ; g : x ↦ 1/(x − 1) + √(x² − 4) ; h : x ↦ x + 3 + (x − 2)/|x² − 3x − 4|. (complément du lecteur : ℝ \ {−1, 3} ; ]−∞, −2] ∪ [2, +∞[ (1 n'y est pas) ; ℝ \ {−1, 4}.)
- **Activité 20** (p.48) : démontrer : • Toute fonction polynôme : x ↦ aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀ est continue sur ℝ. • Toute fonction rationnelle : x ↦ P(x)/Q(x) où P(x) et Q(x) sont deux polynômes, est continue sur son domaine de définition.
- **Activité 21** (p.48) : f : x ↦ x − 1 + (x + 3)/(x² + x − 2). a) Déterminer le domaine de continuité de f. b) En déduire lim_{x→√2} f(x). (complément du lecteur : ℝ \ {−2, 1} ; f(√2) = √2 − 1 + (√2 + 3)/√2 = 5√2/2.)
- **Exercice 1** (p.50, sans solution imprimée) : f définie sur ℝ par f(x) = (x² − 1)/(x³ + 1) [condition « si x ≠ −1 » non imprimée] ; f(−1) = a. Déterminer le réel a pour que f soit continue sur ℝ. (complément du lecteur : f(x) = (x − 1)/(x² − x + 1) pour x ≠ −1, a = −2/3.)
- **Exercice 2** (p.50, sans solution imprimée) : domaine de continuité de f définie sur ℝ par f(x) = x − 1 si x ≥ 1 ; f(x) = x si 0 ≤ x < 1 ; f(x) = √(−x) si x < 0. (complément du lecteur : continue en 0 (valeur 0) ; en 1, limite à gauche 1 ≠ f(1) = 0 ; domaine ℝ \ {1}.)

### Cours — définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Définition** (p.43) — « Soit f une fonction définie sur un intervalle ouvert I de ℝ et x₀ ∈ I. On dit que f est continue en x₀ si et seulement si, f admet une limite en x₀ égale à f(x₀). »

> **Définition** (p.45) — « • Soit f une fonction définie sur un intervalle I = [x₀, x₀ + h[, (h > 0). On dit que f est continue à droite en x₀, si et seulement si, f admet une limite à droite en x₀ et cette limite est égale à f(x₀). • Soit f une fonction définie sur un intervalle I = ]x₀ − h, x₀], (h > 0). On dit que f est continue à gauche en x₀, si et seulement si, f admet une limite à gauche en x₀ et cette limite est égale à f(x₀). »

> **Propriété** (p.46, activité 11, hors encadré, en gras) — « f est continue en x₀, si et seulement si, f est continue à droite en x₀ et à gauche en x₀. »

> **Définition** (p.46) — « Soit f une fonction définie sur un intervalle ouvert I. On dit que f est continue sur I si est [sic : et] seulement si, f est continue en tout point x₀ de I. »

> **Définition** (p.47) — « Soit f une fonction définie sur un intervalle fermé [a, b] ; (a < b). On dit que f est continue sur [a, b] si et seulement si, f est continue sur l'intervalle ouvert ]a, b[, continue à droite en a et continue à gauche en b. »

> **Propriétés** (p.47, activité 16, hors encadré) — « • La fonction x ↦ ax + b est continue sur ℝ. • La fonction x ↦ √(ax + b) est continue sur son domaine de définition »

> **Remarque** (p.47, hors encadré) — « L'ensemble des réels en lesquels une fonction f est continue est appelé domaine de continuité de f et noté D_c. »

> **Théorème** (p.48) — « Soit f et g deux fonctions définies sur un intervalle ouvert I de ℝ et **continues** en x₀ ∈ I. alors on a : • Les fonctions f + g , f × g , |f| sont continues en x₀. • Si g(x₀) ≠ 0, f/g est continue en x₀. • Si f(x) ≥ 0 pour tout x ∈ I, √f est continue en x₀. »

> **Propriétés** (p.48, activité 20, hors encadré) — « • Toute fonction polynôme : x ↦ aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀ est continue sur ℝ. • Toute fonction rationnelle : x ↦ P(x)/Q(x) où P(x) et Q(x) sont deux polynômes, est continue sur son domaine de définition. »

> **Point méthode** (p.48) — « Lorsqu'on sait qu'une fonction f est continue en x₀ (autrement dit: x₀ appartient au domaine de continuité de f) pour déterminer la limite de f en x₀ on remplace x par x₀ dans l'expression de f(x). »

### Exemples et exercices résolus (calculs refaits, exacts)

- **Exercice résolu** (p.49) : f définie sur ℝ par f(x) = (x² + x + 2)/(−2x + 1) si x ≤ 0 ; f(x) = x/(√(x + 1) − 1) si x > 0. Déterminer le domaine de continuité de f.
  - Solution imprimée : • Si x ≤ 0, f est une fonction rationnelle ; −2x + 1 ne s'annule pas sur ]−∞, 0], donc f est continue sur l'intervalle fermé ]−∞, 0]. • Si x > 0 : x ↦ x est continue sur [ℝ — symbole absent à l'impression] ; √(x + 1) − 1 est continue et ne s'annule pas sur ]0, +∞[ ; f, quotient de deux fonctions continues sur ]0, +∞[ avec un dénominateur qui ne s'annule pas, est continue sur ]0, +∞[. • Continuité à droite en 0 : lim_{x→0⁺} f(x) = lim_{x→0⁺} x/(√(x + 1) − 1) = lim_{x→0⁺} x(√(x + 1) + 1)/(x + 1 − 1) = lim_{x→0⁺} (√(x + 1) + 1) = 2 ; 0 ∈ ]−∞, 0] donc f(0) = (0² + 0 + 2)/(−2×0 + 1) = 2. Ainsi lim_{x→0⁺} f(x) = f(0) et f est continue à droite en 0. **Conclusion : le domaine de continuité de f est ℝ.**

### Activités calculatrice / logiciel

Aucune.

### Résumé du chapitre (p.51, VERBATIM)

> « f est continue en x₀ ⇔ lim_{x→x₀} f(x) = f(x₀) »

> « f est continue à droite en x₀ ⇔ lim_{x→x₀⁺} f(x) = f(x₀) »

> « f est continue à gauche en x₀ ⇔ lim_{x→x₀⁻} f(x) = f(x₀) »

> « Si les fonctions f et g sont continues en x₀ alors les fonctions f + g, f × g, |f| sont continues en x₀, si de plus g(x₀) ≠ 0, f/g est continue en x₀ »

> « Soit f une fonction définie sur un intervalle ouvert I de IR, et soit x₀ ∈ I. Si f est continue en x₀ et pour tout x ∈ I, f(x) ≥ 0 alors la fonction √f est continue en x₀ »

> « • Toute fonction polynôme est continue sur ℝ. • Toute fonction rationnelle est continue sur son domaine de définition »

### Exercices et problèmes (p.52–53) — 18 exercices

- **Ex. 01** (p.52) : vrai ou faux en examinant la représentation graphique de f : a) f est continue sur [a, b] ; b) f est continue sur [a, b] ; c) f est continue sur ]a, b[ ; d) f est continue sur ]a, b].
  - Figures (lu sur les figures) : a) a = 1, b = 7 : arc de (1, 5) par le sommet (2, 6) jusqu'à (4, 2), puis segment de (4, 2) à (7, 5), sans saut. b) a = 1, b = 7 : arc de (1, −1) par le minimum (2, −2) jusqu'à (4, 2), saut, puis segment de (4, 3) à (7, 5). c) a = 1, b = 4 : courbe en U, tendant vers +∞ près des verticales pointillées x = 1 et x = 4, fond plat vers y ≈ −0,8. d) a = 1, b = 4 : de (1 ; ≈ 1,9) descend jusqu'à l'axe vers x ≈ 2,3, remonte à (4, 2), sans saut.
- Consigne 02–06 : « Dans les exercices de 2 à 6 justifier la continuité de f en x₀. » **Ex. 02** : f(x) = −3x² + 4x + 2, x₀ = −2. **Ex. 03** : f(x) = (x − 1)/(x + 4), x₀ = 1/2. **Ex. 04** : f(x) = |−x² − x + 6|, x₀ = 2. **Ex. 05** : f(x) = √(x² − 4), x₀ = √5. **Ex. 06** : f(x) = x² − 3 si x ≤ 1 ; −4/(x + 1) si x > 1 ; x₀ = 1. (p.52)
- Consigne 07–12 : « Dans les exercices de 7 à 12, préciser le domaine de continuité de f. » **Ex. 07** : f(x) = (x³ + 2x² − x + 1)/(2x² − x − 1). **Ex. 08** : f(x) = √(x² − 3x + 2). **Ex. 09** : f(x) = √(x² + 1). **Ex. 10** : f(x) = √|1 − x²|. **Ex. 11** : f(x) = (x + 3)/(|x − 4| − 3x). **Ex. 12** : f(x) = 2x + 1 si x ≥ 1 ; 4x − 1 si 0 ≤ x < 1 ; (x + 1)/(x − 2) si x < 0. (p.52)
- **Ex. 13** (p.52) : f : [0, 1] → ℝ, x ↦ E(2x). Étudier la continuité de f en 1/2.
- **Ex. 14** (p.53) : f : [1, 4[ → ℝ, x ↦ x^{E(x)} − xE(x). a) Déterminer f(x) dans chacun des intervalles [1, 2[, [2, 3[ et [3, 4[. b) Déterminer le domaine de continuité de f.
- **Ex. 15** (p.53) : f : ℝ* → ℝ, x ↦ E(x)/x. a) Étudier la continuité de f en n (n ∈ ℤ*). b) En déduire le domaine de continuité de f.
- **Ex. 16** (p.53) : f(x) = (x² − 2|x|)/x si x ≠ 0 ; f(0) = a (a ∈ ℝ). a) Étudier la continuité de f en a [sic probable : « en 0 », seul point où la question dépend de a] ; b) déterminer le domaine de continuité de f.
- **Ex. 17** (p.53) : f(x) = (x² − 4x + 3)/(x² − 9) si x ∈ ℝ − {−3, 3} ; f(3) = a, a ∈ ℝ ; f(−3) = b, b ∈ ℝ. a) Existe-t-il une valeur de a pour laquelle f est continue en 3 ? b) Existe-t-il une valeur de b pour laquelle f est continue en −3 ?
- **Ex. 18 — Thème d'étude : Équation f(x) = 0** (p.53) : la représentation graphique est celle d'une fonction f définie sur un intervalle fermé [a, b] ; (a < b) vérifiant : • f est continue sur [a, b] • f(a) et f(b) sont de signes contraires. 1) Expliquer pourquoi l'équation f(x) = 0 admet au moins une solution dans ]a, b[. 2) En est-il ainsi si f n'est pas continue sur [a, b] ? Illustrer votre réponse par un graphique.
  - Figure : a ≈ 2,5 et b = 7 ; courbe partant de (a, ≈ −1), coupant l'axe vers 2,9, maximum d'environ 3 vers x = 3,9, coupant l'axe vers 5, minimum d'environ −1 vers 5,5, coupant l'axe vers 6, terminant à (7, ≈ 3) : trois solutions (lu sur la figure).

### Math et culture

Pas de page « Math et culture » dans ce chapitre.

### Vocabulaire et notations du manuel

- Continue en x₀, continue à droite / à gauche en x₀, continue sur un intervalle (ouvert, fermé), « rupture » ou discontinuité, domaine de continuité D_c, fonction polynôme, fonction rationnelle.
- lim_{x→x₀⁺}, lim_{x→x₀⁻} ; partie entière E(x), ou E[x] dans l'activité 1 ; f_m fonction dépendant d'un paramètre ; ⇔ dans le résumé ; fonctions f + g, f × g, |f|, f/g, √f ; fonctions par morceaux à accolade (« si » ou « pour »).

### Bornes de scope

- ✅ INCLUS : continuité en un point, à droite, à gauche ; équivalence entre continuité et continuité des deux côtés ; continuité sur un intervalle ouvert, fermé, semi-ouvert ; opérations (somme, produit, quotient, |f|, √f) ; polynômes, rationnelles, √(ax + b) ; domaine de continuité ; paramètre assurant la continuité ; calcul de limite par continuité ; partie entière (exercices) ; idée graphique « f continue et changeant de signe s'annule » (ex. 18, thème d'étude).
- ⛔ EXCLU : le terme « prolongement par continuité » (la démarche existe avec f(x₀) = a, pas le mot) ; théorème des valeurs intermédiaires énoncé, unicité de la solution, dichotomie ; image d'un intervalle ; continuité d'une composée en général ; continuité de sin et cos (non énoncée) ; dérivabilité.

### Sondage et incertitudes

- Pages 41 à 53 toutes lues sur image ; zoom sur p.52 (quatre figures de l'ex. 01).
- Erreurs `[sic]` : p.46 (« si est seulement si ») ; p.49 (ℝ absent après « continue sur ») ; p.50 ex. 1 (condition x ≠ −1 absente) ; p.53 ex. 16 a (« en a », probablement « en 0 »).
- Doute de convention : D_c est défini comme « l'ensemble des réels en lesquels f est continue » (p.47), et la continuité en un point suppose f définie sur un intervalle ouvert contenant ce point (p.43) ; à la lettre, une borne telle que 2 pour √(x − 2) n'est que point de continuité à droite. Or la propriété de l'activité 16 dit √(ax + b) continue sur tout son domaine de définition : les réponses du lecteur incluent donc les bornes. Même question pour act. 19 (g) et ex. 08.
- Attribution de l'épigraphe à Pascal : douteuse (voir plus haut).
- `[?]` : aucun.
