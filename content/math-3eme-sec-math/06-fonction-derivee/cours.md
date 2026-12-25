# 📈 Fonction dérivée

> 💡 « Un seul signe à surveiller, et toute la courbe se dévoile. »

Au chapitre précédent, tu calculais f′(a) en un réel a. Ici, a devient variable : on obtient une fonction. Son signe donne les variations, les extrema et la réponse à des problèmes concrets.

## 🚀 La fonction dérivée

Un mobile se déplace sur un axe. Sa position à l'instant t (en secondes) est x(t) = 2t² − 12t + 3, en mètres.
Peut-on obtenir sa vitesse à tous les instants d'un seul calcul ?

::: definition
**Fonction dérivée** — Soit f définie et dérivable sur un intervalle ouvert I. La **fonction dérivée** de f, notée f′, associe à tout réel x de I le nombre dérivé f′(x) de f en x.
:::

Soit f définie sur [a, b] et dérivable sur ]a, b[. Si f est dérivable à droite en a, on prend ce nombre pour f′(a) : f′ est alors définie sur [a, b[. De même à gauche en b.

Pour un mobile, la vitesse instantanée est la fonction v = x′.

::: exemple La vitesse du mobile à tout instant t > 0

1. Le taux est (x(t + h) − x(t))/h = 4t − 12 + 2h.
2. Quand h tend vers 0, il tend vers 4t − 12 : v(t) = 4t − 12.
3. La vitesse s'annule à t = 3 s. Le mobile est alors à la position x(3) = −15 m.

:::

> ⚠️ Piège classique : confondre f′(2), qui est un nombre, avec f′, qui est une fonction. On calcule f′(x), puis on remplace x.

::: retenir
f′ est la fonction x ↦ f′(x). La vitesse est la dérivée de la position.
:::

::: verifie À toi : avec le taux
Soit f(x) = x² + 3x sur ℝ. Retrouve f′(x) à partir du taux (f(x + h) − f(x))/h.

---

Le taux vaut 2x + 3 + h. Quand h tend vers 0, il tend vers 2x + 3 : f′(x) = 2x + 3.
:::

## ➕ Opérations sur les dérivées

Faut-il revenir au taux pour chaque nouvelle fonction ?
Non : des règles donnent la dérivée à partir de celles de f et de g.

::: propriete
**Somme, produit, puissance** — Soit f et g dérivables sur un intervalle I, α et β deux réels. Les fonctions f + g, fg et αf + βg sont dérivables sur I. Pour k entier, k ≥ 2, fᵏ l'est aussi.

| Fonction | Dérivée |
| --- | --- |
| f + g | f′ + g′ |
| fg | f′g + g′f |
| αf + βg | αf′ + βg′ |
| fᵏ | k·f′·fᵏ⁻¹ |

En particulier, toute fonction polynôme est dérivable sur ℝ.
:::

::: propriete
**Inverse et quotient** — Soit f et g dérivables sur un intervalle I, f ne s'annulant pas sur I, et k entier, k ≥ 1.

| Fonction | Dérivée |
| --- | --- |
| 1/f | −f′/f² |
| g/f | (g′f − gf′)/f² |
| 1/fᵏ | −k·f′/fᵏ⁺¹ |

:::

On peut recommencer : la dérivée de f′, quand elle existe, se note f″, puis vient f⁽³⁾, et ainsi de suite.

::: exemple Trois calculs sur ℝ

1. u(x) = (x² + 1)(x − 4) : u′(x) = 2x(x − 4) + 1 × (x² + 1) = 3x² − 8x + 1.
2. q(x) = (2x − 3)/(x² + 1) : q′(x) = (2(x² + 1) − (2x − 3)·2x)/(x² + 1)² = (−2x² + 6x + 2)/(x² + 1)².
3. r(x) = 1/(x² + 4)³ : r′(x) = −3 × 2x/(x² + 4)⁴ = −6x/(x² + 4)⁴.

:::

> ⚠️ Piège classique : dériver un produit ou un quotient terme à terme. La dérivée de fg n'est pas f′g′, celle de g/f n'est pas g′/f′.

::: retenir
Produit : f′g + g′f. Quotient g/f : (g′f − gf′)/f². Puissance : k·f′·fᵏ⁻¹.
:::

::: verifie À toi : une puissance
Calcule la dérivée de h(x) = (x² − 3)⁵ sur ℝ.

---

h′(x) = 5 × 2x × (x² − 3)⁴ = 10x(x² − 3)⁴.
:::

## √ La dérivée de √f

La fonction x ↦ √(x² − 2x + 5) n'est ni un produit ni un quotient.
Comment la dériver ?

::: propriete
**Racine carrée** (admis) — Soit f dérivable et **strictement positive** sur un intervalle I. Alors √f est dérivable sur I et (√f)′ = f′/(2√f).
:::

::: exemple Dériver m(x) = √(x² − 2x + 5) sur ℝ

1. u(x) = x² − 2x + 5 = (x − 1)² + 4 est strictement positif.
2. u′(x) = 2x − 2.
3. m′(x) = (2x − 2)/(2√u(x)) = (x − 1)/√(x² − 2x + 5).

:::

> ⚠️ Piège classique : écrire m′ = 1/(2√u) et oublier le facteur u′.

::: retenir
(√u)′ = u′/(2√u), là où u est strictement positive.
:::

::: verifie À toi : une racine affine
Dérive p(x) = √(7 − 2x) sur ]−∞, 7/2[.

---

p′(x) = −2/(2√(7 − 2x)) = −1/√(7 − 2x).
:::

## 🔁 La fonction x ↦ f(αx + β)

Tu connais f′, mais il te faut la dérivée de x ↦ f(2x − 1).
La formule de f n'est même pas nécessaire.

::: propriete
**Composée avec une fonction affine** (admis) — Soit f dérivable sur un intervalle I, α et β deux réels. La fonction g : x ↦ f(αx + β) est dérivable en tout réel x tel que αx + β appartient à I, et g′(x) = α·f′(αx + β).
:::

**Conséquence pour la parité.** Sur ]−r, r[, avec r > 0, dérive les deux membres de f(−x). Si f est paire, on obtient −f′(−x) = f′(x) : f′ est impaire. Si f est impaire, f′ est paire.

::: exemple Une fonction connue seulement par sa dérivée
f est dérivable sur ℝ avec f′(x) = 1/(1 + x²), et g(x) = f(2x − 1).

1. Ici α = 2 et β = −1.
2. g′(x) = 2 × f′(2x − 1).
3. Donc g′(x) = 2/(1 + (2x − 1)²).

:::

> ⚠️ Piège classique : oublier le facteur α, et écrire g′(x) = f′(αx + β).

::: retenir
La dérivée de f(αx + β) est α·f′(αx + β). Paire donne dérivée impaire, et inversement.
:::

::: verifie À toi : le bon ensemble
f est dérivable sur ]0, +∞[ et g(x) = f(6 − 2x). Sur quel intervalle le théorème donne-t-il g dérivable, et que vaut g′ ?

---

Il faut 6 − 2x > 0, soit x < 3. Sur ]−∞, 3[, g′(x) = −2·f′(6 − 2x).
:::

## ↗️ Signe de f′ et sens de variation

Là où une courbe monte, ses tangentes montent aussi.
Le signe de f′ suffit-il pour connaître le sens de variation ?

::: figure Là où la courbe de f′ est sous l'axe, f descend ; là où elle est au-dessus, f monte
<svg viewBox="0 0 308 220"><title>Courbe de la fonction f et, en pointillés, courbe de sa dérivée f′ qui coupe l’axe en 2</title><line x1="18" y1="18" x2="18" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="62" y1="18" x2="62" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="106" y1="18" x2="106" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="150" y1="18" x2="150" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="194" y1="18" x2="194" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="238" y1="18" x2="238" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="282" y1="18" x2="282" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="198" x2="282" y2="198" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="168" x2="282" y2="168" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="138" x2="282" y2="138" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="108" x2="282" y2="108" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="78" x2="282" y2="78" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="48" x2="282" y2="48" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="18" x2="282" y2="18" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="108" x2="282" y2="108" stroke="#0f172a" stroke-width="1.4"/><line x1="62" y1="198" x2="62" y2="18" stroke="#0f172a" stroke-width="1.4"/><polygon points="289,108 280,104 280,112" fill="#0f172a"/><polygon points="62,11 58,20 66,20" fill="#0f172a"/><polyline points="40,44.2 47.9,57.2 55.7,69.1 63.6,80.1 71.4,90.2 79.3,99.3 87.1,107.4 95,114.6 102.9,120.8 110.7,126 118.6,130.3 126.4,133.7 134.3,136.1 142.1,137.5 150,138 157.9,137.5 165.7,136.1 173.6,133.7 181.4,130.3 189.3,126 197.1,120.8 205,114.6 212.9,107.4 220.7,99.3 228.6,90.2 236.4,80.1 244.3,69.1 252.1,57.2 260,44.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="40,183 67.5,164.2 95,145.5 122.5,126.8 150,108 177.5,89.2 205,70.5 232.5,51.8 260,33" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><circle cx="150" cy="138" r="3.5" fill="#0f172a"/><text x="271" y="49.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">f</text><text x="271" y="25.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">f′</text><text x="106" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="150" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="194" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="238" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="56" y="172" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><text x="56" y="142" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="56" y="82" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="56" y="52" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="54" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: propriete
**Sens de variation** (admis) — Soit f une fonction dérivable sur un intervalle I.

- f est constante sur I si et seulement si f′(x) = 0 pour tout x de I.
- f est croissante sur I si et seulement si f′(x) ≥ 0 pour tout x de I.
- f est décroissante sur I si et seulement si f′(x) ≤ 0 pour tout x de I.

:::

::: exemple Les variations de f(x) = x³ + 3x² − 9x + 2 sur ℝ

1. f′(x) = 3x² + 6x − 9 = 3(x − 1)(x + 3).
2. Un trinôme de coefficient positif est négatif entre ses racines : f′(x) ≤ 0 sur [−3, 1].
3. f est croissante sur ]−∞, −3], décroissante sur [−3, 1], croissante sur [1, +∞[.

:::

> ⚠️ Piège classique : lire les variations de f dans le signe de f, ou dans le sens de variation de f′. Seul le signe de f′ compte.

::: retenir
f′ ≥ 0 : f croissante. f′ ≤ 0 : f décroissante. f′ = 0 sur tout l'intervalle : f constante.
:::

::: verifie À toi : une fonction déguisée
Soit k(x) = (2x + 4)/(x + 2) sur ]−2, +∞[. Calcule k′(x). Que peux-tu en déduire ?

---

k′(x) = (2(x + 2) − (2x + 4))/(x + 2)² = 0. Donc k est constante sur l'intervalle : k(x) = k(0) = 2.
:::

## ⛰️ Les extrema locaux

Une randonnée a plusieurs sommets. Chacun domine ses environs, pas forcément tout le massif.
Sur une courbe, comment repérer ces sommets et ces creux ?

::: definition
**Extremum local** — Soit f définie sur un intervalle I et a un réel de I. f admet un **maximum local** en a s'il existe un intervalle ouvert J contenant a, inclus dans I, tel que f(x) ≤ f(a) pour tout x de J. Elle admet un **minimum local** en a si l'on a f(x) ≥ f(a) sur un tel J. Dans les deux cas, on parle d'**extremum local**.
:::

::: figure En un extremum local d'une fonction dérivable, la tangente est horizontale
<svg viewBox="0 0 308 216"><title>Courbe avec un maximum local en 0 et un minimum local en 2, tangentes horizontales</title><line x1="18" y1="18" x2="18" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="62" y1="18" x2="62" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="106" y1="18" x2="106" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="150" y1="18" x2="150" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="194" y1="18" x2="194" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="238" y1="18" x2="238" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="282" y1="18" x2="282" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="194" x2="282" y2="194" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="150" x2="282" y2="150" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="106" x2="282" y2="106" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="62" x2="282" y2="62" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="18" x2="282" y2="18" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="150" x2="282" y2="150" stroke="#0f172a" stroke-width="1.4"/><line x1="106" y1="194" x2="106" y2="18" stroke="#0f172a" stroke-width="1.4"/><polygon points="289,150 280,146 280,154" fill="#0f172a"/><polygon points="106,11 102,20 110,20" fill="#0f172a"/><polyline points="62,150 66.4,131.5 70.8,115.5 75.2,101.9 79.6,90.5 84,81.2 88.4,74 92.8,68.5 97.2,64.8 101.6,62.7 106,62 110.4,62.6 114.8,64.5 119.2,67.3 123.6,71.2 128,75.8 132.4,81 136.8,86.8 141.2,93 145.6,99.4 150,106 154.4,112.6 158.8,119 163.2,125.2 167.6,131 172,136.2 176.4,140.8 180.8,144.7 185.2,147.5 189.6,149.4 194,150 198.4,149.3 202.8,147.2 207.2,143.5 211.6,138 216,130.8 220.4,121.5 224.8,110.1 229.2,96.5 233.6,80.5 238,62" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="79.6" y1="62" x2="132.4" y2="62" stroke="#b45309" stroke-width="2"/><line x1="167.6" y1="150" x2="220.4" y2="150" stroke="#b45309" stroke-width="2"/><circle cx="106" cy="62" r="3.5" fill="#0f172a"/><circle cx="194" cy="150" r="3.5" fill="#0f172a"/><text x="139" y="53.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">maximum local</text><text x="207.2" y="174.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">minimum local</text><text x="251.2" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">f</text><text x="62" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="150" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="194" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="238" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="100" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="100" y="66" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="98" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: propriete
**Condition nécessaire** (admis) — Soit f dérivable sur un intervalle ouvert I et a un réel de I. Si f admet un extremum local en a, alors f′(a) = 0.
:::

::: propriete
**Condition suffisante** — Soit f dérivable sur un intervalle I, a un réel de I et h > 0 tel que ]a − h, a + h[ soit inclus dans I. Si f′ s'annule en a **en changeant de signe**, alors f admet un extremum local en a.
:::

Si f′ passe du signe + au signe −, c'est un maximum local. Du signe − au signe +, c'est un minimum local.

::: exemple Les extrema de g(x) = x⁴ − 4x³ sur ℝ

1. g′(x) = 4x³ − 12x² = 4x²(x − 3).
2. g′ s'annule en 0 et en 3.
3. Autour de 0, g′ reste négative : pas d'extremum en 0.
4. En 3, g′ passe de − à + : minimum local g(3) = −27.

:::

> ⚠️ Piège classique : conclure à un extremum dès que f′(a) = 0. Pour x ↦ x³, f′(0) = 0, mais la fonction croît toujours.

> ⚠️ Piège classique : confondre la valeur et l'endroit. Le maximum local est le nombre f(a) ; a est le réel où il est atteint.

> ⚠️ Piège classique : prendre un extremum local pour le maximum ou le minimum sur tout l'ensemble. La figure monte plus haut que 2 après x = 3.

::: retenir
Extremum local d'une fonction dérivable sur un intervalle ouvert : f′ s'annule. Pour conclure dans l'autre sens, f′ doit changer de signe.
:::

::: verifie À toi : un sommet
Soit s(x) = 1/(x² + 1) sur ℝ. Quel extremum local trouves-tu ?

---

s′(x) = −2x/(x² + 1)² passe de + à − en 0 : maximum local en 0, qui vaut s(0) = 1.
:::

## 📋 Tableau de variation et équation f(x) = m

Comment résumer les limites, les variations et les extrema d'un seul coup d'œil ?
Avec un **tableau de variation**.

Pour f(x) = x³ − 6x² + 9x − 2, on a f′(x) = 3(x − 1)(x − 3).

| x | −∞ |  | 1 |  | 3 |  | +∞ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| signe de f′(x) |  | + | 0 | − | 0 | + |  |
| f | −∞ | ↗ | 2 | ↘ | −2 | ↗ | +∞ |

::: figure Chaque point commun à la droite y = m et à la courbe donne une solution
<svg viewBox="0 0 308 232"><title>Courbe d’une fonction et droite horizontale y = m qui la coupe en trois points</title><line x1="18" y1="18" x2="18" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="62" y1="18" x2="62" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="106" y1="18" x2="106" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="150" y1="18" x2="150" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="194" y1="18" x2="194" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="238" y1="18" x2="238" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="282" y1="18" x2="282" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="210" x2="282" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="178" x2="282" y2="178" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="146" x2="282" y2="146" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="114" x2="282" y2="114" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="82" x2="282" y2="82" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="50" x2="282" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="18" x2="282" y2="18" stroke="#e2e8f0" stroke-width="1"/><line x1="18" y1="114" x2="282" y2="114" stroke="#0f172a" stroke-width="1.4"/><line x1="62" y1="210" x2="62" y2="18" stroke="#0f172a" stroke-width="1.4"/><polygon points="289,114 280,110 280,118" fill="#0f172a"/><polygon points="62,11 58,20 66,20" fill="#0f172a"/><polyline points="62,178 65.7,155.3 69.3,135.2 73,117.5 76.7,102.1 80.3,89 84,78 87.7,69 91.3,61.9 95,56.5 98.7,52.8 102.3,50.7 106,50 109.7,50.6 113.3,52.5 117,55.5 120.7,59.5 124.3,64.4 128,70 131.7,76.3 135.3,83.2 139,90.5 142.7,98.1 146.3,106 150,114 153.7,122 157.3,129.9 161,137.5 164.7,144.8 168.3,151.7 172,158 175.7,163.6 179.3,168.5 183,172.5 186.7,175.5 190.3,177.4 194,178 197.7,177.3 201.3,175.2 205,171.5 208.7,166.1 212.3,159 216,150 219.7,139 223.3,125.9 227,110.5 230.7,92.8 234.3,72.7 238,50" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="35.6" y1="82" x2="264.4" y2="82" stroke="#b45309" stroke-width="2" stroke-dasharray="6 4"/><circle cx="82.6" cy="82" r="3.5" fill="#0f172a"/><circle cx="134.7" cy="82" r="3.5" fill="#0f172a"/><circle cx="232.7" cy="82" r="3.5" fill="#0f172a"/><text x="264.4" y="75.6" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">y = m</text><text x="251.2" y="37.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">f</text><text x="106" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="150" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="194" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="238" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="56" y="182" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><text x="56" y="150" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="56" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="56" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="54" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: propriete
**Compter les solutions** — Sur un intervalle où f est continue et strictement monotone, l'équation f(x) = m a une solution si m est une valeur prise par f sur cet intervalle. Elle n'en a alors qu'une. Sinon, elle n'en a aucune.
:::

Pour les fonctions de cet exemple, on admet que chaque flèche traduit une variation stricte.

::: exemple Résoudre graphiquement f(x) = 1

1. Sur ]−∞, 1], f prend les valeurs de ]−∞, 2] : 1 y est atteint une fois.
2. Sur [1, 3], f prend les valeurs de [−2, 2] : une solution.
3. Sur [3, +∞[, f prend les valeurs de [−2, +∞[ : une solution.
4. L'équation a exactement trois solutions.

:::

> ⚠️ Piège classique : compter une solution par flèche sans vérifier que m est entre les valeurs aux extrémités.

::: retenir
Pour chaque flèche : m est-il entre les deux valeurs du bout ? Additionne seulement les « oui ».
:::

::: verifie À toi : changer m
Avec le même tableau, combien de solutions pour f(x) = 5 ? et pour f(x) = 2 ?

---

f(x) = 5 : une seule, sur la dernière flèche. f(x) = 2 : deux, le réel 1 et une solution dans ]3, +∞[.
:::

## 🏗️ Inégalités et optimisation

Avec 40 m de clôture et un mur, quel est le plus grand enclos rectangulaire ?

::: figure Le mur ferme un côté : la clôture de 40 m couvre les trois autres
<svg viewBox="0 0 320 138"><title>Enclos rectangulaire appuyé contre un mur, clôturé sur trois côtés de longueurs x, 40 − 2x et x</title><line x1="20" y1="30" x2="300" y2="30" stroke="#0f172a" stroke-width="4"/><line x1="24" y1="28" x2="34" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="44" y1="28" x2="54" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="64" y1="28" x2="74" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="84" y1="28" x2="94" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="104" y1="28" x2="114" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="124" y1="28" x2="134" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="144" y1="28" x2="154" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="164" y1="28" x2="174" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="184" y1="28" x2="194" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="204" y1="28" x2="214" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="224" y1="28" x2="234" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="244" y1="28" x2="254" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="264" y1="28" x2="274" y2="16" stroke="#64748b" stroke-width="1.2"/><line x1="284" y1="28" x2="294" y2="16" stroke="#64748b" stroke-width="1.2"/><rect x="80" y="30" width="160" height="80" fill="#0f6e56" opacity="0.12"/><polyline points="80,30 80,110 240,110 240,30" fill="none" stroke="#0f6e56" stroke-width="2.6"/><text x="68" y="74" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x</text><text x="252" y="74" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x</text><text x="160" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">40 − 2x</text><text x="160" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">enclos</text><text x="285" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">mur</text></svg>
:::

::: propriete
**Méthode** — Pour démontrer A(x) ≤ B(x), étudie φ = B − A et montre que son minimum est positif. Pour un problème d'optimisation : choisis une variable, précise son intervalle, exprime la grandeur, étudie ses variations.
:::

::: exemple L'enclos le plus grand

1. Les côtés mesurent x, x et 40 − 2x, avec 0 < x < 20.
2. L'aire est A(x) = x(40 − 2x) = 40x − 2x².
3. A′(x) = 40 − 4x est positive avant 10, négative après.
4. L'aire maximale est A(10) = 200 m².

:::

::: exemple Montrer que √(x + 4) ≤ 2 + x/4 pour tout x ≥ 0

1. On pose φ(x) = 2 + x/4 − √(x + 4).
2. φ′(x) = 1/4 − 1/(2√(x + 4)) = (√(x + 4) − 2)/(4√(x + 4)) ≥ 0.
3. φ est croissante sur [0, +∞[ et φ(0) = 0, donc φ(x) ≥ 0.

:::

> ⚠️ Piège classique : annoncer le résultat dès que la dérivée s'annule. Vérifie le signe de la dérivée et l'intervalle permis par le problème.

::: retenir
Variable, intervalle, fonction, dérivée, signe, conclusion dans les mots du problème.
:::

::: verifie À toi : la meilleure position
Pour quel réel x la somme (x − 1)² + (x − 5)² est-elle minimale ?

---

La dérivée est 2(x − 1) + 2(x − 5) = 4x − 12. Elle passe de − à + en 3 : minimum en 3.
:::
