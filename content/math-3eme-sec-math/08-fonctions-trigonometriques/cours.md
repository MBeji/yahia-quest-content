# 🌊 Fonctions trigonométriques

> 💡 « Ce qui tourne finit toujours par repasser au même endroit. »

Courant alternatif, marées, battements du cœur : ces phénomènes se répètent. Ce chapitre étudie les fonctions qui les décrivent : sinus, cosinus, tangente. Les angles sont en radians.

**Boîte à outils** (en partie vue en 2ᵉ ; le reste est démontré au chapitre de trigonométrie, que tu verras plus loin) :

| x | 0 | π/6 | π/4 | π/3 | π/2 |
| --- | --- | --- | --- | --- | --- |
| cos x | 1 | √3/2 | √2/2 | 1/2 | 0 |
| sin x | 0 | 1/2 | √2/2 | √3/2 | 1 |

Pour tout réel x : cos²x + sin²x = 1, −1 ≤ cos x ≤ 1, −1 ≤ sin x ≤ 1, cos(π − x) = −cos x, sin(π − x) = sin x, cos(π + x) = −cos x, sin(π + x) = −sin x. Enfin, sin(a + b) = sin a cos b + cos a sin b, et donc sin 2x = 2 sin x cos x.

## 🔁 Fonctions périodiques

Une grande roue fait un tour toutes les 4 minutes. Ta hauteur à l'instant t est donc la même qu'à l'instant t + 4.
Comment dire cela pour une fonction ?

::: definition
**Fonction périodique** — Soit f définie sur une partie D de ℝ et T un réel non nul. f est **périodique de période T** si, pour tout x ∈ D, x + T appartient à D et f(x + T) = f(x).
:::

::: propriete
**Courbe d'une fonction périodique** — Soit f définie sur D, périodique de période T, et g la restriction de f à un intervalle [a, a + |T|]. La courbe de f se déduit de celle de g par les translations de vecteurs kT i⃗, avec k ∈ ℤ.
:::

::: figure Le motif orange, tracé sur [0, 2], se recopie de deux en deux le long de l'axe des abscisses
<svg viewBox="0 0 350 135"><title>Courbe périodique formée d'arcs identiques, le motif de départ en orange</title><line x1="10" y1="110" x2="345" y2="110" stroke="#0f172a" stroke-width="1.4"/><line x1="60" y1="125" x2="60" y2="18" stroke="#0f172a" stroke-width="1.4"/><polyline points="15,40 17.2,40.2 19.5,40.7 21.8,41.6 24,42.8 26.2,44.4 28.5,46.3 30.8,48.6 33,51.2 35.2,54.2 37.5,57.5 39.8,61.2 42,65.2 44.2,69.6 46.5,74.3 48.8,79.4 51,84.8 53.2,90.6 55.5,96.7 57.8,103.2 60,110" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,110 64.5,96.7 69,84.8 73.5,74.3 78,65.2 82.5,57.5 87,51.2 91.5,46.3 96,42.8 100.5,40.7 105,40 109.5,40.7 114,42.8 118.5,46.3 123,51.2 127.5,57.5 132,65.2 136.5,74.3 141,84.8 145.5,96.7 150,110" fill="none" stroke="#b45309" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polyline points="150,110 154.5,96.7 159,84.8 163.5,74.3 168,65.2 172.5,57.5 177,51.2 181.5,46.3 186,42.8 190.5,40.7 195,40 199.5,40.7 204,42.8 208.5,46.3 213,51.2 217.5,57.5 222,65.2 226.5,74.3 231,84.8 235.5,96.7 240,110" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polyline points="240,110 244.5,96.7 249,84.8 253.5,74.3 258,65.2 262.5,57.5 267,51.2 271.5,46.3 276,42.8 280.5,40.7 285,40 289.5,40.7 294,42.8 298.5,46.3 303,51.2 307.5,57.5 312,65.2 316.5,74.3 321,84.8 325.5,96.7 330,110" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><line x1="15" y1="107" x2="15" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="15" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−1</text><line x1="150" y1="107" x2="150" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="150" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">2</text><line x1="240" y1="107" x2="240" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="240" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">4</text><line x1="330" y1="107" x2="330" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="330" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">6</text><text x="51" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text><line x1="105" y1="22" x2="195" y2="22" stroke="#0f172a" stroke-width="1.4"/><polygon points="195,22 187,18 187,26" fill="#0f172a"/><text x="150" y="15" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">T = 2</text></svg>
:::

::: exemple Calculer une valeur lointaine

f est périodique de période 2, et f(x) = x(2 − x) pour x ∈ [0, 2[.

1. On écrit 7,5 = 1,5 + 3 × 2.
2. Donc f(7,5) = f(1,5) = 1,5 × 0,5 = 0,75.

:::

> ⚠️ Piège classique : appliquer la formule du motif hors de son intervalle. On ramène d'abord x dans l'intervalle, avec un nombre entier de périodes.

::: retenir
f(x + kT) = f(x) pour tout entier k, et la courbe se recopie par translation de kT i⃗.
:::

::: verifie À toi : remonter vers zéro
g est périodique de période 3, et g(x) = x² pour x ∈ [0, 3[. Calcule g(−5).

---

−5 = 1 − 2 × 3, donc g(−5) = g(1) = 1.
:::

## 〰️ Sinus et cosinus

M est le point du cercle trigonométrique repéré par le réel x. Après un tour complet, M retrouve sa place.
Que deviennent son abscisse et son ordonnée ?

::: definition
**Fonctions sinus et cosinus** — Le plan est muni d'un repère orthonormé direct. M est le point du cercle trigonométrique associé au réel x, de coordonnées (cos x, sin x). La fonction **sinus**, x ↦ sin x, et la fonction **cosinus**, x ↦ cos x, sont périodiques de période 2π.
:::

::: propriete
**Parité et variations** — Pour tout réel x, sin(−x) = −sin x (sinus est **impaire**) et cos(−x) = cos x (cosinus est **paire**). Sur [−π, π] :

| x sur | [−π, −π/2] | [−π/2, 0] | [0, π/2] | [π/2, π] |
| --- | --- | --- | --- | --- |
| sin x | décroît de 0 à −1 | croît de −1 à 0 | croît de 0 à 1 | décroît de 1 à 0 |
| cos x | croît de −1 à 0 | croît de 0 à 1 | décroît de 1 à 0 | décroît de 0 à −1 |

:::

::: figure La courbe du sinus (trait plein) est symétrique par rapport à O, celle du cosinus (pointillés) par rapport à l'axe des ordonnées
<svg viewBox="0 0 340 182"><title>Courbes de sinus en trait plein et de cosinus en pointillés sur [−π, 2π]</title><line x1="8" y1="85" x2="325" y2="85" stroke="#0f172a" stroke-width="1.4"/><line x1="115" y1="160" x2="115" y2="12" stroke="#0f172a" stroke-width="1.4"/><polyline points="14.5,85 19.5,93.6 24.5,102 29.5,110 34.6,117.3 39.6,123.9 44.6,129.5 49.7,134 54.7,137.3 59.7,139.3 64.7,140 69.8,139.3 74.8,137.3 79.8,134 84.8,129.5 89.9,123.9 94.9,117.3 99.9,110 104.9,102 110,93.6 115,85 120,76.4 125.1,68 130.1,60 135.1,52.7 140.1,46.1 145.2,40.5 150.2,36 155.2,32.7 160.2,30.7 165.3,30 170.3,30.7 175.3,32.7 180.3,36 185.4,40.5 190.4,46.1 195.4,52.7 200.5,60 205.5,68 210.5,76.4 215.5,85 220.6,93.6 225.6,102 230.6,110 235.6,117.3 240.7,123.9 245.7,129.5 250.7,134 255.7,137.3 260.8,139.3 265.8,140 270.8,139.3 275.8,137.3 280.9,134 285.9,129.5 290.9,123.9 296,117.3 301,110 306,102 311,93.6 316.1,85" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="14.5,140 19.5,139.3 24.5,137.3 29.5,134 34.6,129.5 39.6,123.9 44.6,117.3 49.7,110 54.7,102 59.7,93.6 64.7,85 69.8,76.4 74.8,68 79.8,60 84.8,52.7 89.9,46.1 94.9,40.5 99.9,36 104.9,32.7 110,30.7 115,30 120,30.7 125.1,32.7 130.1,36 135.1,40.5 140.1,46.1 145.2,52.7 150.2,60 155.2,68 160.2,76.4 165.3,85 170.3,93.6 175.3,102 180.3,110 185.4,117.3 190.4,123.9 195.4,129.5 200.5,134 205.5,137.3 210.5,139.3 215.5,140 220.6,139.3 225.6,137.3 230.6,134 235.6,129.5 240.7,123.9 245.7,117.3 250.7,110 255.7,102 260.8,93.6 265.8,85 270.8,76.4 275.8,68 280.9,60 285.9,52.7 290.9,46.1 296,40.5 301,36 306,32.7 311,30.7 316.1,30" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><line x1="14.5" y1="82" x2="14.5" y2="88" stroke="#0f172a" stroke-width="1.4"/><text x="14.5" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−π</text><line x1="215.5" y1="82" x2="215.5" y2="88" stroke="#0f172a" stroke-width="1.4"/><text x="215.5" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">π</text><line x1="316.1" y1="82" x2="316.1" y2="88" stroke="#0f172a" stroke-width="1.4"/><text x="316.1" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">2π</text><text x="115" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="107" y="26" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">1</text><text x="165.3" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">sin</text><text x="312.1" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">cos</text></svg>
:::

::: propriete
**Décalage** — Soit a un réel. Les fonctions x ↦ sin(x + a) et x ↦ cos(x + a) sont périodiques de période 2π. La courbe de x ↦ f(x + a) est l'image de celle de f par la translation de vecteur −a i⃗.
:::

::: exemple Tracer la courbe de x ↦ sin(x + 1)

1. On part de la courbe de sinus.
2. On la translate de −1 i⃗, c'est-à-dire d'une unité vers la gauche.
3. Le point O de la courbe de sinus arrive au point (−1, 0).

:::

> ⚠️ Piège classique : translater vers la droite pour x + a avec a > 0. La courbe va vers la gauche : le vecteur est −a i⃗.

::: retenir
sin impaire, cos paire, toutes deux de période 2π. Il suffit de les connaître sur [0, π].
:::

::: verifie À toi : comparer sans calculatrice
Compare sin 2 et sin 3, sachant que π/2 < 2 < 3 < π.

---

Sinus décroît sur [π/2, π], donc sin 2 > sin 3.
:::

## 🎯 Trois limites en zéro

En x = 0, le quotient (sin x)/x n'existe pas.
De quel nombre s'approche-t-il pourtant ?

Pour x ∈ ]0, π/2[, A et B sont les points du cercle trigonométrique associés à 0 et à x ; C est le point de (OB) sur la tangente en A, et H est le projeté de B sur (OA), avec BH = sin x. On compare les aires : triangle OAB < secteur OAB < triangle OAC, soit (sin x)/2 < x/2 < (sin x)/(2 cos x). On obtient sin x < x < (sin x)/(cos x).

::: figure Le triangle OAB tient dans le secteur, qui tient dans le triangle OAC : d'où l'encadrement de x
<svg viewBox="0 0 250 215"><title>Triangle OAB, secteur OAB et triangle OAC emboîtés</title><line x1="40" y1="190" x2="240" y2="190" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="190" x2="205" y2="36.3" stroke="#0f172a" stroke-width="1.4"/><line x1="205" y1="190" x2="205" y2="36.3" stroke="#b45309" stroke-width="2.4"/><line x1="205" y1="190" x2="160.7" y2="77.5" stroke="#0f6e56" stroke-width="2.4"/><polyline points="205,190 204.9,183.8 204.5,177.6 204,171.5 203.1,165.3 202.1,159.2 200.8,153.2 199.3,147.2 197.6,141.2 195.7,135.4 193.5,129.6 191.2,123.9 188.6,118.2 185.8,112.7 182.8,107.3 179.6,102 176.2,96.8 172.6,91.8 168.8,86.9 164.9,82.1 160.7,77.5" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><line x1="160.7" y1="77.5" x2="160.7" y2="190" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="40" cy="190" r="3.5" fill="#0f172a"/><circle cx="205" cy="190" r="3.5" fill="#0f172a"/><circle cx="160.7" cy="77.5" r="3.5" fill="#0f172a"/><circle cx="205" cy="36.3" r="3.5" fill="#0f172a"/><text x="30" y="195" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text><text x="215" y="206" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">A</text><text x="150.7" y="69.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">B</text><text x="217" y="38.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">C</text><text x="160.7" y="207" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">H</text><text x="78" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">x</text></svg>
:::

On en tire cos x < (sin x)/x < 1, encadrement encore vrai pour x ∈ ]−π/2, 0[ par parité. La fonction cosinus étant continue en 0, le quotient est coincé entre deux quantités qui tendent vers 1 (on admet ce passage à la limite).

::: propriete
**Limites usuelles** — lim x→0 (sin x)/x = 1 ; lim x→0 (1 − cos x)/x = 0 ; lim x→0 (1 − cos x)/x² = 1/2.
:::

De plus, sin x ≤ x pour tout réel x ≥ 0.

::: exemple Limite de sin(3x)/x en 0

1. On fait apparaître le même réel en haut et en bas : sin(3x)/x = 3 × sin(3x)/(3x).
2. Quand x tend vers 0, X = 3x tend vers 0 et (sin X)/X tend vers 1.
3. La limite vaut 3.

:::

> ⚠️ Piège classique : répondre 1 pour sin(3x)/x. La limite (sin X)/X = 1 exige le même X au numérateur et au dénominateur.

::: retenir
Fais apparaître (sin X)/X ou (1 − cos X)/X², avec le même X en haut et en bas.
:::

::: verifie À toi : deux limites à combiner
Calcule la limite en 0 de (1 − cos x)/(x sin x).

---

Le quotient s'écrit [(1 − cos x)/x²] × [x/sin x]. La limite vaut 1/2 × 1 = 1/2.
:::

## 📐 Dériver sinus et cosinus

La courbe du sinus monte avec une pente égale à 1 à l'origine, puis s'aplatit au sommet.
Quelle fonction donne sa pente en chaque point ?

::: propriete
**Théorème** — Les fonctions sinus et cosinus sont dérivables sur ℝ. Pour tout réel x, (sin)′(x) = cos x et (cos)′(x) = −sin x.
:::

La preuve utilise le taux : (sin(a + h) − sin a)/h = sin a × (cos h − 1)/h + cos a × (sin h)/h, qui tend vers cos a.

Les règles de somme, produit, quotient et puissance s'appliquent. Une dérivée donne aussi l'approximation affine f(a + h) ≃ f(a) + f′(a)h. Au voisinage de 0 : sin h ≃ h et cos h ≃ 1.

::: exemple Dériver, puis lire une limite

1. f(x) = cos²x = (cos x)², donc f′(x) = 2 × (−sin x) × cos x = −2 sin x cos x.
2. La limite de (sin x − 1/2)/(x − π/6) en π/6 est le nombre dérivé de sinus en π/6.
3. Elle vaut cos(π/6) = √3/2.

:::

> ⚠️ Piège classique : (cos)′ = sin. La dérivée du cosinus porte un signe moins ; celle du sinus n'en porte pas.

> ⚠️ Piège classique : dériver un produit facteur par facteur. (uv)′ = u′v + uv′.

::: retenir
sin′ = cos et cos′ = −sin. Une limite en a de la forme (f(x) − f(a))/(x − a) vaut f′(a).
:::

::: verifie À toi : estimer un sinus
Donne une valeur approchée de sin(0,003) et de sin(−0,002).

---

sin h ≃ h : on trouve 0,003 et −0,002.
:::

## 📈 La fonction tangente

La pente de la droite (OM) vaut (sin x)/(cos x), quand cos x n'est pas nul.
Comment varie ce quotient ?

::: definition
**Fonction tangente** — On appelle fonction tangente, notée tan, la fonction x ↦ (sin x)/(cos x), définie pour x ≠ π/2 + kπ, k ∈ ℤ.
:::

::: propriete
**Propriétés** — tan est impaire et périodique de période π. Elle est dérivable en tout x ≠ π/2 + kπ, et (tan)′(x) = 1 + tan²x. Elle est donc strictement croissante sur ]−π/2, π/2[, avec lim −∞ en −π/2 à droite et +∞ en π/2 à gauche. Les droites x = π/2 + kπ sont des asymptotes.
:::

::: figure La même branche croissante se répète tous les π ; entre deux branches, la courbe retombe de +∞ à −∞
<svg viewBox="0 0 342 230"><title>Courbe de la tangente : trois branches croissantes séparées par des asymptotes verticales</title><line x1="8" y1="110" x2="334" y2="110" stroke="#0f172a" stroke-width="1.4"/><line x1="170" y1="215" x2="170" y2="8" stroke="#0f172a" stroke-width="1.4"/><line x1="14.5" y1="10" x2="14.5" y2="210" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="118.2" y1="10" x2="118.2" y2="210" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="221.8" y1="10" x2="221.8" y2="210" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="325.5" y1="10" x2="325.5" y2="210" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><polyline points="21.9,206.8 25,176.5 28.2,159.8 31.4,149.1 34.6,141.6 37.7,135.9 40.9,131.3 44.1,127.6 47.3,124.3 50.4,121.5 53.6,118.9 56.8,116.5 60,114.3 63.2,112.1 66.3,110 69.5,107.9 72.7,105.7 75.9,103.5 79,101.1 82.2,98.5 85.4,95.7 88.6,92.4 91.7,88.7 94.9,84.1 98.1,78.4 101.3,70.9 104.4,60.2 107.6,43.5 110.8,13.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="125.5,206.8 128.7,176.5 131.9,159.8 135.1,149.1 138.2,141.6 141.4,135.9 144.6,131.3 147.8,127.6 150.9,124.3 154.1,121.5 157.3,118.9 160.5,116.5 163.6,114.3 166.8,112.1 170,110 173.2,107.9 176.4,105.7 179.5,103.5 182.7,101.1 185.9,98.5 189.1,95.7 192.2,92.4 195.4,88.7 198.6,84.1 201.8,78.4 204.9,70.9 208.1,60.2 211.3,43.5 214.5,13.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="229.2,206.8 232.4,176.5 235.6,159.8 238.7,149.1 241.9,141.6 245.1,135.9 248.3,131.3 251.4,127.6 254.6,124.3 257.8,121.5 261,118.9 264.1,116.5 267.3,114.3 270.5,112.1 273.7,110 276.8,107.9 280,105.7 283.2,103.5 286.4,101.1 289.6,98.5 292.7,95.7 295.9,92.4 299.1,88.7 302.3,84.1 305.4,78.4 308.6,70.9 311.8,60.2 315,43.5 318.1,13.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="66.3" y1="107" x2="66.3" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="76.3" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−π</text><line x1="273.7" y1="107" x2="273.7" y2="113" stroke="#0f172a" stroke-width="1.4"/><text x="283.7" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">π</text><text x="179" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">O</text><text x="221.8" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">π/2</text><text x="118.2" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−π/2</text></svg>
:::

::: exemple Comparer tan x et x sur [0, π/2[

1. On pose d(x) = tan x − x.
2. d′(x) = 1 + tan²x − 1 = tan²x ≥ 0 : d est croissante.
3. d(0) = 0, donc tan x ≥ x sur [0, π/2[.

:::

> ⚠️ Piège classique : dire « tan est croissante sur son ensemble de définition ». Elle croît sur chaque intervalle ]−π/2 + kπ, π/2 + kπ[, pas d'une branche à l'autre : tan(π/4) = 1 et tan(3π/4) = −1.

::: retenir
tan : période π, impaire, dérivée 1 + tan²x. On l'étudie sur [0, π/2[.
:::

::: verifie À toi : une limite par la dérivée
Calcule la limite de (tan x − 1)/(x − π/4) quand x tend vers π/4.

---

C'est le nombre dérivé de tan en π/4 : 1 + 1² = 2.
:::

## ⚡ Les fonctions x ↦ sin(ωx + a) et x ↦ cos(ωx + a)

La tension du secteur s'écrit U(t) = U_m sin(ωt + φ), avec U_m la tension maximale.
Au bout de combien de temps se répète-t-elle ?

::: propriete
**Période et dérivée** — Soit ω et a deux réels, ω ≠ 0. Les fonctions f : x ↦ sin(ωx + a) et g : x ↦ cos(ωx + a) sont périodiques de période 2π/ω (donc aussi 2π/|ω|). Elles sont dérivables sur ℝ, avec f′(x) = ω cos(ωx + a) et g′(x) = −ω sin(ωx + a).
:::

::: figure La courbe de sin 2x (trait plein) oscille deux fois plus vite que celle de sin x (pointillés)
<svg viewBox="0 0 345 160"><title>Sur [0, 2π], la courbe de sin 2x fait deux vagues quand celle de sin x en fait une</title><line x1="10" y1="75" x2="335" y2="75" stroke="#0f172a" stroke-width="1.4"/><line x1="30" y1="140" x2="30" y2="12" stroke="#0f172a" stroke-width="1.4"/><polyline points="30,75 37.2,67.2 44.5,59.5 51.7,52.3 58.9,45.6 66.1,39.6 73.4,34.5 80.6,30.4 87.8,27.4 95,25.6 102.3,25 109.5,25.6 116.7,27.4 123.9,30.4 131.2,34.5 138.4,39.6 145.6,45.6 152.8,52.3 160.1,59.5 167.3,67.2 174.5,75 181.7,82.8 189,90.5 196.2,97.7 203.4,104.4 210.6,110.4 217.9,115.5 225.1,119.6 232.3,122.6 239.5,124.4 246.8,125 254,124.4 261.2,122.6 268.4,119.6 275.7,115.5 282.9,110.4 290.1,104.4 297.3,97.7 304.6,90.5 311.8,82.8 319,75" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><polyline points="30,75 35.2,63.9 40.3,53.3 45.5,43.8 50.6,35.9 55.8,30 61,26.3 66.1,25 71.3,26.3 76.5,30 81.6,35.9 86.8,43.8 91.9,53.3 97.1,63.9 102.3,75 107.4,86.1 112.6,96.7 117.7,106.2 122.9,114.1 128.1,120 133.2,123.7 138.4,125 143.5,123.7 148.7,120 153.9,114.1 159,106.2 164.2,96.7 169.4,86.1 174.5,75 179.7,63.9 184.8,53.3 190,43.8 195.2,35.9 200.3,30 205.5,26.3 210.6,25 215.8,26.3 221,30 226.1,35.9 231.3,43.8 236.4,53.3 241.6,63.9 246.8,75 251.9,86.1 257.1,96.7 262.3,106.2 267.4,114.1 272.6,120 277.7,123.7 282.9,125 288.1,123.7 293.2,120 298.4,114.1 303.5,106.2 308.7,96.7 313.9,86.1 319,75" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="174.5" y1="72" x2="174.5" y2="78" stroke="#0f172a" stroke-width="1.4"/><text x="174.5" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">π</text><line x1="319" y1="72" x2="319" y2="78" stroke="#0f172a" stroke-width="1.4"/><text x="319" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">2π</text><text x="30" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="23" y="29" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">1</text></svg>
:::

La période se vérifie directement : ω(x + 2π/ω) + a = ωx + a + 2π.

::: exemple Étudier f(x) = cos(2x − π/3) sur une période

1. Une période est 2π/2 = π : on étudie f sur [π/6, 7π/6].
2. f′(x) = −2 sin(2x − π/3). Quand x va de π/6 à 2π/3, l'angle 2x − π/3 va de 0 à π : f′ ≤ 0.
3. f décroît donc de 1 à −1, puis croît de −1 à 1 sur [2π/3, 7π/6].

:::

> ⚠️ Piège classique : prendre ω pour la période, ou 2π pour toutes. Une période de sin(ωx + a) est 2π/|ω|.

> ⚠️ Piège classique : oublier le facteur ω en dérivant.

::: retenir
Période 2π/|ω|, valeurs dans [−1, 1], dérivée multipliée par ω.
:::

::: verifie À toi : lire une tension
La tension est U(t) = 3 sin(100πt), en volts, avec t en secondes. Donne sa valeur maximale et une période.

---

Le maximum vaut 3 V. Une période est 2π/(100π) = 0,02 s.
:::

## 🧭 Étudier, résoudre, optimiser

Une courbe périodique est infinie.
Comment l'étudier avec un seul tableau ?

::: propriete
**Plan d'étude** — 1. Ensemble de définition. 2. Période T : on étudie sur un intervalle de longueur |T|. 3. Parité : si f est paire ou impaire, on peut n'étudier que [0, |T|/2]. 4. Signe de f′ et tableau de variation. 5. Tracé, puis symétries et translations.
:::

Pour résoudre f(x) = k avec la courbe, on compte ses points communs avec la droite y = k. Dans une période, une même valeur est souvent atteinte plusieurs fois : pense à x et −x pour le cosinus, à x et π − x pour le sinus.

::: exemple Le plus grand rectangle sous un demi-cercle

Un rectangle a un côté sur le diamètre d'un demi-cercle de centre O et de rayon 1. Dans un repère orthonormé d'origine O, un sommet est M(cos θ, sin θ), avec θ ∈ ]0, π/2[.

1. L'aire vaut S(θ) = 2 cos θ × sin θ.
2. S′(θ) = 2(cos²θ − sin²θ) = 2(cos θ − sin θ)(cos θ + sin θ).
3. S′ est positive avant π/4 et négative après : l'aire maximale est S(π/4) = 1.

:::

> ⚠️ Piège classique : ne garder qu'une solution par période. Sur [0, 2π], l'équation sin x = 1/2 en a deux : π/6 et 5π/6.

::: retenir
Période, parité, dérivée. Dans un problème d'optimisation, précise toujours l'intervalle de la variable.
:::

::: verifie À toi : réduire l'intervalle
Sur quel intervalle suffit-il d'étudier x ↦ cos(3x) ?

---

Une période est 2π/3 et la fonction est paire : [0, π/3] suffit.
:::
