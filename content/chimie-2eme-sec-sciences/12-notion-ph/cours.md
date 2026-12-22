# 🌈 Notion de pH — un seul nombre pour dire l'acidité

> 💡 «Une eau minérale, un gel, un détartrant : sur chaque étiquette, un seul nombre suffit à dire si le produit est acide, neutre ou basique.»

Les étiquettes des produits alimentaires, pharmaceutiques et d'hygiène indiquent souvent un pH à côté de leur composition. Huit notions te disent ce que signifie ce nombre : sa définition, le passage du pH aux molarités des ions H₃O⁺ et OH⁻, sa mesure, l'effet d'une dilution, l'échelle de pH, le pH des solutions de la vie courante, la variation du pH au cours d'une réaction et le pH d'un mélange. On suppose acquis, du chapitre précédent, la relation [H₃O⁺] × [OH⁻] = 10⁻¹⁴ à 25 °C et le classement d'une solution en acide ([H₃O⁺] > [OH⁻]), basique ([H₃O⁺] < [OH⁻]) ou neutre ([H₃O⁺] = [OH⁻]) ; on suppose aussi que HCl, HNO₃, NaOH et KOH sont totalement ionisés dans l'eau, que n = C × V, et que 10ᵃ / 10ᵇ = 10ᵃ⁻ᵇ.

## 🏷️ Le pH : un nombre qui dit la molarité des ions H₃O⁺

Sur l'étiquette d'une eau minérale, sous la liste des ions (calcium 35 mg/L, bicarbonates 170 mg/L…), on lit « pH 7,5 » ; un gel dermatologique annonce « pH 5,5 ». Ce nombre n'a pas d'unité et ce n'est pas une masse par litre.
Que signifie-t-il ?

::: definition
**pH** — Grandeur exprimée par un nombre positif, liée à la molarité des ions hydronium H₃O⁺ d'une solution aqueuse ; elle a été introduite par le chimiste danois **Sørensen**. Le pH permet de caractériser l'acidité ou la basicité d'une solution. Il est défini par la relation :

$$ [H₃O⁺] = 10⁻ᵖᴴ $$

avec [H₃O⁺] en mol·L⁻¹. Cette relation n'est valable que pour des solutions de concentrations molaires comprises entre 10⁻⁶ mol·L⁻¹ et 5 × 10⁻² mol·L⁻¹ : c'est la concentration C de l'acide ou de la base dissous qui doit être dans ce domaine, et non la molarité [H₃O⁺] elle-même.
:::

| [H₃O⁺] (mol·L⁻¹) | 10⁻² | 10⁻³ | 10⁻⁷ | 10⁻¹¹ |
| ---------------- | ---- | ---- | ---- | ----- |
| pH               | 2    | 3    | 7    | 11    |

Dans chaque colonne, le pH est l'exposant de 10 changé de signe : c'est pourquoi c'est un nombre positif, et un nombre commode à la place de 10⁻¹¹.

::: exemple Le pH d'une solution d'acide chlorhydrique à 10⁻² mol·L⁻¹
1. HCl est totalement ionisé dans l'eau : HCl + H₂O → H₃O⁺ + Cl⁻. Chaque HCl dissous donne un ion H₃O⁺, donc [H₃O⁺] = C = 10⁻² mol·L⁻¹.
2. On écrit cette molarité sous la forme 10⁻ᵖᴴ : 10⁻² = 10⁻ᵖᴴ, donc pH = 2.
3. On vérifie le domaine : la concentration de l'acide, 10⁻² mol·L⁻¹, est comprise entre 10⁻⁶ et 5 × 10⁻² mol·L⁻¹, la relation s'applique.
4. Dans l'autre sens, l'eau minérale de pH 7,5 a [H₃O⁺] = 10⁻⁷·⁵ mol·L⁻¹ : un pH n'est pas forcément entier.

:::

::: piege
**Erreur : écrire pH = −2, ou lire pH = 2 comme [H₃O⁺] = 10² mol·L⁻¹.** On recopie l'exposant de 10⁻² avec son signe, ou l'on oublie le signe moins de la relation. Mais le pH est l'opposé de l'exposant : il est positif, et une molarité de 10² mol·L⁻¹, soit 100 mol·L⁻¹, n'existe dans aucune solution. [H₃O⁺] = 10⁻² mol·L⁻¹ donne pH = 2.
:::

::: propriete
**Lire un pH.** Si [H₃O⁺] = 10⁻ⁿ mol·L⁻¹, alors pH = n ; inversement, un pH égal à n donne [H₃O⁺] = 10⁻ⁿ mol·L⁻¹, que n soit entier (pH 3) ou non (pH 5,5).
Cas limite : hors du domaine de validité, la relation ne s'applique plus. Une solution d'acide chlorhydrique à 10⁻⁸ mol·L⁻¹ n'a pas un pH de 8 : un acide ne devient jamais basique.
:::

::: verifie À toi : deux lectures
Une solution a [H₃O⁺] = 10⁻⁵ mol·L⁻¹ : quel est son pH ? Quelle est la molarité des ions H₃O⁺ du gel de pH 5,5 ?

---

10⁻⁵ = 10⁻ᵖᴴ, donc pH = 5 : le pH est l'exposant changé de signe. Pour le gel, la relation se lit dans l'autre sens : [H₃O⁺] = 10⁻⁵·⁵ mol·L⁻¹.
:::

::: retenir
Le pH est défini par [H₃O⁺] = 10⁻ᵖᴴ ; c'est l'exposant de 10 changé de signe, valable pour des solutions de concentration comprise entre 10⁻⁶ et 5 × 10⁻² mol·L⁻¹.
:::

## 🧮 Du pH aux molarités des ions H₃O⁺ et OH⁻

Le manuel propose de compléter un tableau pour trois solutions à 25 °C : l'eau pure, l'acide chlorhydrique à 10⁻² mol·L⁻¹ et la soude à 10⁻² mol·L⁻¹. Pour la soude, on connaît [OH⁻] = 10⁻² mol·L⁻¹, mais la définition du pH ne parle que des ions H₃O⁺.
Comment trouver [OH⁻] à partir du pH, et le pH d'une soude ?

| Solution (25 °C)   | Eau pure | Acide chlorhydrique 10⁻² mol·L⁻¹ | Soude 10⁻² mol·L⁻¹ |
| ------------------ | -------- | -------------------------------- | ------------------ |
| [H₃O⁺] (mol·L⁻¹)   | 10⁻⁷     | 10⁻²                             | 10⁻¹²              |
| [OH⁻] (mol·L⁻¹)    | 10⁻⁷     | 10⁻¹²                            | 10⁻²               |
| pH                 | 7        | 2                                | 12                 |

Dans chaque colonne, le produit des deux molarités vaut 10⁻¹⁴ : les deux exposants ont pour somme −14.

::: exemple Deux solutions de pH 3 et 11, puis la soude du tableau
1. Pour (S₁) de pH 3 : [H₃O⁺]₁ = 10⁻³ mol·L⁻¹, par la définition du pH.
2. [OH⁻]₁ = 10⁻¹⁴ / [H₃O⁺]₁ = 10⁻¹⁴ / 10⁻³ = 10⁻¹¹ mol·L⁻¹, car le produit des molarités vaut 10⁻¹⁴ à 25 °C.
3. Pour (S₂) de pH 11 : [H₃O⁺]₂ = 10⁻¹¹ mol·L⁻¹ et [OH⁻]₂ = 10⁻¹⁴ / 10⁻¹¹ = 10⁻³ mol·L⁻¹.
4. Pour la soude : NaOH est totalement ionisé, donc [OH⁻] = 10⁻² mol·L⁻¹. On passe d'abord par H₃O⁺ : [H₃O⁺] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol·L⁻¹, d'où pH = 12.

:::

::: piege
**Erreur : écrire [OH⁻] = 10⁻ᵖᴴ, et donner pH = 2 à la soude à 10⁻² mol·L⁻¹.** La molarité 10⁻² rappelle celle de l'acide, et l'on recopie son exposant. Mais la relation 10⁻ᵖᴴ ne concerne que les ions H₃O⁺ : pour une base, on calcule d'abord [H₃O⁺] = 10⁻¹² mol·L⁻¹, et le pH vaut 12.
:::

> ⚠️ Dans un quotient, on soustrait l'exposant du dénominateur : 10⁻¹⁴ / 10⁻³ = 10⁻¹⁴⁻⁽⁻³⁾ = 10⁻¹¹, et non 10⁻¹⁷.

::: methode
**Passer du pH aux molarités, et des molarités au pH.**

1. Du pH à [H₃O⁺] : [H₃O⁺] = 10⁻ᵖᴴ.
2. De [H₃O⁺] à [OH⁻] : [OH⁻] = 10⁻¹⁴ / [H₃O⁺], à 25 °C.
3. Si l'on connaît [OH⁻], on calcule d'abord [H₃O⁺] = 10⁻¹⁴ / [OH⁻], puis on lit le pH.

Cas limite : pour pH = 7, [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹, comme dans l'eau pure.
:::

::: verifie À toi : une solution de pH 12
Une solution a un pH de 12 à 25 °C. Calcule [H₃O⁺] et [OH⁻].

---

Par la définition, [H₃O⁺] = 10⁻¹² mol·L⁻¹. Le produit valant 10⁻¹⁴ : [OH⁻] = 10⁻¹⁴ / 10⁻¹² = 10⁻² mol·L⁻¹. Vérification : les exposants −12 et −2 ont pour somme −14.
:::

::: retenir
[H₃O⁺] = 10⁻ᵖᴴ, puis [OH⁻] = 10⁻¹⁴ / [H₃O⁺] à 25 °C ; pour une base, on passe toujours par [H₃O⁺] avant de lire le pH.
:::

## 📏 Mesurer le pH : pH-mètre ou papier pH

La molarité des ions H₃O⁺ ne se mesure pas directement. Au laboratoire, on veut pourtant connaître le pH d'un jus de citron, d'une boisson gazeuse ou d'une eau de Javel diluée.
Avec quel instrument, et avec quelle précision ?

::: definition
**pH-mètre** — Appareil constitué d'une **sonde de mesure** reliée à un dispositif électronique gradué en unités de pH. On procède à son **étalonnage** (son réglage) avant chaque utilisation ; il donne une mesure à 0,1 ou 0,01 unité près.
**Papier pH** — Papier qui change de couleur suivant le pH de la solution testée ; sa teinte se compare à la palette de référence de sa boîte. La méthode est rapide mais peu précise.
:::

::: figure Le pH-mètre affiche une valeur au centième ; le papier pH prend une teinte qu'on compare à la palette de la boîte
<svg viewBox="0 0 340 230"><title>Un pH-mètre dont la sonde plonge dans un bécher, et une bande de papier pH à côté d'une palette de teintes</title>
<rect x="20" y="20" width="110" height="60" rx="8" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/>
<rect x="32" y="32" width="86" height="30" rx="4" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="75" y="54" text-anchor="middle" font-size="18" font-weight="700" fill="#0f172a">3.00</text>
<text x="75" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">pH</text>
<path d="M130 50 Q160 50 160 95 V150" stroke="#0f172a" stroke-width="2" fill="none"/>
<rect x="155" y="130" width="10" height="55" rx="3" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.4"/>
<rect x="116" y="150" width="88" height="50" fill="#e0f2fe" stroke="none"/>
<path d="M115 110 V192 Q115 200 123 200 H197 Q205 200 205 192 V110" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<text x="160" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sonde</text>
<rect x="240" y="40" width="20" height="90" rx="3" fill="#fb923c" stroke="#0f172a" stroke-width="1.4"/>
<text x="250" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">papier</text>
<g stroke="#0f172a" stroke-width="1.2">
<rect x="280" y="30" width="28" height="18" fill="#dc2626"/><rect x="280" y="52" width="28" height="18" fill="#fb923c"/><rect x="280" y="74" width="28" height="18" fill="#facc15"/><rect x="280" y="96" width="28" height="18" fill="#84cc16"/><rect x="280" y="118" width="28" height="18" fill="#2563eb"/>
</g>
<g font-size="11" font-weight="700" fill="#0f172a"><text x="314" y="43">1</text><text x="314" y="65">3</text><text x="314" y="87">5</text><text x="314" y="109">7</text><text x="314" y="131">11</text></g>
</svg>
:::

Sur la figure, l'afficheur donne 3.00, une valeur au centième ; la bande de papier, orange, se range à côté de la teinte marquée 3 : elle ne dit pas mieux que « environ 3 ». Les teintes dessinées sont une illustration, chaque boîte de papier pH porte sa propre palette.

::: exemple Mesurer le pH de plusieurs solutions
1. Au papier pH : on nettoie et on sèche un agitateur, pour ne pas apporter les traces d'une autre solution.
2. On prélève une goutte avec l'agitateur, on la dépose sur le papier, puis on compare la couleur obtenue à la palette de référence et on note le pH.
3. Au pH-mètre, étalonné : on remplit à moitié un bécher de la solution et on y plonge la sonde, rincée à l'eau distillée pour ne pas mélanger deux solutions.
4. On attend que l'indication se stabilise avant de lire le pH, puis on rince la sonde avant la solution suivante.

:::

::: piege
**Erreur : noter « pH = 2,37 » d'après la couleur d'un papier pH.** Une valeur au centième fait plus sérieux, et l'on croit que tout instrument de mesure est précis. Mais la palette ne sépare que des teintes voisines : le papier pH donne une valeur approchée, comme « environ 2 ». Seul le pH-mètre donne le pH à 0,1 ou 0,01 unité près.
:::

::: propriete
**Choisir l'instrument.** Pour une estimation rapide, on utilise le papier pH ; pour une valeur précise, le pH-mètre.
Cas limite : la précision du pH-mètre n'a de sens que si l'appareil a été étalonné et si la sonde a été rincée à l'eau distillée avant chaque mesure.
:::

::: verifie À toi : trois relevés
Un élève note pour la même solution : « papier pH : environ 4 » et « pH-mètre : 4,12 ». Un autre élève écrit « papier pH : 4,12 ». Lequel des relevés pose problème ?

---

Le relevé « papier pH : 4,12 » : le papier pH ne permet qu'une valeur approchée, lue par comparaison des teintes. La valeur au centième est celle du pH-mètre, qui est précis.
:::

::: retenir
Le pH se mesure au pH-mètre (étalonné, sonde rincée, précision 0,1 ou 0,01) ou au papier pH (rapide, peu précis).
:::

## 💧 Diluer un acide, diluer une base

Dans un bécher, une solution d'acide chlorhydrique à 10⁻³ mol·L⁻¹ a un pH voisin de 3. On y ajoute peu à peu de l'eau distillée avec une pissette : le pH augmente. Avec une solution de soude à 10⁻¹ mol·L⁻¹, de pH voisin de 13, l'eau ajoutée fait au contraire diminuer le pH.
Pourquoi la même eau fait-elle bouger le pH dans deux sens opposés ?

::: figure Diluer rapproche le pH de 7 : celui de l'acide monte, celui de la base descend, et aucun des deux ne franchit 7
<svg viewBox="0 0 340 150"><title>Axe de pH de 0 à 14 avec deux flèches dirigées vers 7</title>
<path d="M20 90 H320" stroke="#0f172a" stroke-width="2" fill="none"/>
<g stroke="#0f172a" stroke-width="1.5"><path d="M20 84 V96"/><path d="M84.3 84 V96"/><path d="M170 80 V100"/><path d="M298.6 84 V96"/><path d="M320 84 V96"/></g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="20" y="115">0</text><text x="84.3" y="115">3</text><text x="170" y="115">7</text><text x="298.6" y="115">13</text><text x="320" y="115">14</text></g>
<path d="M84.3 60 H150" stroke="#dc2626" stroke-width="2.5" fill="none"/>
<polygon points="160,60 148,53 148,67" fill="#dc2626"/>
<path d="M298.6 60 H190" stroke="#2563eb" stroke-width="2.5" fill="none"/>
<polygon points="180,60 192,53 192,67" fill="#2563eb"/>
<circle cx="84.3" cy="60" r="5" fill="#dc2626" stroke="#0f172a" stroke-width="1.2"/>
<circle cx="298.6" cy="60" r="5" fill="#2563eb" stroke="#0f172a" stroke-width="1.2"/>
<text x="84.3" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl</text>
<text x="298.6" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NaOH</text>
<text x="170" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pH</text>
</svg>
:::

Sur l'axe, le point rouge part de pH 3 et la flèche monte vers 7 ; le point bleu part de pH 13 et la flèche descend vers 7.

::: exemple Interpréter les deux dilutions
1. Dans l'acide, l'eau ajoutée augmente le volume sans apporter d'ions H₃O⁺ : [H₃O⁺] diminue, donc 10⁻ᵖᴴ diminue et le pH augmente. L'acidité diminue.
2. Dans la soude, l'eau fait diminuer [OH⁻]. Le produit [H₃O⁺] × [OH⁻] restant égal à 10⁻¹⁴, [H₃O⁺] augmente : le pH diminue, la basicité aussi.
3. Diluer 10 fois l'acide à 10⁻³ mol·L⁻¹ donne [H₃O⁺] = 10⁻⁴ mol·L⁻¹ : le pH passe de 3 à 4, une seule unité.
4. Inversement, quelques gouttes d'acide chlorhydrique versées dans de l'eau fraîchement distillée de pH 7 font diminuer le pH, quelques gouttes de soude le font augmenter.

:::

::: piege
**Erreur : croire que diluer un acide fait baisser son pH.** On pense qu'en ajoutant de l'eau, « tout diminue », le pH comme la concentration. Mais c'est [H₃O⁺] qui diminue, et un [H₃O⁺] plus petit correspond à un pH plus grand : l'acide dilué est moins acide, son pH monte.
:::

> ⚠️ La règle de l'acide ne se recopie pas pour une base : diluer une solution basique fait **diminuer** son pH.

::: propriete
**Effet d'une dilution.** Diluer une solution acide fait augmenter son pH ; diluer une solution basique le fait diminuer. Dans les deux cas, le pH se rapproche de 7. Pour HCl, HNO₃, NaOH ou KOH dans le domaine de validité, diluer 10 fois change le pH d'une unité.
Cas limite : le pH se rapproche de 7 sans jamais le franchir. Un acide dilué, même beaucoup, reste acide ; une base diluée reste basique.
:::

::: verifie À toi : diluer de l'acide nitrique
On dilue 100 fois une solution d'acide nitrique de pH 3. Quel est le nouveau pH ? En diluant encore autant qu'on veut, peut-on atteindre pH 8 ?

---

Diluer 10 fois fait gagner une unité, donc 100 fois en fait gagner deux : [H₃O⁺] passe de 10⁻³ à 10⁻⁵ mol·L⁻¹ et le pH vaut 5. On ne peut pas atteindre pH 8 : la dilution rapproche le pH de 7 sans le franchir, la solution reste acide.
:::

::: retenir
Diluer un acide fait monter son pH, diluer une base le fait baisser : le pH se rapproche de 7 sans le franchir.
:::

## 🎚️ L'échelle de pH

Quatre solutions (A), (B), (C) et (D) ont des pH respectifs de 8, 3, 9,5 et 12 à 25 °C. Pour les comparer, on pourrait calculer chaque molarité des ions H₃O⁺ et la comparer à 10⁻⁷ mol·L⁻¹.
Peut-on lire directement sur le pH si une solution est acide ou basique, et laquelle l'est le plus ?

::: definition
**Échelle de pH (à 25 °C)** — Axe gradué de 0 à 14.
Une solution de pH inférieur à 7 est dans le **domaine acide** ([H₃O⁺] > [OH⁻]) ; une solution de pH égal à 7 est **neutre** ([H₃O⁺] = [OH⁻]) ; une solution de pH supérieur à 7 est dans le **domaine basique** ([OH⁻] > [H₃O⁺]).
:::

::: figure L'échelle de pH à 25 °C : vers 0, l'acidité croît ; vers 14, la basicité croît ; 7 marque la neutralité
<svg viewBox="0 0 340 170"><defs><linearGradient id="echelle-ph-12" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dc2626"/><stop offset="0.5" stop-color="#ffffff"/><stop offset="1" stop-color="#2563eb"/></linearGradient></defs>
<title>Échelle de pH de 0 à 14, domaine acide à gauche, neutre à 7, domaine basique à droite</title>
<rect x="20" y="70" width="300" height="22" fill="url(#echelle-ph-12)" stroke="#0f172a" stroke-width="1.5"/>
<g stroke="#0f172a" stroke-width="1.2"><path d="M20 92 V100"/><path d="M62.9 92 V100"/><path d="M105.7 92 V100"/><path d="M148.6 92 V100"/><path d="M170 62 V100"/><path d="M191.4 92 V100"/><path d="M234.3 92 V100"/><path d="M277.1 92 V100"/><path d="M320 92 V100"/></g>
<g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="20" y="114">0</text><text x="62.9" y="114">2</text><text x="105.7" y="114">4</text><text x="148.6" y="114">6</text><text x="170" y="114">7</text><text x="191.4" y="114">8</text><text x="234.3" y="114">10</text><text x="277.1" y="114">12</text><text x="320" y="114">14</text></g>
<text x="170" y="54" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">neutre</text>
<text x="90" y="54" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">domaine acide</text>
<text x="250" y="54" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">domaine basique</text>
<path d="M150 135 H34" stroke="#dc2626" stroke-width="2.5" fill="none"/>
<polygon points="24,135 36,128 36,142" fill="#dc2626"/>
<path d="M190 135 H306" stroke="#2563eb" stroke-width="2.5" fill="none"/>
<polygon points="316,135 304,128 304,142" fill="#2563eb"/>
<text x="92" y="157" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">acidité croissante</text>
<text x="248" y="157" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">basicité croissante</text>
</svg>
:::

Sur l'échelle, aller vers 0, c'est aller vers des [H₃O⁺] plus grandes ; aller vers 14, vers des [OH⁻] plus grandes.

::: exemple Classer (A), (B), (C) et (D) par acidité croissante
1. On compare chaque pH à 7 : seule (B), de pH 3, est acide ; (A), (C) et (D) sont basiques.
2. L'acidité croît quand le pH diminue : on range donc les solutions par pH décroissant, 12, 9,5, 8, 3.
3. Ordre d'acidité croissante : (D), (C), (A), (B).
4. Contrôle par les molarités : [H₃O⁺] vaut 10⁻¹², 10⁻⁹·⁵, 10⁻⁸ puis 10⁻³ mol·L⁻¹, des valeurs de plus en plus grandes.

:::

::: piege
**Erreur : croire que plus le pH est grand, plus la solution est acide.** On l'associe à l'idée qu'un grand nombre signale « beaucoup d'acide ». Mais le pH est l'exposant changé de signe : un grand pH correspond à une très petite molarité des ions H₃O⁺. Plus le pH est petit, plus la solution est acide.
:::

::: propriete
**Lire l'échelle.** À 25 °C, le pH diminue quand l'acidité augmente et augmente quand la basicité augmente ; pH < 7 : acide, pH = 7 : neutre, pH > 7 : basique.
Cas limite : la valeur 7 de la neutralité ne vaut qu'à 25 °C. À 60 °C, [H₃O⁺] × [OH⁻] = 10⁻¹³ : dans l'eau pure, [H₃O⁺] = [OH⁻] = 10⁻⁶·⁵ mol·L⁻¹, donc le pH vaut 6,5, et l'eau pure reste neutre.
:::

::: verifie À toi : quatre pH
Des solutions ont des pH de 2, 13, 7 et 5 à 25 °C. Lesquelles sont acides, basiques, neutres ? Laquelle est la plus acide ?

---

Les pH 2 et 5 sont inférieurs à 7 : solutions acides. Le pH 13 est supérieur à 7 : solution basique. Le pH 7 : solution neutre. La plus acide est celle de pH 2, le plus petit pH, donc la plus grande molarité des ions H₃O⁺ (10⁻² mol·L⁻¹).
:::

::: retenir
À 25 °C, pH < 7 : acide ; pH = 7 : neutre ; pH > 7 : basique ; plus le pH est petit, plus la solution est acide.
:::

## 🍋 Le pH des solutions de la vie courante

On mesure le pH de quelques liquides de la maison : un jus de citron, une boisson gazeuse, une eau de Javel diluée, une solution de chlorure de sodium. Sur les étiquettes, un liquide vaisselle à l'acide citrique annonce un pH inférieur à 7.
Lesquels sont acides, lesquels basiques, et de combien l'un est-il plus acide qu'un autre ?

| Substance        | pH        | Substance          | pH        |
| ---------------- | --------- | ------------------ | --------- |
| Jus de citron    | 2,1 – 2,3 | Jus de carotte     | 5,2       |
| Boisson gazeuse  | 2,5       | Pomme de terre     | 5,6       |
| Vinaigre         | 2,4 – 2,9 | Lait               | 6,5 – 6,8 |
| Jus d'orange     | 3,5       | Eau minérale       | 7,5       |
| Jus de tomate    | 4,0 – 4,4 | Eau du robinet     | 5,8 – 7,8 |

Parmi les produits d'entretien, l'eau de Javel a un pH de 10,8 ; un détartrant est acide, un déboucheur d'évier est basique.

::: exemple Classer et comparer
1. Le jus de citron, la boisson gazeuse, le vinaigre, le jus d'orange et le jus de tomate ont un pH inférieur à 7 : [H₃O⁺] > 10⁻⁷ mol·L⁻¹, ils sont acides.
2. L'eau de Javel, de pH 10,8, est basique ; la solution de chlorure de sodium, de pH 7 environ, est neutre.
3. On compare une solution d'acide chlorhydrique à 0,01 mol·L⁻¹, de pH 2, à un jus de tomate de pH 4,0 : [H₃O⁺] vaut 10⁻² mol·L⁻¹ et 10⁻⁴ mol·L⁻¹.
4. Le rapport est 10⁻² / 10⁻⁴ = 10² = 100 : la solution d'acide contient 100 fois plus d'ions H₃O⁺ par litre que le jus de tomate.

:::

::: piege
**Erreur : dire qu'une solution de pH 2 est « deux fois plus acide » qu'une solution de pH 4.** On divise 4 par 2 comme on comparerait deux longueurs. Mais chaque unité de pH correspond à un facteur 10 sur [H₃O⁺] : deux unités d'écart font un facteur 10 × 10 = 100.
:::

::: propriete
**Comparer deux pH.** Un écart de n unités de pH correspond à un facteur 10ⁿ entre les molarités des ions H₃O⁺, la plus grande allant au plus petit pH.
Cas limite : un pH voisin de 7 n'est pas forcément neutre. Le lait, de pH 6,5 à 6,8, est légèrement acide ; l'eau du robinet, de pH 5,8 à 7,8, peut être légèrement acide ou légèrement basique selon sa provenance.
:::

::: verifie À toi : le lait et le jus d'orange
Le jus d'orange a un pH de 3,5, un lait un pH de 6,5. Lequel contient le plus d'ions H₃O⁺ par litre, et combien de fois plus ?

---

L'écart vaut 6,5 − 3,5 = 3 unités, donc un facteur 10³ = 1000 : [H₃O⁺] vaut 10⁻³·⁵ mol·L⁻¹ dans le jus et 10⁻⁶·⁵ mol·L⁻¹ dans le lait. Le jus d'orange, de plus petit pH, en contient 1000 fois plus.
:::

::: retenir
Jus de fruits, vinaigre, boissons gazeuses et détartrants sont acides, eau de Javel et déboucheurs basiques ; une unité de pH d'écart vaut un facteur 10 sur [H₃O⁺].
:::

## ⚗️ Quand une réaction consomme des ions H₃O⁺ ou OH⁻

Deux solutions (S₁) et (S₂) ont des pH de 3 et 11 à 25 °C. L'une, versée sur une solution contenant des ions Fe²⁺, donne un précipité vert ; l'autre, sur du carbonate de calcium, produit un gaz qui trouble l'eau de chaux.
Comment varie le pH de chaque solution au cours de ces réactions ?

::: exemple Le calcaire dans (S₁), les ions fer (II) dans (S₂)
1. (S₁), de pH 3, est acide : ce sont ses ions H₃O⁺ qui attaquent le carbonate de calcium, avec dégagement de dioxyde de carbone : 2 H₃O⁺ + CaCO₃ (sd) → CO₂ (g) + Ca²⁺ + 3 H₂O.
2. Des ions H₃O⁺ sont consommés : [H₃O⁺] diminue, donc le pH de (S₁) augmente.
3. (S₂), de pH 11, est basique : ses ions OH⁻ précipitent les ions Fe²⁺ en hydroxyde de fer (II) vert : Fe²⁺ + 2 OH⁻ → Fe(OH)₂ (sd).
4. Des ions OH⁻ sont consommés : [OH⁻] diminue et, le produit restant égal à 10⁻¹⁴, [H₃O⁺] augmente. Le pH de (S₂) diminue.
5. Pour chiffrer, sans variation de volume : 100 mL de (S₂) contiennent n(OH⁻) = 10⁻³ × 0,100 = 1,0 × 10⁻⁴ mol. Si l'on y précipite 4,5 × 10⁻⁵ mol d'ions Fe²⁺, l'équation dit que 2 × 4,5 × 10⁻⁵ = 9,0 × 10⁻⁵ mol d'ions OH⁻ disparaissent : il en reste 1,0 × 10⁻⁵ mol, soit [OH⁻] = 10⁻⁴ mol·L⁻¹, [H₃O⁺] = 10⁻¹⁰ mol·L⁻¹ et pH = 10.

:::

::: piege
**Erreur : croire que le pH d'une solution basique augmente quand on y précipite des ions métalliques.** On ajoute quelque chose, un précipité apparaît, et l'on imagine que la solution « gagne » en basicité. Mais la précipitation consomme les ions OH⁻ : la basicité diminue, et le pH baisse.
:::

::: propriete
**Variation du pH au cours d'une réaction.** Une réaction qui consomme des ions H₃O⁺ fait augmenter le pH ; une réaction qui consomme des ions OH⁻ le fait diminuer. Pour chiffrer la variation, on retranche de la quantité initiale d'ions la quantité consommée, lue sur l'équation, puis on revient à la molarité et au pH.
Cas limite : une réaction qui ne consomme ni H₃O⁺ ni OH⁻ ne change pas le pH. Du nitrate d'argent solide versé dans l'acide chlorhydrique précipite les ions Cl⁻ en AgCl, mais laisse les ions H₃O⁺ : le pH ne change pratiquement pas.
:::

::: verifie À toi : des ions cuivre (II) dans la soude
On ajoute des ions Cu²⁺ à une solution de soude : un précipité bleu apparaît. Écris l'équation de la précipitation et dis comment varie le pH.

---

Cu²⁺ + 2 OH⁻ → Cu(OH)₂ (sd). La réaction consomme des ions OH⁻ : [OH⁻] diminue, [H₃O⁺] augmente puisque le produit reste égal à 10⁻¹⁴, et le pH diminue.
:::

::: retenir
Consommer des ions H₃O⁺ fait monter le pH ; consommer des ions OH⁻ le fait baisser.
:::

## 🫗 Le pH d'un mélange de deux solutions

On mélange 100 cm³ d'une solution (S₁) de soude à 10⁻³ mol·L⁻¹, de pH 11, et 200 cm³ d'une solution (S₂) de soude à 10⁻⁴ mol·L⁻¹, de pH 10. Le mélange (S) a un pH compris entre 10 et 11.
Où se place-t-il exactement ?

::: exemple Le pH du mélange (S), avec la donnée 10⁻⁰·⁶ = 0,25
1. Les deux solutions contiennent le même ion OH⁻ et ne réagissent pas entre elles : leurs quantités s'ajoutent. n₁ = 10⁻³ × 0,100 = 1,0 × 10⁻⁴ mol et n₂ = 10⁻⁴ × 0,200 = 2,0 × 10⁻⁵ mol, soit n = 1,2 × 10⁻⁴ mol.
2. Le volume du mélange est la somme des deux volumes, 0,300 L : [OH⁻] = 1,2 × 10⁻⁴ / 0,300 = 4,0 × 10⁻⁴ mol·L⁻¹.
3. [H₃O⁺] = 10⁻¹⁴ / (4,0 × 10⁻⁴) = 2,5 × 10⁻¹¹ mol·L⁻¹, car le produit vaut 10⁻¹⁴.
4. On écrit 2,5 × 10⁻¹¹ = 0,25 × 10⁻¹⁰ = 10⁻⁰·⁶ × 10⁻¹⁰ = 10⁻¹⁰·⁶ : le pH du mélange vaut 10,6, entre 10 et 11 comme prévu.

:::

::: piege
**Erreur : diviser la quantité d'ions par le volume d'une seule des deux solutions.** On garde les 100 cm³ de (S₁), et l'on trouve [OH⁻] = 1,2 × 10⁻³ mol·L⁻¹, plus que dans chacune des deux solutions. Mais les ions se répartissent dans tout le mélange : on divise par 0,300 L, la somme des volumes.
:::

> ⚠️ On ne fait pas non plus la moyenne des pH : (11 + 10) / 2 = 10,5 n'est pas le pH du mélange, qui vaut 10,6.

::: methode
**Calculer le pH d'un mélange de deux solutions d'acides, ou de deux solutions de bases.**

1. Calculer la quantité d'ions H₃O⁺ (ou OH⁻) apportée par chaque solution : n = [ion] × V.
2. Additionner ces quantités et les diviser par le volume total du mélange.
3. Passer à [H₃O⁺], puis au pH, en écrivant [H₃O⁺] sous la forme 10⁻ᵖᴴ à l'aide de la puissance de 10 fournie.

Cas limite : la méthode vaut aussi pour deux acides différents, comme HCl et HNO₃, totalement ionisés : leurs ions H₃O⁺ s'ajoutent de la même façon.
:::

::: verifie À toi : de l'acide chlorhydrique et de l'acide nitrique
On mélange 30 cm³ d'acide chlorhydrique à 10⁻² mol·L⁻¹ et 20 cm³ d'acide nitrique à 10⁻³ mol·L⁻¹. Calcule [H₃O⁺] dans le mélange, puis son pH ; on donne 10⁰·⁸ = 6,4.

---

n(H₃O⁺) = 10⁻² × 0,030 + 10⁻³ × 0,020 = 3,0 × 10⁻⁴ + 2,0 × 10⁻⁵ = 3,2 × 10⁻⁴ mol, réparties dans 0,050 L : [H₃O⁺] = 6,4 × 10⁻³ mol·L⁻¹. Or 6,4 × 10⁻³ = 10⁰·⁸ × 10⁻³ = 10⁻²·², donc pH = 2,2.
:::

::: retenir
Pour un mélange sans réaction, on additionne les quantités d'ions, on divise par le volume total, puis on revient au pH ; jamais de moyenne des pH.
:::

> 🏆 Tu sais désormais lire, calculer et mesurer un pH, prévoir l'effet d'une dilution, d'une réaction ou d'un mélange, et placer n'importe quel produit de la maison sur l'échelle. Au chapitre suivant, le pH t'aidera à distinguer les acides et les bases forts des faibles.
