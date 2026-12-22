# 🧪 Le pH des solutions aqueuses

> 💡 « Sur une bouteille d'eau, un flacon de shampooing ou une boîte de médicament, un petit nombre dit si le contenu est acide ou basique. »

Ce chapitre explique ce nombre, le **pH**. Tu sais déjà, à 25 °C, que dans toute solution aqueuse [H₃O⁺] × [OH⁻] = 10⁻¹⁴, et qu'un électrolyte fort est entièrement dissocié ou ionisé. Sauf indication contraire, la température est de 25 °C dans tout le chapitre.

## 🏷️ Le pH, un nombre à la place d'une puissance de dix

Deux solutions acides contiennent l'une [H₃O⁺] = 0,001 mol·L⁻¹, l'autre [H₃O⁺] = 0,00001 mol·L⁻¹. Compter les zéros fatigue vite.
Peut-on dire la même chose avec un seul petit nombre ?

::: definition
**pH** (« potentiel d'hydrogène ») : grandeur sans unité, exprimée par un nombre positif, liée à la concentration des ions hydronium H₃O⁺ d'une solution aqueuse. La notion a été introduite en 1909 par le chimiste danois Sørensen. Elle est définie par :

$$ [H₃O⁺] = 10⁻ᵖᴴ $$

avec [H₃O⁺] en mol·L⁻¹.
:::

| [H₃O⁺] (mol·L⁻¹) | 10⁻³ | 10⁻⁵ | 10⁻⁹ |
| ---------------- | ---- | ---- | ---- |
| pH               | 3    | 5    | 9    |

Chaque colonne montre la même chose : le pH est l'exposant de 10 changé de signe. Quand le pH augmente, [H₃O⁺] diminue : les deux varient en **sens inverse**.

::: exemple Lire la relation dans les deux sens

1. La première solution a [H₃O⁺] = 10⁻³ mol·L⁻¹ : on compare à 10⁻ᵖᴴ, donc pH = 3.
2. La seconde a [H₃O⁺] = 10⁻⁵ mol·L⁻¹ : son pH vaut 5. Elle contient, à volume égal, 100 fois moins d'ions H₃O⁺.
3. Une autre solution a un pH de 5,7. Par la définition, [H₃O⁺] = 10⁻⁵·⁷ mol·L⁻¹.
4. On donne 10⁰·³ = 2 : 10⁻⁵·⁷ = 10⁰·³ × 10⁻⁶, donc [H₃O⁺] = 2 × 10⁻⁶ mol·L⁻¹ (10⁰·³ se lit « 10 puissance 0,3 » et s'écrit aussi 10^(0,3)).

:::

::: piege
**Erreur : écrire pH = −3 pour [H₃O⁺] = 10⁻³ mol·L⁻¹.** On recopie l'exposant avec son signe. Or la relation contient déjà un signe moins : 10⁻³ = 10⁻ᵖᴴ donne pH = 3.
:::

::: propriete
**Domaine d'utilisation.** On utilise cette relation pour une solution dont la concentration C en acide ou en base dissous est comprise entre 10⁻⁶ et 10⁻² mol·L⁻¹. C'est C qui doit être dans ce domaine, et non [H₃O⁺] : une soude à 10⁻³ mol·L⁻¹ a [H₃O⁺] = 10⁻¹¹ mol·L⁻¹ et un pH de 11.
Cas limite : un acide chlorhydrique à 10⁻⁸ mol·L⁻¹ n'a pas un pH de 8. Les ions H₃O⁺ de l'eau ne sont plus négligeables : un acide, même très dilué, ne devient pas basique.
:::

::: verifie
Une solution a un pH de 4,4. Écris [H₃O⁺], puis calcule-la avec 10⁰·⁶ = 4.

---

[H₃O⁺] = 10⁻⁴·⁴ mol·L⁻¹ par la définition. Comme 10⁻⁴·⁴ = 10⁰·⁶ × 10⁻⁵, on obtient 4 × 10⁻⁵ mol·L⁻¹.
:::

::: retenir
[H₃O⁺] = 10⁻ᵖᴴ, pour une solution de concentration C entre 10⁻⁶ et 10⁻² mol·L⁻¹ ; pH et [H₃O⁺] varient en sens inverse.
:::

## 🧮 Du pH aux concentrations de tous les ions

Un flacon contient une solution de soude (hydroxyde de sodium NaOH) de pH 11,3. On veut connaître la concentration de soude qu'il a fallu préparer.
La définition du pH ne parle que de H₃O⁺ : comment atteindre les ions OH⁻ et Na⁺ ?

::: methode
**Partir du pH d'un acide fort ou d'une base forte.**

1. Calculer [H₃O⁺] = 10⁻ᵖᴴ.
2. Calculer [OH⁻] = 10⁻¹⁴ / [H₃O⁺].
3. Relier à la concentration C avec l'équation : pour HCl ou HNO₃, [H₃O⁺] = C ; pour NaOH ou KOH, [OH⁻] = C. Pour H₂SO₄, [H₃O⁺] = 2C ; pour Ca(OH)₂, [OH⁻] = 2C.
4. L'ion spectateur (Cl⁻, NO₃⁻, Na⁺, K⁺, SO₄²⁻, Ca²⁺) a pour concentration C.

Les ions apportés par l'eau elle-même sont alors négligeables.
:::

::: exemple La solution de soude de pH 11,3, avec 10⁰·⁷ = 5

1. [H₃O⁺] = 10⁻¹¹·³ = 10⁰·⁷ × 10⁻¹² = 5 × 10⁻¹² mol·L⁻¹, par la définition.
2. [OH⁻] = 10⁻¹⁴ / (5 × 10⁻¹²) = 2 × 10⁻³ mol·L⁻¹, par le produit des concentrations.
3. NaOH → Na⁺ + OH⁻, électrolyte fort : [Na⁺] = [OH⁻] = 2 × 10⁻³ mol·L⁻¹.
4. La concentration de la solution est donc C = 2 × 10⁻³ mol·L⁻¹.

:::

::: piege
**Erreur : écrire [OH⁻] = 10⁻ᵖᴴ.** On applique la formule à l'ion qui vient du soluté. Ici cela donnerait [OH⁻] = 5 × 10⁻¹² mol·L⁻¹, presque aucun ion OH⁻ dans de la soude ! La relation 10⁻ᵖᴴ donne [H₃O⁺], et lui seul.
:::

::: verifie
Une solution d'acide nitrique HNO₃ (électrolyte fort) a pour concentration 10⁻⁵ mol·L⁻¹. Donne son pH et [OH⁻].

---

HNO₃ + H₂O → H₃O⁺ + NO₃⁻, donc [H₃O⁺] = C = 10⁻⁵ mol·L⁻¹ et pH = 5. Puis [OH⁻] = 10⁻¹⁴ / 10⁻⁵ = 10⁻⁹ mol·L⁻¹.
:::

::: retenir
pH → [H₃O⁺] → [OH⁻] = 10⁻¹⁴ / [H₃O⁺] ; pour un électrolyte fort, l'équation relie ces valeurs à la concentration C.
:::

## 📏 Mesurer le pH : papier pH ou pH-mètre

Goûter une solution pour savoir si elle est acide est imprécis et dangereux : beaucoup de solutions sont toxiques.
Comment trouver le pH sans risque, et avec quelle précision ?

::: definition
**Papier pH** — Papier qui prend une teinte selon le pH ; on la compare à la gamme de couleurs témoins de la boîte. La valeur est estimée à 0,5 ou à 1 unité près.
**pH-mètre** — Appareil muni d'une sonde (deux électrodes) reliée à un dispositif électronique ; il mesure le pH à 0,1 ou à 0,01 près.
:::

::: figure La méthode à la touche : une goutte sur le papier, puis la teinte comparée à la gamme témoin (couleurs d'illustration)
<svg viewBox="0 0 340 210"><title>Méthode à la touche : une baguette dépose une goutte sur un morceau de papier pH posé dans un verre de montre, à côté de la gamme témoin</title>
<path d="M30 130 Q100 190 170 130" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<rect x="72" y="140" width="56" height="14" rx="2" fill="#facc15" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="100" cy="147" r="5" fill="#fb923c" stroke="#0f172a" stroke-width="1"/>
<path d="M160 40 L106 130" stroke="#94a3b8" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M102 134 Q96 144 101 144 Q108 143 102 134 Z" fill="#fb923c" stroke="#0f172a" stroke-width="1"/>
<rect x="240" y="36" width="34" height="22" fill="#dc2626" stroke="#0f172a" stroke-width="1.2"/>
<text x="292" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text>
<rect x="240" y="64" width="34" height="22" fill="#fb923c" stroke="#0f172a" stroke-width="1.2"/>
<text x="292" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text>
<rect x="240" y="92" width="34" height="22" fill="#facc15" stroke="#0f172a" stroke-width="1.2"/>
<text x="292" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text>
<rect x="240" y="120" width="34" height="22" fill="#16a34a" stroke="#0f172a" stroke-width="1.2"/>
<text x="292" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text>
<rect x="240" y="148" width="34" height="22" fill="#2563eb" stroke="#0f172a" stroke-width="1.2"/>
<text x="292" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text>
<text x="170" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">baguette</text>
<text x="100" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">verre de montre</text>
<text x="100" y="120" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">papier pH</text>
<text x="268" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">gamme témoin</text>
<text x="268" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(pH)</text>
</svg>
:::

Dans la figure, la goutte apportée par la baguette colore le papier ; le nombre lu à côté de la teinte la plus proche est le pH estimé. On pose un morceau de papier propre dans le verre de montre, et on rince puis essuie la baguette avant de passer à une autre solution.

::: exemple Mesurer le pH d'un jus d'orange au pH-mètre

1. Étalonner : plonger la sonde dans une solution étalon de pH connu et régler l'appareil sur cette valeur.
2. Retirer la sonde et la rincer à l'eau distillée, pour ne pas transporter de l'étalon dans le jus.
3. Plonger la sonde dans le jus : la partie sensible doit être entièrement immergée, sans toucher les parois.
4. Attendre que l'affichage se stabilise, puis relever la valeur.

:::

::: piege
**Erreur : noter « pH = 3,57 » avec du papier pH.** Une valeur au centième paraît sérieuse. Mais des teintes voisines ne permettent qu'une estimation, par exemple « pH voisin de 4 ».
:::

::: verifie
Un technicien doit suivre un lait dont le pH normal va de 6,3 à 6,7. Papier pH ou pH-mètre ?

---

Le pH-mètre : l'intervalle n'a que 0,4 unité de large, et le papier pH, précis à 0,5 ou 1 unité, ne peut pas le contrôler.
:::

::: retenir
Papier pH : rapide, à 0,5 ou 1 unité près ; pH-mètre étalonné et sonde rincée : à 0,1 ou 0,01 près.
:::

## 🎚️ L'échelle de pH : acide, neutre ou basique

Une étiquette indique pH 2,6 pour un jus de citron et pH 8,7 pour une eau de Javel.
Que disent ces nombres sur chaque liquide ?

::: propriete
**Échelle de pH à 25 °C.**

- pH < 7 : solution **acide**, [H₃O⁺] > [OH⁻] ;
- pH = 7 : solution **neutre**, [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ ;
- pH > 7 : solution **basique**, [OH⁻] > [H₃O⁺].

Le pH diminue quand l'acidité augmente ; il augmente quand la basicité augmente.
:::

::: figure L'échelle de pH à 25 °C : la neutralité est à 7, l'acidité croît vers la gauche et la basicité vers la droite
<svg viewBox="0 0 340 170"><title>Échelle de pH à 25 degrés Celsius : solutions acides à gauche de 7, basiques à droite</title>
<rect x="30" y="70" width="140" height="22" fill="#fca5a5"/>
<rect x="170" y="70" width="140" height="22" fill="#93c5fd"/>
<rect x="30" y="70" width="280" height="22" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M170 56 V100" stroke="#0f172a" stroke-width="2.5"/>
<path d="M30 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="30" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text>
<path d="M70 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="70" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text>
<path d="M110 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="110" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text>
<path d="M150 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="150" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text>
<path d="M170 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="170" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text>
<path d="M190 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="190" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text>
<path d="M230 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="230" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text>
<path d="M270 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="270" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text>
<path d="M310 92 V98" stroke="#0f172a" stroke-width="1.2"/>
<text x="310" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14</text>
<text x="170" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">neutre</text>
<text x="94.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">acides</text>
<text x="246.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">basiques</text>
<path d="M150 134 H44" stroke="#dc2626" stroke-width="2.5" fill="none"/><polygon points="34,134 46,127 46,141" fill="#dc2626"/>
<path d="M190 134 H296" stroke="#2563eb" stroke-width="2.5" fill="none"/><polygon points="306,134 294,127 294,141" fill="#2563eb"/>
<text x="92" y="158" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">acidité croissante</text>
<text x="248" y="158" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">basicité croissante</text>
</svg>
:::

Sur la figure, aller vers la gauche, c'est augmenter [H₃O⁺] ; aller vers la droite, c'est augmenter [OH⁻].

::: exemple Classer cinq produits courants (valeurs du manuel)

| Produit | jus de citron | Coca-cola | aspirine | shampooing | eau de Javel |
| ------- | ------------- | --------- | -------- | ---------- | ------------ |
| pH      | 2,6           | 3,1       | 4,5      | 5,5        | 8,7          |

1. Les quatre premiers pH sont inférieurs à 7 : ces produits sont acides.
2. L'eau de Javel a un pH supérieur à 7 : elle est basique.
3. L'acidité croît quand le pH diminue : shampooing < aspirine < Coca-cola < jus de citron.

:::

::: piege
**Erreur : croire qu'un grand pH signale une solution très acide.** On pense « plus le nombre est grand, plus il y a d'acide ». C'est l'inverse : un grand pH correspond à très peu d'ions H₃O⁺.
:::

::: verifie
Un vinaigre a un pH de 3 et un lait de magnésie un pH de 10. Donne la nature de chacun et dis lequel a la plus grande concentration en ions H₃O⁺.

---

Le vinaigre (pH < 7) est acide, le lait de magnésie (pH > 7) est basique. Le vinaigre, de plus petit pH, a la plus grande concentration en ions H₃O⁺.
:::

::: retenir
À 25 °C : pH < 7 acide, pH = 7 neutre, pH > 7 basique.
:::

## 💧 Diluer : le pH se rapproche de 7

On verse de l'eau distillée dans un bécher d'acide chlorhydrique à 10⁻² mol·L⁻¹ équipé d'un pH-mètre : l'affichage, parti de 2, monte peu à peu.
Jusqu'où peut-il monter ?

::: propriete
**Effet d'une dilution.** Diluer un acide fait **augmenter** son pH, qui reste inférieur à 7. Diluer une base fait **diminuer** son pH, qui reste supérieur à 7. En diluant beaucoup, le pH tend vers 7.

Pour un acide fort ou une base forte, dans le domaine d'utilisation, diluer 10 fois change le pH d'une unité.
:::

::: figure Dilutions successives au dixième : la courbe de l'acide monte, celle de la base descend, et les deux se tassent vers 7
<svg viewBox="0 0 340 260"><title>pH d’un acide et d’une base forts au cours de dilutions successives par dix : les deux courbes se rapprochent de 7</title>
<path d="M50 215 H330 M50 215 V25" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M46 189 H50" stroke="#0f172a" stroke-width="1.4"/>
<text x="38" y="193" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text>
<path d="M46 124 H50" stroke="#0f172a" stroke-width="1.4"/>
<text x="38" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text>
<path d="M46 59 H50" stroke="#0f172a" stroke-width="1.4"/>
<text x="38" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text>
<path d="M50 124 H330" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4"/>
<path d="M50 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="50" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text>
<path d="M88 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="88" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text>
<path d="M126 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="126" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text>
<path d="M164 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="164" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text>
<path d="M202 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="202" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text>
<path d="M240 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="240" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text>
<path d="M278 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="278" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text>
<path d="M316 215 V219" stroke="#0f172a" stroke-width="1.2"/>
<text x="316" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text>
<polyline points="50,189.0 88,176.0 126,163.0 164,150.0 202,137.1 240,126.7 278,124.3 316,124.0" fill="none" stroke="#dc2626" stroke-width="2.5"/>
<circle cx="50" cy="189.0" r="3.5" fill="#dc2626"/>
<circle cx="88" cy="176.0" r="3.5" fill="#dc2626"/>
<circle cx="126" cy="163.0" r="3.5" fill="#dc2626"/>
<circle cx="164" cy="150.0" r="3.5" fill="#dc2626"/>
<circle cx="202" cy="137.1" r="3.5" fill="#dc2626"/>
<circle cx="240" cy="126.7" r="3.5" fill="#dc2626"/>
<circle cx="278" cy="124.3" r="3.5" fill="#dc2626"/>
<circle cx="316" cy="124.0" r="3.5" fill="#dc2626"/>
<polyline points="50,59.0 88,72.0 126,85.0 164,98.0 202,110.9 240,121.3 278,123.7 316,124.0" fill="none" stroke="#2563eb" stroke-width="2.5"/>
<circle cx="50" cy="59.0" r="3.5" fill="#2563eb"/>
<circle cx="88" cy="72.0" r="3.5" fill="#2563eb"/>
<circle cx="126" cy="85.0" r="3.5" fill="#2563eb"/>
<circle cx="164" cy="98.0" r="3.5" fill="#2563eb"/>
<circle cx="202" cy="110.9" r="3.5" fill="#2563eb"/>
<circle cx="240" cy="121.3" r="3.5" fill="#2563eb"/>
<circle cx="278" cy="123.7" r="3.5" fill="#2563eb"/>
<circle cx="316" cy="124.0" r="3.5" fill="#2563eb"/>
<text x="56" y="19" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text>
<text x="112" y="61" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">base</text>
<text x="112" y="193" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">acide</text>
<text x="190" y="256" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">nombre de dilutions au dixième</text>
</svg>
:::

Les premiers points avancent d'une unité de pH par dilution ; près de la droite pH = 7, les courbes s'aplatissent sans la traverser.

::: exemple Préparer 100 mL d'un acide de pH 4 à partir d'un acide chlorhydrique de pH 2

1. Concentration de départ : [H₃O⁺] = 10⁻² mol·L⁻¹ ; concentration visée : 10⁻⁴ mol·L⁻¹.
2. L'eau n'apporte pas d'acide : la quantité de H₃O⁺ se conserve, C₁ × V₁ = C₂ × V₂.
3. V₁ = 10⁻⁴ × 100 / 10⁻² = 1 mL.
4. On complète à 100 mL avec de l'eau distillée : on a dilué 100 fois et le pH a monté de 2 unités.

:::

::: piege
**Erreur : croire qu'un acide dilué 10⁶ fois atteint pH 8.** On ajoute une unité à chaque dilution sans s'arrêter. Mais l'eau ne peut pas rendre basique un acide : près de 7, la règle « une unité » ne s'applique plus.
:::

::: verifie
On dilue 10 fois une solution de soude de pH 11. Quel est le nouveau pH ?

---

La base diluée voit son pH diminuer d'une unité : [OH⁻] passe de 10⁻³ à 10⁻⁴ mol·L⁻¹, [H₃O⁺] devient 10⁻¹⁰ mol·L⁻¹, donc pH = 10.
:::

::: retenir
Diluer rapproche le pH de 7 sans le franchir ; on prépare la dilution avec C₁ × V₁ = C₂ × V₂.
:::

## 🌱 Agir sur le pH avec un acide ou une base

Un agriculteur veut planter des fraisiers, qui poussent bien sur un sol de pH compris entre 5,1 et 6,2. Son sol, trop acide, a un pH de 4,5.
Que peut-il répandre pour corriger le sol ?

::: propriete
Les ions H₃O⁺ et OH⁻ se neutralisent :

$$ H₃O⁺ + OH⁻ → 2 H₂O $$

Apporter des ions OH⁻ consomme des ions H₃O⁺ : le pH **monte**. Apporter des ions H₃O⁺ consomme des ions OH⁻ : le pH **baisse**.
:::

::: exemple Corriger le sol des fraisiers

1. Le sol est trop acide : il faut retirer des ions H₃O⁺.
2. On répand de la chaux éteinte Ca(OH)₂, qui libère des ions OH⁻ : Ca(OH)₂ → Ca²⁺ + 2 OH⁻.
3. Les ions OH⁻ neutralisent des ions H₃O⁺ : [H₃O⁺] diminue et le pH monte vers l'intervalle 5,1 – 6,2.
4. Pour un sol trop basique, on ferait l'inverse avec un terreau acide.

:::

::: piege
**Erreur : répandre un terreau acide sur un sol déjà trop acide.** On veut « faire quelque chose au pH » sans regarder le sens. Un apport acide ajoute des ions H₃O⁺ : le pH baisse encore.
:::

::: verifie
L'estomac est très acide. Un antiacide contient de l'hydroxyde d'aluminium, qui apporte des ions OH⁻. Comment évolue le pH du suc gastrique ?

---

Les ions OH⁻ neutralisent des ions H₃O⁺ (H₃O⁺ + OH⁻ → 2 H₂O) : [H₃O⁺] diminue et le pH monte, l'acidité est réduite.
:::

::: retenir
H₃O⁺ + OH⁻ → 2 H₂O : une base fait monter le pH, un acide le fait baisser.
:::

## 🫗 Le pH d'un mélange de deux solutions de même nature

On mélange 100 mL d'acide chlorhydrique de pH 3 et 100 mL d'acide nitrique de pH 2,4.
Le pH du mélange est-il la moyenne, 2,7 ?

::: figure Les deux acides forts sont réunis dans un seul bécher : les quantités d'ions s'ajoutent, et les volumes aussi
<svg viewBox="0 0 340 200"><title>Deux béchers de 100 mL, acide chlorhydrique et acide nitrique, versés dans un grand bécher de 200 mL</title>
<rect x="14" y="100" width="70" height="40" fill="#fecaca"/>
<path d="M14 40 V140 H84 V40" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<text x="49.0" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">100 mL</text>
<text x="49.0" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl</text>
<text x="49.0" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH = 3</text>
<text x="100" y="100" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text>
<rect x="116" y="100" width="70" height="40" fill="#fca5a5"/>
<path d="M116 40 V140 H186 V40" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<text x="151.0" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">100 mL</text>
<text x="151.0" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HNO₃</text>
<text x="151.0" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH = 2,4</text>
<path d="M196 95 H226" stroke="#0f172a" stroke-width="2.5"/><polygon points="236,95 224,88 224,102" fill="#0f172a"/>
<rect x="246" y="70" width="80" height="70" fill="#fcb5b5"/>
<path d="M246 40 V140 H326 V40" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<text x="286.0" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">200 mL</text>
<text x="286.0" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">mélange</text>
<text x="286.0" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH = ?</text>
</svg>
:::

::: methode
**Deux acides forts, ou deux bases fortes.**

1. Pour chaque solution, calculer la quantité d'ions : n = concentration × volume.
2. Additionner les quantités d'un même ion.
3. Diviser par le volume total.
4. Revenir au pH avec la puissance de 10 donnée.
5. Contrôler la **neutralité électrique** : la solution contient autant de charges positives que de charges négatives.

:::

::: exemple Le mélange des deux acides, avec 10⁰·⁶ = 4 et 10⁰·⁴ = 2,5

1. HCl : [H₃O⁺] = 10⁻³ mol·L⁻¹, soit n₁ = 10⁻³ × 0,100 = 10⁻⁴ mol.
2. HNO₃ : [H₃O⁺] = 10⁻²·⁴ = 4 × 10⁻³ mol·L⁻¹, soit n₂ = 4 × 10⁻⁴ mol.
3. Total : 5 × 10⁻⁴ mol de H₃O⁺ dans 0,200 L, soit 2,5 × 10⁻³ mol·L⁻¹ = 10⁻²·⁶ : pH = 2,6.
4. Charges : [Cl⁻] = 10⁻⁴ / 0,200 = 5 × 10⁻⁴ et [NO₃⁻] = 4 × 10⁻⁴ / 0,200 = 2 × 10⁻³ mol·L⁻¹ ; leur somme vaut bien 2,5 × 10⁻³.

:::

::: piege
**Erreur : faire la moyenne des pH.** (3 + 2,4) / 2 = 2,7 est tentant, mais ce n'est pas le pH obtenu (2,6). Le pH est un exposant : ce sont les quantités d'ions qui s'ajoutent.
:::

::: verifie
On mélange 100 mL d'acide chlorhydrique de pH 2,3 et 300 mL d'acide nitrique de pH 3. Calcule le pH avec 10⁰·⁷ = 5 et 10⁰·³ = 2.

---

[H₃O⁺] vaut 10⁻²·³ = 5 × 10⁻³ puis 10⁻³ mol·L⁻¹. n = 5 × 10⁻⁴ + 3 × 10⁻⁴ = 8 × 10⁻⁴ mol dans 0,400 L, soit 2 × 10⁻³ mol·L⁻¹ = 10⁻²·⁷ : pH = 2,7.
:::

::: retenir
Mélange de même nature : quantités d'ions additionnées, divisées par le volume total ; jamais de moyenne des pH.
:::

> 🏆 Tu sais maintenant définir, mesurer, calculer et faire varier un pH. Au chapitre suivant, il t'aidera à comparer la force des acides et des bases.
