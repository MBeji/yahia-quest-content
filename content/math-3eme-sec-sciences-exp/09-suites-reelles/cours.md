# 🎯 Suites réelles — récurrence, variations et bornes

> 💡 «Un terme après l'autre : voilà comment une évolution se raconte.»

En 2ème année, tu as rencontré les suites arithmétiques et géométriques. Ici, tu apprends à démontrer une propriété pour tous les rangs, à dire comment une suite varie et entre quelles valeurs elle reste. Huit notions, dans l'ordre : récurrence, définition, sens de variation, bornes, puis les suites géométriques et récurrentes.

## 🪜 Le raisonnement par récurrence

On calcule 4ⁿ + 2 pour n = 1, 2, 3 : on trouve 6, 18 et 66, tous divisibles par 3.
Est-ce vrai pour tous les rangs ? Aucune liste de calculs ne peut le dire.

::: propriete Principe de récurrence
Soit n₀ un entier naturel et Pₙ une propriété qui dépend d'un entier n ≥ n₀. Si les deux conditions suivantes sont vérifiées :

- Pₙ₀ est vraie (**initialisation**) ;
- pour tout n ≥ n₀, si Pₙ est vraie alors Pₙ₊₁ est vraie (**hérédité**) ;

alors Pₙ est vraie pour tout entier n ≥ n₀.
:::

Imagine une échelle : on sait poser le pied sur le premier barreau, et passer de n'importe quel barreau au suivant. On atteint alors tous les barreaux.

::: exemple 3 divise 4ⁿ + 2, pour tout n ≥ 1

1. Initialisation : pour n = 1, 4 + 2 = 6 = 3 × 2 : P₁ est vraie.
2. Hérédité : on suppose que 4ⁿ + 2 = 3k, avec k entier.
3. Alors 4ⁿ⁺¹ + 2 = 4(4ⁿ + 2) − 6 = 3(4k − 2) : Pₙ₊₁ est vraie.
4. Conclusion : par récurrence, 3 divise 4ⁿ + 2 pour tout n ≥ 1.

:::

::: piege
**Erreur : sauter l'initialisation.** Soit Pₙ : « 9 divise 10ⁿ + 1 ». L'hérédité est juste, car 10ⁿ⁺¹ + 1 = 10(10ⁿ + 1) − 9. C'est tentant de conclure. Pourtant P₀ est fausse (9 ne divise pas 2), et aucun 10ⁿ + 1 n'est divisible par 9. Sans premier barreau, l'échelle ne sert à rien.
:::

::: verifie À toi : l'hérédité
On veut montrer que 6 divise 7ⁿ − 1 pour tout n ≥ 0. Fais l'initialisation et l'hérédité.

---

7⁰ − 1 = 0 = 6 × 0. Si 7ⁿ − 1 = 6k, alors 7ⁿ⁺¹ − 1 = 7(7ⁿ − 1) + 6 = 6(7k + 1) : la propriété est héréditaire, donc vraie pour tout n ≥ 0.
:::

::: retenir
Récurrence : vérifier un premier rang n₀, démontrer que Pₙ entraîne Pₙ₊₁, puis conclure pour tout n ≥ n₀.
:::

## 🔢 Définir et représenter une suite

Un sportif note sa distance chaque semaine : un nombre pour la semaine 0, un pour la semaine 1, et ainsi de suite.
Comment nommer ces nombres et les voir sur un graphique ?

::: definition
Une **suite numérique** u est une fonction de ℕ dans ℝ, définie à partir d'un certain rang n₀. L'image de l'entier n est notée **uₙ** : c'est le **terme d'indice n**. Le terme uₙ₀ est le **premier terme**. La suite se note (uₙ), n ≥ n₀.
:::

Une suite peut être donnée par une formule uₙ = f(n), ou par son premier terme et une relation qui donne uₙ₊₁ à partir de uₙ : c'est alors une **suite récurrente**.

::: figure Les points Aₙ(n ; uₙ) de la suite uₙ = 12/(n + 1) : on ne les relie pas
<svg viewBox="0 0 340 230">
<title>Les points Aₙ(n ; uₙ), pour n de 0 à 6, avec uₙ = 12/(n + 1)</title>
<line x1="34.0" y1="202.0" x2="334.0" y2="202.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.0" y1="202.0" x2="34.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,202.0 328.0,198.0 328.0,206.0" fill="#0f172a"/>
<polygon points="34.0,4 30.0,12 38.0,12" fill="#0f172a"/>
<text x="332.0" y="194.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="44.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ</text>
<text x="25.0" y="216.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="77.6" y1="199.0" x2="77.6" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="77.6" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="121.3" y1="199.0" x2="121.3" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="121.3" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="164.9" y1="199.0" x2="164.9" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="164.9" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="208.5" y1="199.0" x2="208.5" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="208.5" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="252.2" y1="199.0" x2="252.2" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="252.2" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="295.8" y1="199.0" x2="295.8" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="295.8" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="31.0" y1="160.2" x2="37.0" y2="160.2" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="164.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="31.0" y1="118.4" x2="37.0" y2="118.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="122.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="31.0" y1="34.9" x2="37.0" y2="34.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="38.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text>
<line x1="34.0" y1="34.9" x2="34.0" y2="34.9" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="34.0" y1="118.4" x2="77.6" y2="118.4" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="34.0" y1="160.2" x2="164.9" y2="160.2" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/>
<circle cx="34.0" cy="34.9" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="77.6" cy="118.4" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="121.3" cy="146.3" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="164.9" cy="160.2" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="208.5" cy="168.6" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="252.2" cy="174.1" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="295.8" cy="178.1" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<text x="87.6" y="112.4" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁(1 ; 6)</text>
</svg>
:::

::: exemple Deux façons de définir

1. uₙ = 12/(n + 1) : on calcule directement u₃ = 12/4 = 3.
2. v₀ = 2 et vₙ₊₁ = 3vₙ − 1 : v₁ = 5, puis v₂ = 14, de proche en proche.
3. wₙ = 1/(n − 3) n'existe pas pour n = 3 : on la définit à partir du rang n₀ = 4, et son premier terme est w₄ = 1.

:::

::: piege
**Erreur : confondre uₙ₊₁ avec uₙ + 1.** uₙ₊₁ est le terme suivant : on remplace partout n par n + 1. Pour uₙ = n², on a uₙ₊₁ = (n + 1)², mais uₙ + 1 = n² + 1. De même u₂ₙ = 4n², et non 2uₙ.
:::

::: verifie À toi : des indices
Soit uₙ = 2n² − 1. Écris uₙ₊₁ et u₂ₙ.

---

uₙ₊₁ = 2(n + 1)² − 1 = 2n² + 4n + 1, et u₂ₙ = 2(2n)² − 1 = 8n² − 1.
:::

::: retenir
uₙ est le terme d'indice n ; pour uₙ₊₁, on remplace n par n + 1 partout.
:::

## 📈 Sens de variation d'une suite

Une population d'insectes vaut 14 centaines au départ, puis 17, puis 18.
Comment être sûr qu'elle ne redescendra jamais ?

::: definition
La suite (uₙ), n ≥ n₀, est **croissante** si uₙ₊₁ ≥ uₙ pour tout n ≥ n₀, et **décroissante** si uₙ₊₁ ≤ uₙ pour tout n ≥ n₀. Elle est **monotone** si elle est croissante ou décroissante. Avec des inégalités strictes, on dit **strictement** croissante ou décroissante.
:::

::: propriete Trois méthodes

- **Différence** : étudier le signe de uₙ₊₁ − uₙ.
- **Quotient**, si tous les termes sont strictement positifs : comparer uₙ₊₁/uₙ à 1.
- **Fonction associée** : si uₙ = f(n) avec f croissante sur [n₀ ; +∞[, la suite est croissante ; si f est décroissante, la suite est décroissante.

:::

::: exemple La différence : uₙ = 20 − 6/(n + 1)

1. uₙ₊₁ − uₙ = 6/(n + 1) − 6/(n + 2) = 6/((n + 1)(n + 2)).
2. Cette différence est positive pour tout n ≥ 0 : la suite est croissante.

:::

::: exemple Le quotient : wₙ = n/2ⁿ, pour n ≥ 1

1. Tous les termes sont strictement positifs.
2. wₙ₊₁/wₙ = (n + 1)/(2n), et (n + 1) ≤ 2n dès que n ≥ 1.
3. Le quotient est au plus égal à 1 : la suite est décroissante.

:::

::: piege
**Erreur : conclure d'après les premiers termes.** Pour uₙ = (n − 3)², on lit 9, 4, 1, 0 : la suite semble décroître. Pourtant u₄ = 1 > u₃ = 0. Elle n'est pas monotone à partir de 0 ; elle est croissante à partir du rang 3.
:::

::: verifie À toi : la différence
Étudie les variations de uₙ = n² + n, n ≥ 0.

---

uₙ₊₁ − uₙ = (n + 1)² + (n + 1) − n² − n = 2n + 2 > 0 : la suite est croissante.
:::

::: retenir
Différence, quotient (termes strictement positifs) ou fonction associée : la preuve vaut pour tous les rangs.
:::

## 🧱 Suite majorée, minorée, bornée

On encadre l'aire A comprise entre la courbe y = x² + 0,5, l'axe des abscisses et les droites x = 0 et x = 1.
Les aires calculées avec des rectangles peuvent-elles dépasser une certaine valeur ?

::: definition
Soit (uₙ) définie pour n ≥ p. Elle est **majorée** s'il existe un réel M tel que uₙ ≤ M pour tout n ≥ p ; **minorée** s'il existe un réel m tel que uₙ ≥ m pour tout n ≥ p ; **bornée** si elle est majorée et minorée.
:::

::: figure La suite uₙ = 2 − 3/(n + 2) est bornée : elle reste entre 0,5 et 2
<svg viewBox="0 0 340 230">
<title>Les points (n ; uₙ), avec uₙ = 2 − 3/(n + 2), restent entre les droites y = 0,5 et y = 2</title>
<line x1="34.0" y1="202.0" x2="334.0" y2="202.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.0" y1="202.0" x2="34.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,202.0 328.0,198.0 328.0,206.0" fill="#0f172a"/>
<polygon points="34.0,4 30.0,12 38.0,12" fill="#0f172a"/>
<text x="332.0" y="194.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="44.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ</text>
<text x="25.0" y="216.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="67.5" y1="199.0" x2="67.5" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="67.5" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="101.0" y1="199.0" x2="101.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="101.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="134.5" y1="199.0" x2="134.5" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="134.5" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="168.0" y1="199.0" x2="168.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="168.0" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="201.4" y1="199.0" x2="201.4" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="201.4" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="234.9" y1="199.0" x2="234.9" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="234.9" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="268.4" y1="199.0" x2="268.4" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="268.4" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text>
<line x1="301.9" y1="199.0" x2="301.9" y2="205.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="301.9" y="218.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text>
<line x1="31.0" y1="165.8" x2="37.0" y2="165.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="169.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text>
<line x1="31.0" y1="57.4" x2="37.0" y2="57.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="61.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="34.0" y1="57.4" x2="315.3" y2="57.4" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="6 4"/>
<line x1="34.0" y1="165.8" x2="315.3" y2="165.8" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="6 4"/>
<circle cx="34.0" cy="165.8" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="67.5" cy="129.7" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="101.0" cy="111.6" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="134.5" cy="100.8" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="168.0" cy="93.5" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="201.4" cy="88.4" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="234.9" cy="84.5" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="268.4" cy="81.5" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="301.9" cy="79.1" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<text x="301.9" y="50.4" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 2</text>
<text x="301.9" y="181.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 0,5</text>
</svg>
:::

Si uₙ = f(n) avec f majorée (ou minorée) sur [n₀ ; +∞[, la suite l'est aussi. Une suite croissante est minorée par son premier terme ; une suite décroissante est majorée par son premier terme.

::: exemple uₙ = 2 − 3/(n + 2), n ≥ 0

1. Pour tout n ≥ 0, n + 2 ≥ 2, donc 0 < 3/(n + 2) ≤ 3/2.
2. On en tire 1/2 ≤ uₙ < 2 : la suite est bornée.
3. Le minorant 1/2 est atteint (u₀), le majorant 2 ne l'est pas.

:::

::: figure Quatre rectangles sous la courbe (pleins) et quatre qui la dépassent (pointillés)
<svg viewBox="0 0 340 260">
<title>Sous la courbe y = x² + 0,5 entre 0 et 1 : quatre rectangles pleins en dessous, quatre rectangles en pointillés qui dépassent</title>
<rect x="34.0" y="159.9" width="62.6" height="72.1" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="34.0" y="167.9" width="62.6" height="64.1" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>
<rect x="96.6" y="135.8" width="62.6" height="96.2" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="96.6" y="159.9" width="62.6" height="72.1" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>
<rect x="159.2" y="95.8" width="62.6" height="136.2" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="159.2" y="135.8" width="62.6" height="96.2" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>
<rect x="221.8" y="39.6" width="62.6" height="192.4" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="221.8" y="95.8" width="62.6" height="136.2" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>
<line x1="34.0" y1="232.0" x2="334.0" y2="232.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.0" y1="232.0" x2="34.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,232.0 328.0,228.0 328.0,236.0" fill="#0f172a"/>
<polygon points="34.0,4 30.0,12 38.0,12" fill="#0f172a"/>
<text x="332.0" y="224.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="44.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="25.0" y="246.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="96.6" y1="229.0" x2="96.6" y2="235.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="96.6" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,25</text>
<line x1="159.2" y1="229.0" x2="159.2" y2="235.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="159.2" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text>
<line x1="221.8" y1="229.0" x2="221.8" y2="235.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="221.8" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,75</text>
<line x1="284.4" y1="229.0" x2="284.4" y2="235.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="284.4" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="31.0" y1="167.9" x2="37.0" y2="167.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="171.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text>
<line x1="31.0" y1="39.6" x2="37.0" y2="39.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="43.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text>
<polyline points="34.0,167.9 36.5,167.9 39.0,167.8 41.5,167.8 44.0,167.7 46.5,167.6 49.0,167.4 51.5,167.3 54.0,167.1 56.5,166.8 59.0,166.6 61.5,166.3 64.1,166.0 66.6,165.7 69.1,165.4 71.6,165.0 74.1,164.6 76.6,164.2 79.1,163.7 81.6,163.3 84.1,162.8 86.6,162.2 89.1,161.7 91.6,161.1 94.1,160.5 96.6,159.9 99.1,159.2 101.6,158.5 104.1,157.8 106.6,157.1 109.1,156.3 111.6,155.6 114.1,154.8 116.6,153.9 119.1,153.1 121.7,152.2 124.2,151.3 126.7,150.3 129.2,149.4 131.7,148.4 134.2,147.4 136.7,146.3 139.2,145.3 141.7,144.2 144.2,143.1 146.7,141.9 149.2,140.7 151.7,139.6 154.2,138.3 156.7,137.1 159.2,135.8 161.7,134.5 164.2,133.2 166.7,131.9 169.2,130.5 171.7,129.1 174.2,127.7 176.7,126.2 179.3,124.7 181.8,123.2 184.3,121.7 186.8,120.2 189.3,118.6 191.8,117.0 194.3,115.4 196.8,113.7 199.3,112.0 201.8,110.3 204.3,108.6 206.8,106.8 209.3,105.0 211.8,103.2 214.3,101.4 216.8,99.5 219.3,97.7 221.8,95.8 224.3,93.8 226.8,91.9 229.3,89.9 231.8,87.9 234.3,85.8 236.9,83.7 239.4,81.7 241.9,79.5 244.4,77.4 246.9,75.2 249.4,73.0 251.9,70.8 254.4,68.6 256.9,66.3 259.4,64.0 261.9,61.7 264.4,59.3 266.9,57.0 269.4,54.6 271.9,52.2 274.4,49.7 276.9,47.2 279.4,44.7 281.9,42.2 284.4,39.6 286.9,37.1 289.4,34.5 291.9,31.8 294.5,29.2 297.0,26.5" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<text x="189.3" y="62.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x² + 0,5</text>
</svg>
:::

::: exemple Encadrer une aire

1. Avec n rectangles de largeur 1/n, la fonction étant croissante sur [0 ; 1], on a sₙ ≤ A ≤ Sₙ. On admet que sₙ = 5/6 − 1/(2n) + 1/(6n²) et Sₙ = sₙ + 1/n.
2. Pour n = 4 : s₄ = 23/32 et S₄ = 31/32, donc 23/32 ≤ A ≤ 31/32.
3. La largeur de l'encadrement est Sₙ − sₙ = 1/n. La même idée encadre π, périmètre d'un cercle de diamètre 1 : il est compris entre les périmètres d'un carré inscrit et d'un carré circonscrit, d'où 2√2 < π < 4.

:::

::: piege
**Erreur : confondre majorée et bornée.** La suite uₙ = −n est majorée par 0, mais elle n'est pas minorée : elle n'est pas bornée. « Non bornée » ne veut donc pas dire « non majorée ».
:::

::: verifie À toi : borner
Montre que vₙ = 3 − 2 cos(n) est bornée.

---

−1 ≤ cos(n) ≤ 1, donc 1 ≤ vₙ ≤ 5 pour tout n.
:::

::: retenir
Majorée : uₙ ≤ M ; minorée : uₙ ≥ m ; bornée : les deux, avec des réels qui ne dépendent pas de n.
:::

## ➕ Suites arithmétiques et géométriques : terme et somme

Un salaire augmente de 40 dinars par an ; un autre est multiplié par 1,03 chaque année.
Comment atteindre directement le terme voulu, puis additionner des termes ?

::: definition
(uₙ) est **arithmétique** de raison r si uₙ₊₁ = uₙ + r pour tout rang n. (vₙ) est **géométrique** de raison q si vₙ₊₁ = q vₙ pour tout rang n.
:::

::: propriete
Pour deux rangs n et p de la suite :

| suite | terme général | somme de N termes consécutifs |
|---|---|---|
| arithmétique | uₙ = uₚ + (n − p) r | N × (premier + dernier)/2 |
| géométrique, q ≠ 0 | vₙ = vₚ × qⁿ⁻ᵖ | premier × (1 − qᴺ)/(1 − q), si q ≠ 1 |

De l'indice p à l'indice n, il y a N = n − p + 1 termes.

:::

::: exemple Deux sommes

1. u arithmétique, u₂ = 7 et r = 3 : u₁₀ = 7 + 8 × 3 = 31.
2. u₂ + … + u₁₀ compte 9 termes : 9 × (7 + 31)/2 = 171.
3. v géométrique, v₀ = 5 et q = 2 : v₀ + … + v₅ = 5 × (1 − 2⁶)/(1 − 2) = 315.

:::

::: piege
**Erreur : compter n − p termes.** De u₂ à u₁₀, la différence 10 − 2 = 8 compte les sauts ; les termes sont 9. La somme faite avec 8 termes est fausse.
:::

::: verifie À toi : compter
Combien de termes dans v₄ + v₅ + … + v₂₀ ?

---

20 − 4 + 1 = 17 termes.
:::

::: retenir
Terme général à partir d'un terme connu ; somme : compter d'abord les termes, N = dernier indice − premier indice + 1.
:::

## 🔁 Variations d'une suite géométrique

On part de 8 et l'on multiplie à chaque pas par le même nombre : 1/2, ou −1/2.
Les deux suites évoluent-elles de la même façon ?

::: propriete
Soit vₙ = v₀ × qⁿ avec v₀ ≠ 0 et q ≠ 0. Alors vₙ₊₁ − vₙ = v₀ qⁿ (q − 1).

| raison | v₀ > 0 | v₀ < 0 |
|---|---|---|
| q > 1 | croissante | décroissante |
| 0 < q < 1 | décroissante | croissante |
| q = 1 | constante | constante |
| q < 0 | non monotone | non monotone |

De plus, si |q| ≤ 1, la suite est bornée : |vₙ| ≤ |v₀|.
:::

::: figure Raison 1/2 : les points descendent ; raison −1/2 : ils changent de côté à chaque rang (aux rangs pairs, les deux couleurs se superposent)
<svg viewBox="0 0 340 250">
<title>Deux suites géométriques de premier terme 8 : de raison 1/2 (points verts) et de raison −1/2 (points rouges)</title>
<line x1="34.0" y1="150.3" x2="334.0" y2="150.3" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.0" y1="222.0" x2="34.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,150.3 328.0,146.3 328.0,154.3" fill="#0f172a"/>
<polygon points="34.0,4 30.0,12 38.0,12" fill="#0f172a"/>
<text x="332.0" y="142.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
<text x="44.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vₙ</text>
<text x="25.0" y="164.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="121.3" y1="147.3" x2="121.3" y2="153.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="121.3" y="166.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="208.5" y1="147.3" x2="208.5" y2="153.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="208.5" y="166.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="295.8" y1="147.3" x2="295.8" y2="153.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="295.8" y="166.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="31.0" y1="35.5" x2="37.0" y2="35.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="39.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text>
<line x1="31.0" y1="92.9" x2="37.0" y2="92.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="96.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="31.0" y1="207.7" x2="37.0" y2="207.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.0" y="211.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text>
<circle cx="34.0" cy="35.5" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="77.6" cy="92.9" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="121.3" cy="121.6" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="164.9" cy="135.9" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="208.5" cy="143.1" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="252.2" cy="146.7" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="295.8" cy="148.5" r="5.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/>
<circle cx="34.0" cy="35.5" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="77.6" cy="207.7" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="121.3" cy="121.6" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="164.9" cy="164.6" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="208.5" cy="143.1" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="252.2" cy="153.9" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<circle cx="295.8" cy="148.5" r="3" fill="#b91c1c" stroke="#b91c1c" stroke-width="2"/>
<text x="147.5" y="78.6" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">raison 1/2 : points verts</text>
<text x="147.5" y="193.3" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">raison −1/2 : points rouges</text>
</svg>
:::

::: exemple Une valeur qui perd 20 % par an

1. Une machine vaut 5000 dinars et perd 20 % de sa valeur chaque année.
2. Elle garde 80 % : vₙ₊₁ = 0,8 vₙ, avec v₀ = 5000, donc vₙ = 5000 × 0,8ⁿ.
3. v₀ > 0 et 0 < q < 1 : la suite est décroissante, et 0 < vₙ ≤ 5000.

:::

::: piege
**Erreur : « q > 1, donc la suite est croissante ».** Pour vₙ = −3 × 2ⁿ, on a −3, −6, −12 : la suite décroît. Le signe du premier terme compte autant que la raison. Autre erreur : pour une perte de 20 %, la raison est 0,8 et non 0,2.
:::

::: verifie À toi : signe et raison
Quel est le sens de variation de vₙ = −7 × (0,5)ⁿ ?

---

v₀ = −7 < 0 et 0 < q < 1 : la suite est croissante (−7, −3,5, −1,75) et bornée.
:::

::: retenir
Sens d'une suite géométrique : regarder la raison et le signe du premier terme.
:::

## 🪜 Suites récurrentes : construire et démontrer

On définit u₀ = 1 et uₙ₊₁ = √(uₙ + 6).
Sans formule pour uₙ, comment voir les termes et prouver ce qu'on voit ?

::: propriete Construction graphique
Soit uₙ₊₁ = f(uₙ). On trace la courbe C_f et la droite y = x. On place u₀ sur l'axe des abscisses, on monte jusqu'à C_f : l'ordonnée est u₁. On rejoint horizontalement la droite y = x, ce qui reporte u₁ sur l'axe des abscisses. Puis on recommence.
:::

::: figure L'escalier des termes : u₀, u₁, puis u₂ (pointillé juste avant 3) ; les termes montent sans dépasser 3, abscisse du point où C_f coupe y = x
<svg viewBox="0 0 340 300">
<title>Construction en escalier des termes de la suite uₙ₊₁ = √(uₙ + 6) à partir de u₀ = 1, avec la courbe de f et la droite y = x</title>
<line x1="34.0" y1="272.0" x2="334.0" y2="272.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.0" y1="272.0" x2="34.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336.0,272.0 328.0,268.0 328.0,276.0" fill="#0f172a"/>
<polygon points="34.0,4 30.0,12 38.0,12" fill="#0f172a"/>
<text x="332.0" y="264.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="44.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="25.0" y="286.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<line x1="96.6" y1="269.0" x2="96.6" y2="275.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="96.6" y="288.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₀</text>
<line x1="199.6" y1="269.0" x2="199.6" y2="275.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="199.6" y="288.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₁</text>
<line x1="199.6" y1="110.7" x2="199.6" y2="272.0" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="218.1" y1="92.8" x2="218.1" y2="272.0" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="34.0" y1="272.0" x2="290.7" y2="22.1" stroke="#64748b" stroke-width="1.8"/>
<polyline points="34.0,122.7 37.1,122.1 40.3,121.5 43.4,120.8 46.5,120.2 49.7,119.6 52.8,119.0 55.9,118.4 59.0,117.8 62.2,117.2 65.3,116.6 68.4,116.0 71.6,115.4 74.7,114.8 77.8,114.2 81.0,113.6 84.1,113.1 87.2,112.5 90.3,111.9 93.5,111.3 96.6,110.7 99.7,110.2 102.9,109.6 106.0,109.0 109.1,108.4 112.3,107.9 115.4,107.3 118.5,106.8 121.7,106.2 124.8,105.6 127.9,105.1 131.0,104.5 134.2,104.0 137.3,103.4 140.4,102.9 143.6,102.3 146.7,101.8 149.8,101.2 153.0,100.7 156.1,100.1 159.2,99.6 162.3,99.1 165.5,98.5 168.6,98.0 171.7,97.5 174.9,96.9 178.0,96.4 181.1,95.9 184.3,95.3 187.4,94.8 190.5,94.3 193.7,93.8 196.8,93.3 199.9,92.7 203.0,92.2 206.2,91.7 209.3,91.2 212.4,90.7 215.6,90.2 218.7,89.7 221.8,89.1 225.0,88.6 228.1,88.1 231.2,87.6 234.3,87.1 237.5,86.6 240.6,86.1 243.7,85.6 246.9,85.1 250.0,84.6 253.1,84.1 256.3,83.6 259.4,83.1 262.5,82.7 265.7,82.2 268.8,81.7 271.9,81.2 275.0,80.7 278.2,80.2 281.3,79.7 284.4,79.3 287.6,78.8 290.7,78.3 293.8,77.8 297.0,77.3 300.1,76.9 303.2,76.4 306.3,75.9 309.5,75.4 312.6,75.0 315.7,74.5" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="96.6,272.0 96.6,110.7 199.6,110.7 199.6,92.8 218.1,92.8 218.1,89.7 221.2,89.7" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="221.8" y1="89.1" x2="221.8" y2="272.0" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/>
<text x="225.8" y="288.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="62.2" y="92.2" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<text x="282.2" y="50.3" text-anchor="start" font-size="12" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x</text>
</svg>
:::

::: exemple Démontrer 1 ≤ uₙ ≤ uₙ₊₁ ≤ 3

1. f : x ↦ √(x + 6) est croissante sur [−6 ; +∞[.
2. Initialisation : u₀ = 1 et u₁ = √7, donc 1 ≤ u₀ ≤ u₁ ≤ 3.
3. Hérédité : si 1 ≤ uₙ ≤ uₙ₊₁ ≤ 3, f conserve l'ordre : f(1) ≤ uₙ₊₁ ≤ uₙ₊₂ ≤ f(3), avec f(1) = √7 ≥ 1 et f(3) = 3.
4. La suite est donc croissante et bornée.

:::

::: piege
**Erreur : « f est croissante, donc la suite est croissante ».** Avec la même f et u₀ = 4, on a u₁ = √10 < 4 : la suite décroît. f croissante conserve l'ordre de deux termes ; c'est la comparaison de u₀ et u₁ qui fixe le sens.
:::

::: verifie À toi : une récurrence
u₀ = 0 et uₙ₊₁ = 2uₙ + 1. Montre que uₙ ≥ 0 pour tout n.

---

u₀ = 0 ≥ 0. Si uₙ ≥ 0, alors uₙ₊₁ = 2uₙ + 1 ≥ 1 ≥ 0. Par récurrence, uₙ ≥ 0 pour tout n.
:::

::: retenir
Construire avec C_f et y = x pour conjecturer ; démontrer par récurrence pour conclure.
:::

## 🏆 La suite uₙ₊₁ = a uₙ + b

Un réservoir contient 50 litres. Chaque jour, il perd 20 % de son eau, puis reçoit 30 litres.
Que contient-il après n jours ?

::: propriete Suite auxiliaire
Pour une relation uₙ₊₁ = a uₙ + b, l'énoncé donne une suite (vₙ), par exemple vₙ = uₙ − α. On montre que (vₙ) est géométrique, on exprime vₙ, puis on revient à uₙ.

De plus, si a > 0, on a uₙ₊₂ − uₙ₊₁ = a (uₙ₊₁ − uₙ) : le signe de u₁ − u₀ donne le sens de variation de (uₙ).
:::

::: exemple Le réservoir, avec vₙ = 150 − uₙ

1. u₀ = 50 et uₙ₊₁ = 0,8uₙ + 30.
2. vₙ₊₁ = 150 − 0,8uₙ − 30 = 0,8(150 − uₙ) = 0,8vₙ : raison 0,8 et v₀ = 100.
3. vₙ = 100 × 0,8ⁿ, donc uₙ = 150 − 100 × 0,8ⁿ.
4. u₁ = 70 > u₀ et a = 0,8 > 0 : la suite est croissante, et 50 ≤ uₙ < 150.

:::

::: piege
**Erreur : s'arrêter à vₙ.** La question porte sur uₙ : répondre 100 × 0,8ⁿ donne la quantité qui manque pour atteindre 150 litres, et non le contenu. Il faut revenir à uₙ = 150 − vₙ. Attention aussi à v₀ : il vaut 150 − u₀, et non u₀.
:::

::: verifie À toi : vérifier une raison
uₙ₊₁ = 5uₙ − 12 et vₙ = uₙ − 3. Montre que (vₙ) est géométrique.

---

vₙ₊₁ = 5uₙ − 12 − 3 = 5(uₙ − 3) = 5vₙ : (vₙ) est géométrique de raison 5.
:::

::: retenir
Auxiliaire : prouver qu'elle est géométrique, l'exprimer, puis revenir à uₙ.
:::

> 🏆 Tu sais prouver pour tous les rangs, dire comment une suite varie et l'encadrer. Au chapitre suivant, tu iras plus loin avec les suites.
