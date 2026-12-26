# ⚔️ Nombres complexes — du calcul à la géométrie

> 💡 «Un nombre complexe est à la fois un nombre que l'on calcule et un point que l'on voit.»

L'équation x² + 1 = 0 n'a aucune solution réelle. En ajoutant aux réels un nouveau nombre, on obtient des nombres qui servent à calculer et aussi à repérer des points, des longueurs et des angles. Huit notions, chacune vérifiée sur place. Dans tout le chapitre, le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗).

## 🧮 La forme algébrique

Dans ℝ, un carré n'est jamais négatif : x² = −1 est impossible. Les mathématiciens ont pourtant ajouté un nombre dont le carré vaut −1.
Comment calculer avec ce nombre nouveau ?

::: definition
On admet qu'il existe un ensemble ℂ, contenant ℝ, et un élément i de ℂ tel que **i² = −1**. Tout élément z de ℂ s'écrit de manière unique z = a + ib, avec a et b réels : c'est la **forme algébrique** de z. a = Re(z) est la **partie réelle**, b = Im(z) est la **partie imaginaire**. Si b = 0, z est **réel** ; si a = 0, z est **imaginaire pur**.
:::

La partie imaginaire est le réel b, sans le i. Selon cette définition, 0 est à la fois réel et imaginaire pur.

::: exemple Somme, différence et produit
On prend z = 4 + i et z′ = −2 + 3i.

1. On additionne séparément les parties réelles et les parties imaginaires : z + z′ = 2 + 4i.
2. De même, z − z′ = 6 − 2i.
3. Le produit se développe comme dans ℝ : (4 + i)(−2 + 3i) = −8 + 12i − 2i + 3i².
4. On remplace i² par −1 : le produit vaut −11 + 10i.

:::

::: exemple Identifier deux écritures
Trouver les réels x et y tels que (x + 2y) + i(x − y) = 8 + 2i.

1. L'écriture a + ib est unique : on peut égaler les parties réelles, puis les parties imaginaires.
2. x + 2y = 8 et x − y = 2.
3. En soustrayant : 3y = 6, donc y = 2 et x = 4.

:::

::: piege
**Erreur : remplacer i² par 1.** Elle tente parce qu'un carré est positif chez les réels. Mais i n'est pas réel : i² = −1. Ainsi (3i)² = 9i² = −9, et non 9.
:::

::: propriete
Pour z = a + ib et z′ = a′ + ib′, avec a, b, a′, b′ réels :
z + z′ = (a + a′) + i(b + b′) ; −z = −a − ib ; z z′ = (aa′ − bb′) + i(ab′ + ba′).
Les propriétés des opérations de ℝ restent vraies dans ℂ, avec i² = −1. Cas limite : z = 0 si et seulement si a = 0 et b = 0.
:::

::: verifie À toi : un carré
Écrire (3 + i)² sous forme algébrique.

---

(3 + i)² = 9 + 6i + i² = 9 + 6i − 1 = 8 + 6i.
:::

::: retenir
i² = −1 ; z = a + ib avec Re(z) = a et Im(z) = b, deux réels ; deux complexes sont égaux quand ces deux réels le sont.
:::

## 🪞 Conjugué, inverse et quotient

Le produit (3 + 4i)(3 − 4i) vaut 9 + 16 = 25 : en changeant le signe de la partie imaginaire, on a fait apparaître un réel.
Peut-on s'en servir pour diviser par un nombre complexe ?

::: definition
Le **conjugué** de z = a + ib est z̄ = a − ib.
:::

On a z z̄ = a² + b², un réel. Si z ≠ 0, il possède donc un **inverse** : 1/z = z̄/(a² + b²). Le **quotient** z/z′ (z′ ≠ 0) est le produit z × (1/z′).

::: exemple Diviser 7 + 4i par 2 − i

1. On multiplie le numérateur et le dénominateur par le conjugué du dénominateur, 2 + i.
2. Le dénominateur devient (2 − i)(2 + i) = 4 + 1 = 5, un réel.
3. Le numérateur vaut (7 + 4i)(2 + i) = 14 + 7i + 8i − 4 = 10 + 15i.
4. (7 + 4i)/(2 − i) = (10 + 15i)/5 = 2 + 3i.

:::

::: exemple Conjugué sans calculer le quotient
Donner le conjugué de (2 − 3i)/(8 + 5i).

1. Le conjugué d'un quotient est le quotient des conjugués.
2. Le résultat est (2 + 3i)/(8 − 5i), sans développer.

:::

::: piege
**Erreur : multiplier par le conjugué et oublier de diviser.** Pour 1/(2 + i), le produit par 2 − i donne 2 − i au numérateur et 5 au dénominateur : 1/(2 + i) = (2 − i)/5, et non 2 − i.
:::

::: propriete
Pour tous complexes z et z′, conj désignant le conjugué d'une expression :
conj(z + z′) = z̄ + z̄′ ; conj(z z′) = z̄ × z̄′ ; conj(zⁿ) = (z̄)ⁿ (n ∈ ℕ*) ; conj(z/z′) = z̄/z̄′ (z′ ≠ 0).
z + z̄ = 2 Re(z) et z − z̄ = 2i Im(z). z est réel ⇔ z = z̄ ; z est imaginaire pur ⇔ z = −z̄.
:::

::: verifie À toi : un inverse
Écrire 1/(1 − 3i) sous forme algébrique.

---

1/(1 − 3i) = (1 + 3i)/((1 − 3i)(1 + 3i)) = (1 + 3i)/10.
:::

::: retenir
z z̄ = a² + b² ; pour diviser par z′ ≠ 0, multiplier en haut et en bas par son conjugué.
:::

## 📍 Représenter : affixe d'un point et d'un vecteur

Un traceur déplace son stylet sur une plaque. Chaque position a deux coordonnées (a ; b), exactement comme un nombre a + ib a deux réels.
Comment traduire des points et des déplacements par des nombres complexes ?

::: definition
Au point M(a ; b) on associe z = a + ib, son **affixe**, notée z_M ; M est le **point image** de z, noté M(z). L'affixe d'un vecteur u⃗(a ; b) est z_u⃗ = a + ib : M et OM⃗ ont donc la même affixe.
:::

::: figure Le conjugué donne le symétrique par rapport à (O, i⃗), l'opposé donne le symétrique par rapport à O
<svg viewBox="0 0 340 260"><title>M d’affixe 3 + 2i, son symétrique par rapport à l’axe des abscisses et son symétrique par rapport à O</title><line x1="15.2" y1="130.0" x2="328.4" y2="130.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M328.4 130.0 L320.1 126.5 L320.1 133.5 Z" fill="#94a3b8"/><line x1="170.0" y1="241.6" x2="170.0" y2="11.2" stroke="#94a3b8" stroke-width="1.4"/><path d="M170.0 11.2 L166.5 19.5 L173.5 19.5 Z" fill="#94a3b8"/><line x1="206.0" y1="134.0" x2="206.0" y2="126.0" stroke="#0f172a" stroke-width="1.4"/><line x1="166.0" y1="94.0" x2="174.0" y2="94.0" stroke="#0f172a" stroke-width="1.4"/><line x1="278.0" y1="58.0" x2="278.0" y2="202.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="278.0" y1="58.0" x2="62.0" y2="202.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="170.0" y1="130.0" x2="278.0" y2="58.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M278.0 58.0 L269.2 59.7 L273.0 65.5 Z" fill="#0f6e56"/><circle cx="278.0" cy="58.0" r="4" fill="#0f6e56"/><circle cx="278.0" cy="202.0" r="4" fill="#d97706"/><circle cx="62.0" cy="202.0" r="4" fill="#0f172a"/><text x="161.0" y="144.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="206.0" y="146.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="161.0" y="98.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="272.0" y="48.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M(3 + 2i)</text><text x="272.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M′(3 − 2i)</text><text x="66.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M″(−3 − 2i)</text></svg>
:::

Sur la figure, M′ a pour affixe z̄ et M″ a pour affixe −z, lorsque M a pour affixe z = 3 + 2i.

::: exemple Un vecteur, un milieu, un centre de gravité
On prend A(1 + 3i), B(5 + i) et C(3 − i).

1. z_AB⃗ = z_B − z_A = 4 − 2i : extrémité moins origine.
2. Le milieu I de [AB] a pour affixe (z_A + z_B)/2 = 3 + 2i.
3. Le centre de gravité G de ABC a pour affixe (z_A + z_B + z_C)/3 = (9 + 3i)/3 = 3 + i.

:::

::: exemple Compléter un parallélogramme
Avec les mêmes points, trouver D tel que ABCD soit un parallélogramme.

1. ABCD est un parallélogramme quand AB⃗ = DC⃗ : les deux vecteurs ont la même affixe.
2. z_C − z_D = 4 − 2i.
3. z_D = (3 − i) − (4 − 2i) = −1 + i.

:::

::: piege
**Erreur : écrire z_AB⃗ = z_A − z_B.** On lit A puis B, et l'on soustrait dans cet ordre. Le vecteur AB⃗ va de A vers B : son affixe est z_B − z_A.
:::

::: propriete
Deux points sont confondus, ou deux vecteurs sont égaux, si et seulement s'ils ont la même affixe. z_u⃗+v⃗ = z_u⃗ + z_v⃗ et, pour k réel, z_ku⃗ = k z_u⃗. Ici u⃗ + v⃗ et ku⃗ sont des vecteurs.
:::

::: verifie À toi : un déplacement
On donne E(−2 + i) et F(4 + 5i). Calculer l'affixe de EF⃗ et celle du milieu de [EF].

---

z_EF⃗ = z_F − z_E = 6 + 4i ; le milieu a pour affixe (z_E + z_F)/2 = 1 + 3i.
:::

::: retenir
z_AB⃗ = z_B − z_A ; milieu : demi-somme ; centre de gravité : tiers de la somme ; z̄ et −z donnent des symétriques.
:::

## 📏 Module et distance

Un capteur est fixé à 3 m à droite et 4 m au-dessus d'un boîtier placé en O. Le fil tendu entre eux mesure 5 m.
Quel nombre associé à 3 + 4i donne cette longueur ?

::: definition
Le **module** de z = a + ib (a, b réels) est le réel positif |z| = √(z z̄) = √(a² + b²). Si M a pour affixe z, alors |z| = OM.
:::

Pour deux points M et N, MN = |z_N − z_M|. On a toujours |z̄| = |z| et |−z| = |z|.

::: exemple Des distances

1. Pour le capteur, |3 + 4i| = √(9 + 16) = 5 : le fil mesure bien 5 m.
2. Entre P(−1 + 2i) et Q(5 − 6i) : z_Q − z_P = 6 − 8i.
3. PQ = √(36 + 64) = 10.

:::

::: figure Vert : les points tels que |z − 4 + 2i| = 2 ; orange : les points tels que |z − 2| = |z − 4i|
<svg viewBox="0 0 340 322"><title>Le cercle de centre A d’affixe 4 − 2i et de rayon 2, et la médiatrice du segment [BC] avec B d’affixe 2 et C d’affixe 4i</title><line x1="14.0" y1="188.0" x2="326.0" y2="188.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M326.0 188.0 L317.7 184.5 L317.7 191.5 Z" fill="#94a3b8"/><line x1="110.0" y1="317.0" x2="110.0" y2="20.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M110.0 20.0 L106.5 28.3 L113.5 28.3 Z" fill="#94a3b8"/><line x1="140.0" y1="192.0" x2="140.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/><line x1="106.0" y1="158.0" x2="114.0" y2="158.0" stroke="#0f172a" stroke-width="1.4"/><circle cx="230.0" cy="248.0" r="60.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><line x1="20.0" y1="188.0" x2="308.0" y2="44.0" stroke="#d97706" stroke-width="2.2"/><line x1="170.0" y1="188.0" x2="110.0" y2="68.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="230.0" cy="248.0" r="4" fill="#0f172a"/><circle cx="170.0" cy="188.0" r="4" fill="#0f172a"/><circle cx="110.0" cy="68.0" r="4" fill="#0f172a"/><line x1="230.0" y1="248.0" x2="290.0" y2="248.0" stroke="#0f6e56" stroke-width="1.6"/><text x="101.0" y="202.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="140.0" y="204.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="101.0" y="162.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="217.0" y="253.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="178.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="98.0" y="64.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">C</text><text x="260.0" y="264.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2</text></svg>
:::

::: exemple Reconnaître deux ensembles
Sur la figure, A a pour affixe 4 − 2i, B a pour affixe 2 et C a pour affixe 4i.

1. |z − 4 + 2i| = |z − (4 − 2i)| est la distance AM. La condition AM = 2 donne le cercle de centre A et de rayon 2.
2. |z − 2| = |z − 4i| signifie BM = CM : M est sur la médiatrice de [BC].
3. Avec z = x + iy : (x − 2)² + y² = x² + (y − 4)², soit x − 2y + 3 = 0.

:::

::: piege
**Erreur : écrire |3 + 4i| = 3 + 4 = 7.** Elle tente parce qu'on ajoute les deux morceaux. Mais le module est la longueur d'une diagonale : il faut les carrés, puis la racine. De plus, i n'entre pas sous la racine.
:::

::: propriete
Pour a complexe et r > 0 : |z − a| = r décrit le cercle de centre A(a) et de rayon r. Pour a ≠ b : |z − a| = |z − b| décrit la médiatrice du segment joignant A(a) et B(b). Cas limite : |z − a| = 0 ne décrit que le point A.
:::

::: verifie À toi : une distance
Calculer la distance entre E(2 − i) et F(−5 + 23i).

---

z_F − z_E = −7 + 24i, donc EF = √(49 + 576) = 25.
:::

::: retenir
|a + ib| = √(a² + b²) = OM ; MN = |z_N − z_M| ; un module égal à r > 0 donne un cercle, deux modules égaux (centres distincts) une médiatrice.
:::

## 🧰 Propriétés du module

Pour le module de (2 + i)(1 − 3i), on peut développer d'abord, ou bien chercher une règle sur chaque facteur.
Le module d'un produit se calcule-t-il facteur par facteur ?

::: propriete
Pour tous complexes z et z′ :
|z z′| = |z| × |z′| ; |zⁿ| = |z|ⁿ (n ∈ ℕ*) ; |λz| = |λ| × |z| (λ réel) ;
si z′ ≠ 0 : |1/z′| = 1/|z′| et |z/z′| = |z|/|z′| ;
|z| = 0 ⇔ z = 0 ; |z + z′| ≤ |z| + |z′| (inégalité triangulaire).
:::

::: exemple Sans développer

1. |(2 + i)(1 − 3i)| = |2 + i| × |1 − 3i| = √5 × √10 = 5√2.
2. Contrôle : (2 + i)(1 − 3i) = 5 − 5i, dont le module est √50 = 5√2.
3. |(3 + i)⁴/(1 − i)²| = (√10)⁴/(√2)² = 100/2 = 50.

:::

::: exemple Mettre un coefficient en facteur
Que vaut |3z − 6i| quand |z − 2i| = 4 ?

1. 3z − 6i = 3(z − 2i).
2. |3z − 6i| = |3| × |z − 2i| = 3 × 4 = 12.
3. Le coefficient peut être complexe : |3iz + 6| = |3i| × |z − 2i|, car 6 = 3i × (−2i).

:::

::: figure Le chemin z puis w est au moins aussi long que le segment direct z + w
<svg viewBox="0 0 320 230"><title>Les vecteurs d’affixes 3 + i et 1 + 2i mis bout à bout, et le vecteur d’affixe 4 + 3i</title><line x1="14.8" y1="190.0" x2="296.4" y2="190.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M296.4 190.0 L288.1 186.5 L288.1 193.5 Z" fill="#94a3b8"/><line x1="50.0" y1="216.4" x2="50.0" y2="18.4" stroke="#94a3b8" stroke-width="1.4"/><path d="M50.0 18.4 L46.5 26.7 L53.5 26.7 Z" fill="#94a3b8"/><line x1="94.0" y1="194.0" x2="94.0" y2="186.0" stroke="#0f172a" stroke-width="1.4"/><line x1="46.0" y1="146.0" x2="54.0" y2="146.0" stroke="#0f172a" stroke-width="1.4"/><line x1="50.0" y1="190.0" x2="182.0" y2="146.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M182.0 146.0 L173.0 145.3 L175.2 151.9 Z" fill="#0f6e56"/><line x1="182.0" y1="146.0" x2="226.0" y2="58.0" stroke="#d97706" stroke-width="2.4"/><path d="M226.0 58.0 L219.2 63.8 L225.4 67.0 Z" fill="#d97706"/><line x1="50.0" y1="190.0" x2="226.0" y2="58.0" stroke="#0f172a" stroke-width="2.4"/><path d="M226.0 58.0 L217.3 60.2 L221.5 65.8 Z" fill="#0f172a"/><text x="41.0" y="204.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="94.0" y="206.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="41.0" y="150.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="130.8" y="181.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">z</text><text x="218.0" y="108.0" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">w</text><text x="120.0" y="118.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">z + w</text></svg>
:::

::: exemple Majorer une distance
Si |z| = 2, jusqu'où peut aller |z + 5i| ?

1. |z + 5i| ≤ |z| + |5i| = 2 + 5 = 7.
2. La valeur 7 est atteinte quand z et 5i ont même direction et même sens : z = 2i.

:::

::: piege
**Erreur : écrire |z + z′| = |z| + |z′|.** Elle tente parce que la règle est vraie pour un produit. Pour une somme, on n'a qu'une inégalité : avec z = 1 et z′ = −1, le membre de gauche vaut 0 et celui de droite 2.
:::

::: verifie À toi : un multiple
Calculer |−3(1 + i)|.

---

|−3| × |1 + i| = 3√2.
:::

::: retenir
Le module traverse produits, quotients et puissances ; pour une somme, |z + z′| ≤ |z| + |z′|.
:::

## 🧭 Argument d'un nombre complexe non nul

Deux points peuvent être à la même distance de O et dans des directions différentes : le module ne les distingue pas.
Comment mesurer la direction de OM⃗ ?

::: definition
Soit z un complexe non nul d'image M. Toute mesure de l'angle orienté (i⃗, OM⃗) est un **argument** de z, noté arg(z). Si θ en est un, tous les autres sont θ + 2kπ, k ∈ ℤ : on écrit arg(z) = θ + 2kπ. Le nombre 0 est le seul qui n'a pas d'argument.
:::

Un réel strictement positif a pour argument 0, un réel strictement négatif π ; ib a pour argument π/2 si b > 0 et −π/2 si b < 0, à 2π près.

::: figure Le point d'argument π/6 et ses trois symétriques : −π/6, puis π/6 + π, puis π − π/6
<svg viewBox="0 0 340 260"><title>Les images de z = [2, π/6], de son conjugué, de −z et de l’opposé du conjugué forment un rectangle</title><line x1="14.0" y1="130.0" x2="332.0" y2="130.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M332.0 130.0 L323.7 126.5 L323.7 133.5 Z" fill="#94a3b8"/><line x1="170.0" y1="244.0" x2="170.0" y2="16.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M170.0 16.0 L166.5 24.3 L173.5 24.3 Z" fill="#94a3b8"/><line x1="273.9" y1="70.0" x2="273.9" y2="190.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="273.9" y1="190.0" x2="66.1" y2="190.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="66.1" y1="190.0" x2="66.1" y2="70.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="66.1" y1="70.0" x2="273.9" y2="70.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="170.0" y1="130.0" x2="273.9" y2="70.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M273.9 70.0 L265.0 71.1 L268.5 77.2 Z" fill="#0f6e56"/><line x1="170.0" y1="130.0" x2="273.9" y2="190.0" stroke="#d97706" stroke-width="2.4"/><path d="M273.9 190.0 L268.5 182.8 L265.0 188.9 Z" fill="#d97706"/><polyline points="214.0,130.0 214.0,129.4 214.0,128.8 214.0,128.3 213.9,127.7 213.9,127.1 213.9,126.5 213.8,126.0 213.8,125.4 213.7,124.8 213.6,124.3 213.5,123.7 213.5,123.1 213.4,122.5 213.3,122.0 213.2,121.4 213.0,120.9 212.9,120.3 212.8,119.7 212.6,119.2 212.5,118.6 212.3,118.1 212.2,117.5 212.0,117.0 211.8,116.4 211.7,115.9 211.5,115.3 211.3,114.8 211.1,114.2 210.9,113.7 210.7,113.2 210.4,112.6 210.2,112.1 210.0,111.6 209.7,111.1 209.5,110.5 209.2,110.0 208.9,109.5 208.7,109.0 208.4,108.5 208.1,108.0" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M208.1 108.0 L208.5 116.0 L214.6 112.6 Z" fill="#0f6e56"/><polyline points="206.0,130.0 206.0,130.5 206.0,130.9 206.0,131.4 206.0,131.9 205.9,132.4 205.9,132.8 205.8,133.3 205.8,133.8 205.8,134.2 205.7,134.7 205.6,135.2 205.6,135.6 205.5,136.1 205.4,136.6 205.3,137.0 205.2,137.5 205.1,137.9 205.0,138.4 204.9,138.9 204.8,139.3 204.6,139.8 204.5,140.2 204.4,140.7 204.2,141.1 204.1,141.6 203.9,142.0 203.8,142.5 203.6,142.9 203.4,143.3 203.3,143.8 203.1,144.2 202.9,144.6 202.7,145.1 202.5,145.5 202.3,145.9 202.1,146.3 201.9,146.8 201.6,147.2 201.4,147.6 201.2,148.0" fill="none" stroke="#d97706" stroke-width="2"/><path d="M201.2 148.0 L207.7 143.4 L201.6 140.0 Z" fill="#d97706"/><circle cx="273.9" cy="70.0" r="4" fill="#0f172a"/><circle cx="273.9" cy="190.0" r="4" fill="#0f172a"/><circle cx="66.1" cy="190.0" r="4" fill="#0f172a"/><circle cx="66.1" cy="70.0" r="4" fill="#0f172a"/><text x="161.0" y="144.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="283.9" y="64.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">z</text><text x="283.9" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">z̄</text><text x="54.1" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−z</text><text x="54.1" y="64.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−z̄</text><text x="230.0" y="123.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/6</text></svg>
:::

::: propriete
Pour z non nul, à 2π près : arg(z̄) = −arg(z) ; arg(−z) = π + arg(z) ; arg(−z̄) = π − arg(z).
:::

::: exemple Trouver un argument de −3 − 3i√3

1. Le module vaut √(9 + 27) = 6.
2. On cherche θ avec cos θ = a/|z| = −1/2 et sin θ = b/|z| = −√3/2.
3. Les deux signes sont négatifs : troisième quart. Dans ]−π ; π], θ = −2π/3.

:::

::: exemple Un ensemble de points
Quels points M(z) vérifient arg(z) = π/4 + 2kπ ?

1. Les vecteurs OM⃗ font tous l'angle π/4 avec i⃗.
2. C'est la demi-droite d'origine O et d'angle π/4, privée de O, puisque 0 n'a pas d'argument.

:::

::: piege
**Erreur : déduire l'argument du seul quotient b/a.** Pour −3 − 3i√3, b/a = √3 comme pour 3 + 3i√3, d'argument π/3. Le quart de plan, donné par les signes de a et de b, tranche : ici −2π/3.
:::

::: verifie À toi : au deuxième quart
Donner l'argument de −5√3 + 5i qui appartient à ]−π ; π].

---

Le module vaut 10, cos θ = −√3/2 et sin θ = 1/2 : θ = 5π/6.
:::

::: retenir
Pour z ≠ 0, arg(z) se trouve avec cos θ = a/|z| et sin θ = b/|z|, à 2π près ; les signes donnent le quart de plan.
:::

## 📐 La forme trigonométrique

Un radar décrit une cible par sa distance r et sa direction θ, plutôt que par son abscisse et son ordonnée.
Comment écrire un nombre complexe avec ces deux mesures, et calculer avec elles ?

::: definition
Soit z non nul, r = |z| et θ un argument de z. Alors z = r(cos θ + i sin θ), avec **r > 0** : c'est la **forme trigonométrique** de z, notée [r, θ].
:::

Passage : r = √(a² + b²), cos θ = a/r, sin θ = b/r ; au retour, a = r cos θ et b = r sin θ.

::: figure Le module donne la distance, l'argument donne la direction
<svg viewBox="0 0 320 240"><title>Le point d’affixe −√3 + i : distance 2 à l’origine et argument 5π/6</title><line x1="25.0" y1="190.0" x2="305.0" y2="190.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M305.0 190.0 L296.7 186.5 L296.7 193.5 Z" fill="#94a3b8"/><line x1="200.0" y1="225.0" x2="200.0" y2="29.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M200.0 29.0 L196.5 37.3 L203.5 37.3 Z" fill="#94a3b8"/><line x1="270.0" y1="194.0" x2="270.0" y2="186.0" stroke="#0f172a" stroke-width="1.4"/><line x1="196.0" y1="120.0" x2="204.0" y2="120.0" stroke="#0f172a" stroke-width="1.4"/><line x1="78.8" y1="120.0" x2="78.8" y2="190.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="78.8" y1="120.0" x2="200.0" y2="120.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="200.0" y1="190.0" x2="78.8" y2="120.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M78.8 120.0 L84.2 127.2 L87.7 121.1 Z" fill="#0f6e56"/><polyline points="234.0,190.0 233.9,187.8 233.7,185.6 233.3,183.4 232.8,181.2 232.2,179.1 231.4,177.0 230.5,175.0 229.4,173.0 228.3,171.1 227.0,169.3 225.6,167.6 224.0,166.0 222.4,164.4 220.7,163.0 218.9,161.7 217.0,160.6 215.0,159.5 213.0,158.6 210.9,157.8 208.8,157.2 206.6,156.7 204.4,156.3 202.2,156.1 200.0,156.0 197.8,156.1 195.6,156.3 193.4,156.7 191.2,157.2 189.1,157.8 187.0,158.6 185.0,159.5 183.0,160.6 181.1,161.7 179.3,163.0 177.6,164.4 176.0,166.0 174.4,167.6 173.0,169.3 171.7,171.1 170.6,173.0" fill="none" stroke="#d97706" stroke-width="2"/><path d="M170.6 173.0 L177.6 169.2 L171.9 165.1 Z" fill="#d97706"/><circle cx="78.8" cy="120.0" r="4" fill="#0f6e56"/><text x="191.0" y="204.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="270.0" y="206.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="191.0" y="124.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="72.8" y="110.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M</text><text x="133.5" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">r = 2</text><text x="230.0" y="156.0" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">5π/6</text><text x="78.8" y="207.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−√3</text></svg>
:::

::: exemple Dans les deux sens

1. z = −√3 + i : r = 2, cos θ = −√3/2, sin θ = 1/2, donc z = [2, 5π/6].
2. [4, −π/3] = 4(cos(−π/3) + i sin(−π/3)) = 2 − 2i√3.
3. −2(cos π/5 + i sin π/5) n'est pas une forme trigonométrique, car −2 < 0. Comme −1 = [1, π], ce nombre est [2, π/5 + π] = [2, −4π/5].

:::

::: propriete
Pour r > 0, r′ > 0 et n ∈ ℕ* :
[r, θ] × [r′, θ′] = [rr′, θ + θ′] ; 1/[r, θ] = [1/r, −θ] ; [r, θ]/[r′, θ′] = [r/r′, θ − θ′] ; [r, θ]ⁿ = [rⁿ, nθ].
:::

Pour z et z′ non nuls, on a donc, à 2π près : arg(z z′) = arg(z) + arg(z′) ; arg(1/z) = −arg(z) ; arg(z/z′) = arg(z) − arg(z′) ; arg(zⁿ) = n arg(z).

::: exemple Une puissance
Calculer (1 + i)¹⁰.

1. 1 + i = [√2, π/4].
2. (1 + i)¹⁰ = [(√2)¹⁰, 10π/4] = [32, 5π/2].
3. 5π/2 = π/2 + 2π, donc le résultat est 32i.

:::

::: exemple Des valeurs exactes pour π/12

1. (1 + i√3)/(1 + i) = [2, π/3]/[√2, π/4] = [√2, π/12].
2. En algébrique : (1 + i√3)(1 − i)/2 = ((√3 + 1) + i(√3 − 1))/2.
3. On identifie : cos(π/12) = (√3 + 1)/(2√2) et sin(π/12) = (√3 − 1)/(2√2).

:::

::: piege
**Erreur : multiplier les arguments ou additionner les modules.** Dans un produit, les modules se multiplient et les arguments s'additionnent : [2, π/3] × [3, π/6] = [6, π/2], et non [5, π²/18].
:::

::: verifie À toi : au cube
Écrire (√3 − i)³ sous forme algébrique.

---

√3 − i = [2, −π/6], donc le cube est [8, −π/2] = −8i.
:::

::: retenir
z = [r, θ] avec r > 0 ; produit : modules multipliés, arguments ajoutés ; puissance n : [rⁿ, nθ].
:::

## 🔺 Angles, alignement et perpendicularité

Sur une charpente, on connaît les affixes de trois nœuds et l'on veut savoir si deux barres sont perpendiculaires.
Comment lire un angle dans un quotient d'affixes ?

::: propriete
Pour A ≠ B : arg(z_B − z_A) = (i⃗, AB⃗)^ + 2kπ, et AB = |z_B − z_A|.
Pour A, B, C deux à deux distincts : arg((z_C − z_A)/(z_B − z_A)) = (AB⃗, AC⃗)^ + 2kπ, k ∈ ℤ.
Plus généralement, pour des vecteurs non nuls u⃗ et v⃗ : arg(z_v⃗/z_u⃗) = (u⃗, v⃗)^ + 2kπ.
:::

Le module du même quotient vaut AC/AB : le quotient est [AC/AB, (AB⃗, AC⃗)^].

::: figure De AB⃗ à AC⃗, on tourne d'un quart de tour dans le sens indirect, et AC vaut une fois et demie AB
<svg viewBox="0 0 300 246"><title>Le triangle ABC avec A d’affixe −2 + i, B d’affixe 3i et C d’affixe 1 − 2i, rectangle en A</title><line x1="40.0" y1="135.0" x2="280.0" y2="135.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M280.0 135.0 L271.7 138.5 L271.7 131.5 Z" fill="#94a3b8"/><line x1="156.0" y1="238.0" x2="156.0" y2="8.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M156.0 8.0 L159.5 16.3 L152.5 16.3 Z" fill="#94a3b8"/><line x1="192.0" y1="139.0" x2="192.0" y2="131.0" stroke="#0f172a" stroke-width="1.4"/><line x1="152.0" y1="99.0" x2="160.0" y2="99.0" stroke="#0f172a" stroke-width="1.4"/><line x1="156.0" y1="27.0" x2="192.0" y2="207.0" stroke="#94a3b8" stroke-width="1.6"/><line x1="84.0" y1="99.0" x2="156.0" y2="27.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M156.0 27.0 L152.6 35.3 L147.7 30.4 Z" fill="#0f6e56"/><line x1="84.0" y1="99.0" x2="192.0" y2="207.0" stroke="#d97706" stroke-width="2.4"/><path d="M192.0 207.0 L183.7 203.6 L188.6 198.7 Z" fill="#d97706"/><polyline points="102.4,80.6 103.3,81.6 104.2,82.6 105.0,83.7 105.8,84.8 106.5,86.0 107.2,87.2 107.8,88.4 108.3,89.7 108.7,91.0 109.1,92.3 109.4,93.6 109.7,94.9 109.9,96.3 110.0,97.6 110.0,99.0 110.0,100.4 109.9,101.7 109.7,103.1 109.4,104.4 109.1,105.7 108.7,107.0 108.3,108.3 107.8,109.6 107.2,110.8 106.5,112.0 105.8,113.2 105.0,114.3 104.2,115.4 103.3,116.4 102.4,117.4" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M102.4 117.4 L105.3 108.9 L110.5 113.6 Z" fill="#0f172a"/><circle cx="84.0" cy="99.0" r="4" fill="#0f172a"/><circle cx="156.0" cy="27.0" r="4" fill="#0f172a"/><circle cx="192.0" cy="207.0" r="4" fill="#0f172a"/><text x="166.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="198.0" y="151.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="145.0" y="103.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="70.0" y="103.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="170.0" y="31.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="207.0" y="212.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">C</text></svg>
:::

::: exemple Un triangle rectangle
On prend A(−2 + i), B(3i) et C(1 − 2i), comme sur la figure.

1. z_B − z_A = 2 + 2i et z_C − z_A = 3 − 3i.
2. Le quotient vaut (3 − 3i)/(2 + 2i) = (3 − 3i)(2 − 2i)/8 = −12i/8 = −3i/2 = [3/2, −π/2].
3. (AB⃗, AC⃗)^ = −π/2 et AC = (3/2) AB : le triangle est rectangle en A, sans être isocèle.

:::

::: exemple Trois points alignés
On prend R(−1 + 3i), S(1 − i) et T(4 − 7i).

1. z_S − z_R = 2 − 4i et z_T − z_R = 5 − 10i.
2. Le quotient vaut 5/2, un réel strictement positif : son argument est 0.
3. R, S et T sont alignés, et RT = (5/2) RS.

:::

::: piege
**Erreur : inverser le quotient.** Le quotient (z_B − z_A)/(z_C − z_A) donne (AC⃗, AB⃗), l'angle opposé. Le vecteur d'arrivée AC⃗ est au numérateur.
:::

::: propriete
Avec Q = (z_C − z_A)/(z_B − z_A), pour trois points deux à deux distincts :
A, B, C alignés ⇔ arg(Q) = kπ ⇔ Q est réel ;
(AB) ⊥ (AC) ⇔ arg(Q) = π/2 + kπ ⇔ Q est imaginaire pur (Q ≠ 0 ici).
:::

::: verifie À toi : un angle
On donne A(2), B(5 + i) et C(3 + 2i). Calculer un argument du quotient Q.

---

Q = (1 + 2i)/(3 + i) = (1 + 2i)(3 − i)/10 = (1 + i)/2 : un argument est π/4.
:::

::: retenir
Q = (z_C − z_A)/(z_B − z_A) donne (AB⃗, AC⃗) par son argument et AC/AB par son module ; réel : alignement ; imaginaire pur : perpendicularité.
:::

> 🏆 Tu calcules avec i, tu places les nombres dans le plan et tu y lis longueurs et angles.
