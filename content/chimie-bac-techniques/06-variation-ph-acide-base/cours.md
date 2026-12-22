# 🧪 Variation du pH au cours d'une réaction acide-base — doser au pH-mètre

> 💡 «Verser goutte à goutte, mesurer, tracer : la courbe finit par avouer la concentration que l'étiquette ne dit pas.»

Un détartrant contient de l'acide, un déboucheur de la soude : comment connaître leur concentration précise au laboratoire ? On fait réagir la solution avec une solution de concentration connue et l'on suit le pH. Huit notions y mènent : la réaction est totale, le montage, les trois types de courbes, l'équivalence, les indicateurs colorés et le calcul d'une teneur. Sont acquis : le pH et les relations des acides et des bases faibles (chapitre 5), Kₐ et pKₐ (chapitre 4). Dans tout le chapitre, θ = 25 °C et Kₑ = 10⁻¹⁴.

## 🔗 Des réactions de dosage pratiquement totales

On mélange 20,0 mL d'acide méthanoïque HCOOH à 2,0·10⁻² mol·L⁻¹ et 8,0 mL de soude à la même concentration. Le pH-mètre affiche 3,61 (valeur d'illustration).
Les ions OH⁻ versés ont-ils tous réagi ?

::: definition
**Réaction de dosage** — Réaction entre l'espèce à doser et l'espèce versée. Elle doit être rapide, spécifique et pratiquement totale (τ_f voisin de 1). Ici : HCOOH + OH⁻ → HCOO⁻ + H₂O ; les ions Na⁺, inertes, sont omis.
:::

Les trois cas du programme, avec leur constante :

| dosage | réaction | constante K |
| --- | --- | --- |
| acide fort + base forte | H₃O⁺ + OH⁻ → 2 H₂O | 1/Kₑ = 10¹⁴ |
| acide faible AH + base forte | AH + OH⁻ → A⁻ + H₂O | Kₐ/Kₑ |
| base faible B + acide fort | B + H₃O⁺ → BH⁺ + H₂O | 1/Kₐ, où Kₐ est celle de BH⁺/B |

::: exemple Vérifier que la réaction est totale

1. pH = 3,61 donne [H₃O⁺] = 10^(−3,61) mol·L⁻¹, donc [OH⁻] = Kₑ/[H₃O⁺] = 10^(−10,39) = 4,1·10⁻¹¹ mol·L⁻¹, car le produit ionique relie les deux.
2. Le volume total est 28,0 mL : il reste n(OH⁻) = 4,1·10⁻¹¹ × 28,0·10⁻³ = 1,1·10⁻¹² mol.
3. On avait versé 1,6·10⁻⁴ mol, réactif limitant : x_f = 1,6·10⁻⁴ − 1,1·10⁻¹² ≈ x_max, donc τ_f ≈ 1.
4. La constante le confirme : avec pKₐ = 3,75, K = Kₐ/Kₑ = 10^(14 − 3,75) = 1,8·10¹⁰, une valeur très grande.

:::

::: piege
**Erreur : donner Kₐ pour constante de la réaction de dosage.** C'est tentant, car Kₐ est la constante que l'on connaît pour l'acide. Mais Kₐ est celle de AH avec l'eau ; avec OH⁻, il faut diviser par Kₑ : K = Kₐ/Kₑ.
:::

::: propriete
**Caractère total** — Avec K très grande (supérieure à 10⁴), le réactif limitant disparaît pratiquement : OH⁻ avant l'équivalence d'un acide dosé, l'acide dosé après elle. L'autre réactif, lui, reste en partie.
Cas limite : un acide de pKₐ = 11 donnerait K = 10³ avec la soude ; la réaction ne serait pas assez complète pour servir au dosage.
:::

::: verifie À toi : la base faible
L'ammoniac réagit avec l'acide chlorhydrique ; pKₐ(NH₄⁺/NH₃) = 9,25. Que vaut K, et la réaction convient-elle à un dosage ?

---

NH₃ + H₃O⁺ → NH₄⁺ + H₂O est l'inverse de l'acidité de NH₄⁺ : K = 1/Kₐ = 10^(9,25) = 1,8·10⁹. Cette constante est très grande : la réaction est pratiquement totale et convient.
:::

::: retenir
Réaction de dosage totale : K = 10¹⁴ (fort/fort), Kₐ/Kₑ (acide faible), 1/Kₐ (base faible).
:::

## 🧰 Réaliser un dosage pH-métrique

Un technicien reçoit une soude dont il ignore la concentration. Il dispose d'acide chlorhydrique à 2,0·10⁻² mol·L⁻¹, d'un pH-mètre et de verrerie.
Qui va dans la burette, qui va dans le bécher, et avec quoi mesurer ?

::: definition
**Solution titrée et solution titrante** — La **prise d'essai** est le volume précis de la solution à doser, prélevé à la pipette (munie d'une propipette) et placé dans le bécher. La **solution titrante**, de concentration connue, est versée à la burette graduée. Le **dosage pH-métrique** consiste à relever le pH après chaque ajout.
:::

::: figure Montage : 1 burette graduée, 2 bécher contenant la prise d'essai, 3 barreau aimanté, 4 agitateur magnétique, 5 sonde du pH-mètre, 6 pH-mètre
<svg viewBox="0 0 340 250"><title>Montage d'un dosage pH-métrique</title><line x1="60.0" y1="238.0" x2="60.0" y2="18.0" stroke="#0f172a" stroke-width="4"/><line x1="30.0" y1="238.0" x2="150.0" y2="238.0" stroke="#0f172a" stroke-width="4"/><line x1="60.0" y1="60.0" x2="148.0" y2="60.0" stroke="#0f172a" stroke-width="3"/><rect x="148" y="14" width="14" height="112" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/><rect x="145" y="126" width="20" height="8" fill="#64748b"/><polygon points="152,134 158,134 156,150 154,150" fill="#dbeafe" stroke="#0f172a" stroke-width="1.2"/><rect x="100" y="212" width="120" height="26" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><path d="M115 150 L115 212 L195 212 L195 150" fill="none" stroke="#0f172a" stroke-width="2"/><rect x="117" y="178" width="76" height="33" fill="#0f6e56" opacity="0.15"/><rect x="140" y="202" width="28" height="6" rx="3" fill="#0f172a"/><rect x="176" y="120" width="9" height="78" rx="4" fill="#fef3c7" stroke="#0f172a" stroke-width="1.4"/><path d="M180 120 C180 90 225 90 252 108" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="250" y="100" width="70" height="40" rx="5" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="285" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7,00</text><line x1="120.0" y1="30.0" x2="148.0" y2="34.0" stroke="#64748b" stroke-width="1.1"/><circle cx="120" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="120" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><line x1="92.0" y1="168.0" x2="115.0" y2="172.0" stroke="#64748b" stroke-width="1.1"/><circle cx="92" cy="168" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="92" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="100.0" y1="196.0" x2="140.0" y2="205.0" stroke="#64748b" stroke-width="1.1"/><circle cx="100" cy="196" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="100" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><line x1="250.0" y1="233.0" x2="220.0" y2="228.0" stroke="#64748b" stroke-width="1.1"/><circle cx="250" cy="233" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="250" y="237" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="214.0" y1="160.0" x2="186.0" y2="160.0" stroke="#64748b" stroke-width="1.1"/><circle cx="214" cy="160" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="214" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><line x1="305.0" y1="80.0" x2="295.0" y2="100.0" stroke="#64748b" stroke-width="1.1"/><circle cx="305" cy="80" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="305" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text></svg>
:::

Le pH-mètre est étalonné avec des solutions tampons avant la mesure. La burette est rincée avec la solution titrante, la pipette avec la solution à prélever. L'eau distillée ajoutée pour immerger la sonde n'apporte aucune quantité d'acide ni de base.

::: exemple Organiser le dosage de la soude

1. La soude est la solution inconnue : 10,0 mL en sont prélevés à la pipette et versés dans le bécher.
2. L'acide chlorhydrique, de concentration connue, remplit la burette, car on lit sur elle le volume versé.
3. On plonge la sonde étalonnée, on agite modérément, puis on verse par fractions en relevant le pH.
4. Quand le pH commence à varier vite, on réduit les fractions, pour bien tracer la partie raide de la courbe.

:::

::: piege
**Erreur : mettre la solution inconnue dans la burette et la mesurer « au bécher ».** C'est tentant, car les deux solutions finissent mélangées. Mais la prise d'essai exige la précision d'une pipette ; un bécher gradué n'en donne pas. La burette porte la solution de concentration connue.
:::

::: methode
**Choisir la verrerie** — Prélever un volume précis : pipette jaugée. Verser en lisant le volume : burette graduée. Préparer un volume précis d'une solution diluée : fiole jaugée. Contenir et mélanger : bécher ou erlenmeyer.
Cas : pour préparer 500 mL de solution diluée, une éprouvette ne suffit pas, il faut la fiole jaugée de 500 mL.
:::

::: verifie À toi : un acide inconnu
On dose un acide par de la soude connue. Que met-on dans le bécher et dans la burette ?

---

L'acide, prélevé à la pipette, dans le bécher ; la soude de concentration connue dans la burette, sur laquelle on lit le volume versé.
:::

::: retenir
Prise d'essai à la pipette dans le bécher, solution titrante dans la burette, sonde étalonnée, agitation, fractions réduites près du saut.
:::

## 📈 Acide fort et base forte : la courbe et l'équivalence

On verse de la soude dans 10,0 mL d'acide chlorhydrique de même concentration que la soude.
Comment le pH évolue-t-il, et qu'appelle-t-on la fin du dosage ?

::: definition
**Équivalence acido-basique** — État du mélange où les réactifs sont en proportions stœchiométriques. Pour un monoacide et une monobase : n_A = n_B, soit C_A·V_A = C_B·V_B,E. V_B,E est le volume de base versé à l'équivalence.
:::

::: figure Soude dans 10,0 mL d'acide chlorhydrique (courbes calculées) : en a les deux concentrations valent 10⁻¹ mol·L⁻¹, en b 10⁻³ mol·L⁻¹ ; E est leur point d'équivalence commun
<svg viewBox="0 0 340 236"><title>Deux dosages acide fort et base forte à des concentrations différentes</title><line x1="40.0" y1="196.0" x2="334.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="12.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="40" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="111.0" y1="196.0" x2="111.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="111" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><line x1="182.0" y1="196.0" x2="182.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="182" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="253.0" y1="196.0" x2="253.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="253" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><line x1="324.0" y1="196.0" x2="324.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="324" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><line x1="36.0" y1="196.0" x2="40.0" y2="196.0" stroke="#0f172a" stroke-width="1.2"/><text x="33" y="199.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="36.0" y1="170.9" x2="40.0" y2="170.9" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="170.9" x2="324.0" y2="170.9" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="174.357" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="36.0" y1="145.7" x2="40.0" y2="145.7" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="145.7" x2="324.0" y2="145.7" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="149.214" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="36.0" y1="120.6" x2="40.0" y2="120.6" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="120.6" x2="324.0" y2="120.6" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="124.071" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="36.0" y1="95.4" x2="40.0" y2="95.4" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="95.4" x2="324.0" y2="95.4" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="98.9286" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="36.0" y1="70.3" x2="40.0" y2="70.3" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="70.3" x2="324.0" y2="70.3" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="73.7857" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="36.0" y1="45.1" x2="40.0" y2="45.1" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="45.1" x2="324.0" y2="45.1" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="48.6429" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><line x1="36.0" y1="20.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="20.0" x2="324.0" y2="20.0" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="23.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14</text><text x="324" y="226" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B (mL)</text><text x="46" y="12" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><polyline points="40.0,183.4 41.8,183.3 43.5,183.2 45.3,183.0 47.1,182.9 48.9,182.7 50.6,182.6 52.4,182.5 54.2,182.3 56.0,182.2 57.8,182.1 59.5,181.9 61.3,181.8 63.1,181.6 64.8,181.5 66.6,181.4 68.4,181.2 70.2,181.1 72.0,180.9 73.7,180.8 75.5,180.6 77.3,180.5 79.0,180.3 80.8,180.2 82.6,180.0 84.4,179.9 86.2,179.7 87.9,179.6 89.7,179.4 91.5,179.3 93.2,179.1 95.0,179.0 96.8,178.8 98.6,178.6 100.3,178.5 102.1,178.3 103.9,178.1 105.7,178.0 107.5,177.8 109.2,177.6 111.0,177.4 112.8,177.2 114.5,177.1 116.3,176.9 118.1,176.7 119.9,176.5 121.7,176.3 123.4,176.1 125.2,175.9 127.0,175.6 128.8,175.4 130.5,175.2 132.3,175.0 134.1,174.7 135.8,174.5 137.6,174.2 139.4,174.0 141.2,173.7 142.9,173.4 144.7,173.1 146.5,172.8 148.3,172.5 150.1,172.2 151.8,171.8 153.6,171.4 155.4,171.0 157.2,170.6 158.9,170.2 160.7,169.7 162.5,169.2 164.2,168.6 166.0,168.0 167.8,167.4 169.6,166.6 171.3,165.7 173.1,164.7 173.5,164.5 174.9,163.4 176.7,161.8 177.7,160.6 178.4,159.6 179.9,156.8 180.2,155.8 181.0,152.6 181.6,147.9 181.9,141.9 182.0,135.4 182.0,108.0 182.0,80.6 182.1,74.1 182.4,68.1 183.0,63.5 183.8,60.3 184.1,59.3 185.6,56.6 186.3,55.6 187.3,54.4 189.1,52.8 190.5,51.9 190.9,51.7 192.7,50.7 194.4,49.9 196.2,49.2 198.0,48.6 199.8,48.0 201.5,47.6 203.3,47.1 205.1,46.7 206.8,46.3 208.6,46.0 210.4,45.7 212.2,45.4 213.9,45.1 215.7,44.8 217.5,44.6 219.3,44.3 221.1,44.1 222.8,43.9 224.6,43.7 226.4,43.5 228.2,43.3 229.9,43.1 231.7,43.0 233.5,42.8 235.2,42.6 237.0,42.5 238.8,42.4 240.6,42.2 242.3,42.1 244.1,41.9 245.9,41.8 247.7,41.7 249.4,41.6 251.2,41.5 253.0,41.4 254.8,41.3 256.6,41.1 258.3,41.0 260.1,40.9 261.9,40.9 263.6,40.8 265.4,40.7 267.2,40.6 269.0,40.5 270.8,40.4 272.5,40.3 274.3,40.2 276.1,40.2 277.9,40.1 279.6,40.0 281.4,39.9 283.2,39.9 284.9,39.8 286.7,39.7 288.5,39.7 290.3,39.6 292.1,39.5 293.8,39.5 295.6,39.4 297.4,39.4 299.1,39.3 300.9,39.2 302.7,39.2 304.5,39.1 306.2,39.1 308.0,39.0 309.8,39.0 311.6,38.9 313.4,38.9 315.1,38.8 316.9,38.8 318.7,38.7 320.4,38.7 322.2,38.6 324.0,38.6" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round"/><polyline points="40.0,158.3 41.8,158.1 43.5,158.0 45.3,157.9 47.1,157.7 48.9,157.6 50.6,157.5 52.4,157.3 54.2,157.2 56.0,157.1 57.8,156.9 59.5,156.8 61.3,156.6 63.1,156.5 64.8,156.4 66.6,156.2 68.4,156.1 70.2,155.9 72.0,155.8 73.7,155.6 75.5,155.5 77.3,155.4 79.0,155.2 80.8,155.1 82.6,154.9 84.4,154.8 86.2,154.6 87.9,154.5 89.7,154.3 91.5,154.1 93.2,154.0 95.0,153.8 96.8,153.7 98.6,153.5 100.3,153.3 102.1,153.2 103.9,153.0 105.7,152.8 107.5,152.6 109.2,152.5 111.0,152.3 112.8,152.1 114.5,151.9 116.3,151.7 118.1,151.5 119.9,151.3 121.7,151.1 123.4,150.9 125.2,150.7 127.0,150.5 128.8,150.3 130.5,150.1 132.3,149.8 134.1,149.6 135.8,149.3 137.6,149.1 139.4,148.8 141.2,148.5 142.9,148.3 144.7,148.0 146.5,147.7 148.3,147.3 150.1,147.0 151.8,146.7 153.6,146.3 155.4,145.9 157.2,145.5 158.9,145.0 160.7,144.6 162.5,144.1 164.2,143.5 166.0,142.9 167.8,142.2 169.6,141.4 171.3,140.6 173.1,139.5 173.5,139.3 174.9,138.3 176.7,136.7 177.7,135.4 178.4,134.4 179.9,131.6 180.2,130.6 181.0,127.4 181.6,122.8 181.9,117.0 182.0,111.8 182.0,108.0 182.0,104.2 182.1,99.0 182.4,93.2 183.0,88.6 183.8,85.5 184.1,84.5 185.6,81.7 186.3,80.7 187.3,79.5 189.1,78.0 190.5,77.0 190.9,76.8 192.7,75.8 194.4,75.0 196.2,74.3 198.0,73.7 199.8,73.2 201.5,72.7 203.3,72.3 205.1,71.8 206.8,71.5 208.6,71.1 210.4,70.8 212.2,70.5 213.9,70.2 215.7,70.0 217.5,69.7 219.3,69.5 221.1,69.3 222.8,69.0 224.6,68.8 226.4,68.6 228.2,68.5 229.9,68.3 231.7,68.1 233.5,67.9 235.2,67.8 237.0,67.6 238.8,67.5 240.6,67.4 242.3,67.2 244.1,67.1 245.9,67.0 247.7,66.8 249.4,66.7 251.2,66.6 253.0,66.5 254.8,66.4 256.6,66.3 258.3,66.2 260.1,66.1 261.9,66.0 263.6,65.9 265.4,65.8 267.2,65.7 269.0,65.6 270.8,65.5 272.5,65.5 274.3,65.4 276.1,65.3 277.9,65.2 279.6,65.2 281.4,65.1 283.2,65.0 284.9,64.9 286.7,64.9 288.5,64.8 290.3,64.7 292.1,64.7 293.8,64.6 295.6,64.6 297.4,64.5 299.1,64.4 300.9,64.4 302.7,64.3 304.5,64.3 306.2,64.2 308.0,64.2 309.8,64.1 311.6,64.1 313.4,64.0 315.1,63.9 316.9,63.9 318.7,63.9 320.4,63.8 322.2,63.8 324.0,63.7" fill="none" stroke="#2563eb" stroke-width="2.2" stroke-linejoin="round" stroke-dasharray="6 3"/><line x1="40.0" y1="108.0" x2="182.0" y2="108.0" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="182.0" y1="196.0" x2="182.0" y2="108.0" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><circle cx="182.0" cy="108.0" r="4.2" fill="#d97706" stroke="#ffffff" stroke-width="1.2"/><text x="194" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="300" y="35.0857" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">a</text><text x="300" y="70.2857" text-anchor="middle" font-size="13" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">b</text></svg>
:::

La courbe a trois parties : le pH monte peu (l'acide est en excès, OH⁻ est limitant), puis il saute brusquement autour de V_B,E (le **saut de pH**), enfin il varie peu (la soude est en excès). Le saut de la courbe a est plus grand que celui de la courbe b.

::: exemple Lire la courbe a

1. À l'équivalence, C_A·V_A = C_B·V_B,E avec C_A = C_B, donc V_B,E = V_A = 10,0 mL.
2. Le point E a pour ordonnée 7 : le mélange ne contient alors que Na⁺, Cl⁻ inertes et les ions de l'eau.
3. Pour V_B = 6,0 mL, les ions OH⁻ versés ont tous réagi : il reste de l'acide, le pH est inférieur à 7.
4. Pour V_B = 15,0 mL, tout l'acide a réagi : la soude versée en trop rend le pH supérieur à 7.

:::

::: piege
**Erreur : croire que la base est en excès parce qu'on en a versé.** C'est tentant : la burette s'est vidée. Mais avant l'équivalence chaque ion OH⁻ réagit aussitôt ; c'est l'acide qui reste en excès.
:::

::: propriete
**Fort et fort** — À l'équivalence, le pH vaut 7 à 25 °C. Le saut est d'autant plus grand que les concentrations sont grandes ; V_B,E dépend des quantités, pas du saut.
Cas : C_A = C_B = 10⁻¹ ou 10⁻³ mol·L⁻¹ donnent le même V_B,E = V_A, mais des sauts différents.
:::

::: verifie À toi : une autre prise d'essai
On dose 15,0 mL d'acide chlorhydrique par de la soude à 3,0·10⁻² mol·L⁻¹ ; V_B,E = 8,0 mL. Que vaut C_A ?

---

C_A·V_A = C_B·V_B,E, donc C_A = 3,0·10⁻² × 8,0/15,0 = 1,6·10⁻² mol·L⁻¹.
:::

::: retenir
Équivalence : n_A = n_B, C_A·V_A = C_B·V_B,E ; fort/fort : pH_E = 7 ; le saut croît avec les concentrations.
:::

## 🎯 Repérer le point d'équivalence sur la courbe

La courbe monte presque à la verticale autour de V_B,E : à l'œil, deux élèves lisent deux valeurs différentes.
Comment fixer le point E de façon reproductible ?

::: definition
**Point d'inflexion** — Point où la courbe change de concavité. Au milieu du saut, le point d'inflexion I est confondu, à la précision du tracé, avec le point d'équivalence E.
:::

::: figure Tangentes parallèles en A et B (bleu), sécante verticale coupant ces tangentes en M et N, parallèle (orange) par le milieu de [MN] : elle recoupe la courbe en I
<svg viewBox="0 0 340 236"><title>Méthode des tangentes parallèles</title><line x1="40.0" y1="196.0" x2="334.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="12.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="40" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="87.3" y1="196.0" x2="87.3" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="87.3333" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="134.7" y1="196.0" x2="134.7" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="134.667" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="182.0" y1="196.0" x2="182.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="182" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><line x1="229.3" y1="196.0" x2="229.3" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="229.333" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">16</text><line x1="276.7" y1="196.0" x2="276.7" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="276.667" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><line x1="324.0" y1="196.0" x2="324.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="324" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">24</text><line x1="36.0" y1="196.0" x2="40.0" y2="196.0" stroke="#0f172a" stroke-width="1.2"/><text x="33" y="199.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="36.0" y1="170.9" x2="40.0" y2="170.9" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="170.9" x2="324.0" y2="170.9" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="174.357" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="36.0" y1="145.7" x2="40.0" y2="145.7" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="145.7" x2="324.0" y2="145.7" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="149.214" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="36.0" y1="120.6" x2="40.0" y2="120.6" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="120.6" x2="324.0" y2="120.6" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="124.071" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="36.0" y1="95.4" x2="40.0" y2="95.4" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="95.4" x2="324.0" y2="95.4" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="98.9286" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="36.0" y1="70.3" x2="40.0" y2="70.3" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="70.3" x2="324.0" y2="70.3" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="73.7857" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="36.0" y1="45.1" x2="40.0" y2="45.1" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="45.1" x2="324.0" y2="45.1" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="48.6429" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><line x1="36.0" y1="20.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="20.0" x2="324.0" y2="20.0" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="23.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14</text><text x="324" y="226" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B (mL)</text><text x="46" y="12" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><polyline points="40.0,179.6 41.8,179.5 43.5,179.4 45.3,179.3 47.1,179.2 48.9,179.0 50.6,178.9 52.4,178.8 54.2,178.7 56.0,178.5 57.8,178.4 59.5,178.3 61.3,178.2 63.1,178.1 64.8,177.9 66.6,177.8 68.4,177.7 70.2,177.6 72.0,177.5 73.7,177.3 75.5,177.2 77.3,177.1 79.0,177.0 80.8,176.8 82.6,176.7 84.4,176.6 86.2,176.5 87.9,176.3 89.7,176.2 91.5,176.1 93.2,176.0 95.0,175.8 96.8,175.7 98.6,175.6 100.3,175.4 102.1,175.3 103.9,175.2 105.7,175.0 107.5,174.9 109.2,174.8 111.0,174.6 112.8,174.5 114.5,174.4 116.3,174.2 118.1,174.1 119.9,173.9 121.7,173.8 123.4,173.7 125.2,173.5 127.0,173.4 128.8,173.2 130.5,173.1 132.3,172.9 134.1,172.7 135.9,172.6 137.6,172.4 139.4,172.3 141.2,172.1 142.9,171.9 144.7,171.8 146.5,171.6 148.3,171.4 150.1,171.2 151.8,171.0 153.6,170.9 155.4,170.7 157.1,170.5 158.9,170.3 160.7,170.1 162.5,169.9 164.2,169.6 166.0,169.4 167.8,169.2 169.6,169.0 171.3,168.7 173.1,168.5 174.9,168.2 176.7,167.9 178.4,167.7 180.2,167.4 182.0,167.1 183.8,166.8 185.6,166.4 187.3,166.1 189.1,165.7 190.9,165.3 192.7,164.9 194.4,164.5 196.2,164.0 198.0,163.5 199.8,163.0 201.5,162.4 203.3,161.7 205.1,160.9 206.8,160.0 208.6,159.0 210.4,157.8 212.2,156.2 214.0,153.9 215.7,150.1 216.7,145.9 217.1,141.3 217.4,135.3 217.5,128.7 217.5,108.0 217.5,87.3 217.6,80.7 217.9,74.7 218.3,70.1 219.3,66.0 221.0,62.2 222.8,60.0 224.6,58.5 226.4,57.3 228.2,56.3 229.9,55.5 231.7,54.8 233.5,54.2 235.2,53.6 237.0,53.2 238.8,52.7 240.6,52.3 242.4,51.9 244.1,51.6 245.9,51.3 247.7,51.0 249.5,50.7 251.2,50.4 253.0,50.1 254.8,49.9 256.5,49.7 258.3,49.5 260.1,49.3 261.9,49.1 263.6,48.9 265.4,48.7 267.2,48.5 269.0,48.4 270.8,48.2 272.5,48.0 274.3,47.9 276.1,47.8 277.9,47.6 279.6,47.5 281.4,47.4 283.2,47.2 285.0,47.1 286.7,47.0 288.5,46.9 290.3,46.8 292.0,46.7 293.8,46.6 295.6,46.5 297.4,46.4 299.1,46.3 300.9,46.2 302.7,46.1 304.5,46.0 306.2,45.9 308.0,45.8 309.8,45.7 311.6,45.7 313.4,45.6 315.1,45.5 316.9,45.4 318.7,45.4 320.4,45.3 322.2,45.2 324.0,45.1" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round"/><line x1="111.0" y1="177.9" x2="264.8" y2="154.6" stroke="#2563eb" stroke-width="1.3"/><line x1="170.2" y1="62.7" x2="312.2" y2="41.2" stroke="#2563eb" stroke-width="1.3"/><line x1="217.5" y1="188.5" x2="217.5" y2="32.6" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="146.5" y1="119.4" x2="288.5" y2="97.9" stroke="#d97706" stroke-width="1.5" stroke-dasharray="6 3"/><circle cx="176.1" cy="168.0" r="4.2" fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/><text x="170.083" y="160.029" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="250.2" cy="50.6" r="4.2" fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/><text x="258.16" y="68.5569" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="217.5" cy="161.8" r="4.2" fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/><text x="227.5" y="175.756" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><circle cx="217.5" cy="55.5" r="4.2" fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/><text x="207.5" y="51.5035" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><circle cx="217.5" cy="108.6" r="4.2" fill="#d97706" stroke="#ffffff" stroke-width="1.2"/><text x="228.5" y="122.63" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text></svg>
:::

La **méthode des tangentes parallèles** : on trace la tangente en un point A d'une partie concave, puis la tangente parallèle en B, de l'autre côté du saut ; une sécante les coupe en M et N ; la parallèle menée par le milieu de [MN] recoupe la courbe en I.
La **méthode de la courbe dérivée** : un logiciel trace dpH/dV ; V_E est l'abscisse de son extremum.

::: exemple Encadrer V_E à partir des mesures

On a relevé, près du saut :

| V_B (mL) | 11,8 | 12,0 | 12,2 | 12,4 | 12,6 |
| --- | --- | --- | --- | --- | --- |
| pH | 5,57 | 5,79 | 6,26 | 10,21 | 10,70 |

1. On calcule la variation de pH par pas de 0,2 mL : 0,22 ; 0,47 ; 3,95 ; 0,49.
2. La variation la plus forte a lieu entre 12,2 et 12,4 mL, là où la pente de la courbe est la plus grande.
3. On prend V_E au milieu de cet intervalle : V_E ≈ 12,3 mL, à 0,1 mL près.

:::

::: piege
**Erreur : prendre pour V_E le volume où le pH vaut 7.** C'est tentant, car 7 est le pH à l'équivalence du dosage fort/fort. Mais pour un acide faible ou une base faible, pH_E diffère de 7 : on cherche l'inflexion du saut, pas un pH fixé.
:::

::: propriete
**Deux méthodes approchées** — Elles donnent V_E et pH_E à la précision du tracé. Pour une courbe décroissante, dpH/dV est négative : V_E est à son minimum.
:::

::: verifie À toi : la dérivée d'une courbe
Sur la dérivée d'un dosage de 20,0 mL d'acide par de la soude à 5,0·10⁻² mol·L⁻¹, le maximum est à 16,0 mL. Que vaut C_A ?

---

V_E = 16,0 mL, donc C_A = 5,0·10⁻² × 16,0/20,0 = 4,0·10⁻² mol·L⁻¹.
:::

::: retenir
E se lit au point d'inflexion du saut : tangentes parallèles (milieu de [MN]) ou extremum de dpH/dV.
:::

## ⚗️ Acide faible dosé par une base forte

On dose 10,0 mL d'acide propanoïque C₂H₅CO₂H à 5,0·10⁻² mol·L⁻¹ (pKₐ = 4,87) par de la soude à 4,0·10⁻² mol·L⁻¹.
La courbe est-elle la même que pour l'acide chlorhydrique ?

::: definition
**Demi-équivalence** — État obtenu pour V_B = V_E/2 : la moitié de l'acide AH a été transformée en A⁻, donc [A⁻] = [AH], et Kₐ = [A⁻]·[H₃O⁺]/[AH] donne **pH = pKₐ**. Le pKₐ se lit là, et non à l'équivalence, où l'acide AH a disparu.
:::

::: figure Dosage de l'acide propanoïque (courbe calculée) : D est la demi-équivalence (6,25 mL ; 4,87), E l'équivalence (12,5 mL ; 8,6)
<svg viewBox="0 0 340 236"><title>Dosage d'un acide faible par une base forte</title><line x1="40.0" y1="196.0" x2="334.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="12.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="40" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="75.5" y1="196.0" x2="75.5" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="75.5" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,5</text><line x1="111.0" y1="196.0" x2="111.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="111" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><line x1="146.5" y1="196.0" x2="146.5" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="146.5" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7,5</text><line x1="182.0" y1="196.0" x2="182.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="182" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="217.5" y1="196.0" x2="217.5" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="217.5" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12,5</text><line x1="253.0" y1="196.0" x2="253.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="253" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><line x1="288.5" y1="196.0" x2="288.5" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="288.5" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">17,5</text><line x1="324.0" y1="196.0" x2="324.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="324" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><line x1="36.0" y1="196.0" x2="40.0" y2="196.0" stroke="#0f172a" stroke-width="1.2"/><text x="33" y="199.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="36.0" y1="170.9" x2="40.0" y2="170.9" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="170.9" x2="324.0" y2="170.9" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="174.357" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="36.0" y1="145.7" x2="40.0" y2="145.7" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="145.7" x2="324.0" y2="145.7" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="149.214" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="36.0" y1="120.6" x2="40.0" y2="120.6" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="120.6" x2="324.0" y2="120.6" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="124.071" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="36.0" y1="95.4" x2="40.0" y2="95.4" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="95.4" x2="324.0" y2="95.4" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="98.9286" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="36.0" y1="70.3" x2="40.0" y2="70.3" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="70.3" x2="324.0" y2="70.3" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="73.7857" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="36.0" y1="45.1" x2="40.0" y2="45.1" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="45.1" x2="324.0" y2="45.1" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="48.6429" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><line x1="36.0" y1="20.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="20.0" x2="324.0" y2="20.0" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="23.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14</text><text x="324" y="226" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_B (mL)</text><text x="46" y="12" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><polyline points="40.0,157.2 41.8,155.5 43.5,153.9 45.3,152.5 47.1,151.3 48.9,150.3 50.6,149.4 52.4,148.6 54.2,147.9 56.0,147.2 57.8,146.6 59.5,146.1 61.3,145.5 63.1,145.1 64.8,144.6 66.6,144.2 68.4,143.8 70.2,143.4 72.0,143.0 73.7,142.6 75.5,142.3 77.3,142.0 79.0,141.6 80.8,141.3 82.6,141.0 84.4,140.7 86.2,140.5 87.9,140.2 89.7,139.9 91.5,139.6 93.2,139.4 95.0,139.1 96.8,138.9 98.6,138.6 100.3,138.4 102.1,138.1 103.9,137.9 105.7,137.7 107.5,137.4 109.2,137.2 111.0,137.0 112.8,136.8 114.5,136.5 116.3,136.3 118.1,136.1 119.9,135.9 121.7,135.6 123.4,135.4 125.2,135.2 127.0,135.0 128.8,134.8 130.5,134.5 132.3,134.3 134.1,134.1 135.8,133.9 137.6,133.7 139.4,133.5 141.2,133.2 142.9,133.0 144.7,132.8 146.5,132.6 148.3,132.3 150.1,132.1 151.8,131.9 153.6,131.6 155.4,131.4 157.2,131.1 158.9,130.9 160.7,130.7 162.5,130.4 164.2,130.1 166.0,129.9 167.8,129.6 169.6,129.3 171.3,129.1 173.1,128.8 174.9,128.5 176.7,128.2 178.4,127.9 180.2,127.5 182.0,127.2 183.8,126.9 185.6,126.5 187.3,126.1 189.1,125.7 190.9,125.3 192.7,124.9 194.4,124.4 196.2,123.9 198.0,123.4 199.8,122.8 201.5,122.1 203.3,121.4 205.1,120.7 206.8,119.8 208.6,118.7 209.0,118.5 210.4,117.4 212.2,115.8 213.2,114.5 213.9,113.5 215.4,110.7 215.7,109.7 216.5,106.5 217.1,101.9 217.4,96.1 217.5,91.1 217.5,87.8 217.5,84.4 217.6,79.5 217.9,73.7 218.5,69.1 219.3,66.0 219.6,65.0 221.1,62.2 221.8,61.2 222.8,60.0 224.6,58.5 226.0,57.5 226.4,57.3 228.2,56.3 229.9,55.5 231.7,54.8 233.5,54.2 235.2,53.6 237.0,53.2 238.8,52.7 240.6,52.3 242.3,51.9 244.1,51.6 245.9,51.3 247.7,51.0 249.4,50.7 251.2,50.4 253.0,50.1 254.8,49.9 256.6,49.7 258.3,49.5 260.1,49.3 261.9,49.1 263.6,48.9 265.4,48.7 267.2,48.5 269.0,48.4 270.8,48.2 272.5,48.0 274.3,47.9 276.1,47.8 277.9,47.6 279.6,47.5 281.4,47.4 283.2,47.2 284.9,47.1 286.7,47.0 288.5,46.9 290.3,46.8 292.1,46.7 293.8,46.6 295.6,46.5 297.4,46.4 299.1,46.3 300.9,46.2 302.7,46.1 304.5,46.0 306.2,45.9 308.0,45.8 309.8,45.7 311.6,45.7 313.4,45.6 315.1,45.5 316.9,45.4 318.7,45.4 320.4,45.3 322.2,45.2 324.0,45.1" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round"/><line x1="40.0" y1="134.8" x2="128.8" y2="134.8" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="128.8" y1="196.0" x2="128.8" y2="134.8" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="40.0" y1="87.8" x2="217.5" y2="87.8" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="217.5" y1="196.0" x2="217.5" y2="87.8" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><circle cx="128.8" cy="134.8" r="4.2" fill="#2563eb" stroke="#ffffff" stroke-width="1.2"/><text x="128.75" y="125.777" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><circle cx="217.5" cy="87.8" r="4.2" fill="#d97706" stroke="#ffffff" stroke-width="1.2"/><text x="229.5" y="93.779" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text></svg>
:::

La courbe part d'un pH plus élevé que pour un acide fort de même concentration, a un point d'inflexion en D (pente minimale) et un autre en E, au milieu du saut. À l'équivalence, tout se passe comme si l'on avait dissous le sel C₂H₅CO₂Na : Na⁺ est inerte, C₂H₅CO₂⁻ est une base faible, d'où pH_E > 7.

::: exemple Calculer pH_E

1. V_E = C_A·V_A/C_B = 5,0·10⁻² × 10,0/4,0·10⁻² = 12,5 mL.
2. La base A⁻ formée, 5,0·10⁻⁴ mol, occupe 22,5 mL : C = 2,22·10⁻² mol·L⁻¹.
3. A⁻ réagit peu avec l'eau : pH_E = ½ (pKₑ + pKₐ + log C) (chapitre 5), soit ½ (14 + 4,87 − 1,65) = 8,61.

:::

::: piege
**Erreur : « à l'équivalence, le pH vaut 7 ».** C'est tentant, car l'acide est entièrement neutralisé. Mais la base conjuguée A⁻ réagit avec l'eau : A⁻ + H₂O ⇄ AH + OH⁻, et la solution est basique.
:::

::: propriete
**Acide faible et base forte** — pH_E > 7 à 25 °C ; à la demi-équivalence, pH = pKₐ. Cette égalité suppose que la réaction de l'acide avec l'eau reste faible, ce qui est le cas des dosages du programme.
Cas : avec un acide fort, il n'y a ni inflexion à la demi-équivalence ni lecture de pKₐ.
:::

::: verifie À toi : l'acide lactique
Dans le dosage d'un acide lactique par la soude, V_E = 14,0 mL et le pH vaut 3,80 pour 7,0 mL. Que vaut pKₐ ?

---

7,0 mL = V_E/2 : c'est la demi-équivalence, donc pKₐ = 3,80.
:::

::: retenir
Acide faible : pH = pKₐ à V_E/2, pH_E > 7 car la base conjuguée reste dans le bécher.
:::

## 🧫 Base faible dosée par un acide fort, et reconnaître la force

On dose 10,0 mL d'une base faible B à 3,0·10⁻² mol·L⁻¹ par de l'acide chlorhydrique à 2,0·10⁻² mol·L⁻¹ (pKₐ(BH⁺/B) = 9,50, valeur d'illustration).
Que change le fait que la solution dosée soit une base faible ?

::: definition
**Dosage d'une base faible** — La réaction B + H₃O⁺ → BH⁺ + H₂O est totale. À la demi-équivalence, [B] = [BH⁺] et pH = pKₐ(BH⁺/B). À l'équivalence, seul l'acide faible BH⁺ (avec Cl⁻ inerte) reste : pH_E < 7.
:::

::: figure Dosage de la base faible (courbe calculée) : le pH décroît, D est la demi-équivalence (7,5 mL ; 9,5), E l'équivalence (15 mL ; 5,7)
<svg viewBox="0 0 340 236"><title>Dosage d'une base faible par un acide fort</title><line x1="40.0" y1="196.0" x2="334.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="12.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="196.0" x2="40.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="40" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="96.8" y1="196.0" x2="96.8" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="96.8" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><line x1="153.6" y1="196.0" x2="153.6" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="153.6" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="210.4" y1="196.0" x2="210.4" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="210.4" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><line x1="267.2" y1="196.0" x2="267.2" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="267.2" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><line x1="324.0" y1="196.0" x2="324.0" y2="200.0" stroke="#0f172a" stroke-width="1.2"/><text x="324" y="211" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">25</text><line x1="36.0" y1="196.0" x2="40.0" y2="196.0" stroke="#0f172a" stroke-width="1.2"/><text x="33" y="199.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="36.0" y1="170.9" x2="40.0" y2="170.9" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="170.9" x2="324.0" y2="170.9" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="174.357" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="36.0" y1="145.7" x2="40.0" y2="145.7" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="145.7" x2="324.0" y2="145.7" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="149.214" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="36.0" y1="120.6" x2="40.0" y2="120.6" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="120.6" x2="324.0" y2="120.6" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="124.071" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="36.0" y1="95.4" x2="40.0" y2="95.4" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="95.4" x2="324.0" y2="95.4" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="98.9286" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="36.0" y1="70.3" x2="40.0" y2="70.3" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="70.3" x2="324.0" y2="70.3" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="73.7857" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="36.0" y1="45.1" x2="40.0" y2="45.1" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="45.1" x2="324.0" y2="45.1" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="48.6429" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><line x1="36.0" y1="20.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="20.0" x2="324.0" y2="20.0" stroke="#e2e8f0" stroke-width="0.8"/><text x="33" y="23.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14</text><text x="324" y="226" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V_A (mL)</text><text x="46" y="12" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><polyline points="40.0,57.9 41.8,58.9 43.5,59.8 45.3,60.7 47.1,61.5 48.9,62.3 50.6,63.0 52.4,63.6 54.2,64.2 56.0,64.8 57.8,65.4 59.5,65.9 61.3,66.3 63.1,66.8 64.8,67.2 66.6,67.6 68.4,68.0 70.2,68.4 72.0,68.8 73.7,69.1 75.5,69.5 77.3,69.8 79.0,70.1 80.8,70.4 82.6,70.7 84.4,71.0 86.2,71.3 87.9,71.5 89.7,71.8 91.5,72.1 93.2,72.4 95.0,72.6 96.8,72.9 98.6,73.1 100.3,73.4 102.1,73.6 103.9,73.8 105.7,74.1 107.5,74.3 109.2,74.6 111.0,74.8 112.8,75.0 114.5,75.2 116.3,75.5 118.1,75.7 119.9,75.9 121.7,76.2 123.4,76.4 125.2,76.6 127.0,76.8 128.8,77.1 130.5,77.3 132.3,77.5 134.1,77.7 135.8,78.0 137.6,78.2 139.4,78.4 141.2,78.7 142.9,78.9 144.7,79.1 146.5,79.4 148.3,79.6 150.1,79.9 151.8,80.1 153.6,80.4 155.4,80.6 157.2,80.9 158.9,81.2 160.7,81.4 162.5,81.7 164.2,82.0 166.0,82.3 167.8,82.6 169.6,82.9 171.3,83.2 173.1,83.5 174.9,83.9 176.7,84.2 178.4,84.6 180.2,85.0 182.0,85.4 183.8,85.8 185.6,86.2 187.3,86.7 189.1,87.2 190.9,87.8 192.7,88.3 194.4,89.0 196.2,89.7 198.0,90.5 199.8,91.4 201.5,92.4 203.3,93.7 203.6,93.9 205.1,95.3 206.8,97.6 207.0,97.8 208.6,101.4 208.7,101.7 209.6,105.9 210.1,110.5 210.3,116.2 210.4,121.0 210.4,124.2 210.4,127.4 210.5,132.2 210.7,138.0 211.2,142.5 212.1,146.7 212.2,146.9 213.8,150.4 213.9,150.6 215.7,152.8 217.2,154.1 217.5,154.4 219.3,155.6 221.1,156.5 222.8,157.3 224.6,158.0 226.4,158.6 228.2,159.2 229.9,159.7 231.7,160.1 233.5,160.5 235.2,160.9 237.0,161.2 238.8,161.5 240.6,161.8 242.3,162.1 244.1,162.4 245.9,162.6 247.7,162.9 249.4,163.1 251.2,163.3 253.0,163.5 254.8,163.7 256.6,163.9 258.3,164.1 260.1,164.2 261.9,164.4 263.6,164.6 265.4,164.7 267.2,164.9 269.0,165.0 270.8,165.1 272.5,165.3 274.3,165.4 276.1,165.5 277.9,165.6 279.6,165.7 281.4,165.9 283.2,166.0 284.9,166.1 286.7,166.2 288.5,166.3 290.3,166.4 292.1,166.5 293.8,166.5 295.6,166.6 297.4,166.7 299.1,166.8 300.9,166.9 302.7,167.0 304.5,167.0 306.2,167.1 308.0,167.2 309.8,167.3 311.6,167.3 313.4,167.4 315.1,167.5 316.9,167.5 318.7,167.6 320.4,167.7 322.2,167.7 324.0,167.8" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round"/><line x1="40.0" y1="76.6" x2="125.2" y2="76.6" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="125.2" y1="196.0" x2="125.2" y2="76.6" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="40.0" y1="124.2" x2="210.4" y2="124.2" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="210.4" y1="196.0" x2="210.4" y2="124.2" stroke="#64748b" stroke-width="1.1" stroke-dasharray="5 4"/><circle cx="125.2" cy="76.6" r="4.2" fill="#2563eb" stroke="#ffffff" stroke-width="1.2"/><text x="125.2" y="67.5714" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><circle cx="210.4" cy="124.2" r="4.2" fill="#d97706" stroke="#ffffff" stroke-width="1.2"/><text x="222.4" y="128.219" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text></svg>
:::

Pour comparer deux bases faibles, on compare les pKₐ lus à la demi-équivalence : plus le pKₐ de BH⁺/B est grand, plus B est forte. Pour deux acides, c'est l'inverse : plus le pKₐ est petit, plus l'acide est fort.

::: exemple Décider si la base est faible

1. Le pH initial de la courbe vaut 10,98 pour une concentration C = 3,0·10⁻² mol·L⁻¹.
2. Une base forte aurait [OH⁻] = C, donc pH = 14 + log C = 12,48.
3. Le pH mesuré est plus petit : [OH⁻] < C, la base n'est pas totalement ionisée, elle est faible.
4. Autre indice : pH_E = 5,7 < 7, alors qu'une base forte donnerait 7.

:::

::: piege
**Erreur : juger la force sur la seule valeur du pH.** C'est tentant : « pH élevé, donc base forte ». Mais un pH dépend aussi de la concentration : il faut comparer [OH⁻] (ou [H₃O⁺]) à C.
:::

::: propriete
**Trois signatures d'une courbe** — fort/fort : pH_E = 7 ; acide faible : pH_E > 7 ; base faible : pH_E < 7. La présence d'un point d'inflexion à la demi-équivalence signale un réactif dosé faible.
Cas : à concentrations et volumes égaux, deux solutions dosées exigent le même V_E, qu'elles soient fortes ou faibles.
:::

::: verifie À toi : comparer deux acides
AH₁ a un pH de 4,2 à la demi-équivalence, AH₂ de 3,1. Quel acide est le plus fort ?

---

pKₐ₁ = 4,2 et pKₐ₂ = 3,1 : le plus petit pKₐ correspond à AH₂, qui est le plus fort.
:::

::: retenir
Base faible : pH = pKₐ à V_E/2, pH_E < 7 ; la force d'une base croît avec le pKₐ de son acide conjugué.
:::

## 🎨 Les indicateurs colorés

Sans pH-mètre, l'élève doit tout de même repérer l'équivalence.
Quel colorant changera de teinte au bon moment ?

::: definition
**Indicateur coloré de pH** — Couple acide/base faible dont les deux formes ont des teintes différentes. Dans sa **zone de virage**, les deux formes coexistent en proportions comparables : c'est la **teinte sensible**.
:::

::: figure Zones de virage de quatre indicateurs ; le trait pointillé orange marque pH = 7
<svg viewBox="0 0 340 172"><title>Zones de virage de quatre indicateurs sur l'axe des pH</title><line x1="96.0" y1="146.0" x2="330.0" y2="146.0" stroke="#0f172a" stroke-width="1.6"/><line x1="96.0" y1="146.0" x2="96.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="96" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="122.0" y1="146.0" x2="122.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="122" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><line x1="148.0" y1="146.0" x2="148.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="148" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="174.0" y1="146.0" x2="174.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="174" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><line x1="200.0" y1="146.0" x2="200.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="200" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="226.0" y1="146.0" x2="226.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="226" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><line x1="252.0" y1="146.0" x2="252.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="252" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><line x1="278.0" y1="146.0" x2="278.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="278" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">9</text><line x1="304.0" y1="146.0" x2="304.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="304" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><line x1="330.0" y1="146.0" x2="330.0" y2="150.0" stroke="#0f172a" stroke-width="1.2"/><text x="330" y="163" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">11</text><text x="334" y="139" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><text x="6" y="30" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">hélianthine</text><rect x="124.6" y="18" width="33.8" height="17" rx="3" fill="#0f6e56" opacity="0.35" stroke="#0f172a" stroke-width="1"/><text x="6" y="62" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">rouge de méthyle</text><rect x="168.8" y="50" width="31.2" height="17" rx="3" fill="#0f6e56" opacity="0.35" stroke="#0f172a" stroke-width="1"/><text x="6" y="94" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">BBT</text><rect x="200.0" y="82" width="41.6" height="17" rx="3" fill="#0f6e56" opacity="0.35" stroke="#0f172a" stroke-width="1"/><text x="6" y="126" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">phénolphtaléine</text><rect x="257.2" y="114" width="46.8" height="17" rx="3" fill="#0f6e56" opacity="0.35" stroke="#0f172a" stroke-width="1"/><line x1="226.0" y1="10.0" x2="226.0" y2="146.0" stroke="#d97706" stroke-width="1.3" stroke-dasharray="5 4"/></svg>
:::

| indicateur | zone de virage | forme acide | forme basique |
| --- | --- | --- | --- |
| hélianthine | 3,1 – 4,4 | rouge | jaune |
| rouge de méthyle | 4,8 – 6,0 | rouge | jaune |
| bleu de bromothymol (BBT) | 6,0 – 7,6 | jaune | bleu |
| phénolphtaléine | 8,2 – 10,0 | incolore | rose-violet |

::: exemple Choisir pour le dosage de l'acide propanoïque

1. Sa courbe a pH_E = 8,6 : on cherche une zone de virage qui contient cette valeur.
2. La phénolphtaléine (8,2 – 10,0) la contient ; le BBT (6,0 – 7,6) non.
3. Avec le BBT, le changement de teinte aurait lieu avant E : le volume lu serait trop petit.

:::

::: piege
**Erreur : prendre le BBT pour tous les dosages.** C'est tentant, car il contient 7. Mais l'indicateur doit contenir le pH_E du dosage effectué, qui n'est 7 que pour fort/fort.
:::

::: methode
**Choisir un indicateur** — Déterminer le signe de pH_E − 7 (ou sa valeur), puis retenir l'indicateur dont la zone de virage le contient, ou en est la plus proche. On en met quelques gouttes, car il est lui-même un acide ou une base.
Cas : base faible dosée (pH_E vers 5,5) : rouge de méthyle.
:::

::: verifie À toi : pH_E = 5,2
Une base faible dosée par l'acide chlorhydrique a pH_E = 5,2. Que choisir ?

---

Le rouge de méthyle, dont la zone 4,8 – 6,0 contient 5,2.
:::

::: retenir
Indicateur convenable : sa zone de virage contient pH_E.
:::

## 🍾 Du volume à l'équivalence à la teneur

Un vinaigre est trop concentré pour être dosé directement. On en prélève 5,0 mL que l'on complète à 250 mL dans une fiole jaugée, puis on dose 20,0 mL de la solution obtenue par de la soude à 2,0·10⁻² mol·L⁻¹ : V_E = 18,5 mL.
Que contient le vinaigre ?

::: definition
**Facteur de dilution** — F = volume de la solution fille / volume prélevé. La solution mère a une concentration C₀ = F·C₁, C₁ étant celle de la solution dosée.
**Pourcentage massique** — Masse de l'espèce dosée pour 100 g d'échantillon. Le **degré acétique** d'un vinaigre se définit selon l'énoncé : masse (en g) d'acide éthanoïque dans 100 mL, ou dans 100 g.
:::

::: figure La dilution puis le dosage : la prise d'essai contient la solution fille, et l'on remonte vers la solution mère par le facteur F
<svg viewBox="0 0 340 110"><title>Chaîne de calcul : vinaigre, dilution, prise d'essai, dosage</title><rect x="6" y="30" width="88" height="44" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="126" y="30" width="88" height="44" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="246" y="30" width="88" height="44" rx="6" fill="#0f6e56" opacity="0.12"/><text x="50" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">vinaigre</text><text x="50" y="66" text-anchor="middle" font-size="12" fill="#0f172a">C₀</text><text x="170" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">fiole 250 mL</text><text x="170" y="66" text-anchor="middle" font-size="12" fill="#0f172a">C₁</text><text x="290" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">bécher</text><text x="290" y="66" text-anchor="middle" font-size="12" fill="#0f172a">20,0 mL</text><line x1="96" y1="52" x2="118" y2="52" stroke="#0f172a" stroke-width="1.6"/><polygon points="124,52 116,48 116,56" fill="#0f172a"/><line x1="216" y1="52" x2="238" y2="52" stroke="#0f172a" stroke-width="1.6"/><polygon points="244,52 236,48 236,56" fill="#0f172a"/><text x="110" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">× 1/50</text><text x="170" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#d97706">retour : C₀ = 50 C₁</text></svg>
:::

L'eau ajoutée dans le bécher, elle, ne change pas V_E (aucune quantité d'acide n'est ajoutée ni retirée) ni le pH à la demi-équivalence (pKₐ ne dépend que de la température) ; pH_E se rapproche de 7, la base ou l'acide conjugué étant plus dilué.

::: exemple Du V_E au pourcentage

1. À l'équivalence : C₁ = 2,0·10⁻² × 18,5/20,0 = 1,85·10⁻² mol·L⁻¹.
2. F = 250/5,0 = 50, donc C₀ = 50 × 1,85·10⁻² = 0,925 mol·L⁻¹.
3. M = 60 g·mol⁻¹ : 100 mL de vinaigre contiennent 0,925 × 60 × 0,100 = 5,55 g d'acide éthanoïque.
4. Avec ρ = 1,01 g·mL⁻¹, 100 mL pèsent 101 g : le pourcentage massique est 5,55 × 100/101 = 5,5 %.

:::

::: piege
**Erreur : oublier la dilution.** C'est tentant, car le calcul du dosage donne un résultat tout de suite. Mais il décrit la solution dosée : C₁ est 50 fois plus petite que celle du vinaigre.
:::

::: methode
**Chaîne de calcul** — V_E donne C₁ (ou la quantité dans la prise d'essai), puis F donne la solution mère, puis M donne la masse, enfin la masse de l'échantillon donne le pourcentage.
Cas : pour un solide dissous, on multiplie la quantité de la prise d'essai par V_solution/V_prise au lieu d'un facteur F.
:::

::: verifie À toi : une solution de soude
Une soude commerciale est diluée 20 fois ; la solution dosée a C₁ = 0,12 mol·L⁻¹. Que vaut C₀ ?

---

C₀ = F·C₁ = 20 × 0,12 = 2,4 mol·L⁻¹.
:::

::: retenir
C₀ = F·C₁ ; masse = C·M·V ; pourcentage = masse d'espèce × 100 / masse d'échantillon ; l'eau dans le bécher ne change pas V_E.
:::

> 🏆 Tu sais passer d'une courbe de dosage à une concentration, à un pKₐ et à une teneur, en choisissant ton montage et ton indicateur.
