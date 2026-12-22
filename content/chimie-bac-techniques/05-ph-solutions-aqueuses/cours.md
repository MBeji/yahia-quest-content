# 🧪 pH des solutions aqueuses

> 💡 «Un pH-mètre ne donne qu'un nombre : le chimiste en tire une concentration, à condition de savoir ce qu'il néglige.»

Dans une piscine, le pH doit rester entre 7,0 et 7,4 pour que l'eau soit douce et bien désinfectée. Que dit ce nombre du contenu de l'eau ? Sept notions répondent : le pH et les concentrations, la nature d'une solution, l'acide fort, la base forte, la dilution, puis l'acide faible et la base faible. On suppose acquis le produit ionique Kₑ, le taux τ_f, la force des acides et des bases, Kₐ et pKₐ (chapitre 4).

## 🔢 Le pH et les concentrations

Dans une eau, les concentrations en ions H₃O⁺ sont de l'ordre de 10⁻⁷ mol·L⁻¹ : des nombres peu pratiques à comparer. Sørensen propose en 1909 une grandeur plus commode.
Comment passer d'un pH à des concentrations, et inversement ?

::: definition
**pH** — Le pH (potentiel d'hydrogène) est un nombre sans unité défini par pH = −log [H₃O⁺], soit [H₃O⁺] = 10⁻ᵖᴴ, avec [H₃O⁺] en mol·L⁻¹. La relation n'est pas valable au-delà de 10⁻¹ mol·L⁻¹. Comme [H₃O⁺][OH⁻] = Kₑ, on en tire [OH⁻] = 10^(pH − pKₑ), avec pKₑ = −log Kₑ.
:::

On mesure le pH avec un papier indicateur universel, qui ne donne qu'une valeur approchée, ou avec un pH-mètre préalablement étalonné, qui l'affiche au centième.

| pH (à 25 °C) | [H₃O⁺] (mol·L⁻¹) | [OH⁻] (mol·L⁻¹) |
| ------------ | ---------------- | --------------- |
| 3            | 10⁻³             | 10⁻¹¹           |
| 7            | 10⁻⁷             | 10⁻⁷            |
| 9            | 10⁻⁹             | 10⁻⁵            |

Quand le pH augmente de 1, [H₃O⁺] est divisée par 10 et [OH⁻] multipliée par 10.

::: exemple Les trois sens de lecture, à 25 °C

1. Une solution a [OH⁻] = 2·10⁻² mmol·L⁻¹. On convertit d'abord, car le pH s'écrit avec des mol·L⁻¹ : [OH⁻] = 2·10⁻⁵ mol·L⁻¹.
2. Le produit ionique donne [H₃O⁺] = 10⁻¹⁴ / 2·10⁻⁵ = 5·10⁻¹⁰ mol·L⁻¹.
3. La définition donne pH = −log (5·10⁻¹⁰) = 10 − log 5 = 9,30, car log (a·b) = log a + log b.
4. Dans l'autre sens, un pH de 3,2 donne [H₃O⁺] = 10^(−3,2) = 6,3·10⁻⁴ mol·L⁻¹, puis [OH⁻] = 10⁻¹⁴ / 6,3·10⁻⁴ = 1,6·10⁻¹¹ mol·L⁻¹.

:::

::: piege
**Erreur : appliquer 10⁻ᵖᴴ aux ions OH⁻.** On écrit [OH⁻] = 10⁻⁹ mol·L⁻¹ à pH 9. C'est tentant, car c'est la relation la plus familière ; mais elle donne [H₃O⁺]. Ici [OH⁻] = 10⁻¹⁴ / 10⁻⁹ = 10⁻⁵ mol·L⁻¹.
:::

::: verifie À toi : une eau de pluie
Une eau de pluie a un pH de 5,6 à 25 °C. Calculer [H₃O⁺] puis [OH⁻].

---

La définition donne [H₃O⁺] = 10^(−5,6) = 2,5·10⁻⁶ mol·L⁻¹. Le produit ionique donne ensuite [OH⁻] = 10⁻¹⁴ / 2,5·10⁻⁶ = 4,0·10⁻⁹ mol·L⁻¹.
:::

::: retenir
pH = −log [H₃O⁺] ; [H₃O⁺] = 10⁻ᵖᴴ et [OH⁻] = 10^(pH − pKₑ), en mol·L⁻¹.
:::

## ⚖️ Acide, neutre ou basique

Un pH-mètre plongé dans de l'eau pure maintenue à 60 °C indique 6,5.
Cette eau, qui ne contient rien d'autre que de l'eau, est-elle devenue acide ?

::: definition
**Nature d'une solution** — Elle est neutre si [H₃O⁺] = [OH⁻], acide si [H₃O⁺] > [OH⁻], basique si [OH⁻] > [H₃O⁺]. Dans une solution neutre, [H₃O⁺] = √Kₑ, donc pH = ½ pKₑ.
:::

::: figure La frontière entre acide et basique se déplace avec la température : 7 à 25 °C, 6,5 à 60 °C
<svg viewBox="0 0 340 170"><title>Échelle de pH à 25 °C et à 60 °C : la frontière neutre passe de 7 à 6,5</title><rect x="30" y="36" width="140" height="20" fill="#d97706" fill-opacity="0.22"/><rect x="170" y="36" width="140" height="20" fill="#2563eb" fill-opacity="0.18"/><line x1="30" y1="56" x2="310" y2="56" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="56" x2="30" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="30" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="70" y1="56" x2="70" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="70" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="110" y1="56" x2="110" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="150" y1="56" x2="150" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="150" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="190" y1="56" x2="190" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="190" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="230" y1="56" x2="230" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="230" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="270" y1="56" x2="270" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="270" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="310" y1="56" x2="310" y2="61" stroke="#0f172a" stroke-width="1.2"/><text x="310" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><line x1="170" y1="30" x2="170" y2="56" stroke="#0f172a" stroke-width="2.4"/><text x="170" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><text x="100" y="50" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">acide</text><text x="240" y="50" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">basique</text><text x="30" y="25" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25 °C</text><rect x="30" y="108" width="130" height="20" fill="#d97706" fill-opacity="0.22"/><rect x="160" y="108" width="130" height="20" fill="#2563eb" fill-opacity="0.18"/><line x1="30" y1="128" x2="290" y2="128" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="128" x2="30" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="30" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="70" y1="128" x2="70" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="70" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="110" y1="128" x2="110" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="150" y1="128" x2="150" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="150" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="190" y1="128" x2="190" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="190" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="230" y1="128" x2="230" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="230" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="270" y1="128" x2="270" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="270" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="290" y1="128" x2="290" y2="133" stroke="#0f172a" stroke-width="1.2"/><text x="290" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13</text><line x1="160" y1="102" x2="160" y2="128" stroke="#0f172a" stroke-width="2.4"/><text x="160" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6,5</text><text x="95" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">acide</text><text x="225" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">basique</text><text x="30" y="97" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60 °C</text><text x="332" y="165" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pH</text></svg>
:::

Sur chaque axe, le trait vertical est le pH de la solution neutre, égal à ½ pKₑ : pKₑ vaut 14 à 25 °C et 13 à 60 °C.

::: exemple Une même valeur, deux natures

1. Une solution a un pH de 6,8. À 25 °C, ½ pKₑ = 7 : comme 6,8 < 7, elle est acide.
2. À 60 °C, ½ pKₑ = 6,5 : comme 6,8 > 6,5, elle est basique.
3. L'eau pure vérifie [H₃O⁺] = [OH⁻] à toute température : à 60 °C elle est neutre, avec un pH de 6,5.

:::

::: piege
**Erreur : « pH inférieur à 7, donc acide », à toute température.** C'est tentant, car 7 est la valeur qu'on utilise le plus souvent ; mais elle ne vaut qu'à 25 °C. Le seuil est ½ pKₑ.
:::

::: verifie À toi : au-delà de 25 °C
À 80 °C, pKₑ = 12,6. Une solution a un pH de 6,3. Quelle est sa nature ?

---

Le seuil est ½ pKₑ = 6,3 : le pH est égal à ce seuil, la solution est neutre, bien que 6,3 soit inférieur à 7.
:::

::: retenir
Neutre : pH = ½ pKₑ ; acide : pH < ½ pKₑ ; basique : pH > ½ pKₑ.
:::

## 💥 L'acide fort

Des solutions de chlorure d'hydrogène de concentrations 5·10⁻³, 2·10⁻³ et 10⁻⁴ mol·L⁻¹ ont pour pH 2,30, 2,70 et 4,00 (mesures du manuel).
Quelle relation lie ces pH aux concentrations, et pourquoi ?

::: definition
**Monoacide fort** — Sa réaction avec l'eau est totale : HCl + H₂O → H₃O⁺ + Cl⁻. Dans la solution, les ions H₃O⁺ ont deux origines : cette réaction (yf = C) et l'ionisation propre de l'eau H₂O + H₂O ⇄ H₃O⁺ + OH⁻, qui fournit autant de H₃O⁺ que de OH⁻.
:::

| (mol·L⁻¹)    | HCl    | Cl⁻ | H₃O⁺           |
| ------------ | ------ | --- | -------------- |
| état initial | C      | 0   | 10^(−pKₑ/2)    |
| état final   | C − yf | yf  | 10⁻ᵖᴴ          |

Le tableau d'avancement volumique se lit ainsi : [H₃O⁺] = [OH⁻] + yf, avec [OH⁻] = 10^(pH − pKₑ) venant de l'eau. La réaction étant totale, yf = C, d'où la relation exacte :

$$C = 10^{-pH} - 10^{pH - pK_e}$$

::: exemple Simplifier en comparant les deux termes

1. Règle d'approximation : on néglige x devant y quand x / y ≤ 0,05.
2. Pour C = 10⁻⁴ mol·L⁻¹, pH 4,00 : le terme de l'eau vaut 10⁻¹⁰ et 10⁻ᵖᴴ vaut 10⁻⁴. Le rapport, 10⁻⁶, est bien inférieur à 0,05.
3. On écrit donc C = 10⁻ᵖᴴ, soit pH = −log C : on retrouve pH 4,00.
4. La condition générale 10^(2pH − pKₑ) ≤ 0,05 donne, à 25 °C, pH ≤ 6,35 : on retient pH < 6 environ.

:::

::: piege
**Erreur : écrire pH = −log C pour n'importe quel acide.** L'acide éthanoïque à 10⁻² mol·L⁻¹ donnerait pH 2,00, alors qu'on mesure 3,40. C'est tentant car la formule est courte ; mais elle suppose une réaction totale avec l'eau.
:::

::: verifie À toi : de C au pH
Quel est le pH, à 25 °C, d'une solution d'acide nitrique HNO₃ (fort) de concentration 8,0·10⁻³ mol·L⁻¹ ?

---

L'acide est fort et le pH sera bien inférieur à 6, les ions de l'eau sont donc négligeables : pH = −log (8,0·10⁻³) = 3 − 0,90 = 2,10.
:::

::: retenir
Monoacide fort avec pH < 6 : pH = −log C et C = 10⁻ᵖᴴ.
:::

## 🧴 La base forte

Des solutions d'hydroxyde de sodium de concentrations 10⁻², 5·10⁻³ et 2·10⁻⁴ mol·L⁻¹ ont pour pH 12,00, 11,70 et 10,30 (mesures du manuel).
Cette fois le pH croît avec C : quelle relation le décrit ?

::: definition
**Monobase forte** — Sa réaction dans l'eau est totale : NaOH → Na⁺ + OH⁻. Les ions OH⁻ viennent de la base (yf = C) et de l'eau, qui en fournit autant que de H₃O⁺, soit 10⁻ᵖᴴ. Donc 10^(pH − pKₑ) = 10⁻ᵖᴴ + C, d'où C = 10^(pH − pKₑ) − 10⁻ᵖᴴ.
:::

::: figure En fonction de −log C, le pH d'un acide fort monte et celui d'une base forte descend, à 25 °C
<svg viewBox="0 0 340 236"><title>pH en fonction de −log C : acide fort (droite 1) et base forte (droite 2) à 25 °C</title><line x1="50" y1="173" x2="310" y2="173" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="146" x2="310" y2="146" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="119" x2="310" y2="119" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="105.5" x2="310" y2="105.5" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="92" x2="310" y2="92" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="65" x2="310" y2="65" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="38" x2="310" y2="38" stroke="#e2e8f0" stroke-width="1"/><line x1="102" y1="200" x2="102" y2="24.5" stroke="#e2e8f0" stroke-width="1"/><line x1="154" y1="200" x2="154" y2="24.5" stroke="#e2e8f0" stroke-width="1"/><line x1="206" y1="200" x2="206" y2="24.5" stroke="#e2e8f0" stroke-width="1"/><line x1="258" y1="200" x2="258" y2="24.5" stroke="#e2e8f0" stroke-width="1"/><line x1="310" y1="200" x2="310" y2="24.5" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="200" x2="320" y2="200" stroke="#0f172a" stroke-width="1.6"/><line x1="50" y1="200" x2="50" y2="14" stroke="#0f172a" stroke-width="1.6"/><polygon points="326,200 318,196 318,204" fill="#0f172a"/><polygon points="50,8 46,16 54,16" fill="#0f172a"/><line x1="50" y1="200" x2="50" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="50" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="102" y1="200" x2="102" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="102" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="154" y1="200" x2="154" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="154" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="206" y1="200" x2="206" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="206" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="258" y1="200" x2="258" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="258" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="310" y1="200" x2="310" y2="204" stroke="#0f172a" stroke-width="1.2"/><text x="310" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="46" y1="173" x2="50" y2="173" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="177" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="46" y1="146" x2="50" y2="146" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="150" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="46" y1="119" x2="50" y2="119" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="123" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="46" y1="105.5" x2="50" y2="105.5" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="109.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="46" y1="92" x2="50" y2="92" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="46" y1="65" x2="50" y2="65" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="69" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="46" y1="38" x2="50" y2="38" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="42" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><polyline points="102,186.5 310,132.5" fill="none" stroke="#d97706" stroke-width="2.5"/><polyline points="102,24.5 310,78.5" fill="none" stroke="#2563eb" stroke-width="2.5"/><circle cx="102" cy="186.5" r="3.5" fill="#d97706"/><circle cx="102" cy="24.5" r="3.5" fill="#2563eb"/><circle cx="154" cy="173" r="3.5" fill="#d97706"/><circle cx="154" cy="38" r="3.5" fill="#2563eb"/><circle cx="206" cy="159.5" r="3.5" fill="#d97706"/><circle cx="206" cy="51.5" r="3.5" fill="#2563eb"/><circle cx="258" cy="146" r="3.5" fill="#d97706"/><circle cx="258" cy="65" r="3.5" fill="#2563eb"/><circle cx="310" cy="132.5" r="3.5" fill="#d97706"/><circle cx="310" cy="78.5" r="3.5" fill="#2563eb"/><text x="316" y="136.5" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(1)</text><text x="316" y="82.5" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(2)</text><text x="332" y="232" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−log C</text><text x="58" y="13" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pH</text></svg>
:::

La droite (1) est celle de l'acide fort, pH = −log C ; la droite (2) celle de la base forte, pH = 14 + log C.

::: exemple De la mesure à la formule

1. Solution de NaOH à 5·10⁻³ mol·L⁻¹, pH 11,70 : le terme de l'eau vaut 10^(−11,70) = 2·10⁻¹² et 10^(pH − 14) vaut 5·10⁻³.
2. Le rapport est très inférieur à 0,05 : on néglige les ions de l'eau et C = 10^(pH − pKₑ).
3. En passant au logarithme : pH = pKₑ + log C = 14 − 2,30 = 11,70.
4. La condition 10^(pKₑ − 2pH) ≤ 0,05 donne pH ≥ 7,65 à 25 °C : on retient pH > 8.

:::

::: piege
**Erreur : calculer −log C pour une base.** Pour NaOH à 5·10⁻³ mol·L⁻¹, on obtient 2,30, une solution « acide ». C'est tentant car la formule de l'acide fort s'apprend en premier ; mais ici c'est [OH⁻] qui vaut C.
:::

::: verifie À toi : du pH à C
Une solution de potasse KOH (base forte) a un pH de 10,70 à 25 °C. Quelle est sa concentration ?

---

Le pH dépasse 8, l'eau est négligeable : C = 10^(pH − 14) = 10^(−3,30) = 5,0·10⁻⁴ mol·L⁻¹.
:::

::: retenir
Monobase forte avec pH > 8 : pH = pKₑ + log C et C = 10^(pH − pKₑ).
:::

## 💧 Préparer et diluer

On a un flacon de solution mère et on veut une solution dix fois moins concentrée.
Que devient alors le pH d'un acide fort ou d'une base forte ?

::: definition
**Dilution n fois** — On prélève un volume V de solution mère à la pipette jaugée, on le verse dans une fiole jaugée de volume n·V et on complète à l'eau distillée. La quantité de soluté est conservée : C′ = C / n.
:::

| dilution n fois | pH de départ | pH d'arrivée |
| --------------- | ------------ | ------------ |
| acide fort      | −log C       | pH + log n   |
| base forte      | pKₑ + log C  | pH − log n   |

Les deux lignes tiennent tant que les conditions pH < 6 (acide) ou pH > 8 (base) restent vraies.

::: exemple Préparer une solution diluée

1. On part d'acide chlorhydrique de pH 1,30 et on veut 100 mL de solution de pH 2,30.
2. Le pH doit monter de 1 : log n = 1, donc n = 10.
3. On prélève V = 100 / 10 = 10 mL à la pipette jaugée, qu'on complète à 100 mL dans une fiole jaugée.

:::

::: piege
**Erreur : croire qu'une dilution très poussée rend un acide basique.** En diluant 10⁶ fois un acide de pH 3, on annonce pH 9. C'est tentant avec « pH + log n » ; mais à partir de pH 6 l'eau n'est plus négligeable : le pH se rapproche de 7 sans le franchir.
:::

::: verifie À toi : diluer une base
Une solution de soude de pH 11,5 est diluée 100 fois. Quel est le nouveau pH ?

---

C est divisée par 100 : le pH d'une base forte baisse de log 100 = 2, soit 9,5. Ce pH dépasse 8, la relation reste valable.
:::

::: retenir
Dilution n fois : pH + log n (acide fort), pH − log n (base forte), dans le domaine de validité.
:::

## 🐢 L'acide faible faiblement ionisé

Une solution d'acide éthanoïque à 10⁻² mol·L⁻¹ a un pH de 3,40, et non 2,00.
Comment calculer le pH d'un acide qui réagit peu avec l'eau ?

::: propriete
**Acide faible faiblement ionisé (τ_f < 0,05)** — Relations admises dans ce chapitre : pH = ½ (pKₐ − log C), soit C = 10^(pKₐ − 2pH). Conditions : pH < 6 et τ_f < 0,05, où τ_f = [H₃O⁺] / C. Dans ce domaine, τ_f vaut aussi à peu près 10^(pH − pKₐ).
:::

| acide (pKₐ)          | C (mol·L⁻¹) | pH calculé | τ_f ≈ 10^(pH − pKₐ) |
| -------------------- | ----------- | ---------- | ------------------- |
| éthanoïque (4,8)     | 10⁻²        | 3,40       | 0,040               |
| hypochloreux (7,5)   | 10⁻²        | 4,75       | 0,0018              |

À même concentration, le pKₐ le plus grand donne le pH le plus haut : l'acide est plus faible.

::: exemple Calculer puis contrôler

1. Acide hypochloreux HClO, C = 2·10⁻² mol·L⁻¹, pKₐ = 7,5.
2. pH = ½ (7,5 + 1,70) = 4,60, car −log (2·10⁻²) = 1,70.
3. Contrôle : pH < 6, et τ_f = 10^(−4,60) / 2·10⁻² = 1,3·10⁻³ < 0,05. La relation est utilisable.

:::

::: piege
**Erreur : traiter un acide faible comme un acide fort.** Pour HClO à 2·10⁻² mol·L⁻¹, pH = −log C donne 1,70 au lieu de 4,60. C'est tentant quand on a la concentration sous les yeux ; mais l'acide faible garde presque toutes ses molécules.
:::

::: verifie À toi : l'acide nitreux
pKₐ(HNO₂/NO₂⁻) = 3,3. Peut-on utiliser la relation pour une solution d'acide nitreux à 0,10 mol·L⁻¹ ?

---

Le calcul donne pH = ½ (3,3 + 1,0) = 2,15. Contrôle : τ_f = 10^(2,15 − 3,3) = 0,07, supérieur à 0,05 : la relation n'est pas applicable ici, malgré un calcul qui aboutit.
:::

::: retenir
Acide faible faiblement ionisé : pH = ½ (pKₐ − log C) ; toujours contrôler τ_f < 0,05.
:::

## 🧲 La base faible faiblement ionisée

Une solution d'ammoniac est basique, mais son pH reste très en dessous de celui de la soude de même concentration.
Comment calculer ce pH ?

::: propriete
**Base faible faiblement ionisée (τ_f < 0,05)** — Relations admises : pH = ½ (pKₑ + pKₐ + log C), soit C = 10^(2pH − pKₑ − pKₐ), où pKₐ est celui du couple BH⁺/B. Conditions : pH > 8 et τ_f < 0,05, avec τ_f = [OH⁻] / C, à peu près égal à 10^(pKₐ − pH).
:::

| base à 10⁻² mol·L⁻¹, à 25 °C | relation                    | pH    |
| ---------------------------- | --------------------------- | ----- |
| hydroxyde de sodium (forte)  | pKₑ + log C                 | 12,00 |
| ammoniac (pKₐ = 9,25)        | ½ (pKₑ + pKₐ + log C)       | 10,63 |

À concentration égale, la base faible donne moins d'ions OH⁻ : son pH est plus bas.

::: exemple Du pH à la concentration

1. Une solution d'ammoniac NH₃ a un pH de 10,90 à 25 °C.
2. C = 10^(2 × 10,90 − 14 − 9,25) = 10^(−1,45) = 3,5·10⁻² mol·L⁻¹.
3. Contrôle : pH > 8 et τ_f = 10^(9,25 − 10,90) = 0,022 < 0,05 : le résultat est recevable.

:::

::: piege
**Erreur : reprendre la relation de l'acide faible.** Pour l'ammoniac à 10⁻² mol·L⁻¹, ½ (9,25 + 2) = 5,6 annonce une solution acide. C'est tentant car le même pKₐ figure dans les deux relations ; mais celle de la base ajoute pKₑ et prend +log C.
:::

::: verifie À toi : l'ion hypochlorite
pKₐ(HClO/ClO⁻) = 7,5. Quel est le pH d'une solution de base ClO⁻ à 2·10⁻² mol·L⁻¹, à 25 °C ?

---

pH = ½ (14 + 7,5 − 1,70) = 9,90. Contrôle : τ_f = 10^(7,5 − 9,9) = 0,004 < 0,05 et pH > 8, la relation est utilisable.
:::

::: retenir
Base faible faiblement ionisée : pH = ½ (pKₑ + pKₐ + log C) ; contrôler τ_f < 0,05.
:::

> 🏆 Tu sais passer d'un pH à une concentration et dire à quelles conditions chaque relation est vraie. Le chapitre suivant exploite ces pH au cours d'un dosage.
