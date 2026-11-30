# ⚗️ Détermination d'une quantité de matière à l'aide d'une réaction chimique — doser pour connaître la concentration exacte

> 💡 «Pour compter ce qu'on ne voit pas, on le fait réagir avec ce qu'on connaît.»

Sur l'étiquette d'un détartrant ménager, on lit « environ 5 % d'acide chlorhydrique » ; sur celle d'un déboucheur, « environ 20 % de soude ». Un laboratoire d'analyse, lui, doit connaître la concentration exacte. Huit notions te donnent la méthode : le dosage et sa réaction, l'équivalence acide base et son indicateur, la relation entre les concentrations, le protocole, la dilution, puis deux dosages d'oxydoréduction (le permanganate et le diiode) et enfin le dosage en retour qui mesure l'indice d'iode d'une huile. On suppose acquis : les ions H₃O⁺ et OH⁻, les couples redox et leurs demi-équations, la mole (n = C × V et n = m / M) et le volume molaire V_M.

## 🧪 Doser : le but et la réaction de dosage

Pour savoir combien d'ions H₃O⁺ contient un détartrant, on ne peut pas les compter un à un. On peut en revanche leur faire rencontrer des ions OH⁻. On mélange 10 mL d'acide chlorhydrique et 10 mL de soude, toutes deux à 1,0 × 10⁻² mol·L⁻¹, et un pH-mètre indique 7.
Où sont passés les ions H₃O⁺ et OH⁻, que l'on attendait encore dans le mélange ?

::: definition
**Doser** une entité chimique en solution, c'est déterminer sa quantité de matière ou sa concentration au moyen d'une réaction chimique, appelée **réaction de dosage**.
La solution à doser est prélevée en un volume connu, la **prise d'essai** ; la solution de concentration connue qui réagit avec elle est le **réactif titrant**.
:::

::: figure Avant le mélange, quatre sortes d'ions ; après, des molécules d'eau à la place de H₃O⁺ et OH⁻, et les ions Na⁺ et Cl⁻ inchangés
<svg viewBox="0 0 360 180"><title>Les ions avant et après le mélange de l'acide chlorhydrique et de la soude</title>
<text x="85" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">avant</text>
<text x="275" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">après</text>
<rect x="10" y="30" width="150" height="130" rx="8" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/>
<rect x="200" y="30" width="150" height="130" rx="8" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="50" cy="75" r="19" fill="#93c5fd" stroke="#0f172a" stroke-width="1.6"/>
<text x="50" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺</text>
<circle cx="120" cy="75" r="19" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<text x="120" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">OH⁻</text>
<circle cx="50" cy="125" r="19" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/>
<text x="50" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Na⁺</text>
<circle cx="120" cy="125" r="19" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>
<text x="120" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl⁻</text>
<circle cx="240" cy="75" r="19" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/>
<text x="240" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂O</text>
<circle cx="310" cy="75" r="19" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/>
<text x="310" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂O</text>
<circle cx="240" cy="125" r="19" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/>
<text x="240" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Na⁺</text>
<circle cx="310" cy="125" r="19" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>
<text x="310" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl⁻</text>
<path d="M166 95 L188 95" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="194,95 185,90 185,100" fill="#0f172a" stroke="none" stroke-width="1"/>
</svg>
:::

Sur la figure, Na⁺ et Cl⁻ sont présents avant et après sans changer : ce sont des **ions spectateurs**, qui ne participent pas à la réaction.

::: exemple Que devient le mélange d'acide chlorhydrique et de soude ?
Données : 10 mL d'acide chlorhydrique et 10 mL de soude, chacune à 1,0 × 10⁻² mol·L⁻¹ ; pH du mélange mesuré : 7.

1. Sans réaction, le volume doublerait et chaque concentration serait divisée par 2 : [H₃O⁺] = [OH⁻] = 5,0 × 10⁻³ mol·L⁻¹, car la même quantité de matière occuperait un volume double.
2. Le pH vaut 7. On admet (c'est une donnée, sans calcul de pH) qu'à pH = 7, comme dans l'eau pure à 25 °C, [H₃O⁺] = [OH⁻] = 1,0 × 10⁻⁷ mol·L⁻¹.
3. Ces valeurs sont bien plus petites que 5,0 × 10⁻³ mol·L⁻¹ : la dilution seule ne l'explique pas, les ions H₃O⁺ et OH⁻ ont donc réagi l'un avec l'autre.
4. Équation complète : H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → 2 H₂O + Na⁺ + Cl⁻. Na⁺ et Cl⁻ figurent des deux côtés sans changer, on les retire : H₃O⁺ + OH⁻ → 2 H₂O, de charge nulle de chaque côté.

:::

::: piege
**Erreur : croire qu'une réaction lente peut servir au dosage, puisqu'elle finit par aller au bout.** On le croit parce que « totale » semble suffire. Mais le dosage se lit goutte à goutte : si la réaction est lente, la teinte ne change pas au moment où la dernière goutte arrive, et l'on verse trop de réactif titrant. La réaction doit être rapide **et** totale.
:::

::: propriete
**Réaction de dosage.** Elle doit être **rapide** et **totale**. Son équation relie les quantités des deux réactifs et ne contient que les entités qui réagissent.
Cas limite : l'estérification, lente et limitée, ne peut pas servir de réaction de dosage. Et un ion spectateur (Na⁺, Cl⁻, K⁺, NO₃⁻) ne s'écrit jamais dans l'équation de dosage.
:::

::: verifie À toi : acide nitrique et potasse
On mélange 10 mL d'acide nitrique HNO₃ et 10 mL d'hydroxyde de potassium KOH, de même concentration 1,0 × 10⁻² mol·L⁻¹ ; le pH du mélange vaut 7. Quels sont les ions spectateurs, et quelle est l'équation de dosage ?

---

Les ions présents sont H₃O⁺ et NO₃⁻ (acide), K⁺ et OH⁻ (base). K⁺ et NO₃⁻ se retrouvent inchangés après le mélange : ce sont les spectateurs. Seuls H₃O⁺ et OH⁻ réagissent : H₃O⁺ + OH⁻ → 2 H₂O.
:::

::: retenir
Doser, c'est déterminer une quantité de matière ou une concentration par une réaction rapide et totale, dont l'équation ne garde que les entités qui réagissent : H₃O⁺ + OH⁻ → 2 H₂O pour un acide fort et une base forte.
:::

## 🎯 L'équivalence acido-basique et le bleu de bromothymol

On reprend 10 mL d'acide chlorhydrique à 1,0 × 10⁻² mol·L⁻¹ et l'on y ajoute quelques gouttes de bleu de bromothymol (BBT), qui prend la teinte jaune. Avec une burette, on verse peu à peu la soude de même concentration.
À quel moment arrêter l'ajout pour avoir fait réagir l'acide exactement, ni plus ni moins, et comment le voir ?

::: definition
**Équivalence** — Moment du dosage où les réactifs de la réaction de dosage sont mélangés dans les proportions de son équation : le mélange est **stœchiométrique**. Pour un acide fort dosé par une base forte, n(H₃O⁺) initial de l'acide = n(OH⁻) versé de la base.
Le **volume à l'équivalence**, noté V_BE, est le volume de base versé à cet instant. Le **bleu de bromothymol** est un **indicateur coloré** : jaune en milieu nettement acide, bleu en milieu nettement basique, vert au voisinage de la neutralité (pH ≈ 7).
:::

::: figure Teinte du BBT et ion en excès pour 5 mL, 10 mL et 15 mL de soude versés dans l'acide
<svg viewBox="0 0 360 230"><title>Teinte du BBT avant, à et après l'équivalence</title>
<text x="60" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B = 5 mL</text>
<polygon points="21,105 99,105 99,151 21,151" fill="#fde047" stroke="none" stroke-width="1"/>
<path d="M20 80 L20 152 L100 152 L100 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="60" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">jaune</text>
<text x="60" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺ en excès</text>
<text x="60" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5,0×10⁻⁵ mol</text>
<text x="180" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B = 10 mL</text>
<polygon points="141,105 219,105 219,151 141,151" fill="#86efac" stroke="none" stroke-width="1"/>
<path d="M140 80 L140 152 L220 152 L220 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="180" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">vert</text>
<text x="180" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">équivalence</text>
<text x="180" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0 mol en excès</text>
<text x="300" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B = 15 mL</text>
<polygon points="261,105 339,105 339,151 261,151" fill="#60a5fa" stroke="none" stroke-width="1"/>
<path d="M260 80 L260 152 L340 152 L340 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="300" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bleu</text>
<text x="300" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">OH⁻ en excès</text>
<text x="300" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5,0×10⁻⁵ mol</text>
<path d="M104 125 L130 125" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="136,125 127,120 127,130" fill="#0f172a" stroke="none" stroke-width="1"/>
<path d="M224 125 L250 125" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="256,125 247,120 247,130" fill="#0f172a" stroke="none" stroke-width="1"/>
</svg>
:::

Sur la figure, seul l'ion en excès décide de la teinte : H₃O⁺ en excès donne le jaune, aucun ion en excès le vert, OH⁻ en excès le bleu.

::: exemple Trois instants du dosage de 10 mL d'acide
Données : V_A = 10 mL d'acide chlorhydrique à 1,0 × 10⁻² mol·L⁻¹ avec du BBT ; soude à 1,0 × 10⁻² mol·L⁻¹ dans la burette.

1. Quantité d'acide : n(H₃O⁺) = 1,0 × 10⁻² × 10 × 10⁻³ = 1,0 × 10⁻⁴ mol, car n = C × V avec V en litres.
2. Après 5 mL de soude : n(OH⁻) versé = 5,0 × 10⁻⁵ mol, inférieur à 1,0 × 10⁻⁴ mol. Tous les OH⁻ réagissent et il reste 5,0 × 10⁻⁵ mol de H₃O⁺ : milieu acide, BBT jaune.
3. Après 10 mL : n(OH⁻) = 1,0 × 10⁻⁴ mol = n(H₃O⁺). Aucun des deux n'est en excès : c'est l'équivalence, BBT vert.
4. Après 15 mL : n(OH⁻) = 1,5 × 10⁻⁴ mol, soit 5,0 × 10⁻⁵ mol en excès : milieu basique, BBT bleu.

:::

::: piege
**Erreur : penser qu'avant l'équivalence la base est en excès, puisqu'on en a déjà versé.** On le pense parce qu'on regarde ce que l'on ajoute et non ce qui reste. Mais chaque ion OH⁻ versé réagit aussitôt avec un H₃O⁺ : avant l'équivalence, ce sont les OH⁻ qui disparaissent complètement et l'acide qui reste en excès, d'où le milieu acide et la teinte jaune.
:::

::: propriete
**Les trois situations d'un dosage acide fort par base forte.** V_B < V_BE : H₃O⁺ en excès, BBT jaune. V_B = V_BE : équivalence, BBT vert. V_B > V_BE : OH⁻ en excès, BBT bleu.
Cas limite : on repère l'équivalence à une goutte près, à la goutte qui fait virer la teinte. Et pour doser la soude par l'acide, le BBT passe du bleu au jaune : c'est l'inverse.
:::

::: verifie À toi : huit millilitres de soude
On verse 8 mL de la même soude (1,0 × 10⁻² mol·L⁻¹) dans 10 mL du même acide avec du BBT. Quelle teinte prend la solution ?

---

n(OH⁻) versé = 1,0 × 10⁻² × 8 × 10⁻³ = 8,0 × 10⁻⁵ mol, inférieur aux 1,0 × 10⁻⁴ mol de H₃O⁺. Les OH⁻ disparaissent, il reste 2,0 × 10⁻⁵ mol de H₃O⁺ : milieu acide, le BBT est jaune.
:::

::: retenir
À l'équivalence, n(H₃O⁺) de l'acide = n(OH⁻) de la base ; le BBT est jaune avant, vert à l'équivalence, bleu après, et l'équivalence se repère à une goutte près.
:::

## 🧮 La relation C_A × V_A = C_B × V_BE

Un technicien doit connaître la concentration C_A d'une solution d'acide chlorhydrique. Il en prélève V_A = 10,0 mL, ajoute du BBT et verse de la soude à C_B = 0,100 mol·L⁻¹ : le virage a lieu pour V_BE = 12,5 mL (valeurs d'illustration). Il ne connaît ni le nombre d'ions ni le pH.
Comment passer de ces deux volumes à C_A ?

::: definition
**Dosage acide base** — Doser un acide par une base de concentration C_B connue, c'est déterminer la concentration inconnue C_A de l'acide. Réciproquement, doser une base par un acide de concentration C_A connue, c'est déterminer C_B.
À l'équivalence, les quantités des deux réactifs sont liées : n(H₃O⁺) = n(OH⁻).
:::

::: exemple De deux volumes à une concentration
Données : V_A = 10,0 mL d'acide chlorhydrique de concentration C_A inconnue ; soude C_B = 0,100 mol·L⁻¹ ; V_BE = 12,5 mL (valeurs d'illustration).

1. À l'équivalence, n(H₃O⁺) de l'acide = n(OH⁻) de la base, car l'équation H₃O⁺ + OH⁻ → 2 H₂O est de rapport 1 pour 1.
2. L'acide chlorhydrique libère un H₃O⁺ par molécule et la soude un OH⁻ par unité : n(H₃O⁺) = C_A × V_A et n(OH⁻) = C_B × V_BE.
3. On égale : C_A × V_A = C_B × V_BE, d'où C_A = C_B × V_BE / V_A. Les deux volumes sont en mL : leur rapport n'a pas d'unité, on peut ne pas convertir.
4. Application numérique : C_A = 0,100 × 12,5 / 10,0 = 0,125 mol·L⁻¹.
5. Vérification : V_BE est un peu plus grand que V_A, donc C_A est un peu plus grande que C_B ✓.

:::

::: piege
**Erreur : écrire C_A = C_B à l'équivalence.** On le fait parce qu'à l'équivalence « tout est égal ». Mais ce sont les **quantités de matière** qui sont égales, pas les concentrations : ici C_B = 0,100 mol·L⁻¹ alors que C_A = 0,125 mol·L⁻¹. Les concentrations ne sont égales que si les deux volumes le sont aussi.
:::

::: propriete
**Relation à l'équivalence.** Pour un monoacide fort et une monobase forte : C_A × V_A = C_B × V_BE. Si l'on dose l'acide, C_A = C_B × V_BE / V_A ; si l'on dose la base par l'acide, C_B = C_A × V_AE / V_B, où V_AE est le volume d'acide versé à l'équivalence.
Cas limite : V_BE = V_A donne C_A = C_B, comme avec les 10 mL du début du chapitre. Dans ce chapitre, on l'établit et on l'applique pour un monoacide fort et une monobase forte, où n(H₃O⁺) = C_A × V_A et n(OH⁻) = C_B × V_BE.
:::

::: verifie À toi : doser une soude
On dose 20,0 mL de soude de concentration C_B inconnue avec de l'acide chlorhydrique à 0,0500 mol·L⁻¹ ; l'équivalence est atteinte pour V_AE = 15,0 mL. Quelle est C_B ?

---

À l'équivalence n(OH⁻) de la soude = n(H₃O⁺) de l'acide, soit C_B × V_B = C_A × V_AE. Donc C_B = 0,0500 × 15,0 / 20,0 = 0,0375 mol·L⁻¹. La soude est moins concentrée que l'acide, ce qui est cohérent avec V_AE inférieur à V_B ✓.
:::

::: retenir
Pour un monoacide fort et une monobase forte, C_A × V_A = C_B × V_BE : ce sont les quantités de matière qui sont égales à l'équivalence, pas les concentrations.
:::

## 🔬 Réaliser un dosage : pipette, burette, essais

Le technicien sait calculer, mais son résultat ne vaut que ce que vaut le repérage du virage, à une goutte près. Un premier essai a donné un virage « vers 12 mL » : c'est trop vague.
Quel matériel utiliser, et comment situer précisément le volume à l'équivalence ?

::: definition
**Pipette** et **burette graduée** — La pipette mesure avec précision la prise d'essai. La burette graduée contient le réactif titrant et permet de lire le volume versé au fil des ajouts.
L'**erlenmeyer** reçoit la prise d'essai et l'indicateur, que l'on agite pendant le dosage.
:::

::: figure Montage de dosage : la burette porte la solution titrante, l'erlenmeyer la solution à doser avec son indicateur
<svg viewBox="0 0 340 280"><title>Montage de dosage : burette au-dessus d'un erlenmeyer</title>
<polygon points="150,45 174,45 174,150 150,150" fill="#dbeafe" stroke="none" stroke-width="1"/>
<rect x="150" y="20" width="24" height="130" rx="0" fill="none" stroke="#0f172a" stroke-width="2"/>
<path d="M150 30 L158 30" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M150 50 L158 50" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M150 70 L158 70" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M150 90 L158 90" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M150 110 L158 110" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M150 130 L158 130" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="145" y="34" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text>
<rect x="146" y="150" width="32" height="10" rx="0" fill="#475569" stroke="#0f172a" stroke-width="1.4"/>
<path d="M162 160 L162 178" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="162" cy="186" r="3.5" fill="#60a5fa" stroke="#0f172a" stroke-width="1.6"/>
<polygon points="139.5,238 184.5,238 206,262 118,262" fill="#fde047" stroke="none" stroke-width="1"/>
<path d="M152 200 L152 224 L118 262 L206 262 L172 224 L172 200" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M148 200 L176 200" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="138" y="75" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">burette</text>
<text x="186" y="70" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NaOH</text>
<text x="186" y="86" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C_B connue</text>
<text x="112" y="240" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">erlenmeyer</text>
<text x="214" y="238" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl + BBT</text>
<text x="214" y="254" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C_A inconnue</text>
</svg>
:::

Sur la figure, le volume de soude versé dans l'erlenmeyer se lit sur la burette : c'est le V_BE du calcul précédent.

::: exemple Un dosage mené pas à pas
Données : prise d'essai V_A = 10,0 mL d'acide chlorhydrique mesurés à la pipette dans un erlenmeyer, avec 2 à 3 gouttes de BBT (jaune) ; burette de soude à C_B = 0,100 mol·L⁻¹ (valeurs d'illustration).

1. On rince la burette avec un peu de soude, puis on la remplit jusqu'au zéro, car l'eau restée dans la burette diluerait la soude.
2. Essai rapide : on verse la soude par petites fractions en agitant jusqu'au virage, vers 12,6 mL. Cet essai ne sert qu'à situer l'équivalence.
3. Essais précis : on verse d'un coup 12,0 mL, puis la soude goutte à goutte jusqu'au virage, car la zone à explorer est alors courte. On lit V_BE = 12,3 mL, puis 12,5 mL au second essai.
4. On fait la moyenne des essais précis : V_BE = (12,3 + 12,5) / 2 = 12,4 mL, car une moyenne atténue l'erreur d'une lecture isolée.
5. C_A = 0,100 × 12,4 / 10,0 = 0,124 mol·L⁻¹.

:::

::: piege
**Erreur : inverser les rôles de la verrerie, en mettant dans la burette la solution à doser.** On le fait parce que les deux instruments mesurent des volumes. Mais le réactif titrant, de concentration connue, est dans la burette, qui permet de lire le volume versé ; la prise d'essai, de volume fixé, se mesure à la pipette.
:::

::: methode
**Réaliser un dosage en quatre temps.**
1. Mesurer la prise d'essai à la pipette et ajouter l'indicateur.
2. Rincer la burette avec le réactif titrant, puis la remplir jusqu'au zéro.
3. Faire un essai rapide pour situer le virage, puis un essai précis : un volume légèrement inférieur d'un coup, puis goutte à goutte.
4. Recommencer deux ou trois fois, faire la moyenne des volumes à l'équivalence, puis calculer la concentration.
Cas limite : pour doser la soude, on la met avec le BBT dans l'erlenmeyer, l'acide est dans la burette et le BBT passe du bleu au jaune.
:::

::: verifie À toi : exploiter deux essais
Un élève dose 10,0 mL d'acide chlorhydrique par la soude à 0,100 mol·L⁻¹. Ses deux essais précis donnent V_BE = 8,9 mL puis 9,1 mL. Quelle concentration trouve-t-il pour l'acide ?

---

On fait d'abord la moyenne des essais précis : V_BE = (8,9 + 9,1) / 2 = 9,0 mL. Puis C_A = C_B × V_BE / V_A = 0,100 × 9,0 / 10,0 = 0,090 mol·L⁻¹.
:::

::: retenir
On mesure la prise d'essai à la pipette, on verse le réactif titrant avec la burette, d'abord un essai rapide, puis des essais précis dont on fait la moyenne.
:::

## 💧 Doser une solution diluée : le facteur de dilution

Un détergent ménager contient de la soude. On en prélève 10 mL que l'on complète à 50 mL avec de l'eau : c'est la solution diluée (S₁). On en dose 20 mL avec de l'acide chlorhydrique à 0,15 mol·L⁻¹ et le virage a lieu pour V_AE = 16 mL.
Le dosage donne la concentration de (S₁) : quelle est celle du détergent, et combien de soude contient un litre de détergent ?

::: definition
**Dilution** — On ajoute de l'eau à un volume prélevé de solution mère : la quantité de soluté ne change pas, le volume augmente, la concentration diminue.
Le **facteur de dilution** F est le rapport V_finale / V_prélevé, égal à C_mère / C_fille.
:::

| | Solution mère (détergent) | Solution fille (S₁) |
| --- | --- | --- |
| Volume | 10 mL prélevés | 50 mL après ajout d'eau |
| Concentration | C | C₁ |
| Quantité de NaOH | n = C × 10 mL | n = C₁ × 50 mL |

La même quantité n de soude se trouve dans les deux colonnes : C × 10 = C₁ × 50, donc C = 5 × C₁.

::: exemple Du dosage de la solution diluée au détergent
Données : 10 mL de détergent complétés à 50 mL ; 20 mL de (S₁) dosés par de l'acide chlorhydrique à 0,15 mol·L⁻¹ ; V_AE = 16 mL ; M(NaOH) = 40 g·mol⁻¹.

1. Équation de dosage : H₃O⁺ + OH⁻ → 2 H₂O, soit un rapport 1 pour 1 entre l'acide et la base.
2. À l'équivalence C_A × V_AE = C₁ × V₁, d'où C₁ = 0,15 × 16 / 20 = 0,12 mol·L⁻¹ : c'est la concentration de la solution diluée, car la prise d'essai vient de (S₁).
3. Facteur de dilution F = 50 / 10 = 5, d'où C = 5 × 0,12 = 0,60 mol·L⁻¹, car le détergent contenait cinq fois plus de soude par litre avant l'ajout d'eau.
4. Un litre de détergent contient n = 0,60 × 1 = 0,60 mol de NaOH, soit m = n × M = 0,60 × 40 = 24 g.
5. Vérification : sans dilution, 20 mL à 0,60 mol·L⁻¹ demanderaient 0,60 × 20 / 0,15 = 80 mL d'acide, trop pour une burette usuelle ; avec elle, 16 mL suffisent ✓.

:::

::: piege
**Erreur : donner 0,12 mol·L⁻¹ comme concentration du détergent.** On le fait parce que c'est le résultat du calcul de dosage. Mais ce calcul décrit la solution diluée (S₁) ; le détergent, avant l'ajout d'eau, est cinq fois plus concentré : 0,60 mol·L⁻¹. L'erreur inverse, diviser par 5, donne 0,024 mol·L⁻¹ : la solution mère est toujours la plus concentrée.
:::

::: propriete
**Conservation de la quantité de matière.** Diluer ne change pas n : C_mère × V_prélevé = C_fille × V_finale, d'où C_mère = F × C_fille avec F > 1.
Cas limite : prélever une prise d'essai dans (S₁), ici 20 mL, ne change pas sa concentration ; ce volume n'intervient pas dans le facteur de dilution.
:::

::: verifie À toi : une autre soude commerciale
On prélève 5 mL de soude commerciale que l'on complète à 100 mL. On dose 10 mL de cette solution diluée par de l'acide nitrique à 0,010 mol·L⁻¹ ; l'équivalence est atteinte pour 15 mL. Quelle est la concentration de la soude commerciale ?

---

Pour la solution diluée, C₁ = 0,010 × 15 / 10 = 1,5 × 10⁻² mol·L⁻¹. Le facteur de dilution est F = 100 / 5 = 20, donc C = 20 × 1,5 × 10⁻² = 0,30 mol·L⁻¹ : la solution mère est vingt fois plus concentrée.
:::

::: retenir
Un dosage donne la concentration de la solution effectivement dosée ; pour remonter à la solution mère, on multiplie par le facteur de dilution F = V_finale / V_prélevé.
:::

## 🟣 Dosage d'oxydoréduction : le permanganate et le fer (II)

Dans un erlenmeyer, 10 mL de sulfate de fer (II) à 0,10 mol·L⁻¹ et 5 mL d'acide sulfurique. Dans la burette, du permanganate de potassium à 0,020 mol·L⁻¹, violet. Tant que le volume versé reste inférieur à 10 mL environ, la teinte violette disparaît à chaque ajout ; au-delà, elle persiste et la solution devient rose.
Pourquoi 10 mL, et comment le prévoir par le calcul ?

::: definition
**Équation de dosage redox** — Pour les couples MnO₄⁻/Mn²⁺ et Fe³⁺/Fe²⁺ en milieu acide, on égalise les électrons des demi-équations MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O et 5 × (Fe²⁺ → Fe³⁺ + e⁻), puis on les additionne :
MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O
L'équivalence est atteinte quand les réactifs sont mélangés dans les proportions de cette équation.
:::

::: figure Teinte du mélange et espèce en excès pour 5 mL, 10 mL et 15 mL de permanganate versés dans la solution de fer (II)
<svg viewBox="0 0 360 230"><title>Teinte du mélange fer (II) et permanganate avant, à et après l'équivalence</title>
<text x="60" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_Ox = 5 mL</text>
<polygon points="36.7,112 83.3,112 102,140 18,140" fill="#d9f99d" stroke="none" stroke-width="1"/>
<path d="M50 62 L50 92 L18 140 L102 140 L70 92 L70 62" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="60" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">jaune verdâtre</text>
<text x="60" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe²⁺ en excès</text>
<text x="60" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5,0×10⁻⁴ mol</text>
<text x="180" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_Ox = 10 mL</text>
<polygon points="156.7,112 203.3,112 222,140 138,140" fill="#d9f99d" stroke="none" stroke-width="1"/>
<path d="M170 62 L170 92 L138 140 L222 140 L190 92 L190 62" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="180" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">jaune verdâtre</text>
<text x="180" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">équivalence</text>
<text x="180" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0 mol en excès</text>
<text x="300" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_Ox = 15 mL</text>
<polygon points="276.7,112 323.3,112 342,140 258,140" fill="#f9a8d4" stroke="none" stroke-width="1"/>
<path d="M290 62 L290 92 L258 140 L342 140 L310 92 L310 62" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="300" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">rose</text>
<text x="300" y="195" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">MnO₄⁻ en excès</text>
<text x="300" y="211" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0×10⁻⁴ mol</text>
<path d="M104 115 L128 115" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="134,115 125,110 125,120" fill="#0f172a" stroke="none" stroke-width="1"/>
<path d="M224 115 L248 115" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="254,115 245,110 245,120" fill="#0f172a" stroke="none" stroke-width="1"/>
</svg>
:::

Sur la figure, la teinte reste jaune verdâtre tant que MnO₄⁻ est en défaut, puis devient rose quand MnO₄⁻ est en excès : le permanganate sert lui-même d'indicateur.

::: exemple Pourquoi 10 mL de permanganate ?
Données : V_Red = 10 mL de FeSO₄ à 0,10 mol·L⁻¹, acidifié ; KMnO₄ à 0,020 mol·L⁻¹ dans la burette.

1. n(Fe²⁺) = 0,10 × 10 × 10⁻³ = 1,0 × 10⁻³ mol, car n = C × V avec V en litres.
2. L'équation compte 1 MnO₄⁻ pour 5 Fe²⁺ : à l'équivalence n(MnO₄⁻) = n(Fe²⁺) / 5 = 2,0 × 10⁻⁴ mol, car c'est la proportion de l'équation.
3. Volume correspondant : V_OxE = n / C = 2,0 × 10⁻⁴ / 0,020 = 1,0 × 10⁻² L = 10 mL, ce que montre l'expérience.
4. Avec 5 mL, n(MnO₄⁻) = 1,0 × 10⁻⁴ mol : il disparaît entièrement en consommant 5 × 1,0 × 10⁻⁴ = 5,0 × 10⁻⁴ mol de Fe²⁺, et il en reste 5,0 × 10⁻⁴ mol : pas de rose.
5. Avec 15 mL, n(MnO₄⁻) = 3,0 × 10⁻⁴ mol, dont 2,0 × 10⁻⁴ mol réagissent ; les 1,0 × 10⁻⁴ mol restants colorent la solution en rose.

:::

::: piege
**Erreur : écrire n(MnO₄⁻) = n(Fe²⁺) à l'équivalence.** On le fait par habitude du rapport 1 pour 1 du dosage acide base. Mais ici l'équation compte 5 Fe²⁺ pour 1 MnO₄⁻ : avec n(MnO₄⁻) = n(Fe²⁺) on trouverait 50 mL de permanganate au lieu de 10 mL.
:::

::: propriete
**Relation à l'équivalence.** Pour une équation a A + b B → produits, un mélange stœchiométrique vérifie n(A) / a = n(B) / b. Ici n(MnO₄⁻) / 1 = n(Fe²⁺) / 5, soit C_Ox × V_OxE = C_Red × V_Red / 5 et C_Red = 5 × C_Ox × V_OxE / V_Red.
Cas limite : la disparition de la teinte violette montre que la réaction a lieu, elle ne signale pas la fin ; la fin est la première goutte qui laisse la teinte rose persister. Les ions K⁺ et SO₄²⁻ sont spectateurs.
:::

::: verifie À toi : une solution de fer (II) inconnue
On dose 20 mL d'une solution de sulfate de fer (II) acidifiée par du permanganate de potassium à 1,38 × 10⁻² mol·L⁻¹ ; l'équivalence est atteinte pour 14,5 mL. Quelle est la concentration de la solution de fer (II) ?

---

n(MnO₄⁻) = 1,38 × 10⁻² × 14,5 × 10⁻³ = 2,0 × 10⁻⁴ mol. L'équation compte 5 Fe²⁺ pour 1 MnO₄⁻ : n(Fe²⁺) = 5 × 2,0 × 10⁻⁴ = 1,0 × 10⁻³ mol, d'où C_Red = 1,0 × 10⁻³ / 20 × 10⁻³ = 5,0 × 10⁻² mol·L⁻¹.
:::

::: retenir
Dans un dosage redox, l'équation fixe les proportions : n(A) / a = n(B) / b ; avec le permanganate, la teinte rose qui persiste signale que l'équivalence est dépassée d'une goutte.
:::

## 🟤 Le dosage iodométrique : diiode et thiosulfate

Le diiode, peu soluble dans l'eau, se dissout dans une solution d'iodure de potassium : on obtient une solution brune. Pour doser 20 mL de cette solution, on utilise du thiosulfate de sodium à 0,014 mol·L⁻¹ : l'ion S₂O₃²⁻, incolore, réduit le diiode. Mais vers la fin, la teinte jaune pâle est difficile à situer.
Comment repérer l'équivalence, et quelle relation lie les quantités de matière ?

::: definition
**Dosage iodométrique** — Dosage qui met en jeu le couple I₂/I⁻ ; le réactif titrant est une solution de thiosulfate de sodium Na₂S₂O₃ (couple S₄O₆²⁻/S₂O₃²⁻). Pour le diiode :
2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻
L'**empois d'amidon** est un indicateur de la présence du diiode : il donne une teinte bleue en sa présence.
:::

::: figure Les quatre teintes successives du dosage du diiode par le thiosulfate : brune, jaune pâle, bleue après l'empois, incolore à la fin
<svg viewBox="0 0 380 200"><title>Teintes successives du dosage du diiode par le thiosulfate</title>
<polygon points="30,82 66,82 76,100 20,100" fill="#b45309" stroke="none" stroke-width="1"/>
<path d="M41 40 L41 62 L20 100 L76 100 L55 62 L55 40" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="48" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">brune</text>
<text x="48" y="145" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">diiode en excès</text>
<polygon points="125,82 161,82 171,100 115,100" fill="#fef08a" stroke="none" stroke-width="1"/>
<path d="M136 40 L136 62 L115 100 L171 100 L150 62 L150 40" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="143" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">jaune pâle</text>
<text x="143" y="145" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">on ajoute l'empois</text>
<polygon points="220,82 256,82 266,100 210,100" fill="#3b4cc0" stroke="none" stroke-width="1"/>
<path d="M231 40 L231 62 L210 100 L266 100 L245 62 L245 40" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="238" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bleu</text>
<text x="238" y="145" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">avec l'empois</text>
<polygon points="315,82 351,82 361,100 305,100" fill="#ffffff" stroke="none" stroke-width="1"/>
<path d="M326 40 L326 62 L305 100 L361 100 L340 62 L340 40" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="333" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">incolore</text>
<text x="333" y="145" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fin du dosage</text>
<path d="M82 80 L102 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="108,80 99,75 99,85" fill="#0f172a" stroke="none" stroke-width="1"/>
<path d="M177 80 L197 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="203,80 194,75 194,85" fill="#0f172a" stroke="none" stroke-width="1"/>
<path d="M272 80 L292 80" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><polygon points="298,80 289,75 289,85" fill="#0f172a" stroke="none" stroke-width="1"/>
</svg>
:::

Sur la figure, le diiode pâlit à mesure que l'on verse le thiosulfate ; l'empois, ajouté au jaune pâle, redonne le bleu, et la disparition du bleu marque la fin du dosage.

::: exemple Concentration d'une solution de diiode
Données : 20 mL de solution de diiode ; thiosulfate de sodium à 0,014 mol·L⁻¹ ; équivalence pour 12,4 mL ; M(I₂) = 254 g·mol⁻¹.

1. Demi-équations : I₂ + 2 e⁻ → 2 I⁻ et 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 e⁻. Leur somme donne 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻, car chacune échange déjà 2 électrons.
2. L'équation compte 2 S₂O₃²⁻ pour 1 I₂ : à l'équivalence n(S₂O₃²⁻) = 2 × n(I₂), soit C(S₂O₃²⁻) × V(S₂O₃²⁻) = 2 × C(I₂) × V(I₂).
3. C(I₂) = 0,014 × 12,4 / (2 × 20) = 4,34 × 10⁻³ mol·L⁻¹, les deux volumes étant en mL.
4. Masse de diiode par litre : m = 4,34 × 10⁻³ × 254 = 1,10 g, car m = n × M pour 1 L de solution.
5. Vérification : n(S₂O₃²⁻) = 0,014 × 12,4 × 10⁻³ = 1,74 × 10⁻⁴ mol, soit n(I₂) = 8,7 × 10⁻⁵ mol dans 20 mL, d'où 4,3 × 10⁻³ mol·L⁻¹ ✓.

:::

::: piege
**Erreur : mettre le 2 du mauvais côté, C(I₂) × V(I₂) = 2 × C(S₂O₃²⁻) × V(S₂O₃²⁻).** Le 2 est écrit devant S₂O₃²⁻ dans l'équation, on le recopie devant ses grandeurs. Pourtant le coefficient dit que, pour un I₂, il faut deux S₂O₃²⁻ : c'est S₂O₃²⁻ qui est en quantité double. Avec l'erreur, on trouverait 1,74 × 10⁻² mol·L⁻¹, quatre fois trop.
:::

::: propriete
**Relation à l'équivalence.** C(S₂O₃²⁻) × V(S₂O₃²⁻) = 2 × C(I₂) × V(I₂). On ajoute l'empois d'amidon quand la solution est jaune pâle, et l'on arrête à la première goutte qui décolore.
Cas limite : le virage signale que l'équivalence est dépassée, d'une goutte au plus ; c'est pourquoi on s'arrête à la première goutte qui décolore complètement.
:::

::: verifie À toi : un autre diiode
On dose 10,0 mL d'une solution de diiode par du thiosulfate de sodium à 0,100 mol·L⁻¹ ; l'équivalence est atteinte pour 8,0 mL. Quelle est la concentration en diiode ?

---

L'équation compte 2 S₂O₃²⁻ pour 1 I₂ : C(I₂) = C(S₂O₃²⁻) × V(S₂O₃²⁻) / (2 × V(I₂)) = 0,100 × 8,0 / (2 × 10,0) = 0,040 mol·L⁻¹. Le facteur 2 divise le résultat, il ne le multiplie pas.
:::

::: retenir
Le dosage du diiode par le thiosulfate suit 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻, soit C(S₂O₃²⁻) × V(S₂O₃²⁻) = 2 × C(I₂) × V(I₂) ; l'empois d'amidon rend la fin visible.
:::

## 🫒 Le dosage en retour : l'indice d'iode d'une huile

L'huile d'olive contient des triglycérides dont certains acides gras portent des doubles liaisons C=C. Pour mesurer cette insaturation, on met 1,00 g d'huile en présence de 5,00 × 10⁻³ mol de diiode, un excès : une partie du diiode se fixe sur les doubles liaisons. Mais le diiode fixé n'est plus du diiode en solution, on ne peut pas le doser.
Comment connaître sa quantité ?

::: definition
**Indice d'iode** — Masse de diiode, en grammes, qui se fixe sur 100 g d'huile : I_i = m(I₂ fixé) / m(huile) × 100. Chaque double liaison fixe une molécule de diiode : >C=C< + I₂ → –CI–CI–.
Le **taux d'insaturation** est la quantité de diiode fixée par 100 g d'huile : n = I_i / M(I₂).
:::

::: figure Du diiode introduit, 3,15 × 10⁻³ mol se fixent sur l'huile et 1,85 × 10⁻³ mol restent en excès, que le thiosulfate dose
<svg viewBox="0 0 360 200"><title>Diiode introduit, fixé sur l'huile et resté en excès</title>
<path d="M30 50 L30 42 L330.0 42 L330.0 50" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="180.0" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n(I₂) introduit = 5,00×10⁻³ mol</text>
<rect x="30" y="60" width="189.0" height="56" rx="0" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<rect x="219.0" y="60" width="111.0" height="56" rx="0" fill="#93c5fd" stroke="#0f172a" stroke-width="1.6"/>
<text x="124.5" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fixé sur l'huile</text>
<text x="124.5" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3,15×10⁻³ mol</text>
<text x="274.5" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">excès</text>
<text x="274.5" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,85×10⁻³ mol</text>
<path d="M219.0 126 L219.0 134 L330.0 134 L330.0 126" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="274.5" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">dosé par S₂O₃²⁻</text>
<text x="274.5" y="169" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_E = 37,0 mL</text>
</svg>
:::

Sur la figure, le thiosulfate ne dose que le segment « excès » ; le segment « fixé » s'obtient par différence avec la quantité introduite : c'est un **dosage en retour**.

::: exemple De l'excès dosé à l'indice d'iode
Données (valeurs choisies pour l'exemple) : m(huile) = 1,00 g ; n(I₂) introduit = 5,00 × 10⁻³ mol ; l'excès de diiode est dosé par du thiosulfate à 0,100 mol·L⁻¹, équivalence pour V_E = 37,0 mL ; M(I₂) = 254 g·mol⁻¹.

1. n(S₂O₃²⁻) versé = 0,100 × 37,0 × 10⁻³ = 3,70 × 10⁻³ mol, car n = C × V avec V en litres.
2. L'équation compte 2 S₂O₃²⁻ pour 1 I₂ : n(I₂) en excès = 3,70 × 10⁻³ / 2 = 1,85 × 10⁻³ mol.
3. n(I₂) fixé = n introduit − n en excès = 5,00 × 10⁻³ − 1,85 × 10⁻³ = 3,15 × 10⁻³ mol, car ce qui n'est pas resté libre s'est fixé.
4. Masse fixée : m(I₂) = 3,15 × 10⁻³ × 254 = 0,800 g.
5. I_i = 0,800 / 1,00 × 100 = 80,0 et n = 80,0 / 254 = 0,315 mol de diiode fixé par 100 g d'huile.

:::

::: piege
**Erreur : prendre la quantité dosée par le thiosulfate pour le diiode fixé sur l'huile.** Le dosage est la seule mesure faite, on croit donc qu'elle donne le résultat. Mais elle dose le diiode resté libre : ici 1,85 × 10⁻³ mol sont dosés et 3,15 × 10⁻³ mol se sont fixés.
:::

::: propriete
**Indice d'iode par dosage en retour.** n(I₂) fixé = n(I₂) introduit − n(I₂) en excès, avec n(I₂) en excès = C(S₂O₃²⁻) × V_E / 2, puis I_i = n(I₂) fixé × M(I₂) / m × 100.
Cas limite : si la quantité introduite est mesurée par un essai à blanc (mêmes réactifs sans huile, dosés par un volume V₀ de thiosulfate), alors n(I₂) introduit = C(S₂O₃²⁻) × V₀ / 2. Et une huile sans double liaison ne fixe rien : n en excès = n introduit, I_i = 0.
:::

::: verifie À toi : une autre huile
Une masse m = 2,00 g d'huile reçoit n(I₂) = 6,00 × 10⁻³ mol de diiode ; l'excès est dosé par du thiosulfate à 0,100 mol·L⁻¹, équivalence pour 44,0 mL. Quel est l'indice d'iode de l'huile ?

---

n(S₂O₃²⁻) = 0,100 × 44,0 × 10⁻³ = 4,40 × 10⁻³ mol, donc n(I₂) en excès = 2,20 × 10⁻³ mol. n(I₂) fixé = 6,00 × 10⁻³ − 2,20 × 10⁻³ = 3,80 × 10⁻³ mol, soit m(I₂) = 3,80 × 10⁻³ × 254 = 0,965 g. I_i = 0,965 / 2,00 × 100 = 48,3 : environ 48 g de diiode pour 100 g d'huile.
:::

::: retenir
Un dosage en retour dose l'excès : n fixé = n introduit − n en excès, puis I_i = n fixé × M(I₂) / m × 100, masse de diiode fixée par 100 g d'huile.
:::

> 🏆 Tu sais maintenant transformer une réaction chimique en instrument de mesure : écrire l'équation de dosage, repérer l'équivalence, remonter à la concentration, même à travers une dilution ou un excès. Le chapitre suivant mesure autrement la quantité de matière, par une grandeur physique que l'on lit sur un appareil.
