# 🎯 Nombres complexes

> 💡 « Un nouveau nombre, i, dont le carré vaut −1 : les équations bloquées s'ouvrent, et les points du plan deviennent des nombres. »

Dans ℝ, un carré n'est jamais négatif. Tu vas agrandir l'ensemble des nombres, puis le lire comme un plan. **Pour toute la partie géométrique, le plan est rapporté à un repère orthonormé direct (O, u⃗, v⃗)** : c'est le **plan complexe**.

## 🧱 Construire ℂ

L'équation x² + 1 = 0 n'a aucune solution réelle.
Que se passe-t-il si l'on ajoute un nombre qui la résout ?

::: propriete
**Théorème et définition (admis).** Il existe un ensemble ℂ, l'ensemble des **nombres complexes**, tel que :

- ℂ contient ℝ ;
- ℂ contient un élément i tel que i² = −1 ;
- l'addition et la multiplication de ℂ ont les mêmes propriétés que celles de ℝ ;
- tout élément z de ℂ s'écrit de façon unique z = a + ib, avec a et b réels.
:::

::: definition
z = a + ib, avec a et b réels, est l'écriture **cartésienne** (ou algébrique) de z. Le réel a est la **partie réelle**, notée ℜe(z). Le réel b est la **partie imaginaire**, notée ℑm(z). On dit que z est **imaginaire pur** si ℜe(z) = 0 et ℑm(z) ≠ 0.
:::

L'écriture est unique, donc a + ib = a′ + ib′ (avec a, b, a′, b′ réels) si et seulement si a = a′ et b = b′. En particulier, z = 0 si et seulement si a = 0 et b = 0, et z est réel si et seulement si b = 0.

::: propriete
Pour z = a + ib et z′ = a′ + ib′ (a, b, a′, b′ réels) :

- ℜe(z + z′) = a + a′ et ℑm(z + z′) = b + b′ ;
- ℜe(−z) = −a et ℑm(−z) = −b ;
- ℜe(zz′) = aa′ − bb′ et ℑm(zz′) = ab′ + a′b.
:::

::: exemple Un produit et une puissance de i
1. (3 − 2i)(1 + 4i) = 3 + 12i − 2i − 8i².
2. Comme i² = −1, on a −8i² = 8 : le produit vaut 11 + 10i.
3. Les puissances de i tournent par quatre : i, −1, −i, 1. Comme 22 = 4 × 5 + 2, on a i²² = i² = −1.
:::

> ⚠️ Piège classique : oublier que i² = −1. Remplacer i² par 1 change le signe d'un terme, donc la partie réelle.

::: retenir
On calcule dans ℂ comme dans ℝ, puis on remplace i² par −1. La partie imaginaire est le réel b, sans le i.
:::

::: verifie À toi : une grande puissance
Calcule (1 + i)², puis déduis-en (1 + i)⁸.

---

(1 + i)² = 2i. Donc (1 + i)⁸ = (2i)⁴ = 16.
:::

## 🪞 Conjugué, inverse et quotient

Comment écrire 1/(2 − 3i) sous la forme a + ib ?
Il faut chasser i du dénominateur.

::: definition
Soit z = a + ib avec a et b réels. Le **conjugué** de z est le nombre z̄ = a − ib.
:::

::: propriete
Pour tous nombres complexes z et z′ et tout entier n ≥ 1 :

- le conjugué de z + z′ est z̄ + z̄′ ;
- le conjugué de zz′ est z̄ × z̄′, et celui de zⁿ est (z̄)ⁿ ;
- si z ≠ 0, le conjugué de 1/z est 1/z̄, et celui de 1/zⁿ est 1/(z̄)ⁿ ;
- z = z̄ si et seulement si z est réel ;
- z = −z̄ si et seulement si ℜe(z) = 0 (z est nul ou imaginaire pur).
:::

Le produit zz̄ = a² + b² est réel. Si z ≠ 0, on multiplie donc 1/z, en haut et en bas, par z̄.

::: propriete
Pour z = a + ib non nul : 1/z = (a − ib)/(a² + b²). Donc ℜe(1/z) = a/(a² + b²) et ℑm(1/z) = −b/(a² + b²).
:::

Pour z non nul et n entier naturel, on note z⁻ⁿ = 1/zⁿ. Par exemple, i⁻³ = 1/i³ = 1/(−i) = i.

::: exemple Un quotient
1. (4 + i)/(2 − 3i) : on multiplie en haut et en bas par 2 + 3i.
2. En haut : (4 + i)(2 + 3i) = 8 + 12i + 2i − 3 = 5 + 14i.
3. En bas : 2² + 3² = 13. Le quotient vaut 5/13 + (14/13)i.
:::

> ⚠️ Piège classique : confondre z et z̄. Le conjugué change le signe de la partie imaginaire seulement, et une égalité sur z̄ donne la partie imaginaire opposée pour z.

::: retenir
z̄ = a − ib ; zz̄ = a² + b². Pour un quotient, multiplie en haut et en bas par le conjugué du dénominateur.
:::

::: verifie À toi : un inverse
Écris 1/(1 + 2i) sous forme cartésienne.

---

1/(1 + 2i) = (1 − 2i)/5 = 1/5 − (2/5)i.
:::

## ⚖️ L'équation z² = α, avec α réel

x² = 9 a deux solutions réelles, et x² = −9 n'en a aucune.
Que devient cette seconde équation dans ℂ ?

::: propriete
**Théorème.** Soit α un réel non nul. L'équation z² = α a exactement **deux** solutions dans ℂ :

- si α > 0 : √α et −√α ;
- si α < 0 : i√|α| et −i√|α|.
:::

Pour α = 0, la seule solution est 0. Une équation du second degré s'y ramène parfois par la forme canonique.

::: exemple Passer par la forme canonique
Résolvons z² − 6z + 13 = 0.

1. z² − 6z + 13 = (z − 3)² + 4.
2. L'équation devient (z − 3)² = −4.
3. Donc z − 3 = 2i ou z − 3 = −2i : les solutions sont 3 + 2i et 3 − 2i.
:::

> ⚠️ Piège classique : écrire les solutions de z² = −9 sans le i. On a 3² = 9, mais (3i)² = −9.

::: retenir
α < 0 : les deux solutions sont i√|α| et −i√|α|.
:::

::: verifie À toi : forme canonique
Résous dans ℂ l'équation z² + 2z + 6 = 0.

---

(z + 1)² = −5, donc z = −1 + i√5 ou z = −1 − i√5.
:::

## 📍 Affixe d'un point et d'un vecteur

Un nombre complexe, c'est deux réels. Un point du plan aussi.
Peut-on alors calculer sur des points comme sur des nombres ?

::: propriete
**Théorème.** À tout nombre complexe z = a + ib (a, b réels) on associe un unique point M(a, b) du plan, et inversement.
:::

::: definition
z = a + ib est l'**affixe** du point M(a, b), notée Aff(M). M est l'**image** de z, notée M(z). L'affixe du vecteur MN⃗ est z_N − z_M.
:::

::: propriete
- L'image de z̄ est le symétrique de M(z) par rapport à l'axe (O, u⃗).
- Pour tous vecteurs s⃗ et t⃗ et tous réels α et β : Aff(αs⃗ + βt⃗) = α Aff(s⃗) + β Aff(t⃗).
:::

De même, −z est l'affixe du symétrique de M par rapport à O, et −z̄ celle du symétrique par rapport à l'axe (O, v⃗).

::: figure Les images de z et de z̄ sont symétriques par rapport à l'axe des abscisses
<svg viewBox="0 0 292 302"><title>Plan complexe : M d'affixe 3 + 2i et son symétrique M′ d'affixe 3 − 2i</title><line x1="26.0" y1="150.8" x2="266.0" y2="150.8" stroke="#64748b" stroke-width="1.3"/><line x1="74.0" y1="275.6" x2="74.0" y2="26.0" stroke="#64748b" stroke-width="1.3"/><path d="M 266.0 150.8 l -8 -4 l 0 8 z" fill="#64748b"/><path d="M 74.0 26.0 l -4 8 l 8 0 z" fill="#64748b"/><line x1="74.0" y1="150.8" x2="122.0" y2="150.8" stroke="#0f172a" stroke-width="2.4"/><path d="M 122.0 150.8 L 113.7 147.3 L 113.7 154.3 Z" fill="#0f172a"/><line x1="74.0" y1="150.8" x2="74.0" y2="102.8" stroke="#0f172a" stroke-width="2.4"/><path d="M 74.0 102.8 L 70.5 111.1 L 77.5 111.1 Z" fill="#0f172a"/><text x="64.0" y="166.8" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="98.0" y="169.8" font-size="13" fill="#0f172a" text-anchor="middle">u</text><path d="M 94.0 157.8 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><text x="62.0" y="132.8" font-size="13" fill="#0f172a" text-anchor="middle">v</text><path d="M 58.0 120.8 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><line x1="218.0" y1="54.8" x2="218.0" y2="246.8" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="74.0" y1="54.8" x2="218.0" y2="54.8" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="74.0" y1="246.8" x2="218.0" y2="246.8" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="218.0" cy="54.8" r="3.2" fill="#0f6e56"/><text x="226.0" y="45.8" font-size="14" fill="#0f6e56" text-anchor="middle">M(3 + 2i)</text><circle cx="218.0" cy="246.8" r="3.2" fill="#6d28d9"/><text x="226.0" y="264.8" font-size="14" fill="#6d28d9" text-anchor="middle">M′(3 − 2i)</text><text x="227.0" y="144.8" font-size="14" fill="#0f172a" text-anchor="middle">3</text><text x="63.0" y="59.8" font-size="14" fill="#0f172a" text-anchor="middle">2</text><text x="60.0" y="251.8" font-size="14" fill="#0f172a" text-anchor="middle">−2</text></svg>
:::

::: exemple Un alignement
A, B et C ont pour affixes 1 + 2i, 4 − i et −1 + 4i.

1. Aff(AB⃗) = (4 − i) − (1 + 2i) = 3 − 3i.
2. Aff(AC⃗) = (−1 + 4i) − (1 + 2i) = −2 + 2i.
3. Donc Aff(AC⃗) = −(2/3) Aff(AB⃗), soit AC⃗ = −(2/3) AB⃗ : A, B et C sont alignés.
:::

> ⚠️ Piège classique : écrire Aff(MN⃗) = z_M − z_N. C'est toujours l'extrémité moins l'origine.

::: retenir
Aff(MN⃗) = z_N − z_M. Des vecteurs égaux ont la même affixe.
:::

::: verifie À toi : un milieu
A et B ont pour affixes −3 + 5i et 7 + i. Quelle est l'affixe du milieu I de [AB] ?

---

OI⃗ = (1/2)OA⃗ + (1/2)OB⃗, donc z_I = (z_A + z_B)/2 = 2 + 3i.
:::

## 📏 Module d'un nombre complexe

On place le point d'affixe a + ib dans le plan complexe.
À quelle distance de O se trouve-t-il ?

::: definition
Soit M l'image de z. Le **module** de z est le réel positif |z| = OM. Pour z = a + ib : |z| = √(a² + b²).
:::

::: propriete
- |z| = 0 si et seulement si z = 0.
- Pour M(z_M) et N(z_N) : MN = |z_N − z_M|.
- |z̄| = |z| et |−z| = |z| (symétries).
- |z + z′| ≤ |z| + |z′| (inégalité triangulaire) ; pour λ réel, |λz| = |λ| |z|.
- zz̄ = |z|² ; |zz′| = |z| |z′| ; |zⁿ| = |z|ⁿ pour n ≥ 1.
- Si z ≠ 0 : |1/z| = 1/|z| et |1/zⁿ| = 1/|z|ⁿ.
:::

::: exemple La nature d'un triangle
A, B et C ont pour affixes i, 3 + 2i et −2 + 4i.

1. AB = |3 + i| = √10 et AC = |−2 + 3i| = √13.
2. BC = |−5 + 2i| = √29.
3. Les côtés sont différents, et AB² + AC² = 23 ≠ 29 : ABC est un triangle quelconque.
:::

> ⚠️ Attention : |z + z′| n'est pas en général |z| + |z′|. Ainsi |1 + i| = √2, alors que |1| + |i| = 2.

::: retenir
Module = distance. Le module d'un produit est le produit des modules ; pour une somme, on n'a qu'une inégalité.
:::

::: verifie À toi : sans développer
Calcule |(2 + i)⁴|.

---

|2 + i| = √5, donc |(2 + i)⁴| = (√5)⁴ = 25.
:::

## ⭕ Ensembles de points

On cherche tous les points situés à la distance 2 d'un point A.
Comment l'écrire avec une condition sur l'affixe z ?

::: propriete
Soit A, B, C d'affixes a, b, c, avec b ≠ c, et r > 0.

- L'ensemble des points M(z) tels que |z − a| = r est le **cercle** de centre A et de rayon r.
- L'ensemble des points M(z) tels que |z − b| = |z − c| est la **médiatrice** de [BC], car MB = MC.
:::

::: figure En vert, |z − (1 + i)| = 2. En violet, les points à égale distance de B(3) et de C(5 + 2i)
<svg viewBox="0 0 346 304"><title>Cercle de centre A d'affixe 1 + i et de rayon 2, et médiatrice de [BC]</title><line x1="26.0" y1="194.0" x2="320.0" y2="194.0" stroke="#64748b" stroke-width="1.3"/><line x1="110.0" y1="278.0" x2="110.0" y2="26.0" stroke="#64748b" stroke-width="1.3"/><path d="M 320.0 194.0 l -8 -4 l 0 8 z" fill="#64748b"/><path d="M 110.0 26.0 l -4 8 l 8 0 z" fill="#64748b"/><line x1="110.0" y1="194.0" x2="152.0" y2="194.0" stroke="#0f172a" stroke-width="2.4"/><path d="M 152.0 194.0 L 143.7 190.5 L 143.7 197.5 Z" fill="#0f172a"/><line x1="110.0" y1="194.0" x2="110.0" y2="152.0" stroke="#0f172a" stroke-width="2.4"/><path d="M 110.0 152.0 L 106.5 160.3 L 113.5 160.3 Z" fill="#0f172a"/><text x="100.0" y="210.0" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="131.0" y="213.0" font-size="13" fill="#0f172a" text-anchor="middle">u</text><path d="M 127.0 201.0 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><text x="98.0" y="179.0" font-size="13" fill="#0f172a" text-anchor="middle">v</text><path d="M 94.0 167.0 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><polyline points="236.0,152.0 235.7,144.7 234.7,137.4 233.1,130.3 230.9,123.3 228.1,116.5 224.7,110.0 220.8,103.8 216.3,98.0 211.4,92.6 206.0,87.7 200.2,83.2 194.0,79.3 187.5,75.9 180.7,73.1 173.7,70.9 166.6,69.3 159.3,68.3 152.0,68.0 144.7,68.3 137.4,69.3 130.3,70.9 123.3,73.1 116.5,75.9 110.0,79.3 103.8,83.2 98.0,87.7 92.6,92.6 87.7,98.0 83.2,103.8 79.3,110.0 75.9,116.5 73.1,123.3 70.9,130.3 69.3,137.4 68.3,144.7 68.0,152.0 68.3,159.3 69.3,166.6 70.9,173.7 73.1,180.7 75.9,187.5 79.3,194.0 83.2,200.2 87.7,206.0 92.6,211.4 98.0,216.3 103.8,220.8 110.0,224.7 116.5,228.1 123.3,230.9 130.3,233.1 137.4,234.7 144.7,235.7 152.0,236.0 159.3,235.7 166.6,234.7 173.7,233.1 180.7,230.9 187.5,228.1 194.0,224.7 200.2,220.8 206.0,216.3 211.4,211.4 216.3,206.0 220.8,200.2 224.7,194.0 228.1,187.5 230.9,180.7 233.1,173.7 234.7,166.6 235.7,159.3 236.0,152.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><circle cx="152.0" cy="152.0" r="3.2" fill="#0f6e56"/><text x="161.0" y="145.0" font-size="14" fill="#0f6e56" text-anchor="middle">A</text><line x1="152.0" y1="152.0" x2="98.0" y2="87.7" stroke="#0f6e56" stroke-width="1.3" stroke-dasharray="5 4"/><text x="137.0" y="119.8" font-size="14" fill="#0f6e56" text-anchor="middle">2</text><line x1="236.0" y1="194.0" x2="320.0" y2="110.0" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="160.4" y1="34.4" x2="311.6" y2="185.6" stroke="#6d28d9" stroke-width="2.2"/><circle cx="236.0" cy="194.0" r="3.2" fill="#6d28d9"/><text x="236.0" y="212.0" font-size="14" fill="#6d28d9" text-anchor="middle">B</text><circle cx="320.0" cy="110.0" r="3.2" fill="#6d28d9"/><text x="330.0" y="104.0" font-size="14" fill="#6d28d9" text-anchor="middle">C</text><polyline points="284.5,145.5 278.0,138.9 271.5,145.5" fill="none" stroke="#6d28d9" stroke-width="1.3"/></svg>
:::

::: exemple Faire apparaître « z moins une affixe »
1. |z + 1 − 2i| = 3 s'écrit |z − (−1 + 2i)| = 3 : cercle de centre d'affixe −1 + 2i, de rayon 3.
2. |3z − 6i| = 12 s'écrit 3 |z − 2i| = 12, soit |z − 2i| = 4 : cercle de centre d'affixe 2i, de rayon 4.
:::

> ⚠️ Piège classique : lire le centre avec le mauvais signe. Dans |z + 1 − 2i|, le centre a pour affixe −1 + 2i.

> ⚠️ Attention : quand z a un coefficient, factorise-le d'abord. Le rayon est alors divisé par le module de ce coefficient.

::: retenir
|z − a| = r : cercle. |z − b| = |z − c| : médiatrice. Il faut un coefficient 1 devant z.
:::

::: verifie À toi : reconnaître
Quel est l'ensemble des points M(z) tels que |z − 4| = |z| ?

---

MA = MO avec A d'affixe 4 : c'est la médiatrice de [OA], la droite d'équation x = 2.
:::

## 🧭 Argument et écriture trigonométrique

La distance OM ne suffit pas pour placer M : tout un cercle convient.
Quelle seconde donnée fixe la direction ?

::: definition
Soit z un nombre complexe non nul et M son image. Un **argument** de z, noté arg(z), est une mesure de l'angle orienté (u⃗, OM⃗). Il est défini à 2π près.
:::

::: propriete
**Théorème.** Soit z non nul et θ réel. Si arg(z) ≡ θ [2π], alors z = |z|(cos θ + i sin θ). Réciproquement, si z = r(cos θ + i sin θ) avec **r > 0**, alors r = |z| et arg(z) ≡ θ [2π].
:::

L'écriture r(cos θ + i sin θ), avec r > 0, est l'**écriture trigonométrique** de z. La forme polaire de z est le couple formé de |z| et de la mesure principale de (u⃗, OM⃗).

::: figure Le module est la longueur OM ; l'argument θ est l'angle orienté de u⃗ vers OM⃗
<svg viewBox="0 0 291 300"><title>Argument et module de z = −2 − 2i√3</title><line x1="26.0" y1="90.4" x2="265.2" y2="90.4" stroke="#64748b" stroke-width="1.3"/><line x1="164.0" y1="274.4" x2="164.0" y2="26.0" stroke="#64748b" stroke-width="1.3"/><path d="M 265.2 90.4 l -8 -4 l 0 8 z" fill="#64748b"/><path d="M 164.0 26.0 l -4 8 l 8 0 z" fill="#64748b"/><line x1="164.0" y1="90.4" x2="210.0" y2="90.4" stroke="#0f172a" stroke-width="2.4"/><path d="M 210.0 90.4 L 201.7 86.9 L 201.7 93.9 Z" fill="#0f172a"/><line x1="164.0" y1="90.4" x2="164.0" y2="44.4" stroke="#0f172a" stroke-width="2.4"/><path d="M 164.0 44.4 L 160.5 52.7 L 167.5 52.7 Z" fill="#0f172a"/><text x="152.0" y="82.4" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="187.0" y="109.4" font-size="13" fill="#0f172a" text-anchor="middle">u</text><path d="M 183.0 97.4 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><text x="152.0" y="60.4" font-size="13" fill="#0f172a" text-anchor="middle">v</text><path d="M 148.0 48.4 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><line x1="164.0" y1="90.4" x2="72.0" y2="249.7" stroke="#0f6e56" stroke-width="2.2"/><circle cx="72.0" cy="249.7" r="3.2" fill="#0f6e56"/><text x="59.0" y="255.7" font-size="14" fill="#0f6e56" text-anchor="middle">M</text><polyline points="200.8,90.4 200.8,91.7 200.7,93.0 200.6,94.2 200.4,95.5 200.2,96.8 200.0,98.1 199.7,99.3 199.4,100.5 199.0,101.8 198.6,103.0 198.1,104.2 197.6,105.4 197.1,106.5 196.5,107.7 195.9,108.8 195.2,109.9 194.5,111.0 193.8,112.0 193.0,113.1 192.2,114.1 191.3,115.0 190.5,116.0 189.6,116.9 188.6,117.7 187.7,118.6 186.7,119.4 185.6,120.2 184.6,120.9 183.5,121.6 182.4,122.3 181.3,122.9 180.1,123.5 179.0,124.0 177.8,124.5 176.6,125.0 175.4,125.4 174.1,125.8 172.9,126.1 171.7,126.4 170.4,126.6 169.1,126.8 167.8,127.0 166.6,127.1 165.3,127.2 164.0,127.2 162.7,127.2 161.4,127.1 160.2,127.0 158.9,126.8 157.6,126.6 156.3,126.4 155.1,126.1 153.9,125.8 152.6,125.4 151.4,125.0 150.2,124.5 149.0,124.0 147.9,123.5 146.7,122.9 145.6,122.3" fill="none" stroke="#6d28d9" stroke-width="1.8"/><line x1="149.0" y1="124.0" x2="145.6" y2="122.3" stroke="#6d28d9" stroke-width="1.8"/><path d="M 145.6 122.3 L 151.4 129.2 L 154.6 122.9 Z" fill="#6d28d9"/><text x="209.1" y="135.5" font-size="14" fill="#6d28d9" text-anchor="middle">θ</text><text x="84.0" y="170.1" font-size="14" fill="#0f6e56" text-anchor="middle">|z| = 4</text></svg>
:::

::: exemple Mettre sous forme trigonométrique
Pour z = −2 − 2i√3 :

1. |z| = √(4 + 12) = 4.
2. cos θ = −1/2 et sin θ = −√3/2, donc θ ≡ −2π/3 [2π].
3. z = 4(cos(−2π/3) + i sin(−2π/3)).
:::

Les nombres d'argument 0 [2π] sont les réels strictement positifs ; d'argument π, les réels strictement négatifs. Ceux d'argument π/2 ou −π/2 sont les imaginaires purs. Plus généralement, les points M(z) avec arg(z) ≡ θ [2π] forment la demi-droite d'origine O d'angle θ, privée de O.

> ⚠️ Piège classique : un nombre négatif devant la parenthèse n'est pas un module. Comme −1 = cos π + i sin π, l'opposé de z a pour argument arg(z) + π.

::: retenir
r = |z| > 0 ; cos θ = a/r et sin θ = b/r. Vérifie les deux signes.
:::

::: verifie À toi : sur les axes
Donne l'écriture trigonométrique de 5i, puis celle de −8.

---

5i = 5(cos(π/2) + i sin(π/2)) et −8 = 8(cos π + i sin π).
:::

## 🔄 Produit, quotient et rotation

Développer un produit donne sa forme cartésienne.
Mais que deviennent les modules et les arguments ?

::: propriete
Soit z = r(cos θ + i sin θ) et z′ = r′(cos θ′ + i sin θ′), avec r > 0 et r′ > 0.

- zz′ = rr′(cos(θ + θ′) + i sin(θ + θ′)) ;
- z² = r²(cos 2θ + i sin 2θ) ;
- z/z′ = (r/r′)(cos(θ − θ′) + i sin(θ − θ′)).
:::

Les formules d'addition du cosinus et du sinus démontrent la première.

::: exemple Deux écritures du même produit
1. 1 + i√3 a pour module 2 et pour argument π/3 ; 1 + i a pour module √2 et pour argument π/4.
2. Leur produit a donc pour module 2√2 et pour argument 7π/12.
3. En développant : (1 + i√3)(1 + i) = (1 − √3) + i(1 + √3).
4. On en déduit cos(7π/12) = (1 − √3)/(2√2) et sin(7π/12) = (1 + √3)/(2√2).
:::

Multiplier z **non nul** par cos θ + i sin θ garde le module et ajoute θ à l'argument. Le point d'affixe z(cos θ + i sin θ) est donc l'image de M(z) par la **rotation de centre O et d'angle θ**. Par exemple, le point d'affixe iz est l'image de M par la rotation de centre O et d'angle π/2.

::: figure Même distance à O, angle augmenté de θ
<svg viewBox="0 0 302 281"><title>N d'affixe z(cos θ + i sin θ) est l'image de M(z) par la rotation de centre O et d'angle θ</title><line x1="26.0" y1="213.2" x2="275.6" y2="213.2" stroke="#64748b" stroke-width="1.3"/><line x1="78.0" y1="254.8" x2="78.0" y2="26.0" stroke="#64748b" stroke-width="1.3"/><path d="M 275.6 213.2 l -8 -4 l 0 8 z" fill="#64748b"/><path d="M 78.0 26.0 l -4 8 l 8 0 z" fill="#64748b"/><line x1="78.0" y1="213.2" x2="130.0" y2="213.2" stroke="#0f172a" stroke-width="2.4"/><path d="M 130.0 213.2 L 121.7 209.7 L 121.7 216.7 Z" fill="#0f172a"/><line x1="78.0" y1="213.2" x2="78.0" y2="161.2" stroke="#0f172a" stroke-width="2.4"/><path d="M 78.0 161.2 L 74.5 169.5 L 81.5 169.5 Z" fill="#0f172a"/><text x="68.0" y="229.2" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="104.0" y="232.2" font-size="13" fill="#0f172a" text-anchor="middle">u</text><path d="M 100.0 220.2 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><text x="66.0" y="193.2" font-size="13" fill="#0f172a" text-anchor="middle">v</text><path d="M 62.0 181.2 h 8 m -3 -2.5 l 3 2.5 l -3 2.5" fill="none" stroke="#0f172a" stroke-width="1.1"/><line x1="78.0" y1="213.2" x2="228.7" y2="172.8" stroke="#0f6e56" stroke-width="2.0"/><line x1="78.0" y1="213.2" x2="118.4" y2="62.5" stroke="#6d28d9" stroke-width="2.0"/><circle cx="228.7" cy="172.8" r="3.2" fill="#0f6e56"/><text x="240.7" y="176.8" font-size="14" fill="#0f6e56" text-anchor="middle">M</text><circle cx="118.4" cy="62.5" r="3.2" fill="#6d28d9"/><text x="118.4" y="53.5" font-size="14" fill="#6d28d9" text-anchor="middle">N</text><polyline points="153.3,193.0 152.2,189.1 150.8,185.2 149.3,181.5 147.5,177.8 145.5,174.2 143.4,170.7 141.1,167.4 138.6,164.1 136.0,161.0 133.2,158.0 130.2,155.2 127.1,152.6 123.8,150.1 120.5,147.8 117.0,145.7 113.4,143.7 109.7,141.9 106.0,140.4 102.1,139.0 98.2,137.9" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="106.0" y1="140.4" x2="98.2" y2="137.9" stroke="#0f172a" stroke-width="1.6"/><path d="M 98.2 137.9 L 105.0 143.8 L 107.2 137.1 Z" fill="#0f172a"/><text x="146.0" y="149.2" font-size="14" fill="#0f172a" text-anchor="middle">θ</text></svg>
:::

> ⚠️ Attention : on multiplie les modules, mais on **ajoute** les arguments. On ne les multiplie pas.

::: retenir
Produit : modules multipliés, arguments ajoutés. Quotient : modules divisés, arguments soustraits.
:::

::: verifie À toi : un quotient
z a pour module 6 et pour argument 5π/6 ; z′ a pour module 3 et pour argument π/3. Écris z/z′ sous forme cartésienne.

---

Module 2, argument π/2 : z/z′ = 2i.
:::
