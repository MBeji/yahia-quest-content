# 🎯 Limites de suites réelles — où vont les termes ?

> 💡 «Le centième terme renseigne sur le centième rang ; la limite renseigne sur tous les rangs lointains.»

Au chapitre 9, tu as étudié le sens de variation et les bornes d'une suite. Ici, tu cherches ce que deviennent ses termes quand le rang grandit sans fin. Huit notions, dans l'ordre : convergence, premiers outils, opérations, limite infinie, règles avec l'infini, qⁿ, suites uₙ₊₁ = a uₙ + b, puis sommes et figures.

## 🔭 Suite convergente

On étudie uₙ = 3 + (−1)ⁿ × 2/n pour n ≥ 1 : on lit 1, puis 4, puis 2,33, puis 3,5.
Les termes passent de part et d'autre de 3. Finissent-ils par en rester aussi près qu'on veut ?

::: definition
La suite (uₙ), n ≥ p, **converge** vers le réel L si, pour tout réel ε > 0, il existe un entier naturel N tel que : si n ≥ N, alors |uₙ − L| < ε. On écrit lim uₙ = L (n tend vers +∞) et l'on dit que L est la **limite** de la suite. Une suite qui ne converge pas est **divergente**.
:::

::: figure Avec ε = 0,5 : à partir du rang 5, chaque point est dans la bande rouge entre 2,5 et 3,5
<svg viewBox="0 0 340 234">
<title>Les points (n ; uₙ), avec uₙ = 3 + (−1)ⁿ × 2/n, et la bande comprise entre y = 2,5 et y = 3,5</title>
<line x1="36.0" y1="212.0" x2="36.0" y2="8.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="36.0" y1="212.0" x2="334.0" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,212.0 328.0,208.0 328.0,216.0" fill="#0f172a"/>
<polygon points="36.0,6.0 32.0,14.0 40.0,14.0" fill="#0f172a"/>
<text x="332.0" y="204.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="46.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ</text>
<text x="27.0" y="226.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="176.0" y1="212.0" x2="176.0" y2="64.0" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/>
<line x1="64.0" y1="209.0" x2="64.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="64.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="120.0" y1="209.0" x2="120.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="120.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="176.0" y1="209.0" x2="176.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="176.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N = 5</text>
<line x1="232.0" y1="209.0" x2="232.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="232.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text>
<line x1="288.0" y1="209.0" x2="288.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="288.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text>
<line x1="33.0" y1="112.0" x2="39.0" y2="112.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="116.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,5</text>
<line x1="33.0" y1="92.0" x2="39.0" y2="92.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="96.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="33.0" y1="72.0" x2="39.0" y2="72.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="76.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,5</text>
<line x1="36.0" y1="92.0" x2="322.0" y2="92.0" stroke="#64748b" stroke-width="1.2"/>
<line x1="36.0" y1="72.0" x2="322.0" y2="72.0" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="36.0" y1="112.0" x2="322.0" y2="112.0" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="64.0" cy="172.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="92.0" cy="52.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="120.0" cy="118.7" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="148.0" cy="72.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="176.0" cy="108.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="204.0" cy="78.7" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="232.0" cy="103.4" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="260.0" cy="82.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="288.0" cy="100.9" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="316.0" cy="84.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
</svg>
:::

Ici |uₙ − 3| = 2/n. Pour ε = 0,5, il suffit que n > 4 : on prend N = 5. Pour un ε plus petit, il faut un rang N plus grand, mais il en existe un.

::: exemple Trouver un rang pour uₙ = (4n + 3)/(n + 1), n ≥ 0

1. uₙ = 4 − 1/(n + 1), donc |uₙ − 4| = 1/(n + 1).
2. On veut 1/(n + 1) < 0,01, c'est-à-dire n + 1 > 100.
3. n > 99 : on peut prendre N = 100. Au rang 99, l'écart vaut exactement 0,01 : l'inégalité stricte n'est pas vérifiée.

:::

::: propriete Trois résultats admis ou immédiats

- La limite d'une suite convergente est **unique**.
- (uₙ) converge vers L si et seulement si la suite (|uₙ − L|) converge vers 0.
- Si (uₙ) converge vers un réel L **non nul**, il existe un entier p tel que uₙ ≠ 0 pour tout n ≥ p.

:::

::: piege
**Erreur : « les termes restent bornés, donc la suite converge ».** La suite (−1)ⁿ reste entre −1 et 1. Pourtant elle vaut 1 et −1 tour à tour : aucun réel L n'est approché à 0,5 près à partir d'un certain rang. Elle est bornée et divergente.
:::

::: verifie À toi : un rang
uₙ = 2 + 5/n², n ≥ 1. À partir de quel rang a-t-on |uₙ − 2| < 0,2 ?

---

|uₙ − 2| = 5/n². Il faut 5/n² < 0,2, soit n² > 25 : à partir du rang 6.
:::

::: retenir
Converger vers L : pour tout ε > 0, à partir d'un certain rang N, tous les termes vérifient |uₙ − L| < ε.
:::

## 🧲 Reconnaître une limite

Revenir à ε et N pour chaque suite serait long.
Peut-on réutiliser les limites de fonctions, ou une majoration simple ?

::: propriete Deux théorèmes

- Si uₙ = f(n) et si lim f(x) = L quand x tend vers +∞ (L réel), alors lim uₙ = L.
- S'il existe un entier N tel que |uₙ| ≤ vₙ pour tout n ≥ N, et si lim vₙ = 0, alors lim uₙ = 0.

:::

En appliquant le second à uₙ − L : si |uₙ − L| ≤ vₙ à partir d'un certain rang et vₙ tend vers 0, alors uₙ tend vers L. Les suites 1/n, 1/n² et 1/√n tendent vers 0.

::: exemple Avec une fonction : uₙ = (5n² − n)/(2n² + 7)

1. uₙ = f(n) avec f(x) = (5x² − x)/(2x² + 7).
2. En +∞, une fonction rationnelle a la limite du quotient de ses termes dominants : 5x²/(2x²) = 5/2.
3. Donc lim uₙ = 5/2.

:::

::: exemple Avec une majoration : uₙ = 4 + sin(n)/n², n ≥ 1

1. |uₙ − 4| = |sin n|/n², et |sin n| ≤ 1.
2. Donc |uₙ − 4| ≤ 1/n².
3. Comme 1/n² tend vers 0, la suite (uₙ) converge vers 4.

:::

::: piege
**Erreur : « f n'a pas de limite, donc la suite non plus ».** Soit f(x) = cos(2πx) : elle oscille sans limite en +∞. Pourtant f(n) = cos(2πn) = 1 pour tout entier n : la suite est constante. Le premier théorème ne se lit que dans un sens.
:::

::: verifie À toi : majorer l'écart
uₙ = 2 − cos(3n)/(n + 5), n ≥ 0. Quelle est sa limite ?

---

|uₙ − 2| ≤ 1/(n + 5), qui tend vers 0 : lim uₙ = 2.
:::

::: retenir
uₙ = f(n) suit la limite finie de f en +∞ ; si |uₙ − L| ≤ vₙ et vₙ tend vers 0, alors uₙ tend vers L.
:::

## ➗ Opérations sur les limites finies

On sait que aₙ = 1 + 3/n tend vers 1 et que bₙ = 2 − 1/n² tend vers 2.
Que deviennent 4aₙ − 3bₙ, aₙbₙ ou 1/bₙ ?

::: propriete Théorèmes (admis)
Soit (uₙ) et (vₙ) convergentes, de limites L et L′, et a, b deux réels.

- (a uₙ + b vₙ) converge vers aL + bL′.
- (uₙ vₙ) converge vers LL′.
- Si L ≠ 0, (1/uₙ) converge vers 1/L.

:::

::: exemple Trois calculs avec aₙ et bₙ

1. lim (4aₙ − 3bₙ) = 4 × 1 − 3 × 2 = −2.
2. lim (aₙbₙ) = 1 × 2 = 2.
3. La limite de (bₙ) est 2 ≠ 0, donc lim (1/bₙ) = 1/2.
4. Un quotient est un produit par l'inverse : lim (aₙ/bₙ) = 1/2.

:::

::: piege
**Erreur : lire le théorème à l'envers.** Soit uₙ = n et vₙ = 5 − n. Leur somme vaut 5, donc elle converge. Pourtant ni (uₙ) ni (vₙ) ne converge. Une somme convergente ne dit rien, à elle seule, sur chacun des termes.
:::

::: verifie À toi : un quotient
Quelle est la limite de (6 − 1/n)/(2 + 3/n²), n ≥ 1 ?

---

Le numérateur tend vers 6, le dénominateur vers 2, non nul : la limite est 6 × 1/2 = 3.
:::

::: retenir
Suites convergentes : la somme, le produit et, si la limite est non nulle, l'inverse ont les limites attendues.
:::

## 🚀 Limite infinie

La suite uₙ = n² + 3 vaut 3, 4, 7, 12, puis dépasse le million.
Comment dire qu'elle finit par dépasser n'importe quel nombre ?

::: definition
La suite (uₙ) **tend vers +∞** si, pour tout réel A > 0, il existe un entier naturel N tel que : si n ≥ N, alors uₙ > A. Elle **tend vers −∞** si, pour tout réel A < 0, il existe N tel que : si n ≥ N, alors uₙ < A. Une telle suite est divergente.
:::

::: exemple Dépasser 10 000

1. On cherche à partir de quel rang n² + 3 > 10 000, soit n² > 9997.
2. 99² = 9801 et 100² = 10 000 : à partir de N = 100, tous les termes dépassent 10 000.
3. Le même raisonnement vaut pour tout A : la suite tend vers +∞.

:::

Comme pour les limites finies, si uₙ = f(n) et si f tend vers +∞ (ou −∞) en +∞, alors la suite aussi. On a aussi un théorème de comparaison.

::: propriete Comparaison
Soit N un entier.

- Si vₙ ≤ uₙ pour tout n ≥ N et si lim vₙ = +∞, alors lim uₙ = +∞.
- Si uₙ ≤ vₙ pour tout n ≥ N et si lim vₙ = −∞, alors lim uₙ = −∞.

:::

::: exemple uₙ = 3n − 5 cos n

1. cos n ≤ 1, donc uₙ ≥ 3n − 5.
2. 3n − 5 tend vers +∞.
3. Par comparaison, lim uₙ = +∞, sans calculer un seul cosinus.

:::

::: piege
**Erreur : « elle tend vers +∞, donc elle est croissante ».** La suite uₙ = n + 3 × (−1)ⁿ vaut 3, −2, 5, 0, 7 : elle monte et descend. Pourtant uₙ ≥ n − 3, donc elle tend vers +∞.
:::

::: verifie À toi : comparer
uₙ = 4 × (−1)ⁿ − n². Quelle est sa limite ?

---

uₙ ≤ 4 − n², et 4 − n² tend vers −∞ : lim uₙ = −∞.
:::

::: retenir
Minorée par une suite qui tend vers +∞ : tend vers +∞ ; majorée par une suite qui tend vers −∞ : tend vers −∞.
:::

## ♾️ Calculer avec l'infini

La suite uₙ = n² − 6n est une différence de deux termes qui tendent vers +∞.
Qui l'emporte ?

::: propriete Somme et produit (admis)

| lim uₙ | lim vₙ | lim (uₙ + vₙ) | lim (uₙvₙ) |
|---|---|---|---|
| +∞ | réel L′ ≠ 0 | +∞ | ∞, avec la règle des signes |
| +∞ | +∞ | +∞ | +∞ |
| −∞ | −∞ | −∞ | +∞ |
| +∞ | −∞ | pas de règle | −∞ |

Si L′ = 0, la somme tend encore vers +∞, mais le produit n'a pas de règle.
:::

::: propriete Inverse
Si uₙ > 0 pour tout n ≥ p : lim uₙ = +∞ si et seulement si lim 1/uₙ = 0.
Si uₙ < 0 pour tout n ≥ p : lim uₙ = −∞ si et seulement si lim 1/uₙ = 0.
:::

Devant une **forme indéterminée** (aucune règle), on transforme : terme dominant en facteur, ou expression conjuguée avec des racines.

::: exemple Trois transformations

1. n² − 6n = n(n − 6) : deux facteurs tendent vers +∞, donc le produit aussi.
2. wₙ = 1/(5 − 2n) : 5 − 2n est négatif dès n = 3 et tend vers −∞, donc wₙ tend vers 0.
3. √(n² + 1) − n = 1/(√(n² + 1) + n), après multiplication et division par √(n² + 1) + n. Le dénominateur tend vers +∞ : la limite est 0.

:::

::: piege
**Erreur : écrire « ∞ − ∞ = 0 ».** La différence (n + 7) − n vaut 7 pour tout n, alors que n² − n tend vers +∞. Les deux sont du type ∞ − ∞ et n'ont pas la même limite.
:::

::: verifie À toi : mettre en facteur
Quelle est la limite de √n − n ?

---

√n − n = √n (1 − √n). Le premier facteur tend vers +∞, le second vers −∞ : le produit tend vers −∞.
:::

::: retenir
Appliquer les règles quand elles existent ; devant ∞ − ∞ ou 0 × ∞, transformer l'écriture d'abord.
:::

## 📐 La limite de qⁿ

On multiplie 1 par 1,25, encore et encore ; puis on recommence avec 0,7.
Les deux suites de puissances vont-elles au même endroit ?

::: figure Les points rouges (q = 1,25) montent ; les points verts (q = 0,7) se tassent vers 0
<svg viewBox="0 0 340 226">
<title>Les points (n ; qⁿ) pour n de 0 à 7 : q = 1,25 en rouge, q = 0,7 en vert</title>
<line x1="36.0" y1="202.0" x2="36.0" y2="8.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="36.0" y1="202.0" x2="328.0" y2="202.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="330.0,202.0 322.0,198.0 322.0,206.0" fill="#0f172a"/>
<polygon points="36.0,6.0 32.0,14.0 40.0,14.0" fill="#0f172a"/>
<text x="326.0" y="194.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="46.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">qⁿ</text>
<text x="27.0" y="216.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="74.0" y1="199.0" x2="74.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="74.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="112.0" y1="199.0" x2="112.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="112.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="150.0" y1="199.0" x2="150.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="150.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="188.0" y1="199.0" x2="188.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="188.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="226.0" y1="199.0" x2="226.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="226.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="264.0" y1="199.0" x2="264.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="264.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="302.0" y1="199.0" x2="302.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="302.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text>
<line x1="33.0" y1="166.0" x2="39.0" y2="166.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="170.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="33.0" y1="130.0" x2="39.0" y2="130.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="134.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="33.0" y1="94.0" x2="39.0" y2="94.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="98.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="33.0" y1="58.0" x2="39.0" y2="58.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="62.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="33.0" y1="22.0" x2="39.0" y2="22.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="29.0" y="26.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<circle cx="36.0" cy="166.0" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="74.0" cy="157.0" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="112.0" cy="145.8" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="150.0" cy="131.7" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="188.0" cy="114.1" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="226.0" cy="92.1" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="264.0" cy="64.7" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="302.0" cy="30.3" r="4.8" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/>
<circle cx="36.0" cy="166.0" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="74.0" cy="176.8" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="112.0" cy="184.4" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="150.0" cy="189.7" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="188.0" cy="193.4" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="226.0" cy="195.9" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="264.0" cy="197.8" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<circle cx="302.0" cy="199.0" r="3.2" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.5"/>
<text x="206.0" y="62.0" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q = 1,25</text>
<text x="232.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q = 0,7</text>
</svg>
:::

Pour a > 0, on a (1 + a)ⁿ ≥ 1 + na. Avec 1,25 = 1 + 0,25, cela donne 1,25ⁿ ≥ 1 + 0,25n, qui tend vers +∞.

::: propriete Théorème

- Si q > 1 : lim qⁿ = +∞.
- Si |q| < 1, c'est-à-dire −1 < q < 1 : lim qⁿ = 0.
- Si q = 1 : la suite est constante, de limite 1.
- Si q ≤ −1 : la suite (qⁿ) est divergente.

:::

::: exemple Deux puissances : uₙ = (2 × 4ⁿ + 1)/(4ⁿ − 3ⁿ), n ≥ 1

1. On divise haut et bas par 4ⁿ, la plus grande puissance.
2. uₙ = (2 + (1/4)ⁿ)/(1 − (3/4)ⁿ).
3. (1/4)ⁿ et (3/4)ⁿ tendent vers 0, donc lim uₙ = 2.

:::

Si uₙ > 0 et uₙ₊₁/uₙ ≤ k pour tout n ≥ p, avec 0 < k < 1, alors uₙ ≤ uₚ × kⁿ⁻ᵖ : la suite tend vers 0.

::: exemple uₙ = n²/5ⁿ, n ≥ 1

1. uₙ₊₁/uₙ = (1 + 1/n)²/5.
2. Comme 1 + 1/n ≤ 2, ce quotient est au plus égal à 4/5.
3. Donc 0 < uₙ ≤ (1/5) × (4/5)ⁿ⁻¹, et lim uₙ = 0.

:::

::: piege
**Erreur : juger q sur son signe ou à l'œil.** (−0,2)ⁿ change de signe et tend pourtant vers 0, car |q| < 1. Au contraire (1,001)ⁿ paraît immobile au début, mais tend vers +∞, car q > 1.
:::

::: verifie À toi : trois raisons
Limite de (√5/2)ⁿ, de (−4/7)ⁿ et de (−3/2)ⁿ ?

---

√5/2 ≈ 1,12 > 1 : +∞. |−4/7| < 1 : 0. −3/2 ≤ −1 : pas de limite.
:::

::: retenir
Comparer q à 1 et à −1 : +∞ si q > 1, 0 si −1 < q < 1, 1 si q = 1, divergence si q ≤ −1.
:::

## 💊 La limite de uₙ₊₁ = a uₙ + b

Un patient a 80 mg d'un produit dans le sang. Chaque jour, il en élimine 60 %, puis reçoit 30 mg.
Vers quelle quantité va-t-on ?

On a u₀ = 80 et uₙ₊₁ = 0,4uₙ + 30. On cherche le réel α qui vérifie α = aα + b, puis on étudie vₙ = uₙ − α.

::: exemple La dose

1. α = 0,4α + 30 donne α = 50.
2. vₙ₊₁ = 0,4uₙ + 30 − 50 = 0,4(uₙ − 50) = 0,4vₙ, avec v₀ = 30.
3. vₙ = 30 × 0,4ⁿ, donc uₙ = 50 + 30 × 0,4ⁿ.
4. |0,4| < 1, donc lim uₙ = 50 : la quantité se rapproche de 50 mg.

:::

::: figure Les points descendent vers la droite y = 50
<svg viewBox="0 0 340 226">
<title>Les points (n ; uₙ), avec uₙ = 50 + 30 × 0,4ⁿ, et la droite y = 50</title>
<line x1="40.0" y1="202.0" x2="40.0" y2="8.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="40.0" y1="202.0" x2="328.0" y2="202.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="330.0,202.0 322.0,198.0 322.0,206.0" fill="#0f172a"/>
<polygon points="40.0,6.0 36.0,14.0 44.0,14.0" fill="#0f172a"/>
<text x="326.0" y="194.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="50.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ (mg)</text>
<text x="31.0" y="216.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="82.0" y1="199.0" x2="82.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="82.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="124.0" y1="199.0" x2="124.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="124.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="166.0" y1="199.0" x2="166.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="166.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="208.0" y1="199.0" x2="208.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="208.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="250.0" y1="199.0" x2="250.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="250.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="292.0" y1="199.0" x2="292.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="292.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="37.0" y1="97.0" x2="43.0" y2="97.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="101.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text>
<line x1="37.0" y1="34.0" x2="43.0" y2="34.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="38.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text>
<line x1="40.0" y1="97.0" x2="310.0" y2="97.0" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="40.0" cy="34.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="82.0" cy="71.8" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="124.0" cy="86.9" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="166.0" cy="93.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="208.0" cy="95.4" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="250.0" cy="96.4" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="292.0" cy="96.7" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.5"/>
<text x="292.0" y="117.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 50</text>
</svg>
:::

::: propriete Cas général, a ≠ 1
Avec uₙ₊₁ = a uₙ + b et α = b/(1 − a), la suite vₙ = uₙ − α est géométrique de raison a, donc uₙ = α + v₀aⁿ (rangs comptés à partir de 0). Si |a| < 1, alors lim uₙ = α.
:::

::: piege
**Erreur : « la limite est α ».** Pour u₀ = 4 et uₙ₊₁ = 2uₙ − 3, on a α = 3 et v₀ = 1, donc uₙ = 3 + 2ⁿ : la suite tend vers +∞. Le réel α n'est la limite que dans certains cas : il faut regarder a. Cas limite : si u₀ = α, la suite est constante, égale à α, quel que soit a.
:::

::: verifie À toi : une limite
u₀ = 1 et uₙ₊₁ = uₙ/4 + 6. Quelle est la limite ?

---

α = α/4 + 6 donne α = 8. uₙ = 8 − 7 × (1/4)ⁿ, et |1/4| < 1 : la limite est 8.
:::

::: retenir
Chercher α = aα + b, montrer que uₙ − α est géométrique, revenir à uₙ, puis lire la limite de aⁿ.
:::

## 🌀 Sommes géométriques et figures sans fin

On trace des demi-cercles bout à bout : rayon 6, puis 4, puis 8/3, chaque fois les deux tiers du précédent.
La spirale a-t-elle une longueur infinie ?

::: figure Les demi-cercles rétrécissent et s'enroulent autour d'un point
<svg viewBox="0 0 340 260">
<title>Une spirale de demi-cercles : rayons 6, puis 4, puis 8/3, chaque rayon valant les deux tiers du précédent</title>
<line x1="20.0" y1="150.0" x2="320.0" y2="150.0" stroke="#64748b" stroke-width="1"/>
<path d="M 34.0 150 A 132.0 132.0 0 0 1 298.0 150 A 88.0 88.0 0 0 1 122.0 150 A 58.7 58.7 0 0 1 239.3 150 A 39.1 39.1 0 0 1 161.1 150 A 26.1 26.1 0 0 1 213.3 150 A 17.4 17.4 0 0 1 178.5 150 A 11.6 11.6 0 0 1 201.7 150" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="34.0" cy="150.0" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/>
<text x="166.0" y="36.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rayon 6</text>
<text x="210.0" y="228.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rayon 4</text>
<text x="32.0" y="168.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">départ</text>
</svg>
:::

::: propriete Limite d'une somme géométrique
Si |q| < 1, la somme des n premiers termes, premier × (1 − qⁿ)/(1 − q), tend vers premier/(1 − q) quand n tend vers +∞.
:::

::: exemple La spirale

1. Le demi-cercle de rayon R a pour longueur πR : les longueurs forment une suite géométrique, de premier terme 6π et de raison 2/3.
2. Après n demi-cercles : 6π × (1 − (2/3)ⁿ)/(1 − 2/3).
3. (2/3)ⁿ tend vers 0 : la longueur tend vers 6π × 3 = 18π, un nombre fini.

:::

::: exemple L'écriture 0,272727…

1. aₙ = 0,2727…27 avec n blocs « 27 » : somme de n termes, de premier terme 27/100 et de raison 1/100.
2. lim aₙ = (27/100)/(1 − 1/100) = 27/99.
3. Donc 0,272727… = 3/11.

:::

::: piege
**Erreur : appliquer premier/(1 − q) sans regarder q.** Avec 1 + 2 + 4 + 8 + …, la formule donnerait −1, alors que les sommes dépassent tout nombre. Ici q = 2 : la somme tend vers +∞.
:::

::: verifie À toi : une pile de cubes
On empile des cubes. Le premier a 20 cm d'arête, et chaque cube a les 4/5 de l'arête du précédent. Vers quelle hauteur tend la pile ?

---

Premier terme 20, raison 4/5, et |4/5| < 1 : la hauteur tend vers 20/(1 − 4/5) = 100 cm.
:::

::: retenir
Une somme géométrique de raison q, avec |q| < 1, tend vers le premier terme divisé par 1 − q.
:::

> 🏆 Tu sais maintenant dire où va une suite, et le prouver. Le tome 1 est bouclé : le prochain chapitre t'emmène dans la géométrie du produit scalaire.
