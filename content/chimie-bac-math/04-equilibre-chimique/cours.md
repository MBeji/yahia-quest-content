# ⚖️ Équilibre chimique — quand une réaction s'arrête avant la fin

> 💡 « Quand les quantités cessent de changer, la réaction n'est pas forcément finie : parfois, elle se poursuit… dans les deux sens à la fois. »

L'essence de jasmin renferme l'éthanoate de benzyle, un ester que l'on sait fabriquer au laboratoire à partir d'un acide et d'un alcool. Pourtant, même après un long chauffage sans rien retirer du ballon, il reste de l'acide et de l'alcool. Huit notions expliquent pourquoi : l'avancement maximal, les réactions totales et limitées, le suivi de l'estérification par dosage, l'hydrolyse et la réaction inverse, le taux d'avancement final, l'état d'équilibre chimique, le rôle de la composition initiale et l'interprétation à l'échelle des molécules. On s'appuie sur l'avancement, le tableau descriptif et le réactif limitant (chapitre 1), la vitesse d'une réaction (chapitre 2) et les facteurs cinétiques (chapitre 3).

## 📏 L'avancement maximal

On introduit dans une enceinte n(Fe) = 0,20 mol de fer solide et 0,60 L de dioxygène (volume molaire : 24 L·mol⁻¹), pour former l'oxyde FeO : 2 Fe + O₂ → 2 FeO.
Jusqu'où l'avancement x peut-il aller, au plus ?

Les quantités de matière se calculent selon la donnée : n = C·V (soluté), n = m/M (masse), n = V/V_M (gaz), et pour un liquide pur de densité d = ρ/ρ_eau, n = d·ρ_eau·V/M, avec ρ_eau = 1,00 g·mL⁻¹.

::: definition
**Avancement maximal** — L'avancement maximal, noté x_max, est la valeur de l'avancement final x_f si le système évolue jusqu'à la disparition du réactif limitant.
:::

|                    | 2 Fe          | O₂           | 2 FeO |
| ------------------ | ------------- | ------------ | ----- |
| état initial (mol) | 0,20          | 0,025        | 0     |
| état final (mol)   | 0,20 − 2x_f   | 0,025 − x_f  | 2x_f  |

::: exemple Trouver x_max pour deux systèmes

1. Système S₁ : n(O₂) = V/V_M = 0,60/24 = 0,025 mol.
2. O₂ s'épuiserait pour x = 0,025 mol, Fe pour x = 0,20/2 = 0,10 mol : le plus petit est atteint en premier, donc O₂ est limitant et x_max = 0,025 mol.
3. Système S₂ : 2,8 g de fer (M = 56 g·mol⁻¹) et 0,06 mol de O₂ donnent Fe₂O₃ : 4 Fe + 3 O₂ → 2 Fe₂O₃. n(Fe) = m/M = 2,8/56 = 0,050 mol.
4. Fe s'épuiserait pour x = 0,050/4 = 0,0125 mol, O₂ pour x = 0,06/3 = 0,020 mol : Fe est limitant et x_max = 0,0125 mol.

:::

::: piege
**Erreur : désigner le réactif le moins abondant.** On met 0,060 mol de Fe et 0,040 mol de O₂ pour 2 Fe + O₂ → 2 FeO : on croit O₂ limitant, car 0,040 < 0,060. Or Fe s'épuise pour x = 0,060/2 = 0,030 mol, avant O₂ (x = 0,040 mol) : Fe est limitant. L'erreur tente parce que les deux quantités se comparent d'un coup d'œil ; mais il faut d'abord diviser chaque quantité par son coefficient.
:::

::: propriete
**Désigner le réactif limitant** — Calculer n₀/coefficient pour chaque réactif : le plus petit quotient désigne le limitant et donne x_max.
Cas limite : si les quotients sont égaux, le mélange est stœchiométrique ; les réactifs s'épuiseraient ensemble.
:::

::: verifie À toi : un autre mélange fer-dioxygène
On met 11,2 g de fer (M = 56 g·mol⁻¹) et 2,4 L de O₂ (24 L·mol⁻¹) : 4 Fe + 3 O₂ → 2 Fe₂O₃. Calculer x_max.

---

n(Fe) = 0,20 mol et n(O₂) = 0,10 mol. Quotients : 0,20/4 = 0,050 et 0,10/3 ≈ 0,033 : O₂ est limitant et x_max ≈ 0,033 mol.
:::

::: retenir
x_max est l'avancement atteint si le réactif limitant disparaît : c'est le plus petit des quotients n₀/coefficient.
:::

## 🧫 Réaction totale ou réaction limitée

On mélange des ions iodure et des ions peroxodisulfate, avec n(I⁻) = 2,0·10⁻² mol et n(S₂O₈²⁻) = 5,0·10⁻⁴ mol : 2 I⁻ + S₂O₈²⁻ → I₂ + 2 SO₄²⁻. L'avancement croît, puis ne change plus au bout d'une trentaine de minutes.
La réaction s'est-elle arrêtée parce qu'un réactif a disparu ?

::: figure Avancement x en fonction du temps : la courbe monte puis se stabilise sur la ligne pointillée x = 5,0·10⁻⁴ mol
<svg viewBox="0 0 340 236"><title>Avancement x en fonction du temps, iodure et peroxodisulfate</title><line x1="108.4" y1="26" x2="108.4" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="162.8" y1="26" x2="162.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="217.2" y1="26" x2="217.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="271.6" y1="26" x2="271.6" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326.0" y1="26" x2="326.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="162.7" x2="326" y2="162.7" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="135.3" x2="326" y2="135.3" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="108.0" x2="326" y2="108.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="80.7" x2="326" y2="80.7" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="53.3" x2="326" y2="53.3" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="26.0" x2="326" y2="26.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="54" y1="190" x2="54" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="54,14 50,22 58,22" fill="#0f172a"/><text x="54.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="108.4" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="162.8" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="217.2" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">24</text><text x="271.6" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">32</text><text x="326.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="48.0" y="194.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="48.0" y="166.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="48.0" y="139.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="48.0" y="112.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="48.0" y="84.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="48.0" y="57.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="48.0" y="30.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="334.0" y="218.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (min)</text><text x="60.0" y="12.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (10⁻⁴ mol)</text><line x1="54" y1="53.3" x2="326" y2="53.3" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="54.0,190.0 55.7,183.9 57.4,178.1 59.1,174.1 60.8,171.0 62.5,168.3 64.2,165.8 65.9,163.2 67.6,160.4 69.3,157.7 71.0,154.9 72.7,152.0 74.4,149.0 76.1,145.6 77.8,141.8 79.5,138.2 81.2,135.3 82.9,133.1 84.6,131.2 86.3,129.4 88.0,127.8 89.7,126.3 91.4,124.8 93.1,123.3 94.8,121.7 96.5,120.0 98.2,118.2 99.9,116.5 101.6,114.8 103.3,113.1 105.0,111.4 106.7,109.7 108.4,108.0 110.1,106.3 111.8,104.5 113.5,102.6 115.2,100.8 116.9,99.1 118.6,97.4 120.3,95.8 122.0,94.3 123.7,93.0 125.4,91.7 127.1,90.4 128.8,89.2 130.5,88.0 132.2,86.9 133.9,85.8 135.6,84.7 137.3,83.7 139.0,82.7 140.7,81.7 142.4,80.7 144.1,79.7 145.8,78.7 147.5,77.6 149.2,76.6 150.9,75.6 152.6,74.6 154.3,73.6 156.0,72.7 157.7,71.8 159.4,70.9 161.1,70.1 162.8,69.3 164.5,68.6 166.2,68.0 167.9,67.5 169.6,67.0 171.3,66.6 173.0,66.2 174.7,65.8 176.4,65.4 178.1,65.0 179.8,64.6 181.5,64.3 183.2,63.9 184.9,63.5 186.6,63.2 188.3,62.8 190.0,62.5 191.7,62.1 193.4,61.8 195.1,61.4 196.8,61.1 198.5,60.8 200.2,60.5 201.9,60.2 203.6,59.9 205.3,59.6 207.0,59.3 208.7,59.0 210.4,58.7 212.1,58.4 213.8,58.1 215.5,57.9 217.2,57.6 218.9,57.4 220.6,57.1 222.3,56.9 224.0,56.7 225.7,56.4 227.4,56.2 229.1,56.0 230.8,55.8 232.5,55.6 234.2,55.4 235.9,55.2 237.6,55.1 239.3,54.9 241.0,54.8 242.7,54.6 244.4,54.5 246.1,54.3 247.8,54.2 249.5,54.1 251.2,54.0 252.9,53.9 254.6,53.8 256.3,53.7 258.0,53.6 259.7,53.6 261.4,53.5 263.1,53.4 264.8,53.4 266.5,53.4 268.2,53.4 269.9,53.3 271.6,53.3 273.3,53.3 275.0,53.3 276.7,53.3 278.4,53.3 280.1,53.3 281.8,53.3 283.5,53.3 285.2,53.3 286.9,53.3 288.6,53.3 290.3,53.3 292.0,53.3 293.7,53.3 295.4,53.3 297.1,53.3 298.8,53.3 300.5,53.3 302.2,53.3 303.9,53.3 305.6,53.3 307.3,53.3 309.0,53.3 310.7,53.3 312.4,53.3 314.1,53.3 315.8,53.3 317.5,53.3 319.2,53.3 320.9,53.3 322.6,53.3 324.3,53.3 326.0,53.3" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="58.1" cy="176.3" r="3" fill="#0f172a"/><circle cx="66.2" cy="162.7" r="3" fill="#0f172a"/><circle cx="74.4" cy="149.0" r="3" fill="#0f172a"/><circle cx="81.2" cy="135.3" r="3" fill="#0f172a"/><circle cx="94.8" cy="121.7" r="3" fill="#0f172a"/><circle cx="108.4" cy="108.0" r="3" fill="#0f172a"/><circle cx="122.0" cy="94.3" r="3" fill="#0f172a"/><circle cx="142.4" cy="80.7" r="3" fill="#0f172a"/><circle cx="169.6" cy="67.0" r="3" fill="#0f172a"/><circle cx="271.6" cy="53.3" r="3" fill="#0f172a"/><text x="217.2" y="43.8" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 5,0</text></svg>
:::

::: definition
**Réaction totale, réaction limitée** — Une réaction est totale (ou pratiquement totale) si x_f est égal (ou proche) de x_max. Elle est limitée si x_f est inférieur à x_max : le réactif limitant ne disparaît pas entièrement.
:::

::: exemple Comparer x_f et x_max pour les ions iodure

1. S₂O₈²⁻ s'épuiserait pour x = 5,0·10⁻⁴ mol, I⁻ pour x = 2,0·10⁻²/2 = 1,0·10⁻² mol : S₂O₈²⁻ est limitant.
2. Donc x_max = 5,0·10⁻⁴ mol.
3. La courbe se stabilise à x_f = 5,0·10⁻⁴ mol.
4. x_f = x_max : la réaction est totale, le peroxodisulfate a disparu.

:::

::: piege
**Erreur : confondre « la composition ne change plus » et « réaction totale ».** Un palier horizontal dit seulement que le système n'évolue plus. Il faut comparer la hauteur x_f à x_max avant de conclure.
:::

::: propriete
**Lire la nature d'une réaction** — x_f se lit sur le palier de la courbe, x_max se calcule avec le réactif limitant ; on a toujours x_f ≤ x_max.
Cas limite : une réaction peut être totale et lente, comme ici, où il faut une trentaine de minutes.
:::

::: verifie À toi : classer une réaction
Pour A + B → C, on part de n(A) = 0,040 mol et n(B) = 0,060 mol ; à la fin, n(C) = 0,030 mol. La réaction est-elle totale ?

---

Les coefficients valent 1 : A est limitant et x_max = 0,040 mol. x_f = n(C) = 0,030 mol < x_max : la réaction est limitée, il reste 0,010 mol de A.
:::

::: retenir
Totale : x_f = x_max (ou proche). Limitée : x_f < x_max, et le réactif limitant subsiste.
:::

## 🍯 Suivre l'estérification par dosage

On mélange de l'acide éthanoïque et de l'éthanol, avec quelques gouttes d'acide sulfurique, et on répartit le mélange en tubes contenant chacun n₀ = 17,3·10⁻³ mol d'acide et autant d'alcool : CH₃CO₂H + HOCH₂CH₃ → CH₃CO₂CH₂CH₃ + H₂O. Cette réaction, qui forme un ester et de l'eau, est une estérification.
Comment une solution de soude permet-elle de connaître l'avancement dans chaque tube ?

::: definition
**Relation de dosage** — Chaque tube retiré du bain-marie est plongé dans de l'eau distillée glacée, ce qui ralentit fortement la réaction, puis son acide est dosé par la soude de concentration C_B (phénolphtaléine). Le tube témoin n° 0, non chauffé, demande le volume V_B0. Alors n(acide)_disparu = (V_B0 − V_B)·C_B = x.
:::

| dispositif              | rôle                                           |
| ----------------------- | ---------------------------------------------- |
| bain-marie bouillant    | accélère la réaction (facteur température)     |
| acide sulfurique        | catalyseur                                     |
| réfrigérant à air       | condense les vapeurs qui s'échappent des tubes |
| eau distillée glacée    | ralentit fortement la réaction avant le dosage |

| t (min)        | 0 | 10  | 20  | 30  | 40   | 50   | 60   | 80   |
| -------------- | - | --- | --- | --- | ---- | ---- | ---- | ---- |
| x (10⁻³ mol)   | 0 | 4,6 | 7,4 | 9,1 | 10,2 | 10,9 | 11,5 | 11,5 |

::: figure Quantité d'ester : la courbe « acide + alcool » (mesures) monte et la courbe « ester + eau » (allure schématique) descend, jusqu'à la même ligne pointillée à 11,5 mmol
<svg viewBox="0 0 340 236"><title>Quantité d'ester pour deux mélanges de départ</title><line x1="88.0" y1="26" x2="88.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="122.0" y1="26" x2="122.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="156.0" y1="26" x2="156.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="190.0" y1="26" x2="190.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="224.0" y1="26" x2="224.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="258.0" y1="26" x2="258.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="292.0" y1="26" x2="292.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326.0" y1="26" x2="326.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="149.0" x2="326" y2="149.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="108.0" x2="326" y2="108.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="67.0" x2="326" y2="67.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="26.0" x2="326" y2="26.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="54" y1="190" x2="54" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="54,14 50,22 58,22" fill="#0f172a"/><text x="54.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="88.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="122.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="156.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="190.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="224.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><text x="258.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="292.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text><text x="326.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><text x="48.0" y="194.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="48.0" y="153.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="48.0" y="112.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="48.0" y="71.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="48.0" y="30.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="334.0" y="218.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (min)</text><text x="60.0" y="12.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n(ester) (mmol)</text><line x1="54" y1="95.7" x2="326" y2="95.7" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="54.0,190.0 55.7,187.9 57.4,185.8 59.1,183.7 60.8,181.6 62.5,179.5 64.2,177.4 65.9,175.4 67.6,173.4 69.3,171.4 71.0,169.5 72.7,167.6 74.4,165.8 76.1,163.9 77.8,162.1 79.5,160.3 81.2,158.5 82.9,156.8 84.6,155.2 86.3,153.7 88.0,152.3 89.7,150.9 91.4,149.7 93.1,148.5 94.8,147.4 96.5,146.3 98.2,145.2 99.9,144.1 101.6,143.0 103.3,141.9 105.0,140.8 106.7,139.6 108.4,138.4 110.1,137.2 111.8,135.9 113.5,134.7 115.2,133.5 116.9,132.3 118.6,131.2 120.3,130.2 122.0,129.3 123.7,128.5 125.4,127.8 127.1,127.1 128.8,126.5 130.5,125.9 132.2,125.3 133.9,124.7 135.6,124.1 137.3,123.4 139.0,122.8 140.7,122.0 142.4,121.3 144.1,120.5 145.8,119.7 147.5,118.9 149.2,118.1 150.9,117.4 152.6,116.7 154.3,116.0 156.0,115.4 157.7,114.8 159.4,114.3 161.1,113.7 162.8,113.2 164.5,112.7 166.2,112.2 167.9,111.7 169.6,111.2 171.3,110.8 173.0,110.3 174.7,109.9 176.4,109.4 178.1,109.0 179.8,108.6 181.5,108.2 183.2,107.8 184.9,107.4 186.6,107.1 188.3,106.7 190.0,106.4 191.7,106.0 193.4,105.7 195.1,105.4 196.8,105.0 198.5,104.7 200.2,104.4 201.9,104.1 203.6,103.8 205.3,103.6 207.0,103.3 208.7,103.0 210.4,102.7 212.1,102.5 213.8,102.2 215.5,101.9 217.2,101.7 218.9,101.4 220.6,101.1 222.3,100.9 224.0,100.6 225.7,100.3 227.4,100.1 229.1,99.7 230.8,99.4 232.5,99.1 234.2,98.8 235.9,98.5 237.6,98.1 239.3,97.8 241.0,97.5 242.7,97.2 244.4,96.9 246.1,96.7 247.8,96.4 249.5,96.2 251.2,96.0 252.9,95.9 254.6,95.8 256.3,95.7 258.0,95.7 259.7,95.7 261.4,95.7 263.1,95.7 264.8,95.7 266.5,95.7 268.2,95.7 269.9,95.7 271.6,95.7 273.3,95.7 275.0,95.7 276.7,95.7 278.4,95.7 280.1,95.7 281.8,95.7 283.5,95.7 285.2,95.7 286.9,95.7 288.6,95.7 290.3,95.7 292.0,95.7 293.7,95.7 295.4,95.7 297.1,95.7 298.8,95.7 300.5,95.7 302.2,95.7 303.9,95.7 305.6,95.7 307.3,95.7 309.0,95.7 310.7,95.7 312.4,95.7 314.1,95.7 315.8,95.7 317.5,95.7 319.2,95.7 320.9,95.7 322.6,95.7 324.3,95.7 326.0,95.7" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><polyline points="54.0,48.1 55.7,49.2 57.4,50.2 59.1,51.3 60.8,52.4 62.5,53.5 64.2,54.6 65.9,55.7 67.6,56.8 69.3,57.9 71.0,59.0 72.7,60.1 74.4,61.2 76.1,62.2 77.8,63.2 79.5,64.2 81.2,65.2 82.9,66.1 84.6,67.0 86.3,67.8 88.0,68.6 89.7,69.4 91.4,70.1 93.1,70.9 94.8,71.6 96.5,72.3 98.2,73.0 99.9,73.6 101.6,74.3 103.3,74.9 105.0,75.6 106.7,76.2 108.4,76.8 110.1,77.3 111.8,77.9 113.5,78.4 115.2,79.0 116.9,79.5 118.6,80.0 120.3,80.5 122.0,80.9 123.7,81.4 125.4,81.8 127.1,82.3 128.8,82.7 130.5,83.1 132.2,83.6 133.9,84.0 135.6,84.4 137.3,84.7 139.0,85.1 140.7,85.5 142.4,85.8 144.1,86.2 145.8,86.5 147.5,86.9 149.2,87.2 150.9,87.5 152.6,87.8 154.3,88.1 156.0,88.3 157.7,88.6 159.4,88.8 161.1,89.1 162.8,89.3 164.5,89.6 166.2,89.8 167.9,90.1 169.6,90.3 171.3,90.5 173.0,90.7 174.7,90.9 176.4,91.1 178.1,91.3 179.8,91.5 181.5,91.7 183.2,91.9 184.9,92.0 186.6,92.2 188.3,92.3 190.0,92.4 191.7,92.5 193.4,92.6 195.1,92.7 196.8,92.8 198.5,92.9 200.2,93.0 201.9,93.1 203.6,93.2 205.3,93.3 207.0,93.3 208.7,93.4 210.4,93.5 212.1,93.5 213.8,93.6 215.5,93.7 217.2,93.8 218.9,93.8 220.6,93.9 222.3,94.0 224.0,94.1 225.7,94.1 227.4,94.2 229.1,94.3 230.8,94.4 232.5,94.5 234.2,94.7 235.9,94.8 237.6,94.9 239.3,95.0 241.0,95.1 242.7,95.2 244.4,95.3 246.1,95.4 247.8,95.4 249.5,95.5 251.2,95.6 252.9,95.6 254.6,95.7 256.3,95.7 258.0,95.7 259.7,95.7 261.4,95.7 263.1,95.7 264.8,95.7 266.5,95.7 268.2,95.7 269.9,95.7 271.6,95.7 273.3,95.7 275.0,95.7 276.7,95.7 278.4,95.7 280.1,95.7 281.8,95.7 283.5,95.7 285.2,95.7 286.9,95.7 288.6,95.7 290.3,95.7 292.0,95.7 293.7,95.7 295.4,95.7 297.1,95.7 298.8,95.7 300.5,95.7 302.2,95.7 303.9,95.7 305.6,95.7 307.3,95.7 309.0,95.7 310.7,95.7 312.4,95.7 314.1,95.7 315.8,95.7 317.5,95.7 319.2,95.7 320.9,95.7 322.6,95.7 324.3,95.7 326.0,95.7" fill="none" stroke="#c2410c" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="71.0" cy="169.5" r="3" fill="#0f172a"/><circle cx="88.0" cy="152.3" r="3" fill="#0f172a"/><circle cx="105.0" cy="140.8" r="3" fill="#0f172a"/><circle cx="122.0" cy="129.3" r="3" fill="#0f172a"/><circle cx="139.0" cy="122.8" r="3" fill="#0f172a"/><circle cx="156.0" cy="115.4" r="3" fill="#0f172a"/><circle cx="190.0" cy="106.4" r="3" fill="#0f172a"/><circle cx="224.0" cy="100.6" r="3" fill="#0f172a"/><circle cx="258.0" cy="95.7" r="3" fill="#0f172a"/><circle cx="292.0" cy="95.7" r="3" fill="#0f172a"/><circle cx="326.0" cy="95.7" r="3" fill="#0f172a"/><text x="251.2" y="128.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">acide + alcool</text><text x="156.0" y="62.9" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ester + eau</text></svg>
:::

Ici n(ester) = x pour la courbe qui monte.

::: exemple D'où vient n₀ = 17,3·10⁻³ mol

On mélange 16,0 mL d'acide éthanoïque pur (d = 1,05 ; M = 60 g·mol⁻¹) et 16,3 mL d'éthanol, soit 32,3 mL ; chaque tube en reçoit 2,0 mL. On prend ρ_eau = 1,00 g·mL⁻¹.

1. La densité donne la masse : m = d·ρ_eau·V = 1,05 × 1,00 × 16,0 = 16,8 g.
2. Dans le mélange, n(acide) = m/M = 16,8/60 = 0,280 mol.
3. Le mélange est homogène, donc la quantité est proportionnelle au volume : dans un tube, n₀ = 0,280 × 2,0/32,3 = 17,3·10⁻³ mol.

:::

::: exemple Passer des volumes de soude à x

Les volumes V_B0 = 9,90 mL et V_B = 6,20 mL, avec C_B = 2,0 mol·L⁻¹, sont choisis pour illustrer.

1. À t = 20 min : x = (V_B0 − V_B)·C_B = (9,90 − 6,20)·10⁻³ × 2,0 = 7,4·10⁻³ mol.
2. Le mélange est équimolaire, à coefficients 1 : x_max = 17,3·10⁻³ mol.
3. Au palier (vers 60 min), x_f = 11,5·10⁻³ mol, inférieur à x_max : l'estérification est limitée.
4. Composition finale : n(ester) = n(eau) = 11,5·10⁻³ mol et n(acide) = n(alcool) = 17,3·10⁻³ − 11,5·10⁻³ = 5,8·10⁻³ mol.

:::

::: piege
**Erreur : prendre C_B·V_B pour la quantité d'acide éthanoïque restant.** La soude dose aussi l'acide sulfurique du catalyseur. C'est la différence V_B0 − V_B qui ne dépend pas de lui, car la même quantité de catalyseur se trouve dans chaque tube.
:::

::: propriete
**Méthode du suivi** — Prendre t = 0 quand les tubes entrent dans le bain chaud, arrêter chaque tube par la trempe, calculer x = (V_B0 − V_B)·C_B, tracer x(t) et lire x_f quand x cesse de croître.
Cas limite : le tube n° 0 correspond à x = 0, c'est le point de départ de la courbe.
:::

::: verifie À toi : un autre dosage
Un tube témoin demande V_B0 = 12,0 mL de soude à 1,0 mol·L⁻¹. Un tube retiré à 30 min en demande V_B = 7,5 mL ; le mélange initial contenait 9,0·10⁻³ mol d'acide et autant d'alcool. Calculer x et la quantité d'alcool restant.

---

x = (12,0 − 7,5)·10⁻³ × 1,0 = 4,5·10⁻³ mol. n(alcool) = 9,0·10⁻³ − 4,5·10⁻³ = 4,5·10⁻³ mol.
:::

::: retenir
x = (V_B0 − V_B)·C_B : le tube témoin donne le départ, la trempe ralentit fortement la réaction, le palier de x(t) donne x_f.
:::

## 🔁 L'hydrolyse et la réaction inverse

On part cette fois de 17,3·10⁻³ mol d'éthanoate d'éthyle et de 17,3·10⁻³ mol d'eau : CH₃CO₂CH₂CH₃ + H₂O → CH₃CO₂H + HOCH₂CH₃. On dose l'acide formé : l'avancement final vaut 5,8·10⁻³ mol.
Quel lien entre cette hydrolyse et l'estérification ?

Le dosage change de sens : ici l'acide apparaît, donc x = (V_B − V_B0)·C_B, où V_B0 est le volume demandé avant toute réaction.

::: definition
**Réaction directe, réaction inverse** — L'hydrolyse d'un ester est la réaction inverse de l'estérification. On les réunit par une double flèche : CH₃CO₂H + HOCH₂CH₃ ⇄ CH₃CO₂CH₂CH₃ + H₂O. La réaction de gauche à droite est la réaction directe, notée (1) ou (+1) ; la réaction de droite à gauche est la réaction inverse, notée (−1). La formule générale est RCO₂H + R'OH ⇄ RCO₂R' + H₂O.
:::

::: exemple Comparer les deux expériences

1. Ester + eau : x_max = 17,3·10⁻³ mol et x_f = 5,8·10⁻³ mol, donc l'hydrolyse est limitée.
2. Composition finale : n(acide) = n(alcool) = 5,8·10⁻³ mol, n(ester) = n(eau) = 17,3·10⁻³ − 5,8·10⁻³ = 11,5·10⁻³ mol.
3. C'est la même composition finale que pour l'estérification du mélange équimolaire de 17,3·10⁻³ mol.

:::

::: piege
**Erreur : appeler « indirecte » la réaction inverse.** Le passage de N vers M par le même chemin que celui de M vers N est le passage inverse. Un chemin indirect ferait un détour par un autre chemin.
:::

::: propriete
**Lire une équation** — Sans indication contraire, on la lit de gauche à droite (réaction directe). À notre échelle, on observe l'une ou l'autre des deux réactions selon les conditions expérimentales.
Cas limite : une réaction totale s'écrit avec une flèche simple →, mais une flèche simple ne prouve pas que la réaction est totale : il faut comparer x_f à x_max.
:::

::: verifie À toi : nommer les réactions
Dans l'écriture HCO₂CH₃ + H₂O ⇄ HCO₂H + CH₃OH, quelle réaction est la réaction (−1) ?

---

La réaction lue de droite à gauche : HCO₂H + CH₃OH → HCO₂CH₃ + H₂O, l'estérification. La réaction directe est ici l'hydrolyse.
:::

::: retenir
Estérification et hydrolyse sont deux réactions inverses, lentes et limitées ; l'inverse n'est pas l'« indirecte ».
:::

## 🎯 Le taux d'avancement final

Trois réactions donnent des avancements finaux de 5,0·10⁻⁴, 11,5·10⁻³ et 5,8·10⁻³ mol, qu'on ne peut pas comparer directement, car elles n'ont pas le même x_max.
Quel nombre dit « quelle part du possible » a été atteinte ?

::: definition
**Taux d'avancement final** — Le taux d'avancement final est τ_f = x_f / x_max. C'est une grandeur sans dimension. Il est égal ou proche de 1 pour une réaction totale ou pratiquement totale, inférieur à 1 pour une réaction limitée.
:::

| réaction                        | x_f (mol)  | x_max (mol) | τ_f                  |
| ------------------------------- | ---------- | ----------- | -------------------- |
| iodure + peroxodisulfate        | 5,0·10⁻⁴   | 5,0·10⁻⁴    | 1                    |
| acide éthanoïque + éthanol      | 11,5·10⁻³  | 17,3·10⁻³   | ≈ 0,66               |
| éthanoate d'éthyle + eau        | 5,8·10⁻³   | 17,3·10⁻³   | ≈ 0,34 (un tiers environ) |

::: exemple Calculer un τ_f à partir d'une quantité d'ester

On chauffe 0,25 mol d'un acide et 0,25 mol d'un alcool ; à l'état final on trouve 0,15 mol d'ester (valeurs choisies pour illustrer).

1. Le mélange est équimolaire, à coefficients 1 : x_max = 0,25 mol.
2. x_f = n(ester) = 0,15 mol.
3. τ_f = 0,15/0,25 = 0,60 : la réaction est limitée.

:::

::: piege
**Erreur : diviser par la plus grande quantité ou inverser le quotient.** x_max est celui du réactif limitant, et τ_f ne dépasse pas 1. Avec 0,10 mol d'acide, 0,50 mol d'alcool et 0,090 mol d'ester, τ_f = 0,090/0,10 = 0,90, et non 0,090/0,50.
:::

::: propriete
**Du taux à la composition** — x_f = τ_f · x_max, puis chaque quantité finale se lit dans le tableau descriptif.
Cas limite : τ_f ne renseigne pas sur la durée de la réaction.
:::

::: verifie À toi : de τ_f à la composition
Pour A + B ⇄ C + D, on part de 0,30 mol de A et 0,30 mol de B, et τ_f = 0,40. Donner la composition finale.

---

x_f = 0,40 × 0,30 = 0,12 mol. n(C) = n(D) = 0,12 mol et n(A) = n(B) = 0,18 mol.
:::

::: retenir
τ_f = x_f / x_max, sans dimension : 1 pour une réaction totale, moins de 1 pour une réaction limitée.
:::

## ⚖️ L'état d'équilibre chimique

On suit deux réactions, (A) et (B), qui ont le même x_max = 6,0 mmol : (A) entre du peroxodisulfate et un grand excès d'ions iodure, (B) entre 6,0 mmol d'un acide et 6,0 mmol d'un alcool. Au bout d'une heure environ, les quantités ne changent plus.
Est-ce la même sorte d'arrêt ?

::: definition
**État d'équilibre chimique** — Un système est en état d'équilibre chimique si, en dehors de toute intervention du milieu extérieur, les réactifs et les produits de la réaction sont présents dans le système et leurs quantités de matière ne changent pas au cours du temps. Si τ_f = 1, le réactif limitant a disparu : on parle alors d'un équilibre d'un autre type, l'équilibre statique.
:::

::: figure Les courbes x(t) des réactions (A) et (B) : la courbe (A) se stabilise sur la ligne pointillée x_max, la courbe (B) se stabilise au-dessous
<svg viewBox="0 0 340 236"><title>Courbes x(t) des réactions (A) et (B)</title><line x1="99.3" y1="26" x2="99.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="144.7" y1="26" x2="144.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="190.0" y1="26" x2="190.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="235.3" y1="26" x2="235.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.7" y1="26" x2="280.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326.0" y1="26" x2="326.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="166.6" x2="326" y2="166.6" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="143.1" x2="326" y2="143.1" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="119.7" x2="326" y2="119.7" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="96.3" x2="326" y2="96.3" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="72.9" x2="326" y2="72.9" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="49.4" x2="326" y2="49.4" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="26.0" x2="326" y2="26.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="54" y1="190" x2="54" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="54,14 50,22 58,22" fill="#0f172a"/><text x="54.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="99.3" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="144.7" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="190.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="235.3" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="280.7" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><text x="326.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="48.0" y="194.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="48.0" y="170.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="48.0" y="147.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="48.0" y="123.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="48.0" y="100.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="48.0" y="76.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="48.0" y="53.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="334.0" y="218.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (min)</text><text x="60.0" y="12.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (mmol)</text><line x1="54" y1="49.4" x2="326" y2="49.4" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="54.0,190.0 56.3,181.5 58.5,173.5 60.8,166.0 63.1,158.9 65.3,152.3 67.6,146.0 69.9,140.2 72.1,134.7 74.4,129.5 76.7,124.7 78.9,120.1 81.2,115.8 83.5,111.8 85.7,108.0 88.0,104.5 90.3,101.1 92.5,98.0 94.8,95.1 97.1,92.3 99.3,89.7 101.6,87.3 103.9,85.0 106.1,82.8 108.4,80.8 110.7,78.9 112.9,77.1 115.2,75.4 117.5,73.9 119.7,72.4 122.0,71.0 124.3,69.7 126.5,68.5 128.8,67.3 131.1,66.2 133.3,65.2 135.6,64.2 137.9,63.3 140.1,62.5 142.4,61.7 144.7,61.0 146.9,60.3 149.2,59.6 151.5,59.0 153.7,58.4 156.0,57.9 158.3,57.4 160.5,56.9 162.8,56.4 165.1,56.0 167.3,55.6 169.6,55.2 171.9,54.9 174.1,54.5 176.4,54.2 178.7,53.9 180.9,53.7 183.2,53.4 185.5,53.2 187.7,52.9 190.0,52.7 192.3,52.5 194.5,52.3 196.8,52.2 199.1,52.0 201.3,51.8 203.6,51.7 205.9,51.6 208.1,51.4 210.4,51.3 212.7,51.2 214.9,51.1 217.2,51.0 219.5,50.9 221.7,50.8 224.0,50.7 226.3,50.6 228.5,50.6 230.8,50.5 233.1,50.4 235.3,50.4 237.6,50.3 239.9,50.3 242.1,50.2 244.4,50.2 246.7,50.1 248.9,50.1 251.2,50.0 253.5,50.0 255.7,50.0 258.0,49.9 260.3,49.9 262.5,49.9 264.8,49.8 267.1,49.8 269.3,49.8 271.6,49.8 273.9,49.8 276.1,49.7 278.4,49.7 280.7,49.7 282.9,49.7 285.2,49.7 287.5,49.7 289.7,49.6 292.0,49.6 294.3,49.6 296.5,49.6 298.8,49.6 301.1,49.6 303.3,49.6 305.6,49.6 307.9,49.6 310.1,49.5 312.4,49.5 314.7,49.5 316.9,49.5 319.2,49.5 321.5,49.5 323.7,49.5 326.0,49.5" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><polyline points="54.0,190.0 56.3,186.2 58.5,182.5 60.8,179.0 63.1,175.6 65.3,172.4 67.6,169.3 69.9,166.3 72.1,163.4 74.4,160.7 76.7,158.1 78.9,155.5 81.2,153.1 83.5,150.8 85.7,148.6 88.0,146.4 90.3,144.4 92.5,142.4 94.8,140.6 97.1,138.7 99.3,137.0 101.6,135.4 103.9,133.8 106.1,132.2 108.4,130.8 110.7,129.4 112.9,128.0 115.2,126.7 117.5,125.5 119.7,124.3 122.0,123.1 124.3,122.0 126.5,121.0 128.8,120.0 131.1,119.0 133.3,118.1 135.6,117.2 137.9,116.3 140.1,115.5 142.4,114.7 144.7,114.0 146.9,113.3 149.2,112.6 151.5,111.9 153.7,111.3 156.0,110.7 158.3,110.1 160.5,109.5 162.8,109.0 165.1,108.5 167.3,108.0 169.6,107.5 171.9,107.0 174.1,106.6 176.4,106.2 178.7,105.8 180.9,105.4 183.2,105.0 185.5,104.6 187.7,104.3 190.0,104.0 192.3,103.7 194.5,103.4 196.8,103.1 199.1,102.8 201.3,102.5 203.6,102.3 205.9,102.0 208.1,101.8 210.4,101.6 212.7,101.4 214.9,101.1 217.2,101.0 219.5,100.8 221.7,100.6 224.0,100.4 226.3,100.2 228.5,100.1 230.8,99.9 233.1,99.8 235.3,99.6 237.6,99.5 239.9,99.4 242.1,99.2 244.4,99.1 246.7,99.0 248.9,98.9 251.2,98.8 253.5,98.7 255.7,98.6 258.0,98.5 260.3,98.4 262.5,98.3 264.8,98.2 267.1,98.2 269.3,98.1 271.6,98.0 273.9,97.9 276.1,97.9 278.4,97.8 280.7,97.7 282.9,97.7 285.2,97.6 287.5,97.6 289.7,97.5 292.0,97.5 294.3,97.4 296.5,97.4 298.8,97.3 301.1,97.3 303.3,97.2 305.6,97.2 307.9,97.2 310.1,97.1 312.4,97.1 314.7,97.1 316.9,97.0 319.2,97.0 321.5,97.0 323.7,96.9 326.0,96.9" fill="none" stroke="#c2410c" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><text x="271.6" y="36.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(A)</text><text x="271.6" y="113.9" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(B)</text><text x="90.3" y="36.5" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x<tspan baseline-shift="sub" font-size="9">max</tspan></text></svg>
:::

Valeurs choisies pour illustrer, en mmol :

| t (min) | 0 | 10  | 20  | 30  | 40  | 60  |
| ------- | - | --- | --- | --- | --- | --- |
| x (A)   | 0 | 4,3 | 5,5 | 5,9 | 6,0 | 6,0 |
| x (B)   | 0 | 2,3 | 3,2 | 3,7 | 3,9 | 4,0 |

::: exemple Distinguer les deux états finaux

1. Sur la figure, x_f(A) = 6,0 mmol et x_f(B) = 4,0 mmol, avec x_max = 6,0 mmol.
2. Pour (A), τ_f = 1 : le peroxodisulfate a disparu, c'est un équilibre statique.
3. Pour (B), τ_f = 4,0/6,0 ≈ 0,67 : il reste 2,0 mmol d'acide et 2,0 mmol d'alcool à côté de 4,0 mmol d'ester et d'eau.
4. Dans (B), réactifs et produits coexistent avec des quantités constantes : c'est un état d'équilibre chimique.

:::

::: piege
**Erreur : conclure « quantités constantes, donc un réactif est épuisé ».** Dans (B), rien n'évolue et pourtant l'acide et l'alcool sont encore là.
:::

::: propriete
**Les deux conditions** — Réactifs et produits tous présents, et quantités constantes sans intervention extérieure.
Cas limite : une intervention extérieure, par exemple l'ajout d'un réactif, fait sortir le système de cet état.
:::

::: verifie À toi : reconnaître un équilibre chimique
Un mélange contient, à 40 min comme à 60 min, 1,5 mmol d'acide, 1,5 mmol d'alcool, 3,5 mmol d'ester et 3,5 mmol d'eau. Personne n'est intervenu. Est-il en équilibre chimique ?

---

Oui : les quatre espèces sont présentes et leurs quantités n'ont pas changé.
:::

::: retenir
Équilibre chimique : réactifs et produits présents, quantités constantes sans intervention. Avec τ_f = 1, c'est un équilibre statique.
:::

## 🧮 La composition à l'équilibre dépend de la composition initiale

Avec 17,3·10⁻³ mol d'acide éthanoïque et autant d'éthanol, on obtient 11,5·10⁻³ mol d'ester. On recommence, à la même température, avec 8,3·10⁻³ mol d'acide et 16,6·10⁻³ mol d'éthanol.
La nouvelle composition finale s'en déduit-elle par une simple proportion ?

::: definition
**Influence de la composition initiale** — Si on change la composition initiale du mélange, on change aussi la composition finale. De même, une estérification et une hydrolyse n'aboutissent pas toujours au même état d'équilibre.
:::

| mélange        | acide | alcool | ester | eau  |
| -------------- | ----- | ------ | ----- | ---- |
| M₁ initial     | 17,3  | 17,3   | 0     | 0    |
| M₁ final       | 5,8   | 5,8    | 11,5  | 11,5 |
| M₂ initial     | 8,3   | 16,6   | 0     | 0    |
| M₂ final       | 1,3   | 9,6    | 7,0   | 7,0  |

Quantités en 10⁻³ mol.

::: exemple Comparer les taux des deux mélanges

1. M₁ : x_max = 17,3·10⁻³ mol, x_f = 11,5·10⁻³ mol, τ_f ≈ 0,66.
2. M₂ : l'acide est limitant, x_max = 8,3·10⁻³ mol, x_f = 7,0·10⁻³ mol, τ_f ≈ 0,84.
3. M₂ forme moins d'ester, mais une plus grande part de son x_max.

:::

::: piege
**Erreur : comparer les quantités d'ester au lieu des taux.** M₂ forme 7,0·10⁻³ mol d'ester contre 11,5·10⁻³ mol pour M₁, mais son τ_f est plus grand : la bonne comparaison rapporte x_f à x_max.
:::

::: propriete
**Ce qu'il faut recalculer** — À chaque nouvelle composition initiale, on refait le tableau avec le x_f mesuré ; on ne reporte pas le τ_f d'un autre mélange.
Cas limite : deux mélanges différents peuvent mener au même état : en partant de 17,3·10⁻³ mol d'ester et d'eau, on retrouve la composition finale de M₁.
:::

::: verifie À toi : un troisième mélange
On mélange 0,20 mol d'acide et 0,40 mol d'alcool ; à l'équilibre, on trouve 0,17 mol d'ester. Calculer τ_f.

---

L'acide est limitant : x_max = 0,20 mol, x_f = 0,17 mol, τ_f = 0,85.
:::

::: retenir
La composition à l'équilibre dépend de la composition initiale : on la recalcule pour chaque mélange.
:::

## 🔬 À l'échelle des molécules : un équilibre dynamique

À l'équilibre, les quantités ne varient plus. Pourtant les molécules s'agitent sans cesse et se heurtent au hasard.
Que font alors l'estérification et l'hydrolyse ?

::: definition
**Équilibre dynamique** — Au niveau moléculaire, l'estérification et l'hydrolyse se produisent toujours en même temps, avec les vitesses v_est.moléc (qui dépend des concentrations de l'acide et de l'alcool) et v_hyd.moléc (qui dépend de celles de l'ester et de l'eau). À l'équilibre, ces deux vitesses sont égales et non nulles : un équilibre chimique est un équilibre dynamique, v(1)_moléc = v(−1)_moléc ≠ 0.
:::

::: figure Allure schématique (sans échelle), avec v(est) et v(hyd) pour v_est.moléc et v_hyd.moléc : v_est.moléc diminue, v_hyd.moléc augmente, et les deux courbes se rejoignent sur un palier commun non nul
<svg viewBox="0 0 340 236"><title>Allure schématique de v_est.moléc et v_hyd.moléc en fonction du temps</title><line x1="326.0" y1="26" x2="326.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="135.3" x2="326" y2="135.3" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="80.7" x2="326" y2="80.7" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="26.0" x2="326" y2="26.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="54" y1="190" x2="54" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="54,14 50,22 58,22" fill="#0f172a"/><text x="334.0" y="218.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="60.0" y="12.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="300.0" y1="190" x2="300.0" y2="26" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="54.0,44.2 56.3,47.7 58.5,50.9 60.8,54.0 63.1,56.9 65.3,59.7 67.6,62.3 69.9,64.8 72.1,67.1 74.4,69.3 76.7,71.4 78.9,73.4 81.2,75.3 83.5,77.0 85.7,78.7 88.0,80.3 90.3,81.8 92.5,83.2 94.8,84.5 97.1,85.8 99.3,87.0 101.6,88.1 103.9,89.2 106.1,90.2 108.4,91.2 110.7,92.1 112.9,93.0 115.2,93.8 117.5,94.5 119.7,95.3 122.0,96.0 124.3,96.6 126.5,97.2 128.8,97.8 131.1,98.4 133.3,98.9 135.6,99.4 137.9,99.8 140.1,100.3 142.4,100.7 144.7,101.1 146.9,101.5 149.2,101.8 151.5,102.1 153.7,102.5 156.0,102.8 158.3,103.0 160.5,103.3 162.8,103.6 165.1,103.8 167.3,104.0 169.6,104.2 171.9,104.5 174.1,104.6 176.4,104.8 178.7,105.0 180.9,105.2 183.2,105.3 185.5,105.5 187.7,105.6 190.0,105.7 192.3,105.8 194.5,106.0 196.8,106.1 199.1,106.2 201.3,106.3 203.6,106.4 205.9,106.5 208.1,106.5 210.4,106.6 212.7,106.7 214.9,106.8 217.2,106.8 219.5,106.9 221.7,107.0 224.0,107.0 226.3,107.1 228.5,107.1 230.8,107.2 233.1,107.2 235.3,107.3 237.6,107.3 239.9,107.3 242.1,107.4 244.4,107.4 246.7,107.4 248.9,107.5 251.2,107.6 253.5,107.6 255.7,107.6 258.0,107.7 260.3,107.7 262.5,107.7 264.8,107.7 267.1,107.8 269.3,107.8 271.6,107.8 273.9,107.8 276.1,107.8 278.4,107.8 280.7,107.9 282.9,107.9 285.2,107.9 287.5,107.9 289.7,107.9 292.0,107.9 294.3,107.9 296.5,107.9 298.8,107.9 300.0,108.0 301.1,108.0 303.3,108.0 305.6,108.0 307.9,108.0 310.1,108.0 312.4,108.0 314.7,108.0 316.9,108.0 319.2,108.0 321.5,108.0 323.7,108.0 326.0,108.0" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><polyline points="54.0,190.0 56.3,186.9 58.5,183.9 60.8,181.1 63.1,178.3 65.3,175.7 67.6,173.1 69.9,170.6 72.1,168.3 74.4,166.0 76.7,163.8 78.9,161.7 81.2,159.7 83.5,157.7 85.7,155.9 88.0,154.1 90.3,152.3 92.5,150.6 94.8,149.0 97.1,147.5 99.3,146.0 101.6,144.6 103.9,143.2 106.1,141.9 108.4,140.6 110.7,139.3 112.9,138.2 115.2,137.0 117.5,135.9 119.7,134.9 122.0,133.9 124.3,132.9 126.5,131.9 128.8,131.0 131.1,130.2 133.3,129.3 135.6,128.5 137.9,127.8 140.1,127.0 142.4,126.3 144.7,125.6 146.9,124.9 149.2,124.3 151.5,123.7 153.7,123.1 156.0,122.5 158.3,122.0 160.5,121.5 162.8,120.9 165.1,120.5 167.3,120.0 169.6,119.5 171.9,119.1 174.1,118.7 176.4,118.3 178.7,117.9 180.9,117.5 183.2,117.2 185.5,116.8 187.7,116.5 190.0,116.2 192.3,115.9 194.5,115.6 196.8,115.3 199.1,115.0 201.3,114.7 203.6,114.5 205.9,114.1 208.1,113.9 210.4,113.7 212.7,113.5 214.9,113.2 217.2,113.0 219.5,112.8 221.7,112.6 224.0,112.4 226.3,112.2 228.5,112.0 230.8,111.9 233.1,111.7 235.3,111.5 237.6,111.3 239.9,111.2 242.1,111.1 244.4,110.8 246.7,110.7 248.9,110.6 251.2,110.5 253.5,110.3 255.7,110.2 258.0,110.1 260.3,109.9 262.5,109.8 264.8,109.7 267.1,109.5 269.3,109.4 271.6,109.3 273.9,109.2 276.1,109.1 278.4,109.0 280.7,108.9 282.9,108.8 285.2,108.6 287.5,108.6 289.7,108.5 292.0,108.3 294.3,108.3 296.5,108.1 298.8,108.1 300.0,108.0 301.1,108.0 303.3,108.0 305.6,108.0 307.9,108.0 310.1,108.0 312.4,108.0 314.7,108.0 316.9,108.0 319.2,108.0 321.5,108.0 323.7,108.0 326.0,108.0" fill="none" stroke="#c2410c" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><text x="81.2" y="49.7" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(est)</text><text x="117.5" y="160.8" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(hyd)</text><text x="321.5" y="91.6" text-anchor="end" font-size="12" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(est) = v(hyd) ≠ 0</text><text x="300.0" y="180.9" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">équilibre</text></svg>
:::

La vitesse observée à notre échelle est la différence : v = |v_est.moléc − v_hyd.moléc|.

| cas | vitesses moléculaires       | observé à notre échelle | évolution des vitesses                  |
| --- | --------------------------- | ----------------------- | --------------------------------------- |
| 1   | v_est.moléc > v_hyd.moléc   | une estérification      | v_est.moléc diminue, v_hyd.moléc augmente |
| 2   | v_est.moléc < v_hyd.moléc   | une hydrolyse           | v_hyd.moléc diminue, v_est.moléc augmente |
| 3   | v_est.moléc = v_hyd.moléc   | aucune évolution        | les deux restent constantes             |

::: exemple Suivre les deux vitesses dans un mélange d'acide et d'alcool

Valeurs choisies pour illustrer, en 10⁻⁵ mol·L⁻¹·s⁻¹.

1. Au début, seuls l'acide et l'alcool sont présents : v_hyd.moléc = 0 et v_est.moléc = 5,0, donc v = 5,0.
2. Plus tard : v_est.moléc = 3,5 et v_hyd.moléc = 2,5, donc v = 1,0 : l'estérification avance plus lentement.
3. À l'équilibre : v_est.moléc = v_hyd.moléc = 3,0, donc v = 0 : la composition n'évolue plus.
4. Les deux réactions continuent : chaque seconde, l'une reforme autant de molécules que l'autre en détruit.

:::

::: piege
**Erreur : croire qu'à l'équilibre plus aucune réaction ne se produit.** La vitesse observée est nulle, mais elle est la différence de deux vitesses égales et non nulles.
:::

::: propriete
**Trois cas** — Si v_est.moléc > v_hyd.moléc, la composition évolue dans le sens de l'estérification ; si v_est.moléc < v_hyd.moléc, dans le sens de l'hydrolyse ; en cas d'égalité, le système est en équilibre.
Cas limite : un système préparé avec d'emblée des vitesses égales ne subit aucune évolution à notre échelle. Au niveau des molécules, l'état d'un système change constamment.
:::

::: verifie À toi : lire les deux vitesses
À un instant, v_est.moléc = 2,0·10⁻⁴ et v_hyd.moléc = 6,5·10⁻⁴ mol·L⁻¹·min⁻¹. Quelle réaction observe-t-on, et que vaut v ?

---

v_est.moléc < v_hyd.moléc : on observe une hydrolyse, avec v = 4,5·10⁻⁴ mol·L⁻¹·min⁻¹.
:::

::: retenir
À l'équilibre, v_est.moléc = v_hyd.moléc ≠ 0, et la vitesse observée |v_est.moléc − v_hyd.moléc| est nulle.
:::

> 🏆 Tu sais désormais lire un équilibre : un x_f inférieur à x_max, des quantités qui ne bougent plus, et deux réactions qui continuent pourtant, à vitesses égales. Le chapitre suivant mettra un nombre sur cet équilibre.
