# ⚒️ La forge des dérivées — calculer, varier, optimiser

> 💡 «Qui lit le signe de la dérivée voit monter et descendre la courbe avant de l'avoir tracée.»

## 📐 La fonction dérivée et les dérivées usuelles

Un mobile se déplace sur un axe ; à l'instant t, son abscisse est X(t) = −2t² + 12t.
Comment obtenir d'un coup sa vitesse à tous les instants, sans calculer un nombre dérivé instant par instant ?

::: definition
Soit f dérivable sur un intervalle ouvert I (ou une réunion d'intervalles ouverts). La **fonction dérivée** (ou **dérivée**) de f, notée f′, est la fonction qui à tout réel x de I associe le nombre dérivé de f en x.

:::

| f(x)          | Dérivable sur   | f′(x)          |
| ------------- | --------------- | -------------- |
| c (constante) | IR              | 0              |
| ax + b        | IR              | a              |
| ax² + bx + c  | IR              | 2ax + b        |
| 1/x           | IR*             | −1/x²          |
| √x            | ]0 ; +∞[        | 1/(2√x)        |
| √(ax + b)     | voir ci-dessous | a/(2√(ax + b)) |

Pour √(ax + b), avec a ≠ 0 : dérivable sur ]−b/a ; +∞[ si a > 0, sur ]−∞ ; −b/a[ si a < 0.

::: exemple Dériver f(x) = √(2x − 6)

1. La racine existe si 2x − 6 ≥ 0, donc sur [3 ; +∞[ : c'est l'ensemble de définition.
2. La dérivabilité s'obtient sur ]3 ; +∞[ : on retire la borne, où la formule donnerait un dénominateur nul.
3. Ici a = 2, donc f′(x) = 2/(2√(2x − 6)) = 1/√(2x − 6).

:::

Pour le mobile, X(t) a la forme at² + bt + c : la vitesse est V(t) = X′(t) = −4t + 12, nulle à l'instant t = 3.

::: piege Oublier le coefficient a
**Erreur : écrire la dérivée de √(2x − 6) comme 1/(2√(2x − 6)).** La formule de √x tente, mais le coefficient a = 2 de x doit apparaître au numérateur.
:::

::: verifie
Sur quel ensemble f(x) = √(8 − 4x) est-elle dérivable, et quelle est sa dérivée ?

---

a = −4 est négatif : f est dérivable sur ]−∞ ; 2[, et f′(x) = −4/(2√(8 − 4x)) = −2/√(8 − 4x).
:::

::: retenir
La dérivée est une fonction ; une borne de l'ensemble de définition d'une racine n'est pas dans le domaine de dérivabilité donné par la formule.
:::

## ➕ Dériver une somme et un produit

Un rectangle a des côtés u(x) et v(x) qui grandissent tous les deux avec x.
De combien varie son aire : suffit-il de multiplier les vitesses des deux côtés ?

::: figure Quand les côtés u et v gagnent a et b, l'aire gagne deux bandes et un petit coin
<svg viewBox="0 0 290 190"><title>Rectangle de côtés u et v agrandi de a et b</title><rect x="40" y="40" width="180" height="100" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><rect x="220" y="40" width="44" height="100" fill="#fef3c7" stroke="#0f172a" stroke-width="1.4"/><rect x="40" y="140" width="180" height="34" fill="#dbeafe" stroke="#0f172a" stroke-width="1.4"/><rect x="220" y="140" width="44" height="34" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="130" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">u × v</text><text x="242" y="95" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">v × a</text><text x="130" y="161" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u × b</text><text x="242" y="161" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">a × b</text><text x="130" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">u</text><text x="242" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">a</text><text x="26" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">v</text><text x="26" y="161" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">b</text></svg>
:::

::: propriete
Si f et g sont dérivables sur un intervalle I, et α un réel, alors sur I :

- (f + g)′ = f′ + g′ ;
- (αf)′ = αf′ ;
- (f × g)′ = f′ × g + f × g′.

La règle de la somme s'étend à plusieurs fonctions.

:::

::: exemple Dériver h(x) = (x² − 3)(2x + 1)

1. On reconnaît un produit : f(x) = x² − 3 et g(x) = 2x + 1.
2. On dérive chaque facteur : f′(x) = 2x et g′(x) = 2.
3. h′(x) = 2x(2x + 1) + 2(x² − 3), car un seul facteur est dérivé dans chaque terme.
4. h′(x) = 6x² + 2x − 6.

:::

::: piege Multiplier les dérivées
**Erreur : h′(x) = 2x × 2 = 4x.** La somme se dérive terme à terme, ce qui tente de faire de même pour le produit. La figure montre pourtant deux bandes, v × a et u × b.
:::

::: methode
Avec une **valeur absolue**, on écrit f par morceaux, on dérive chaque morceau sur un intervalle ouvert, puis on étudie le point de raccord avec les nombres dérivés à gauche et à droite.

Cas limite : f(x) = |x| donne f′(x) = −1 pour x < 0 et 1 pour x > 0, et f n'est pas dérivable en 0.

:::

::: verifie
Quelle est la dérivée de k(x) = x²(2x + 5) ?

---

k′(x) = 2x(2x + 5) + x² × 2 = 6x² + 10x.
:::

::: retenir
Somme : terme à terme. Produit : f′g + fg′.
:::

## ➗ Dériver un quotient, un inverse, une puissance

Fabriquer x objets coûte C(x) dinars ; le coût moyen d'un objet est C(x)/x.
Comment dériver un quotient pour savoir quand ce coût moyen baisse ?

::: propriete
Soit f et g dérivables sur un intervalle I.

Si g ne s'annule pas sur I :

- (1/g)′ = −g′/g² ;
- (f/g)′ = (f′g − fg′)/g².

Pour un entier relatif n, on a (fⁿ)′ = n f′ fⁿ⁻¹, avec f non nulle sur I si n < 0.

:::

::: exemple Dériver q(x) = (2x − 1)/(x + 3), x ≠ −3

1. Numérateur f(x) = 2x − 1 et dénominateur g(x) = x + 3, de dérivées 2 et 1.
2. On écrit f′g − fg′ dans cet ordre : 2(x + 3) − (2x − 1) × 1 = 7.
3. On divise par le carré du dénominateur : q′(x) = 7/(x + 3)².

:::

::: exemple Deux puissances

1. p(x) = (3x − 1)⁴ : p′(x) = 4 × 3 × (3x − 1)³, le 3 étant la dérivée de 3x − 1.
2. s(x) = (x² + 1)⁻² : s′(x) = −2 × 2x × (x² + 1)⁻³, ici x² + 1 ne s'annule jamais.

:::

::: piege Inverser les deux termes
**Erreur : (fg′ − f′g)/g².** Le signe change alors partout, et les variations seraient lues à l'envers. On commence toujours par la dérivée du numérateur.
:::

::: verifie
Quelle est la dérivée de x ↦ 5/(x² + 4) ?

---

C'est 5 fois un inverse, avec g(x) = x² + 4 : la dérivée vaut −5 × 2x/(x² + 4)² = −10x/(x² + 4)².
:::

::: retenir
Quotient : (f′g − fg′)/g². Puissance : n × f′ × fⁿ⁻¹.
:::

## 🧮 Polynômes, fonctions rationnelles, dérivées successives

La position d'un ascenseur est un polynôme du temps ; sa vitesse en est la dérivée.
Que se passe-t-il si l'on dérive une deuxième fois, puis une troisième ?

::: definition
Si P est un polynôme, P′ l'est aussi. La **dérivée seconde** est P″ = (P′)′, la **dérivée d'ordre 3** est P⁽³⁾ = (P″)′, et de même la **dérivée p-ème**.

:::

Chaque terme aₖxᵏ se dérive en k aₖ xᵏ⁻¹, et le terme constant disparaît. En particulier, (xⁿ)′ = n xⁿ⁻¹.

Une **fonction rationnelle** est dérivable sur son ensemble de définition : on utilise le quotient.

::: exemple Dériver trois fois P(x) = x⁴ − 5x² + 3x

1. P′(x) = 4x³ − 10x + 3, terme à terme.
2. P″(x) = 12x² − 10, en dérivant P′.
3. P⁽³⁾(x) = 24x, en dérivant P″.

:::

**Avec l'outil informatique** : le manuel calcule la dérivée p-ème en Turbo Pascal. La case c[i] contient le coefficient de xⁱ⁻¹, et le degré est n.

```
for j := 1 to p do
  for i := 1 to n+1 do
    c[i] := c[i] * (i - j);
```

Après la boucle, c[i], pour i ≥ p + 1, est le coefficient de xⁱ⁻¹⁻ᵖ dans la dérivée p-ème.

::: piege Garder la constante
**Erreur : (x² + 7)′ = 2x + 7.** La constante 7 a une dérivée nulle : il reste 2x.
:::

::: verifie
Que vaut P⁽³⁾(x) pour P(x) = 2x⁴ − x² ?

---

P′(x) = 8x³ − 2x, puis P″(x) = 24x² − 2, puis P⁽³⁾(x) = 48x.
:::

::: retenir
Dériver un polynôme non constant baisse son degré de 1 ; la dérivée p-ème est nulle dès que p dépasse le degré.
:::

## 📈 Le signe de la dérivée donne les variations

La température d'un four suit une courbe qui monte, puis descend.
Peut-on savoir quand elle monte sans comparer les images deux à deux ?

::: propriete
**Théorème (admis).** Soit f dérivable sur un **intervalle** I.

- f′ est nulle sur I si et seulement si f est constante sur I.
- f′ est positive (≥ 0) sur I si et seulement si f est croissante sur I.
- f′ est négative (≤ 0) sur I si et seulement si f est décroissante sur I.

:::

::: exemple Variations de f(x) = x³ + 9x² + 15x + 3

1. f est un polynôme, dérivable sur IR, avec f′(x) = 3x² + 18x + 15.
2. On factorise : f′(x) = 3(x + 5)(x + 1), ce qui donne les zéros −5 et −1.
3. Le produit est positif à l'extérieur des zéros, négatif entre eux.
4. On calcule f(−5) = 28 et f(−1) = −4, puis on dresse le tableau.

:::

::: figure Le signe de f′ (en haut) commande le sens des flèches de f (en bas)
<svg viewBox="0 0 320 144"><title>Tableau de variation d&#x27;une fonction du troisième degré</title><line x1="4.0" y1="4.0" x2="316.0" y2="4.0" stroke="#0f172a" stroke-width="1.2"/><line x1="4.0" y1="30.0" x2="316.0" y2="30.0" stroke="#0f172a" stroke-width="1.2"/><line x1="4.0" y1="58.0" x2="316.0" y2="58.0" stroke="#0f172a" stroke-width="1.2"/><line x1="4.0" y1="140.0" x2="316.0" y2="140.0" stroke="#0f172a" stroke-width="1.2"/><line x1="4.0" y1="4.0" x2="4.0" y2="140.0" stroke="#0f172a" stroke-width="1.2"/><line x1="42.0" y1="4.0" x2="42.0" y2="140.0" stroke="#0f172a" stroke-width="1.2"/><line x1="316.0" y1="4.0" x2="316.0" y2="140.0" stroke="#0f172a" stroke-width="1.2"/><text x="23" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">x</text><text x="23" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f ′(x)</text><text x="23" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f(x)</text><text x="54" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−∞</text><text x="138" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−5</text><text x="222" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−1</text><text x="306" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">+∞</text><text x="96" y="49" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309">+</text><text x="180" y="49" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309">−</text><text x="264" y="49" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309">+</text><text x="138" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="222" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="54" y="132" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a">−∞</text><text x="138" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">28</text><line x1="75.0" y1="123.2" x2="123.0" y2="76.8" stroke="#0f6e56" stroke-width="2"/><polygon points="123.0,76.8 113.7,80.2 119.3,85.9" fill="#0f6e56"/><text x="222" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−4</text><line x1="153.0" y1="76.8" x2="207.0" y2="123.2" stroke="#0f6e56" stroke-width="2"/><polygon points="207.0,123.2 202.8,114.3 197.6,120.4" fill="#0f6e56"/><text x="306" y="76" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">+∞</text><line x1="237.0" y1="123.2" x2="285.0" y2="76.8" stroke="#0f6e56" stroke-width="2"/><polygon points="285.0,76.8 275.7,80.2 281.3,85.9" fill="#0f6e56"/></svg>
:::

::: piege Réunir deux intervalles
**Erreur : « −1/x a pour dérivée 1/x² > 0, donc elle croît pour tout x ≠ 0 ».** L'ensemble des réels non nuls n'est pas un intervalle : −1/x vaut 1 en −1 et −1 en 1. On conclut séparément sur ]−∞ ; 0[ et sur ]0 ; +∞[.
:::

::: methode
Ensemble de définition, dérivée, factorisation, signe de f′, tableau sur des intervalles. Cas limite : f′ peut s'annuler en quelques réels sans que f cesse d'être croissante (x³ sur IR).

:::

::: verifie
Que dire du sens de variation de g(x) = (x + 5)/(x − 1) ?

---

g′(x) = −6/(x − 1)², négative : g est décroissante sur ]−∞ ; 1[ et sur ]1 ; +∞[, pris séparément.
:::

::: retenir
Sur un intervalle : f′ ≥ 0 croît, f′ ≤ 0 décroît, f′ nulle constante.
:::

## 🔎 Lire la courbe de la dérivée

Un instrument trace la courbe de la vitesse f′, pas celle de la position f.
Que peut-on tout de même dire de f ?

On lit sur la courbe de f′ son **signe** (au-dessus ou au-dessous de l'axe), et non sa montée ou sa descente.

::: figure (C) courbe de f en trait plein, (C′) courbe de f′ en tirets : là où (C′) est sous l'axe, (C) descend
<svg viewBox="0 0 300 240"><title>Courbes d&#x27;une fonction f et de sa dérivée f prime</title><line x1="16" y1="134.9" x2="284" y2="134.9" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="224" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,134.9 277,131.4 277,138.4" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="16" y1="131.9" x2="16" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="60.7" y1="131.9" x2="60.7" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="60.7" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="105.3" y1="131.9" x2="105.3" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="194.7" y1="131.9" x2="194.7" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="239.3" y1="131.9" x2="239.3" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="147" y1="224" x2="153" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="147" y1="194.3" x2="153" y2="194.3" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="198.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="147" y1="164.6" x2="153" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="168.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="105.1" x2="153" y2="105.1" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="109.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="147" y1="75.4" x2="153" y2="75.4" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="79.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="147" y1="45.7" x2="153" y2="45.7" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="49.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="127.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="36.1,223.3 38.3,215.3 40.6,207.7 42.8,200.5 45,193.6 47.3,187 49.5,180.8 51.7,175 54,169.4 56.2,164.2 58.4,159.3 60.7,154.7 62.9,150.4 65.1,146.3 67.4,142.6 69.6,139.1 71.8,135.9 74.1,133 76.3,130.3 78.5,127.9 80.8,125.7 83,123.7 85.2,122 87.5,120.4 89.7,119.1 91.9,118 94.2,117.1 96.4,116.3 98.6,115.7 100.9,115.4 103.1,115.1 105.3,115 107.6,115.1 109.8,115.3 112,115.7 114.3,116.2 116.5,116.8 118.7,117.5 121,118.3 123.2,119.2 125.4,120.2 127.7,121.2 129.9,122.4 132.1,123.6 134.4,124.9 136.6,126.2 138.8,127.6 141.1,129 143.3,130.4 145.5,131.9 147.8,133.4 150,134.9 152.2,136.3 154.5,137.8 156.7,139.3 158.9,140.7 161.2,142.1 163.4,143.5 165.6,144.8 167.9,146.1 170.1,147.3 172.3,148.5 174.6,149.6 176.8,150.5 179,151.5 181.3,152.3 183.5,153 185.7,153.6 188,154 190.2,154.4 192.4,154.6 194.7,154.7 196.9,154.6 199.1,154.4 201.4,154 203.6,153.4 205.8,152.7 208.1,151.7 210.3,150.6 212.5,149.3 214.8,147.7 217,146 219.2,144 221.5,141.8 223.7,139.4 225.9,136.7 228.2,133.8 230.4,130.6 232.6,127.1 234.9,123.4 237.1,119.4 239.3,115 241.6,110.4 243.8,105.5 246,100.3 248.3,94.8 250.5,88.9 252.7,82.7 255,76.1 257.2,69.2 259.4,62 261.7,54.4 263.9,46.4 266.1,38 268.4,29.3 270.6,20.1" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="51.7,20.8 54,27.2 56.2,33.5 58.4,39.7 60.7,45.7 62.9,51.6 65.1,57.3 67.4,62.9 69.6,68.3 71.8,73.6 74.1,78.7 76.3,83.7 78.5,88.5 80.8,93.2 83,97.7 85.2,102.1 87.5,106.3 89.7,110.4 91.9,114.4 94.2,118.1 96.4,121.8 98.6,125.3 100.9,128.6 103.1,131.8 105.3,134.9 107.6,137.8 109.8,140.5 112,143.1 114.3,145.6 116.5,147.9 118.7,150 121,152 123.2,153.9 125.4,155.6 127.7,157.1 129.9,158.6 132.1,159.8 134.4,160.9 136.6,161.9 138.8,162.7 141.1,163.4 143.3,163.9 145.5,164.3 147.8,164.5 150,164.6 152.2,164.5 154.5,164.3 156.7,163.9 158.9,163.4 161.2,162.7 163.4,161.9 165.6,160.9 167.9,159.8 170.1,158.6 172.3,157.1 174.6,155.6 176.8,153.9 179,152 181.3,150 183.5,147.9 185.7,145.6 188,143.1 190.2,140.5 192.4,137.8 194.7,134.9 196.9,131.8 199.1,128.6 201.4,125.3 203.6,121.8 205.8,118.1 208.1,114.4 210.3,110.4 212.5,106.3 214.8,102.1 217,97.7 219.2,93.2 221.5,88.5 223.7,83.7 225.9,78.7 228.2,73.6 230.4,68.3 232.6,62.9 234.9,57.3 237.1,51.6 239.3,45.7 241.6,39.7 243.8,33.5 246,27.2 248.3,20.8" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><line x1="105.3" y1="134.9" x2="105.3" y2="115" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="194.7" y1="134.9" x2="194.7" y2="154.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="105.3" cy="115" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="194.7" cy="154.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="64" y="215" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text><text x="218.9" y="57.6" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C′)</text></svg>
:::

::: exemple Lire les variations de f sur la figure

1. (C′) est au-dessus de l'axe avant −1 : f′ ≥ 0, donc f est croissante sur ]−∞ ; −1].
2. Entre −1 et 1, (C′) est au-dessous : f est décroissante sur [−1 ; 1].
3. Après 1, (C′) repasse au-dessus : f est croissante sur [1 ; +∞[.
4. La valeur f′(0) = −1 est le coefficient directeur de la tangente à (C) au point d'abscisse 0.

:::

::: methode
De même, f″ = (f′)′ : son signe donne les variations de f′. Pour savoir en combien de points la tangente à (C) a un coefficient directeur m, on compte les points de (C′) d'ordonnée m.

Parité (f dérivable sur IR) : si f est paire, f′ est impaire ; si f est impaire, f′ est paire.

Cas limite : si m est au-dessous du minimum de f′, il n'y a aucune tangente de ce coefficient directeur.

:::

::: piege Lire les variations de f′ pour celles de f
**Erreur : « (C′) descend avant 0, donc f descend ».** Avant −1, (C′) descend tout en restant positive : f croît. Seul le signe de f′ compte.
:::

::: verifie
La courbe de f′ est tout entière sous l'axe sur [2 ; 5]. Que peut-on dire de f(2) et f(5) ?

---

f′ est négative sur l'intervalle [2 ; 5] : f y est décroissante, donc f(2) ≥ f(5).
:::

::: retenir
Position de la courbe de f′ par rapport à l'axe : variations de f.
:::

## ⛰️ Extremums et dérivée

Une route monte vers un col puis redescend.
Au sommet, que vaut la pente, et cela suffit-il à reconnaître un sommet ?

Rappel : f admet un **maximum local** en x₀ si f(x) ≤ f(x₀) sur un intervalle ouvert contenant x₀ (minimum avec ≥).

::: propriete
**Théorème 1 (admis).** f dérivable sur un intervalle **ouvert** I, x₀ dans I : si f admet un extremum local en x₀, alors f′(x₀) = 0.

**Théorème 2 (admis).** f dérivable sur un intervalle ouvert I, x₀ dans I : si f′ s'annule en x₀ **en changeant de signe**, alors f admet un extremum local en x₀.

De + à − : maximum local. De − à + : minimum local.

:::

::: figure Aux points A et B, la tangente est horizontale
<svg viewBox="0 0 280 240"><title>Courbe avec un maximum local et un minimum local</title><line x1="16" y1="154.7" x2="264" y2="154.7" stroke="#0f172a" stroke-width="1.6"/><line x1="115.2" y1="224" x2="115.2" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="264,154.7 257,151.2 257,158.2" fill="#0f172a"/><polygon points="115.2,16 111.7,23 118.7,23" fill="#0f172a"/><line x1="16" y1="151.7" x2="16" y2="157.7" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="168.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="65.6" y1="151.7" x2="65.6" y2="157.7" stroke="#0f172a" stroke-width="1.3"/><text x="65.6" y="168.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="164.8" y1="151.7" x2="164.8" y2="157.7" stroke="#0f172a" stroke-width="1.3"/><text x="164.8" y="168.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="214.4" y1="151.7" x2="214.4" y2="157.7" stroke="#0f172a" stroke-width="1.3"/><text x="214.4" y="168.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="112.2" y1="224" x2="118.2" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="109.2" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="112.2" y1="189.3" x2="118.2" y2="189.3" stroke="#0f172a" stroke-width="1.3"/><text x="109.2" y="193.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="112.2" y1="120" x2="118.2" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="109.2" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="112.2" y1="85.3" x2="118.2" y2="85.3" stroke="#0f172a" stroke-width="1.3"/><text x="109.2" y="89.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="112.2" y1="50.7" x2="118.2" y2="50.7" stroke="#0f172a" stroke-width="1.3"/><text x="109.2" y="54.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="260" y="147.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="123.2" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="62.3,221.2 63.9,213.8 65.6,206.7 67.3,199.9 68.9,193.5 70.6,187.4 72.2,181.6 73.9,176.2 75.5,171 77.2,166.2 78.8,161.6 80.5,157.4 82.1,153.4 83.8,149.7 85.4,146.2 87.1,143 88.7,140.1 90.4,137.3 92.1,134.8 93.7,132.6 95.4,130.5 97,128.7 98.7,127.1 100.3,125.6 102,124.4 103.6,123.3 105.3,122.4 106.9,121.6 108.6,121 110.2,120.6 111.9,120.2 113.5,120.1 115.2,120 116.9,120.1 118.5,120.2 120.2,120.5 121.8,120.8 123.5,121.3 125.1,121.8 126.8,122.4 128.4,123 130.1,123.7 131.7,124.5 133.4,125.3 135,126.1 136.7,126.9 138.3,127.8 140,128.7 141.7,129.5 143.3,130.4 145,131.2 146.6,132.1 148.3,132.8 149.9,133.6 151.6,134.3 153.2,134.9 154.9,135.5 156.5,136 158.2,136.5 159.8,136.8 161.5,137.1 163.1,137.3 164.8,137.3 166.5,137.3 168.1,137.1 169.8,136.8 171.4,136.3 173.1,135.7 174.7,135 176.4,134.1 178,133 179.7,131.7 181.3,130.3 183,128.6 184.6,126.8 186.3,124.7 187.9,122.5 189.6,120 191.3,117.3 192.9,114.3 194.6,111.1 196.2,107.7 197.9,104 199.5,100 201.2,95.7 202.8,91.1 204.5,86.3 206.1,81.2 207.8,75.7 209.4,69.9 211.1,63.9 212.7,57.4 214.4,50.7 216.1,43.6 217.7,36.1 219.4,28.3 221,20.1" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="115.2" cy="120" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="123.2" y="112" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="164.8" cy="137.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="170.8" y="127.3" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="80.5" y1="120" x2="149.9" y2="120" stroke="#b45309" stroke-width="2"/><line x1="132.6" y1="137.3" x2="197" y2="137.3" stroke="#b45309" stroke-width="2"/></svg>
:::

::: exemple Extremums de f(x) = x³ − 1,5x² + 1 (la figure)

1. f′(x) = 3x² − 3x = 3x(x − 1), nulle en 0 et en 1.
2. f′ est positive avant 0, négative entre 0 et 1, positive après 1.
3. f admet un maximum local f(0) = 1, au point A, et un minimum local f(1) = 0,5, au point B.
4. Ces extremums ne sont pas globaux : f prend des valeurs plus grandes que 1 et plus petites que 0,5.

:::

::: piege Conclure avec f′(x₀) = 0 seul
**Erreur : « f(x) = x³ a un extremum en 0 ».** f′(0) = 0, mais f′(x) = 3x² garde le signe + de part et d'autre : x³ est négatif avant 0 et positif après, donc pas d'extremum en 0.
:::

::: methode
Trois cas à surveiller. La fonction |x| n'est pas dérivable en 0 et y admet pourtant un minimum. Une constante a f′ nulle partout, sans changement de signe, et admet pourtant en chaque réel à la fois un maximum et un minimum local. Enfin, à une borne, le théorème 1 ne s'applique pas : x ↦ x sur [0 ; 1] est maximale en 1 avec f′(1) = 1.

:::

::: verifie
f est dérivable sur IR et f′(x) = x²(x + 4). En quel réel f a-t-elle un extremum local ?

---

En −4 seulement : f′ y passe de − à + (minimum). En 0, f′ s'annule mais garde le signe + de part et d'autre.
:::

::: retenir
Extremum d'une fonction dérivable à l'intérieur : f′ = 0 ; la réciproque demande un changement de signe.
:::

## 🎯 Problèmes d'optimisation

On découpe quatre carrés égaux aux coins d'une feuille rectangulaire de 8 cm sur 5 cm, puis on relève les bords pour faire une boîte sans couvercle.
Quelle taille de coin donne la boîte la plus grande ?

::: figure La longueur x du coin découpé devient la hauteur de la boîte
<svg viewBox="0 0 280 172"><title>Feuille de 8 cm sur 5 cm dont on découpe quatre coins carrés de côté x</title><rect x="50" y="20" width="200" height="125" fill="#d1fae5" stroke="#0f172a" stroke-width="1.5"/><rect x="50" y="20" width="25" height="25" fill="#ffffff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="225" y="20" width="25" height="25" fill="#ffffff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="50" y="120" width="25" height="25" fill="#ffffff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="225" y="120" width="25" height="25" fill="#ffffff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4 3"/><line x1="75.0" y1="45.0" x2="225.0" y2="45.0" stroke="#0f172a" stroke-width="1.2"/><line x1="225.0" y1="45.0" x2="225.0" y2="120.0" stroke="#0f172a" stroke-width="1.2"/><line x1="225.0" y1="120.0" x2="75.0" y2="120.0" stroke="#0f172a" stroke-width="1.2"/><line x1="75.0" y1="120.0" x2="75.0" y2="45.0" stroke="#0f172a" stroke-width="1.2"/><text x="62" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">x</text><text x="150" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">fond</text><text x="150" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">8 − 2x</text><text x="36" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">5</text><text x="150" y="163" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">8</text></svg>
:::

::: methode

1. Nommer la variable et donner son **intervalle** (ce qui est réalisable).
2. Exprimer la grandeur à optimiser en fonction de cette seule variable.
3. Dériver, étudier le signe, dresser le tableau.
4. Répondre à la question posée, avec l'unité.

:::

::: exemple La boîte de volume maximal

1. Le coin x vérifie 0 < x < 2,5, et le fond mesure 8 − 2x sur 5 − 2x.
2. Le volume est V(x) = x(8 − 2x)(5 − 2x) = 4x³ − 26x² + 40x.
3. V′(x) = 12x² − 52x + 40 = 4(x − 1)(3x − 10).
4. Sur ]0 ; 2,5[, le facteur 3x − 10 est négatif : V′ est positive avant 1, négative après.
5. Le maximum est V(1) = 18 cm³, pour un coin de 1 cm.

:::

::: piege Garder une racine hors de l'intervalle
**Erreur : proposer x = 10/3, qui annule aussi V′.** La feuille n'a que 5 cm de large : la solution doit appartenir à l'intervalle.
:::

Cas limite : si la fonction est monotone sur tout l'intervalle, l'extremum se trouve à une borne, et la dérivée ne s'y annule pas forcément.

::: verifie
Un rectangle a un périmètre de 20 m ; un côté mesure x. Quelle aire maximale peut-il avoir ?

---

L'aire est x(10 − x), de dérivée 10 − 2x, positive avant 5 et négative après : l'aire maximale est 25 m², pour un carré de côté 5 m.
:::

::: retenir
Variable et intervalle d'abord, dérivée ensuite, conclusion avec unité.
:::

> 🏆 Forge fermée : tu sais dériver, lire les variations et choisir la meilleure valeur.
