# 📐 Trigonométrie

> 💡 « Un seul cercle de rayon 1 suffit pour ranger tous les angles. »

Arpenteurs et astronomes calculent des distances qu'ils ne peuvent pas mesurer. Leur outil relie des angles à des longueurs. Les angles sont en radians, et le plan est orienté dans le sens direct.

## 🎡 Cosinus et sinus d'un réel

Un point M tourne sur le cercle trigonométrique de centre O.
Comment repérer sa position par des nombres ?

::: definition
**Cosinus et sinus** — Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). M est le point du cercle trigonométrique tel que (i⃗, OM⃗) ≡ θ [2π]. Le **cosinus** de θ, noté cos θ, est l'abscisse de M. Le **sinus** de θ, noté sin θ, est son ordonnée.
:::

::: propriete
Pour tout réel θ et tout entier k : cos(θ + 2kπ) = cos θ, sin(θ + 2kπ) = sin θ, cos²θ + sin²θ = 1, cos θ et sin θ sont dans [−1, 1], cos(−θ) = cos θ et sin(−θ) = −sin θ.

**Angles associés** :

| réel | π − θ | π + θ | π/2 − θ | π/2 + θ |
| --- | --- | --- | --- | --- |
| cosinus | −cos θ | −cos θ | sin θ | −sin θ |
| sinus | sin θ | −sin θ | cos θ | cos θ |

:::

::: figure Les points associés à x, −x, π − x, π + x et π/2 − x se déduisent de M par des symétries
<svg viewBox="0 0 300 240"><title>Cercle trigonométrique et points des angles associés</title><line x1="40" y1="120" x2="265" y2="120" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="225" x2="150" y2="15" stroke="#0f172a" stroke-width="1.4"/><circle cx="150" cy="120" r="85" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="120" x2="223.6" y2="77.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="223.6" cy="77.5" r="3.5" fill="#0f6e56"/><text x="233.9" y="75.6" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56">M (x)</text><line x1="150" y1="120" x2="76.4" y2="77.5" stroke="#b45309" stroke-width="1.6"/><circle cx="76.4" cy="77.5" r="3.5" fill="#b45309"/><text x="66.1" y="75.6" text-anchor="end" font-size="12" font-weight="700" fill="#b45309">π − x</text><line x1="150" y1="120" x2="76.4" y2="162.5" stroke="#b45309" stroke-width="1.6"/><circle cx="76.4" cy="162.5" r="3.5" fill="#b45309"/><text x="66.1" y="172.4" text-anchor="end" font-size="12" font-weight="700" fill="#b45309">π + x</text><line x1="150" y1="120" x2="223.6" y2="162.5" stroke="#b45309" stroke-width="1.6"/><circle cx="223.6" cy="162.5" r="3.5" fill="#b45309"/><text x="233.9" y="172.4" text-anchor="start" font-size="12" font-weight="700" fill="#b45309">−x</text><line x1="150" y1="120" x2="192.5" y2="46.4" stroke="#0f6e56" stroke-width="1.6"/><circle cx="192.5" cy="46.4" r="3.5" fill="#0f6e56"/><text x="198.4" y="40.1" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56">π/2 − x</text><line x1="223.6" y1="77.5" x2="76.4" y2="77.5" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="223.6" y1="77.5" x2="223.6" y2="162.5" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><text x="141" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text></svg>
:::

::: exemple Simplifier une expression

1. cos(x + 3π) = cos(x + π) = −cos x, car on retire un tour.
2. sin(x + π/2) = cos x.
3. Donc cos(x + 3π) + sin(x + π/2) = 0.

:::

> ⚠️ Piège classique : écrire cos(π/2 + θ) = sin θ. Ajouter un quart de tour échange abscisse et ordonnée, mais cos(π/2 + θ) = −sin θ.

::: retenir
Avec π, le nom (cos ou sin) reste. Avec π/2, cos et sin s'échangent. Le signe se lit sur le cercle.
:::

::: verifie À toi : deux valeurs
Calcule cos(7π/6) et sin(−π/6).

---

cos(7π/6) = cos(π + π/6) = −√3/2 et sin(−π/6) = −1/2.
:::

## 📏 Tangente d'un réel

On trace la tangente au cercle en I(1, 0). La droite (OM), si elle n'est pas verticale, la coupe en un point T.
Quelle est l'ordonnée de T ? C'est sin θ / cos θ.

::: definition
**Tangente** — Pour tout réel θ tel que θ ≠ π/2 + kπ, k ∈ ℤ, on pose **tan θ = sin θ / cos θ**.
:::

::: figure La droite (OM) coupe en T la tangente au cercle en I : l'ordonnée de T est tan θ
<svg viewBox="0 0 250 240"><title>Cercle trigonométrique, point M, tangente en I et point T d'ordonnée tangente de thêta</title><line x1="10" y1="140" x2="235" y2="140" stroke="#0f172a" stroke-width="1.4"/><line x1="100" y1="230" x2="100" y2="20" stroke="#0f172a" stroke-width="1.4"/><circle cx="100" cy="140" r="80" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="180" y1="225" x2="180" y2="30" stroke="#64748b" stroke-width="1.4"/><line x1="100" y1="140" x2="180" y2="84" stroke="#0f6e56" stroke-width="2.2"/><line x1="180" y1="140" x2="180" y2="84" stroke="#b45309" stroke-width="3"/><polyline points="126,140 126,139.5 126,138.9 126,138.4 125.9,137.9 125.9,137.4 125.8,136.8 125.7,136.3 125.7,135.8 125.6,135.3 125.5,134.7 125.4,134.2 125.2,133.7 125.1,133.2 125,132.7 124.8,132.2 124.6,131.7 124.5,131.2 124.3,130.7 124.1,130.2 123.9,129.7 123.7,129.2 123.4,128.7 123.2,128.3 123,127.8 122.7,127.3 122.4,126.9 122.2,126.4 121.9,126 121.6,125.5 121.3,125.1" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round"/><circle cx="100" cy="140" r="3.5" fill="#0f172a"/><circle cx="165.5" cy="94.1" r="3.5" fill="#0f6e56"/><circle cx="180" cy="140" r="3.5" fill="#0f172a"/><circle cx="180" cy="84" r="3.5" fill="#b45309"/><text x="89" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text><text x="163.5" y="116.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">M</text><text x="189" y="157" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a">I</text><text x="190" y="86" text-anchor="start" font-size="12" font-weight="700" fill="#b45309">T</text><text x="135" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">θ</text><text x="189" y="116" text-anchor="start" font-size="12" font-weight="700" fill="#b45309">tan θ</text></svg>
:::

::: propriete
Pour tout réel θ ≠ π/2 + kπ, k ∈ ℤ : tan(θ + π) = tan θ et tan(−θ) = −tan θ.
:::

::: exemple Deux valeurs sans calculatrice

1. tan(17π/4) = tan(π/4 + 4π) = tan(π/4) = 1.
2. tan(−π/3) = −tan(π/3) = −√3.

:::

> ⚠️ Piège classique : calculer tan θ quand cos θ = 0. En π/2 et en −π/2, la tangente n'existe pas.

::: retenir
tan θ = sin θ / cos θ ; période π ; tan(−θ) = −tan θ.
:::

::: verifie À toi : une tangente
Calcule tan(10π/3).

---

tan(10π/3) = tan(π/3 + 3π) = tan(π/3) = √3.
:::

## 🧭 Coordonnées polaires

Un radar donne une distance et une direction, pas une abscisse et une ordonnée.
Comment passer d'un repérage à l'autre ?

::: propriete
**Théorème** — Dans un repère orthonormé direct (O, i⃗, j⃗), pour tout point M distinct de O, il existe un unique couple (r, θ), avec r > 0 et θ ∈ ]−π, π], tel que OM⃗ = r(cos θ i⃗ + sin θ j⃗). Ce sont les **coordonnées polaires** de M : r = OM et θ est la mesure principale de (i⃗, OM⃗). Réciproquement, chaque couple de ce type donne un unique point M.

**Passage** : si M a pour coordonnées cartésiennes (x, y), alors r = √(x² + y²), cos θ = x/r et sin θ = y/r.
:::

::: figure Coordonnées polaires (r, θ) : r mesure la distance à O, θ oriente la demi-droite [OM)
<svg viewBox="0 0 290 205"><title>Point M repéré par sa distance r à O et son angle θ, avec ses coordonnées cartésiennes</title><line x1="25" y1="170" x2="245" y2="170" stroke="#0f172a" stroke-width="1.4"/><line x1="60" y1="200" x2="60" y2="25" stroke="#0f172a" stroke-width="1.4"/><line x1="60" y1="170" x2="170" y2="90.1" stroke="#0f6e56" stroke-width="2.4"/><line x1="170" y1="90.1" x2="170" y2="170" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="170" y1="90.1" x2="60" y2="90.1" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><polyline points="92,170 92,169.3 92,168.7 91.9,168 91.9,167.3 91.8,166.7 91.7,166 91.7,165.3 91.6,164.7 91.4,164 91.3,163.3 91.2,162.7 91,162 90.8,161.4 90.6,160.8 90.4,160.1 90.2,159.5 90,158.8 89.8,158.2 89.5,157.6 89.2,157 89,156.4 88.7,155.8 88.4,155.2 88,154.6 87.7,154 87.4,153.4 87,152.9 86.7,152.3 86.3,151.7 85.9,151.2" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round"/><circle cx="60" cy="170" r="3.5" fill="#0f172a"/><circle cx="170" cy="90.1" r="3.5" fill="#0f6e56"/><text x="184" y="86.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">M</text><text x="48" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text><text x="170" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">x = r cos θ</text><text x="66" y="83.1" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a">y = r sin θ</text><text x="101" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">θ</text><text x="106" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">r</text></svg>
:::

Si A est un point hors de l'axe des ordonnées et (i⃗, OA⃗) ≡ θ [2π], la droite (OA) a pour équation **y = x tan θ**.

::: exemple Trouver les coordonnées polaires de M(−3, −3)

1. r = √(9 + 9) = 3√2.
2. cos θ = −√2/2 et sin θ = −√2/2.
3. Donc θ = −3π/4 : M a pour coordonnées polaires (3√2, −3π/4).

:::

> ⚠️ Piège classique : choisir θ avec tan θ = y/x seulement. Deux points opposés ont le même quotient. Il faut les signes de cos θ et de sin θ.

::: retenir
x = r cos θ, y = r sin θ ; r > 0 et θ ∈ ]−π, π]. Le point O n'a pas de coordonnées polaires.
:::

::: verifie À toi : revenir aux coordonnées cartésiennes
M a pour coordonnées polaires (8, π/4). Quelles sont ses coordonnées cartésiennes ?

---

x = 8 cos(π/4) = 4√2 et y = 8 sin(π/4) = 4√2.
:::

## 🔀 Cosinus et sinus d'un angle orienté

Tu connais les composantes de deux vecteurs.
Peux-tu trouver l'angle entre eux, avec son sens ?

::: definition
Soit u⃗ et v⃗ deux vecteurs non nuls. **cos(u⃗, v⃗)** et **sin(u⃗, v⃗)** sont le cosinus et le sinus d'une mesure quelconque de l'angle orienté (u⃗, v⃗).
:::

::: propriete
cos(u⃗, v⃗) = u⃗.v⃗ / (‖u⃗‖ ‖v⃗‖) et sin(u⃗, v⃗) = dét(u⃗, v⃗) / (‖u⃗‖ ‖v⃗‖).

Dans une base orthonormée directe, avec u⃗(x, y) et v⃗(x′, y′) : u⃗.v⃗ = xx′ + yy′ et **dét(u⃗, v⃗) = xy′ − yx′**.

**Aires** : le triangle ABC a pour aire ½ |dét(AB⃗, AC⃗)| ; le parallélogramme ABCD a pour aire |dét(AB⃗, AD⃗)|.
:::

La formule du sinus vient de la définition dét(u⃗, v⃗) = v⃗.u′⃗, où u′⃗ est u⃗ tourné d'un quart de tour direct : l'angle entre u′⃗ et v⃗ est (u⃗, v⃗) − π/2, et cos(α − π/2) = sin α.

::: exemple Mesurer un angle dans un triangle

Dans un repère orthonormé direct, AB⃗(3, 1) et AC⃗(−1, 2).

1. ‖AB⃗‖ = √10, ‖AC⃗‖ = √5.
2. AB⃗.AC⃗ = −3 + 2 = −1 et dét(AB⃗, AC⃗) = 3 × 2 − 1 × (−1) = 7.
3. cos = −1/√50 et sin = 7/√50 > 0.
4. À la calculatrice, la mesure principale de (AB⃗, AC⃗) vaut environ 1,71 rad.

:::

> ⚠️ Piège classique : écrire xx′ + yy′ à la place du déterminant. Le déterminant croise les composantes : xy′ − yx′.

::: retenir
Le produit scalaire donne le cosinus, le déterminant donne le sinus. Le signe des deux fixe l'angle orienté.
:::

::: verifie À toi : l'aire d'un parallélogramme
ABCD est un parallélogramme, avec AB⃗(2, 5) et AD⃗(−1, 3) dans une base orthonormée directe. Calcule son aire.

---

dét(AB⃗, AD⃗) = 2 × 3 − 5 × (−1) = 11. L'aire vaut 11 unités d'aire.
:::

## ➕ Formules de transformation

π/12 n'est pas dans le tableau des valeurs remarquables, mais π/12 = π/3 − π/4.
Peut-on en tirer son cosinus ?

::: propriete
Pour tous réels a et b :

- cos(a − b) = cos a cos b + sin a sin b ;
- cos(a + b) = cos a cos b − sin a sin b ;
- sin(a − b) = sin a cos b − sin b cos a ;
- sin(a + b) = sin a cos b + sin b cos a ;
- cos 2a = cos²a − sin²a et sin 2a = 2 sin a cos a.
:::

Pourquoi ? Prends OA⃗(cos a, sin a) et OB⃗(cos b, sin b), de norme 1. L'angle (OA⃗, OB⃗) vaut b − a. Le produit scalaire donne cos(b − a) = cos(a − b). Le déterminant donne sin(b − a), l'opposé de sin(a − b). Remplace b par −b : tu as cos(a + b) et sin(a + b). Dans ces deux formules, b = a donne cos 2a et sin 2a.

::: exemple Calculer cos(π/12)

1. cos(π/12) = cos(π/3 − π/4).
2. = cos(π/3) cos(π/4) + sin(π/3) sin(π/4).
3. = (√2 + √6)/4.

:::

> ⚠️ Piège classique : écrire cos(a + b) = cos a + cos b. Avec a = b = 0, on trouverait 1 = 2. Attention aussi au signe : cos(a + b) contient un moins.

::: retenir
Cosinus : « cos cos, sin sin », signe contraire. Sinus : « sin cos, cos sin », même signe. Avec cos²a + sin²a = 1, tu peux déduire cos²a ou sin²a de cos 2a.
:::

::: verifie À toi : un autre douzième
Calcule cos(5π/12) à partir de π/4 et π/6.

---

cos(π/4 + π/6) = (√2/2)(√3/2) − (√2/2)(1/2) = (√6 − √2)/4.
:::

## 🌀 Écrire c cos x + d sin x avec un seul cosinus

La somme cos x + sin x mélange deux fonctions.
Jusqu'où peut-elle monter ?

::: propriete
Soit (c, d) ≠ (0, 0). Pour tout réel x : **c cos x + d sin x = √(c² + d²) cos(x − φ)**, avec cos φ = c/√(c² + d²) et sin φ = d/√(c² + d²).
:::

En effet, on met √(c² + d²) en facteur, puis on reconnaît cos x cos φ + sin x sin φ.

::: exemple Transformer cos x + sin x

1. √(1² + 1²) = √2.
2. cos φ = sin φ = √2/2, donc φ = π/4.
3. cos x + sin x = √2 cos(x − π/4). Sa plus grande valeur est √2.

:::

> ⚠️ Piège classique : échanger cos φ et sin φ. Le coefficient de cos x donne cos φ ; celui de sin x donne sin φ.

::: retenir
L'amplitude est √(c² + d²) : la somme varie entre −√(c² + d²) et √(c² + d²).
:::

::: verifie À toi : avec un coefficient négatif
Écris −cos x + √3 sin x sous la forme r cos(x − φ).

---

r = 2, cos φ = −1/2 et sin φ = √3/2, donc φ = 2π/3 : on obtient 2 cos(x − 2π/3).
:::

## ⚖️ Équations trigonométriques

Deux points du cercle peuvent avoir la même abscisse, ou la même ordonnée.
Quels réels donnent alors le même cosinus, ou le même sinus ?

::: propriete
Pour tous réels a et b, avec k ∈ ℤ :

- cos a = cos b ⇔ a = b + 2kπ ou a = −b + 2kπ ;
- sin a = sin b ⇔ a = b + 2kπ ou a = π − b + 2kπ ;
- tan a = tan b ⇔ a = b + kπ (a et b différents de π/2 + mπ, m ∈ ℤ).

Soit α ∈ [−1, 1]. x₀ est solution de sin x = α si et seulement si x₀ − a est solution de sin(x + a) = α. De même pour cos x = α et cos(x + a) = α.
:::

::: exemple Résoudre sin(x + π/4) = √3/2

1. Les solutions de sin X = √3/2 sont π/3 + 2kπ et 2π/3 + 2kπ.
2. On retranche π/4 : x = π/12 + 2kπ ou x = 5π/12 + 2kπ.

:::

::: exemple Résoudre sin 2x = sin(x + π/4)

1. Premier cas : 2x = x + π/4 + 2kπ, donc x = π/4 + 2kπ.
2. Second cas : 2x = π − x − π/4 + 2kπ, donc x = π/4 + 2kπ/3.
3. La première famille est contenue dans la seconde : x = π/4 + 2kπ/3.

:::

> ⚠️ Piège classique : ne garder qu'une famille de solutions. Pour cos et sin, il y en a deux ; pour tan, une seule, de période π.

> ⚠️ Piège classique : ajouter a au lieu de le retrancher. Les solutions de sin(x + a) = α sont les x₀ − a.

::: retenir
Ramène l'équation à cos a = cos b, sin a = sin b ou tan a = tan b. Divise aussi 2kπ par le coefficient de x.
:::

::: verifie À toi : dans un intervalle
Résous cos x = −√2/2 dans [0, 2π[.

---

cos x = cos(3π/4). Dans [0, 2π[, on trouve 3π/4 et 5π/4.
:::

## 🌗 Inéquations sur le cercle

Résoudre cos x ≤ −1/2, c'est chercher des arcs entiers du cercle.
Comment les écrire sans se tromper de bornes ?

::: propriete
**Méthode** — 1. Résoudre l'équation associée. 2. Placer ses solutions sur le cercle. 3. Garder l'arc qui convient (abscisse pour cos, ordonnée pour sin). 4. L'écrire dans l'intervalle demandé, avec les bonnes bornes.
:::

::: figure En vert, les points du cercle dont l'abscisse est inférieure ou égale à −1/2
<svg viewBox="0 0 290 230"><title>Cercle trigonométrique : arc situé à gauche de la droite d'abscisse moins un demi</title><line x1="45" y1="115" x2="260" y2="115" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="215" x2="150" y2="15" stroke="#0f172a" stroke-width="1.4"/><circle cx="150" cy="115" r="80" fill="none" stroke="#64748b" stroke-width="1.4"/><polyline points="110,45.7 105.3,48.7 100.7,52 96.5,55.5 92.5,59.4 88.7,63.6 85.3,68 82.2,72.6 79.4,77.4 76.9,82.5 74.8,87.6 73.1,92.9 71.7,98.4 70.8,103.9 70.2,109.4 70,115 70.2,120.6 70.8,126.1 71.7,131.6 73.1,137.1 74.8,142.4 76.9,147.5 79.4,152.6 82.2,157.4 85.3,162 88.7,166.4 92.5,170.6 96.5,174.5 100.7,178 105.3,181.3 110,184.3" fill="none" stroke="#0f6e56" stroke-width="5" stroke-linecap="round"/><line x1="110" y1="45.7" x2="110" y2="184.3" stroke="#b45309" stroke-width="2" stroke-dasharray="6 4"/><circle cx="110" cy="45.7" r="3.5" fill="#0f6e56"/><circle cx="110" cy="184.3" r="3.5" fill="#0f6e56"/><text x="104" y="36.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56">2π/3</text><text x="104" y="201.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56">−2π/3</text><text x="116" y="132" text-anchor="start" font-size="12" font-weight="700" fill="#b45309">−1/2</text><text x="244" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">1</text></svg>
:::

::: exemple Résoudre cos x ≤ −1/2

1. L'égalité a lieu pour x = ±2π/3 (modulo 2π).
2. Dans [0, 2π[ : S = [2π/3, 4π/3].
3. Dans ]−π, π], l'arc est coupé en π : S = ]−π, −2π/3] ∪ [2π/3, π].

:::

::: exemple Avec un décalage, puis avec la tangente

1. cos(x − π/6) > 0 : on a −π/2 < x − π/6 < π/2, donc −π/3 < x < 2π/3 (à 2kπ près).
2. tan x < 1 dans ]−π, π] : la tangente n'existe pas en ±π/2. Il reste ]−π, −3π/4[ ∪ ]−π/2, π/4[ ∪ ]π/2, π].

:::

> ⚠️ Piège classique : écrire [2π/3, −2π/3]. Un intervalle va du plus petit au plus grand ; dans ]−π, π], quand l'arc traverse π, il faut une réunion.

::: retenir
Dessine le cercle avant d'écrire. Dans ℝ, ajoute 2kπ aux deux bornes (kπ pour la tangente).
:::

::: verifie À toi : un arc en haut du cercle
Résous sin x ≥ √2/2 dans ]−π, π].

---

L'égalité a lieu en π/4 et 3π/4. L'arc au-dessus donne S = [π/4, 3π/4].
:::
