# ⚔️ Équations et inéquations trigonométriques — retrouver les angles

> 💡 «Une valeur, deux points : sur le cercle, on voit toutes les solutions.»

Jusqu'ici, on partait d'un angle pour calculer son cosinus ou son sinus. Ici, on fait le chemin inverse : la tension, la hauteur ou la pente est connue, et l'on cherche tous les angles qui la donnent. Huit notions, chacune vérifiée sur place.

Dans tout le chapitre, le plan orienté est muni d'un repère orthonormé (O, i⃗, j⃗) ; C est le cercle trigonométrique et A, B, A', B' ses points tels que OA⃗ = i⃗, OB⃗ = j⃗, OA'⃗ = −i⃗, OB'⃗ = −j⃗. La lettre k désigne toujours un entier relatif. Résoudre « dans ℝ » demande tous les réels ; résoudre « dans un intervalle » demande seulement ceux qu'il contient.

## 🎯 L'équation cos x = a

Une tension alternative vaut u = 10 cos x volts, x étant la phase en radians. Un composant s'enclenche quand u = 5.
Pour quelles phases cela arrive-t-il ?

::: propriete
Pour tous réels x et y : cos x = cos y équivaut à x = y + 2kπ ou x = −y + 2kπ, k ∈ ℤ.
Si a ∉ [−1 ; 1], l'équation cos x = a n'a pas de solution dans ℝ.
Si a ∈ [−1 ; 1], on choisit α tel que cos α = a, et S = {α + 2kπ, k ∈ ℤ} ∪ {−α + 2kπ, k ∈ ℤ}.
:::

::: figure Les points M et M' ont la même abscisse 1/2 : leurs angles sont π/3 et −π/3
<svg viewBox="0 0 340 270"><title>Les deux points du cercle d'abscisse 1/2</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="159.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><line x1="220.0" y1="48.4" x2="220.0" y2="221.6" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="170.0" y1="135.0" x2="220.0" y2="48.4" stroke="#0f172a" stroke-width="1.4"/><line x1="170.0" y1="135.0" x2="220.0" y2="221.6" stroke="#0f172a" stroke-width="1.4"/><circle cx="220.0" cy="48.4" r="4" fill="#0f6e56"/><circle cx="220.0" cy="221.6" r="4" fill="#0f6e56"/><circle cx="220.0" cy="135.0" r="4" fill="#0f172a"/><text x="228.5" y="37.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M : π/3</text><text x="228.5" y="240.3" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M' : −π/3</text><text x="238.0" y="128.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1/2</text></svg>
:::

Sur la figure, l'équation cos x = 1/2 demande les points d'abscisse 1/2 : la droite en pointillés en donne deux, symétriques par rapport à (OA).

::: exemple La phase qui donne 5 volts

1. 10 cos x = 5 donne cos x = 1/2, en divisant par 10.
2. cos(π/3) = 1/2, donc α = π/3 convient : c'est une valeur du tableau.
3. S = {π/3 + 2kπ, k ∈ ℤ} ∪ {−π/3 + 2kπ, k ∈ ℤ}, car deux points ont cette abscisse.

:::

::: exemple Une valeur négative

1. On résout cos x = −√2/2. Le réel 3π/4 convient : son point est à gauche de (OB).
2. S = {3π/4 + 2kπ} ∪ {−3π/4 + 2kπ}, k ∈ ℤ, par la règle précédente.

:::

::: piege
**Erreur : ne garder que x = π/3 + 2kπ.** Elle tente parce qu'on n'a trouvé qu'un angle dans le tableau. Mais le symétrique par rapport à (OA) a la même abscisse : la famille −π/3 + 2kπ convient aussi.
:::

Trois cas n'ont qu'une famille à écrire : cos x = 1 donne x = 2kπ ; cos x = −1 donne x = π + 2kπ ; cos x = 0 donne x = π/2 + kπ.

::: verifie À toi : cos x = −1/2
Résoudre dans ℝ.

---

cos(2π/3) = −1/2, donc S = {2π/3 + 2kπ} ∪ {−2π/3 + 2kπ}, k ∈ ℤ : deux points symétriques par rapport à (OA).
:::

::: retenir
Pour a ∈ [−1 ; 1] et cos α = a : cos x = a équivaut à x = ±α + 2kπ ; pour a hors de [−1 ; 1], aucune solution.
:::

## 📏 L'équation sin x = b

Dans un mécanisme à coulisse, la hauteur d'un piston est h = 2 sin x centimètres, x étant l'angle de la manivelle.
Pour quels angles a-t-on h = √3 ?

::: propriete
Pour tous réels x et y : sin x = sin y équivaut à x = y + 2kπ ou x = π − y + 2kπ, k ∈ ℤ.
Si b ∉ [−1 ; 1], l'équation sin x = b n'a pas de solution dans ℝ.
Si b ∈ [−1 ; 1], on choisit α tel que sin α = b, et S = {α + 2kπ, k ∈ ℤ} ∪ {π − α + 2kπ, k ∈ ℤ}.
:::

::: figure Deux points du cercle ont pour ordonnée √3/2 : leurs angles sont π/3 et 2π/3
<svg viewBox="0 0 340 270"><title>Les deux points du cercle d'ordonnée racine de 3 sur 2</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="159.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><line x1="220.0" y1="48.4" x2="120.0" y2="48.4" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="170.0" y1="135.0" x2="220.0" y2="48.4" stroke="#0f172a" stroke-width="1.4"/><line x1="170.0" y1="135.0" x2="120.0" y2="48.4" stroke="#0f172a" stroke-width="1.4"/><circle cx="220.0" cy="48.4" r="4" fill="#b45309"/><circle cx="120.0" cy="48.4" r="4" fill="#b45309"/><circle cx="170.0" cy="48.4" r="4" fill="#0f172a"/><text x="228.5" y="37.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/3</text><text x="111.5" y="37.7" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2π/3</text><text x="190.0" y="65.4" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">√3/2</text></svg>
:::

Sur la figure, les deux points d'ordonnée √3/2 sont symétriques par rapport à (OB) : d'où la seconde famille π − α.

::: exemple Le piston à √3 cm

1. 2 sin x = √3 donne sin x = √3/2.
2. α = π/3 convient, par le tableau des valeurs.
3. S = {π/3 + 2kπ} ∪ {2π/3 + 2kπ}, k ∈ ℤ, car π − π/3 = 2π/3.

:::

::: exemple Une valeur négative

1. On résout sin x = −1/2 : α = −π/6 convient.
2. π − α = 7π/6, donc S = {−π/6 + 2kπ} ∪ {7π/6 + 2kπ}, k ∈ ℤ.

:::

::: piege
**Erreur : écrire x = π/3 + 2kπ ou x = −π/3 + 2kπ.** Elle tente parce que c'est la règle du cosinus. Mais sin(−π/3) = −√3/2 : pour le sinus, le second angle est π − α.
:::

Cas particuliers : sin x = 0 donne x = kπ ; sin x = 1 donne x = π/2 + 2kπ ; sin x = −1 donne x = −π/2 + 2kπ.

::: verifie À toi : sin x = √2/2
Résoudre dans ℝ.

---

α = π/4 convient et π − π/4 = 3π/4 : S = {π/4 + 2kπ} ∪ {3π/4 + 2kπ}, k ∈ ℤ.
:::

::: retenir
Pour b ∈ [−1 ; 1] et sin α = b : sin x = b équivaut à x = α + 2kπ ou x = π − α + 2kπ.
:::

## 📐 L'équation tan x = c

La pente d'une poutre d'angle x avec l'horizontale est tan x. Une notice impose la pente √3.
Quels angles donnent cette pente ?

::: propriete
tan x n'existe que pour x ≠ π/2 + kπ. Pour α et x hors de ces valeurs interdites : tan x = tan α équivaut à x = α + kπ, k ∈ ℤ.
Pour tout réel c, il existe un α de ]−π/2 ; π/2[ tel que tan α = c.
:::

::: figure La droite par les points d'angles π/3 et 4π/3 coupe la tangente en A au point T d'ordonnée √3
<svg viewBox="0 0 340 270"><title>Deux points opposés du cercle pour une même tangente</title><circle cx="150" cy="170" r="80" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="170.0" x2="275.0" y2="170.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="150.0" y1="262.0" x2="150.0" y2="20.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="230.0" y1="262.0" x2="230.0" y2="15.0" stroke="#94a3b8" stroke-width="1.6"/><line x1="110.0" y1="239.3" x2="230.0" y2="31.4" stroke="#0f172a" stroke-width="1.4"/><line x1="230.0" y1="170.0" x2="230.0" y2="31.4" stroke="#b45309" stroke-width="3.5"/><circle cx="190.0" cy="100.7" r="4" fill="#0f6e56"/><circle cx="110.0" cy="239.3" r="4" fill="#0f6e56"/><circle cx="230.0" cy="31.4" r="4" fill="#b45309"/><text x="243.0" y="187.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="163.0" y="187.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="213.0" y="104.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/3</text><text x="102.0" y="258.3" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">4π/3</text><text x="244.0" y="35.4" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">T : √3</text></svg>
:::

Sur la figure, deux points diamétralement opposés donnent le même point T : les solutions se répètent tous les demi-tours.

::: exemple La pente √3

1. tan(π/3) = √3, donc α = π/3.
2. tan x = √3 équivaut à x = π/3 + kπ, k ∈ ℤ : une seule famille, de période π.

:::

::: exemple Avec un coefficient : tan 2x = −√3/3

1. L'équation exige 2x ≠ π/2 + kπ, soit x ≠ π/4 + kπ/2.
2. −√3/3 = tan(−π/6), donc 2x = −π/6 + kπ.
3. x = −π/12 + kπ/2 : on divise aussi kπ par 2. Aucune de ces valeurs n'est interdite.

:::

::: piege
**Erreur : écrire x = π/3 + 2kπ pour tan x = √3.** Elle tente parce que cos et sin ont la période 2π. La tangente a la période π : on perdrait le point opposé, d'angle 4π/3.
:::

Cas limite : tan x = 0 équivaut à sin x = 0, donc x = kπ.

::: verifie À toi : tan x = −1
Donner les valeurs interdites, puis résoudre dans ℝ.

---

Il faut x ≠ π/2 + kπ. Comme tan(−π/4) = −1, S = {−π/4 + kπ, k ∈ ℤ} ; aucune valeur trouvée n'est interdite.
:::

::: retenir
Hors des valeurs interdites π/2 + kπ : tan x = tan α équivaut à x = α + kπ.
:::

## 🔗 Comparer deux angles : cos u = cos v, sin u = sin v

Deux signaux, cos 2x et cos(x + π/4), prennent la même valeur à certains instants x.
Comment les trouver, quand les deux membres contiennent l'inconnue ?

::: methode
On applique les équivalences des notions précédentes avec u et v à la place de x et y, puis on isole x dans chaque famille. Le terme 2kπ se divise comme le reste.
Pour cos u = sin v, on écrit d'abord sin v = cos(π/2 − v). Pour sin u = cos v, on écrit cos v = sin(π/2 − v).
:::

::: exemple cos 2x = cos(x + π/4)

1. Première famille : 2x = x + π/4 + 2kπ, donc x = π/4 + 2kπ.
2. Seconde famille : 2x = −x − π/4 + 2kπ, donc 3x = −π/4 + 2kπ.
3. x = −π/12 + 2kπ/3, en divisant aussi 2kπ par 3.

:::

::: exemple sin 3x = cos x

1. cos x = sin(π/2 − x), donc l'équation devient sin 3x = sin(π/2 − x).
2. 3x = π/2 − x + 2kπ donne x = π/8 + kπ/2.
3. 3x = π − (π/2 − x) + 2kπ donne 2x = π/2 + 2kπ, donc x = π/4 + kπ.

:::

::: piege
**Erreur : passer de 3x = π/2 + 2kπ à x = π/6 + 2kπ.** Elle tente parce qu'on ne divise que le terme visible. La division porte sur tout le membre : x = π/6 + 2kπ/3.
:::

Cas limite : avec une tangente, une valeur trouvée peut être interdite. Dans cos x (tan x − 1) = 0, on rejette cos x = 0, car tan x n'y existe pas. Il reste tan x = 1, donc x = π/4 + kπ.

::: verifie À toi : sin 2x = sin(x + π/6)
Résoudre dans ℝ.

---

2x = x + π/6 + 2kπ donne x = π/6 + 2kπ. Ou 2x = π − x − π/6 + 2kπ, soit 3x = 5π/6 + 2kπ, donc x = 5π/18 + 2kπ/3.
:::

::: retenir
cos u = cos v ⇔ u = ±v + 2kπ ; sin u = sin v ⇔ u = v + 2kπ ou u = π − v + 2kπ ; on isole x dans chaque famille.
:::

## 🪟 Les solutions dans un intervalle

Un capteur n'observe qu'un tour : la phase x reste dans ]−π ; π].
Quelles solutions de cos 2x = √3/2 voit-il ?

::: methode
On résout d'abord dans ℝ. Puis, pour chaque famille, on encadre l'expression par les bornes de l'intervalle et l'on garde les entiers k possibles. Chaque borne est prise ou non selon son crochet.
:::

::: exemple cos 2x = √3/2 dans ]−π ; π]

1. 2x = ±π/6 + 2kπ, donc x = π/12 + kπ ou x = −π/12 + kπ.
2. Pour π/12 + kπ : k = −1 et k = 0 conviennent, soit −11π/12 et π/12.
3. Pour −π/12 + kπ : −π < −π/12 + kπ ≤ π donne −11/12 < k ≤ 13/12, donc k = 0 ou k = 1, soit −π/12 et 11π/12.
4. S = {−11π/12 ; −π/12 ; π/12 ; 11π/12} : quatre solutions.

:::

::: piege
**Erreur : ne prendre que k = 0.** Elle tente parce que la première valeur trouvée est dans l'intervalle. Mais k peut être négatif ou positif : on teste les entiers voisins jusqu'à sortir de l'intervalle.
:::

::: propriete
Sur un intervalle, l'ensemble des solutions se donne en liste. L'équation cos x = a, avec a ∈ ]−1 ; 1[, a deux solutions dans [0 ; 2π[. Si l'intervalle dure plusieurs tours, chaque tour en ajoute.
:::

Cas limite : dans [0 ; 2π], l'équation sin x = 0 a trois solutions, 0, π et 2π, car les deux bornes sont comprises.

::: verifie À toi : cos(x − π/4) = 0 dans [0 ; 2π[
Donner les solutions.

---

x − π/4 = π/2 + kπ, donc x = 3π/4 + kπ. Dans [0 ; 2π[ : 3π/4 (k = 0) et 7π/4 (k = 1).
:::

::: retenir
Résoudre dans ℝ, puis choisir les entiers k qui placent la solution dans l'intervalle, bornes comprises selon le crochet.
:::

## 🧩 Se ramener à une équation simple

Une puissance fournie par un montage conduit à 2cos²x − 3cos x + 1 = 0.
Comment résoudre une équation qui contient un carré ou un produit ?

::: methode
Pour un polynôme en cos x (ou sin x), on pose t = cos x, avec t ∈ [−1 ; 1], on résout en t, puis on revient à x. Toute racine hors de [−1 ; 1] est rejetée.
Pour un produit, on rassemble tout dans un membre, on factorise, puis chaque facteur nul donne des solutions.
:::

::: exemple 2cos²x − 3cos x + 1 = 0 dans ℝ

1. Avec t = cos x : 2t² − 3t + 1 = 0, de racines 1 et 1/2.
2. Les deux sont dans [−1 ; 1] : cos x = 1 ou cos x = 1/2.
3. S = {2kπ} ∪ {π/3 + 2kπ} ∪ {−π/3 + 2kπ}, k ∈ ℤ.

:::

::: exemple sin 2x = sin x dans [0 ; 2π[

1. sin 2x = 2 sin x cos x, donc sin x (2cos x − 1) = 0.
2. sin x = 0 donne 0 et π ; cos x = 1/2 donne π/3 et 5π/3.
3. S = {0 ; π/3 ; π ; 5π/3}.

:::

::: piege
**Erreur : diviser les deux membres de 2 sin x cos x = sin x par sin x.** Elle tente parce que le calcul devient court. Mais on perd les solutions où sin x = 0, ici 0 et π : on factorise au lieu de diviser.
:::

Cas limite : avec t = tan x, aucune racine n'est rejetée, car une tangente prend toutes les valeurs réelles. Ainsi tan²x = 3 donne tan x = √3 ou tan x = −√3, donc x = π/3 + kπ ou x = −π/3 + kπ.

::: verifie À toi : 2sin²x + sin x − 1 = 0
Résoudre dans ℝ.

---

t = sin x : 2t² + t − 1 = 0, de racines −1 et 1/2. Donc x = −π/2 + 2kπ, ou x = π/6 + 2kπ, ou x = 5π/6 + 2kπ.
:::

::: retenir
Poser t (avec t ∈ [−1 ; 1]) ou factoriser ; ne jamais diviser par une expression qui peut s'annuler.
:::

## 🌗 Les inéquations cos x ≥ a et sin x ≥ a

Un voyant s'allume quand la tension u = 10 sin x dépasse 5 V.
Sur quels intervalles de phase est-il allumé ?

::: methode
On repère les deux points du cercle où il y a égalité, puis on choisit l'arc qui répond à l'inégalité : les points d'abscisse supérieure à a pour cos x > a, d'ordonnée supérieure à a pour sin x > a. On lit l'arc dans le sens direct, et l'on ajoute 2kπ pour tout ℝ.
:::

::: figure Arc en orange des points d'ordonnée strictement supérieure à 1/2 ; les extrémités, creuses, sont exclues
<svg viewBox="0 0 340 270"><title>Arc des points d'ordonnée strictement supérieure à 1/2</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="159.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><polyline points="256.6,85.0 255.3,82.9 254.0,80.8 252.7,78.7 251.3,76.7 249.8,74.7 248.3,72.8 246.7,70.9 245.1,69.0 243.5,67.2 241.8,65.4 240.1,63.6 238.3,61.9 236.5,60.3 234.6,58.7 232.7,57.1 230.8,55.6 228.8,54.1 226.8,52.7 224.7,51.3 222.6,50.0 220.5,48.7 218.4,47.5 216.2,46.3 214.0,45.2 211.8,44.2 209.5,43.2 207.3,42.2 205.0,41.3 202.7,40.5 200.3,39.7 198.0,39.0 195.6,38.3 193.2,37.7 190.8,37.2 188.4,36.7 185.9,36.3 183.5,35.9 181.1,35.6 178.6,35.4 176.2,35.2 173.7,35.1 171.2,35.0 168.8,35.0 166.3,35.1 163.8,35.2 161.4,35.4 158.9,35.6 156.5,35.9 154.1,36.3 151.6,36.7 149.2,37.2 146.8,37.7 144.4,38.3 142.0,39.0 139.7,39.7 137.3,40.5 135.0,41.3 132.7,42.2 130.5,43.2 128.2,44.2 126.0,45.2 123.8,46.3 121.6,47.5 119.5,48.7 117.4,50.0 115.3,51.3 113.2,52.7 111.2,54.1 109.2,55.6 107.3,57.1 105.4,58.7 103.5,60.3 101.7,61.9 99.9,63.6 98.2,65.4 96.5,67.2 94.9,69.0 93.3,70.9 91.7,72.8 90.2,74.7 88.7,76.7 87.3,78.7 86.0,80.8 84.7,82.9 83.4,85.0" fill="none" stroke="#b45309" stroke-width="5" stroke-linecap="butt"/><line x1="256.6" y1="85.0" x2="83.4" y2="85.0" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="256.6" cy="85.0" r="5" fill="#ffffff" stroke="#b45309" stroke-width="2"/><circle cx="83.4" cy="85.0" r="5" fill="#ffffff" stroke="#b45309" stroke-width="2"/><text x="271.3" y="80.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/6</text><text x="68.7" y="80.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">5π/6</text><text x="187.0" y="102.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1/2</text></svg>
:::

Sur la figure, les points de l'arc supérieur vont de π/6 à 5π/6 : ce sont les images des solutions de sin x > 1/2.

::: exemple sin x > 1/2 puis sin x ≤ 1/2

1. sin x = 1/2 donne π/6 et 5π/6.
2. Dans ℝ, sin x > 1/2 : S est la réunion des ]π/6 + 2kπ ; 5π/6 + 2kπ[, k ∈ ℤ.
3. Dans [0 ; 2π], sin x ≤ 1/2 prend l'autre arc : S = [0 ; π/6] ∪ [5π/6 ; 2π].

:::

::: exemple cos x > −√2/2 dans ]−π ; π]

1. cos x = −√2/2 en 3π/4 et −3π/4.
2. L'arc à droite passe par A : S = ]−3π/4 ; 3π/4[.

:::

::: exemple Avec un argument décalé : sin(x + π/6) ≥ √3/2 dans [0 ; π]

1. On pose X = x + π/6, qui décrit [π/6 ; 7π/6].
2. Sur cet intervalle, sin X ≥ √3/2 donne X ∈ [π/3 ; 2π/3].
3. En retirant π/6 : S = [π/6 ; π/2].

:::

::: piege
**Erreur : répondre « π/6 et 5π/6 » à sin x > 1/2.** Elle tente parce qu'on a résolu l'égalité. Une inéquation a des intervalles de solutions : les deux angles ne sont que les bornes, exclues ici.
:::

::: propriete
Si a > 1, cos x ≥ a n'a pas de solution ; si a < −1, tout réel convient. Pour ≤, les deux cas s'échangent, et les mêmes règles valent pour sin.
Une inéquation large garde ses bornes, une inéquation stricte les exclut.
:::

::: verifie À toi : une inégalité large
Résoudre sin x ≥ −√3/2 dans [0 ; 2π[.

---

L'égalité a lieu en 4π/3 et 5π/3. On enlève l'arc situé strictement sous l'ordonnée −√3/2 : S = [0 ; 4π/3] ∪ [5π/3 ; 2π[.
:::

::: retenir
Résoudre l'égalité, puis lire sur le cercle l'arc qui convient, avec ses bornes selon le sens strict ou large.
:::

## ⚖️ Signe d'un polynôme, d'un produit ou d'un quotient

Une grandeur d'un circuit s'écrit (2 sin x − 1)/cos x : on veut savoir quand elle est positive.
Comment trancher, quand plusieurs facteurs changent de signe ?

::: methode
Pour un trinôme en t = cos x, on cherche ses racines, son signe sur [−1 ; 1], puis on revient au cercle.
Pour un produit ou un quotient, on dresse le signe de chaque facteur sur l'intervalle. Les zéros du dénominateur sont exclus.
:::

::: figure Arc en orange des points d'abscisse strictement supérieure à −1/2, de −2π/3 à 2π/3
<svg viewBox="0 0 340 270"><title>Arc des points d'abscisse strictement supérieure à moins un demi</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="159.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><polyline points="120.0,221.6 122.2,222.8 124.4,224.0 126.6,225.1 128.8,226.1 131.1,227.1 133.4,228.1 135.7,228.9 138.0,229.8 140.4,230.5 142.8,231.2 145.2,231.9 147.6,232.5 150.0,233.0 152.4,233.4 154.9,233.8 157.3,234.2 159.8,234.5 162.3,234.7 164.7,234.9 167.2,235.0 169.7,235.0 172.2,235.0 174.6,234.9 177.1,234.7 179.6,234.5 182.1,234.3 184.5,233.9 187.0,233.6 189.4,233.1 191.8,232.6 194.2,232.0 196.6,231.4 199.0,230.7 201.4,230.0 203.7,229.1 206.0,228.3 208.3,227.4 210.6,226.4 212.9,225.3 215.1,224.3 217.3,223.1 219.5,221.9 221.6,220.7 223.7,219.4 225.8,218.0 227.8,216.6 229.8,215.1 231.8,213.6 233.7,212.1 235.6,210.5 237.5,208.8 239.3,207.1 241.0,205.4 242.8,203.6 244.4,201.8 246.1,199.9 247.7,198.0 249.2,196.1 250.7,194.1 252.1,192.1 253.5,190.0 254.8,187.9 256.1,185.8 257.4,183.7 258.5,181.5 259.7,179.3 260.7,177.0 261.8,174.8 262.7,172.5 263.6,170.2 264.5,167.8 265.2,165.5 266.0,163.1 266.6,160.7 267.2,158.3 267.8,155.9 268.3,153.5 268.7,151.0 269.1,148.6 269.4,146.1 269.6,143.7 269.8,141.2 269.9,138.7 270.0,136.2 270.0,133.8 269.9,131.3 269.8,128.8 269.6,126.3 269.4,123.9 269.1,121.4 268.7,119.0 268.3,116.5 267.8,114.1 267.2,111.7 266.6,109.3 266.0,106.9 265.2,104.5 264.5,102.2 263.6,99.8 262.7,97.5 261.8,95.2 260.7,93.0 259.7,90.7 258.5,88.5 257.4,86.3 256.1,84.2 254.8,82.1 253.5,80.0 252.1,77.9 250.7,75.9 249.2,73.9 247.7,72.0 246.1,70.1 244.4,68.2 242.8,66.4 241.0,64.6 239.3,62.9 237.5,61.2 235.6,59.5 233.7,57.9 231.8,56.4 229.8,54.9 227.8,53.4 225.8,52.0 223.7,50.6 221.6,49.3 219.5,48.1 217.3,46.9 215.1,45.7 212.9,44.7 210.6,43.6 208.3,42.6 206.0,41.7 203.7,40.9 201.4,40.0 199.0,39.3 196.6,38.6 194.2,38.0 191.8,37.4 189.4,36.9 187.0,36.4 184.5,36.1 182.1,35.7 179.6,35.5 177.1,35.3 174.6,35.1 172.2,35.0 169.7,35.0 167.2,35.0 164.7,35.1 162.3,35.3 159.8,35.5 157.3,35.8 154.9,36.2 152.4,36.6 150.0,37.0 147.6,37.5 145.2,38.1 142.8,38.8 140.4,39.5 138.0,40.2 135.7,41.1 133.4,41.9 131.1,42.9 128.8,43.9 126.6,44.9 124.4,46.0 122.2,47.2 120.0,48.4" fill="none" stroke="#b45309" stroke-width="5" stroke-linecap="butt"/><line x1="120.0" y1="48.4" x2="120.0" y2="221.6" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="120.0" cy="48.4" r="5" fill="#ffffff" stroke="#b45309" stroke-width="2"/><circle cx="120.0" cy="221.6" r="5" fill="#ffffff" stroke="#b45309" stroke-width="2"/><text x="111.5" y="37.7" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2π/3</text><text x="111.5" y="240.3" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−2π/3</text><text x="98.0" y="127.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−1/2</text></svg>
:::

Sur la figure, l'arc à droite de la droite d'abscisse −1/2 passe par A : il correspond à cos x > −1/2.

::: exemple 2cos²x − 3cos x − 2 < 0 dans [0 ; 2π[

1. t = cos x : 2t² − 3t − 2 a pour racines 2 et −1/2 ; il est négatif entre elles.
2. Sur [−1 ; 1], cela donne t > −1/2 : la racine 2 est hors de cet intervalle.
3. cos x > −1/2 : S = [0 ; 2π/3[ ∪ ]4π/3 ; 2π[.

:::

::: exemple (2 sin x − 1)/cos x ≥ 0 dans [0 ; 2π[

1. cos x = 0 en π/2 et 3π/2 : ces valeurs sont interdites.
2. 2 sin x − 1 ≥ 0 sur [π/6 ; 5π/6] et négatif ailleurs.
3. cos x > 0 sur [0 ; π/2[ ∪ ]3π/2 ; 2π[ et négatif entre π/2 et 3π/2.

| x dans | [0 ; π/6[ | ]π/6 ; π/2[ | ]π/2 ; 5π/6[ | ]5π/6 ; 3π/2[ | ]3π/2 ; 2π[ |
| --- | --- | --- | --- | --- | --- |
| 2 sin x − 1 | − | + | + | − | − |
| cos x | + | + | − | − | + |
| quotient | − | + | − | + | − |

4. Le quotient est nul en π/6 et 5π/6, donc S = [π/6 ; π/2[ ∪ [5π/6 ; 3π/2[.

:::

::: piege
**Erreur : multiplier les deux membres par cos x sans connaître son signe.** Elle tente parce que la fraction disparaît. Mais un facteur négatif renverse l'inégalité : on étudie les signes, on ne multiplie pas.
:::

::: verifie À toi : un produit
Résoudre sin x (2cos x − 1) > 0 dans ]0 ; 2π[.

---

sin x > 0 sur ]0 ; π[ et cos x > 1/2 sur ]0 ; π/3[ ; les deux signes sont négatifs sur ]π ; 5π/3[. S = ]0 ; π/3[ ∪ ]π ; 5π/3[.
:::

::: retenir
Chaque facteur a son tableau de signes ; on exclut les zéros du dénominateur et l'on ne multiplie jamais par un signe inconnu.
:::

> 🏆 Tu retrouves les angles à partir d'un cosinus, d'un sinus ou d'une tangente, tu gardes ceux d'un intervalle et tu résous des inéquations. Le cercle devient ton outil de contrôle.
