# 🏔️ Fonctions polynômes — dessiner tout le relief

> 💡 «Quelques points bien choisis et le sens des pentes : la courbe entière apparaît.»

## 🔌 Fonctions affines par intervalles

Amine part à pied à 5 km/h. Salma part du même endroit une demi-heure plus tard, à vélo, à 15 km/h.
Sur la même route, à quel instant le rejoint-elle ?

::: definition
Une fonction est **affine par intervalles** si, sur chacun des intervalles d'un découpage, f(x) = ax + b, avec a et b qui peuvent changer d'un intervalle à l'autre. La valeur absolue en donne : |u| = u si u ≥ 0 et |u| = −u si u ≤ 0.

:::

La distance d'Amine est p(t) = 5t, en km, avec t en heures. Celle de Salma s'écrit par intervalles :

c(t) = 0 si t < 0,5
c(t) = 15(t − 0,5) si t ≥ 0,5

::: figure En vert puis en bleu, les deux morceaux de f(x) = |2x − 4| + x, raccordés en A(2 ; 2)
<svg viewBox="0 0 300 230"><title>Courbe de la fonction f(x) = |2x − 4| + x et droite y = 3</title><line x1="16" y1="189.2" x2="284" y2="189.2" stroke="#0f172a" stroke-width="1.6"/><line x1="67.5" y1="214" x2="67.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,189.2 277,185.8 277,192.8" fill="#0f172a"/><polygon points="67.5,16 64,23 71,23" fill="#0f172a"/><line x1="119.1" y1="186.2" x2="119.1" y2="192.2" stroke="#0f172a" stroke-width="1.3"/><text x="119.1" y="203.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="170.6" y1="186.2" x2="170.6" y2="192.2" stroke="#0f172a" stroke-width="1.3"/><text x="170.6" y="203.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="222.2" y1="186.2" x2="222.2" y2="192.2" stroke="#0f172a" stroke-width="1.3"/><text x="222.2" y="203.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="64.5" y1="164.5" x2="70.5" y2="164.5" stroke="#0f172a" stroke-width="1.3"/><text x="61.5" y="168.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="64.5" y1="139.8" x2="70.5" y2="139.8" stroke="#0f172a" stroke-width="1.3"/><text x="61.5" y="143.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="64.5" y1="65.5" x2="70.5" y2="65.5" stroke="#0f172a" stroke-width="1.3"/><text x="61.5" y="69.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="64.5" y1="40.8" x2="70.5" y2="40.8" stroke="#0f172a" stroke-width="1.3"/><text x="61.5" y="44.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="280" y="182.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="75.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,65.5 18.6,66.7 21.2,68 23.7,69.2 26.3,70.5 28.9,71.7 31.5,72.9 34,74.2 36.6,75.4 39.2,76.6 41.8,77.9 44.3,79.1 46.9,80.3 49.5,81.6 52.1,82.8 54.7,84.1 57.2,85.3 59.8,86.5 62.4,87.8 65,89 67.5,90.2 70.1,91.5 72.7,92.7 75.3,94 77.8,95.2 80.4,96.4 83,97.7 85.6,98.9 88.2,100.2 90.7,101.4 93.3,102.6 95.9,103.9 98.5,105.1 101,106.3 103.6,107.6 106.2,108.8 108.8,110 111.3,111.3 113.9,112.5 116.5,113.8 119.1,115 121.7,116.2 124.2,117.5 126.8,118.7 129.4,120 132,121.2 134.5,122.4 137.1,123.7 139.7,124.9 142.3,126.1 144.8,127.4 147.4,128.6 150,129.9 152.6,131.1 155.2,132.3 157.7,133.6 160.3,134.8 162.9,136 165.5,137.3 168,138.5 170.6,139.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="170.6,139.8 172,137.7 173.5,135.6 174.9,133.6 176.3,131.5 177.7,129.5 179.2,127.4 180.6,125.4 182,123.3 183.4,121.3 184.9,119.2 186.3,117.2 187.7,115.1 189.2,113 190.6,111 192,108.9 193.4,106.9 194.9,104.8 196.3,102.8 197.7,100.7 199.1,98.7 200.6,96.6 202,94.6 203.4,92.5 204.8,90.4 206.3,88.4 207.7,86.3 209.1,84.3 210.5,82.2 212,80.2 213.4,78.1 214.8,76.1 216.2,74 217.7,72 219.1,69.9 220.5,67.9 221.9,65.8 223.4,63.7 224.8,61.7 226.2,59.6 227.7,57.6 229.1,55.5 230.5,53.5 231.9,51.4 233.4,49.4 234.8,47.3 236.2,45.3 237.6,43.2 239.1,41.1 240.5,39.1 241.9,37 243.3,35 244.8,32.9 246.2,30.9 247.6,28.8 249,26.8 250.5,24.7 251.9,22.7 253.3,20.6 254.7,18.5 256.2,16.5" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,115 17.3,115 18.7,115 20,115 21.4,115 22.7,115 24,115 25.4,115 26.7,115 28.1,115 29.4,115 30.7,115 32.1,115 33.4,115 34.8,115 36.1,115 37.4,115 38.8,115 40.1,115 41.5,115 42.8,115 44.1,115 45.5,115 46.8,115 48.2,115 49.5,115 50.8,115 52.2,115 53.5,115 54.9,115 56.2,115 57.5,115 58.9,115 60.2,115 61.6,115 62.9,115 64.2,115 65.6,115 66.9,115 68.3,115 69.6,115 70.9,115 72.3,115 73.6,115 75,115 76.3,115 77.6,115 79,115 80.3,115 81.7,115 83,115 84.3,115 85.7,115 87,115 88.4,115 89.7,115 91,115 92.4,115 93.7,115 95.1,115 96.4,115 97.7,115 99.1,115 100.4,115 101.8,115 103.1,115 104.4,115 105.8,115 107.1,115 108.5,115 109.8,115 111.1,115 112.5,115 113.8,115 115.2,115 116.5,115 117.8,115 119.2,115 120.5,115 121.9,115 123.2,115 124.5,115 125.9,115 127.2,115 128.6,115 129.9,115 131.2,115 132.6,115 133.9,115 135.3,115 136.6,115 137.9,115 139.3,115 140.6,115 142,115 143.3,115 144.6,115 146,115 147.3,115 148.7,115 150,115 151.3,115 152.7,115 154,115 155.4,115 156.7,115 158,115 159.4,115 160.7,115 162.1,115 163.4,115 164.7,115 166.1,115 167.4,115 168.8,115 170.1,115 171.4,115 172.8,115 174.1,115 175.5,115 176.8,115 178.1,115 179.5,115 180.8,115 182.2,115 183.5,115 184.8,115 186.2,115 187.5,115 188.9,115 190.2,115 191.5,115 192.9,115 194.2,115 195.6,115 196.9,115 198.2,115 199.6,115 200.9,115 202.3,115 203.6,115 204.9,115 206.3,115 207.6,115 209,115 210.3,115 211.6,115 213,115 214.3,115 215.7,115 217,115 218.3,115 219.7,115 221,115 222.4,115 223.7,115 225,115 226.4,115 227.7,115 229.1,115 230.4,115 231.7,115 233.1,115 234.4,115 235.8,115 237.1,115 238.4,115 239.8,115 241.1,115 242.5,115 243.8,115 245.1,115 246.5,115 247.8,115 249.2,115 250.5,115 251.8,115 253.2,115 254.5,115 255.9,115 257.2,115 258.5,115 259.9,115 261.2,115 262.6,115 263.9,115 265.2,115 266.6,115 267.9,115 269.3,115 270.6,115 271.9,115 273.3,115 274.6,115 276,115 277.3,115 278.6,115 280,115 281.3,115 282.7,115 284,115" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="170.6" cy="139.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="178.6" y="153.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="222.5" y="30.8" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text><text x="258.2" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 3</text></svg>
:::

::: exemple Le rendez-vous, puis une valeur absolue

1. Salma roule dès t = 0,5 : on résout 15t − 7,5 = 5t, car les deux distances sont alors égales.
2. On trouve t = 0,75 h, soit 45 min après le départ d'Amine, à 3,75 km.
3. Pour f(x) = |2x − 4| + x, le contenu change de signe en 2 : f(x) = 4 − x si x ≤ 2, et 3x − 4 si x ≥ 2.
4. f(x) ≤ 3 donne x ≥ 1 à gauche et x ≤ 7/3 à droite : S_IR = [1 ; 7/3].

:::

::: piege Une seule formule pour la valeur absolue
**Erreur : écrire |2x − 4| = 2x − 4 pour tout x.** En x = 0, le premier membre vaut 4 et le second −4 : il faut séparer selon le signe.
:::

::: propriete
Au raccord, on vérifie la continuité (mêmes valeurs des deux côtés), puis la dérivabilité (mêmes nombres dérivés à gauche et à droite). Ici f est continue en 2, mais f′_g(2) = −1 et f′_d(2) = 3 : la courbe a en A deux demi-tangentes de directions différentes.

En repère orthonormé, les droites y = ax + b et y = a′x + b′ sont parallèles si a = a′, et orthogonales si a × a′ = −1.
:::

::: verifie
La fonction f : x ↦ |x − 3| est-elle dérivable en 3 ?

---

Non : f(x) = 3 − x à gauche et x − 3 à droite, donc les nombres dérivés valent −1 et 1. Ils diffèrent.
:::

::: retenir
Découper selon le signe, puis étudier chaque raccord.
:::

## 🥏 La fonction trinôme et sa parabole

Un jet d'eau dessine un arc. Une parabole a un point le plus haut ou le plus bas.
Comment le trouver sans tracer point par point ?

::: definition
Soient a ≠ 0, b, c des réels et f(x) = ax² + bx + c sur IR. Sa courbe (C), dans un repère orthogonal, est une **parabole**. f est dérivable et f′(x) = 2ax + b.

:::

::: figure La parabole de f(x) = 2x² − 8x + 6, son sommet et son axe
<svg viewBox="0 0 300 240"><title>Parabole de sommet S(2 ; −2) et d’axe x = 2</title><line x1="16" y1="161.6" x2="284" y2="161.6" stroke="#0f172a" stroke-width="1.6"/><line x1="60.7" y1="224" x2="60.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,161.6 277,158.1 277,165.1" fill="#0f172a"/><polygon points="60.7,16 57.2,23 64.2,23" fill="#0f172a"/><line x1="105.3" y1="158.6" x2="105.3" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="175.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="194.7" y1="158.6" x2="194.7" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="175.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="239.3" y1="158.6" x2="239.3" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="175.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="57.7" y1="203.2" x2="63.7" y2="203.2" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="207.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="57.7" y1="120" x2="63.7" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="57.7" y1="78.4" x2="63.7" y2="78.4" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="82.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="154.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="68.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="55.7,17.6 57.6,25.3 59.6,32.8 61.6,40.1 63.5,47.3 65.5,54.3 67.5,61.1 69.4,67.8 71.4,74.3 73.4,80.7 75.3,86.9 77.3,92.9 79.2,98.8 81.2,104.5 83.2,110.1 85.1,115.5 87.1,120.7 89.1,125.8 91,130.7 93,135.5 95,140.1 96.9,144.5 98.9,148.8 100.9,152.9 102.8,156.8 104.8,160.6 106.8,164.2 108.7,167.7 110.7,171 112.7,174.1 114.6,177.1 116.6,179.9 118.6,182.6 120.5,185.1 122.5,187.4 124.5,189.6 126.4,191.6 128.4,193.5 130.3,195.1 132.3,196.7 134.3,198 136.2,199.3 138.2,200.3 140.2,201.2 142.1,201.9 144.1,202.5 146.1,202.9 148,203.1 150,203.2 152,203.1 153.9,202.9 155.9,202.5 157.9,201.9 159.8,201.2 161.8,200.3 163.8,199.3 165.7,198 167.7,196.7 169.7,195.1 171.6,193.5 173.6,191.6 175.5,189.6 177.5,187.4 179.5,185.1 181.4,182.6 183.4,179.9 185.4,177.1 187.3,174.1 189.3,171 191.3,167.7 193.2,164.2 195.2,160.6 197.2,156.8 199.1,152.9 201.1,148.8 203.1,144.5 205,140.1 207,135.5 209,130.7 210.9,125.8 212.9,120.7 214.9,115.5 216.8,110.1 218.8,104.5 220.8,98.8 222.7,92.9 224.7,86.9 226.6,80.7 228.6,74.3 230.6,67.8 232.5,61.1 234.5,54.3 236.5,47.3 238.4,40.1 240.4,32.8 242.4,25.3 244.3,17.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="224" x2="150" y2="16" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="150" cy="203.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="158" y="216.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="172" y="36.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 2</text></svg>
:::

::: exemple Étudier f(x) = 2x² − 8x + 6

1. f′(x) = 4x − 8 s'annule en 2, et change de signe : f décroît puis croît, car a = 2 > 0.
2. f(2) = −2 : le **sommet** est S(2 ; −2) et l'**axe** de symétrie la droite x = 2.
3. f(x) = 0 donne x = 1 ou x = 3 : (C) coupe l'axe des abscisses deux fois.
4. f(x) < 0 exactement sur ]1 ; 3[, là où (C) est sous cet axe.

:::

::: propriete
(C) a pour sommet S et pour axe la droite x = −b/(2a) :

S( −b/(2a) ; (4ac − b²)/(4a) )

Pour a > 0, S est le point le plus bas ; pour a < 0, le plus haut. Si a = 1, (C) est l'image de la parabole y = x² par la translation de vecteur OS. Dans le repère (S, i⃗, j⃗), l'équation est Y = aX². Si S a pour coordonnées (p ; q), alors X = x − p et Y = y − q, donc y = a(x − p)² + q.
:::

::: piege Lire le signe de l'abscisse à l'envers
**Erreur : prendre x = −2 pour l'axe de 2x² − 8x + 6.** La formule −b/(2a) contient déjà un signe moins : ici −(−8)/4 = 2.
:::

::: verifie
Quel est le sommet de la parabole y = x² + 6x + 1 ?

---

x = −6/2 = −3, puis y = 9 − 18 + 1 = −8 : S(−3 ; −8).
:::

::: retenir
Abscisse du sommet : −b/(2a) ; le sommet donne aussi l'axe.
:::

## 🪞 Courbes déduites et lecture graphique

On connaît la courbe de f(x) = x² − 4x + 3.
Faut-il tout recalculer pour tracer −f, |f| ou f + 2 ?

::: definition
Les courbes de x ↦ −f(x), x ↦ |f(x)| et x ↦ f(x) + k sont **déduites** de (C) : chacune transforme les ordonnées, sans toucher aux abscisses.

:::

::: figure En tirets la courbe (C) de f, en trait plein celle de la valeur absolue de f ; elles sont confondues hors de [1 ; 3]
<svg viewBox="0 0 300 230"><title>Courbes de f (tirets) et de la valeur absolue de f (trait plein)</title><line x1="16" y1="148" x2="284" y2="148" stroke="#0f172a" stroke-width="1.6"/><line x1="60.7" y1="214" x2="60.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,148 277,144.5 277,151.5" fill="#0f172a"/><polygon points="60.7,16 57.2,23 64.2,23" fill="#0f172a"/><line x1="105.3" y1="145" x2="105.3" y2="151" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="150" y1="145" x2="150" y2="151" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="194.7" y1="145" x2="194.7" y2="151" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="239.3" y1="145" x2="239.3" y2="151" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="57.7" y1="181" x2="63.7" y2="181" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="185" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="57.7" y1="115" x2="63.7" y2="115" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="119" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="57.7" y1="82" x2="63.7" y2="82" stroke="#0f172a" stroke-width="1.3"/><text x="54.7" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="280" y="141" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="68.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="51.7,21.3 53.7,27.6 55.7,33.8 57.6,39.9 59.6,45.8 61.6,51.6 63.5,57.3 65.5,62.9 67.5,68.3 69.4,73.6 71.4,78.8 73.4,83.8 75.3,88.7 77.3,93.5 79.2,98.2 81.2,102.7 83.2,107.1 85.1,111.4 87.1,115.6 89.1,119.6 91,123.5 93,127.3 95,130.9 96.9,134.4 98.9,137.8 100.9,141.1 102.8,144.2 104.8,147.2 106.8,150.1 108.7,152.8 110.7,155.4 112.7,157.9 114.6,160.3 116.6,162.5 118.6,164.6 120.5,166.6 122.5,168.5 124.5,170.2 126.4,171.8 128.4,173.3 130.3,174.6 132.3,175.8 134.3,176.9 136.2,177.9 138.2,178.7 140.2,179.4 142.1,180 144.1,180.4 146.1,180.7 148,180.9 150,181 152,180.9 153.9,180.7 155.9,180.4 157.9,180 159.8,179.4 161.8,178.7 163.8,177.9 165.7,176.9 167.7,175.8 169.7,174.6 171.6,173.3 173.6,171.8 175.5,170.2 177.5,168.5 179.5,166.6 181.4,164.6 183.4,162.5 185.4,160.3 187.3,157.9 189.3,155.4 191.3,152.8 193.2,150.1 195.2,147.2 197.2,144.2 199.1,141.1 201.1,137.8 203.1,134.4 205,130.9 207,127.3 209,123.5 210.9,119.6 212.9,115.6 214.9,111.4 216.8,107.1 218.8,102.7 220.8,98.2 222.7,93.5 224.7,88.7 226.6,83.8 228.6,78.8 230.6,73.6 232.5,68.3 234.5,62.9 236.5,57.3 238.4,51.6 240.4,45.8 242.4,39.9 244.3,33.8 246.3,27.6 248.3,21.3" fill="none" stroke="#475569" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><polyline points="51.7,21.3 52.7,24.5 53.7,27.6 54.7,30.7 55.7,33.8 56.6,36.9 57.6,39.9 58.6,42.9 59.6,45.8 60.6,48.7 61.6,51.6 62.5,54.5 63.5,57.3 64.5,60.1 65.5,62.9 66.5,65.6 67.5,68.3 68.4,71 69.4,73.6 70.4,76.2 71.4,78.8 72.4,81.3 73.4,83.8 74.3,86.3 75.3,88.7 76.3,91.2 77.3,93.5 78.3,95.9 79.2,98.2 80.2,100.5 81.2,102.7 82.2,105 83.2,107.1 84.2,109.3 85.1,111.4 86.1,113.5 87.1,115.6 88.1,117.6 89.1,119.6 90.1,121.6 91,123.5 92,125.4 93,127.3 94,129.1 95,130.9 96,132.7 96.9,134.4 97.9,136.1 98.9,137.8 99.9,139.5 100.9,141.1 101.8,142.7 102.8,144.2 103.8,145.7 104.8,147.2 105.8,147.3 106.8,145.9 107.7,144.5 108.7,143.2 109.7,141.8 110.7,140.6 111.7,139.3 112.7,138.1 113.6,136.9 114.6,135.7 115.6,134.6 116.6,133.5 117.6,132.4 118.6,131.4 119.5,130.3 120.5,129.4 121.5,128.4 122.5,127.5 123.5,126.6 124.5,125.8 125.4,125 126.4,124.2 127.4,123.4 128.4,122.7 129.4,122 130.3,121.4 131.3,120.8 132.3,120.2 133.3,119.6 134.3,119.1 135.3,118.6 136.2,118.1 137.2,117.7 138.2,117.3 139.2,116.9 140.2,116.6 141.2,116.3 142.1,116 143.1,115.8 144.1,115.6 145.1,115.4 146.1,115.3 147.1,115.1 148,115.1 149,115 150,115 151,115 152,115.1 152.9,115.1 153.9,115.3 154.9,115.4 155.9,115.6 156.9,115.8 157.9,116 158.8,116.3 159.8,116.6 160.8,116.9 161.8,117.3 162.8,117.7 163.8,118.1 164.7,118.6 165.7,119.1 166.7,119.6 167.7,120.2 168.7,120.8 169.7,121.4 170.6,122 171.6,122.7 172.6,123.4 173.6,124.2 174.6,125 175.5,125.8 176.5,126.6 177.5,127.5 178.5,128.4 179.5,129.4 180.5,130.3 181.4,131.4 182.4,132.4 183.4,133.5 184.4,134.6 185.4,135.7 186.4,136.9 187.3,138.1 188.3,139.3 189.3,140.6 190.3,141.8 191.3,143.2 192.3,144.5 193.2,145.9 194.2,147.3 195.2,147.2 196.2,145.7 197.2,144.2 198.2,142.7 199.1,141.1 200.1,139.5 201.1,137.8 202.1,136.1 203.1,134.4 204,132.7 205,130.9 206,129.1 207,127.3 208,125.4 209,123.5 209.9,121.6 210.9,119.6 211.9,117.6 212.9,115.6 213.9,113.5 214.9,111.4 215.8,109.3 216.8,107.1 217.8,105 218.8,102.7 219.8,100.5 220.8,98.2 221.7,95.9 222.7,93.5 223.7,91.2 224.7,88.7 225.7,86.3 226.6,83.8 227.6,81.3 228.6,78.8 229.6,76.2 230.6,73.6 231.6,71 232.5,68.3 233.5,65.6 234.5,62.9 235.5,60.1 236.5,57.3 237.5,54.5 238.4,51.6 239.4,48.7 240.4,45.8 241.4,42.9 242.4,39.9 243.4,36.9 244.3,33.8 245.3,30.7 246.3,27.6 247.3,24.5 248.3,21.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,131.5 17.3,131.5 18.7,131.5 20,131.5 21.4,131.5 22.7,131.5 24,131.5 25.4,131.5 26.7,131.5 28.1,131.5 29.4,131.5 30.7,131.5 32.1,131.5 33.4,131.5 34.8,131.5 36.1,131.5 37.4,131.5 38.8,131.5 40.1,131.5 41.5,131.5 42.8,131.5 44.1,131.5 45.5,131.5 46.8,131.5 48.2,131.5 49.5,131.5 50.8,131.5 52.2,131.5 53.5,131.5 54.9,131.5 56.2,131.5 57.5,131.5 58.9,131.5 60.2,131.5 61.6,131.5 62.9,131.5 64.2,131.5 65.6,131.5 66.9,131.5 68.3,131.5 69.6,131.5 70.9,131.5 72.3,131.5 73.6,131.5 75,131.5 76.3,131.5 77.6,131.5 79,131.5 80.3,131.5 81.7,131.5 83,131.5 84.3,131.5 85.7,131.5 87,131.5 88.4,131.5 89.7,131.5 91,131.5 92.4,131.5 93.7,131.5 95.1,131.5 96.4,131.5 97.7,131.5 99.1,131.5 100.4,131.5 101.8,131.5 103.1,131.5 104.4,131.5 105.8,131.5 107.1,131.5 108.5,131.5 109.8,131.5 111.1,131.5 112.5,131.5 113.8,131.5 115.2,131.5 116.5,131.5 117.8,131.5 119.2,131.5 120.5,131.5 121.9,131.5 123.2,131.5 124.5,131.5 125.9,131.5 127.2,131.5 128.6,131.5 129.9,131.5 131.2,131.5 132.6,131.5 133.9,131.5 135.3,131.5 136.6,131.5 137.9,131.5 139.3,131.5 140.6,131.5 142,131.5 143.3,131.5 144.6,131.5 146,131.5 147.3,131.5 148.7,131.5 150,131.5 151.3,131.5 152.7,131.5 154,131.5 155.4,131.5 156.7,131.5 158,131.5 159.4,131.5 160.7,131.5 162.1,131.5 163.4,131.5 164.7,131.5 166.1,131.5 167.4,131.5 168.8,131.5 170.1,131.5 171.4,131.5 172.8,131.5 174.1,131.5 175.5,131.5 176.8,131.5 178.1,131.5 179.5,131.5 180.8,131.5 182.2,131.5 183.5,131.5 184.8,131.5 186.2,131.5 187.5,131.5 188.9,131.5 190.2,131.5 191.5,131.5 192.9,131.5 194.2,131.5 195.6,131.5 196.9,131.5 198.2,131.5 199.6,131.5 200.9,131.5 202.3,131.5 203.6,131.5 204.9,131.5 206.3,131.5 207.6,131.5 209,131.5 210.3,131.5 211.6,131.5 213,131.5 214.3,131.5 215.7,131.5 217,131.5 218.3,131.5 219.7,131.5 221,131.5 222.4,131.5 223.7,131.5 225,131.5 226.4,131.5 227.7,131.5 229.1,131.5 230.4,131.5 231.7,131.5 233.1,131.5 234.4,131.5 235.8,131.5 237.1,131.5 238.4,131.5 239.8,131.5 241.1,131.5 242.5,131.5 243.8,131.5 245.1,131.5 246.5,131.5 247.8,131.5 249.2,131.5 250.5,131.5 251.8,131.5 253.2,131.5 254.5,131.5 255.9,131.5 257.2,131.5 258.5,131.5 259.9,131.5 261.2,131.5 262.6,131.5 263.9,131.5 265.2,131.5 266.6,131.5 267.9,131.5 269.3,131.5 270.6,131.5 271.9,131.5 273.3,131.5 274.6,131.5 276,131.5 277.3,131.5 278.6,131.5 280,131.5 281.3,131.5 282.7,131.5 284,131.5" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><text x="262.1" y="125.5" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 0,5</text><text x="150" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text></svg>
:::

::: exemple Résoudre |f(x)| = m à partir de la figure

1. Les parties de (C) au-dessus de l'axe des abscisses restent ; la partie au-dessous se replie par symétrie.
2. Le sommet (2 ; −1) de (C) devient le point (2 ; 1) : c'est un maximum local de |f|.
3. La droite y = 0,5 coupe la courbe de |f| en quatre points : |f(x)| = 0,5 a quatre solutions.
4. De même, on lit 2 solutions pour m = 0, puis 4 pour 0 < m < 1, 3 pour m = 1 et 2 pour m > 1.

:::

::: piege Symétriser toute la courbe
**Erreur : retourner toute (C) pour obtenir |f|.** Ce serait la courbe de −f. Seuls les points d'ordonnée négative changent.
:::

::: methode
−f : symétrie d'axe (O, i⃗), l'axe des abscisses. f + k : translation de vecteur k·j⃗. Résoudre f(x) ≤ g(x) : chercher où (C) est au-dessous de la courbe (C′) de g, points communs compris. Pour un système y ≥ f(x) et y ≤ x, on hachure les points au-dessus de (C) et au-dessous de la droite. Cas limite : m < 0, l'équation |f(x)| = m n'a aucune solution.
:::

::: verifie
Comment s'obtient la courbe de x ↦ f(x) − 5 à partir de (C) ?

---

Par la translation de vecteur −5·j⃗ : chaque ordonnée diminue de 5, les abscisses restent.
:::

::: retenir
|f| replie ce qui est sous l'axe ; le nombre de solutions se compte sur la courbe.
:::

## 🧩 Équations du troisième degré

On cherche les x qui annulent x³ − 2x² − 5x + 6. Aucune formule n'est au programme.
Comment faire tomber le degré ?

::: definition
x₀ est un **zéro** de f si f(x₀) = 0. Une solution qu'on repère d'un coup d'œil est une **solution apparente** de f(x) = 0.

:::

Pour f(x) = ax³ + bx² + cx + d et un zéro x₀, on écrit f(x) comme suit :

a(x³ − x₀³) + b(x² − x₀²)
+ c(x − x₀)

::: exemple Résoudre x³ − 2x² − 5x + 6 = 0

1. 1 − 2 − 5 + 6 = 0 : 1 est solution apparente, donc (x − 1) se met en facteur.
2. La différence précédente donne (x − 1)(x² − x − 6), car chaque terme contient x − 1.
3. Le trinôme x² − x − 6 s'annule en −2 et en 3.
4. S_IR = {−2 ; 1 ; 3}. Un tableau de signes des trois facteurs donne ensuite x³ − 2x² − 5x + 6 > 0 sur ]−2 ; 1[ ∪ ]3 ; +∞[.

:::

::: piege Lire la somme avec le mauvais signe
**Erreur : « a + b + c + d = 0, donc −1 est solution ».** La somme des coefficients est f(1) : c'est 1 qui convient.
:::

::: methode
Si a + b + c + d = 0, alors 1 est solution. Si a − b + c − d = 0, alors −1 est solution. Sinon, on essaie de petits entiers, puis on factorise. Cas limite : le trinôme restant peut n'avoir aucune racine, et l'équation n'a alors qu'une solution.
:::

::: verifie
Quelle solution apparente a x³ + 4x² + 2x − 1 = 0 ?

---

a − b + c − d = 1 − 4 + 2 + 1 = 0 : −1 est solution (−1 + 4 − 2 − 1 = 0).
:::

::: retenir
Un zéro x₀ met (x − x₀) en facteur.
:::

## 🔄 Le point d'inflexion

Sur une route en lacets, le volant passe d'un côté à l'autre.
Quel point de la courbe marque ce passage ?

::: definition
Soit f dérivable sur un intervalle ouvert contenant x₀. Le point M₀(x₀ ; f(x₀)) est un **point d'inflexion** de (C) si (C) **traverse sa tangente** en ce point.

:::

::: figure Au point I, la courbe passe d’un côté à l’autre de sa tangente T
<svg viewBox="0 0 300 240"><title>La courbe traverse sa tangente au point d’inflexion I(1 ; 1)</title><line x1="16" y1="162.8" x2="284" y2="162.8" stroke="#0f172a" stroke-width="1.6"/><line x1="95.4" y1="224" x2="95.4" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,162.8 277,159.3 277,166.3" fill="#0f172a"/><polygon points="95.4,16 91.9,23 98.9,23" fill="#0f172a"/><line x1="194.7" y1="159.8" x2="194.7" y2="165.8" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="176.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="92.4" y1="138.4" x2="98.4" y2="138.4" stroke="#0f172a" stroke-width="1.3"/><text x="89.4" y="142.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="92.4" y1="89.4" x2="98.4" y2="89.4" stroke="#0f172a" stroke-width="1.3"/><text x="89.4" y="93.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="155.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="103.4" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="30.9,211 32.9,199.6 34.9,188.8 36.8,178.5 38.8,168.7 40.8,159.4 42.8,150.6 44.8,142.3 46.8,134.5 48.8,127.1 50.7,120.2 52.7,113.8 54.7,107.7 56.7,102.1 58.7,96.9 60.7,92.2 62.7,87.8 64.6,83.8 66.6,80.2 68.6,77 70.6,74.1 72.6,71.6 74.6,69.4 76.5,67.6 78.5,66.1 80.5,64.9 82.5,64 84.5,63.4 86.5,63.1 88.5,63 90.4,63.3 92.4,63.7 94.4,64.5 96.4,65.5 98.4,66.7 100.4,68.1 102.4,69.7 104.3,71.6 106.3,73.6 108.3,75.8 110.3,78.2 112.3,80.8 114.3,83.5 116.3,86.4 118.2,89.3 120.2,92.5 122.2,95.7 124.2,99.1 126.2,102.5 128.2,106 130.1,109.6 132.1,113.3 134.1,117.1 136.1,120.9 138.1,124.7 140.1,128.6 142.1,132.5 144,136.4 146,140.3 148,144.2 150,148.1 152,152 154,155.8 156,159.6 157.9,163.4 159.9,167.1 161.9,170.7 163.9,174.2 165.9,177.7 167.9,181 169.9,184.2 171.8,187.4 173.8,190.4 175.8,193.2 177.8,195.9 179.8,198.5 181.8,200.9 183.7,203.1 185.7,205.1 187.7,207 189.7,208.6 191.7,210 193.7,211.2 195.7,212.2 197.6,213 199.6,213.5 201.6,213.7 203.6,213.6 205.6,213.3 207.6,212.7 209.6,211.8 211.5,210.6 213.5,209.1 215.5,207.3 217.5,205.1 219.5,202.6 221.5,199.7 223.5,196.5 225.4,192.9 227.4,188.9 229.4,184.5 231.4,179.8 233.4,174.6 235.4,169 237.3,162.9 239.3,156.5 241.3,149.6 243.3,142.2 245.3,134.4 247.3,126.1 249.3,117.3 251.2,108 253.2,98.2 255.2,87.9 257.2,77.1 259.2,65.7 261.2,53.9 263.2,41.4 265.1,28.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="83,16 84.3,18.6 85.7,21.3 87,23.9 88.4,26.6 89.7,29.2 91,31.9 92.4,34.5 93.7,37.1 95.1,39.8 96.4,42.4 97.7,45.1 99.1,47.7 100.4,50.4 101.8,53 103.1,55.6 104.4,58.3 105.8,60.9 107.1,63.6 108.5,66.2 109.8,68.9 111.1,71.5 112.5,74.1 113.8,76.8 115.2,79.4 116.5,82.1 117.8,84.7 119.2,87.4 120.5,90 121.9,92.6 123.2,95.3 124.5,97.9 125.9,100.6 127.2,103.2 128.6,105.9 129.9,108.5 131.2,111.1 132.6,113.8 133.9,116.4 135.3,119.1 136.6,121.7 137.9,124.4 139.3,127 140.6,129.6 142,132.3 143.3,134.9 144.6,137.6 146,140.2 147.3,142.9 148.7,145.5 150,148.1 151.3,150.8 152.7,153.4 154,156.1 155.4,158.7 156.7,161.4 158,164 159.4,166.6 160.7,169.3 162.1,171.9 163.4,174.6 164.7,177.2 166.1,179.9 167.4,182.5 168.8,185.1 170.1,187.8 171.4,190.4 172.8,193.1 174.1,195.7 175.5,198.4 176.8,201 178.1,203.6 179.5,206.3 180.8,208.9 182.2,211.6 183.5,214.2 184.8,216.9 186.2,219.5 187.5,222.1" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="145" cy="138.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="155" y="132.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="69.6" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text></svg>
:::

::: exemple Pour f(x) = x³ − 3x² − x + 4

1. f′(x) = 3x² − 6x − 1, puis la dérivée seconde f″(x) = 6x − 6 : on dérive deux fois.
2. f″ s'annule en 1 et change de signe : I(1 ; 1) est un point d'inflexion.
3. La tangente en I a pour coefficient f′(1) = −4, d'où y = −4x + 5.
4. f(x) − (−4x + 5) = (x − 1)³ : (C) est sous la tangente avant 1 et au-dessus après.

:::

::: piege S'arrêter à f″(x₀) = 0
**Erreur : « la courbe de x ↦ x⁴ a une inflexion en 0 ».** f″(x) = 12x² s'annule en 0 sans changer de signe : la courbe reste au-dessus de sa tangente.
:::

::: propriete
**Théorème (admis).** Si f est deux fois dérivable sur un intervalle ouvert I contenant x₀, alors M₀(x₀ ; f(x₀)) est un point d'inflexion si et seulement si f″ s'annule en changeant de signe en x₀. Cas limite : une fonction trinôme a f″ constante non nulle, donc aucun point d'inflexion.
:::

::: verifie
Quel est le point d'inflexion de la courbe de x ↦ x³ + 6x² ?

---

f″(x) = 6x + 12 change de signe en −2, et f(−2) = 16 : c'est (−2 ; 16).
:::

::: retenir
f″ s'annule ET change de signe : point d'inflexion.
:::

## 📈 Étudier une fonction du troisième degré

Voici f(x) = −x³ + 3x² − 1.
Comment tracer sa courbe et compter les solutions de f(x) = α ?

::: definition
**Étudier** f, c'est donner limites, dérivée et signe, variations, extremums, branches infinies, inflexion, symétrie, puis tracer.

:::

::: figure Tableau de variation de f(x) = −x³ + 3x² − 1
<svg viewBox="0 0 310 128"><title>Tableau de variation de f(x) = −x³ + 3x² − 1</title><rect x="4" y="4" width="302" height="120" fill="none" stroke="#475569" stroke-width="1.2"/><line x1="4" y1="28" x2="306" y2="28" stroke="#475569" stroke-width="1.2"/><line x1="4" y1="52" x2="306" y2="52" stroke="#475569" stroke-width="1.2"/><line x1="44" y1="4" x2="44" y2="124" stroke="#475569" stroke-width="1.2"/><text x="24" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">x</text><text x="24" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f′(x)</text><text x="24" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f(x)</text><text x="62" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−∞</text><text x="135" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="209" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">2</text><text x="282" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">+∞</text><text x="99" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−</text><text x="172" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">+</text><text x="245" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−</text><text x="135" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="209" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="62" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">+∞</text><text x="135" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">−1</text><text x="209" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">3</text><text x="282" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">−∞</text><line x1="79" y1="74" x2="118" y2="100" stroke="#b45309" stroke-width="1.8"/><polygon points="118,100 114,93 110,99" fill="#b45309"/><line x1="152" y1="100" x2="192" y2="74" stroke="#b45309" stroke-width="1.8"/><polygon points="192,74 183,75 187,81" fill="#b45309"/><line x1="226" y1="74" x2="265" y2="100" stroke="#b45309" stroke-width="1.8"/><polygon points="265,100 260,93 256,99" fill="#b45309"/></svg>
:::

::: figure La droite y = 2 coupe la courbe en trois points
<svg viewBox="0 0 300 250"><title>Courbe de f(x) = −x³ + 3x² − 1 et droite y = 2</title><line x1="16" y1="155.3" x2="284" y2="155.3" stroke="#0f172a" stroke-width="1.6"/><line x1="102.1" y1="234" x2="102.1" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,155.3 277,151.8 277,158.8" fill="#0f172a"/><polygon points="102.1,16 98.6,23 105.6,23" fill="#0f172a"/><line x1="54.3" y1="152.3" x2="54.3" y2="158.3" stroke="#0f172a" stroke-width="1.3"/><text x="54.3" y="169.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="150" y1="152.3" x2="150" y2="158.3" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="169.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="197.9" y1="152.3" x2="197.9" y2="158.3" stroke="#0f172a" stroke-width="1.3"/><text x="197.9" y="169.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="99.1" y1="215.8" x2="105.1" y2="215.8" stroke="#0f172a" stroke-width="1.3"/><text x="96.1" y="219.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="99.1" y1="125" x2="105.1" y2="125" stroke="#0f172a" stroke-width="1.3"/><text x="96.1" y="129" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="99.1" y1="64.4" x2="105.1" y2="64.4" stroke="#0f172a" stroke-width="1.3"/><text x="96.1" y="68.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="99.1" y1="34.2" x2="105.1" y2="34.2" stroke="#0f172a" stroke-width="1.3"/><text x="96.1" y="38.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="148.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="110.1" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="47.1,19.4 48.5,28.7 49.9,37.6 51.2,46.3 52.6,54.6 54,62.6 55.3,70.4 56.7,77.8 58.1,84.9 59.5,91.8 60.8,98.4 62.2,104.7 63.6,110.7 64.9,116.4 66.3,121.9 67.7,127.2 69.1,132.1 70.4,136.9 71.8,141.3 73.2,145.6 74.5,149.5 75.9,153.3 77.3,156.8 78.7,160.1 80,163.2 81.4,166 82.8,168.7 84.1,171.1 85.5,173.3 86.9,175.4 88.3,177.2 89.6,178.8 91,180.3 92.4,181.5 93.8,182.6 95.1,183.5 96.5,184.2 97.9,184.8 99.2,185.2 100.6,185.5 102,185.6 103.4,185.5 104.7,185.3 106.1,185 107.5,184.5 108.8,183.9 110.2,183.1 111.6,182.3 113,181.3 114.3,180.2 115.7,179 117.1,177.6 118.4,176.2 119.8,174.7 121.2,173.1 122.6,171.4 123.9,169.6 125.3,167.7 126.7,165.8 128,163.7 129.4,161.7 130.8,159.5 132.2,157.3 133.5,155 134.9,152.7 136.3,150.3 137.7,147.9 139,145.5 140.4,143 141.8,140.5 143.1,137.9 144.5,135.4 145.9,132.8 147.3,130.2 148.6,127.6 150,125 151.4,122.4 152.7,119.8 154.1,117.2 155.5,114.6 156.9,112.1 158.2,109.5 159.6,107 161,104.5 162.3,102.1 163.7,99.7 165.1,97.3 166.5,95 167.8,92.7 169.2,90.5 170.6,88.3 172,86.3 173.3,84.2 174.7,82.3 176.1,80.4 177.4,78.6 178.8,76.9 180.2,75.3 181.6,73.8 182.9,72.4 184.3,71 185.7,69.8 187,68.7 188.4,67.7 189.8,66.9 191.2,66.1 192.5,65.5 193.9,65 195.3,64.7 196.6,64.5 198,64.4 199.4,64.5 200.8,64.8 202.1,65.2 203.5,65.8 204.9,66.5 206.2,67.4 207.6,68.5 209,69.7 210.4,71.2 211.7,72.8 213.1,74.6 214.5,76.7 215.9,78.9 217.2,81.3 218.6,84 220,86.8 221.3,89.9 222.7,93.2 224.1,96.7 225.5,100.5 226.8,104.4 228.2,108.7 229.6,113.1 230.9,117.9 232.3,122.8 233.7,128.1 235.1,133.6 236.4,139.3 237.8,145.3 239.2,151.6 240.5,158.2 241.9,165.1 243.3,172.2 244.7,179.6 246,187.4 247.4,195.4 248.8,203.7 250.1,212.4 251.5,221.3 252.9,230.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,94.7 17.3,94.7 18.7,94.7 20,94.7 21.4,94.7 22.7,94.7 24,94.7 25.4,94.7 26.7,94.7 28.1,94.7 29.4,94.7 30.7,94.7 32.1,94.7 33.4,94.7 34.8,94.7 36.1,94.7 37.4,94.7 38.8,94.7 40.1,94.7 41.5,94.7 42.8,94.7 44.1,94.7 45.5,94.7 46.8,94.7 48.2,94.7 49.5,94.7 50.8,94.7 52.2,94.7 53.5,94.7 54.9,94.7 56.2,94.7 57.5,94.7 58.9,94.7 60.2,94.7 61.6,94.7 62.9,94.7 64.2,94.7 65.6,94.7 66.9,94.7 68.3,94.7 69.6,94.7 70.9,94.7 72.3,94.7 73.6,94.7 75,94.7 76.3,94.7 77.6,94.7 79,94.7 80.3,94.7 81.7,94.7 83,94.7 84.3,94.7 85.7,94.7 87,94.7 88.4,94.7 89.7,94.7 91,94.7 92.4,94.7 93.7,94.7 95.1,94.7 96.4,94.7 97.7,94.7 99.1,94.7 100.4,94.7 101.8,94.7 103.1,94.7 104.4,94.7 105.8,94.7 107.1,94.7 108.5,94.7 109.8,94.7 111.1,94.7 112.5,94.7 113.8,94.7 115.2,94.7 116.5,94.7 117.8,94.7 119.2,94.7 120.5,94.7 121.9,94.7 123.2,94.7 124.5,94.7 125.9,94.7 127.2,94.7 128.6,94.7 129.9,94.7 131.2,94.7 132.6,94.7 133.9,94.7 135.3,94.7 136.6,94.7 137.9,94.7 139.3,94.7 140.6,94.7 142,94.7 143.3,94.7 144.6,94.7 146,94.7 147.3,94.7 148.7,94.7 150,94.7 151.3,94.7 152.7,94.7 154,94.7 155.4,94.7 156.7,94.7 158,94.7 159.4,94.7 160.7,94.7 162.1,94.7 163.4,94.7 164.7,94.7 166.1,94.7 167.4,94.7 168.8,94.7 170.1,94.7 171.4,94.7 172.8,94.7 174.1,94.7 175.5,94.7 176.8,94.7 178.1,94.7 179.5,94.7 180.8,94.7 182.2,94.7 183.5,94.7 184.8,94.7 186.2,94.7 187.5,94.7 188.9,94.7 190.2,94.7 191.5,94.7 192.9,94.7 194.2,94.7 195.6,94.7 196.9,94.7 198.2,94.7 199.6,94.7 200.9,94.7 202.3,94.7 203.6,94.7 204.9,94.7 206.3,94.7 207.6,94.7 209,94.7 210.3,94.7 211.6,94.7 213,94.7 214.3,94.7 215.7,94.7 217,94.7 218.3,94.7 219.7,94.7 221,94.7 222.4,94.7 223.7,94.7 225,94.7 226.4,94.7 227.7,94.7 229.1,94.7 230.4,94.7 231.7,94.7 233.1,94.7 234.4,94.7 235.8,94.7 237.1,94.7 238.4,94.7 239.8,94.7 241.1,94.7 242.5,94.7 243.8,94.7 245.1,94.7 246.5,94.7 247.8,94.7 249.2,94.7 250.5,94.7 251.8,94.7 253.2,94.7 254.5,94.7 255.9,94.7 257.2,94.7 258.5,94.7 259.9,94.7 261.2,94.7 262.6,94.7 263.9,94.7 265.2,94.7 266.6,94.7 267.9,94.7 269.3,94.7 270.6,94.7 271.9,94.7 273.3,94.7 274.6,94.7 276,94.7 277.3,94.7 278.6,94.7 280,94.7 281.3,94.7 282.7,94.7 284,94.7" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="150" cy="125" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="158" y="137" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="264.9" y="88.7" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 2</text></svg>
:::

::: exemple L'étude, étape par étape

1. En −∞ et +∞, f a la limite de −x³ : +∞ puis −∞. Et f(x)/x tend vers −∞ : branches paraboliques de direction (y'Oy), c'est-à-dire celle de l'axe (O, j⃗).
2. f′(x) = −3x(x − 2) : minimum local −1 en 0, maximum local 3 en 2.
3. f″(x) = −6x + 6 change de signe en 1 : I(1 ; 1) est un point d'inflexion.
4. f(2 − x) = 2 − f(x) pour tout x : I est centre de symétrie.
5. Au tableur, f(−0,6) = 0,296 et f(−0,5) = −0,125 : un zéro de f est entre −0,6 et −0,5.

:::

::: propriete
On lit le tableau flèche par flèche. Sur un intervalle où f est strictement monotone, une valeur α est prise au plus une fois. Comme f est continue, toutes les valeurs situées entre les deux bouts de la flèche sont prises. Ici, f(x) = α a une solution si α < −1 ou α > 3, deux si α = −1 ou α = 3, trois si −1 < α < 3.

Le point I(a ; b) est centre de symétrie si, pour tout x de D : 2a − x ∈ D et f(2a − x) = 2b − f(x).
:::

::: piege Une flèche n'est pas une solution
**Erreur : compter une solution par flèche du tableau.** Il faut que α soit entre les valeurs aux deux bouts : pour α = 5, une seule flèche convient.
:::

::: verifie
Combien f(x) = 3 a-t-elle de solutions ?

---

Deux : x = 2 (le maximum local) et x = −1, car f(−1) = 1 + 3 − 1 = 3.
:::

::: retenir
Sur chaque intervalle strictement monotone, α est pris au plus une fois.
:::

## 🧮 Les équations bicarrées

x⁴ − 10x² + 9 = 0 n'a ni x³ ni x.
Peut-on la ramener au second degré ?

::: definition
Une **équation bicarrée** est une équation ax⁴ + bx² + c = 0, avec a ≠ 0.

:::

On pose X = x², ce qui donne le système suivant :

aX² + bX + c = 0
et x² = X

::: exemple Résoudre x⁴ − 10x² + 9 = 0, puis x⁴ − 10x² + 9 ≤ 0

1. X² − 10X + 9 = 0 donne X = 1 ou X = 9.
2. x² = 1 donne ±1 et x² = 9 donne ±3 : quatre solutions.
3. L'inéquation s'écrit (X − 1)(X − 9) ≤ 0, soit 1 ≤ x² ≤ 9.
4. S_IR = [−3 ; −1] ∪ [1 ; 3].

:::

::: piege Donner les valeurs de X
**Erreur : répondre « 1 et 9 ».** Ce sont les valeurs de X. Il reste à résoudre x² = X.
:::

::: methode
Trois voies : étudier le signe, factoriser directement (x⁴ − 9x² = x²(x − 3)(x + 3)), ou poser x² = X. Cas limites : une valeur X < 0 ne donne aucun x ; X = 0 donne la seule solution 0.
:::

::: verifie
Résoudre x⁴ − x² − 6 = 0.

---

X² − X − 6 = 0 donne X = 3 ou −2 ; seul X = 3 convient : x = −√3 ou √3.
:::

::: retenir
X = x², puis on rejette les X négatifs.
:::

## 🏞️ Étudier une fonction bicarrée

Voici f(x) = x⁴ − 6x² + 8.
Sa courbe a-t-elle une symétrie qui divise le travail par deux ?

::: definition
Une fonction polynôme **bicarrée** s'écrit ax⁴ + bx² + c, avec a ≠ 0. Elle est **paire** : (O, j⃗), l'axe des ordonnées, est un axe de symétrie de (C). On l'étudie sur IR₊.

:::

::: figure Tableau de variation sur [0 ; +∞[
<svg viewBox="0 0 310 128"><title>Tableau de variation de f(x) = x⁴ − 6x² + 8 sur [0 ; +∞[</title><rect x="4" y="4" width="302" height="120" fill="none" stroke="#475569" stroke-width="1.2"/><line x1="4" y1="28" x2="306" y2="28" stroke="#475569" stroke-width="1.2"/><line x1="4" y1="52" x2="306" y2="52" stroke="#475569" stroke-width="1.2"/><line x1="44" y1="4" x2="44" y2="124" stroke="#475569" stroke-width="1.2"/><text x="24" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">x</text><text x="24" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f′(x)</text><text x="24" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">f(x)</text><text x="62" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="172" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">√3</text><text x="282" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">+∞</text><text x="117" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">−</text><text x="227" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">+</text><text x="172" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">0</text><text x="62" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">8</text><text x="172" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">−1</text><text x="282" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">+∞</text><line x1="79" y1="74" x2="155" y2="100" stroke="#b45309" stroke-width="1.8"/><polygon points="155,100 149,94 146,101" fill="#b45309"/><line x1="189" y1="100" x2="265" y2="74" stroke="#b45309" stroke-width="1.8"/><polygon points="265,74 256,73 259,80" fill="#b45309"/></svg>
:::

::: figure La courbe est symétrique par rapport à l’axe des ordonnées
<svg viewBox="0 0 300 250"><title>Courbe de f(x) = x⁴ − 6x² + 8</title><line x1="16" y1="197.7" x2="284" y2="197.7" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="234" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,197.7 277,194.2 277,201.2" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="105.3" y1="194.7" x2="105.3" y2="200.7" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="211.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="194.7" y1="194.7" x2="194.7" y2="200.7" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="211.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="147" y1="215.8" x2="153" y2="215.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="219.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="106.8" x2="153" y2="106.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="110.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="280" y="190.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="38.4,24.5 39.5,39.2 40.7,53.1 41.8,66.4 42.9,78.9 44.1,90.7 45.2,102 46.4,112.5 47.5,122.5 48.6,131.8 49.8,140.6 50.9,148.7 52,156.4 53.2,163.5 54.3,170 55.5,176.1 56.6,181.6 57.7,186.7 58.9,191.3 60,195.5 61.2,199.2 62.3,202.5 63.4,205.5 64.6,208 65.7,210.1 66.9,211.9 68,213.3 69.1,214.4 70.3,215.2 71.4,215.7 72.5,215.8 73.7,215.7 74.8,215.3 76,214.7 77.1,213.8 78.2,212.6 79.4,211.3 80.5,209.7 81.7,207.9 82.8,206 83.9,203.8 85.1,201.5 86.2,199.1 87.4,196.4 88.5,193.7 89.6,190.8 90.8,187.8 91.9,184.7 93,181.5 94.2,178.2 95.3,174.9 96.5,171.4 97.6,167.9 98.7,164.4 99.9,160.8 101,157.1 102.2,153.5 103.3,149.8 104.4,146.1 105.6,142.4 106.7,138.7 107.9,135 109,131.3 110.1,127.6 111.3,124 112.4,120.4 113.6,116.9 114.7,113.4 115.8,109.9 117,106.5 118.1,103.2 119.2,99.9 120.4,96.7 121.5,93.6 122.7,90.6 123.8,87.7 124.9,84.8 126.1,82.1 127.2,79.5 128.4,76.9 129.5,74.5 130.6,72.2 131.8,70 132.9,67.9 134.1,65.9 135.2,64.1 136.3,62.4 137.5,60.8 138.6,59.3 139.7,58 140.9,56.8 142,55.8 143.2,54.9 144.3,54.1 145.4,53.5 146.6,53 147.7,52.6 148.9,52.4 150,52.3 151.1,52.4 152.3,52.6 153.4,53 154.6,53.5 155.7,54.1 156.8,54.9 158,55.8 159.1,56.8 160.3,58 161.4,59.3 162.5,60.8 163.7,62.4 164.8,64.1 165.9,65.9 167.1,67.9 168.2,70 169.4,72.2 170.5,74.5 171.6,76.9 172.8,79.5 173.9,82.1 175.1,84.8 176.2,87.7 177.3,90.6 178.5,93.6 179.6,96.7 180.8,99.9 181.9,103.2 183,106.5 184.2,109.9 185.3,113.4 186.4,116.9 187.6,120.4 188.7,124 189.9,127.6 191,131.3 192.1,135 193.3,138.7 194.4,142.4 195.6,146.1 196.7,149.8 197.8,153.5 199,157.1 200.1,160.8 201.3,164.4 202.4,167.9 203.5,171.4 204.7,174.9 205.8,178.2 207,181.5 208.1,184.7 209.2,187.8 210.4,190.8 211.5,193.7 212.6,196.4 213.8,199.1 214.9,201.5 216.1,203.8 217.2,206 218.3,207.9 219.5,209.7 220.6,211.3 221.8,212.6 222.9,213.8 224,214.7 225.2,215.3 226.3,215.7 227.5,215.8 228.6,215.7 229.7,215.2 230.9,214.4 232,213.3 233.1,211.9 234.3,210.1 235.4,208 236.6,205.5 237.7,202.5 238.8,199.2 240,195.5 241.1,191.3 242.3,186.7 243.4,181.6 244.5,176.1 245.7,170 246.8,163.5 248,156.4 249.1,148.7 250.2,140.6 251.4,131.8 252.5,122.5 253.6,112.5 254.8,102 255.9,90.7 257.1,78.9 258.2,66.4 259.3,53.1 260.5,39.2 261.6,24.5" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="194.7" cy="143.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="203.7" y="141.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="105.3" cy="143.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="96.3" y="141.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text></svg>
:::

::: exemple L'étude sur IR₊, puis la symétrie

1. f′(x) = 4x(x² − 3) : sur IR₊, f décroît jusqu'à √3 puis croît, avec f(√3) = −1.
2. En +∞, f et f(x)/x tendent vers +∞ : branche parabolique de direction (y'Oy).
3. f″(x) = 12(x² − 1) change de signe en 1 : I(1 ; 3), et par symétrie J(−1 ; 3), sont des points d'inflexion.
4. En I, f′(1) = −8 : tangente y = −8x + 11. En J, par symétrie, y = 8x + 11.

:::

::: piege Oublier la moitié gauche
**Erreur : dire que le minimum est atteint en un seul point.** Le minimum global −1 est atteint en √3 et en −√3 ; 8 est un maximum local en 0.
:::

::: propriete
(C) coupe l'axe des ordonnées en (0 ; f(0)) et l'axe des abscisses aux zéros, obtenus par x² = X. Cas limite : x⁴ + x² + 1 a f″(x) = 12x² + 2 > 0, donc aucun point d'inflexion.
:::

::: verifie
Combien f(x) = x⁴ − 6x² + 8 a-t-elle de zéros ?

---

X² − 6X + 8 = 0 donne X = 2 ou 4 : quatre zéros, ±√2 et ±2.
:::

::: retenir
Paire : étudier sur IR₊, puis compléter par symétrie d'axe (O, j⃗).
:::

> 🏆 Sommet, pentes, inflexion, symétrie : tu peux dessiner le relief de tout polynôme de ce chapitre.
