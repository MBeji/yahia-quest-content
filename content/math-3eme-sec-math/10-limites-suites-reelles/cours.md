# 🔭 Limites de suites réelles

> 💡 « Aller toujours plus loin dans la liste, et regarder vers quoi les termes se dirigent. »

Population, prix d'un produit, flocon découpé à l'infini : on veut savoir ce que devient une suite quand n grandit. Ce chapitre donne un sens précis à cette question et les outils pour y répondre.

**Rappels de 2ᵉ année.** Suite arithmétique de raison r : uₙ = u₀ + nr, et 1 + 2 + … + n = n(n + 1)/2. Suite géométrique de raison q : uₙ = u₀ × qⁿ, et pour q ≠ 1, 1 + q + … + qⁿ = (1 − qⁿ⁺¹)/(1 − q).

## 🎯 Suite convergente

Les termes uₙ = 2 + (−1)ⁿ × 3/n sautent de part et d'autre de 2, de moins en moins loin.
Peut-on les enfermer aussi près de 2 qu'on le veut ?

::: definition
**Convergence** — Soit (uₙ) définie pour tout entier n ≥ p. (uₙ) **converge** vers un réel L si, pour tout ε > 0, il existe un entier naturel N tel que si n ≥ N alors |uₙ − L| < ε. On écrit lim uₙ = L. Une suite qui ne converge pas est dite **divergente**.
:::

::: propriete
**Trois résultats** — La limite d'une suite convergente est unique (admis). (uₙ) converge vers L si, et seulement si, (|uₙ − L|) converge vers 0. Si (uₙ) converge vers un réel non nul, alors uₙ ≠ 0 à partir d'un certain rang (admis).
:::

::: figure À partir du rang 7, tous les points restent dans la bande jaune entre 1,5 et 2,5
<svg viewBox="0 0 340 195"><title>Points de la suite 2 + (−1)ⁿ × 3/n et bande entre 1,5 et 2,5</title><rect x="30" y="65" width="300" height="30" fill="#fde68a"/><line x1="20" y1="140" x2="332" y2="140" stroke="#0f172a" stroke-width="1.4"/><line x1="30" y1="185" x2="30" y2="10" stroke="#0f172a" stroke-width="1.4"/><line x1="30" y1="80" x2="330" y2="80" stroke="#b45309" stroke-width="1.4" stroke-dasharray="6 4"/><circle cx="50" cy="170" r="3.6" fill="#0f6e56"/><circle cx="70" cy="35" r="3.6" fill="#0f6e56"/><circle cx="90" cy="110" r="3.6" fill="#0f6e56"/><circle cx="110" cy="57.5" r="3.6" fill="#0f6e56"/><circle cx="130" cy="98" r="3.6" fill="#0f6e56"/><circle cx="150" cy="65" r="3.6" fill="#0f6e56"/><circle cx="170" cy="92.9" r="3.6" fill="#0f6e56"/><circle cx="190" cy="68.8" r="3.6" fill="#0f6e56"/><circle cx="210" cy="90" r="3.6" fill="#0f6e56"/><circle cx="230" cy="71" r="3.6" fill="#0f6e56"/><circle cx="250" cy="88.2" r="3.6" fill="#0f6e56"/><circle cx="270" cy="72.5" r="3.6" fill="#0f6e56"/><circle cx="290" cy="86.9" r="3.6" fill="#0f6e56"/><circle cx="310" cy="73.6" r="3.6" fill="#0f6e56"/><text x="50" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">1</text><text x="170" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">7</text><text x="310" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">14</text><text x="24" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="24" y="69" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">2,5</text><text x="24" y="99" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">1,5</text></svg>
:::

::: exemple Trouver un rang N

uₙ = 2 + (−1)ⁿ × 3/n pour n ≥ 1. Ici |uₙ − 2| = 3/n.

1. Pour ε = 0,5 : 3/n < 0,5 équivaut à n > 6. On prend N = 7.
2. Pour ε = 0,01 : 3/n < 0,01 équivaut à n > 300. On prend N = 301.
3. Le même calcul marche pour tout ε > 0 : la suite converge vers 2.

:::

> ⚠️ Piège classique : croire qu'une suite bornée converge. La suite ((−1)ⁿ) reste entre −1 et 1, mais elle n'a pas de limite.

::: retenir
Converger vers L : dès un certain rang, tous les termes sont à moins de ε de L, quel que soit ε > 0.
:::

::: verifie À toi : trouver le seuil
uₙ = 5 + 1/n² pour n ≥ 1. À partir de quel rang a-t-on |uₙ − 5| < 0,0001 ?

---

1/n² < 0,0001 équivaut à n² > 10 000, donc n > 100 : à partir du rang 101.
:::

## 🔗 Suites de la forme uₙ = f(n)

Tu sais déjà calculer des limites de fonctions en +∞. Une suite uₙ = f(n) lit la fonction seulement aux entiers.
Ces limites peuvent-elles resservir ?

::: propriete
**Limite de f(n)** — Soit f définie sur [0, +∞[ et uₙ = f(n). Si la limite de f en +∞ est égale à un réel a, alors lim uₙ = a. De même, si f tend vers +∞ (ou −∞) en +∞, alors (uₙ) tend vers +∞ (ou −∞). Le résultat reste vrai si f est définie seulement sur ]0, +∞[ ou sur un intervalle [p, +∞[.
:::

::: exemple Une fraction rationnelle

uₙ = (4n − 1)/(2n + 3) pour n ≥ 0.

1. On pose f(x) = (4x − 1)/(2x + 3) sur [0, +∞[, et uₙ = f(n).
2. En +∞, f a la limite du quotient des termes de plus haut degré : 4x/2x = 2.
3. Donc lim uₙ = 2.

:::

> ⚠️ Piège classique : lire la propriété à l'envers. La suite sin(nπ) est nulle, donc converge vers 0, alors que x ↦ sin(πx) n'a pas de limite en +∞.

::: retenir
Limite de f en +∞ connue : la suite f(n) a la même limite.
:::

::: verifie À toi : avec une racine
Calcule la limite de la suite wₙ = √(9 + 1/(n + 1)).

---

1/(x + 1) tend vers 0, donc √(9 + 1/(x + 1)) tend vers √9 = 3. Ainsi lim wₙ = 3.
:::

## 🪤 Majorer l'écart

cos n n'a pas de limite, mais il reste entre −1 et 1.
Que devient cos n divisé par un nombre de plus en plus grand ?

::: propriete
**Majoration** — S'il existe un entier N tel que |uₙ| ≤ vₙ pour tout n ≥ N, et si lim vₙ = 0, alors lim uₙ = 0. Avec la conséquence précédente : si |uₙ − L| ≤ vₙ à partir d'un rang et lim vₙ = 0, alors lim uₙ = L.
:::

::: exemple Un numérateur borné

uₙ = cos n/(n² + 1).

1. Pour tout n, |cos n| ≤ 1, donc |uₙ| ≤ 1/(n² + 1).
2. 1/(n² + 1) tend vers 0.
3. Donc lim uₙ = 0.

:::

> ⚠️ Piège classique : écrire seulement uₙ ≤ vₙ avec vₙ → 0. La suite −n est majorée par 1/(n + 1) et ne tend pas vers 0 : c'est |uₙ| qu'il faut majorer.

::: retenir
Écart à L majoré par une suite qui tend vers 0 : la limite est L.
:::

::: verifie À toi : un sinus
Quelle est la limite de tₙ = sin(3n)/√n, n ≥ 1 ?

---

|tₙ| ≤ 1/√n et 1/√n tend vers 0, donc lim tₙ = 0.
:::

## ➕ Opérations sur les limites finies

Une suite compliquée est souvent faite de morceaux simples.
Peut-on calculer la limite morceau par morceau ?

::: propriete
**Somme, produit, inverse (admis)** — Soit (uₙ) et (vₙ) convergentes vers L et L′, et a, b deux réels. Alors (a uₙ + b vₙ) converge vers aL + bL′ et (uₙ vₙ) converge vers LL′. Si de plus L ≠ 0, (1/uₙ) converge vers 1/L.
:::

::: exemple Morceau par morceau

zₙ = (3 − 1/n)/(2 + 1/√n) pour n ≥ 1.

1. Le numérateur tend vers 3.
2. Le dénominateur tend vers 2, qui est non nul : son inverse tend vers 1/2.
3. Le produit donne lim zₙ = 3 × 1/2 = 1,5.

:::

> ⚠️ Piège classique : croire qu'une suite strictement positive a une limite non nulle. 1/n > 0 pour tout n ≥ 1, et pourtant lim 1/n = 0.

::: retenir
Limites finies : on ajoute, on multiplie, on inverse (limite non nulle).
:::

::: verifie À toi : deux opérations
(aₙ) converge vers 4 et (bₙ) converge vers −1. Calcule la limite de 2aₙ + aₙ bₙ².

---

2 × 4 + 4 × (−1)² = 8 + 4 = 12.
:::

## 🚀 Limite infinie

Une ville produit 10⁴(n² + 15n + 70) tonnes de déchets l'année n.
La quantité dépassera-t-elle n'importe quel plafond ?

::: definition
**Tendre vers l'infini** — (uₙ) tend vers **+∞** si, pour tout A > 0, il existe un entier N tel que si n ≥ N alors uₙ > A. Elle tend vers **−∞** si, pour tout A < 0, il existe un entier N tel que si n ≥ N alors uₙ < A.
:::

::: propriete
**Comparaison** — Si vₙ ≤ uₙ à partir d'un rang et lim vₙ = +∞, alors lim uₙ = +∞. Si uₙ ≤ vₙ à partir d'un rang et lim vₙ = −∞, alors lim uₙ = −∞.
:::

::: propriete
**Inverse** — Si uₙ > 0 pour tout n ≥ p : lim uₙ = +∞ si, et seulement si, lim 1/uₙ = 0. Si uₙ < 0 pour tout n ≥ p : lim uₙ = −∞ si, et seulement si, lim 1/uₙ = 0.
:::

::: exemple Minorer puis inverser

uₙ = n − 2 sin n, puis tₙ = 1/uₙ pour n ≥ 3.

1. sin n ≤ 1, donc uₙ ≥ n − 2.
2. n − 2 tend vers +∞ : par comparaison, lim uₙ = +∞.
3. Pour n ≥ 3, uₙ > 0 : donc lim tₙ = 0.

:::

> ⚠️ Piège classique : comparer dans le mauvais sens. Pour obtenir +∞, il faut une suite plus **petite** que uₙ qui tend vers +∞.

::: retenir
+∞ se prouve par une minoration, −∞ par une majoration. L'inverse échange infini et 0, quand le signe est fixe.
:::

::: verifie À toi : vers le bas
Quelle est la limite de uₙ = cos n − n² ?

---

uₙ ≤ 1 − n², et 1 − n² tend vers −∞. Donc lim uₙ = −∞.
:::

## 🧮 Somme et produit avec l'infini

n² tend vers +∞ et −5n vers −∞.
Que fait leur somme ?

::: propriete
**Règles admises** — La dernière ligne est celle où la somme ne se lit pas dans le tableau.

| lim uₙ | lim vₙ | lim (uₙ + vₙ) | lim (uₙ vₙ) |
| --- | --- | --- | --- |
| L | L′ | L + L′ | LL′ |
| +∞ | L′ ≠ 0 | +∞ | ∞, règle des signes |
| +∞ | +∞ | +∞ | +∞ |
| −∞ | −∞ | −∞ | +∞ |
| +∞ | −∞ | (pas de règle) | −∞ |

Pour la somme, L′ = 0 convient aussi : si vₙ tend vers 0, uₙ + vₙ a la même limite infinie que uₙ. Avec −∞ à la place de +∞ dans la deuxième ligne, la somme tend vers −∞ et le produit suit la règle des signes.

:::

Quand le tableau ne conclut pas, on transforme l'expression, souvent en mettant en facteur le terme dominant.

::: exemple Factoriser

uₙ = n² − 5n pour n ≥ 1.

1. uₙ = n²(1 − 5/n).
2. n² tend vers +∞ et 1 − 5/n tend vers 1, non nul et positif.
3. Donc lim uₙ = +∞.

:::

> ⚠️ Piège classique : écrire « +∞ plus −∞ égale 0 ». De même, un produit « 0 fois ∞ » n'est donné par aucune ligne : on transforme.

::: retenir
Somme de deux infinis contraires, ou produit d'une limite nulle par une limite infinie : on transforme d'abord.
:::

::: verifie À toi : la règle des signes
Calcule la limite de (−2 + 1/n)(n + 4).

---

−2 + 1/n tend vers −2 et n + 4 vers +∞ : le produit tend vers −∞.
:::

## 📈 Limite de qⁿ

On plie une feuille : l'épaisseur est multipliée par 2 à chaque fois. Un médicament perd 30 % par heure.
Que devient qⁿ selon le nombre q ?

::: propriete
**Suite géométrique uₙ = qⁿ** — Si q > 1, lim qⁿ = +∞. Si |q| < 1, lim qⁿ = 0. Si q ≤ −1, la suite (qⁿ) est divergente, et elle n'a pas de limite. Si q = 1, la suite est constante égale à 1.
:::

Pour q > 1, on écrit q = 1 + a avec a > 0. L'inégalité (1 + a)ⁿ ≥ 1 + na et la comparaison donnent +∞.

::: figure Les carrés de 1,3ⁿ montent de plus en plus vite ; les ronds de 0,7ⁿ descendent vers 0
<svg viewBox="0 0 340 195"><title>Points des suites 1,3 puissance n et 0,7 puissance n pour n de 0 à 8</title><line x1="28" y1="170" x2="330" y2="170" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="174" x2="40" y2="12" stroke="#0f172a" stroke-width="1.4"/><rect x="36.5" y="148.5" width="7" height="7" fill="#b45309"/><circle cx="40" cy="152" r="3.6" fill="#0f6e56"/><rect x="70.5" y="143.1" width="7" height="7" fill="#b45309"/><circle cx="74" cy="157.4" r="3.6" fill="#0f6e56"/><rect x="104.5" y="136.1" width="7" height="7" fill="#b45309"/><circle cx="108" cy="161.2" r="3.6" fill="#0f6e56"/><rect x="138.5" y="127" width="7" height="7" fill="#b45309"/><circle cx="142" cy="163.8" r="3.6" fill="#0f6e56"/><rect x="172.5" y="115.1" width="7" height="7" fill="#b45309"/><circle cx="176" cy="165.7" r="3.6" fill="#0f6e56"/><rect x="206.5" y="99.7" width="7" height="7" fill="#b45309"/><circle cx="210" cy="167" r="3.6" fill="#0f6e56"/><rect x="240.5" y="79.6" width="7" height="7" fill="#b45309"/><circle cx="244" cy="167.9" r="3.6" fill="#0f6e56"/><rect x="274.5" y="53.6" width="7" height="7" fill="#b45309"/><circle cx="278" cy="168.5" r="3.6" fill="#0f6e56"/><rect x="308.5" y="19.7" width="7" height="7" fill="#b45309"/><circle cx="312" cy="169" r="3.6" fill="#0f6e56"/><text x="40" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="176" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">4</text><text x="312" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">8</text><line x1="37" y1="26" x2="43" y2="26" stroke="#0f172a" stroke-width="1.4"/><text x="33" y="30" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">8</text><text x="270" y="40" text-anchor="end" font-size="12" font-weight="700" fill="#b45309">1,3ⁿ (carrés)</text><text x="300" y="148" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56">0,7ⁿ (ronds)</text></svg>
:::

::: exemple Trois lectures

1. 7 × (3/4)ⁿ : |3/4| < 1, donc la limite est 7 × 0 = 0.
2. −2 × 1,2ⁿ : 1,2ⁿ tend vers +∞ et −2 < 0, donc la limite est −∞.
3. (−5/4)ⁿ : q ≤ −1, la suite n'a pas de limite.

:::

> ⚠️ Piège classique : dire « raison négative, donc −∞ ». Il faut regarder |q| : (−0,9)ⁿ tend vers 0, et (−2)ⁿ change de signe sans avoir de limite.

::: retenir
q > 1 : +∞ ; −1 < q < 1 : 0 ; q = 1 : 1 ; q ≤ −1 : pas de limite.
:::

::: verifie À toi : avec π
Donne le comportement de (π/4)ⁿ puis de (−π/3)ⁿ.

---

π/4 < 1 : (π/4)ⁿ tend vers 0. π/3 > 1 donc −π/3 < −1 : (−π/3)ⁿ n'a pas de limite.
:::

## 🔁 Suites auxiliaires et sommes

Un stock est multiplié par un nombre a puis augmenté de b chaque mois. Que devient-il à long terme ?
Et si l'on additionne des termes sans fin ?

::: propriete
**Méthode pour uₙ₊₁ = a uₙ + b, a ≠ 1** — On résout α = aα + b, puis on pose vₙ = uₙ − α. La suite (vₙ) est géométrique de raison a : uₙ = α + v₀ aⁿ. Pour une somme géométrique, on utilise la formule des rappels avant de passer à la limite.
:::

::: exemple Étudier une suite récurrente

u₀ = 8 et uₙ₊₁ = −uₙ/3 + 4.

1. α = −α/3 + 4 donne α = 3.
2. vₙ = uₙ − 3 vérifie vₙ₊₁ = −vₙ/3, avec v₀ = 5.
3. uₙ = 3 + 5 × (−1/3)ⁿ. Comme |−1/3| < 1, lim uₙ = 3.

:::

> ⚠️ Piège classique : donner la limite de vₙ à la place de celle de uₙ. Il reste à ajouter α.

> ⚠️ Piège classique : croire qu'une somme de termes qui tendent vers 0 tend vers 0. 1 + 1/2 + … + (1/2)ⁿ tend vers 2.

::: retenir
Point α, suite vₙ = uₙ − α, puis retour à uₙ. Pour une somme : formule d'abord, limite ensuite.
:::

::: verifie À toi : une somme sans fin
Calcule la limite de Sₙ = 1 + 1/5 + (1/5)² + … + (1/5)ⁿ.

---

Sₙ = (1 − (1/5)ⁿ⁺¹)/(4/5), et (1/5)ⁿ⁺¹ tend vers 0. La limite est 5/4.
:::

Cette idée écrit aussi un nombre périodique : 0,777…7 (n chiffres) vaut 7(10⁻¹ + … + 10⁻ⁿ), et sa limite est 7/9.
