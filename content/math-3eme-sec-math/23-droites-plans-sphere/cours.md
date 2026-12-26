# 🛰️ Équations de droites et de plans, équation d'une sphère

> 💡 « L'essence des mathématiques, c'est la liberté. » (Cantor)

Un point se donne par trois coordonnées. Une droite, un plan ou une sphère se donnent par des **équations**. Un problème de géométrie devient alors un calcul. Jusqu'à la quatrième notion, le repère (O, i⃗, j⃗, k⃗) est **quelconque**. Ensuite, il sera **orthonormé**.

## 📍 Représentation paramétrique d'une droite

Un drone part du point A et avance toujours dans la même direction.
Comment décrire tous les points de sa trajectoire ?

M appartient à la droite 𝒟(A, u⃗) si et seulement s'il existe un réel α tel que AM⃗ = αu⃗. On écrit cette égalité composante par composante.

::: propriete
Soit A(x₀, y₀, z₀) et u⃗(a, b, c) avec (a, b, c) ≠ (0, 0, 0). La droite 𝒟(A, u⃗) est l'ensemble des points M(x, y, z) tels que :

**x = x₀ + αa ; y = y₀ + αb ; z = z₀ + αc ; α ∈ ℝ.**

Ce système est une **représentation paramétrique** de 𝒟(A, u⃗).
:::

Si α est positif ou nul, on obtient seulement une **demi-droite** d'origine A. Si α décrit [0, 1], on obtient le segment joignant A au point B tel que AB⃗ = u⃗.

::: exemple La droite passant par deux points
On donne A(2, 0, −1) et B(3, 2, 1).

1. Un vecteur directeur est AB⃗(1, 2, 2).
2. Une représentation de (AB) est x = 2 + α ; y = 2α ; z = −1 + 2α.
3. Le point (5, 6, 5) est-il sur (AB) ? La première ligne donne α = 3, qui convient aux deux autres : oui.

:::

> ⚠️ Piège classique : échanger les rôles. Les constantes donnent un **point**, les coefficients de α un **vecteur directeur**.

::: retenir
Une droite a une infinité de représentations : on peut changer de point, ou remplacer u⃗ par un vecteur non nul colinéaire.
:::

::: verifie À toi : une parallèle
Donne une représentation paramétrique de la droite passant par E(0, 5, −2) et parallèle à la droite x = 3 + 4α ; y = α ; z = −α.

---

Même vecteur directeur (4, 1, −1) : x = 4t ; y = 5 + t ; z = −2 − t, t ∈ ℝ.
:::

## 🪟 Représentation paramétrique d'un plan

Avec une seule direction, on ne parcourt qu'une droite.
Que faut-il ajouter pour parcourir un plan ?

::: propriete
Soit A(x₀, y₀, z₀), et u⃗(a, b, c), v⃗(a', b', c') deux vecteurs **non colinéaires**. Le plan 𝒫(A, u⃗, v⃗) est l'ensemble des points M(x, y, z) tels que :

**x = x₀ + αa + βa' ; y = y₀ + αb + βb' ; z = z₀ + αc + βc' ; α et β réels.**
:::

Pour le plan (ABC), avec A, B, C non alignés, on prend u⃗ = AB⃗ et v⃗ = AC⃗. Pour le plan défini par une droite et un point extérieur, on prend le vecteur directeur de la droite et un vecteur joignant un de ses points à ce point.

::: exemple Un point est-il dans le plan ?
Plan : x = 1 + α ; y = 1 + β ; z = 2α − β. Le point L(3, 0, 5) y est-il ?

1. Les deux premières lignes donnent α = 2 et β = −1.
2. La troisième donne alors z = 4 + 1 = 5 : L est dans le plan.

:::

> ⚠️ Piège classique : prendre deux vecteurs colinéaires. Le système décrit alors une droite, pas un plan.

::: retenir
Droite : un paramètre. Plan : deux paramètres et deux vecteurs non colinéaires.
:::

::: verifie À toi : tester un point
Le point (3, 4, 4) est-il dans le plan x = α + β ; y = 2α ; z = 3 + β ?

---

y = 4 donne α = 2, puis x = 3 donne β = 1. Alors z = 4 : oui.
:::

## 🧮 Équation cartésienne d'un plan

Deux paramètres, c'est lourd pour tester un point.
Peut-on avoir une seule égalité entre x, y et z ?

M appartient à 𝒫(A, u⃗, v⃗) si et seulement si AM⃗, u⃗ et v⃗ sont linéairement dépendants, c'est-à-dire **det(AM⃗, u⃗, v⃗) = 0**.

::: propriete
- Tout plan a une équation de la forme **ax + by + cz + d = 0** avec (a, b, c) ≠ (0, 0, 0).
- Réciproquement, si (a, b, c) ≠ (0, 0, 0), l'ensemble des points M(x, y, z) vérifiant ax + by + cz + d = 0 est un plan.
:::

Si a = b = c = 0, on n'obtient pas un plan : l'ensemble est vide si d ≠ 0, et c'est tout l'espace si d = 0. Les plans 𝒫(O, i⃗, j⃗), 𝒫(O, i⃗, k⃗) et 𝒫(O, j⃗, k⃗) ont pour équations z = 0, y = 0 et x = 0.

::: exemple Avec un déterminant
A(1, 1, 0), u⃗(1, 0, 2) et v⃗(0, 1, −1).

1. det(AM⃗, u⃗, v⃗) = (x − 1) × (−2) + (y − 1) × 1 + z × 1.
2. L'équation det = 0 s'écrit 2x − y − z − 1 = 0.
3. Contrôle : u⃗ donne 2 − 0 − 2 = 0 et v⃗ donne 0 − 1 + 1 = 0.

:::

> ⚠️ Piège classique : croire l'équation unique. 2x − y − z − 1 = 0 et 4x − 2y − 2z − 2 = 0 désignent le **même** plan.

::: retenir
Un point est dans le plan quand ses coordonnées vérifient l'équation. Un vecteur w⃗(p, q, r) est un vecteur du plan quand ap + bq + cr = 0.
:::

::: verifie À toi : un plan parallèle
Deux plans parallèles peuvent s'écrire avec les mêmes a, b, c. Donne une équation du plan passant par B(2, 0, 3) et parallèle au plan 4x − y + 2z = 0.

---

4x − y + 2z + d = 0 avec 8 + 6 + d = 0 : 4x − y + 2z − 14 = 0.
:::

## 🔀 Positions relatives de droites et de plans

Deux murs d'une salle se coupent suivant une arête.
Comment écrire cette arête avec des équations ?

::: propriete
L'ensemble des points M(x, y, z) vérifiant à la fois ax + by + cz + d = 0 et a'x + b'y + c'z + d' = 0 est une **droite** si et seulement si les triplets (a, b, c) et (a', b', c') ne sont pas proportionnels (**admis**). Ces deux équations forment un **système d'équations cartésiennes** de la droite.
:::

Si les triplets sont proportionnels, les deux plans sont strictement parallèles ou confondus.

Pour étudier une droite et un plan, remplace x, y, z de la droite dans l'équation du plan. Une seule valeur du paramètre : ils sont **sécants**. Aucune valeur : ils sont **strictement parallèles**. Toute valeur : la droite est **incluse** dans le plan.

Deux droites de vecteurs u⃗ et v⃗, passant par A et B, sont coplanaires si et seulement si u⃗, v⃗ et AB⃗ sont linéairement dépendants. Coplanaires avec u⃗ et v⃗ non colinéaires, elles sont sécantes.

::: exemple Paramétrer une intersection
Plans x + 2y − z = 3 et x − y + z = 0.

1. Les triplets (1, 2, −1) et (1, −1, 1) ne sont pas proportionnels : on a une droite.
2. En soustrayant : 3y − 2z = 3. On pose z = 3t, d'où y = 1 + 2t.
3. La seconde équation donne x = y − z = 1 − t.

:::

> ⚠️ Piège classique : dire que deux droites sans point commun sont parallèles. Elles peuvent aussi ne pas être coplanaires.

::: retenir
Droite = deux plans non parallèles. Droite et plan : une substitution suffit pour conclure.
:::

::: verifie À toi : un point d'intersection
Où la droite x = t ; y = 2t ; z = 1 − t coupe-t-elle le plan x + y + z = 5 ?

---

t + 2t + 1 − t = 5 donne t = 2 : au point (2, 4, −1).
:::

## ⟂ Vecteur normal et projeté orthogonal

Un fil à plomb tombe perpendiculairement sur un sol plan.
Quelle est sa direction, connaissant l'équation du sol ?

Désormais le repère est **orthonormé**.

::: propriete
- Soit A un point et n⃗ un vecteur non nul. Les points M tels que AM⃗.n⃗ = 0 forment le plan passant par A et de **vecteur normal** n⃗ (**admis**).
- Le plan d'équation ax + by + cz + d = 0 a pour vecteur normal n⃗(a, b, c).
:::

La droite passant par A et **perpendiculaire** au plan 𝒫 a donc n⃗ pour vecteur directeur. Elle coupe 𝒫 au **projeté orthogonal** H de A. Le **plan médiateur** de [AB] passe par le milieu de [AB] et a AB⃗ pour vecteur normal. Avec trois points, AB⃗ ∧ AC⃗ est normal au plan (ABC), dans un repère orthonormé direct.

::: figure H est le projeté orthogonal de A sur le plan 𝒫 ; M est un autre point de 𝒫
<svg viewBox="0 0 312 190"><title>Point A au-dessus du plan P, son projeté orthogonal H et un autre point M du plan</title><polygon points="30.0,175.0 246.0,175.0 302.0,130.2 86.0,130.2" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.3"/><line x1="152.0" y1="42.2" x2="152.0" y2="154.2" stroke="#0f6e56" stroke-width="2.2"/><line x1="152.0" y1="42.2" x2="234.0" y2="159.0" stroke="#0f172a" stroke-width="1.6"/><line x1="152.0" y1="154.2" x2="234.0" y2="159.0" stroke="#64748b" stroke-width="1.5"/><polyline points="163.1,154.8 163.1,142.8 152.0,142.2" fill="none" stroke="#0f172a" stroke-width="1.2"/><circle cx="152.0" cy="42.2" r="3" fill="#0f172a"/><text x="152.0" y="34.2" font-size="13" fill="#0f172a" text-anchor="middle">A</text><circle cx="152.0" cy="154.2" r="3" fill="#0f172a"/><text x="141.0" y="166.2" font-size="13" fill="#0f172a" text-anchor="middle">H</text><circle cx="234.0" cy="159.0" r="3" fill="#0f172a"/><text x="245.0" y="169.0" font-size="13" fill="#0f172a" text-anchor="middle">M</text><text x="57.0" y="169.4" font-size="13" fill="#0f172a" text-anchor="middle">𝒫</text></svg>
:::

::: exemple Trouver le projeté orthogonal
A(3, 0, 5) et 𝒫 : x − y + 2z − 1 = 0.

1. La perpendiculaire à 𝒫 passant par A : x = 3 + t ; y = −t ; z = 5 + 2t.
2. On substitue : (3 + t) − (−t) + 2(5 + 2t) − 1 = 0, soit 6t + 12 = 0.
3. t = −2, donc H(1, 2, 1).

:::

> ⚠️ Piège classique : prendre n⃗(a, b, c) pour un vecteur du plan. Il lui est orthogonal : il dirige les perpendiculaires au plan.

::: retenir
Équation du plan : les coefficients donnent la normale. Projeté : paramétrer la perpendiculaire, puis substituer.
:::

::: verifie À toi : projeter l'origine
Quel est le projeté orthogonal de O sur le plan x + y + z − 6 = 0 ?

---

x = y = z = t et 3t = 6 : c'est le point (2, 2, 2).
:::

## 📏 Distances à un plan et entre droites

Du point A, plusieurs chemins mènent au plan 𝒫.
Lequel est le plus court ?

Pour tout point M de 𝒫, AM ≥ AH. La longueur AH est la **distance** de A à 𝒫.

::: propriete
Dans un repère orthonormé, avec 𝒫 : ax + by + cz + d = 0 et A(x₀, y₀, z₀) :

**d(A, 𝒫) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²).**
:::

**Distance d'un point à une droite 𝒟.** Le plan passant par A et perpendiculaire à 𝒟 la coupe en H. Alors AH est la plus petite distance de A à un point de 𝒟. La formule du chapitre précédent, avec le produit vectoriel, donne la même longueur ; ici, on obtient en plus le point H.

**Perpendiculaire commune.** Soit Δ et Δ' non parallèles, de vecteurs directeurs u⃗ et u'⃗. Il existe une seule droite perpendiculaire à la fois à Δ et à Δ', c'est-à-dire qui les coupe toutes les deux à angle droit. Elle a pour vecteur directeur v⃗ = u⃗ ∧ u'⃗. C'est l'intersection du plan contenant Δ de vecteurs u⃗, v⃗ avec le plan contenant Δ' de vecteurs u'⃗, v⃗. Si elle coupe Δ en I et Δ' en J, la longueur IJ est la **distance** entre Δ et Δ'.

::: figure (IJ) coupe Δ et Δ' à angle droit ; tout segment [MN] joignant les deux droites est au moins aussi long que [IJ]
<svg viewBox="0 0 330 200"><title>Deux droites non coplanaires, leur perpendiculaire commune (IJ) et un segment [MN] plus long</title><line x1="76.0" y1="154.8" x2="304.0" y2="154.8" stroke="#0f172a" stroke-width="2"/><line x1="125.4" y1="100.1" x2="220.4" y2="24.1" stroke="#0f172a" stroke-width="2"/><line x1="171.0" y1="154.8" x2="171.0" y2="63.6" stroke="#0f6e56" stroke-width="2.4"/><line x1="273.6" y1="154.8" x2="209.0" y2="33.2" stroke="#64748b" stroke-width="1.5"/><polyline points="182.4,154.8 182.4,143.4 171.0,143.4" fill="none" stroke="#0f172a" stroke-width="1.2"/><polyline points="178.6,57.5 178.6,68.9 171.0,75.0" fill="none" stroke="#0f172a" stroke-width="1.2"/><circle cx="171.0" cy="154.8" r="3" fill="#0f172a"/><text x="162.0" y="169.8" font-size="13" fill="#0f172a" text-anchor="middle">I</text><circle cx="171.0" cy="63.6" r="3" fill="#0f172a"/><text x="162.0" y="56.6" font-size="13" fill="#0f172a" text-anchor="middle">J</text><circle cx="273.6" cy="154.8" r="3" fill="#0f172a"/><text x="273.6" y="170.8" font-size="13" fill="#0f172a" text-anchor="middle">M</text><circle cx="209.0" cy="33.2" r="3" fill="#0f172a"/><text x="209.0" y="25.2" font-size="13" fill="#0f172a" text-anchor="middle">N</text><text x="314.0" y="159.8" font-size="13" fill="#0f172a" text-anchor="middle">Δ</text><text x="232.4" y="24.1" font-size="13" fill="#0f172a" text-anchor="middle">Δ'</text></svg>
:::

::: exemple Deux distances
1. Avec A(3, 0, 5) et 𝒫 : x − y + 2z − 1 = 0 : d(A, 𝒫) = |3 − 0 + 10 − 1| / √6 = 2√6.
2. Soit B(2, 3, −2) et 𝒟 : x = 1 + t ; y = t ; z = −t. Le plan perpendiculaire à 𝒟 passant par B est x + y − z − 7 = 0.
3. On substitue : 1 + 3t = 7, donc t = 2 et H(3, 2, −2). La distance de B à 𝒟 vaut BH = √2.

:::

> ⚠️ Piège classique : oublier de diviser par √(a² + b² + c²). La valeur |ax₀ + by₀ + cz₀ + d| dépend de l'écriture choisie pour l'équation.

::: retenir
Distance à un plan : la formule. Distance à une droite : un plan perpendiculaire, puis une longueur.
:::

::: verifie À toi : depuis l'origine
En repère orthonormé, quelle est la distance de O au plan 2x + 3y + 6z − 14 = 0 ?

---

14 / √(4 + 9 + 36) = 2.
:::

## 🌐 L'équation d'une sphère

Un radar détecte tout ce qui se trouve à 10 km exactement de lui.
Quelle équation décrit cette surface ?

::: definition
Soit I un point et R un réel strictement positif. La **sphère** de centre I et de rayon R est l'ensemble des points M de l'espace tels que IM = R.
:::

::: propriete
Dans un repère orthonormé, la sphère de centre I(x₀, y₀, z₀) et de rayon R a pour équation :

**(x − x₀)² + (y − y₀)² + (z − z₀)² = R².**
:::

::: propriete
Soit a, b, c, d réels, h = (a² + b² + c²)/4 − d et A(−a/2, −b/2, −c/2). L'ensemble des points vérifiant x² + y² + z² + ax + by + cz + d = 0 est :

- vide si h < 0 ;
- le point A si h = 0 ;
- la sphère de centre A et de rayon √h si h > 0.
:::

::: propriete
Si A et B sont distincts, l'ensemble des points M tels que MA⃗.MB⃗ = 0 est la sphère de diamètre [AB].
:::

::: exemple Reconnaître une sphère
x² + y² + z² + 4x − 2y − 4 = 0.

1. On groupe : (x + 2)² − 4 + (y − 1)² − 1 + z² − 4 = 0.
2. Donc (x + 2)² + (y − 1)² + z² = 9.
3. C'est la sphère de centre (−2, 1, 0) et de rayon 3.

:::

> ⚠️ Piège classique : lire le centre avec le mauvais signe. (x + 2)² correspond à une abscisse −2 pour le centre.

::: retenir
Complète les carrés, puis regarde le signe du second membre : négatif, nul ou strictement positif.
:::

::: verifie À toi : centre et rayon
Que représente l'équation x² + y² + z² − 8y + 12 = 0 ?

---

x² + (y − 4)² + z² = 4 : la sphère de centre (0, 4, 0) et de rayon 2.
:::

## 🍊 Couper une sphère par un plan

Un couteau tranche une orange parfaitement ronde.
Quelle est la forme de la tranche ?

::: propriete
Soit S la sphère de centre I et de rayon R, 𝒫 un plan, H le projeté orthogonal de I sur 𝒫 et h = IH. L'intersection de S et de 𝒫 (**admis**) :

- est vide si h > R ;
- est réduite au point H si h = R ;
- est le cercle de centre H et de rayon √(R² − h²) si h < R.
:::

::: figure Dans le triangle IHM, rectangle en H, on a HM² = R² − h²
<svg viewBox="0 0 300 200"><title>Sphère de centre I coupée par un plan P suivant un cercle de centre H passant par M</title><polygon points="25.0,89.6 250.0,89.6 275.0,31.5 50.0,31.5" fill="#0f6e56" fill-opacity="0.12"/><path d="M108.7 31.5 L50 31.5 L25 89.6 L250 89.6 L275 31.5 L191.3 31.5" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M108.7 31.5 L191.3 31.5" fill="none" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M83.7 55.3 A80 80 0 0 1 216.3 55.3 M229.3 89.6 A80 80 0 1 1 70.7 89.6" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M216.3 55.3 A80 80 0 0 1 229.3 89.6 M83.7 55.3 A80 80 0 0 0 70.7 89.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="5 4"/><polyline points="150,68.5 158.4,70.1 158.4,62.1" fill="none" stroke="#0f172a" stroke-width="1.2"/><polyline points="83.7,55.3 82.7,57.0 82.1,58.7 81.9,60.5 82.1,62.2 82.7,64.0 83.6,65.7 84.9,67.4 86.6,69.0 88.6,70.6 91.0,72.2 93.7,73.6 96.7,75.0 100.0,76.4 103.6,77.6 107.5,78.7 111.6,79.8 115.9,80.7 120.4,81.5 125.1,82.2 129.9,82.8 134.8,83.2 139.8,83.6 144.9,83.8 150.0,83.8 155.1,83.8 160.2,83.6 165.2,83.2 170.1,82.8 174.9,82.2 179.6,81.5 184.1,80.7 188.4,79.8 192.5,78.7 196.4,77.6 200.0,76.4 203.3,75.0 206.3,73.6 209.0,72.2 211.4,70.6 213.4,69.0 215.1,67.4 216.4,65.7 217.3,64.0 217.9,62.2 218.1,60.5 217.9,58.7 217.3,57.0 216.3,55.3" fill="none" stroke="#0f6e56" stroke-width="2.4"/><polyline points="216.3,55.3 215.4,54.0 214.2,52.8 212.9,51.6 211.3,50.4 209.5,49.2 207.6,48.1 205.5,47.0 203.2,46.0 200.7,45.0 198.1,44.0 195.3,43.2 192.4,42.3 189.3,41.5 186.2,40.8 182.9,40.1 179.5,39.5 176.0,39.0 172.5,38.5 168.8,38.2 165.1,37.8 161.4,37.6 157.6,37.4 153.8,37.3 150.0,37.2 146.2,37.3 142.4,37.4 138.6,37.6 134.9,37.8 131.2,38.2 127.5,38.5 124.0,39.0 120.5,39.5 117.1,40.1 113.8,40.8 110.7,41.5 107.6,42.3 104.7,43.2 101.9,44.0 99.3,45.0 96.8,46.0 94.5,47.0 92.4,48.1 90.5,49.2 88.7,50.4 87.1,51.6 85.8,52.8 84.6,54.0 83.7,55.3" fill="none" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/><line x1="150.0" y1="100.0" x2="150.0" y2="60.5" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="150.0" y1="60.5" x2="209.8" y2="71.7" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="150.0" y1="100.0" x2="209.8" y2="71.7" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="150.0" cy="100.0" r="3" fill="#0f172a"/><text x="140.0" y="108.0" font-size="13" fill="#0f172a" text-anchor="middle">I</text><circle cx="150.0" cy="60.5" r="3" fill="#0f172a"/><text x="140.0" y="56.5" font-size="13" fill="#0f172a" text-anchor="middle">H</text><circle cx="209.8" cy="71.7" r="3" fill="#0f172a"/><text x="218.8" y="85.7" font-size="13" fill="#0f172a" text-anchor="middle">M</text><text x="42.0" y="84.5" font-size="13" fill="#0f172a" text-anchor="middle">𝒫</text></svg>
:::

::: exemple Centre et rayon de la section
S a pour centre I(1, 1, 1) et pour rayon 3. 𝒫 : 2x + 2y + z + 1 = 0.

1. h = |2 + 2 + 1 + 1| / 3 = 2, et 2 < 3 : la section est un cercle.
2. Son rayon vaut √(9 − 4) = √5.
3. La droite x = 1 + 2t ; y = 1 + 2t ; z = 1 + t coupe 𝒫 pour 9t + 6 = 0.
4. Avec t = −2/3, on obtient le centre H(−1/3, −1/3, 1/3).

:::

> ⚠️ Piège classique : écrire que le rayon du cercle vaut R − h. C'est Pythagore qui donne √(R² − h²).

::: retenir
D'abord la distance h du centre au plan, puis la comparaison avec R. Le centre du cercle est le projeté de I, pas I lui-même si h > 0.
:::

::: verifie À toi : une tranche horizontale
S a pour centre O et pour rayon 13. Que donne sa section par le plan z = 5 ?

---

h = 5 : le cercle de centre (0, 0, 5) et de rayon √(169 − 25) = 12.
:::
