# 🏊 Réaction d'un acide fort avec une base forte — l'équivalence révèle la concentration

> 💡 «Une goutte de trop, et le vert devient bleu : c'est cette goutte-là qui dit combien d'acide se cachait dans le bécher.»

Le pH de l'eau d'une piscine doit rester voisin de 7,6 : trop haut, on ajoute un produit acide ; trop bas, un produit basique. Sept notions te disent quelle réaction règle ce pH et comment on s'en sert au laboratoire pour mesurer une concentration : la réaction elle-même, l'évolution du pH quand on verse la base, l'équivalence, son repérage par le bleu de bromothymol, la relation C_A × V_A = C_B × V_BE, la pratique du dosage et le bilan d'un mélange qui n'est pas à l'équivalence. On suppose acquis des chapitres précédents que HCl, HNO₃, NaOH et KOH sont totalement ionisés dans l'eau, que les ions H₃O⁺ et OH⁻ réagissent selon H₃O⁺ + OH⁻ → 2 H₂O, que [H₃O⁺] × [OH⁻] = 10⁻¹⁴ à 25 °C, que [H₃O⁺] = 10⁻ᵖᴴ, et que n = C × V.

## 🔥 Une réaction, pas une simple dilution

On verse 20 cm³ d'acide chlorhydrique à 1 mol·L⁻¹ et 20 cm³ de soude à 1 mol·L⁻¹ dans le même bécher. La température monte de quelques degrés et le pH-mètre affiche une valeur voisine de 7. Dans l'acide seul, [H₃O⁺] valait 1 mol·L⁻¹ ; dans le mélange, elle vaut environ 10⁻⁷ mol·L⁻¹.
Le simple fait d'avoir ajouté un liquide peut-il expliquer une baisse aussi forte ?

::: definition
**Réaction acido-basique (acide fort, base forte)** — Réaction entre les ions hydronium H₃O⁺ apportés par un acide fort et les ions hydroxyde OH⁻ apportés par une base forte. Son équation simplifiée s'écrit :

$$ H₃O⁺ + OH⁻ → 2 H₂O $$

Les ions qui ne réagissent pas, comme Na⁺ et Cl⁻, sont appelés **ions spectateurs**.
:::

| [H₃O⁺] dans… | l'acide seul | le mélange, si l'acide était seulement dilué | le mélange, mesurée |
| ------------ | ------------ | -------------------------------------------- | ------------------- |
| mol·L⁻¹      | 1            | 0,5                                          | 10⁻⁷ environ        |

La colonne « seulement dilué » est ce que donnerait l'eau de la soude à elle seule ; la dernière est ce que mesure le pH-mètre : l'écart entre les deux est l'œuvre de la réaction.

::: exemple Le mélange des 20 cm³ d'acide et des 20 cm³ de soude

1. Le volume passe de 20 à 40 cm³ : il est multiplié par 2. Une dilution seule laisserait n(H₃O⁺) = 1 × 0,020 = 0,020 mol dans 0,040 L, soit 0,5 mol·L⁻¹, car diluer ne fait disparaître aucun ion.
2. Le pH voisin de 7 donne [H₃O⁺] ≈ 10⁻⁷ mol·L⁻¹ : c'est 5 × 10⁶ fois moins que 0,5 mol·L⁻¹. Les ions H₃O⁺ ont donc disparu.
3. Ils ont réagi avec les ions OH⁻ de la soude, selon H₃O⁺ + OH⁻ → 2 H₂O ; la hausse de température montre que la réaction est **exothermique**.
4. On évapore un peu du mélange : il reste des cristaux de chlorure de sodium NaCl. Redissous, ils donnent la flamme jaune des ions Na⁺ et le précipité blanc des ions Cl⁻ avec le nitrate d'argent : ces ions étaient toujours là, ils n'ont pas réagi.
5. L'équation complète les montre inchangés : H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Na⁺ + Cl⁻ + 2 H₂O.

:::

::: piege
**Erreur : attribuer la chute de [H₃O⁺] à la dilution de l'acide par la soude.** L'idée tente, parce qu'on a bien ajouté 20 cm³ de liquide. Mais doubler le volume ne fait que diviser la molarité par 2, de 1 à 0,5 mol·L⁻¹ ; pour descendre à 10⁻⁷ mol·L⁻¹, il faut que les ions H₃O⁺ soient consommés par les ions OH⁻.
:::

> ⚠️ La réaction ne se fait pas entre l'anion de l'acide et le cation de la base : Cl⁻ et Na⁺ restent en solution, et le chlorure de sodium n'apparaît à l'état solide qu'après évaporation.

::: propriete
**La réaction d'un acide fort avec une base forte.** Quels que soient l'acide fort et la base forte, elle s'écrit H₃O⁺ + OH⁻ → 2 H₂O ; elle est exothermique et forme de l'eau et un sel, qui reste dissous sous forme d'ions spectateurs. Des mesures précises montrent qu'elle est **pratiquement totale** : c'est l'inverse de l'ionisation propre de l'eau, 2 H₂O → H₃O⁺ + OH⁻, qui est au contraire très limitée.
Cas limite : avec l'acide nitrique et la potasse, l'équation est la même ; les ions spectateurs sont alors NO₃⁻ et K⁺, et le sel obtenu par évaporation est KNO₃.
:::

::: verifie À toi : de l'acide nitrique et de la potasse
On mélange 50 cm³ d'acide nitrique à 0,02 mol·L⁻¹ et 50 cm³ de potasse à 0,02 mol·L⁻¹ : le pH final est voisin de 7. Quelle serait [H₃O⁺] si l'acide était seulement dilué ? Que conclure ?

---

Le volume double, de 50 à 100 cm³ : une simple dilution donnerait [H₃O⁺] = 0,02 / 2 = 0,01 mol·L⁻¹. Or le pH voisin de 7 donne [H₃O⁺] ≈ 10⁻⁷ mol·L⁻¹, beaucoup moins : les ions H₃O⁺ ont réagi avec les ions OH⁻ de la potasse, selon H₃O⁺ + OH⁻ → 2 H₂O, et les ions NO₃⁻ et K⁺ sont restés spectateurs.
:::

::: retenir
Un acide fort et une base forte réagissent selon H₃O⁺ + OH⁻ → 2 H₂O, réaction exothermique et pratiquement totale ; l'anion de l'acide et le cation de la base restent spectateurs.
:::

## 📈 Le pH pendant l'ajout de soude : lent, brusque, puis presque plat

Dans un bécher, on place 10 cm³ d'acide chlorhydrique à 0,01 mol·L⁻¹ et quelques gouttes de bleu de bromothymol (BBT). Avec une burette graduée, on y verse de la soude à 0,01 mol·L⁻¹, centimètre cube par centimètre cube, en agitant ; à chaque ajout, on lit le pH et la teinte.
Le pH monte-t-il de la même quantité à chaque centimètre cube versé ?

| Volume de soude V_B (cm³) | 0     | 9     | 10   | 11    |
| ------------------------- | ----- | ----- | ---- | ----- |
| pH mesuré                 | 2     | 3,3   | 7    | 10,7  |
| Teinte du BBT             | jaune | jaune | vert | bleue |

::: figure Les quatre mesures du manuel : 1,3 unité de pH gagnée en 9 cm³, puis 7,4 unités en 2 cm³ seulement, autour de 10 cm³
<svg viewBox="0 0 340 230"><title>Quatre points de mesure du pH en fonction du volume de soude versé</title>
<rect x="238" y="20" width="44" height="170" fill="#dcfce7" stroke="none"/>
<path d="M40 190 H325" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<path d="M40 190 V15" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<g stroke="#0f172a" stroke-width="1.2"><path d="M40 190 V196"/><path d="M238 190 V196"/><path d="M260 190 V196"/><path d="M282 190 V196"/><path d="M36 166 H40"/><path d="M36 106 H40"/><path d="M36 70 H40"/></g>
<g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="40" y="209">0</text><text x="238" y="209">9</text><text x="260" y="209">10</text><text x="282" y="209">11</text></g>
<g font-size="11" font-weight="700" fill="#0f172a" text-anchor="end"><text x="32" y="170">2</text><text x="32" y="110">7</text><text x="32" y="74">10</text></g>
<g stroke="#0f172a" stroke-width="1.4"><circle cx="40" cy="166" r="6" fill="#facc15"/><circle cx="238" cy="150.4" r="6" fill="#facc15"/><circle cx="260" cy="106" r="6" fill="#22c55e"/><circle cx="282" cy="61.6" r="6" fill="#3b82f6"/></g>
<text x="140" y="224" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">V_B (cm³)</text>
<text x="56" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pH</text>
<text x="260" y="40" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">saut</text>
</svg>
:::

Sur la figure, chaque point porte la teinte du BBT lue au même moment, et la bande verte couvre les 2 cm³, de 9 à 11 cm³, où se produit presque toute la montée du pH.

::: exemple Lire les quatre mesures

1. Au départ, n(H₃O⁺) = 0,01 × 0,010 = 1,0 × 10⁻⁴ mol, car l'acide est totalement ionisé.
2. Après 9 cm³, la soude a apporté 0,01 × 0,009 = 9,0 × 10⁻⁵ mol d'ions OH⁻, aussitôt consommés : il reste 1,0 × 10⁻⁵ mol d'ions H₃O⁺. Le mélange est encore acide et jaune, et le pH n'a gagné que 1,3 unité.
3. Le dixième centimètre cube apporte 1,0 × 10⁻⁵ mol d'ions OH⁻ : il consomme les derniers ions H₃O⁺ venus de l'acide. Le pH passe à 7, le BBT au vert.
4. Le onzième apporte encore 1,0 × 10⁻⁵ mol d'ions OH⁻, que plus rien ne consomme : ils restent en excès, le pH saute à 10,7 et le BBT devient bleu.
5. Au-delà de 11 cm³, chaque ajout augmente peu l'excès déjà présent : le pH varie très peu.

:::

::: piege
**Erreur : croire que le pH monte de la même quantité à chaque centimètre cube versé.** De 0 à 9 cm³, le pH gagne environ 1,3 unité, et l'on en déduit qu'il vaudra à peine plus de 3,3 après 10 cm³. Mais le pH n'est pas proportionnel au volume versé : il vaut 7 après 10 cm³, car c'est là que disparaissent les derniers ions H₃O⁺.
:::

::: propriete
**Variation du pH quand on verse une base forte dans un acide fort.** Le pH augmente, car les ions H₃O⁺ sont consommés : d'abord très progressivement, puis brusquement autour du volume où l'acide est entièrement consommé (le **saut de pH**), puis très peu.
Cas limite : si l'on verse l'acide dans la base, ce sont les ions OH⁻ qui sont consommés, et le pH **diminue**, avec les mêmes trois étapes.
:::

::: verifie À toi : verser l'acide dans la soude
On place 10 cm³ de soude à 0,01 mol·L⁻¹ dans un bécher et on y verse de l'acide chlorhydrique à 0,01 mol·L⁻¹. Quel est le pH de départ, à 25 °C ? Dans quel sens varie-t-il, et vers quel volume se produit le saut ?

---

Au départ, [OH⁻] = 10⁻² mol·L⁻¹, d'où [H₃O⁺] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol·L⁻¹ et pH = 12. L'acide consomme les ions OH⁻ : le pH diminue, lentement d'abord. Le saut se produit vers 10 cm³, quand l'acide versé a apporté autant d'ions H₃O⁺ (1,0 × 10⁻⁴ mol) que la soude contenait d'ions OH⁻.
:::

::: retenir
En versant une base forte dans un acide fort, le pH monte lentement, saute brusquement quand l'acide est consommé, puis varie très peu ; dans l'autre sens, il descend de la même façon.
:::

## 🎯 L'équivalence acido-basique

Dans l'expérience précédente, après 10 cm³ de soude, le pH vaut 7 et le BBT est vert : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹, exactement comme dans l'eau pure. Avant, l'acide dominait ; après, ce sera la base.
Que s'est-il passé à ce volume précis ?

::: definition
**Équivalence acido-basique** — Il y a équivalence acido-basique lorsque la quantité d'ions H₃O⁺ fournis par l'acide est égale à la quantité d'ions OH⁻ fournis par la base :

$$ n(H₃O⁺) = n(OH⁻) $$

Ce moment du dosage est le **point d'équivalence** ; le volume de base versé à cet instant se note V_BE.
:::

| Moment              | Réactif en excès | Nature du mélange | pH à 25 °C    | Teinte du BBT |
| ------------------- | ---------------- | ----------------- | ------------- | ------------- |
| avant l'équivalence | l'acide (H₃O⁺)   | acide             | inférieur à 7 | jaune         |
| à l'équivalence     | aucun            | neutre            | 7             | vert          |
| après l'équivalence | la base (OH⁻)    | basique           | supérieur à 7 | bleue         |

Chaque ligne se lit de gauche à droite : l'ion en excès décide de la nature du mélange, la nature décide du pH et de la teinte.

::: exemple 6 cm³, 10 cm³ et 14 cm³ de soude
Toujours 10 cm³ d'acide chlorhydrique à 0,01 mol·L⁻¹, soit 1,0 × 10⁻⁴ mol d'ions H₃O⁺, et de la soude à 0,01 mol·L⁻¹.

1. Après 6 cm³ : n(OH⁻) = 6,0 × 10⁻⁵ mol, tous consommés ; il reste 4,0 × 10⁻⁵ mol d'ions H₃O⁺. L'acide est en excès : le mélange est acide et jaune.
2. Après 10 cm³ : n(OH⁻) = 1,0 × 10⁻⁴ mol = n(H₃O⁺). C'est l'équivalence : il ne reste que les ions spectateurs et les ions de l'eau, le mélange est neutre, pH = 7, BBT vert.
3. À cet instant, le mélange contient 1,0 × 10⁻⁴ mol d'ions Na⁺ et autant d'ions Cl⁻ : évaporé, il donnerait 1,0 × 10⁻⁴ mol de chlorure de sodium, autant que d'ions OH⁻ versés.
4. Après 14 cm³ : n(OH⁻) = 1,4 × 10⁻⁴ mol ; 1,0 × 10⁻⁴ mol ont réagi, il en reste 4,0 × 10⁻⁵ mol en excès. Le mélange est basique et bleu.

:::

::: piege
**Erreur : croire qu'avant l'équivalence la base est en excès, puisqu'on en a déjà versé.** On voit la soude couler et l'on imagine qu'elle s'accumule. Mais chaque ion OH⁻ versé est aussitôt consommé par un ion H₃O⁺ : tant que l'équivalence n'est pas atteinte, c'est l'acide qui reste en excès, et le mélange est acide.
:::

::: propriete
**Le mélange à l'équivalence.** Pour un acide fort dosé par une base forte, la solution obtenue à l'équivalence est neutre : son pH vaut 7 à 25 °C.
Cas limite : neutre ne veut pas dire « eau pure ». Le mélange contient encore les ions spectateurs, Na⁺ et Cl⁻ ; c'est une solution de chlorure de sodium.
:::

::: verifie À toi : 15 cm³ de soude
Avec les mêmes solutions, on a versé 15 cm³ de soude. Quel réactif est en excès, de combien de moles, et quelle est la teinte du BBT ?

---

La soude a apporté 0,01 × 0,015 = 1,5 × 10⁻⁴ mol d'ions OH⁻ ; 1,0 × 10⁻⁴ mol ont réagi avec les ions H₃O⁺ de l'acide. Il reste 5,0 × 10⁻⁵ mol d'ions OH⁻ en excès : l'équivalence est dépassée, le mélange est basique et le BBT bleu.
:::

::: retenir
À l'équivalence, n(H₃O⁺) fournis par l'acide = n(OH⁻) fournis par la base ; pour un acide fort et une base forte, le mélange est alors neutre, de pH 7 à 25 °C.
:::

## 🟢 Repérer l'équivalence : le bleu de bromothymol

Au laboratoire, on n'a pas toujours un pH-mètre. On veut pourtant savoir à quelle goutte de soude l'équivalence est atteinte.
Comment le voir à l'œil nu ?

::: definition
**Indicateur coloré** — Substance dont la teinte en milieu acide est différente de sa teinte en milieu basique. Le **bleu de bromothymol** (BBT) est jaune en milieu acide (pH < 7), bleu en milieu basique (pH > 7) et vert au point d'équivalence. Le changement de teinte s'appelle le **virage**.
:::

On mélange 10 cm³ d'acide chlorhydrique à 10⁻² mol·L⁻¹ et 10 cm³ de soude à 10⁻² mol·L⁻¹, puis deux à trois gouttes de BBT, et l'on partage le mélange en deux.

::: figure Au centre, le mélange à l'équivalence est vert ; une goutte d'acide le fait virer au jaune, une goutte de soude au bleu
<svg viewBox="0 0 340 210"><title>Trois tubes : jaune après une goutte d'acide, vert à l'équivalence, bleu après une goutte de soude</title>
<rect x="41" y="80" width="48" height="88" fill="#facc15" stroke="none"/>
<path d="M40 50 V160 Q40 178 65 178 Q90 178 90 160 V50" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="146" y="80" width="48" height="88" fill="#22c55e" stroke="none"/>
<path d="M145 50 V160 Q145 178 170 178 Q195 178 195 160 V50" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="251" y="80" width="48" height="88" fill="#3b82f6" stroke="none"/>
<path d="M250 50 V160 Q250 178 275 178 Q300 178 300 160 V50" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<path d="M65 18 V40" stroke="#0f172a" stroke-width="1.5" fill="none"/>
<circle cx="65" cy="44" r="4" fill="#fca5a5" stroke="#0f172a" stroke-width="1"/>
<path d="M275 18 V40" stroke="#0f172a" stroke-width="1.5" fill="none"/>
<circle cx="275" cy="44" r="4" fill="#93c5fd" stroke="#0f172a" stroke-width="1"/>
<text x="65" y="13" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">+ 1 goutte HCl</text>
<text x="275" y="13" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">+ 1 goutte NaOH</text>
<text x="65" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">jaune</text>
<text x="170" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">vert</text>
<text x="275" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">bleu</text>
<text x="170" y="40" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">équivalence</text>
</svg>
:::

Le tube du centre est le mélange d'origine ; les deux autres en sont les deux moitiés, chacune après une seule goutte de l'une des deux solutions.

::: exemple Une seule goutte suffit

1. C_A × V_A = 10⁻² × 0,010 = 10⁻⁴ mol et C_B × V_B = 10⁻² × 0,010 = 10⁻⁴ mol : le mélange est à l'équivalence, et le BBT y est vert.
2. Dans la première moitié, une goutte d'acide apporte un léger excès d'ions H₃O⁺, que plus rien ne consomme : le mélange devient acide et vire au jaune.
3. Dans la seconde, une goutte de soude apporte un léger excès d'ions OH⁻ : le mélange devient basique et vire au bleu.
4. Le passage d'une teinte à l'autre tient donc en une goutte autour de l'équivalence : c'est le saut de pH de la notion précédente, rendu visible.

:::

::: piege
**Erreur : arrêter le dosage quand le mélange est devenu franchement bleu.** On attend une teinte nette, et le vert paraît intermédiaire. Mais au bleu, la soude est déjà en excès : le volume lu est trop grand. L'équivalence est repérée au premier passage du jaune au vert.
:::

::: propriete
**Repérer l'équivalence au BBT.** Le BBT repère l'équivalence parce que sa teinte en milieu acide (jaune) est différente de sa teinte en milieu basique (bleue), et que le pH franchit 7 au saut, en une goutte. Pour doser un acide par une base, on guette le virage du jaune au vert ; pour doser une base par un acide, celui du bleu au vert.
Cas limite : le BBT signale le passage de l'équivalence, il ne mesure pas le pH ; pour suivre toute l'évolution du pH, il faut le pH-mètre.
:::

::: verifie À toi : doser une soude
On dose une solution de soude par de l'acide chlorhydrique, en présence de BBT. Quelle est la teinte au départ, à l'équivalence, et après une goutte d'acide de plus ?

---

Au départ, la soude est seule : milieu basique, BBT bleu. À l'équivalence, le mélange est neutre : vert. Une goutte d'acide de plus apporte des ions H₃O⁺ en excès : le mélange devient acide et vire au jaune.
:::

::: retenir
Le BBT, jaune en milieu acide et bleu en milieu basique, est vert à l'équivalence : on arrête l'ajout au premier vert.
:::

## 🧮 La relation C_A × V_A = C_B × V_BE

Dans un bécher, 25 cm³ d'acide chlorhydrique de concentration C_A inconnue et quelques gouttes de BBT ; dans la burette, de la soude à 1 mol·L⁻¹. On agite à chaque ajout : la température monte, et le mélange devient vert après 10 cm³ de soude versée.
Que vaut C_A ?

::: definition
**Relation à l'équivalence** — Pour un monoacide de concentration C_A, de volume V_A, et une monobase de concentration C_B dont il faut verser le volume V_BE pour atteindre l'équivalence, l'acide fournit n(H₃O⁺) = C_A × V_A et la base n(OH⁻) = C_B × V_BE ; l'égalité des quantités à l'équivalence donne :

$$ C_A × V_A = C_B × V_BE $$

:::

::: exemple Les 25 cm³ d'acide et les 10 cm³ de soude

1. La soude versée a apporté n(OH⁻) = C_B × V_BE = 1 × 10 × 10⁻³ = 1,0 × 10⁻² mol, car les volumes se convertissent en litres.
2. À l'équivalence, l'acide contenait autant d'ions H₃O⁺ : n(H₃O⁺) = 1,0 × 10⁻² mol.
3. On divise par le volume de la prise d'acide : C_A = 1,0 × 10⁻² / (25 × 10⁻³) = 0,4 mol·L⁻¹.
4. On vérifie la cohérence : l'acide a demandé moins de soude (10 cm³) qu'il n'occupait de volume (25 cm³), il est donc moins concentré que la soude, 0,4 < 1 ✓. Au point d'équivalence, le mélange est neutre : pH = 7.

:::

::: piege
**Erreur : écrire C_A = C_B × V_A / V_BE, en échangeant les deux volumes.** On se souvient qu'il y a une fraction, mais pas de la place de chaque volume, et l'on trouve 1 × 25 / 10 = 2,5 mol·L⁻¹. Or un acide plus concentré que la soude aurait demandé plus de soude qu'il n'y avait d'acide, pas moins : chaque concentration va avec le volume de sa propre solution, C_A avec V_A et C_B avec V_BE.
:::

> ⚠️ Ne pas écrire C_A = C_B à l'équivalence : ce sont les quantités de matière qui sont égales, et les concentrations ne le sont que si les volumes le sont aussi.

::: methode
**Déterminer une concentration par dosage.**

1. Calculer la quantité d'ions apportés par la solution versée : C × V_E, avec V_E en litres.
2. Écrire qu'à l'équivalence la solution dosée en contenait autant.
3. Diviser par le volume de la prise d'essai pour obtenir sa concentration.

Cas limite : pour doser une base par un acide, la relation s'écrit C_B × V_B = C_A × V_AE, où V_AE est le volume d'acide versé à l'équivalence. Et elle ne s'applique qu'aux monoacides et aux monobases, qui libèrent un seul ion H₃O⁺ ou OH⁻ par entité dissoute.
:::

> 🗡️ L'acide peut aussi être apporté par un gaz : du chlorure d'hydrogène qu'on fait barboter dans une base atteint l'équivalence quand n(HCl) = n(OH⁻), et son volume vaut V = n × V_M.

::: verifie À toi : doser une soude par de l'acide chlorhydrique
Dans un erlenmeyer, 15 cm³ de soude de concentration C_B inconnue ; on y verse de l'acide chlorhydrique à 0,3 mol·L⁻¹, et l'équivalence est atteinte pour V_AE = 10 cm³. Que vaut C_B ?

---

L'acide versé a apporté n(H₃O⁺) = 0,3 × 10 × 10⁻³ = 3,0 × 10⁻³ mol ; à l'équivalence, la soude contenait autant d'ions OH⁻. C_B = 3,0 × 10⁻³ / (15 × 10⁻³) = 0,2 mol·L⁻¹. Cohérence : la soude a demandé moins d'acide (10 cm³) que son propre volume (15 cm³), elle est moins concentrée que l'acide, 0,2 < 0,3 ✓.
:::

::: retenir
À l'équivalence, C_A × V_A = C_B × V_BE : chaque concentration est multipliée par le volume de sa propre solution, et la relation ne vaut que pour un monoacide et une monobase.
:::

## 🔬 Réaliser un dosage au laboratoire

Un flacon d'acide chlorhydrique a perdu l'étiquette qui portait sa concentration. On dispose d'une soude à 0,1 mol·L⁻¹ de concentration connue, d'une burette, d'une pipette jaugée et de BBT.
Comment obtenir une valeur de C_A digne de confiance ?

::: definition
**Dosage** — Le dosage d'une solution d'acide par une solution de base de concentration C_B connue consiste à déterminer la concentration C_A de l'acide ; inversement, on dose une base par un acide de concentration connue. Le volume de solution à doser placé dans le bécher est la **prise d'essai**.
:::

::: figure Montage du dosage : la burette contient la soude de concentration connue, le bécher la prise d'essai d'acide avec le BBT, sur l'agitateur magnétique
<svg viewBox="0 0 340 250"><title>Burette graduée sur son support au-dessus d'un bécher posé sur un agitateur magnétique</title>
<rect x="40" y="226" width="110" height="10" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.4"/>
<path d="M60 226 V20" stroke="#475569" stroke-width="5" fill="none"/>
<path d="M60 60 H150" stroke="#475569" stroke-width="4" fill="none"/>
<rect x="141" y="26" width="18" height="110" fill="#dbeafe" stroke="none"/>
<path d="M140 20 V138 L146 150 V162 H154 V150 L160 138 V20" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<g stroke="#0f172a" stroke-width="1"><path d="M140 40 H147"/><path d="M140 60 H147"/><path d="M140 80 H147"/><path d="M140 100 H147"/><path d="M140 120 H147"/></g>
<rect x="160" y="148" width="14" height="5" fill="#0f172a"/>
<rect x="95" y="214" width="110" height="12" rx="3" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="116" y="188" width="68" height="24" fill="#facc15" stroke="none"/>
<path d="M115 172 V208 Q115 213 120 213 H180 Q185 213 185 208 V172" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="140" y="205" width="20" height="5" rx="2" fill="#0f172a"/>
<text x="250" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">burette :</text>
<text x="250" y="85" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">soude, C_B connue</text>
<path d="M200 80 H166" stroke="#0f172a" stroke-width="1" fill="none"/>
<text x="268" y="180" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">bécher : acide,</text>
<text x="268" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">V_A + BBT</text>
<path d="M222 188 H188" stroke="#0f172a" stroke-width="1" fill="none"/>
<text x="268" y="230" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">agitateur magnétique</text>
<path d="M222 222 H208" stroke="#0f172a" stroke-width="1" fill="none"/>
</svg>
:::

Sur le montage, V_A est le volume du bécher prélevé à la pipette, et V_BE sera lu sur la graduation de la burette au moment du virage.

::: exemple Le flacon sans étiquette

1. On prélève V_A = 10,0 cm³ d'acide à la **pipette jaugée** et on les verse dans un bécher propre : c'est la prise d'essai, dont le volume doit être connu avec précision.
2. On ajoute deux à trois gouttes de BBT : la solution est jaune, car acide.
3. On rince la **burette** avec un peu de soude, puis on la remplit de soude jusqu'au trait zéro : rincée à l'eau, elle garderait des gouttes qui dilueraient la soude.
4. On verse la soude goutte à goutte en agitant, et l'on s'arrête au passage du jaune au vert : on lit V_BE.
5. On refait l'expérience trois fois et l'on trouve 12,1 cm³, 12,0 cm³ et 11,9 cm³ : le volume moyen est V_BE = 12,0 cm³, plus sûr qu'une mesure isolée.
6. C_A = C_B × V_BE / V_A = 0,1 × 12,0 / 10,0 = 0,12 mol·L⁻¹.

:::

::: piege
**Erreur : rincer la burette à l'eau distillée avant de la remplir de soude.** L'eau distillée paraît plus propre que tout. Mais les gouttes qui restent diluent la soude : sa concentration devient inférieure à C_B, il en faut un plus grand volume pour atteindre l'équivalence, et la concentration calculée pour l'acide est trop grande. On rince la burette avec la solution qu'elle va contenir.
:::

::: propriete
**Les règles d'un dosage fiable.** La prise d'essai se mesure à la pipette jaugée ; la burette, rincée avec la solution titrante, contient la solution de concentration connue ; on verse goutte à goutte en agitant, on s'arrête au virage, et l'on prend la moyenne de plusieurs essais.
Cas limite : de l'eau distillée ajoutée dans le bécher, par exemple pour mieux voir la teinte, ne change pas V_BE, car elle n'apporte ni n'enlève aucun ion H₃O⁺ ; le pH à l'équivalence reste 7.
:::

> 🗡️ Si la solution dosée a été diluée avant le dosage, le résultat est la concentration de la solution diluée. On remonte à la solution de départ en multipliant par le facteur de dilution : 20 cm³ complétés à 100 cm³, c'est une dilution par 5.

::: verifie À toi : trois essais
On dose 20,0 cm³ d'acide nitrique par de la soude à 0,1 mol·L⁻¹ ; trois essais donnent 9,9 cm³, 10,1 cm³ et 10,0 cm³. Quelle concentration d'acide retenir ?

---

On retient le volume moyen, (9,9 + 10,1 + 10,0) / 3 = 10,0 cm³, plus sûr qu'un seul essai. Puis C_A = C_B × V_BE / V_A = 0,1 × 10,0 / 20,0 = 0,05 mol·L⁻¹.
:::

::: retenir
Doser, c'est mesurer V_A à la pipette jaugée, verser goutte à goutte la solution connue de la burette rincée avec elle, s'arrêter au virage, et calculer la concentration à partir du volume moyen.
:::

## ⚖️ Un mélange qui n'est pas à l'équivalence

On verse 75 cm³ de soude à 0,04 mol·L⁻¹ dans 25 cm³ d'acide chlorhydrique à 0,08 mol·L⁻¹. L'acide est deux fois plus concentré que la soude, mais son volume est trois fois plus petit.
Le mélange est-il acide ou basique, et quelles sont les molarités de ses ions ?

| Ions en mol               | H₃O⁺       | OH⁻        |
| ------------------------- | ---------- | ---------- |
| apportés                  | 2,0 × 10⁻³ | 3,0 × 10⁻³ |
| consommés par la réaction | 2,0 × 10⁻³ | 2,0 × 10⁻³ |
| restants                  | 0          | 1,0 × 10⁻³ |

La ligne « consommés » porte deux fois le même nombre, parce que la réaction consomme un ion OH⁻ pour un ion H₃O⁺ ; c'est le moins nombreux des deux qui fixe ce nombre.

::: exemple Les 25 cm³ d'acide et les 75 cm³ de soude

1. n(H₃O⁺) = 0,08 × 0,025 = 2,0 × 10⁻³ mol et n(OH⁻) = 0,04 × 0,075 = 3,0 × 10⁻³ mol : on compare les quantités, pas les concentrations.
2. Les ions H₃O⁺, moins nombreux, sont entièrement consommés, avec autant d'ions OH⁻ ; il reste 3,0 × 10⁻³ − 2,0 × 10⁻³ = 1,0 × 10⁻³ mol d'ions OH⁻. Le mélange est basique.
3. Le volume du mélange est 25 + 75 = 100 cm³ = 0,100 L : [OH⁻] = 1,0 × 10⁻³ / 0,100 = 10⁻² mol·L⁻¹.
4. Les ions spectateurs n'ont pas réagi : [Na⁺] = 3,0 × 10⁻³ / 0,100 = 3,0 × 10⁻² mol·L⁻¹ et [Cl⁻] = 2,0 × 10⁻³ / 0,100 = 2,0 × 10⁻² mol·L⁻¹.
5. Enfin [H₃O⁺] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol·L⁻¹, d'où pH = 12. Vérification de la neutralité électrique : 3,0 × 10⁻² = 2,0 × 10⁻² + 1,0 × 10⁻², les charges + et − se compensent ✓.

:::

::: piege
**Erreur : juger le mélange en comparant les concentrations des deux solutions.** L'acide est à 0,08 mol·L⁻¹, la soude à 0,04 mol·L⁻¹ : on conclut que l'acide l'emporte. Mais les volumes diffèrent, et c'est le nombre d'ions qui décide : 3,0 × 10⁻³ mol d'ions OH⁻ contre 2,0 × 10⁻³ mol d'ions H₃O⁺, le mélange est basique.
:::

> ⚠️ Ne pas non plus calculer [OH⁻] comme si la réaction n'avait pas eu lieu : 3,0 × 10⁻³ / 0,100 = 3,0 × 10⁻² mol·L⁻¹ compte des ions OH⁻ déjà transformés en eau.

::: methode
**Faire le bilan d'un mélange d'acide fort et de base forte.**

1. Calculer n(H₃O⁺) = C_A × V_A et n(OH⁻) = C_B × V_B.
2. Les comparer : le moins nombreux disparaît entièrement ; l'excès de l'autre est la différence, et il fixe la nature du mélange.
3. Diviser chaque quantité restante, ions spectateurs compris, par le volume total du mélange.
4. Calculer l'autre ion de l'eau par [H₃O⁺] × [OH⁻] = 10⁻¹⁴, puis le pH.

Cas limite : si n(H₃O⁺) = n(OH⁻), le mélange est à l'équivalence, neutre, de pH 7 à 25 °C.
:::

::: verifie À toi : de l'acide nitrique et de la potasse
On mélange 30 cm³ d'acide nitrique à 0,1 mol·L⁻¹ et 20 cm³ de potasse à 0,1 mol·L⁻¹. Le mélange est-il acide ou basique ? Calcule [H₃O⁺], [K⁺] et [NO₃⁻].

---

n(H₃O⁺) = 0,1 × 0,030 = 3,0 × 10⁻³ mol et n(OH⁻) = 0,1 × 0,020 = 2,0 × 10⁻³ mol : les ions OH⁻ disparaissent, il reste 1,0 × 10⁻³ mol d'ions H₃O⁺, le mélange est acide. Dans 0,050 L : [H₃O⁺] = 2,0 × 10⁻² mol·L⁻¹, [K⁺] = 2,0 × 10⁻³ / 0,050 = 4,0 × 10⁻² mol·L⁻¹, [NO₃⁻] = 3,0 × 10⁻³ / 0,050 = 6,0 × 10⁻² mol·L⁻¹. Vérification : 2,0 × 10⁻² + 4,0 × 10⁻² = 6,0 × 10⁻² ✓.
:::

::: retenir
Dans un mélange d'acide fort et de base forte, on compare les quantités d'ions H₃O⁺ et OH⁻ : le moins nombreux disparaît, l'excès de l'autre, divisé par le volume total, fixe la nature et le pH du mélange.
:::

> 🏆 Tu sais maintenant prévoir le pH d'un mélange, repérer l'équivalence d'un coup d'œil et dévoiler la concentration d'un flacon sans étiquette. Le thème des solutions est conquis : la chimie organique et ses hydrocarbures t'attendent au thème suivant.
