# 🧿 Nombres complexes — des nombres qui vivent dans un plan

> 💡 «Une droite ne suffit plus : on ajoute un nombre i, et les nombres remplissent tout le plan.»

On part d'un nombre i dont le carré vaut −1. Huit notions : l'ensemble ℂ, ses opérations, le conjugué, l'équation z² = α, puis le plan complexe, le module, l'argument et enfin les produits, les quotients et les rotations. **Dans tout le chapitre, le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗).**

## 🧱 L'ensemble ℂ et l'écriture cartésienne

Aucun réel x ne vérifie x² = −1 : un carré réel n'est pas strictement négatif.
Et si l'on agrandissait l'ensemble des nombres, comme on l'a déjà fait en passant de ℕ à ℤ, puis à ℝ ?

::: definition
Il existe un ensemble appelé **ensemble des nombres complexes**, noté ℂ, tel que : ℂ contient ℝ ; ℂ contient un élément noté **i** tel que **i² = −1** ; ℂ est muni d'une addition et d'une multiplication qui ont les mêmes propriétés que dans ℝ ; tout élément z de ℂ s'écrit de façon **unique** z = a + ib, avec a et b **réels**.
:::

L'écriture z = a + ib est l'**écriture cartésienne** (ou algébrique) de z. Le réel a est la **partie réelle** de z, notée ℜe(z). Le réel b est sa **partie imaginaire**, notée ℑm(z). Le nombre z est **imaginaire pur** si ℜe(z) = 0 et ℑm(z) ≠ 0.

::: propriete
Soit z = a + ib et z′ = a′ + ib′, avec a, b, a′, b′ réels.

- z = z′ si et seulement si a = a′ et b = b′.
- z = 0 si et seulement si a = 0 et b = 0.
- z est réel si et seulement si b = 0.
:::

::: exemple Trouver les réels x et y tels que (x + 2y) + i(x − y) = 5 + 2i

1. Les deux membres sont écrits sous forme cartésienne, avec des réels.
2. On identifie : x + 2y = 5 et x − y = 2.
3. En soustrayant : 3y = 3, donc y = 1 puis x = 3.

:::

::: piege
**Erreur : mettre i dans la partie imaginaire.** Pour z = 4 − 7i, on a ℜe(z) = 4 et ℑm(z) = −7. La partie imaginaire est le réel −7, pas −7i.
:::

::: verifie À toi : un imaginaire pur
Pour quelle valeur du réel m le nombre z = (m² − 4) + i(m + 2) est-il imaginaire pur ?

---

Il faut m² − 4 = 0 et m + 2 ≠ 0. La première condition donne m = 2 ou m = −2 ; m = −2 rend z nul. Donc m = 2, et z = 4i.
:::

::: retenir
z = a + ib avec a et b réels : écriture unique, donc deux complexes sont égaux quand leurs parties réelles et leurs parties imaginaires sont égales.
:::

## ➗ Calculer dans ℂ : produit, inverse, quotient, puissances de i

En électricité comme en géométrie, on multiplie et on divise des nombres complexes.
Peut-on garder les règles de calcul de ℝ, et revenir à la forme a + ib ?

On calcule comme dans ℝ, puis on remplace i² par −1. Pour z = a + ib et z′ = a′ + ib′, avec a, b, a′, b′ réels :

- ℜe(z + z′) = ℜe(z) + ℜe(z′) et ℑm(z + z′) = ℑm(z) + ℑm(z′) ;
- ℜe(zz′) = aa′ − bb′ et ℑm(zz′) = ab′ + a′b.

Pour l'**inverse** d'un complexe non nul z = a + ib, on multiplie numérateur et dénominateur par a − ib : le dénominateur devient le réel a² + b².

::: propriete
Soit z = a + ib un complexe non nul, avec a et b réels. Alors ℜe(1/z) = a/(a² + b²) et ℑm(1/z) = −b/(a² + b²).

Les puissances de i tournent de quatre en quatre : i⁰ = 1, i¹ = i, i² = −1, i³ = −i, puis i⁴ = 1. Pour tout entier relatif n, iⁿ ne dépend que du reste de la division de n par 4. Par exemple, i⁻¹ = −i.
:::

::: exemple Écrire (3 + 2i)/(1 − i) sous forme cartésienne

1. On multiplie en haut et en bas par 1 + i : le dénominateur vaut (1 − i)(1 + i) = 1 − i² = 2.
2. Numérateur : (3 + 2i)(1 + i) = 3 + 3i + 2i + 2i² = 1 + 5i.
3. Le quotient vaut 1/2 + (5/2)i.

:::

::: exemple Calculer i²⁰²⁷

1. On divise 2027 par 4 : 2027 = 4 × 506 + 3.
2. i²⁰²⁷ = (i⁴)⁵⁰⁶ × i³ = i³ = −i.

:::

::: piege
**Erreur : prendre l'inverse partie par partie.** 1/(1 + i) n'est pas 1 − i : le produit (1 + i)(1 − i) vaut 2, pas 1. L'inverse est (1 − i)/2.
:::

::: verifie À toi : un quotient
Écris (1 + 2i)/(3 − i) sous forme cartésienne.

---

On multiplie par 3 + i : (1 + 2i)(3 + i) = 1 + 7i et (3 − i)(3 + i) = 10. Le quotient vaut 1/10 + (7/10)i.
:::

::: retenir
i² = −1 ; pour diviser par a + ib ≠ 0, on multiplie numérateur et dénominateur par a − ib.
:::

## 🪞 Le conjugué

Le nombre a − ib vient de servir à rendre un dénominateur réel.
Il mérite un nom, et des règles de calcul qui évitent de tout redévelopper.

::: definition
Soit z = a + ib avec a et b réels. Le **conjugué** de z, noté z̄, est le nombre z̄ = a − ib.
:::

On obtient directement z + z̄ = 2a et z z̄ = a² + b² : ces deux nombres sont réels.

::: propriete
Pour tous complexes z et z′ et tout entier naturel non nul n :

- le conjugué de z + z′ est z̄ + z̄′, celui de zz′ est z̄ × z̄′, celui de zⁿ est z̄ⁿ ;
- si z ≠ 0, le conjugué de 1/z est 1/z̄ et celui de 1/zⁿ est 1/z̄ⁿ ;
- z = z̄ si et seulement si z est réel ;
- z = −z̄ si et seulement si ℜe(z) = 0, c'est-à-dire z nul ou imaginaire pur.
:::

::: exemple Résoudre dans ℂ l'équation 3z − z̄ = 4 + 8i

1. On pose z = x + iy avec x et y réels.
2. 3z − z̄ = 3x + 3iy − x + iy = 2x + 4iy.
3. On identifie : 2x = 4 et 4y = 8. La solution est z = 2 + 2i.

:::

::: piege
**Erreur : confondre conjugué et opposé.** Le conjugué de −3 + 5i est −3 − 5i : seule la partie imaginaire change de signe. Le nombre 3 − 5i est l'opposé.
:::

::: verifie À toi : réel ou non ?
z est un complexe quelconque. Le nombre Z = z² + z̄² est-il réel ?

---

Le conjugué de Z est z̄² + z² = Z. Comme Z est égal à son conjugué, Z est réel.
:::

::: retenir
z̄ = a − ib ; z z̄ = a² + b² ; z réel ⇔ z = z̄ ; ℜe(z) = 0 ⇔ z = −z̄.
:::

## 🎯 L'équation z² = α, avec α réel

Dans ℝ, l'équation z² = −9 n'a pas de solution.
Dans ℂ, qu'en est-il, sachant que i² = −1 ?

::: propriete
Pour tout réel α **non nul**, l'équation z² = α admet exactement deux solutions dans ℂ :

- si α > 0 : √α et −√α ;
- si α < 0 : i√|α| et −i√|α|.

Pour α = 0, la seule solution est 0.
:::

Une équation du second degré à coefficients réels se ramène à ce cas par la **forme canonique**.

::: exemple Résoudre dans ℂ z² − 4z + 13 = 0

1. Forme canonique : z² − 4z + 13 = (z − 2)² + 9.
2. L'équation devient (z − 2)² = −9, donc z − 2 = 3i ou z − 2 = −3i.
3. Les solutions sont 2 + 3i et 2 − 3i.

:::

::: piege
**Erreur : oublier i sous un réel négatif.** Les solutions de z² = −9 sont 3i et −3i, car (3i)² = 9i² = −9. Les réels 3 et −3 ont pour carré 9.
:::

::: verifie À toi : forme canonique
Résous dans ℂ z² + 2z + 6 = 0.

---

z² + 2z + 6 = (z + 1)² + 5, donc (z + 1)² = −5 et z + 1 = i√5 ou −i√5. Les solutions sont −1 + i√5 et −1 − i√5.
:::

::: retenir
Si α < 0, les solutions de z² = α sont i√|α| et −i√|α|.
:::

## 🗺️ Le plan complexe : affixe d'un point, d'un vecteur

Un réel se place sur une droite graduée. Un complexe porte deux réels, a et b.
Où le placer ?

::: definition
Au complexe z = a + ib (a, b réels) on associe le point M(a ; b) : M est l'**image** de z, notée M(z), et z est l'**affixe** de M, notée z_M. Le repère étant orthonormé direct, le plan est alors le **plan complexe**. L'affixe du vecteur MN⃗ est le complexe z_N − z_M.
:::

L'image de z̄ est le symétrique de M par rapport à l'axe (O, u⃗).

::: figure Ajouter c = −4 + i à l'affixe de M, c'est le déplacer par le vecteur d'affixe c ; l'image N de z̄ est son symétrique par rapport à l'axe horizontal
<svg viewBox="0 0 256 292"><title>Le point M d'affixe 3 + 2i, son symétrique et son image par une translation</title><line x1="20.0" y1="272.0" x2="20.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="56.0" y1="272.0" x2="56.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="92.0" y1="272.0" x2="92.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="128.0" y1="272.0" x2="128.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="164.0" y1="272.0" x2="164.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="200.0" y1="272.0" x2="200.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="236.0" y1="272.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="272.0" x2="236.0" y2="272.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="236.0" x2="236.0" y2="236.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="200.0" x2="236.0" y2="200.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="236.0" y2="164.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="128.0" x2="236.0" y2="128.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="92.0" x2="236.0" y2="92.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="56.0" x2="236.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="20.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="248.6" y2="164.0" stroke="#0f172a" stroke-width="1.3"/><polygon points="248.6,164.0 239.6,168.0 239.6,160.0" fill="#0f172a"/><line x1="92.0" y1="272.0" x2="92.0" y2="7.4" stroke="#0f172a" stroke-width="1.3"/><polygon points="92.0,7.4 96.0,16.4 88.0,16.4" fill="#0f172a"/><line x1="128.0" y1="167.6" x2="128.0" y2="160.4" stroke="#0f172a" stroke-width="1.6"/><line x1="88.4" y1="128.0" x2="95.6" y2="128.0" stroke="#0f172a" stroke-width="1.6"/><line x1="200.0" y1="92.0" x2="200.0" y2="236.0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="200.0" y1="92.0" x2="56.0" y2="56.0" stroke="#c2410c" stroke-width="2.4"/><polygon points="56.0,56.0 65.7,54.3 63.8,62.1" fill="#c2410c"/><circle cx="200.0" cy="92.0" r="4" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/><circle cx="200.0" cy="236.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="56.0" cy="56.0" r="4" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><text x="82.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="128.0" y="181.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="82.0" y="133.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="220.0" y="86.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M(z)</text><text x="219.0" y="250.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N(z̄)</text><text x="52.0" y="45.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M′(z + c)</text></svg>
:::

::: propriete
Pour tous vecteurs s⃗ et t⃗ du plan et tous réels α et β, l'affixe de α s⃗ + β t⃗ est α × (affixe de s⃗) + β × (affixe de t⃗).

Ainsi, pour c complexe, M′ d'affixe z + c est l'image de M par la translation de vecteur d'affixe c. Pour k réel non nul, M′ d'affixe kz est l'image de M par l'homothétie de centre O et de rapport k.
:::

ABCD est un parallélogramme quand AB⃗ = DC⃗. Pour A ≠ B, les points A, B, C sont alignés quand l'affixe de AC⃗ est égale à λ fois celle de AB⃗, avec λ réel.

::: exemple Trouver D tel que ABCD soit un parallélogramme, avec A(−2 + i), B(1 − i), C(4 + 2i)

1. Affixe de AB⃗ : (1 − i) − (−2 + i) = 3 − 2i.
2. DC⃗ = AB⃗ donne (4 + 2i) − z_D = 3 − 2i.
3. Donc z_D = 1 + 4i.

:::

::: piege
**Erreur : soustraire dans le mauvais ordre.** L'affixe de AB⃗ est z_B − z_A, extrémité moins origine. z_A − z_B est l'affixe de BA⃗.
:::

::: verifie À toi : alignés ?
Les points A(1 − 2i), B(3 + i) et C(7 + 7i) sont-ils alignés ?

---

AB⃗ a pour affixe 2 + 3i et AC⃗ a pour affixe 6 + 9i = 3(2 + 3i). Donc AC⃗ = 3 AB⃗ : les points sont alignés.
:::

::: retenir
MN⃗ a pour affixe z_N − z_M ; z + c déplace par une translation, kz (k ≠ 0 réel) par une homothétie de centre O.
:::

## 📏 Le module : une longueur

Le point M d'affixe z est à une certaine distance de l'origine.
Comment la lire sur a et b, et que dit-elle des distances entre deux points ?

::: definition
Le **module** de z, noté |z|, est le réel positif |z| = OM, où M est l'image de z. Pour z = a + ib avec a et b réels : |z| = √(a² + b²), et z z̄ = |z|².
:::

::: propriete
Pour tous complexes z, z′, tout réel λ, tout entier naturel non nul n et tous points M, N d'affixes z_M, z_N :

- |z| = 0 si et seulement si z = 0 ; |z̄| = |z| ; MN = |z_N − z_M| ;
- |λz| = |λ| |z| ; |zz′| = |z| |z′| ; |zⁿ| = |z|ⁿ ;
- si z ≠ 0 : |1/z| = 1/|z| et |1/zⁿ| = 1/|z|ⁿ ;
- **inégalité triangulaire** : |z + z′| ≤ |z| + |z′|.
:::

Deux ensembles de points se lisent sur des distances. Soit A d'affixe z_A et B d'affixe z_B.

- |z − z_A| = r (avec r > 0) : AM = r, le **cercle** de centre A et de rayon r.
- |z − z_A| = |z − z_B| (avec A ≠ B) : AM = BM, la **médiatrice** du segment [AB].

Les distances AB, AC et BC, calculées par les modules, donnent aussi la nature d'un triangle ABC.

::: figure Les points M tels que |z − (2 − i)| = 2 forment le cercle de centre A et de rayon 2
<svg viewBox="0 0 292 256"><title>Le cercle de centre le point A d'affixe 2 − i et de rayon 2</title><line x1="20.0" y1="236.0" x2="20.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="56.0" y1="236.0" x2="56.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="92.0" y1="236.0" x2="92.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="128.0" y1="236.0" x2="128.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="164.0" y1="236.0" x2="164.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="200.0" y1="236.0" x2="200.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="236.0" y1="236.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="272.0" y1="236.0" x2="272.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="236.0" x2="272.0" y2="236.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="200.0" x2="272.0" y2="200.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="272.0" y2="164.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="128.0" x2="272.0" y2="128.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="92.0" x2="272.0" y2="92.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="56.0" x2="272.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="20.0" x2="272.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="92.0" x2="284.6" y2="92.0" stroke="#0f172a" stroke-width="1.3"/><polygon points="284.6,92.0 275.6,96.0 275.6,88.0" fill="#0f172a"/><line x1="56.0" y1="236.0" x2="56.0" y2="7.4" stroke="#0f172a" stroke-width="1.3"/><polygon points="56.0,7.4 60.0,16.4 52.0,16.4" fill="#0f172a"/><line x1="92.0" y1="95.6" x2="92.0" y2="88.4" stroke="#0f172a" stroke-width="1.6"/><line x1="52.4" y1="56.0" x2="59.6" y2="56.0" stroke="#0f172a" stroke-width="1.6"/><circle cx="128.0" cy="128.0" r="72.0" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><line x1="128.0" y1="128.0" x2="200.0" y2="128.0" stroke="#c2410c" stroke-width="2"/><circle cx="128.0" cy="128.0" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="46.0" y="108.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="92.0" y="109.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="46.0" y="61.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="124.0" y="146.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="168.0" y="121.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r = 2</text></svg>
:::

::: figure Les points M tels que MA = MB, ici M en haut, forment la médiatrice de [AB] (droite verte), avec A(−1 + i) et B(3 + 3i) ; le point vert est le milieu de [AB]
<svg viewBox="0 0 256 256"><title>Les points A et B et la médiatrice du segment AB</title><line x1="20.0" y1="236.0" x2="20.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="56.0" y1="236.0" x2="56.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="92.0" y1="236.0" x2="92.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="128.0" y1="236.0" x2="128.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="164.0" y1="236.0" x2="164.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="200.0" y1="236.0" x2="200.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="236.0" y1="236.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="236.0" x2="236.0" y2="236.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="200.0" x2="236.0" y2="200.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="236.0" y2="164.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="128.0" x2="236.0" y2="128.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="92.0" x2="236.0" y2="92.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="56.0" x2="236.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="20.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="200.0" x2="248.6" y2="200.0" stroke="#0f172a" stroke-width="1.3"/><polygon points="248.6,200.0 239.6,204.0 239.6,196.0" fill="#0f172a"/><line x1="92.0" y1="236.0" x2="92.0" y2="7.4" stroke="#0f172a" stroke-width="1.3"/><polygon points="92.0,7.4 96.0,16.4 88.0,16.4" fill="#0f172a"/><line x1="128.0" y1="203.6" x2="128.0" y2="196.4" stroke="#0f172a" stroke-width="1.6"/><line x1="88.4" y1="164.0" x2="95.6" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><line x1="56.0" y1="164.0" x2="200.0" y2="92.0" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="74.0" y1="20.0" x2="182.0" y2="236.0" stroke="#0f6e56" stroke-width="2.6"/><line x1="92.0" y1="56.0" x2="56.0" y2="164.0" stroke="#c2410c" stroke-width="1.6"/><line x1="92.0" y1="56.0" x2="200.0" y2="92.0" stroke="#c2410c" stroke-width="1.6"/><circle cx="56.0" cy="164.0" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="200.0" cy="92.0" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="92.0" cy="56.0" r="4" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><circle cx="128.0" cy="128.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="82.0" y="216.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="128.0" y="217.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="82.0" y="169.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="46.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="212.0" y="86.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="105.0" y="49.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

::: exemple Décrire l'ensemble des M(z) tels que |z + 2 − 3i| = 4

1. On écrit z + 2 − 3i = z − (−2 + 3i).
2. La condition est AM = 4, avec A d'affixe −2 + 3i.
3. C'est le cercle de centre A(−2 ; 3) et de rayon 4.

:::

::: piege
**Erreur : ajouter les modules.** |3| + |4i| = 7, alors que |3 + 4i| = √25 = 5. L'inégalité triangulaire n'est une égalité que dans des cas particuliers.
:::

::: piege
**Erreur : lire le centre avec le mauvais signe.** Dans |z + 2 − 3i|, il faut écrire une différence : le centre a pour affixe −2 + 3i, et non 2 − 3i.
:::

::: verifie À toi : un ensemble de points
Quel est l'ensemble des points M(z) tels que |z − 2i| = |z + 4| ?

---

C'est AM = BM avec A d'affixe 2i et B d'affixe −4 : la médiatrice du segment [AB].
:::

::: retenir
MN = |z_N − z_M| ; |z − z_A| = r (r > 0) est un cercle, |z − z_A| = |z − z_B| (A ≠ B) une médiatrice.
:::

## 🧭 Argument et écriture trigonométrique

Deux points à la même distance de O peuvent être n'importe où sur un cercle.
Il manque une direction : un angle.

::: definition
Soit z un complexe non nul et M son image. On appelle **argument** de z, noté arg(z), toute mesure de l'angle orienté (u⃗, OM⃗). Il est défini modulo 2π.
:::

::: propriete
Soit z = a + ib non nul et θ un réel.

- Si arg(z) ≡ θ [2π], alors z = |z|(cos θ + i sin θ).
- Réciproquement, si z = r(cos θ + i sin θ) avec **r > 0**, alors r = |z| et arg(z) ≡ θ [2π].

On en tire cos θ = a/|z| et sin θ = b/|z|. L'écriture z = r(cos θ + i sin θ), r > 0, est l'**écriture trigonométrique** de z. La **forme polaire** de z est la donnée de |z| et de la mesure principale θ de (u⃗, OM⃗), dans ]−π ; π].
:::

Par symétrie, on a aussi arg(z̄) ≡ −arg(z) et arg(−z) ≡ arg(z) + π [2π]. L'ensemble des M tels que arg(z) ≡ θ [2π] est la **demi-droite** d'origine O qui fait l'angle θ avec u⃗, **privée de O**.

::: figure Le point M d'affixe z = −√3 + 3i est à la distance r = 2√3 de O, et l'angle θ vaut 2π/3
<svg viewBox="0 0 256 220"><title>Le point M d'affixe −√3 + 3i, à la distance 2√3 de O</title><line x1="56" y1="200" x2="56" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="92" y1="200" x2="92" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="128" y1="200" x2="128" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="164" y1="200" x2="164" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="200" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="236" y1="200" x2="236" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="20" x2="236" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="56" x2="236" y2="56" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="92" x2="236" y2="92" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="128" x2="236" y2="128" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="164" x2="236" y2="164" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="200" x2="236" y2="200" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="164" x2="248.6" y2="164" stroke="#0f172a" stroke-width="1.3"/><polygon points="248.6,164 239.6,168 239.6,160" fill="#0f172a"/><line x1="164" y1="200" x2="164" y2="7.4" stroke="#0f172a" stroke-width="1.3"/><polygon points="164,7.4 168,16.4 160,16.4" fill="#0f172a"/><line x1="200" y1="167.6" x2="200" y2="160.4" stroke="#0f172a" stroke-width="1.6"/><line x1="160.4" y1="128" x2="167.6" y2="128" stroke="#0f172a" stroke-width="1.6"/><line x1="101.6" y1="56" x2="101.6" y2="164" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="101.6" y1="56" x2="164" y2="56" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="164" y1="164" x2="101.6" y2="56" stroke="#1d4ed8" stroke-width="2.6"/><polyline points="188.0,164.0 187.9,162.3 187.8,160.7 187.5,159.0 187.1,157.4 186.6,155.8 185.9,154.2 185.2,152.7 184.4,151.3 183.4,149.9 182.4,148.6 181.3,147.3 180.1,146.2 178.8,145.1 177.4,144.1 176.0,143.2 174.5,142.4 173.0,141.7 171.4,141.2 169.8,140.7 168.2,140.4 166.5,140.1 164.8,140.0 163.2,140.0 161.5,140.1 159.8,140.4 158.2,140.7 156.6,141.2 155.0,141.7 153.5,142.4 152.0,143.2" fill="none" stroke="#c2410c" stroke-width="1.8"/><circle cx="101.6" cy="56" r="4" fill="#1d4ed8"/><text x="154" y="181" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="200" y="181" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="175" y="125" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="91.6" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="72" y="112" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r = 2√3</text><text x="194" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><text x="101.6" y="181" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−√3</text><text x="174" y="51" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text></svg>
:::

::: exemple Écriture trigonométrique de z = −√2 − i√6

1. |z| = √(2 + 6) = 2√2.
2. cos θ = −√2/(2√2) = −1/2 et sin θ = −√6/(2√2) = −√3/2.
3. Les deux signes sont négatifs : θ = −2π/3.
4. z = 2√2 (cos(−2π/3) + i sin(−2π/3)).

:::

::: piege
**Erreur : garder un nombre négatif devant la parenthèse.** −2(cos(π/5) + i sin(π/5)) n'est pas une écriture trigonométrique, car r = −2 < 0. On écrit 2(cos(−4π/5) + i sin(−4π/5)).
:::

::: piege
**Erreur : choisir θ avec un seul rapport.** Deux angles d'un tour ont la même tangente. Il faut le signe de cos θ **et** celui de sin θ.
:::

::: verifie À toi : forme polaire
Donne l'écriture trigonométrique de z = 4√3 − 4i.

---

|z| = √(48 + 16) = 8, cos θ = √3/2 et sin θ = −1/2, donc θ = −π/6. z = 8(cos(−π/6) + i sin(−π/6)).
:::

::: retenir
z ≠ 0 : z = r(cos θ + i sin θ) avec r = |z| > 0, et θ fixé par les signes de a et de b.
:::

## 🔄 Produit, quotient et rotations

Développer des produits en écriture cartésienne devient vite long.
Avec le module et l'argument, le calcul est-il plus court ?

::: propriete
Soit z = r(cos θ + i sin θ) et z′ = r′(cos θ′ + i sin θ′) deux complexes non nuls (écritures trigonométriques).

- zz′ = rr′(cos(θ + θ′) + i sin(θ + θ′)) : les modules se multiplient, les arguments s'**ajoutent** ;
- z² = r²(cos 2θ + i sin 2θ) ;
- z/z′ = (r/r′)(cos(θ − θ′) + i sin(θ − θ′)) : les arguments se **soustraient**.
:::

En particulier, arg(1/z) ≡ −arg(z) [2π]. Les autres puissances s'obtiennent de proche en proche : (1 + i)² = 2i, donc (1 + i)⁴ = −4 et (1 + i)⁸ = 16.

::: propriete
Soit w = cos α + i sin α, de module 1. Le point M′ d'affixe wz est l'image de M d'affixe z par la **rotation de centre O et d'angle α**. En particulier, iz correspond à l'angle π/2.
:::

En effet, |wz| = |z| et, pour z ≠ 0, arg(wz) ≡ arg(z) + α [2π] : le point reste à la même distance de O et tourne de α.

::: figure Multiplier l'affixe z = 3 + i par i, c'est faire tourner le point M d'un quart de tour autour de O
<svg viewBox="0 0 256 220"><title>Les points M d'affixe 3 + i et M′ d'affixe −1 + 3i, à la même distance de O</title><line x1="20.0" y1="200.0" x2="20.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="56.0" y1="200.0" x2="56.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="92.0" y1="200.0" x2="92.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="128.0" y1="200.0" x2="128.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="164.0" y1="200.0" x2="164.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="200.0" y1="200.0" x2="200.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="236.0" y1="200.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="200.0" x2="236.0" y2="200.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="236.0" y2="164.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="128.0" x2="236.0" y2="128.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="92.0" x2="236.0" y2="92.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="56.0" x2="236.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="20.0" x2="236.0" y2="20.0" stroke="#e2e8f0" stroke-width="1"/><line x1="20.0" y1="164.0" x2="248.6" y2="164.0" stroke="#0f172a" stroke-width="1.3"/><polygon points="248.6,164.0 239.6,168.0 239.6,160.0" fill="#0f172a"/><line x1="92.0" y1="200.0" x2="92.0" y2="7.4" stroke="#0f172a" stroke-width="1.3"/><polygon points="92.0,7.4 96.0,16.4 88.0,16.4" fill="#0f172a"/><line x1="128.0" y1="167.6" x2="128.0" y2="160.4" stroke="#0f172a" stroke-width="1.6"/><line x1="88.4" y1="128.0" x2="95.6" y2="128.0" stroke="#0f172a" stroke-width="1.6"/><line x1="92.0" y1="164.0" x2="200.0" y2="128.0" stroke="#1d4ed8" stroke-width="2.4"/><line x1="92.0" y1="164.0" x2="56.0" y2="56.0" stroke="#c2410c" stroke-width="2.4"/><polyline points="119.3,154.9 118.9,153.8 118.5,152.8 118.1,151.7 117.6,150.7 117.0,149.7 116.4,148.8 115.8,147.8 115.2,146.9 114.5,146.0 113.8,145.1 113.0,144.3 112.2,143.5 111.4,142.7 110.5,142.0 109.7,141.2 108.8,140.6 107.8,139.9 106.9,139.3 105.9,138.8 104.9,138.2 103.9,137.8 102.8,137.3 101.8,136.9 100.7,136.5 99.6,136.2 98.5,135.9 97.4,135.7 96.3,135.5 95.2,135.4 94.0,135.3 92.9,135.2 91.8,135.2 90.7,135.2 89.5,135.3 88.4,135.4 87.3,135.6 86.2,135.8 85.1,136.0 84.0,136.3 82.9,136.7" fill="none" stroke="#0f6e56" stroke-width="1.8"/><circle cx="200.0" cy="128.0" r="4" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/><circle cx="56.0" cy="56.0" r="4" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><text x="82.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="128.0" y="181.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="102" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="214.0" y="119.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M(z)</text><text x="50.0" y="46.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M′(iz)</text><text x="132" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text></svg>
:::

::: exemple Valeurs exactes de cos(π/12) et sin(π/12) avec z = (1 + i√3)/(1 + i)

1. Forme cartésienne : (1 + i√3)(1 − i)/2 = (√3 + 1)/2 + i(√3 − 1)/2.
2. Modules et arguments : (2 ; π/3) pour le numérateur, (√2 ; π/4) pour le dénominateur.
3. Donc |z| = 2/√2 = √2 et arg(z) ≡ π/3 − π/4 = π/12 [2π].
4. En comparant : cos(π/12) = (√3 + 1)/(2√2) = (√6 + √2)/4 et sin(π/12) = (√6 − √2)/4. On retrouve la valeur de cos(π/12) obtenue au chapitre 13 par la formule d'addition.

:::

::: piege
**Erreur : multiplier les arguments.** Pour un produit, les arguments s'ajoutent : arg(i × i) ≡ π/2 + π/2 = π, et i² = −1 ✓. Le produit π/2 × π/2 ne veut rien dire ici.
:::

::: verifie À toi : faire tourner un point
A a pour affixe 2. Quelle est l'affixe de son image par la rotation de centre O et d'angle π/3 ?

---

On multiplie par cos(π/3) + i sin(π/3) = 1/2 + i√3/2 : l'affixe est 1 + i√3.
:::

::: retenir
Pour z et z′ non nuls : produit, modules multipliés, arguments ajoutés ; quotient : modules divisés, arguments soustraits ; wz avec |w| = 1 tourne autour de O.
:::
