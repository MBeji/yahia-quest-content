## 2.4 Chapitre 4 — Dérivabilité d'une fonction. Fonctions dérivées (manuel 222351, p.54–78)

1ʳᵉ partie, chapitre 4.

**Page de garde (p.54)** — Titre : « Dérivabilité d'une fonction — Fonctions dérivées ». Épigraphe : « Le fini ne se distingue de l'infini que par l'imperfection » PIERE REVELDY. Pas de « plan du chapitre ». Titres de sections du manuel : Introduction (p.54–55) ; Cours : *Dérivabilité d'une fonction en un point, nombre dérivé* (p.56–60) ; *Dérivabilité sur un intervalle ouvert, fonction dérivée* (p.61–62) ; *Dérivabilité à gauche, dérivabilité à droite en un point* (p.63–64) ; *Dérivabilité sur un intervalle fermé* (p.65) ; *Continuité et dérivabilité* (p.66–67) ; *Opérations sur les fonctions dérivables* (p.67–70) ; *Dérivée seconde* (p.70) ; Résumé (p.71–72) ; Exercices et problèmes (p.73–77) ; Math et culture (p.78). Les activités sont numérotées en continu de 1 à 25. Pas de rubrique QCM ; trois activités « Répondre par vrai ou faux » (14, 17, 20).

### Introduction (p.54–55)

- **Activité 1** (p.54, vitesse instantanée) : « Un parachutiste saute d'un hélicoptère, d'une hauteur de 125 m de la surface de la mer et se laisse tomber en chute libre, retardant l'ouverture de son parachute. » Distance parcourue, en mètres, au bout de t secondes : f(t) = 5.t². Vitesse moyenne entre t₀ et t₀ + h : le quotient [f(t₀ + h) − f(t₀)]/h. « On appelle vitesse instantanée à l'instant t₀ le réel v(t₀) = lim_{h→0} [f(t₀ + h) − f(t₀)]/h ». 1) a- montrer que v(t₀) = 10t₀ ; b- calculer v(2,5), la vitesse instantanée à l'instant t₀ = 2,5. 2) « Malheureusement le parachute refuse de s'ouvrir, quelle est, en km/h, sa vitesse d'impact à la surface de la mer ? » (complément du lecteur : v(2,5) = 25 m/s ; impact à t = 5 s, v(5) = 50 m/s = 180 km/h.)
- **Activité 2** (p.54–55, tangente comme limite de sécantes) : f(x) = 1/(x − 1) sur ]1, +∞[, courbe (C). A et M points de (C) d'abscisses respectives 2 et 2 + h, h réel tel que 2 + h ∈ ]1, +∞[. Le coefficient directeur de (AM) est [f(2 + h) − f(2)]/h. a- calculer ce quotient en fonction de h ; b- montrer que lim_{x→0} [sic : lire h→0] [f(2 + h) − f(2)]/h = −1 ; c- « La droite T passant par A et de coefficient directeur – 1 s'appelle **tangente** à (C) au point A. Déterminer une équation cartésienne de T. » (complément du lecteur : quotient = −1/(1 + h) ; T : y = −x + 3.)
  - *Figure* : repère x de −3 à 10, y de −4 à 5 ; (C) branche d'hyperbole décroissante sur ]1, +∞[, asymptotes x = 1 et y = 0 ; A(2, 1), projetée en pointillés sur les axes ; T en bleu passant par (0, 3), A et (3, 0) ; sécante (AM) en tirets, M vers (3,3 ; 0,4) (lu sur la figure).
- **Activité 3** (p.55, approximation affine) : f(x) = √(x + 3) sur [−3, +∞[. 1) a- montrer que pour h ≠ 0 et h ≥ −4 : [f(1 + h) − f(1)]/h = 1/(2 + √(4 + h)) ; b- en déduire lim_{h→0} [f(1 + h) − f(1)]/h. 2) On pose φ(h) = 1/(2 + √(4 + h)) − 1/4 pour h ∈ [−4, +∞[. a- déterminer lim_{h→0} φ(h) ; b- vérifier que f(1 + h) = 2 + (1/4)h + h.φ(h) ; c- remplir à la calculatrice le tableau de h.φ(h) pour h = −0,1 ; −0,01 ; 0,1 ; 0,01. (complément du lecteur : h.φ(h) = √(4 + h) − 2 − h/4 ≈ −1,58·10⁻⁴ ; −1,56·10⁻⁶ ; −1,54·10⁻⁴ ; −1,56·10⁻⁶.)
- **Commentaires** (p.55) : « • On a : lim_{h→0} [f(1 + h) − f(1)]/h = 1/4 • Il existe une fonction φ définie sur [−4, +∞[ telle que f(1 + h) = 2 + h + h.φ(h) [sic : lire 2 + (1/4)h + h.φ(h)] et lim_{h→0} φ(h) = 0. • Le réel 2 + (1/4)h est une approximation de f(1 + h) pour h assez proche de 0. »

### Cours — Activités

**Dérivabilité d'une fonction en un point, nombre dérivé** (p.56–60)

- **Introduction** (p.56) : f définie sur un intervalle ouvert I de ℝ, x₀ ∈ I ; on suppose que le taux d'accroissement [f(x₀ + h) − f(x₀)]/h admet une limite finie ℓ lorsque h tend vers 0. « Dans les activités précédentes on a vu que le réel ℓ prend les significations suivantes : • ℓ est **la vitesse instantanée** à l'instant x₀. • ℓ est **le coefficient directeur** de la tangente à une courbe en un point de cette courbe. • Le réel f(x₀) + ℓ.h est **une approximation** de f(x₀ + h) pour h petit. »
- **Activité 4** (p.56) : f(x) = √(x + 1) sur [−1, +∞[. Montrer que f est dérivable en 0 et déterminer f'(0). (complément du lecteur : f'(0) = 1/2.)
- **Démonstration laissée à l'élève** (p.57) : « Soit T la tangente à (C) au point A de (C) d'abscisse x₀. Montrer qu'une équation cartésienne de T est : y = f'(x₀)(x – x₀) + f(x₀) ».
- **Activité 5** (p.57–59) : utilisation du logiciel GEOPLAN — voir « Activités logiciel ».
- **Activité 6** (p.59) : f(x) = (x − 2)/x sur ]0, +∞[. 1) montrer que f est dérivable en 1 et déterminer f'(1). 2) La figure représente une partie de la courbe de f : a- équation cartésienne de la tangente à (C) au point d'abscisse 1 ; b- tracer T. (complément du lecteur : f'(1) = 2 ; T : y = 2x − 3.)
  - *Figure* : x de −5 à 14, y de −8 à 6 ; (C) croissante, axe des ordonnées pour asymptote (−∞ en 0⁺), coupe (Ox) en (2, 0), se rapproche de y = 1.
- **Activité 7** (p.59) : « Pour la valeur correspondante de x₀, déterminer f'(x₀) dans chacun des cas suivants » (lecture graphique, trois figures) :
  - x₀ = −2 : courbe croissante jusqu'à un maximum ≈ 2,2 vers x ≈ −1,3, minimum (0, 1), puis croissante ; tangente fléchée en A(−2, 1), de (−3, −2) à (−1, 4) (lu sur la figure) → f'(−2) = 3 (complément du lecteur) ;
  - x₀ = 0 : même courbe, tangente horizontale au point (0, 1) → f'(0) = 0 (complément du lecteur) ;
  - x₀ = 0 : courbe décroissante passant par (0, 3), asymptote y = 0 en +∞ ; tangente fléchée de (−1, 6) à (1, 0) (lu sur la figure) → f'(0) = −3 (complément du lecteur).
- **Activité 8** (p.60) : 1) f(x) = √(1 − x) sur ]−∞, 1], courbe (C) dans (O, i⃗, j⃗) : a- montrer que f est dérivable en 0 et que f'(0) = −1/2 ; b- équation de la tangente à (C) au point d'abscisse 0. 2) Compléter à la calculatrice, pour h = −0.5 ; −0.2 ; −0.01 ; −0.001 ; … ; 0.0001 ; 0.001 ; 0.01 ; 0.3, les lignes √(1 − h) ; 1 − (1/2)h ; √(1 − h) − (1 − (1/2)h).
  - **Commentaire** : « On remarque que √(1 − h) est assez proche de f(0) + h f'(0) c'est-à-dire de 1 − (1/2)h pour h assez proche de 0, on dit que : 1 − (1/2)h est l'approximation affine de √(1 − h) en 0. »
- **Activité 9** (p.60) : f(x) = (1 − x)³ sur ℝ. 1) montrer que f est dérivable en 0 et que f'(0) = −3 ; 2) a- approximation affine de f en 0 ; b- valeur approchée de (0.96)³. (complément du lecteur : 1 − 3h ; h = 0,04 → 0,88 ; valeur exacte 0,884736.)

**Dérivabilité sur un intervalle ouvert, fonction dérivée** (p.61–62)

- **Activité 10** (p.61) : f(x) = x² sur ℝ ; montrer que pour tout x₀ de ℝ, f est dérivable en x₀ et que f'(x₀) = 2x₀.
  - **Commentaire** : « • Pour exprimer que pour tout x₀ de ℝ, f'(x₀) existe on dit f est dérivable sur ℝ. • La fonction x ↦ 2x définie sur ℝ s'appelle fonction dérivée de f (ou simplement la dérivée de f) et est notée f'. **Application :** Le nombre dérivée [sic : dérivé] de f en −2 par exemple est f'(−2) = 2(−2) = −4 ».
- **Activité 11** (p.62) : calculer f'(x₀) : f(x) = 1/x, x₀ = −2 ; f(x) = √x, x₀ = 4 ; f(x) = cos x, x₀ = π/3 ; f(x) = x³, x₀ = √2. (complément du lecteur : −1/4 ; 1/4 ; −√3/2 ; 6.)

**Dérivabilité à gauche, dérivabilité à droite en un point** (p.63–64)

- **Activité 12** (p.63) : f(x) = x|x − 1| + 1 sur ℝ ; étudier la dérivabilité de f en 1. T = [f(x) − f(1)]/(x − 1) pour x ≠ 1. a- montrer que pour tout x > 1, T = x et pour tout x < 1, T = −x ; b- en déduire lim_{x→1⁺} T et lim_{x→1⁻} T ; c- f est-elle dérivable en 1 ?
  - *Figure* : (C) croissante jusqu'au maximum (1/2 ; 5/4), décroît jusqu'à A(1, 1), puis croît ; passe par (0, 1) ; deux demi-tangentes fléchées issues de A, l'une vers (−1, 3) (à gauche), l'autre vers (3, 3) (à droite) ; graduations x de −6 à 7, y de −3 à 6.
  - **Commentaire** (p.63) : « • On trouve lim_{x→1⁺} [f(x) − f(1)]/(x − 1) = 1, On dit que f est **dérivable à droite** en 1 et que le réel 1 est **le nombre dérivé de f à droite** en 1 que l'on note f'_d(1) • de même lim_{x→1⁻} [f(x) − f(1)]/(x − 1) = −1. On dit que f est dérivable à gauche en 1. Le réel – 1 est **le nombre dérivé de f à gauche** en 1 ; on le note f'_g(1). • Comme T n'a pas de limite en 1, donc f n'est pas dérivable en 1. • La courbe (C) de f admet au point A d'abscisse 1, une **demi-tangente** de coefficient directeur 1 et une **demi-tangente** de coefficient directeur −1 ».
- **Activité 13** (p.64) : a) montrer que si f est dérivable en x₀ alors lim_{x→x₀⁺} [f(x) − f(x₀)]/(x − x₀) = lim_{x→x₀⁻} [f(x) − f(x₀)]/(x − x₀) = f'(x₀) ; b) « Montrer que si une fonction f est dérivable à droite et à gauche en x₀ alors lim_{x→x₀} [f(x) − f(x₀)]/(x − x₀) = ℓ » [sic : il manque l'hypothèse f'_d(x₀) = f'_g(x₀) = ℓ, sans laquelle l'énoncé est faux — l'activité 12 en est le contre-exemple] ; c) conclure.
- **Activité 14** (p.64, vrai ou faux) : 1) « f est dérivable à droite et à gauche en x₀ donc f est dérivable en x₀ » ; 2) « f est dérivable en x₀ donc f est dérivable à gauche et à droite en x₀ » ; 3) « f est dérivable à droite et à gauche en x₀ avec f'_d(x₀) = f'_g(x₀) donc f est dérivable en x₀ ». (complément du lecteur : F, V, V.)
- **Activité 15** (p.64) : f(x) = x² + 1 pour x ≥ 0 ; f(x) = −x² + 1 pour x < 0. Déterminer f'_d(0) et f'_g(0). Conclure. (complément du lecteur : toutes deux nulles, f dérivable en 0, f'(0) = 0.)

**Continuité et dérivabilité** (p.66–67)

- **Activité 16** (p.66) : f(x) = 2/x si x > 1 ; f(x) = −x² + 3 si x ≤ 1. 1) montrer que f est dérivable en 1 et que f'(1) = −2 ; 2) vérifier que f est continue en 1.
- **Activité 17** (p.67, vrai ou faux) : « Si f est continue en x₀ alors elle est dérivable en x₀ » ; « Si f n'est pas dérivable en x₀ alors elle n'est pas continue en x₀ » ; « Si f est dérivable en x₀ alors elle est continue à droite en x₀ ». (complément du lecteur : F, F, V.)

**Opérations sur les fonctions dérivables** (p.67–70)

- **Activité 18** (p.67) : montrer que toute fonction polynôme est dérivable sur ℝ.
- **Activité 19** (p.68) : démontrer que si f est dérivable sur un intervalle I et si n est un entier supérieur ou égal à 2 alors fⁿ est dérivable sur I et on a (fⁿ)' = n.f'.fⁿ⁻¹.
- **Activité 20** (p.69, sous « Quotient de deux fonctions dérivables », vrai ou faux) : « La dérivée de la somme est la somme des dérivées » ; « La dérivée du produit est le produit des dérivées » ; « La dérivée de l'inverse est l'inverse de la dérivée » ; « La dérivée du quotient est le quotient des dérivées ». (complément du lecteur : V, F, F, F.)
- **Activité 21** (p.69) : montrer que f : x ↦ tg x est dérivable sur ℝ − {π/2 + kπ, k ∈ ℤ} et que f'(x) = 1 + tg²x.
- **Activité 22** (p.70) : démontrer : 1) a et b réels, a ≠ 0, D₀ = {x ∈ ℝ, ax + b > 0} : f : x ↦ √(ax + b) est dérivable sur D₀ et f'(x) = a/(2√(ax + b)) ; 2) g : x ↦ sin(ax + b) est dérivable sur ℝ et g'(x) = a cos(ax + b) ; h : x ↦ cos(ax + b) est dérivable sur ℝ et h'(x) = −a sin(ax + b).
- **Activité 23** (p.70) : déterminer la fonction dérivée f' « en précisant son domaine de définition D_f » [sic : lire D_f'] : f(x) = √(x − 3) ; f(x) = 2/sin(2x + π/3) ; f(x) = (x² + 1)/(x² − 3x + 2) ; f(x) = [cos(3x − 2]³ [sic : parenthèse fermante manquante, lire [cos(3x − 2)]³] ; f(x) = cos(3x + 4). (complément du lecteur : 1/(2√(x − 3)) sur ]3, +∞[ ; −4cos(2x + π/3)/sin²(2x + π/3) pour x ≠ −π/6 + kπ/2 ; (−3x² + 2x + 3)/(x² − 3x + 2)² sur ℝ∖{1, 2} ; −9 sin(3x − 2)cos²(3x − 2) sur ℝ ; −3 sin(3x + 4) sur ℝ.)

**Dérivée seconde** (p.70)

- **Activité 24** (p.70) : f(x) = x³ − 3x² + x + 1 sur ℝ. 1) montrer que f est dérivable sur ℝ et déterminer f' ; 2) montrer que f' est dérivable sur ℝ et déterminer sa fonction dérivée. (complément du lecteur : f'(x) = 3x² − 6x + 1 ; f''(x) = 6x − 6.)
- **Activité 25** (p.70) : calculer la dérivée seconde : a) f(x) = x⁴ − 2x² ; b) f(x) = sin 2x ; c) f(x) = 1/x. (complément du lecteur : 12x² − 4 ; −4 sin 2x ; 2/x³.)

### Cours — Définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Définition** (p.56) — « Soit f une fonction définie sur un intervalle ouvert I de ℝ et x₀ ∈ I. On dit que f est **dérivable** en x₀ si le taux d'accroissement [f(x₀ + h) − f(x₀)]/h admet une limite finie ℓ lorsque h tend vers 0. Le réel ℓ s'appelle **le nombre dérivé** de f en x₀ et se note ℓ = f'(x₀) »

> **Remarques** (p.56) — « • Si on pose x = x₀ + h, on obtient f'(x₀) = lim_{x→x₀} [f(x) − f(x₀)]/(x − x₀) • Pour simplifier on dit que f'(x₀) est la dérivée de f en x₀ »

> **Interprétation cinématique** (p.57) — « Si f représente la loi horaire d'un mobile en mouvement f'(t₀) = lim_{h→0} [f(t₀ + h) − f(t₀)]/h est la vitesse instantanée du mobile à l'instant t₀. »

> **Interprétation graphique** (p.57) — « Soit (C) la courbe de f, A et M les points de (C) d'abscisses respectives x₀ et x₀ + h, h ≠ 0. La droite (AM) a pour coefficient directeur [f(x₀ + h) − f(x₀)]/h. Lorsque h tend vers 0, le coefficient directeur de (AM) a pour limite f'(x₀) et la droite (AM) vient se confondre avec la droite T passant par A et de coefficient directeur f'(x₀). La droite T s'appelle la tangente à (C) au point A. »

> **Encadré rose** (p.57) — « Le nombre dérivé en x₀ représente le coefficient directeur de la tangente à la courbe de f au point d'abscisse x₀. »
> *Figure* : parabole de sommet (0, 1), A(1, 2) d'abscisse x₀ ; tangente en A passant par l'origine (c'est y = 2x pour f(x) = x² + 1, lu sur la figure) ; triangle de pente à partir de A : 1 en horizontal, f'(x₀) en vertical ; M d'abscisse x₀ + h (≈ 2,9) et d'ordonnée f(x₀ + h) (≈ 9,5).

> **Encadré bleu (équation de la tangente)** (p.57) — « Soit f une fonction dérivable en x₀. La courbe représentative de f admet au point d'abscisse x₀ une tangente (T) dont une équation cartésienne est : y = f'(x₀)(x – x₀) + f(x₀) »

> **Théorème et Définition** (p.60, admis) — « Soit f une fonction définie sur un intervalle ouvert I et dérivable en x₀ de I. Le réel f(x₀) + hf'(x₀) est une valeur approchée de f(x₀+h) lorsque h est assez proche de 0. Ce réel s'appelle approximation affine de f en x₀. »
> **Remarque** (p.60) — « En posant x = x₀ + h, on a : f(x₀) + (x−x₀)f'(x₀) est l'approximation affine de f(x) en x₀. »

> **Définition** (p.61) — « • Soit f une fonction définie sur un intervalle ouvert I de ℝ. Si pour tout x₀ de I, f'(x₀) existe, on dit que f est dérivable sur I. • Soit f une fonction dérivable sur un intervalle ouvert I de ℝ, la fonction définie sur I et qui à x associe le nombre réel f'(x) s'appelle fonction dérivée de f et est notée f' » — f' : I → ℝ, x ↦ f'(x).

> **Fonctions dérivées de fonctions usuelles** (p.61) — « On admet les résultats suivants résumés dans le tableau ci-dessous : »
>
> | f(x) | D_f | f'(x) | D_f' |
> |---|---|---|---|
> | C (constante) | IR | 0 | IR |
> | x | IR | 1 | IR |
> | xⁿ, n ∈ IN*∖{1} | IR | n.xⁿ⁻¹ | IR |
> | 1/x | IR* | −1/x² | IR* |
> | √x | IR₊ | 1/(2√x) | IR*₊ |
> | sin x | IR | cos x | IR |
> | cos x | IR | −sin x | IR |

> **Définition** (p.63) — « Soit f une fonction définie sur un intervalle I de IR et x₀ un réel de I. • On dit que f est dérivable **à droite** en x₀ si [f(x) − f(x₀)]/(x − x₀) admet une limite finie à droite en x₀. Cette limite s'appelle la dérivée de f à droite en x₀ et notée f'_d(x₀). • On dit que f est dérivable à gauche en x₀ si [f(x) − f(x₀)]/(x − x₀) admet une limite finie à gauche en x₀. Cette limite s'appelle la dérivée à gauche de f en x₀ et notée f'_g(x₀) »

> **Interprétation graphique** (p.64) — « Si f'_d(x₀) ≠ f'_g(x₀) la courbe représentative (C) de f admet au point A d'abscisse x₀ deux **demi tangentes** de coefficients directeurs f'_d(x₀) et f'_g(x₀). Le point A est un **point anguleux.** »

> **Théorème** (p.64) — « f est dérivable en x₀ si et seulement si { f est dérivable à droite en x₀ ; f est dérivable à gauche en x₀ ; f'_d(x₀) = f'_g(x₀) } » (les trois lignes sont réunies par une accolade).

> **Définitions** (p.65) — « Soit a un réel. La fonction f est dérivable sur [a, +∞[ si les deux conditions suivantes sont vérifiées : • f est dérivable sur ]a, +∞[. • f est dérivable à droite en a. Soient a et b deux réels tels que a < b. f est dérivable sur [a, b] si les trois conditions suivantes sont vérifiées : • f est dérivable sur ]a, b[. • f est dérivable à droite en a. • f est dérivable à gauche en b »

> **Commentaire (demi-tangente verticale)** (p.65) — « • La courbe représentative (C) de f [ici f : x ↦ √x] admet au point d'abscisse 0 une demi-tangente verticale • Soit f une fonction continue à droite, (respectivement à gauche) en x₀, lorsque la limite à droite (respectivement à gauche) en x₀ du taux d'accroissement [f(x) − f(x₀)]/(x − x₀) est +∞ ou −∞, la courbe représentative (C) de f admet au point A d'abscisse x₀ une demi tangente verticale »
> *Figures* : (1) courbe de √x avec demi-tangente verticale en O ; (2) courbe partant de (1, 1), passant par (2, 2) et (5, 3), demi-tangente verticale fléchée vers le haut de (1, 1) à (1, 2) ; (3) courbe croissante passant par (−2, 0) et (0, 2) (palier horizontal), montant jusqu'au point de rebroussement (1, 3), puis décroissante, coupant (Ox) vers x ≈ 2,2 ; demi-tangente verticale fléchée vers le bas de (1, 3) à (1, 1) (lu sur la figure).

> **Théorème** (p.66, admis) — « Si f est dérivable en x₀ alors elle est continue en x₀ »
> **Conséquence** (p.66) — « Si f n'est pas continue en x₀ alors elle n'est pas dérivable en x₀. »
> **Commentaire** (p.66) — « On vient de voir l'exemple d'une fonction continue en x₀ et non dérivable en x₀. »

> **Théorème — Somme de deux fonctions dérivables** (p.67) — « Si f et g sont deux fonctions dérivables sur le même intervalle I de ℝ alors la fonction f + g est dérivable sur I et on a (f + g)' = f' + g'. »

> **Théorème — Produit d'une fonction dérivable par une constante** (p.67) — « Si f est dérivable sur un intervalle I et a une constante réelle alors la fonction a.f est dérivable sur I et on a: (a.f)' = a.f' »

> **Théorème — Produit de deux fonctions dérivables** (p.68) — « Si f et g sont deux fonctions dérivables sur le même intervalle I de ℝ alors la fonction f x g est dérivable sur I et on a : (fg)' = f'.g + f.g' »

> **Théorème — Inverse d'une fonction dérivable** (p.68) — « Si f est dérivable sur un intervalle I et si pour tout x de I, f(x) ≠ 0 alors la fonction 1/f est dérivable sur I et on a : (1/f)' = −f'/f² »

> **Théorème — Quotient de deux fonctions dérivables** (p.69) — « Toute fonction rationnelle est dérivable sur son domaine de définition » ; suivi de : « En effet, une fonction rationnelle est le quotient de deux fonctions polynômes, P et Q qui sont dérivables sur ℝ donc P/Q est dérivable pour tout x de ℝ tel que Q(x) ≠ 0. » (La formule (f/g)' = (f'.g − g'.f)/g² n'est énoncée dans aucun encadré du cours ; elle est utilisée dans l'exemple p.69 et n'est écrite que dans le tableau du résumé, p.72.)

> **Théorème — Dérivée d'une fonction de type x ↦ f(ax + b)** (p.69) — « Soit f une fonction dérivable sur un intervalle I. Soit J un intervalle de ℝ tel que pour tout x de J le réel a x + b appartient à I. La fonction g : x ↦ f(a x + b) est dérivable sur J et on a : g'(x) = a f'(a x + b) »

> **Encadré bleu — Dérivée seconde** (p.70) — « Soit f une fonction dérivable sur un intervalle I et f' sa fonction dérivée. Si f' est elle-même dérivable sur I, la fonction dérivée de f' est notée f''. Dans ce cas, la fonction f est dite deux fois dérivable sur I et f'' est appelée la dérivée seconde de f. »

### Exemples et exercices résolus

- **Exercice résolu** (p.60) : « Donner une valeur approchée de √0.94, en utilisant l'approximation affine de √(1 − h). On a : √0.94 = √(1 − 0.06) ≃ 1 − (1/2) x 0.06 ≃ 0.97 ; la calculatrice donne √0.94 = 0.96953971 [sic : √0,94 ≈ 0,96953597]. »
- **Démonstration de (√x)'** (p.62) : f(x) = √x ; pour tout x de ℝ*₊ et h ≠ 0 tel que x + h ≥ 0, T = [√(x + h) − √x]/h ; « La règle de la partie conjuguée donne : » T = (x + h − x)/[h(√(x + h) + √x)] = 1/(√(x + h) + √x) ; pour x > 0, lim_{h→0} T = 1/(2√x). « **Conclusion :** La fonction f est dérivable sur ℝ*₊ et f'(x) = 1/(2√x) pour tout x > 0 ».
- **Démonstration de (sin x)'** (p.62) : g : x → sin x ; T = [sin(x + h) − sin x]/h = (sin x cos h + cos x sin h − sin x)/h = sin x.(cos h − 1)/h + cos x.(sin h)/h. « On a vu au 2ème chapitre que lim_{h→0} (1 − cos h)/h = 0 et lim_{h→0} (sin h)/h = 1 d'où lim_{h→0} T = cos x. **Conclusion :** g est dérivable sur IR et g'(x) = cos x. »
- **Exemple** (p.65) : dérivabilité de f : x ↦ √x sur [0, +∞[ : f est dérivable sur ]0, +∞[ ; lim_{x→0⁺} [f(x) − f(0)]/(x − 0) = lim_{x→0⁺} √x/x = lim_{x→0⁺} 1/√x = +∞ « d'où f n'est pas dérivable à droite en 0 et par suite f n'est pas dérivable sur [0, +∞[ ».
- **Exercice résolu** (p.66) : f(x) = x² − 2|x| sur ℝ. 1) f continue en 0 ; 2) dérivabilité en 0. *Solution* : 1) lim_{x→0⁺} f(x) = lim_{x→0⁺} (x² − 2x) = 0 = f(0), lim_{x→0⁻} f(x) = lim_{x→0⁻} (x² + 2x) = 0 = f(0), donc f est continue en 0. 2) lim_{x→0⁺} [f(x) − f(0)]/x = lim_{x→0⁺} (x − 2) = −2, f'_d(0) = −2 ; lim_{x→0⁻} [f(x) − f(0)]/x = lim_{x→0⁻} (x + 2) = 2, f'_g(0) = 2. « Comme f'_d(0) ≠ f'_g(0) alors f n'est pas dérivable en 0. »
- **Exemple, somme** (p.67) : f(x) = x² + √x sur ℝ₊ ; u : x ↦ x² et v : x ↦ √x dérivables sur ]0, +∞[ ; f'(x) = 2x + 1/(2√x).
- **Exemple, constante** (p.67) : f(x) = 3/x sur ℝ* ; f'(x) = −3/x².
- **Exemple, polynôme** (p.67) : f(x) = −2x³ + 3x² − 6x + 7 ; f'(x) = −2.3x² + 3.2x − 6 + 0 = −6x² + 6x − 6.
- **Exemple, produit** (p.68) : f(x) = (x² + 3) sin x ; f'(x) = 2x sin x + (x² + 3) cos x.
- **Exemple, puissance** (p.68) : f(x) = (x² − x + 3)⁴, u(x) = x² − x + 3, u'(x) = 2x − 1 ; f'(x) = 4(2x − 1)(x² − x + 3)³.
- **Exemple, inverse** (p.68) : f(x) = 1/(x² + 3x + 4) ; u(x) = 0 n'a pas de solution dans ℝ (à vérifier par l'élève ; complément du lecteur : Δ = −7) ; f'(x) = −(2x + 3)/(x² + 3x + 4)².
- **Exemple, rationnelle** (p.69) : f : x ↦ (−3x + 4)/(4x + 2), dérivable sur ℝ − {−1/2} ; f'(x) = [−3(4x + 2) − 4(−3x + 4)]/(4x + 2)² = −22/(4x + 2)².
- **Exemple, f(ax + b)** (p.69) : g : x ↦ √(−2x + 4) définie sur ]−∞, 2] ; J = ]−∞, 2[ ; f : x ↦ √x dérivable sur I = ]0, +∞[ ; pour x ∈ ]−∞, 2[, −2x + 4 ∈ I, d'où g dérivable sur ]−∞, 2[ et g'(x) = −2f'(−2x + 4) = −2 · 1/(2√(−2x + 4)) = −1/√(−2x + 4).

(Tous les calculs ci-dessus ont été refaits ; seule la valeur de calculatrice p.60 est fausse.)

### Activités calculatrice / logiciel

- **Calculatrice** : tableaux de l'activité 3 (p.55) et de l'activité 8 (p.60) ; comparaison avec la calculatrice dans l'exercice 36 (p.75).
- **Activité 5 — Utilisation du logiciel GEOPLAN** (p.57–59) : 1) créer la fonction x ↦ 1/x (menu créer – numérique – fonction numérique). 2) a) faire apparaître le repère ; b) menu Éditer, « Editer texte figure », changer la position du repère (O, i⃗, j⃗) : Xmin : 0.2, Xmax : 8, Ymax : 6 et exécuter ; c) tracer f sur [0.2, 8] (menu ligne, courbe, « Graphe d'une fonction prédéfinie »). 3) créer A(1, f(1)) à l'aide d'une variable a affectée à 1 (variable réelle libre a dans [0.2, 8] ; point repéré A(a, f(a))). 4) créer M(a+h, f(a+h)), variable réelle libre h dans [−0.8, 0,8]. 5) créer la sécante (AM). 6) a) piloter h au clavier pour déplacer M ; b) observer (AM) lorsque M est proche de A. 7) a) coefficient directeur de (AM) ; b) calcul algébrique (f(a+h) − f(a))/h affecté à la variable numérique u ; c) « Créer l'affichage des variables numériques h et m » [sic : la variable créée s'appelle u] ; d) observer le coefficient directeur de (AM) lorsque M tend vers A. 8) « La droite (d₁) est la limite de la droite (AM) lorsque M tend vers A » : la créer (point – coefficient directeur). (complément du lecteur : f'(1) = −1.)

### Résumé du chapitre (VERBATIM, p.71–72)

> « • f est dérivable en x₀ signifie : lim_{x→x₀} [f(x) − f(x₀)]/(x − x₀) = ℓ, ℓ ∈ IR. Ou encore : lim_{h→0} [f(x₀ + h) − f(x₀)]/h = ℓ. Le réel ℓ s'appelle : le nombre dérivé de f en x₀ et se note f'(x₀). »

> « • Si la fonction f représente la loi horaire d'un mobile, f'(t₀) est la vitesse instantanée du mobile à l'instant t₀. »

> « • La tangente à la courbe représentative de f au point d'abscisse x₀ a pour équation : y = f(x₀) + f'(x₀)(x − x₀) » — *figure* : courbe croissante, asymptote y = 0 en −∞, tangente en A(2, 2) passant par (1, 0) et (0, −2) (lu sur la figure).

> « • Si f est dérivable en x₀, le réel f(x₀) + h f'(x₀) s'appelle : approximation affine de f(x₀ + h) et constitue une valeur approchée de f(x₀+h) pour h voisin de 0. »

> « • f est dérivable a droite en x₀ si et seulement si : lim_{x→x₀⁺} [f(x) − f(x₀)]/(x − x₀) est un réel fini. Ce réel est noté f'_d(x₀). • f est dérivable à gauche en x₀ si et seulement si lim_{x→x₀⁻} [f(x) − f(x₀)]/(x − x₀) est un réel fini. ce réel est noté f'_g(x₀) »

> « • f'_d(x₀) et f'_g(x₀) représentent respectivement les coefficients directeurs des demi tangentes à droite et à gauche à la courbe de f au point d'abscisse x₀. » — *figure* : point anguleux A(2, 1), demi-tangente à gauche vers (1, 4) (pente −3), à droite vers (3, 2) (pente 1) (lu sur la figure).

> « • f est dérivable en x₀ si et seulement si f est dérivable à droite et à gauche en x₀ et f'_d(x₀) = f'_g(x₀) »

> « Le tableau suivant récapitule les principaux résultats concernant les fonctions dérivées usuelles et les opérations sur les fonctions dérivées. »
>
> | Fonctions | Fonctions dérivées | Remarques | |
> |---|---|---|---|
> | x ↦ a | x ↦ 0 | a constante | sur IR |
> | x ↦ xⁿ | x ↦ n xⁿ⁻¹ | n ∈ IN*∖{1} | sur IR |
> | x ↦ 1/x | x ↦ −1/x² | | sur IR* |
> | x ↦ √(ax+b) | x ↦ a/(2√(ax+b)) | a ≠ 0 | sur {x ∈ IR / ax+b > 0} |
> | x ↦ sin(ax+b) | x ↦ a.cos(ax + b) | | sur IR |
> | x ↦ cos(ax + b) | x ↦ −a.sin(ax + b) | | sur IR |
> | f + g | f' + g' | | |
> | a.f | a.f' | a constante | |
> | f . g | f'.g + g'.f | | |
> | fⁿ | n.f'.fⁿ⁻¹ | n ≥ 1 | |
> | 1/f | −f'/f² | | f(x) ≠ 0 |
> | f/g | (f'.g − g'.f)/g² | | g(x) ≠ 0 |

> « • Toute fonction polynôme est dérivable sur ℝ • Toute fonction rationnelle est dérivable sur son domaine de définition • Si f est dérivable en x₀ alors f est continue en x₀ »

Vignette : un professeur au tableau, « f est dérivable en 2 signifie........... ».

### Exercices et problèmes (p.73–77)

**Ex. 1 à 3** (p.73) — « déterminer le nombre dérivé de f en x₀ en utilisant la définition » :
- **1** : f(x) = x² − 2x + 4, x₀ = 2. **2** : f(x) = (x + 2)/(x − 3), x₀ = 1. **3** : f(x) = √(x − 2), x₀ = 6.

**Ex. 4 à 6** (p.73) — « déterminer le nombre dérivé à droite en x₀, le nombre dérivé à gauche en x₀ et préciser si f est dérivable en x₀ » :
- **4** : f(x) = |x − 3| + x², x₀ = 3. **5** : f(x) = 1/x si x ≥ 1 ; x si x < 1 ; x₀ = 1. **6** : f(x) = x|x|, x₀ = 0.

- **7** (p.73, lecture graphique) : (C) courbe d'une fonction f définie sur ℝ. « La droite D₁ est tangente à (C) en A(3, 2) ; u⃗ et v⃗ sont des vecteurs directeurs des demi tangentes à (C) en B. » 1) a) f est-elle dérivable en 3 ? b) déterminer f'(3). 2) a) f est-elle dérivable en 1 ? b) déterminer f'_d(1) et f'_g(1).
  - *Figure* : (C) croissante de −∞ jusqu'à B(1, 2), coupe (Ox) en (−1, 0) et (Oy) vers 0,5 ; décroît de B au minimum (2, 1) ; croît ensuite par A(3, 2). D₁ passe par A et (2, 0). Vecteurs issus de B : l'un pointe vers (0, −1), l'autre vers (2, 0) (lu sur la figure ; les noms u⃗ et v⃗ n'y figurent pas). (complément du lecteur : f'(3) = 2 ; f'_g(1) = 3 ; f'_d(1) = −2.)
- **8** (p.73) : f dérivable en 1/2, f(1/2) = 1/√2 et f'(1/2) = −1/√2 ; équation cartésienne de la tangente à (C) au point d'abscisse 1/2 dans un repère (O, i⃗, j⃗).
- **9** (p.73) : « La courbe représentative (C) d'une fonction f dérivable dans un intervalle ouvert I contenant −3 admet au point d'abscisse 3 [sic : lire −3] une tangente D d'équation y = (1/3)x + 4. Déterminer f(−3) et f'(−3). »

**Ex. 10 à 32** (p.73–74) — « déterminer la fonction dérivée de la fonction f en précisant l'ensemble D_f' sur lequel f est dérivable » :
- **10** : −2x + 3. **11** : x² + 3x − 15. **12** : x³. **13** : 3 − 1/x. **14** : √x + 12. **15** : 1/x − √x + 1. **16** : x√x. **17** : 1/x + 1/x² − 1/x³. **18** : (2x − 3)⁴. **19** : (x − 2)(x + 4). **20** : (−x + 7)/(x − 3). **21** : (2x + 4)/(−x² − 2x + 3). **22** : 32/(x − 3). **23** : √(−3x + 2). **24** : √(2x − 6). **25** : 1/√(x − 3). **26** : sin(−2x + 2). **27** : cos(3x + 2). **28** : cos²x. **29** : x² sin x. **30** : 3 sin x − 2 cos x. **31** : (−2 + x)(3x + 1)². **32** : 1/(x² − 2x + 3).

- **33** (p.74) : calculer f'(x) et dresser le tableau de variation de f : a) x² − 2x + 3 ; b) x³ − 3x + 5 ; c) x + 1 + 3/(x − 1) ; d) 3/(x² + 2x) ; e) (x² + x − 2)⁴. (Le lien entre signe de f' et sens de variation n'est énoncé nulle part dans le chapitre 4.)
- **34** (p.75) : calculer f''(x) : a) x − x⁵ ; b) 2cos(3x) ; c) √x ; d) x²/(x + 1) ; e) x/(x² + 2).
- **35** (p.75) : f : x ↦ x² − 2x + 3, x ∈ ℝ, courbe (C) dans (O, i⃗, j⃗). 1) a- montrer que f est dérivable sur ℝ et calculer f'(x) ; b- équation cartésienne de la tangente T à (C) au point d'abscisse 2. 2) Δ : y = 4x. a- résoudre f'(x) = 4 ; b- en déduire qu'il existe une tangente Δ' à (C) parallèle à Δ, préciser le point de contact A et une équation cartésienne.
- **36** (p.75) : X = √(a² + h), a réel strictement positif, h réel tel que |h/a²| assez petit ; donner une valeur approchée de X. 1) a- vérifier que X = a√(1 + h/a²) ; b- en utilisant l'approximation affine en 0 de f : x → √(1 + x), montrer que a + h/(2a) est une valeur approchée de X. 2) Application : valeur approchée de √420, √918 et √9972 ; comparer chaque fois avec la calculatrice.
- **37** (p.75) : en utilisant l'approximation affine en 0 de x ↦ 1/(1 + x), donner une valeur approchée de a = 1/10005 et b = 1/998. Indication : écrire a = 10⁻⁴ · 1/(1 + 5.10⁻⁴).
- **38 (L'antenne parabolique)** (p.75–76) : la coupe verticale d'une antenne parabolique a pour équation y = (1/4)x² dans (O, i⃗, j⃗). Objectif : « découvrir, par une construction minutieuse, la propriété géométrique des paraboles qui explique l'utilisation de cette forme pour une antenne ». 1) a. tableau de variation de f(x) = (1/4)x² sur ℝ ; b. tracer soigneusement (unité 2 cm) la courbe ζ de f sur [−3, 3]. 2) a. tracer la tangente T₁ à ζ au point A₁ d'abscisse x₁ = 1, T₂ en A₂ d'abscisse x₂ = −2, T₃ en A₃ d'abscisse x₃ = 3 ; b. tracer les droites Δ₁, Δ₂ et Δ₃ « respectivement orthogonales à T₁ en A₁, à T₂ en A₂ et à T₃ en A₁ » [sic : lire en A₃]. 3) Tous les rayons émis par un satellite arrivent suivant la même direction, celle de l'axe (Oy) de la parabole. a- représenter le rayon atteignant la parabole en A₁ (demi-droite parallèle à (Oy) passant par A₁) ; « Suivant les lois de l'optique, le rayon se réfléchit symétriquement par rapport à Δ₁ » ; représenter en rouge le rayon réfléchi ; b- de même en A₂ et A₃ ; que constate-t-on ? Conclusion imprimée : « tous les rayons dirigés parallèlement à l'axe de la parabole atteignent, en se réfléchissant, un même point, appelé foyer de la parabole. » (complément du lecteur : foyer (0, 1).)
- **39 (Résistance apparente et résistance dynamique)** (p.76) : 1) relevé de la tension U (volts) en fonction de l'intensité I (ampères) dans un dipôle non linéaire :

  | I (ampères) | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 | 0.35 | 0.4 | 0.45 | 0.5 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | U (volts) | 0.8 | 1.5 | 2 | 2.4 | 2.75 | 3 | 3.25 | 3.4 | 3.55 | 3.6 |

  a- dans un repère (unité : 10 cm pour 1 A ; 1 cm pour 1 V), placer les points (I, U) ; b- en P(I_p, U_p), résistance apparente R_app,P = U_p/I_p : la déterminer aux points P₁ et P₂ d'abscisses I₁ = 0.2 et I₂ = 0.4 ; c- résistance dynamique R_dyn,P = (dU/dI)(I_p) : à quoi correspond-elle au point P du diagramme ? En prenant pour approximation de la tangente en P la droite passant par P et parallèle à la droite définie par deux points relevés de part et d'autre de P, déterminer une valeur approchée de la résistance dynamique pour I₁ et I₂. 2°) Autre dipôle : U = √(10³ I) (I en ampères, U en volts) ; résistance dynamique pour I = 4 mA et I = 25 mA. (complément du lecteur : apparente 12 Ω et 8,5 Ω ; dynamique ≈ (2,75 − 2)/0,1 = 7,5 Ω et (3,55 − 3,25)/0,1 = 3 Ω ; 2°) 250 Ω et 100 Ω.)
- **40 (Tension et intensité)** (p.77) : condensateur de capacité C = 2 µF soumis à une tension u « triangulaire » (figure ; abscisses en secondes, ordonnées en volts). 1) exprimer u(t) pour a) t ∈ [0 ; 0,005] ; b) t ∈ [0,005 ; 0,01] ; c) t ∈ [0,01 ; 0,015]. 2) avec i(t) = C du/dt, déterminer t ↦ i(t) sur ]0 ; 0,005[, ]0,005 ; 0,01[ et ]0,01 ; 0,015[. 3) tracer la représentation graphique de l'intensité sur chacun de ces intervalles (0,5 cm pour 1 ms ; 1,5 cm pour 1 mA).
  - *Figure* : ligne brisée passant par (0 ; −10), (0,005 ; 10), (0,01 ; −10), (0,015 ; 10), (0,02 ; −10) (lu sur la figure). (complément du lecteur : pentes ±4000 V/s, i = 8 mA, −8 mA, 8 mA.)
- **41** (p.77, bielle-manivelle) : *figure* : roue de centre O, B sur le cercle, A sur la droite horizontale passant par O (à gauche, relié au piston), α = angle (OA, OB). OB = 2 dm, AB = 6 dm. La roue motrice tourne dans le sens indirect à 4 tours par seconde (8π radians par seconde). À l'instant t, α(t) mesure de l'angle (OA⃗, OB⃗), α(t) = 8πt. OA est notée x(t), t ↦ x(t) supposée dérivable. 1) avec la relation d'El Kashi dans AOB, montrer que x²(t) – 4x(t) cos α(t) – 32 = 0. 2) la vitesse du piston à l'instant t est x'(t) : montrer que x'(t)[2cos α(t) – x(t)] = 16π x(t) sin α(t). 3°) vitesse du piston lorsque α(t) = 0, α(t) = π/2, α(t) = π. *Indication* : « La relation d'El KASHI dans un triangle OAB est : AB² = OA² + OB² − 2.OA.OB cos(AOB) » ; « On dérive la fonction t → x²(t) − 4x(t).cos(α(t)) − 32 qui est nulle. » (complément du lecteur : relations vérifiées ; vitesses 0 ; −16π dm/s ; 0. La dérivée de t ↦ cos α(t) relève du théorème f(ax + b), α étant linéaire en t.)

### Math et culture (p.78)

« Les mathématiciens arabes … » : Al-Khwarizmi (environ 780–850), fondateur de l'algèbre (« Al jabr »), notions d'équation, de binôme et trinôme, de forme canonique, ses six types d'équations et la résolution de x² + bx = c par (b/2)² + c.
Al-Khayyam (XIe s., équations du 3e degré par intersection de coniques), Al-Tusi (fin XIIe s., notions de dérivée et de discriminant), Al Kashi (fractions décimales, π avec 16 décimales).

### Vocabulaire et notations du manuel

- **Vocabulaire** : taux d'accroissement ; dérivable en x₀ ; nombre dérivé (« la dérivée de f en x₀ ») ; vitesse moyenne, vitesse instantanée, loi horaire ; tangente, coefficient directeur, sécante ; approximation affine, valeur approchée ; fonction dérivée ; dérivable à droite, à gauche ; demi-tangente, demi-tangente verticale ; point anguleux ; deux fois dérivable, dérivée seconde ; « partie conjuguée » (expression conjuguée).
- **Notations** : f'(x₀), f' ; f'_d(x₀) et f'_g(x₀) (indices d et g) ; f'' ; dU/dI, du/dt uniquement dans les exercices de physique ; ensemble de dérivabilité D_f' ; IR, IR*, IR₊, IR*₊, IN*∖{1} ; ℝ − {…} pour un ensemble privé de points ; intervalles [a , +∞[, ]a , b[ ; produit de fonctions noté f x g, fg ou f.g ; tg x (et non tan x) ; courbe (C), tangente T ; repère (O, i⃗, j⃗) ; limites x→x₀⁺, x→x₀⁻ ; taux souvent noté T (à ne pas confondre avec la tangente T). Décimales écrites tantôt avec une virgule, tantôt avec un point.

### Bornes de scope

- ✅ INCLUS : taux d'accroissement et définition du nombre dérivé (deux écritures, h→0 et x→x₀) ; interprétations cinématique et graphique ; équation de la tangente ; approximation affine ; fonction dérivée sur un intervalle ouvert, puis fermé ; dérivées usuelles (constante, xⁿ, 1/x, √x, sin, cos ; tg en activité) ; dérivabilité à droite et à gauche, demi-tangentes, point anguleux, demi-tangente verticale ; dérivable ⇒ continue, réciproque fausse ; somme, produit par une constante, produit, puissance fⁿ, inverse, quotient, x ↦ f(ax + b) ; dérivée seconde (définition et calcul).
- ⛔ EXCLU : dérivée d'une fonction composée générale (seul f(ax + b) est énoncé) ; dérivée de √u pour u non affine ; dérivées d'ordre supérieur à 2 ; théorème des accroissements finis, de Rolle ; fonction réciproque ; interprétation de f'' (convexité, inflexion), absente de ce chapitre ; lien signe de f' / sens de variation et extremums, non énoncé dans ce chapitre (supposé connu dans les ex. 33 et 38). Démonstrations : théorèmes de la p.60 et de la p.66 et tableau de la p.61 admis.

### Sondage et incertitudes

- Pages lues sur image : 54 à 78, toutes ; agrandissements pour les figures p.57, 59, 65 et 77.
- Erreurs `[sic]` : p.55 (« lim x→0 » pour h→0) ; p.55 (« 2 + h + h.φ(h) » pour 2 + h/4 + h.φ(h)) ; p.59 (variable « m » pour u) ; p.60 (√0.94 = 0.96953971 pour 0,96953597) ; p.61 (« nombre dérivée ») ; p.64 (act. 13 b, hypothèse f'_d = f'_g manquante) ; p.70 (D_f pour D_f' et parenthèse manquante) ; p.73 (ex. 9, abscisse 3 pour −3) ; p.76 (ex. 38, A₁ pour A₃).
- Aucun `[?]`. Ex. 7 : les vecteurs u⃗ et v⃗ et la droite D₁ ne sont pas nommés sur la figure.

## 2.5 Chapitre 5 — Etude de fonctions (manuel 222351, p.79–99)

1ʳᵉ partie, chapitre 5.

**Page de garde (p.79)** — Titre : « Etude de fonctions ». Épigraphe : « Les mathématiques sont la poésie des sciences. » Léopold Sédar SENGHOR (1906 – 2001). Contenu annoncé : • Fonctions affines par intervalles • Fonctions polynômes du second degré ; Fonctions bicarrées • Fonctions polynômes du troisième degré • Fonctions x ↦ (ax + b)/(cx + d) • Fonctions x ↦ (ax² + bx + c)/(a'x + b') • Fonctions x ↦ (ax² + bx + c)/(a'x² + b'x + c) [sic : lire c' au dénominateur, comme p.92 ; la flèche est imprimée « a »] • Fonctions x ↦ √(ax + b). Structure : Introduction (p.79–80), Cours (p.81–93), Résumé (p.94–95), Exercices et problèmes (p.96–99). Les activités sont numérotées en continu de 1 à 32 (le numéro 26 est imprimé deux fois, le 27 manque). Le cours est fait presque entièrement d'activités : **aucun exercice résolu**. Pas de QCM ni de vrai-faux.

### Introduction (p.79–80)

- **Activité 1** (p.79, lecture graphique) : « Les courbes ci-contre représentent deux fonctions f et g définies sur IR. » 1) image de −1 et de 0 par f. 2) antécédents de 0 par g. 3) a) tableau de variation de f ; b) « Préciser le maximum et le minimum de f sur Df ainsi que les valeurs en lesquels ils sont atteints » ; c) f est-elle paire ? 4) résoudre dans [−3, 2] : a) f(x) = g(x) ; b) f(x) ≤ g(x).
  - *Figure* : (Cf) en W symétrique par rapport à (Oy), coupe (Ox) en −2, −1, 1, 2, maximum local (0, 1), deux minimums ≈ −0,55 vers x ≈ ±1,6 ; (Cg) tangente à (Ox) en (−2, 0) (minimum local), passe par (−1, 2), maximum local (0, 4), coupe (Ox) en (1, 0) puis descend (lu sur la figure). (complément du lecteur : les courbes sont celles de f(x) = (x² − 1)(x² − 4)/4 et g(x) = −(x + 2)²(x − 1) ; f(−1) = 0, f(0) = 1 ; antécédents de 0 par g : −2 et 1 ; f n'a pas de maximum absolu sur ℝ, le minimum absolu −9/16 est atteint en ±√(5/2) ; f(x) = g(x) : S = {−2, 1} ; f(x) ≤ g(x) : S = [−2, 1].)
- **Activité 2** (p.80, projectile) : « Un projectile est lancé d'une certaine hauteur verticalement vers le haut avec une certaine vitesse initiale. La courbe ci-contre donne l'évolution de la hauteur depuis l'instant où le projectile a été lancé. (t = 0) » 1) a- sur quel intervalle de temps la hauteur est-elle définie ? b- vérifier sur le graphique qu'à chaque seconde t est associée **une hauteur et une seule**. 2) h : instant t (en seconde) ↦ hauteur (en m) ; par lecture graphique : a- domaine de définition de h ; b- hauteur pour t = 1 ? image de 4 par h ? à quels instants la hauteur est-elle de 8 m ? c- à quel instant la hauteur a-t-elle atteint son maximum ? son minimum ? 3) déterminer a, b et c sachant que h(t) = at² + bt + c.
  - *Figure* : arc de parabole de (0 ; ≈ 4,6) à (5, 0), sommet vers (2 ; ≈ 8,7), axe t gradué de −4 à 12, axe des hauteurs de −3 à 9 (lu sur la figure). ⚠️ La figure ne donne pas de valeurs entières nettes : a, b, c n'en sortent qu'approchés (complément du lecteur : h(t) ≈ −t² + 4,1t + 4,5). Pour un exercice, refaire une figure à valeurs propres.
- **Activité 3** (p.80) : 1) associer à chaque équation la droite correspondante du graphique : y = −2x − 3 ; y = (4/3)x − 3 ; y = (1/2)x − 1/2. Puis représenter la fonction f définie sur ℝ par : f(x) = −2x − 3 si x < −1 ; f(x) = (1/2)x − 1/2 si −1 ≤ x ≤ 3 ; f(x) = (4/3)x − 3 si x > 3.
  - *Figure* : D1 passe par (1, 0), (3, 1) et (−1, −1) ; D2 par (0, −3) et (3, 1) ; D3 par (0, −3) et (−1, −1). (complément du lecteur : y = −2x − 3 ↔ D3 ; y = (4/3)x − 3 ↔ D2 ; y = (1/2)x − 1/2 ↔ D1 ; f est continue en −1 et en 3.)

### Cours — Activités

**Fonctions affines par intervalles** (p.81)

- **Activité 4** (p.81) : f(x) = |2x − 4| − |x| sur ℝ. 1) exprimer f(x) sans le symbole de la valeur absolue ; 2) en déduire que sur chacun des intervalles ]−∞, 0], [0, 2] et [2, +∞[, f est une fonction affine ; 3) tracer la courbe de f dans (O, i⃗, j⃗). (complément du lecteur : −x + 4 ; −3x + 4 ; x − 4.)
- **Activité 5** (p.81, partie entière) : « Pour tout réel x, il existe un unique entier relatif n tel que : n ≤ x < n + 1. L'entier n s'appelle la partie entière de x et se note E(x). Exemple E(2,9) = 2, E(−1,3) = −2. » f(x) = x + E(x) sur [−2, 3[. 1) montrer que f est une fonction affine par intervalles ; 2) représenter f dans (O, i⃗, j⃗).
- **Activité 6** (p.81) : « Un automobiliste part de Gabes et se dirige vers Tunis distant de 405 km. De 0h à 3h, il roule à une vitesse moyenne de 75 km/h. De 3h à 4h l'automobiliste se repose à Kairouan. A partir de 4h, il roule à la vitesse moyenne de 100 km/h. » 1) à quelle heure arrive-t-il à Tunis ? 2) exprimer la distance f(t) à partir de Gabes en fonction du temps mis t ; 3) tracer la courbe de f. (complément du lecteur : 225 km à 3 h ; arrivée à 5,8 h = 5 h 48 min ; f(t) = 75t sur [0, 3], 225 sur [3, 4], 100t − 175 sur [4 ; 5,8].)

**Fonctions du second degré — Fonctions bicarrées** (p.82–85)

- **Activité 7** (p.82, optimisation) : « On souhaite construire une maison de forme rectangulaire dans l'angle droit d'un terrain triangulaire. On voudrait que l'aire de la surface au sol de la construction (partie hachurée) soit la plus grande possible. On pose a et x les dimensions de ce rectangle. » 1) ensemble D des valeurs possibles pour x ; 2) démontrer que a = 30 − (3/5)x ; 3) f(x) aire de la surface au sol : montrer que f(x) = −(3/5)x² + 30x ; 4) variations de f ; 5) aire maximale ; 6) x pour que l'aire soit de 360 m².
  - *Figure* : triangle rectangle, base 50 m, hauteur 30 m, angle droit en bas à droite ; rectangle inscrit dans l'angle droit, un sommet sur l'hypoténuse (x mesuré le long de la base ; non noté sur la figure). (complément du lecteur : maximum 375 m² pour x = 25 ; 360 m² pour x = 20 ou x = 30.)
- **Activité 8** (p.82) : f(x) = ax² + bx + c sur ℝ, a ≠ 0, courbe (C) dans (O, i⃗, j⃗). 1) a- tableau de variation suivant le signe de a ; b- en déduire que f admet un extremum absolu en −b/(2a). 2) a- vérifier que pour tout réel x, f(x) = a(x + b/(2a))² − (b² − 4ac)/(4a) ; b- repère R' = (S, i⃗, j⃗) avec S(−b/(2a), −(b² − 4ac)/(4a)) : équation cartésienne de (C) dans R' ; c- en déduire la nature de (C). (complément du lecteur : Y = aX².)
- **Activité 9** (p.83, axe de symétrie) : f(x) = x² − 6x + 4, Cf dans un repère **orthogonal** (O, i⃗, j⃗) ; montrer que Δ : x = 3 est un axe de symétrie pour Cf. 1) M(x, y), d'image M'(X, Y) par la symétrie orthogonale d'axe D [sic : lire Δ] : montrer que X = 6 − x et Y = y. 2) a) montrer que : • pour tout x de D_f, (6 – x) appartient aussi à D_f • pour tout x de D_f, f(6 – x) = f(x) ; b) conclure. 3) g(x) = √(x² − 4x) : a) domaine de définition ; b) montrer que la courbe de g admet dans un repère orthogonal la droite Δ : x = 2 comme axe de symétrie. (complément du lecteur : D_g = ]−∞, 0] ∪ [4, +∞[.)
  - *Figure* : parabole de sommet (3, −5), passant par A(0, 4) et (6, 4), axe Δ ; deux points symétriques d'abscisses 1,5 et 4,5 (ordonnée −2,75).
- **Activité 10** (p.84) : montrer que la droite (O, j⃗) est un axe de symétrie de (C) si et seulement si f est paire.
- **Activité 11** (p.84) : quart de cercle AB de centre O et de rayon 8 ; M point de l'arc AB, H projeté orthogonal de M sur [OB]. Déterminer les points M pour lesquels MA + MH est égal à un nombre réel positif m donné. 1) x = MA, y = MH. a- justifier que 0 ≤ x ≤ 8√2 ; b- K projeté orthogonal de M sur [OA] : montrer que KM² = 64 – y² et KA² = (8 – y)² ; c- montrer que y = −(1/16)x² + 8 ; d- exprimer MA + MH en fonction de x. 2) f(x) = −x²/16 + x + 8 sur [0, 8√2]. a- variations de f et courbe (C) dans un repère orthogonal ; b- solutions (si elles existent) de f(x) = m lorsque m = 10 puis lorsque m = 11,7 ; c- discuter graphiquement, selon m, l'existence et le nombre de solutions de f(x) = m.
  - *Figure* : O en bas à gauche, A à droite, B en haut, M sur l'arc, H sur [OB], K sur [OA]. (complément du lecteur : maximum f(8) = 12 ; f(0) = 8 ; f(8√2) = 8√2 ≈ 11,31 ; m = 10 : une solution 8 − 4√2 ; m = 11,7 : deux solutions 8 ± √4,8 ; aucune si m < 8 ou m > 12, une si 8 ≤ m < 8√2 ou m = 12, deux si 8√2 ≤ m < 12.)
- **Activité 12** (p.84–85, bicarrée) : f(x) = (1/2)x⁴ − x² − 1, (C) dans un repère orthogonal. 1) montrer que f est paire, interpréter graphiquement ; 2) variations de f sur [0, +∞[ ; 3) justifier que lim_{x→+∞} f(x)/x = +∞ (branche parabolique, voir encadré) ; 4) tracer (C) ; 5) a- discuter graphiquement, suivant le paramètre réel m, le nombre de solutions de f(x) = m ; b- résoudre graphiquement dans ℝ l'inéquation f(x) ≥ 3. (complément du lecteur : minimum −3/2 en ±1, maximum local −1 en 0 ; f(x) ≥ 3 ⇔ x ≤ −2 ou x ≥ 2.)
- **Activité 13** (p.85) : f(x) = x⁴ − 2x², (C) dans un repère orthonormé. 1) a- tableau de variation ; b- points d'intersection de (C) avec les axes ; c- tracer (C). 2) déduire de (C) la représentation graphique de : a) g(x) = |f(x)| ; b) f(x) = x⁴ − 2x² + 2 [sic : cette seconde fonction devrait porter un autre nom, h par exemple] ; c) k(x) = −f(x).

**Fonctions du troisième degré** (p.85–89)

- **Activité 14** (p.85, point d'inflexion) : f(x) = x³ − 3x², (C) dans un repère orthonormé. 1) tableau de variation ; 2) équation cartésienne de la tangente T à (C) au point A(1, −2) ; 3) a- vérifier que pour tout réel x, f(x) – (−3x + 1) = (x – 1)³ ; b- en déduire la position de (C) par rapport à T ; 4) a- branches infinies de (C) ; b- tracer T et (C) ; 5) a- dérivée seconde de f ; b- compléter un tableau (x : −∞, 1, +∞ ; signe de f''(x) ; position de (C) par rapport à T) ; c- que peut-on conjecturer ? (complément du lecteur : f''(x) = 6x − 6 ; (C) au-dessous de T sur ]−∞, 1[, au-dessus sur ]1, +∞[.)
- **Activité 15** (p.86) : tableur Excel — voir « Activités logiciel ».
- **Activité 16** (p.87, centre de symétrie) : f(x) = x³ – 3x² + 6x – 2 sur ℝ, courbe (C) dans un repère cartésien ; montrer que I(1, 2) est un centre de symétrie de (C). 1) M(x, y), d'image M'(x', y') par la symétrie centrale de centre I : montrer que x' = 2 − x et y' = 4 − y. 2) a) montrer que : • pour tout x de D_f, (2 – x) appartient aussi à D_f • pour tout x de D_f, f(2 – x) = 4 − f(x) ; b) conclure. 3) montrer que I est un point d'inflexion de (C). 4) montrer que la courbe de g(x) = (3x + 1)/(x + 2), définie sur ℝ – {−2}, a pour centre de symétrie J(−2 ; 3).
  - *Figure* : (C) strictement croissante, coupe (Oy) en (0, −2), passe par I(1, 2) ; M d'abscisse x ≈ 1,7.
- **Activité 17** (p.87) : (C) courbe de f dans un repère cartésien ; montrer que O(0, 0) est un centre de symétrie de (C) si et seulement si f est impaire.
- **Activité 18** (p.88) : (C) représente f(x) = ax³ + bx² + cx + d. 1) déterminer a, b, c et d. « Dans la suite, on suppose que : f(x) = 2x³ + x² − 4x + 1 ». 2) montrer que (C) possède un point d'inflexion que l'on précisera. 3) parabole (P) : y = −(4/3)x² + 4x + 1. a- coordonnées des points communs à (C) et (P) ; b- tracer (P) ; c- résoudre graphiquement f(x) ≤ P(x).
  - *Figure* : maximum local (−1, 4) avec tangente horizontale, (C) passe par (0, 1) et (1, 0), minimum ≈ −0,6 vers x ≈ 0,7. (complément du lecteur : inflexion (−1/6, 91/54) ; points communs d'abscisses −8/3, 0, 3/2, soit (−8/3, −517/27), (0, 1), (3/2, 4) ; f(x) ≤ P(x) ⇔ x ≤ −8/3 ou 0 ≤ x ≤ 3/2.)
- **Activité 19** (p.88) : f(x) = ax³ + bx² + cx + d, a ≠ 0, courbe (Γ) dans (O, i⃗, j⃗) ; repère (Ω, i⃗, j⃗) avec Ω(x₀, y₀) ∈ (Γ) tel que 3ax₀ + b = 0. 1) montrer qu'une équation cartésienne de (Γ) dans (Ω, i⃗, j⃗) est Y = aX³ + (3ax₀² + 2bx₀ + c)X. 2) g(X) = aX³ + (3ax₀² + 2bx₀ + c)X : a- montrer que g est impaire ; b- en déduire que Ω est centre de symétrie de (Γ) ; c- vérifier que x₀ est une solution de f''(x) = 0.
- **Activité 20** (p.88–89, fonctions associées) : (C) représente, dans un repère orthonormé, une fonction f définie sur [−2, 3]. 1) a- signe de f(x) par lecture graphique ; b- représenter g : x ↦ |f(x)| ; c- représenter −f : x ↦ −f(x). 2) h_k : x ↦ f(x) + k, k réel, courbe (Γ_k) : a- montrer que (Γ_k) est l'image de (C) par la translation de vecteur k.j⃗ ; b- tracer (Γ₋₂). 3) F(x) = f(|x|) : a- domaine de définition de F ; b- montrer que F est paire ; c- déduire la représentation graphique de F.
  - *Figure* : (C) part de (−2, 0), maximum ≈ 2 vers x ≈ −1,1, passe par (0, 0), minimum ≈ −4,1 vers x ≈ 1,8, finit en (3, 0) (lu sur la figure). (complément du lecteur : compatible avec f(x) = (1/2)x(x + 2)(x − 3) ; f ≥ 0 sur [−2, 0], f ≤ 0 sur [0, 3] ; D_F = [−3, 3].)

**Fonctions de type x ↦ (ax + b)/(cx + d), c ≠ 0** (p.89–90)

- **Activité 21** (p.89) : f(x) = −(3x + 5)/(x + 2) sur ]−∞ ; −2[ ∪ ]−2 ; +∞[, (C) dans un repère orthonormé. 1) a- limites aux bornes de l'ensemble de définition ; b- asymptotes à (C) ; 2) tableau de variation ; 3) équation de la tangente T à (C) au point A d'abscisse −1. (complément du lecteur : asymptotes x = −2 et y = −3 ; f'(x) = −1/(x + 2)² ; T : y = −x − 3.)
- **Activité 22** (p.89) : (C) d'équation y = (ax + b)/(cx + d), c ≠ 0, dans un repère cartésien ; montrer que les droites D : x = −d/c et y = a/c sont des asymptotes à (C). (complément du lecteur : il faut aussi ad − bc ≠ 0, condition non imprimée ; sinon la fonction est constante sur son domaine et x = −d/c n'est pas asymptote.)
- **Activité 23** (p.90) : (C) courbe de f dans un repère orthonormé ; lim_{x→+∞} f(x) = b (b ∈ ℝ) ; D : y = b. 1) que représente D pour (C) ? 2) M(x, f(x)) ∈ (C), N projeté orthogonal de M sur D : a- coordonnées de N ; b- en déduire que MN = |f(x) − b| ; c- montrer que lim_{x→+∞} MN = 0, interpréter graphiquement. *Figure* : courbe décroissante sur ]0, +∞[, au-dessus de D (y = b ≈ 1,5), MN vertical.
- **Activité 24** (p.90) : lim_{x→a⁺} f(x) = +∞ ; D : x = a. Questions numérotées « 3) » et « 4) » [sic : lire 1) et 2)] : que représente D pour (C) ? M(x, f(x)) ∈ (C), N projeté orthogonal de M sur D : a- coordonnées de N ; b- en déduire que MN = |x − a| ; c- « Déterminer lim_{x→+∞} MN » [sic : lire lim_{x→a⁺} MN, qui vaut 0 ; lim_{x→+∞} MN = +∞], interpréter graphiquement. *Figure* : courbe décroissante à droite de D (a ≈ 1,5), MN horizontal.
- **Activité 25** (p.90, lecture graphique) : (C) donnée ; a) domaine de définition de f ; b) limites de f aux bornes de son domaine. *Figure* : asymptote verticale x = 2, asymptote horizontale y = 1 ; branche gauche croissante, passant par (0, 2) ; branche droite décroissante ; (C) au-dessus de y = 1 (lu sur la figure). (complément du lecteur : compatible avec f(x) = 1 + 4/(x − 2)² ; D_f = ℝ∖{2} ; limite 1 en ±∞, +∞ en 2⁻ et 2⁺.)

**Fonctions de type x ↦ (ax² + bx + c)/(a'x + b'), a ≠ 0 et a' ≠ 0** (p.91–92)

- **Activité 26** (p.91) : f(x) = (−x² + x + 7)/(x + 2) sur ]−2 ; +∞[, C dans un repère orthonormé. 1) vérifier que pour tout x de ]−2 ; +∞[, f(x) = −x + 3 + 1/(x + 2) ; 2) calculer lim_{x→−2⁺} f(x), interpréter graphiquement ; 3) tableau de variation ; 4) D : y = −x + 3, M ∈ (C) d'abscisse x, N ∈ D de même abscisse, g(x) = f(x) − (−x + 3) : a- montrer que MN = |g(x)| ; b- calculer lim_{x→+∞} MN, « Que peut-on conjecturer concernant la courbe (C) et la droite D ? » ; c- signe de g(x), position de (C) par rapport à D ; d- tracer (C) et D. (complément du lecteur : f'(x) = −1 − 1/(x + 2)² < 0 ; (C) au-dessus de D.)
- **Activité 26** [sic : lire 27] (p.91) : f(x) = (x² − 2x + 3)/(x − 1), (C) dans (O, i⃗, j⃗). 1) a- déterminer a, b et c tels que f(x) = ax + b + c/(x − 1) ; b- asymptotes de (C) ; 2) tableau de variation ; 3) a- montrer que Ω(1, 0) est un centre de symétrie de (C) ; b- tracer (C). (complément du lecteur : f(x) = x − 1 + 2/(x − 1) ; asymptotes x = 1 et y = x − 1 ; maximum local −2√2 en 1 − √2, minimum local 2√2 en 1 + √2.)

**Fonctions de type x ↦ (ax² + bx + c)/(a'x² + b'x + c'), a' ≠ 0** (p.92–93)

- **Activité 28** (p.92) : f(x) = (3x² − 4x + 3)/(x² − x + 1), (C) dans un repère orthonormé. 1) domaine de définition ; 2) montrer que f est dérivable sur son domaine et que f'(x) = (x² − 1)/(x² − x + 1)² ; 3) limites aux bornes, interprétation géométrique ; 4) a- tableau de variation, tracer (C) ; b- montrer, en utilisant le tableau de variation, que pour tout réel x, 2 ≤ (3x² − 4x + 3)/(x² − x + 1) ≤ 10/3. (complément du lecteur : f(−1) = 10/3, f(1) = 2, asymptote y = 3 ; dérivée vérifiée.)
- **Activité 29** (p.92) : f(x) = (x² − 1)/(x − 2)² sur ℝ∖{2}. 1) a- calculer lim_{x→2} f(x), interpréter ; b- montrer que Δ : y = 1 est une asymptote à (C) ; 2) montrer que f est dérivable sur ℝ∖{2} et que f'(x) = 2(x − 2)(1 − 2x)/(x − 2)⁴ ; 3) a- points d'intersection de (C) avec les axes ; b- tracer (C) ; 4) (C') image de (C) par la symétrie orthogonale d'axe Δ : y = 1 ; définir la fonction g dont la représentation est (C'). (complément du lecteur : minimum f(1/2) = −1/3 ; (−1, 0), (1, 0), (0, −1/4) ; g(x) = 2 − f(x) = (x² − 8x + 9)/(x − 2)².)
- **Activité 30** (p.93, lecture graphique) : f(x) = (ax² + bx + c)/(x² + b'x + c'). 1) déterminer a, b, c, b' et c' ; 2) tableau de variation à partir de la courbe. *Figure* : asymptotes x = −1, x = 2, y = 2 ; (C) coupe (Ox) en −3 et 1, (Oy) en 3 ; f décroissante sur chacun des trois intervalles. (complément du lecteur : f(x) = (2x² + 4x − 6)/(x² − x − 2).)

**Fonctions de type x ↦ √(ax + b)** (p.93)

- **Activité 31** (p.93) : f(x) = √(3x + 1) sur [−1/3, +∞[, (C) dans un repère orthonormé. 1) montrer que lim_{x→(−1/3)⁺} [f(x)/(x + 1/3)] = +∞, interpréter graphiquement ; 2) a- montrer que f est dérivable sur ]−1/3, +∞[ et que pour tout x > −1/3, f'(x) = 3/(2√(3x + 1)) ; b- tableau de variation ; 3) a- montrer que lim_{x→+∞} f(x)/x = 0 ; « On interprète ce résultat en disant que : **(C) admet au voisinage de +∞ une branche parabolique de direction celle de (O, i⃗)** » ; b- tracer (C).
- **Activité 32** (p.93) : résoudre graphiquement dans [0, +∞[ l'équation (E) : x⁶ − x − 1 = 0. 1) vérifier que (E) est équivalente à x³ = √(x + 1) ; 2) a) variations de f(x) = x³ et g(x) = √(x + 1) sur [0, +∞[ ; b) tracer leurs courbes dans un même repère ; 3) « Placer les points de (Cf) d'abscisses 1, 2 et 1, 25 [lire 1,2 et 1,25]. En déduire une valeur approchée de la solution dans [0, +∞[, de l'équation (E). » (complément du lecteur : la solution est ≈ 1,135 ; elle n'est donc pas entre 1,2 et 1,25.)

### Cours — Définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Partie entière** (p.81, dans l'activité 5) — « Pour tout réel x, il existe un unique entier relatif n tel que : n ≤ x < n + 1. L'entier n s'appelle la partie entière de x et se note E(x). »

> **Encadré bleu** (p.82) — « La courbe P d'équation : y = ax² + bx + c, a ≠ 0 est une parabole de sommet S(−b/(2a), −(b² − 4ac)/(4a)) »

> **Remarque** (p.83) — « Soit P la parabole d'équation : y = ax² + bx + c, a ≠ 0 et S(−b/(2a), −(b² − 4ac)/(4a)) son sommet. » Légendes des deux figures : « Si a > 0 la concavité de P est dirigée vers le haut » (sommet (2, −2), coupe (Oy) en 2) ; « Si a < 0 la concavité de P est dirigée vers le bas » (sommet (2, 2), coupe (Oy) en −2).

> **Théorème (axe de symétrie)** (p.83) — « Le plan étant muni d'un repère orthogonal. La droite D d'équation x = a est axe de symétrie de la courbe (C) d'une fonction f si, et seulement si pour tout x de D_f, 2a – x appartient à D_f et f(2a – x) = f(x). »

> **Encadré bleu (branche parabolique)** (p.84) — « Si lim_{x→+∞} f(x) = ∞ et lim_{x→+∞} f(x)/x = ∞ On dit que (C) admet au voisinage de + ∞, une branche parabolique de direction celle de l'axe des ordonnées. » (phrase de conclusion répétée p.85)

> **Encadré bleu** (p.85, sur l'activité 14) — « La courbe (C) coupe sa tangente T au point A. A s'appelle un point d'inflexion »

> **Définition** (p.86) — « Le point où une courbe traverse sa tangente s'appelle un point d'inflexion. »

> **Théorème** (p.86) — « Soit a un réel et f une fonction deux fois dérivable sur un intervalle ouvert de centre a. Si f'' s'annule en changeant de signe en a alors le point I(a, f(a)) est un point d'inflexion de la courbe de f »

> **Théorème (centre de symétrie)** (p.87) — « Le plan étant muni d'un repère cartésien. Le point I(a, b) est un centre de symétrie de la courbe (C) d'équation y = f(x) si, et seulement si, pour tout x de D_f, 2a – x appartient à D_f et f(2a – x) = 2b − f(x). »

> **Définition** (p.89) — « **Asymptote parallèle à l'axe des ordonnées** On dit que la droite D d'équation x = a est asymptote à la courbe représentative de la fonction f lorsque l'une des quatre conditions suivantes est vérifiée : lim_{x→a⁺} f(x) = +∞, lim_{x→a⁻} f(x) = +∞, lim_{x→a⁺} f(x) = −∞, lim_{x→a⁻} f(x) = −∞. **Asymptote parallèle à l'axe des abscisses** On dit que la droite D d'équation y = b est asymptote à la courbe représentative de la fonction f au voisinage de +∞ (respectivement au voisinage de −∞) lorsque lim_{x→+∞} f(x) = b (respectivement lim_{x→−∞} f(x) = b) »

> **Définition (asymptote oblique)** (p.91) — « On dit que la droite Δ : y = ax + b est une asymptote à la courbe représentative d'une fonction f au voisinage de + ∞ (respectivement de − ∞) lorsque : lim_{x→+∞} f(x) − (ax + b) = 0 (respectivement lim_{x→−∞} f(x) − (ax + b) = 0) »

> **Encadré bleu** (p.92) — « • D'une façon générale si f(x) peut s'écrire sous la forme f(x) = ax + b + φ(x) avec lim_{x→±∞} φ(x) = 0 alors la courbe représentative (C) de f admet la droite D : y = ax + b comme asymptote. • Le signe de φ(x) = f(x) – (ax + b) détermine la position de (C) par rapport à D. »

> **Branche parabolique de direction (O, i⃗)** (p.93, en gras dans l'activité 31) — « (C) admet au voisinage de +∞ une branche parabolique de direction celle de (O, i⃗) » (lorsque lim_{x→+∞} f(x)/x = 0 ; énoncé complet au résumé p.94).

⚠️ Le lien entre le signe de f' et le sens de variation, utilisé dans presque toutes les activités, n'est énoncé ni ici ni au chapitre 4.

### Exemples et exercices résolus

Aucun : le chapitre ne contient ni exemple rédigé ni exercice résolu. Tous les résultats donnés plus haut sont des compléments du lecteur, sauf les formules « montrer que » imprimées, toutes vérifiées.

### Activités calculatrice / logiciel

- **Activité 15** (p.86, Excel) : tableau de valeurs de f(x) = x³ − 3x² + 1. « Dans la colonne 1, on voudrait des valeurs de x comprises entre 1 et 3 [sic : lire −1 et 3], avec un pas de 0,1, et dans la colonne 2 leurs images par f. » • −1 dans la cellule A2 • =A2+0,1 en A3 • recopier vers le bas jusqu'à la valeur 3 • =A2^3 − 3*A2^2 + 1 en B2 • recopier vers le bas. Représentation sur [−1, 3] : sélectionner les valeurs, menu « Insertion – Graphique », « Nuages de points », sous-type « Nuage de points avec lissage sans marquage des données », « Terminer ». Questions : conjecture sur les variations de f sur [−1, 3] ? nombre de solutions de f(x) = 0 dans [−1, 3] ? encadrement de ces solutions à 1 près grâce au graphique, puis à 10⁻¹ près grâce au tableau ; en modifiant la valeur initiale et le pas, encadrement à 10⁻² près.
  - *Copie d'écran* : f(−1) = −3 ; f(−0,9) = −2,159 ; f(−0,8) = −1,432 (vérifié). (complément du lecteur : trois solutions, ≈ −0,532 ; 0,653 ; 2,879.)

### Résumé du chapitre (VERBATIM, p.94–95)

> **Branches paraboliques** — « • Si lim_{x→+∞} f(x) = ±∞ et lim_{x→+∞} f(x)/x = ±∞ On dit que (C) admet au voisinage de + ∞, une branche parabolique de direction celle de l'axe des ordonnées. • Si lim_{x→−∞} f(x) = ±∞ et lim_{x→−∞} f(x)/x = ±∞ On dit que (C) admet au voisinage de − ∞, une branche parabolique de direction celle de l'axe des ordonnées. • Si lim_{x→+∞} f(x) = ±∞ et lim_{x→+∞} f(x)/x = 0 On interprète ce résultat en disant que (C) admet au voisinage de +∞ une branche parabolique de direction celle de (O, i⃗) • Si lim_{x→−∞} f(x) = ±∞ et lim_{x→−∞} f(x)/x = 0 On interprète ce résultat en disant que (C) admet au voisinage de −∞ une branche parabolique de direction celle de (O, i⃗) »

> **Asymptotes verticales** — « On dit que la droite Δ d'équation x = a est une asymptote à la courbe représentative de la fonction f dans l'un des quatre cas suivants : lim_{x→a⁺} f(x) = +∞, lim_{x→a⁺} f(x) = −∞, lim_{x→a⁻} f(x) = +∞, lim_{x→a⁻} f(x) = −∞ »

> **Asymptotes horizontales** — « On dit que la droite Δ d'équation y = b est une asymptote à la courbe représentative de la fonction f au voisinage de +∞ (respectivement de −∞) lorsque lim_{x→+∞} f(x) = b (respectivement lim_{x→−∞} f(x) = b) »

> **Asymptotes obliques** — « On dit que la droite Δ : y = ax + b est une asymptote à la courbe représentative d'une fonction f au voisinage de + ∞ (respectivement de − ∞) lorsque lim_{x→+∞} f(x) − (ax + b) = 0 (respectivement lim_{x→−∞} f(x) − (ax + b) = 0) »

> **Axe de symétrie** — « Le plan étant muni d'un repère **orthogonal**, la droite Δ d'équation x = a est un axe de symétrie de la courbe (C) d'équation y = f(x) si, et seulement si, pour tout x de D_f, 2a – x appartient à D_f et f(2a – x) = f(x). »

> **Centre de symétrie** — « Le plan étant muni d'un repère quelconque, le point I(a, b) est un centre de symétrie de la courbe (C) d'équation y = f(x) si, et seulement si, pour tout x de D_f, : 2a – x appartient à D_f et f(2a – x) = 2b – f(x). »

> **Point d'inflexion** — « Soit a un réel et f une fonction deux fois dérivable sur un intervalle ouvert de centre a. Si f'' s'annule en changeant de signe en a alors le point I(a, f(a)) est un point d'inflexion de la courbe de f » (identique au théorème p.86)

### Exercices et problèmes (p.96–99)

- **1** (p.96) : 1) par lecture graphique, équation cartésienne de chacune des droites « (AB) et (CD) » [sic : la figure les nomme (D) et (D'), sans points A, B, C, D] ; 2) coordonnées de leur point d'intersection I. *Figure* : (D) passe par (−2, 0), (0, 1), (2, 2) ; (D') par (−1, 2), (3, 0). (complément du lecteur : y = x/2 + 1 ; y = −x/2 + 3/2 ; I(1/2, 5/4).)
- **2** (p.96) : droite D graduée, A et B d'abscisses 0 et 3 ; à tout point M d'abscisse x ∈ ℝ on associe f(x) = MA + 2MB. 1) calculer f(2), f(4) et f(−1) ; 2) établir que f(x) = |x| + 2|x − 3| ; 3) montrer que f est une fonction affine par intervalles ; 4) a- représenter f ; b- déterminer graphiquement les points M de D tels que MA + 2MB = 9. (complément du lecteur : 4, 6, 9 ; x = −1 ou x = 5.)
- **3** (p.96) : f_m(x) = (m − 1)x² + 2mx + 1 − 3m sur ℝ, m paramètre réel, courbe (C_m) dans un repère orthonormé. a) montrer que les courbes (C_m) passent par deux points fixes A et B, coordonnées ; b) sens de variation de f_m selon m (un tableau par cas) ; c) construire sur un même graphique C₁ et C₋₁. (complément du lecteur : (1, 0) et (−3, −8).)
- **4** (p.96) : étudier et représenter :
  1) −2x² + 3x + 5 ; 2) |−2x² + 4x| ; 3) x² − 3|x| + 2 ; 4) −(1/4)x⁴ + x² ; 5) 9x⁴ − 8x² − 1 ; 6) |x² − 4|(x² + 3) ; 7) −(1/3)x³ + x² − 3x + 1 ; 8) −(1/3)x³ + x² − 3x + 1 [sic : doublon du 7] ; 9) f(x) = −3x⁴ + 4x² si x ≤ −1, 2x² + x si −1 < x ≤ 2, x³/3 − 2x² + 16/3 si x > 2 ; 10) (2x + 1)²/(x − 3) ; 11) 2x − 2/|x − 1| ; 12) (x² − 3x − 4)/(x − 2)² ; 13) (x² − 1)/(x² − 4) ; 14) 2/(x² − 5x + 4) ; 15) (−x² + |x|)/(x² − x + 1).
  (complément du lecteur : la fonction 9 est continue en −1 (valeur 1) mais pas en 2 : f(2) = 10, limite à droite 0.)
- **5** (p.97, « d'après « Omar El Khayam » ») : f(x) = x³ + ax² + bx + c, (C) dans un repère orthonormé. 1) déterminer a, b et c sachant que : f admet un extremum en 1, un extremum en −1, et que la tangente à (C) au point d'abscisse 0 passe par A(2, −4). 2) g(x) = x³ – 3x + 2 : a- tableau de variation ; b- extrema de g et leur nature ; c- tracer la courbe de g dans le repère « (O, i⃗ » [sic : repère tronqué, lire (O, i⃗, j⃗)]. 3) h(x) = g(x) si x > 0 ; h(x) = (x + 2)/(x + 1) si x ≤ 0 : a- D_h ; b- montrer que h est continue sur son domaine de définition ; c- étudier la dérivabilité de h « au point O » (en 0), interpréter graphiquement ; d- tableau de variation de h ; e- tracer la courbe de h. (complément du lecteur : a = 0, b = −3, c = 2, donc f = g ; D_h = ℝ∖{−1} ; h'_d(0) = −3, h'_g(0) = −1.)
- **6** (p.97) : f(x) = 1 − x + 1/x sur ]−∞, 0[ ∪ ]0, +∞[, (C) dans un repère orthonormé. 1) a- prouver que (C) admet une asymptote Δ : y = 1 – x ; b- position de (C) par rapport à Δ. 2) a- variations de f, tracer Δ et (C) ; b- discuter suivant m le nombre de solutions de f(x) = m. 3) la droite y = m coupe (C) en deux points distincts M₁ et M₂ d'abscisses x₁ et x₂ ; H₁ et H₂ points de l'axe des abscisses de mêmes abscisses. a- prouver que x₁ et x₂ sont solutions de x² − (1 − m)x − 1 = 0 ; b- vérifier que H₁H₂² = (x₂ − x₁)² = (x₂ + x₁)² – 4x₁x₂ et déduire H₁H₂² en fonction de m. 4) Γ_m cercle de diamètre [H₁H₂] : a- vérifier que son centre a pour abscisse (1 − m)/2 et que son rayon r est tel que r² = 1 + (1 − m)²/4 ; b- en déduire que x² + y² – (1 − m)x − 1 = 0 est une équation de Γ_m. 5) construire Γ_m pour m = 1, m = 2 et m = 3. Que remarque-t-on ? Le prouver. (complément du lecteur : H₁H₂² = (1 − m)² + 4 ; tous les cercles passent par (0, 1) et (0, −1).)
- **7** (p.97–98) : f(x) = 2x(x − 1)/(2x − 1), (C) dans un repère orthonormé. 1) a- variations de f ; b- montrer que la droite y = x − 1/2 est une asymptote à (C) ; c- montrer que Ω(1/2, 0) est un centre de symétrie de (C) ; d- tracer (C). 2) g(x) = 2(x² − |x|)/(2|x| − 1), courbe (C') : la tracer à l'aide de (C) en justifiant. 3) D_m droite de coefficient directeur m passant par A(1/2, 0), m ∈ ℝ : a- discuter suivant m le nombre de points d'intersection de (C) et D_m ; b- utiliser le graphique pour discuter suivant m le nombre de racines dans [0, π] de l'équation 4(m − 1)sin²θ + 4(m − 1)cosθ − 5m + 4 = 0. (complément du lecteur : g(x) = f(|x|) ; a- deux points si m < 1, aucun si m ≥ 1 ; b- avec x = cos θ ∈ [−1, 1], (1 − m)(2x − 1)² = 1 : deux racines si m ≤ 0, une si 0 < m ≤ 8/9, aucune si m > 8/9.)
- **8** (p.98) : f(x) = (x² + 3x + 3)/(x + 2) si x < 0 ; f(x) = x³ − 3x + 3/2 si x ≥ 0 ; (Cf) dans un repère orthonormé. 1°) D_f ; 2°) continuité de f en 0 ; 3°) trois réels a, b et c tels que pour x < 0, f(x) = ax + b + c/(x + 2) ; en déduire que D : y = x + 1 est une asymptote à (Cf) ; 4) montrer que (Cf) admet au point A(0, 3/2) deux demi-tangentes, équations ; 5) tableau de variation ; 6) tracer (Cf) ; 7) discuter suivant m le nombre de solutions de f(x) = m ; 8) g(x) = −x³ + 3x + 3/2 si x < 0 ; g(x) = (x² − 3x + 3)/(x − 2) si x ≥ 0 [sic : lire (x² − 3x + 3)/(2 − x) ; avec le dénominateur imprimé, g(x) = −f(−x) pour x ≥ 0 et la question b n'aboutit pas] : a- comparer f(−x) et g(x) ; b- en déduire une application simple qui transforme (Cf) en (Cg) ; c- tracer (Cg) dans le même repère. (complément du lecteur : D_f = ℝ∖{−2} ; f(x) = x + 1 + 1/(x + 2) ; demi-tangentes y = (3/4)x + 3/2 à gauche, y = −3x + 3/2 à droite ; énoncé corrigé : g(x) = f(−x), symétrie d'axe (Oy).)
- **9** (p.98–99) : f(x) = (−x³ + 5x)/(x² + 3) sur ℝ, C dans un repère orthonormé d'unité 1 cm. 1. a) déterminer a et b tels que f(x) = ax + bx/(x² + 3) ; b) montrer que f est impaire, conséquence pour C. 2. a) montrer que f'(x) = (1 − x²)(x² + 15)/(x² + 3)² ; b) variations de f. 3. équation de la tangente T à C à l'origine. 4. D : y = −x : a) position de C relativement à D ; b) montrer que pour tout x non nul f(x) + x = 8/[x(1 + 3/x²)] ; en déduire la limite de f(x) + x en +∞ ; que peut-on en conclure pour C ? 5. tracer D, T et C sur un même graphique (préciser les points d'intersection de C avec l'axe des abscisses). (complément du lecteur : a = −1, b = 8 ; T : y = (5/3)x ; abscisses 0, ±√5 ; dérivée vérifiée.)
- **10** (p.99) : f(x) = (4x² − 8x)/(x² − 2x − 3) pour x ≠ −1 et x ≠ 3, (C) dans un repère orthonormé (unité 1 cm). 1) a, b et c tels que f(x) = a + b/(x + 1) + c/(x − 3) ; 2) limites de f ; 3) variations et tableau ; 4) calculer pour tout a (différent de 2 et −2) f(1 + a) et f(1 – a), que peut-on en conclure ? 5) a) équation de la tangente (T) à (C) au point d'abscisse 5 ; b) vérifier que pour tout x ≠ −1 et x ≠ 3, f(x) − (25 − 2x)/3 = (x − 5)²(2x + 3)/[3(x² − 2x − 3)] ; c) en déduire les coordonnées des points d'intersection de (T) et (C) et la position de (C) par rapport à (T) ; 6) construire (T) et (C). (complément du lecteur : a = 4, b = −3, c = 3 ; f(1 ± a) = 4 + 12/(a² − 4), axe x = 1 ; T : y = (25 − 2x)/3 ; points (5, 5) et (−3/2, 28/3) ; identité vérifiée.)

### Math et culture

Rubrique absente : le chapitre se termine p.99 par l'exercice 10 et le chapitre 6 commence p.100.
Seules références historiques : l'épigraphe de Senghor (p.79) et la mention « d'après « Omar El Khayam » » de l'exercice 5 (p.97).

### Vocabulaire et notations du manuel

- **Vocabulaire** : fonction affine par intervalles ; partie entière ; fonction polynôme du second degré, du troisième degré ; fonction bicarrée ; tableau de variation ; extremum absolu, maximum, minimum ; parabole, sommet, concavité dirigée vers le haut / le bas ; branches infinies ; branche parabolique de direction celle de l'axe des ordonnées, ou celle de (O, i⃗) ; asymptote parallèle à l'axe des ordonnées (verticale), à l'axe des abscisses (horizontale), oblique ; axe de symétrie, centre de symétrie ; point d'inflexion ; discuter suivant le paramètre m ; courbe déduite d'une autre.
- **Notations** : E(x) ; D_f ; courbes (C), (Cf), (Cg), (Γ), (Γ_k), (C_m) ; repère (O, i⃗, j⃗), dit orthogonal, orthonormé, cartésien ou quelconque ; changement d'origine (S, i⃗, j⃗), (Ω, i⃗, j⃗), nouvelles coordonnées X, Y ; f'' ; limites avec ±∞ groupés (« = ±∞ », « x→±∞ ») ; ℝ – {−2} ou ℝ∖{2} ; droites Δ : y = ax + b ; paramètre m ; axes notés (O, i⃗) et (O, j⃗).

### Bornes de scope

- ✅ INCLUS : étude complète (domaine, limites, dérivée, tableau de variation, branches infinies, tracé) des fonctions affines par intervalles (dont valeur absolue et partie entière), du second degré, bicarrées, du troisième degré, (ax + b)/(cx + d), (ax² + bx + c)/(a'x + b'), (ax² + bx + c)/(a'x² + b'x + c'), √(ax + b) ; axe et centre de symétrie ; point d'inflexion par f'' ; asymptotes verticale, horizontale, oblique et position relative ; branches paraboliques de direction (O, i⃗) ou (O, j⃗) ; courbes déduites (|f|, −f, f + k, f(|x|), f(−x) en exercice) ; résolution et discussion graphiques de f(x) = m et d'inéquations ; fonctions par morceaux (exercices) ; problèmes d'optimisation.
- ⛔ EXCLU : fonctions circulaires (chapitre 6) ; √ d'une expression non affine (sauf domaine et symétrie de √(x² − 4x), act. 9) ; branche parabolique de direction y = ax et recherche de l'asymptote oblique par lim f(x)/x puis lim [f(x) − ax] (le manuel passe par l'écriture ax + b + φ(x)) ; définition de la convexité ; théorème « signe de f' ⇒ sens de variation », employé mais non énoncé dans les chapitres 4 et 5 ; fonctions réciproques, logarithme, exponentielle.

### Sondage et incertitudes

- Pages lues sur image : 79 à 99, toutes ; agrandissements pour des figures ou formules des p.79, 80, 83, 88, 90, 93, 96 et 98.
- Erreurs `[sic]` : p.79 (c pour c' au dénominateur ; flèche ↦ imprimée « a ») ; p.83 (axe D pour Δ) ; p.85 (act. 13 b, nom f réutilisé) ; p.86 (« entre 1 et 3 » pour −1 et 3) ; p.90 (act. 24 : limite en +∞ pour a⁺, questions numérotées 3 et 4) ; p.91 (activité 26 en double, 27 manquante) ; p.96 (ex. 1, droites (AB), (CD) absentes de la figure ; ex. 4, item 8 identique au 7) ; p.97 (ex. 5, repère tronqué) ; p.98 (ex. 8, dénominateur x − 2 pour 2 − x).
- À manier avec prudence : act. 22 (condition ad − bc ≠ 0 omise) ; act. 32 (les abscisses 1,2 et 1,25 n'encadrent pas la solution ≈ 1,135) ; act. 2 (coefficients seulement approchés, figure imprécise).
- Aucun `[?]`.
