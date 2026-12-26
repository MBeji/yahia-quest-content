# ♾️ Limites — voir tout près, voir très loin

> 💡 «La limite ne demande pas où l'on est, mais vers quoi l'on va.»

## 🎯 Limite finie en un point, à gauche, à droite

Une bille parcourt t² mètres en t secondes. Sa vitesse moyenne entre les instants 2 s et t (t ≠ 2) vaut (t² − 4)/(t − 2).
En t = 2 ce quotient n'existe pas : de quoi se rapproche-t-il quand t se rapproche de 2 ?

::: definition
Soient f définie sur un intervalle ouvert contenant x₀ (sauf peut-être en x₀) et L un réel. f a pour **limite** L en x₀ si, pour tout intervalle ouvert J contenant L, il existe un intervalle ouvert I contenant x₀ tel que : si x ∈ I − {x₀}, alors f(x) ∈ J. On note lim x→x₀ f(x) = L. Cette limite est unique.

:::

::: figure Pour J autour de 4, on trouve I autour de 2 dont les images (sauf en 2) restent dans J
<svg viewBox="0 0 300 240"><title>Courbe de la vitesse moyenne et intervalles I et J</title><line x1="16" y1="224" x2="284" y2="224" stroke="#0f172a" stroke-width="1.6"/><line x1="60.7" y1="224" x2="60.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,224 277,220.5 277,227.5" fill="#0f172a"/><polygon points="60.7,16 57.2,23 64.2,23" fill="#0f172a"/><line x1="105.3" y1="221" x2="105.3" y2="227" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="150" y1="221" x2="150" y2="227" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="194.7" y1="221" x2="194.7" y2="227" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="239.3" y1="221" x2="239.3" y2="227" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="57.7" y1="194.3" x2="63.7" y2="194.3" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="198.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="57.7" y1="164.6" x2="63.7" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="168.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="57.7" y1="134.9" x2="63.7" y2="134.9" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="138.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="57.7" y1="105.1" x2="63.7" y2="105.1" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="109.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="57.7" y1="75.4" x2="63.7" y2="75.4" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="79.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="57.7" y1="45.7" x2="63.7" y2="45.7" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="49.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="280" y="217" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="68.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="60.7" y1="120" x2="127.7" y2="120" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60.7" y1="90.3" x2="172.3" y2="90.3" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="127.7" y1="224" x2="127.7" y2="120" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="172.3" y1="224" x2="172.3" y2="90.3" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="60.7,164.6 64.4,162.1 68.1,159.6 71.8,157.1 75.6,154.7 79.3,152.2 83,149.7 86.7,147.2 90.4,144.8 94.2,142.3 97.9,139.8 101.6,137.3 105.3,134.9 109.1,132.4 112.8,129.9 116.5,127.4 120.2,125 123.9,122.5 127.7,120 131.4,117.5 135.1,115 138.8,112.6 142.6,110.1 146.3,107.6 150,105.1 153.7,102.7 157.4,100.2 161.2,97.7 164.9,95.2 168.6,92.8 172.3,90.3 176.1,87.8 179.8,85.3 183.5,82.9 187.2,80.4 190.9,77.9 194.7,75.4 198.4,73 202.1,70.5 205.8,68 209.6,65.5 213.3,63 217,60.6 220.7,58.1 224.4,55.6 228.2,53.1 231.9,50.7 235.6,48.2 239.3,45.7 243.1,43.2 246.8,40.8 250.5,38.3 254.2,35.8 257.9,33.3 261.7,30.9 265.4,28.4 269.1,25.9 272.8,23.4 276.6,21 280.3,18.5 284,16" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="150" cy="105.1" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="60.7" y1="120" x2="60.7" y2="90.3" stroke="#b45309" stroke-width="5"/><line x1="127.7" y1="224" x2="172.3" y2="224" stroke="#1d4ed8" stroke-width="5"/><text x="70.7" y="109.1" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><text x="150" y="216" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text></svg>
:::

::: exemple

| t       | 1,9 | 1,99 | 2,01 | 2,1 |
| ------- | --- | ---- | ---- | --- |
| vitesse | 3,9 | 3,99 | 4,01 | 4,1 |

1. Le tableau fait conjecturer la limite 4 : les valeurs encadrent 4 de plus en plus près.
2. Pour t ≠ 2, (t² − 4)/(t − 2) = t + 2, car t − 2 ≠ 0 se simplifie.
3. Donc lim t→2 (t² − 4)/(t − 2) = 4 : la vitesse s'approche de 4 m/s.

:::

La limite **à gauche**, notée lim x→x₀⁻, regarde seulement les x < x₀ ; la limite **à droite**, notée lim x→x₀⁺, les x > x₀.

::: figure f(x) = x + 1 avant 2 et f(x) = x − 3 après 2 : deux côtés, deux limites
<svg viewBox="0 0 300 240"><title>Courbe en deux morceaux avec un saut en 2</title><line x1="16" y1="164.6" x2="284" y2="164.6" stroke="#0f172a" stroke-width="1.6"/><line x1="92.6" y1="224" x2="92.6" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,164.6 277,161.1 277,168.1" fill="#0f172a"/><polygon points="92.6,16 89.1,23 96.1,23" fill="#0f172a"/><line x1="16" y1="161.6" x2="16" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="54.3" y1="161.6" x2="54.3" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="54.3" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="130.9" y1="161.6" x2="130.9" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="130.9" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="169.1" y1="161.6" x2="169.1" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="169.1" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="207.4" y1="161.6" x2="207.4" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="207.4" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="245.7" y1="161.6" x2="245.7" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="245.7" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="89.6" y1="224" x2="95.6" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="89.6" y1="194.3" x2="95.6" y2="194.3" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="198.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="89.6" y1="134.9" x2="95.6" y2="134.9" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="138.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="89.6" y1="105.1" x2="95.6" y2="105.1" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="109.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="89.6" y1="75.4" x2="95.6" y2="75.4" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="79.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="89.6" y1="45.7" x2="95.6" y2="45.7" stroke="#0f172a" stroke-width="1.3"/><text x="86.6" y="49.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="157.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="100.6" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,194.3 18.6,192.3 21.1,190.3 23.7,188.3 26.2,186.4 28.8,184.4 31.3,182.4 33.9,180.4 36.4,178.4 39,176.5 41.5,174.5 44.1,172.5 46.6,170.5 49.2,168.5 51.7,166.6 54.3,164.6 56.8,162.6 59.4,160.6 61.9,158.6 64.5,156.6 67,154.7 69.6,152.7 72.2,150.7 74.7,148.7 77.3,146.7 79.8,144.8 82.4,142.8 84.9,140.8 87.5,138.8 90,136.8 92.6,134.9 95.1,132.9 97.7,130.9 100.2,128.9 102.8,126.9 105.3,125 107.9,123 110.4,121 113,119 115.5,117 118.1,115 120.6,113.1 123.2,111.1 125.8,109.1 128.3,107.1 130.9,105.1 133.4,103.2 136,101.2 138.5,99.2 141.1,97.2 143.6,95.2 146.2,93.3 148.7,91.3 151.3,89.3 153.8,87.3 156.4,85.3 158.9,83.4 161.5,81.4 164,79.4 166.6,77.4 169.1,75.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="169.1,194.3 171.1,192.8 173,191.3 174.9,189.8 176.8,188.3 178.7,186.9 180.6,185.4 182.5,183.9 184.5,182.4 186.4,180.9 188.3,179.4 190.2,177.9 192.1,176.5 194,175 195.9,173.5 197.9,172 199.8,170.5 201.7,169 203.6,167.5 205.5,166.1 207.4,164.6 209.3,163.1 211.3,161.6 213.2,160.1 215.1,158.6 217,157.1 218.9,155.7 220.8,154.2 222.7,152.7 224.7,151.2 226.6,149.7 228.5,148.2 230.4,146.7 232.3,145.3 234.2,143.8 236.1,142.3 238.1,140.8 240,139.3 241.9,137.8 243.8,136.3 245.7,134.9 247.6,133.4 249.5,131.9 251.5,130.4 253.4,128.9 255.3,127.4 257.2,125.9 259.1,124.5 261,123 262.9,121.5 264.9,120 266.8,118.5 268.7,117 270.6,115.5 272.5,114.1 274.4,112.6 276.3,111.1 278.3,109.6 280.2,108.1 282.1,106.6 284,105.1" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="169.1" cy="75.4" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><circle cx="169.1" cy="194.3" r="4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/></svg>
:::

::: propriete
f a pour limite L en x₀ **si et seulement si** sa limite à gauche et sa limite à droite en x₀ sont toutes deux égales à L. Ci-dessus : 3 à gauche et −1 à droite, donc pas de limite en 2.

:::

::: piege
La valeur f(x₀), quand elle existe, ne décide pas de la limite : la limite ne regarde que les x **différents** de x₀. Une fonction non définie en x₀ peut avoir une limite en x₀.

:::

::: verifie
Que vaut la limite en 0 de |x|/x, à gauche puis à droite ?

---

Pour x < 0, |x| = −x, donc le quotient vaut −1 ; pour x > 0, il vaut 1. Les limites sont −1 et 1 : elles diffèrent, donc pas de limite en 0.

:::

::: retenir
Une limite en x₀ : ce que fait f **près** de x₀, des deux côtés.

:::

## 🔗 Continuité en un point

Une porte s'ouvre seule quand un capteur mesure une distance d.
Si d change très peu, le signal change-t-il très peu, ou saute-t-il ?

::: definition
f, définie sur un intervalle ouvert contenant x₀, est **continue en x₀** si lim x→x₀ f(x) = f(x₀). Elle est continue **à gauche** (resp. **à droite**) si lim x→x₀⁻ f(x) = f(x₀) (resp. lim x→x₀⁺ f(x) = f(x₀)). Une fonction non continue en x₀ est **discontinue** en x₀.

:::

La **partie entière** E(x) est l'unique entier relatif n tel que n ≤ x < n + 1. Ainsi E(2,7) = 2 et E(−1,4) = −2.

::: figure La courbe de E sur [−2 ; 4[ saute en chaque entier (point plein : valeur atteinte)
<svg viewBox="0 0 300 240"><title>Courbe de la fonction partie entière sur l&#x27;intervalle de -2 à 4</title><line x1="16" y1="134.9" x2="284" y2="134.9" stroke="#0f172a" stroke-width="1.6"/><line x1="105.3" y1="224" x2="105.3" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,134.9 277,131.4 277,138.4" fill="#0f172a"/><polygon points="105.3,16 101.8,23 108.8,23" fill="#0f172a"/><line x1="16" y1="131.9" x2="16" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="60.7" y1="131.9" x2="60.7" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="60.7" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="150" y1="131.9" x2="150" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="194.7" y1="131.9" x2="194.7" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="239.3" y1="131.9" x2="239.3" y2="137.9" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="148.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="102.3" y1="224" x2="108.3" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="102.3" y1="194.3" x2="108.3" y2="194.3" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="198.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="102.3" y1="164.6" x2="108.3" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="111.3" y="168.6" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="102.3" y1="105.1" x2="108.3" y2="105.1" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="109.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="102.3" y1="75.4" x2="108.3" y2="75.4" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="79.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="102.3" y1="45.7" x2="108.3" y2="45.7" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="49.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="127.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="113.3" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="16" y1="194.3" x2="60.7" y2="194.3" stroke="#0f6e56" stroke-width="2.6"/><circle cx="16" cy="194.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="60.7" cy="194.3" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="60.7" y1="164.6" x2="105.3" y2="164.6" stroke="#0f6e56" stroke-width="2.6"/><circle cx="60.7" cy="164.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="105.3" cy="164.6" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="105.3" y1="134.9" x2="150" y2="134.9" stroke="#0f6e56" stroke-width="2.6"/><circle cx="105.3" cy="134.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="150" cy="134.9" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="150" y1="105.1" x2="194.7" y2="105.1" stroke="#0f6e56" stroke-width="2.6"/><circle cx="150" cy="105.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="194.7" cy="105.1" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="194.7" y1="75.4" x2="239.3" y2="75.4" stroke="#0f6e56" stroke-width="2.6"/><circle cx="194.7" cy="75.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="239.3" cy="75.4" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><line x1="239.3" y1="45.7" x2="284" y2="45.7" stroke="#0f6e56" stroke-width="2.6"/><circle cx="239.3" cy="45.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="284" cy="45.7" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/></svg>
:::

::: exemple

1. Près de n = 2, à gauche, x ∈ [1 ; 2[ donne E(x) = 1 : la limite à gauche est 1.
2. À droite, x ∈ [2 ; 3[ donne E(x) = 2 : la limite à droite est 2 = E(2).
3. E est donc continue à droite en 2, pas à gauche : E n'est pas continue en 2.

:::

::: piege
E(−1,4) n'est pas −1 : −1 est plus grand que −1,4. Le plus grand entier inférieur ou égal à −1,4 est −2.

:::

::: methode
Pour la continuité en x₀ d'une fonction définie par morceaux, calculer **les trois** : limite à gauche, limite à droite, f(x₀). Il faut l'égalité des trois. Une fonction non définie en x₀ y est discontinue.

:::

::: verifie
f(x) = x² si x < 3 et f(x) = 4x − 3 si x ≥ 3 : f est-elle continue en 3 ?

---

À gauche : lim = 9. À droite : 4 × 3 − 3 = 9. f(3) = 9. Les trois sont égales : f est continue en 3.

:::

::: retenir
Continue en x₀ : limite à gauche = limite à droite = f(x₀).

:::

## 🧱 Continuité sur un intervalle et opérations

Le niveau d'un réservoir varie sans saut entre 0 h et 5 h.
Entre 2 m et 4 m, a-t-il pu sauter le niveau 3 m ?

::: definition
f est continue sur ]a ; b[ si elle est continue en tout point de cet intervalle ; sur [a ; b[, si de plus elle est continue à droite en a ; sur ]a ; b], à gauche en b ; sur [a ; b], les deux.

:::

::: propriete
Soient f et g continues en x₀ et α un réel. Alors f + g, αf et f × g sont continues en x₀ ; f/g aussi si g(x₀) ≠ 0 ; |f| aussi ; √f aussi si f(x₀) > 0.
Les fonctions **polynômes** sont continues sur IR, les fonctions **rationnelles** sur tout intervalle où elles sont définies.
**L'image d'un intervalle** par une fonction continue est un intervalle. Le réservoir est donc passé par le niveau 3 m.

:::

::: exemple

1. h(x) = √(x² + 1)/(x − 4) : x² + 1 est un polynôme, strictement positif, donc √(x² + 1) est continue en tout réel.
2. x − 4 est continu et ne s'annule qu'en 4.
3. h est donc continue sur ]−∞ ; 4[ et sur ]4 ; +∞[.
4. Pour u(x) = x² sur [−1 ; 3] : u décroît puis croît, son minimum est 0 et son maximum 9, donc u([−1 ; 3]) = [0 ; 9], un intervalle.

:::

::: piege
L'image d'un intervalle ne se lit pas seulement aux bornes : u(−1) = 1 et u(3) = 9, mais 0 est aussi atteint. Il faut suivre les variations.

:::

::: verifie
Quelle est l'image de [−1 ; 2] par v(x) = 1 − x² ?

---

v monte jusqu'à v(0) = 1 puis descend jusqu'à v(2) = −3 ; v(−1) = 0. L'image est [−3 ; 1], un intervalle.

:::

::: retenir
Somme, produit, quotient (dénominateur ≠ 0) de fonctions continues restent continus.

:::

## 🚀 Limites infinies et limites à l'infini

Partager 1 kg de farine entre x personnes donne 1/x kg chacune. Que devient la part quand x est énorme ? Et quand x est tout petit, positif ?

::: figure La courbe de x ↦ 1/x : elle s'envole près de 0 et s'aplatit au loin
<svg viewBox="0 0 300 240"><title>Courbe de la fonction inverse</title><line x1="16" y1="120" x2="284" y2="120" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="224" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,120 277,116.5 277,123.5" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="42.8" y1="117" x2="42.8" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="42.8" y="114.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="69.6" y1="117" x2="69.6" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="69.6" y="114.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="96.4" y1="117" x2="96.4" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="96.4" y="114.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="123.2" y1="117" x2="123.2" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="123.2" y="114.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="176.8" y1="117" x2="176.8" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="176.8" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="203.6" y1="117" x2="203.6" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="203.6" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="230.4" y1="117" x2="230.4" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="230.4" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="257.2" y1="117" x2="257.2" y2="123" stroke="#0f172a" stroke-width="1.3"/><text x="257.2" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="147" y1="203.2" x2="153" y2="203.2" stroke="#0f172a" stroke-width="1.3"/><text x="156" y="207.2" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="147" y1="182.4" x2="153" y2="182.4" stroke="#0f172a" stroke-width="1.3"/><text x="156" y="186.4" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="147" y1="161.6" x2="153" y2="161.6" stroke="#0f172a" stroke-width="1.3"/><text x="156" y="165.6" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="147" y1="140.8" x2="153" y2="140.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="144.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="99.2" x2="153" y2="99.2" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="103.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="147" y1="78.4" x2="153" y2="78.4" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="82.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="147" y1="57.6" x2="153" y2="57.6" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="61.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="147" y1="36.8" x2="153" y2="36.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="40.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="113" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,124.2 18.1,124.2 20.3,124.3 22.4,124.4 24.6,124.4 26.7,124.5 28.9,124.6 31,124.7 33.2,124.8 35.3,124.9 37.4,125 39.6,125 41.7,125.1 43.9,125.3 46,125.4 48.2,125.5 50.3,125.6 52.4,125.7 54.6,125.8 56.7,126 58.9,126.1 61,126.3 63.2,126.4 65.3,126.6 67.5,126.8 69.6,126.9 71.7,127.1 73.9,127.3 76,127.5 78.2,127.8 80.3,128 82.5,128.3 84.6,128.5 86.8,128.8 88.9,129.1 91,129.5 93.2,129.8 95.3,130.2 97.5,130.6 99.6,131.1 101.8,131.6 103.9,132.1 106,132.7 108.2,133.3 110.3,134.1 112.5,134.9 114.6,135.8 116.8,136.8 118.9,137.9 121.1,139.3 123.2,140.8 125.3,142.6 127.5,144.8 129.6,147.4 131.8,150.6 133.9,154.7 136.1,160 138.2,167.3 140.4,177.8 142.5,194.3 144.6,224" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="155.4,16 157.5,45.7 159.6,62.2 161.8,72.7 163.9,80 166.1,85.3 168.2,89.4 170.4,92.6 172.5,95.2 174.7,97.4 176.8,99.2 178.9,100.7 181.1,102.1 183.2,103.2 185.4,104.2 187.5,105.1 189.7,105.9 191.8,106.7 194,107.3 196.1,107.9 198.2,108.4 200.4,108.9 202.5,109.4 204.7,109.8 206.8,110.2 209,110.5 211.1,110.9 213.2,111.2 215.4,111.5 217.5,111.7 219.7,112 221.8,112.2 224,112.5 226.1,112.7 228.3,112.9 230.4,113.1 232.5,113.2 234.7,113.4 236.8,113.6 239,113.7 241.1,113.9 243.3,114 245.4,114.2 247.6,114.3 249.7,114.4 251.8,114.5 254,114.6 256.1,114.7 258.3,114.9 260.4,115 262.6,115 264.7,115.1 266.8,115.2 269,115.3 271.1,115.4 273.3,115.5 275.4,115.6 277.6,115.6 279.7,115.7 281.9,115.8 284,115.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

On écrit lim x→0⁺ 1/x = +∞ quand 1/x dépasse tout nombre dès que x > 0 est assez proche de 0.

::: propriete
**Limites usuelles**

| en  | 1/x | √x          | 1/√x        |
| --- | --- | ----------- | ----------- |
| 0⁻  | −∞  | non définie | non définie |
| 0⁺  | +∞  | 0           | +∞          |
| +∞  | 0   | +∞          | 0           |
| −∞  | 0   | non définie | non définie |

:::

::: exemple

1. Pour x = 0,001, 1/x = 1 000 : très grand et positif, ce qui va avec lim x→0⁺ 1/x = +∞.
2. Pour x = −0,001, 1/x = −1 000 : lim x→0⁻ 1/x = −∞, car le signe de x est négatif.
3. Pour x = 10⁸, 1/√x = 0,0001 : lim x→+∞ 1/√x = 0.

:::

::: piege
« 1/x en 0 » n'a pas une limite unique : il faut dire de quel côté on arrive. Le signe de l'infini vient du signe de 1/x de ce côté.

:::

::: verifie
Que vaut lim x→0⁻ (−1/x) ?

---

Pour x < 0, 1/x tend vers −∞, donc son opposé −1/x est positif et très grand : la limite est +∞.

:::

::: retenir
Infini : la fonction dépasse tout ; le signe et le côté comptent.

:::

## 🧮 Opérations sur les limites, |f| et √f

La facture d'une entreprise est la somme d'un coût qui grandit et d'un coût qui s'efface.
Peut-on trouver la limite de la somme avec celles des deux morceaux ?

::: propriete
x₀ désigne un réel, +∞ ou −∞. On a (L et L′ réels) :

| lim f | lim g  | lim (f + g) | lim (f × g) | lim (f/g) |
| ----- | ------ | ----------- | ----------- | --------- |
| L     | L′ ≠ 0 | L + L′      | L × L′      | L/L′      |
| L ≠ 0 | 0      | L           | 0           | ±∞        |
| L ≠ 0 | ±∞     | ±∞          | ±∞          | 0         |
| 0     | 0      | 0           | 0           | ■         |
| 0     | ±∞     | ±∞          | ■           | 0         |
| ±∞    | L′ ≠ 0 | ±∞          | ±∞          | ±∞        |
| ±∞    | 0      | ±∞          | ■           | ±∞        |
| −∞    | −∞     | −∞          | +∞          | ■         |
| +∞    | +∞     | +∞          | +∞          | ■         |
| +∞    | −∞     | ■           | −∞          | ■         |

Et lim αf = α × lim f (α ≠ 0). Pour f + g, ±∞ garde le signe de la limite infinie ; pour f × g et f/g, il suit la règle des signes. Pour f/g avec g → 0, g doit garder un signe constant près de x₀. Les colonnes f + g et f × g se lisent aussi en échangeant f et g.
Les cases **■** ne permettent pas de conclure directement : il faut transformer l'écriture.
|f| tend vers |L| si f tend vers L, et vers +∞ si f tend vers ±∞. Si f est positive près de x₀ : √f tend vers √L (ou vers +∞).

:::

::: exemple

1. En +∞, f(x) = 3 + 1/x tend vers 3 et g(x) = −x² vers −∞ (car x² → +∞, multiplié par −1).
2. Somme : 3 + (−∞) donne −∞.
3. Produit : 3 > 0 multiplié par −∞ donne −∞.
4. |g| tend vers +∞, et √f vers √3.

:::

::: piege
(+∞) + (−∞) n'est pas 0 : prendre f(x) = x + 5 et g(x) = −x donne une somme égale à 5 ; avec g(x) = −2x elle tend vers −∞. Le tableau ne dit rien ici.

:::

::: verifie
En +∞, f tend vers −∞ et g vers +∞. Que dire de f × g et de f/g ?

---

f × g tend vers −∞, par la règle des signes. f/g tombe sur une case ■ (∞/∞) : il faut transformer l'écriture avant de conclure.

:::

::: retenir
Cases ■ (∞ − ∞, 0 × ∞, 0/0, ∞/∞) : transformer d'abord.

:::

## 🔧 Polynômes, fonctions rationnelles et transformations

Le bénéfice d'un atelier est donné par un polynôme, et l'on veut savoir ce qu'il devient pour de grandes quantités.
Comment trouver lim x→+∞ (2x³ − x² + 3x + 1), où le tableau donne une case ■ ?

::: propriete
En +∞ comme en −∞, la limite d'un **polynôme** est celle de son **monôme du plus haut degré** ; la limite d'une fonction **rationnelle** est celle du quotient des monômes du plus haut degré du numérateur et du dénominateur.

:::

::: exemple

1. 2x³ − x² + 3x + 1 se comporte comme 2x³ en +∞ : la limite est +∞ (et −∞ en −∞).
2. (3x² + x)/(x² − 5) se comporte comme 3x²/x² = 3 : la limite est 3.
3. (x + 1)/(x² + 1) se comporte comme x/x² = 1/x : la limite est 0.

:::

**En un réel** où numérateur et dénominateur s'annulent, on simplifie le facteur commun. Avec une racine, on multiplie et divise par la somme des deux termes au lieu de leur différence :

$$ √(x + 1) − √x = (x + 1 − x)/(√(x + 1) + √x) $$

$$ √(x + 1) − √x = 1/(√(x + 1) + √x) $$

Ce quotient tend vers 0 en +∞.

::: methode
Si la case est ■ : factoriser et simplifier (au point), garder le plus haut degré (à l'infini), ou transformer la racine.

:::

Avec un tableur, en mettant x en colonne A, la formule `=(A2^2-4)/(A2-2)` recopiée vers le bas fait voir les valeurs s'approcher de la limite en 2 ; c'est une conjecture, le calcul la prouve.

::: piege
« Le plus haut degré » ne vaut qu'à l'infini : en x = 2, on ne garde pas un seul terme.

:::

::: verifie
Que vaut lim x→1 (x² + x − 2)/(x − 1) ?

---

x² + x − 2 = (x − 1)(x + 2). Pour x ≠ 1, le quotient vaut x + 2, qui tend vers 3.

:::

::: retenir
Au loin : plus haut degré. Au point : simplifier.

:::

## 📏 Asymptotes verticale, horizontale, oblique

Un café refroidit : sa température s'approche de celle de la pièce, 20 °C, sans passer dessous.
Comment décrire la droite dont la courbe s'approche indéfiniment ?

::: definition
(C) a une **branche infinie** si f est définie jusqu'à l'infini ou a une limite infinie en un réel. La droite x = x₀ est **asymptote verticale** si une limite de f en x₀ (à gauche ou à droite) est infinie. La droite y = L est **asymptote horizontale** si f tend vers le réel L en +∞ ou en −∞. La droite y = ax + b (a ≠ 0) est **asymptote oblique** si f(x) − (ax + b) tend vers 0 en +∞ ou en −∞.

:::

::: figure La courbe de f(x) = 2 + 3/(x − 1) et ses asymptotes x = 1 et y = 2
<svg viewBox="0 0 300 270"><title>Hyperbole et ses deux asymptotes</title><line x1="16" y1="167.5" x2="284" y2="167.5" stroke="#0f172a" stroke-width="1.6"/><line x1="113.5" y1="254" x2="113.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,167.5 277,164 277,171" fill="#0f172a"/><polygon points="113.5,16 110,23 117,23" fill="#0f172a"/><line x1="40.4" y1="164.5" x2="40.4" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="40.4" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="64.7" y1="164.5" x2="64.7" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="64.7" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="89.1" y1="164.5" x2="89.1" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="89.1" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="137.8" y1="164.5" x2="137.8" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="143.8" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="162.2" y1="164.5" x2="162.2" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="162.2" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="186.5" y1="164.5" x2="186.5" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="186.5" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="210.9" y1="164.5" x2="210.9" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="210.9" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="235.3" y1="164.5" x2="235.3" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="235.3" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="259.6" y1="164.5" x2="259.6" y2="170.5" stroke="#0f172a" stroke-width="1.3"/><text x="259.6" y="181.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="110.5" y1="232.4" x2="116.5" y2="232.4" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="236.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="110.5" y1="210.7" x2="116.5" y2="210.7" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="214.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="110.5" y1="189.1" x2="116.5" y2="189.1" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="193.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="110.5" y1="145.8" x2="116.5" y2="145.8" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="149.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="110.5" y1="124.2" x2="116.5" y2="124.2" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="120.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="110.5" y1="102.5" x2="116.5" y2="102.5" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="106.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="110.5" y1="80.9" x2="116.5" y2="80.9" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="84.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="110.5" y1="59.3" x2="116.5" y2="59.3" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="63.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="110.5" y1="37.6" x2="116.5" y2="37.6" stroke="#0f172a" stroke-width="1.3"/><text x="107.5" y="41.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="280" y="160.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="121.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="137.8" y1="254" x2="137.8" y2="16" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="16" y1="124.2" x2="284" y2="124.2" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="16,137.2 16.9,137.3 17.8,137.4 18.7,137.5 19.7,137.6 20.6,137.7 21.5,137.8 22.4,137.9 23.3,138 24.2,138.1 25.1,138.2 26.1,138.3 27,138.4 27.9,138.6 28.8,138.7 29.7,138.8 30.6,138.9 31.5,139.1 32.4,139.2 33.4,139.3 34.3,139.5 35.2,139.6 36.1,139.7 37,139.9 37.9,140 38.8,140.2 39.8,140.3 40.7,140.5 41.6,140.6 42.5,140.8 43.4,140.9 44.3,141.1 45.2,141.3 46.1,141.4 47.1,141.6 48,141.8 48.9,142 49.8,142.1 50.7,142.3 51.6,142.5 52.5,142.7 53.5,142.9 54.4,143.1 55.3,143.3 56.2,143.6 57.1,143.8 58,144 58.9,144.2 59.9,144.5 60.8,144.7 61.7,145 62.6,145.2 63.5,145.5 64.4,145.7 65.3,146 66.2,146.3 67.2,146.6 68.1,146.9 69,147.2 69.9,147.5 70.8,147.8 71.7,148.1 72.6,148.4 73.6,148.8 74.5,149.1 75.4,149.5 76.3,149.9 77.2,150.3 78.1,150.7 79,151.1 80,151.5 80.9,152 81.8,152.4 82.7,152.9 83.6,153.4 84.5,153.9 85.4,154.4 86.4,154.9 87.3,155.5 88.2,156 89.1,156.6 90,157.3 90.9,157.9 91.8,158.6 92.7,159.3 93.7,160 94.6,160.8 95.5,161.5 96.4,162.4 97.3,163.2 98.2,164.1 99.1,165.1 100.1,166.1 101,167.1 101.9,168.2 102.8,169.3 103.7,170.5 104.6,171.8 105.5,173.2 106.5,174.6 107.4,176.1 108.3,177.7 109.2,179.4 110.1,181.2 111,183.2 111.9,185.3 112.8,187.5 113.8,189.9 114.7,192.5 115.6,195.3 116.5,198.4 117.4,201.7 118.3,205.3 119.2,209.3 120.2,213.7 121.1,218.6 122,224 122.9,230.2 123.8,237.1 124.7,244.9 125.6,254" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="152.4,16 153.5,23.5 154.6,30.1 155.7,35.9 156.8,41 157.9,45.5 159,49.6 160.1,53.2 161.2,56.6 162.3,59.6 163.4,62.4 164.5,64.9 165.6,67.2 166.7,69.4 167.8,71.4 168.9,73.3 170,75 171.1,76.6 172.2,78.1 173.3,79.6 174.4,80.9 175.5,82.2 176.6,83.4 177.7,84.5 178.7,85.5 179.8,86.6 180.9,87.5 182,88.4 183.1,89.3 184.2,90.1 185.3,90.9 186.4,91.6 187.5,92.4 188.6,93.1 189.7,93.7 190.8,94.3 191.9,94.9 193,95.5 194.1,96.1 195.2,96.6 196.3,97.1 197.4,97.6 198.5,98.1 199.6,98.6 200.7,99 201.8,99.5 202.9,99.9 204,100.3 205.1,100.7 206.2,101 207.3,101.4 208.4,101.8 209.4,102.1 210.5,102.4 211.6,102.8 212.7,103.1 213.8,103.4 214.9,103.7 216,104 217.1,104.2 218.2,104.5 219.3,104.8 220.4,105 221.5,105.3 222.6,105.5 223.7,105.8 224.8,106 225.9,106.2 227,106.4 228.1,106.7 229.2,106.9 230.3,107.1 231.4,107.3 232.5,107.5 233.6,107.7 234.7,107.9 235.8,108 236.9,108.2 238,108.4 239,108.6 240.1,108.7 241.2,108.9 242.3,109.1 243.4,109.2 244.5,109.4 245.6,109.5 246.7,109.7 247.8,109.8 248.9,109.9 250,110.1 251.1,110.2 252.2,110.4 253.3,110.5 254.4,110.6 255.5,110.7 256.6,110.9 257.7,111 258.8,111.1 259.9,111.2 261,111.3 262.1,111.5 263.2,111.6 264.3,111.7 265.4,111.8 266.5,111.9 267.6,112 268.7,112.1 269.7,112.2 270.8,112.3 271.9,112.4 273,112.5 274.1,112.6 275.2,112.7 276.3,112.8 277.4,112.9 278.5,112.9 279.6,113 280.7,113.1 281.8,113.2 282.9,113.3 284,113.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><text x="143.8" y="236.4" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 1</text><text x="259.6" y="138.2" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 2</text></svg>
:::

::: exemple

1. f(x) = (x² + 1)/(x − 1) = x + 1 + 2/(x − 1) : on vérifie en réduisant au même dénominateur.
2. En 1⁺, 2/(x − 1) → +∞ : la droite x = 1 est asymptote verticale.
3. f(x) − (x + 1) = 2/(x − 1) → 0 en ±∞ : y = x + 1 est asymptote oblique.

:::

::: piege
Une limite **infinie** en x₀ donne une droite x = x₀ ; une limite **finie** L à l'infini donne y = L. Et pour une oblique, il faut que l'écart tende vers 0, pas seulement que f(x)/x tende vers a.

:::

::: verifie
Quelles sont les asymptotes de la courbe de x ↦ 5/(x + 4) ?

---

En −4, la limite est infinie : x = −4 est asymptote verticale. En ±∞, la fonction tend vers 0 : y = 0 est asymptote horizontale.

:::

::: retenir
Verticale : x = x₀ ; horizontale : y = L ; oblique : écart vers 0.

:::

## 🌈 Branches paraboliques

Les courbes de √x et de x²/2 partent toutes deux vers +∞ sans asymptote.
Pourtant l'une se couche, l'autre se dresse : comment le dire ?

::: definition
f a une limite infinie en +∞ (ou −∞). Si f(x)/x tend vers l'infini, (C) a une **branche parabolique de direction (y'Oy)**, l'axe des ordonnées ; si f(x)/x tend vers 0, de direction **(x'Ox)**, l'axe des abscisses.

:::

::: figure La courbe de x²/2 se dresse, celle de √x se couche
<svg viewBox="0 0 300 240"><title>Comparaison de la courbe de la racine carrée et de celle de x²/2</title><line x1="16" y1="203.2" x2="284" y2="203.2" stroke="#0f172a" stroke-width="1.6"/><line x1="42.8" y1="224" x2="42.8" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,203.2 277,199.7 277,206.7" fill="#0f172a"/><polygon points="42.8,16 39.3,23 46.3,23" fill="#0f172a"/><line x1="69.6" y1="200.2" x2="69.6" y2="206.2" stroke="#0f172a" stroke-width="1.3"/><text x="69.6" y="217.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="150" y1="200.2" x2="150" y2="206.2" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="217.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="257.2" y1="200.2" x2="257.2" y2="206.2" stroke="#0f172a" stroke-width="1.3"/><text x="257.2" y="217.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="39.8" y1="182.4" x2="45.8" y2="182.4" stroke="#0f172a" stroke-width="1.3"/><text x="36.8" y="186.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="39.8" y1="120" x2="45.8" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="36.8" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="39.8" y1="36.8" x2="45.8" y2="36.8" stroke="#0f172a" stroke-width="1.3"/><text x="36.8" y="40.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="280" y="196.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="50.8" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="42.8,203.2 44.8,197.5 46.8,195.1 48.8,193.3 50.8,191.8 52.9,190.5 54.9,189.2 56.9,188.1 58.9,187.1 60.9,186.1 62.9,185.2 64.9,184.3 66.9,183.5 68.9,182.7 70.9,181.9 73,181.1 75,180.4 77,179.7 79,179 81,178.4 83,177.7 85,177.1 87,176.5 89,175.9 91,175.3 93,174.7 95.1,174.2 97.1,173.6 99.1,173.1 101.1,172.5 103.1,172 105.1,171.5 107.1,171 109.1,170.5 111.1,170 113.2,169.5 115.2,169 117.2,168.6 119.2,168.1 121.2,167.6 123.2,167.2 125.2,166.7 127.2,166.3 129.2,165.8 131.2,165.4 133.2,165 135.3,164.6 137.3,164.1 139.3,163.7 141.3,163.3 143.3,162.9 145.3,162.5 147.3,162.1 149.3,161.7 151.3,161.3 153.3,161 155.4,160.6 157.4,160.2 159.4,159.8 161.4,159.4 163.4,159.1 165.4,158.7 167.4,158.3 169.4,158 171.4,157.6 173.5,157.3 175.5,156.9 177.5,156.6 179.5,156.2 181.5,155.9 183.5,155.5 185.5,155.2 187.5,154.9 189.5,154.5 191.5,154.2 193.6,153.9 195.6,153.5 197.6,153.2 199.6,152.9 201.6,152.6 203.6,152.3 205.6,151.9 207.6,151.6 209.6,151.3 211.6,151 213.7,150.7 215.7,150.4 217.7,150.1 219.7,149.8 221.7,149.5 223.7,149.2 225.7,148.9 227.7,148.6 229.7,148.3 231.7,148 233.8,147.7 235.8,147.4 237.8,147.1 239.8,146.8 241.8,146.5 243.8,146.2 245.8,146 247.8,145.7 249.8,145.4 251.8,145.1 253.8,144.8 255.9,144.6 257.9,144.3 259.9,144 261.9,143.7 263.9,143.5 265.9,143.2 267.9,142.9 269.9,142.6 271.9,142.4 273.9,142.1 276,141.8 278,141.6 280,141.3 282,141.1 284,140.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="42.8,203.2 44.2,203.2 45.6,203.1 47,202.9 48.4,202.7 49.8,202.5 51.2,202.2 52.6,201.8 54.1,201.4 55.5,200.9 56.9,200.3 58.3,199.7 59.7,199.1 61.1,198.4 62.5,197.6 63.9,196.8 65.3,195.9 66.7,194.9 68.1,193.9 69.5,192.9 70.9,191.7 72.3,190.6 73.8,189.3 75.2,188 76.6,186.7 78,185.3 79.4,183.8 80.8,182.3 82.2,180.7 83.6,179.1 85,177.4 86.4,175.7 87.8,173.8 89.2,172 90.6,170.1 92,168.1 93.5,166.1 94.9,164 96.3,161.8 97.7,159.6 99.1,157.3 100.5,155 101.9,152.6 103.3,150.2 104.7,147.7 106.1,145.2 107.5,142.5 108.9,139.9 110.3,137.2 111.7,134.4 113.2,131.5 114.6,128.6 116,125.7 117.4,122.7 118.8,119.6 120.2,116.5 121.6,113.3 123,110.1 124.4,106.8 125.8,103.4 127.2,100 128.6,96.5 130,93 131.4,89.4 132.8,85.8 134.3,82.1 135.7,78.3 137.1,74.5 138.5,70.7 139.9,66.7 141.3,62.7 142.7,58.7 144.1,54.6 145.5,50.4 146.9,46.2 148.3,42 149.7,37.6 151.1,33.2 152.5,28.8 154,24.3 155.4,19.7" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><text x="230.4" y="166.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = √x</text><text x="149.3" y="68" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x²/2</text></svg>
:::

::: exemple

1. f(x) = x²/2 tend vers +∞ et f(x)/x = x/2 tend vers +∞ : direction (y'Oy).
2. g(x) = √x tend vers +∞ et g(x)/x = 1/√x tend vers 0 : direction (x'Ox).

:::

::: methode
Pour les branches infinies : chercher d'abord la limite de f. Finie : asymptote horizontale. Infinie : étudier f(x)/x ; s'il tend vers un réel a ≠ 0, étudier f(x) − ax pour une oblique éventuelle.

:::

::: piege
f(x)/x est le coefficient directeur de (OM), avec M(x ; f(x)) : sa limite dit où « pointe » la courbe, pas si f grandit.

:::

::: verifie
Quelle branche a la courbe de x ↦ x³ en −∞ ?

---

x³ → −∞ et x³/x = x² → +∞ : branche parabolique de direction (y'Oy).

:::

::: retenir
f infinie, f(x)/x → ∞ : (y'Oy) ; f(x)/x → 0 : (x'Ox).

:::

> 🏆 Tu sais lire ce que fait une fonction près d'un point et très loin : les branches infinies n'ont plus de secret.
