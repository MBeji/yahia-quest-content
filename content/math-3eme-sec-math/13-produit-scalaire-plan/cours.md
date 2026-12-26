# 🎯 Produit scalaire dans le plan

> 💡 « Un seul nombre suffit pour savoir si deux directions se coupent à angle droit. »

En deuxième année, tu as additionné des vecteurs et calculé des normes. Ici, tu **multiplies** deux vecteurs : le résultat est un réel. Dans tout ce chapitre, les angles sont **géométriques** (non orientés), compris entre 0 et π. La norme de u⃗ se note ‖u⃗‖.

## ✳️ Définir le produit scalaire

Deux cordes partent d'un même piquet O. L'une mesure 4, l'autre 3, et elles font un angle de 60°.
Comment résumer en un seul nombre les deux longueurs et leur ouverture ?

::: definition
Soit u⃗ et v⃗ deux vecteurs et O, A, B des points tels que u⃗ = OA⃗ et v⃗ = OB⃗. Le **produit scalaire** u⃗.v⃗ est le réel défini par :

- u⃗.v⃗ = OA × OB × cos AÔB, si u⃗ et v⃗ sont non nuls ;
- u⃗.v⃗ = 0, si u⃗ ou v⃗ est nul.
:::

Le point O peut être choisi librement : l'angle AÔB ne change pas. Comme cos 0 = 1, on a toujours **u⃗.u⃗ = ‖u⃗‖²**. Pour des vecteurs non nuls, u⃗.v⃗ est positif si l'angle est aigu, négatif s'il est obtus.

::: figure Deux vecteurs de même origine O : on lit leurs longueurs et l'angle entre eux
<svg viewBox="0 0 260 180"><title>Triangle formé par O, A et B avec l'angle AOB de 60 degrés</title><line x1="40.0" y1="150.0" x2="220.0" y2="150.0" stroke="#0f172a" stroke-width="2"/><line x1="40.0" y1="150.0" x2="107.5" y2="33.1" stroke="#0f172a" stroke-width="2"/><line x1="220.0" y1="150.0" x2="107.5" y2="33.1" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M 64.0 150.0 A 24 24 0 0 0 52.0 129.2" fill="none" stroke="#0f6e56" stroke-width="1.5"/><circle cx="40.0" cy="150.0" r="3" fill="#0f172a"/><circle cx="220.0" cy="150.0" r="3" fill="#0f172a"/><circle cx="107.5" cy="33.1" r="3" fill="#0f172a"/><text x="28.0" y="162.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="232.0" y="162.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="107.5" y="24.1" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="130.0" y="169.0" font-size="13" fill="#0f172a" text-anchor="middle">OA = 4</text><text x="46.0" y="88.0" font-size="13" fill="#0f172a" text-anchor="middle">OB = 3</text><text x="82.0" y="134.0" font-size="13" fill="#0f6e56" text-anchor="middle">60°</text></svg>
:::

::: exemple Avec les deux cordes, puis avec une ouverture de 120°

1. OA = 4, OB = 3 et AÔB = 60° : OA⃗.OB⃗ = 4 × 3 × 1/2 = 6.
2. Si l'angle passe à 120°, cos 120° = −1/2 : le produit scalaire vaut −6.
3. Les longueurs sont les mêmes ; seul le signe indique que l'angle est devenu obtus.

:::

> ⚠️ Piège classique : lire l'angle entre deux vecteurs placés bout à bout. Pour AB⃗.BC⃗, l'angle n'est pas AB̂C : on écrit AB⃗.BC⃗ = −BA⃗.BC⃗.

::: retenir
u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos θ, où θ est l'angle des deux vecteurs ramenés à la même origine. Et u⃗.u⃗ = ‖u⃗‖².
:::

::: verifie À toi : retrouver l'angle
‖u⃗‖ = 3, ‖v⃗‖ = 2 et u⃗.v⃗ = −3. Quel est l'angle entre u⃗ et v⃗ ?

---

cos θ = −3/(3 × 2) = −1/2, donc θ = 2π/3.
:::

## 🔧 Calculer avec le produit scalaire

On connaît u⃗.u⃗ = 4 et u⃗.v⃗ = 3.
Peut-on calculer (2u⃗ − v⃗).u⃗ sans figure ?

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tous réels α et β :

- u⃗.v⃗ = v⃗.u⃗ ;
- (αu⃗).(βv⃗) = αβ (u⃗.v⃗) ;
- u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗.
:::

On développe donc comme avec des réels. La dernière égalité est ici **admise**.

::: exemple Développer sans figure

1. On distribue : (2u⃗ − v⃗).u⃗ = 2 (u⃗.u⃗) − v⃗.u⃗.
2. Par symétrie, v⃗.u⃗ = u⃗.v⃗ = 3.
3. On obtient 2 × 4 − 3 = 5.

:::

> ⚠️ Piège classique : écrire (u⃗.v⃗).w⃗ comme un nombre. u⃗.v⃗ est déjà un réel : on peut multiplier w⃗ par ce réel, mais le résultat est un vecteur.

::: retenir
Le produit scalaire est symétrique et se développe : les réels sortent, la somme se distribue.
:::

::: verifie À toi : un développement
Développer (u⃗ + v⃗).(u⃗ − v⃗).

---

u⃗.u⃗ − u⃗.v⃗ + v⃗.u⃗ − v⃗.v⃗ = ‖u⃗‖² − ‖v⃗‖².
:::

## 📏 Normes d'une somme et d'une différence

On connaît les longueurs OA = 2, OB = 3 et l'angle AÔB = 60°.
Quelle est la longueur AB ?

::: propriete
Pour tous vecteurs u⃗ et v⃗ :

- ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² + 2u⃗.v⃗ ;
- ‖u⃗ − v⃗‖² = ‖u⃗‖² + ‖v⃗‖² − 2u⃗.v⃗ ;
- ‖u⃗ + v⃗‖² + ‖u⃗ − v⃗‖² = 2(‖u⃗‖² + ‖v⃗‖²) (**règle du parallélogramme**).
:::

Avec u⃗ = OA⃗ et v⃗ = OB⃗, on a u⃗ − v⃗ = BA⃗. La deuxième égalité s'écrit : AB² = OA² + OB² − 2 OA × OB × cos AÔB.

::: figure Les diagonales du parallélogramme OACB sont OC, somme des deux côtés, et AB, leur différence
<svg viewBox="0 0 280 190"><title>Parallélogramme OACB avec ses deux diagonales</title><line x1="30.0" y1="160.0" x2="180.0" y2="160.0" stroke="#0f172a" stroke-width="2"/><line x1="180.0" y1="160.0" x2="230.0" y2="73.4" stroke="#0f172a" stroke-width="2"/><line x1="230.0" y1="73.4" x2="80.0" y2="73.4" stroke="#0f172a" stroke-width="2"/><line x1="80.0" y1="73.4" x2="30.0" y2="160.0" stroke="#0f172a" stroke-width="2"/><line x1="30.0" y1="160.0" x2="230.0" y2="73.4" stroke="#0f6e56" stroke-width="2"/><line x1="180.0" y1="160.0" x2="80.0" y2="73.4" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/><circle cx="30.0" cy="160.0" r="3" fill="#0f172a"/><circle cx="180.0" cy="160.0" r="3" fill="#0f172a"/><circle cx="230.0" cy="73.4" r="3" fill="#0f172a"/><circle cx="80.0" cy="73.4" r="3" fill="#0f172a"/><text x="20.0" y="172.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="186.0" y="176.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="241.0" y="69.4" font-size="13" fill="#0f172a" text-anchor="middle">C</text><text x="71.0" y="67.4" font-size="13" fill="#0f172a" text-anchor="middle">B</text></svg>
:::

::: exemple Les deux diagonales

1. u⃗.v⃗ = 2 × 3 × 1/2 = 3.
2. AB² = 4 + 9 − 6 = 7, donc AB = √7.
3. Avec C tel que OC⃗ = OA⃗ + OB⃗ : OC² = 4 + 9 + 6 = 19, donc OC = √19.

:::

> ⚠️ Piège classique : écrire ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖². Il manque le double produit 2u⃗.v⃗, sauf s'il est nul.

::: retenir
Développer une norme au carré fait apparaître 2u⃗.v⃗ : c'est le lien entre longueurs et produit scalaire.
:::

::: verifie À toi : une longueur
ABC est tel que AB = 3, AC = 5 et BÂC = 2π/3. Calculer BC.

---

AB⃗.AC⃗ = 3 × 5 × (−1/2) = −7,5. Donc BC² = 9 + 25 + 15 = 49 et BC = 7.
:::

## ⟂ Vecteurs orthogonaux

Dans un carré ABCD, I est le milieu de [CD] et J celui de [BC].
Les droites (AI) et (DJ) ont l'air de se couper à angle droit. Comment le prouver ?

::: definition
Deux vecteurs sont **orthogonaux** si leur produit scalaire est nul ; on note u⃗ ⊥ v⃗.
:::

::: propriete
Deux droites sont perpendiculaires si et seulement si le produit scalaire de leurs vecteurs directeurs est nul.
:::

Le vecteur nul est orthogonal à tous les vecteurs.

::: figure Les segments [AI] et [DJ] du carré se coupent à angle droit
<svg viewBox="0 0 250 210"><title>Carré ABCD, I milieu de [CD], J milieu de [BC] ; les droites (AI) et (DJ) sont perpendiculaires</title><line x1="50.0" y1="30.0" x2="200.0" y2="30.0" stroke="#0f172a" stroke-width="2"/><line x1="200.0" y1="30.0" x2="200.0" y2="180.0" stroke="#0f172a" stroke-width="2"/><line x1="200.0" y1="180.0" x2="50.0" y2="180.0" stroke="#0f172a" stroke-width="2"/><line x1="50.0" y1="180.0" x2="50.0" y2="30.0" stroke="#0f172a" stroke-width="2"/><line x1="50.0" y1="30.0" x2="125.0" y2="180.0" stroke="#0f6e56" stroke-width="2"/><line x1="50.0" y1="180.0" x2="200.0" y2="105.0" stroke="#0f6e56" stroke-width="2"/><polyline points="106.0,142.0 114.0,137.9 118.0,146.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="125.0" cy="180.0" r="3" fill="#0f172a"/><circle cx="200.0" cy="105.0" r="3" fill="#0f172a"/><text x="40.0" y="26.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="210.0" y="26.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="210.0" y="196.0" font-size="13" fill="#0f172a" text-anchor="middle">C</text><text x="40.0" y="196.0" font-size="13" fill="#0f172a" text-anchor="middle">D</text><text x="125.0" y="198.0" font-size="13" fill="#0f172a" text-anchor="middle">I</text><text x="214.0" y="109.0" font-size="13" fill="#0f172a" text-anchor="middle">J</text></svg>
:::

::: exemple La preuve dans le carré

1. AI⃗ = AD⃗ + (1/2)AB⃗ et DJ⃗ = AB⃗ − (1/2)AD⃗.
2. AB⃗.AD⃗ = 0 car les côtés sont perpendiculaires.
3. AI⃗.DJ⃗ = −(1/2)AD² + (1/2)AB² = 0, car AB = AD.
4. Donc (AI) ⊥ (DJ).

:::

En développant, on obtient un autre résultat utile. Pour quatre points quelconques A, B, C, H : **HA⃗.BC⃗ + HB⃗.CA⃗ + HC⃗.AB⃗ = 0**. Si H est sur les hauteurs issues de A et de B, les deux premiers termes sont nuls, donc le troisième aussi : les trois hauteurs d'un triangle sont **concourantes**.

> ⚠️ Piège classique : croire que u⃗.v⃗ = 0 oblige l'un des deux vecteurs à être nul. Deux vecteurs non nuls perpendiculaires ont un produit scalaire nul.

::: retenir
Pour prouver une perpendicularité : décomposer les deux vecteurs sur une base commode, puis montrer que le produit scalaire est nul.
:::

::: verifie À toi : un losange
ABCD est un parallélogramme tel que AB = AD. Que vaut AC⃗.BD⃗ ?

---

(AB⃗ + AD⃗).(AD⃗ − AB⃗) = AD² − AB² = 0 : les diagonales sont perpendiculaires.
:::

## 🔦 Projection orthogonale

Une lampe éclaire à la verticale un bâton [OB] posé en biais au-dessus du sol (OA).
Quelle longueur d'ombre compte dans OA⃗.OB⃗ ?

::: propriete
Soit u⃗ = OA⃗ et v⃗ = OB⃗ non nuls. Si H est le projeté orthogonal de B sur la droite (OA), alors **u⃗.v⃗ = OA⃗.OH⃗**.
:::

OA⃗ et OH⃗ sont colinéaires : u⃗.v⃗ = OA × OH s'ils sont de même sens, −OA × OH s'ils sont de sens contraires.

::: figure H est du côté de A quand l'angle est aigu, de l'autre côté de O quand il est obtus
<svg viewBox="0 0 390 180"><title>Projeté orthogonal H de B sur la droite (OA), dans un cas aigu et un cas obtus</title><line x1="30.0" y1="120.0" x2="150.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><line x1="30.0" y1="120.0" x2="95.0" y2="40.0" stroke="#0f172a" stroke-width="2"/><line x1="95.0" y1="40.0" x2="95.0" y2="120.0" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><polyline points="104.0,120.0 104.0,111.0 95.0,111.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="30.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="150.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="95.0" cy="40.0" r="3" fill="#0f172a"/><circle cx="95.0" cy="120.0" r="3" fill="#0f6e56"/><text x="24.0" y="138.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="155.0" y="138.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="95.0" y="30.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="95.0" y="138.0" font-size="13" fill="#0f6e56" text-anchor="middle">H</text><text x="90.0" y="165.0" font-size="13" fill="#0f172a" text-anchor="middle">angle aigu</text><line x1="200.0" y1="120.0" x2="255.0" y2="120.0" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="255.0" y1="120.0" x2="365.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><line x1="255.0" y1="120.0" x2="200.0" y2="40.0" stroke="#0f172a" stroke-width="2"/><line x1="200.0" y1="40.0" x2="200.0" y2="120.0" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><polyline points="209.0,120.0 209.0,111.0 200.0,111.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="255.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="365.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="200.0" cy="40.0" r="3" fill="#0f172a"/><circle cx="200.0" cy="120.0" r="3" fill="#0f6e56"/><text x="258.0" y="138.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="368.0" y="138.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="200.0" y="30.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="200.0" y="138.0" font-size="13" fill="#0f6e56" text-anchor="middle">H</text><text x="275.0" y="165.0" font-size="13" fill="#0f172a" text-anchor="middle">angle obtus</text></svg>
:::

Si H et K sont les projetés de B et C sur (OA), alors OA⃗.BC⃗ = OA⃗.HK⃗.

::: exemple Placer un point à partir d'un produit scalaire

1. AB = 5 et M est tel que AB⃗.AM⃗ = 10. Soit H le projeté de M sur (AB).
2. AB⃗.AH⃗ = 10 est positif : H est sur la demi-droite [AB).
3. 5 × AH = 10, donc AH = 2. Tous les points M de la perpendiculaire à (AB) en H conviennent.

:::

> ⚠️ Piège classique : oublier le signe. Si H tombe de l'autre côté de O, le produit scalaire est négatif.

::: retenir
On remplace un vecteur par son projeté sur la droite de l'autre ; il ne reste qu'un produit de longueurs avec un signe.
:::

::: verifie À toi : retrouver le projeté
OA = 5 et OA⃗.OB⃗ = −10. Où se trouve le projeté orthogonal H de B sur (OA) ?

---

Le signe est négatif : H est sur la demi-droite opposée à [OA). De plus 5 × OH = 10, donc OH = 2.
:::

## 🔗 Cauchy-Schwarz et colinéarité

Les normes de u⃗ et v⃗ sont 2 et 5.
Entre quelles valeurs u⃗.v⃗ peut-il varier ?

::: propriete
Pour tous vecteurs u⃗ et v⃗ : **|u⃗.v⃗| ≤ ‖u⃗‖ × ‖v⃗‖** (inégalité de Cauchy-Schwarz). De plus, |u⃗.v⃗| = ‖u⃗‖ × ‖v⃗‖ si et seulement si u⃗ et v⃗ sont colinéaires.
:::

Pour des vecteurs non nuls, cela vient de |cos θ| ≤ 1, avec égalité quand θ = 0 ou θ = π.

::: exemple Un cas d'égalité

1. ‖u⃗‖ = 2, ‖v⃗‖ = 5 et u⃗.v⃗ = −10.
2. |u⃗.v⃗| = 10 = 2 × 5 : les vecteurs sont colinéaires.
3. Le signe est négatif, donc ils sont de sens contraires : v⃗ = −(5/2)u⃗.

:::

> ⚠️ Piège classique : ne garder que u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ comme test de colinéarité. La valeur opposée convient aussi.

::: retenir
u⃗.v⃗ reste entre −‖u⃗‖ × ‖v⃗‖ et ‖u⃗‖ × ‖v⃗‖ ; les bornes sont atteintes pour des vecteurs colinéaires.
:::

::: verifie À toi : reconnaître un cas d'égalité
On donne u⃗.v⃗ = 26, ‖u⃗‖ = √13 et ‖v⃗‖ = √52. Que peut-on dire de u⃗ et v⃗ ?

---

√13 × √52 = √676 = 26 : c'est le cas d'égalité. Les vecteurs sont colinéaires, de même sens car le produit est positif.
:::

## 🧮 Dans une base orthonormée

Avec seulement des composantes,
comment trouver un angle sans rien mesurer ?

::: propriete
Soit (i⃗, j⃗) une base **orthonormée**. Si u⃗ a pour composantes (x, y) et v⃗ (x', y'), alors **u⃗.v⃗ = xx' + yy'**. En particulier, ‖u⃗‖ = √(x² + y²).
:::

Dans un repère orthonormé, le vecteur AB⃗ a pour composantes (x_B − x_A, y_B − y_A).

::: exemple Un angle à partir de composantes

1. u⃗(3, 1) et v⃗(1, 2) : u⃗.v⃗ = 3 + 2 = 5.
2. ‖u⃗‖ = √10 et ‖v⃗‖ = √5.
3. cos θ = 5/√50 = √2/2, donc θ = π/4.

:::

> ⚠️ Piège classique : appliquer xx' + yy' dans une base qui n'est pas orthonormée. La formule n'y est pas garantie.

::: retenir
En base orthonormée : u⃗.v⃗ = xx' + yy', puis cos θ = u⃗.v⃗/(‖u⃗‖ × ‖v⃗‖) pour des vecteurs non nuls.
:::

::: verifie À toi : un angle droit ?
Dans une base orthonormée, u⃗(2, −5) et v⃗(10, 4) sont-ils orthogonaux ?

---

u⃗.v⃗ = 20 − 20 = 0 : oui.
:::

## 🗺️ Lignes de niveau et médiane

Sur une carte, une courbe de niveau réunit les points de même altitude.
Où sont les points M du plan qui donnent la même valeur à une expression construite sur A et B ?

::: propriete
A et B sont deux points distincts, I le milieu de [AB], M un point quelconque :

- MA⃗.MB⃗ = MI² − AB²/4 ;
- MA² + MB² = 2MI² + AB²/2 ;
- MA² − MB² = 2 IM⃗.AB⃗.
:::

On les obtient en écrivant MA⃗ = MI⃗ + IA⃗ et MB⃗ = MI⃗ − IA⃗. Dans un triangle ABC, avec A' milieu de [BC], la première égalité donne le **théorème de la médiane** : AB⃗.AC⃗ = AA'² − BC²/4. La deuxième donne AB² + AC² = 2AA'² + BC²/2.

Pour AM⃗.AB⃗ = k, on projette M sur (AB) : l'ensemble est la perpendiculaire à (AB) en H, où AH⃗.AB⃗ = k.

::: figure Pour AB = 5 et k = 10, les points M sont sur la perpendiculaire à (AB) en H, avec AH = 2
<svg viewBox="0 0 280 200"><title>Droite perpendiculaire à (AB) passant par H, avec AH égal à 2 et AB égal à 5</title><line x1="20.0" y1="120.0" x2="260.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><line x1="132.0" y1="20.0" x2="132.0" y2="185.0" stroke="#0f6e56" stroke-width="2"/><line x1="60.0" y1="120.0" x2="132.0" y2="45.0" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="5 4"/><polyline points="141.0,120.0 141.0,111.0 132.0,111.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="60.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="240.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="132.0" cy="120.0" r="3" fill="#0f6e56"/><circle cx="132.0" cy="45.0" r="3" fill="#0f6e56"/><text x="60.0" y="139.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="240.0" y="139.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="143.0" y="139.0" font-size="13" fill="#0f6e56" text-anchor="middle">H</text><text x="146.0" y="45.0" font-size="13" fill="#0f6e56" text-anchor="middle">M</text></svg>
:::

Pour MA⃗.MB⃗ = k, on trouve MI² = k + AB²/4 : un cercle de centre I si ce nombre est positif, le point I s'il est nul, l'ensemble vide sinon.

::: figure Pour AB = 4 et MA⃗.MB⃗ = 5, les points M décrivent le cercle de centre I et de rayon 3
<svg viewBox="0 0 260 220"><title>Cercle de centre I, milieu de [AB], et de rayon 3 ; AB égale 4</title><circle cx="130" cy="110" r="90" fill="none" stroke="#0f6e56" stroke-width="2"/><line x1="70.0" y1="110.0" x2="190.0" y2="110.0" stroke="#0f172a" stroke-width="2"/><line x1="130.0" y1="110.0" x2="168.0" y2="28.4" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="70.0" cy="110.0" r="3" fill="#0f172a"/><circle cx="190.0" cy="110.0" r="3" fill="#0f172a"/><circle cx="130.0" cy="110.0" r="3" fill="#0f172a"/><circle cx="168.0" cy="28.4" r="3" fill="#0f6e56"/><text x="70.0" y="128.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><text x="190.0" y="128.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><text x="130.0" y="128.0" font-size="13" fill="#0f172a" text-anchor="middle">I</text><text x="178.0" y="22.4" font-size="13" fill="#0f6e56" text-anchor="middle">M</text><text x="137.0" y="66.0" font-size="13" fill="#0f172a" text-anchor="middle">3</text></svg>
:::

::: exemple Un cercle de niveau

1. AB = 4 et on cherche les points M tels que MA⃗.MB⃗ = 5.
2. MA⃗.MB⃗ = MI² − 4.
3. MI² = 9 : c'est le cercle de centre I et de rayon 3.

:::

**Puissance d'un point.** 𝒞 est un cercle de centre O et de rayon R. Une droite passant par M coupe 𝒞 en A et B. Soit E le point diamétralement opposé à A. L'angle en B est droit, donc E se projette en B sur (AB) et MA⃗.MB⃗ = MA⃗.ME⃗. Comme O est le milieu de [AE] : **MA⃗.MB⃗ = MO² − R²**. Ce réel est positif si M est à l'extérieur du cercle, négatif si M est à l'intérieur (M est alors entre A et B), nul si M est sur le cercle.

**Aller plus loin.** Soit k > 0 et k ≠ 1. On factorise : MA² − k²MB² = (MA⃗ − kMB⃗).(MA⃗ + kMB⃗). Soit G le barycentre de (A, 1), (B, −k) et G' celui de (A, 1), (B, k). Alors MA⃗ − kMB⃗ = (1 − k) MG⃗ et MA⃗ + kMB⃗ = (1 + k) MG'⃗, donc MA² − k²MB² = (1 − k²) MG⃗.MG'⃗. Ainsi MA = kMB équivaut à MG⃗.MG'⃗ = 0 : M décrit le cercle de diamètre [GG']. On place les deux points sur (AB) avec AG⃗ = (k/(k − 1)) AB⃗ et AG'⃗ = (k/(k + 1)) AB⃗.

> ⚠️ Piège classique : dans le théorème de la médiane, retrancher BC² en entier. On retranche le carré de la demi-longueur, soit BC²/4.

::: retenir
Le milieu I est la clé : MA⃗.MB⃗ et MA² + MB² conduisent à un cercle de centre I (ou à I seul, ou à l'ensemble vide) ; MA² − MB² et AM⃗.AB⃗ à une perpendiculaire à (AB).
:::

::: verifie À toi : niveau nul
A et B sont distincts avec AB = 8. Quel est l'ensemble des points M tels que MA⃗.MB⃗ = −16 ?

---

MI² = −16 + 16 = 0 : c'est le point I seul.
:::
