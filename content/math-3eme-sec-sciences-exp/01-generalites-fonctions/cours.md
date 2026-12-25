# ⚔️ Généralités sur les fonctions — changer de courbe sans tout recalculer

> 💡 «Qui connaît une courbe en connaît dix autres : il suffit de savoir la replier, la découper, l'additionner.»

En 2ème année, tu as appris à lire une courbe : image, antécédent, variations, parité. Ce chapitre s'en sert pour **fabriquer** de nouvelles fonctions à partir de celles que tu connais, et pour prévoir leur comportement sans repartir de zéro. Huit notions, dans l'ordre du manuel.

## 🗺️ Courbe et ensemble de définition

Un écran affiche une courbe, sans formule.
Représente-t-elle une fonction, et pour quels x ? À l'inverse, on te donne f(x) = √(6 − 2x)/(x + 1) sans courbe : pour quels x ce nombre existe-t-il ?

::: definition
L'**ensemble de définition** de f est l'ensemble des réels x pour lesquels f(x) existe. Sa **représentation graphique** C_f est l'ensemble des points M(x ; f(x)) lorsque x le parcourt.
:::

::: figure Une verticale coupe la courbe d'une fonction en un point au plus
<svg viewBox="0 0 380 215">
<title>À gauche, une courbe que la verticale x = 2 coupe en un seul point ; à droite, une courbe que la même verticale coupe en deux points</title>
<line x1="15" y1="110" x2="175" y2="110" stroke="#0f172a" stroke-width="1.4"/>
<line x1="47" y1="190" x2="47" y2="30" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="175,110 167,106 167,114" fill="#0f172a"/>
<polygon points="47,30 43,38 51,38" fill="#0f172a"/>
<line x1="79" y1="113" x2="79" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="79" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="111" y1="113" x2="111" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="119" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="143" y1="113" x2="143" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="143" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<polyline points="47,110 47.64,105.47 48.28,103.6 48.92,102.16 49.56,100.95 50.2,99.88 50.84,98.91 51.48,98.03 52.12,97.2 52.76,96.42 53.4,95.69 54.04,94.99 54.68,94.32 55.32,93.68 55.96,93.07 56.6,92.47 57.24,91.9 57.88,91.34 58.52,90.8 59.16,90.27 59.8,89.76 60.44,89.26 61.08,88.77 61.72,88.3 62.36,87.83 63,87.37 63.64,86.92 64.28,86.48 64.92,86.05 65.56,85.63 66.2,85.21 66.84,84.8 67.48,84.4 68.12,84 68.76,83.61 69.4,83.23 70.04,82.85 70.68,82.47 71.32,82.1 71.96,81.74 72.6,81.38 73.24,81.02 73.88,80.67 74.52,80.32 75.16,79.98 75.8,79.64 76.44,79.31 77.08,78.97 77.72,78.65 78.36,78.32 79,78 79.64,77.68 80.28,77.37 80.92,77.05 81.56,76.74 82.2,76.44 82.84,76.13 83.48,75.83 84.12,75.53 84.76,75.24 85.4,74.95 86.04,74.65 86.68,74.37 87.32,74.08 87.96,73.8 88.6,73.51 89.24,73.23 89.88,72.96 90.52,72.68 91.16,72.41 91.8,72.14 92.44,71.87 93.08,71.6 93.72,71.33 94.36,71.07 95,70.81 95.64,70.55 96.28,70.29 96.92,70.03 97.56,69.78 98.2,69.52 98.84,69.27 99.48,69.02 100.12,68.77 100.76,68.52 101.4,68.28 102.04,68.03 102.68,67.79 103.32,67.55 103.96,67.31 104.6,67.07 105.24,66.83 105.88,66.59 106.52,66.36 107.16,66.12 107.8,65.89 108.44,65.66 109.08,65.43 109.72,65.2 110.36,64.97 111,64.75 111.64,64.52 112.28,64.29 112.92,64.07 113.56,63.85 114.2,63.63 114.84,63.41 115.48,63.19 116.12,62.97 116.76,62.75 117.4,62.54 118.04,62.32 118.68,62.11 119.32,61.89 119.96,61.68 120.6,61.47 121.24,61.26 121.88,61.05 122.52,60.84 123.16,60.63 123.8,60.43 124.44,60.22 125.08,60.01 125.72,59.81 126.36,59.61 127,59.4 127.64,59.2 128.28,59 128.92,58.8 129.56,58.6 130.2,58.4 130.84,58.2 131.48,58.01 132.12,57.81 132.76,57.61 133.4,57.42 134.04,57.22 134.68,57.03 135.32,56.84 135.96,56.65 136.6,56.45 137.24,56.26 137.88,56.07 138.52,55.88 139.16,55.69 139.8,55.51 140.44,55.32 141.08,55.13 141.72,54.95 142.36,54.76 143,54.57 143.64,54.39 144.28,54.21 144.92,54.02 145.56,53.84 146.2,53.66 146.84,53.48 147.48,53.3 148.12,53.12 148.76,52.94 149.4,52.76 150.04,52.58 150.68,52.4 151.32,52.22 151.96,52.05 152.6,51.87 153.24,51.69 153.88,51.52 154.52,51.34 155.16,51.17 155.8,50.99 156.44,50.82 157.08,50.65 157.72,50.48 158.36,50.3 159,50.13 159.64,49.96 160.28,49.79 160.92,49.62 161.56,49.45 162.2,49.28 162.84,49.12 163.48,48.95 164.12,48.78 164.76,48.61 165.4,48.45 166.04,48.28 166.68,48.11 167.32,47.95 167.96,47.78 168.6,47.62 169.24,47.46 169.88,47.29 170.52,47.13 171.16,46.97 171.8,46.81 172.44,46.64 173.08,46.48 173.72,46.32 174.36,46.16 175,46" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="111" y1="180.4" x2="111" y2="39.6" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/>
<circle cx="111" cy="64.75" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="95" y="39.6" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 point</text>
<text x="95" y="183.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fonction</text>
<line x1="200" y1="110" x2="360" y2="110" stroke="#0f172a" stroke-width="1.4"/>
<line x1="232" y1="190" x2="232" y2="30" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="360,110 352,106 352,114" fill="#0f172a"/>
<polygon points="232,30 228,38 236,38" fill="#0f172a"/>
<line x1="264" y1="113" x2="264" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="264" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="296" y1="113" x2="296" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="304" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="328" y1="113" x2="328" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="328" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<polyline points="360,174 357.45,173.36 354.93,172.72 352.44,172.08 349.96,171.44 347.52,170.8 345.1,170.16 342.71,169.52 340.34,168.88 338,168.24 335.68,167.6 333.39,166.96 331.12,166.32 328.88,165.68 326.67,165.04 324.48,164.4 322.32,163.76 320.18,163.12 318.07,162.48 315.98,161.84 313.92,161.2 311.88,160.56 309.88,159.92 307.89,159.28 305.93,158.64 304,158 302.09,157.36 300.21,156.72 298.36,156.08 296.52,155.44 294.72,154.8 292.94,154.16 291.19,153.52 289.46,152.88 287.76,152.24 286.08,151.6 284.43,150.96 282.8,150.32 281.2,149.68 279.63,149.04 278.08,148.4 276.56,147.76 275.06,147.12 273.59,146.48 272.14,145.84 270.72,145.2 269.32,144.56 267.96,143.92 266.61,143.28 265.29,142.64 264,142 262.73,141.36 261.49,140.72 260.28,140.08 259.08,139.44 257.92,138.8 256.78,138.16 255.67,137.52 254.58,136.88 253.52,136.24 252.48,135.6 251.47,134.96 250.48,134.32 249.52,133.68 248.59,133.04 247.68,132.4 246.8,131.76 245.94,131.12 245.11,130.48 244.3,129.84 243.52,129.2 242.76,128.56 242.04,127.92 241.33,127.28 240.65,126.64 240,126 239.37,125.36 238.77,124.72 238.2,124.08 237.64,123.44 237.12,122.8 236.62,122.16 236.15,121.52 235.7,120.88 235.28,120.24 234.88,119.6 234.51,118.96 234.16,118.32 233.84,117.68 233.55,117.04 233.28,116.4 233.04,115.76 232.82,115.12 232.63,114.48 232.46,113.84 232.32,113.2 232.2,112.56 232.12,111.92 232.05,111.28 232.01,110.64 232,110 232.01,109.36 232.05,108.72 232.12,108.08 232.2,107.44 232.32,106.8 232.46,106.16 232.63,105.52 232.82,104.88 233.04,104.24 233.28,103.6 233.55,102.96 233.84,102.32 234.16,101.68 234.51,101.04 234.88,100.4 235.28,99.76 235.7,99.12 236.15,98.48 236.62,97.84 237.12,97.2 237.64,96.56 238.2,95.92 238.77,95.28 239.37,94.64 240,94 240.65,93.36 241.33,92.72 242.04,92.08 242.76,91.44 243.52,90.8 244.3,90.16 245.11,89.52 245.94,88.88 246.8,88.24 247.68,87.6 248.59,86.96 249.52,86.32 250.48,85.68 251.47,85.04 252.48,84.4 253.52,83.76 254.58,83.12 255.67,82.48 256.78,81.84 257.92,81.2 259.08,80.56 260.28,79.92 261.49,79.28 262.73,78.64 264,78 265.29,77.36 266.61,76.72 267.96,76.08 269.32,75.44 270.72,74.8 272.14,74.16 273.59,73.52 275.06,72.88 276.56,72.24 278.08,71.6 279.63,70.96 281.2,70.32 282.8,69.68 284.43,69.04 286.08,68.4 287.76,67.76 289.46,67.12 291.19,66.48 292.94,65.84 294.72,65.2 296.52,64.56 298.36,63.92 300.21,63.28 302.09,62.64 304,62 305.93,61.36 307.89,60.72 309.88,60.08 311.88,59.44 313.92,58.8 315.98,58.16 318.07,57.52 320.18,56.88 322.32,56.24 324.48,55.6 326.67,54.96 328.88,54.32 331.12,53.68 333.39,53.04 335.68,52.4 338,51.76 340.34,51.12 342.71,50.48 345.1,49.84 347.52,49.2 349.96,48.56 352.44,47.92 354.93,47.28 357.45,46.64 360,46" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="296" y1="180.4" x2="296" y2="39.6" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/>
<circle cx="296" cy="64.75" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="296" cy="155.25" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="276.8" y="39.6" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 points</text>
<text x="280" y="183.6" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pas une fonction</text>
</svg>
:::

La verticale d'abscisse 2 représente le choix x = 2 : un seul point d'intersection, donc un seul nombre f(2). Deux points voudraient dire deux images, ce qu'une fonction n'admet pas.

::: exemple L'ensemble de définition de f(x) = √(6 − 2x)/(x + 1)

1. La racine exige un radicande positif ou nul : 6 − 2x ≥ 0, donc x ≤ 3 (on a divisé par −2, le sens change).
2. Le quotient exige un dénominateur non nul : x + 1 ≠ 0, donc x ≠ −1.
3. Les deux conditions doivent être vraies en même temps : l'ensemble de définition est ]−∞ ; −1[ ∪ ]−1 ; 3].

:::

::: piege
**Erreur : ne garder que la condition la plus visible.** Répondre ]−∞ ; 3] tente, parce que la racine attire l'œil. Mais en x = −1 on diviserait par zéro : il faut que **toutes** les conditions soient vraies à la fois.
:::

::: methode
Repère chaque opération interdite : dénominateur (≠ 0), radicande (≥ 0), racine placée au dénominateur (radicande > 0). Une valeur absolue ne crée aucune condition à elle seule.
:::

::: exemple Résoudre graphiquement f(x) ≥ g(x), avec f(x) = 4 − x² et g(x) = x + 2

1. Résoudre f(x) = g(x), c'est lire les abscisses des points communs aux deux courbes : −2 et 1.
2. Résoudre f(x) ≥ g(x), c'est lire les abscisses où C_f est au-dessus de C_g ou la rencontre : [−2 ; 1].

:::

::: figure Les solutions se lisent sur l'axe des abscisses
<svg viewBox="0 0 256 210">
<title>Parabole de f(x) = 4 − x² et droite de g(x) = x + 2, qui se coupent aux points d'abscisses −2 et 1</title>
<line x1="20" y1="165" x2="236" y2="165" stroke="#0f172a" stroke-width="1.4"/>
<line x1="128" y1="195" x2="128" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="236,165 228,161 228,169" fill="#0f172a"/>
<polygon points="128,15 124,23 132,23" fill="#0f172a"/>
<line x1="56" y1="168" x2="56" y2="162" stroke="#0f172a" stroke-width="1.2"/>
<text x="44" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="164" y1="168" x2="164" y2="162" stroke="#0f172a" stroke-width="1.2"/>
<text x="164" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="125.12" y1="45" x2="130.88" y2="45" stroke="#0f172a" stroke-width="1.2"/>
<text x="138.8" y="40.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<polyline points="48.8,190.2 50.12,185.4 51.44,180.68 52.76,176.04 54.08,171.49 55.4,167.01 56.72,162.61 58.04,158.3 59.36,154.06 60.68,149.91 62,145.83 63.32,141.84 64.64,137.93 65.96,134.1 67.28,130.35 68.6,126.68 69.92,123.09 71.24,119.58 72.56,116.15 73.88,112.8 75.2,109.53 76.52,106.35 77.84,103.24 79.16,100.22 80.48,97.27 81.8,94.41 83.12,91.63 84.44,88.92 85.76,86.3 87.08,83.76 88.4,81.3 89.72,78.92 91.04,76.62 92.36,74.4 93.68,72.27 95,70.21 96.32,68.23 97.64,66.34 98.96,64.52 100.28,62.79 101.6,61.13 102.92,59.56 104.24,58.07 105.56,56.66 106.88,55.33 108.2,54.08 109.52,52.91 110.84,51.82 112.16,50.81 113.48,49.88 114.8,49.03 116.12,48.27 117.44,47.58 118.76,46.98 120.08,46.45 121.4,46.01 122.72,45.65 124.04,45.36 125.36,45.16 126.68,45.04 128,45 129.32,45.04 130.64,45.16 131.96,45.36 133.28,45.65 134.6,46.01 135.92,46.45 137.24,46.98 138.56,47.58 139.88,48.27 141.2,49.03 142.52,49.88 143.84,50.81 145.16,51.82 146.48,52.91 147.8,54.07 149.12,55.33 150.44,56.66 151.76,58.07 153.08,59.56 154.4,61.13 155.72,62.79 157.04,64.52 158.36,66.34 159.68,68.23 161,70.21 162.32,72.27 163.64,74.4 164.96,76.62 166.28,78.92 167.6,81.3 168.92,83.76 170.24,86.3 171.56,88.92 172.88,91.63 174.2,94.41 175.52,97.27 176.84,100.22 178.16,103.24 179.48,106.35 180.8,109.53 182.12,112.8 183.44,116.15 184.76,119.58 186.08,123.09 187.4,126.68 188.72,130.35 190.04,134.1 191.36,137.93 192.68,141.84 194,145.83 195.32,149.91 196.64,154.06 197.96,158.3 199.28,162.61 200.6,167.01 201.92,171.49 203.24,176.04 204.56,180.68 205.88,185.4 207.2,190.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="27.2,189 28.73,187.73 30.26,186.45 31.79,185.17 33.32,183.9 34.85,182.62 36.38,181.35 37.91,180.07 39.44,178.8 40.97,177.53 42.5,176.25 44.03,174.97 45.56,173.7 47.09,172.42 48.62,171.15 50.15,169.88 51.68,168.6 53.21,167.32 54.74,166.05 56.27,164.77 57.8,163.5 59.33,162.22 60.86,160.95 62.39,159.67 63.92,158.4 65.45,157.12 66.98,155.85 68.51,154.57 70.04,153.3 71.57,152.03 73.1,150.75 74.63,149.47 76.16,148.2 77.69,146.93 79.22,145.65 80.75,144.38 82.28,143.1 83.81,141.82 85.34,140.55 86.87,139.28 88.4,138 89.93,136.73 91.46,135.45 92.99,134.18 94.52,132.9 96.05,131.62 97.58,130.35 99.11,129.07 100.64,127.8 102.17,126.52 103.7,125.25 105.23,123.98 106.76,122.7 108.29,121.43 109.82,120.15 111.35,118.88 112.88,117.6 114.41,116.33 115.94,115.05 117.47,113.78 119,112.5 120.53,111.22 122.06,109.95 123.59,108.67 125.12,107.4 126.65,106.12 128.18,104.85 129.71,103.58 131.24,102.3 132.77,101.03 134.3,99.75 135.83,98.48 137.36,97.2 138.89,95.93 140.42,94.65 141.95,93.38 143.48,92.1 145.01,90.82 146.54,89.55 148.07,88.27 149.6,87 151.13,85.72 152.66,84.45 154.19,83.18 155.72,81.9 157.25,80.63 158.78,79.35 160.31,78.08 161.84,76.8 163.37,75.53 164.9,74.25 166.43,72.97 167.96,71.7 169.49,70.43 171.02,69.15 172.55,67.88 174.08,66.6 175.61,65.33 177.14,64.05 178.67,62.78 180.2,61.5 181.73,60.23 183.26,58.95 184.79,57.68 186.32,56.4 187.85,55.12 189.38,53.85 190.91,52.58 192.44,51.3 193.97,50.03 195.5,48.75 197.03,47.48 198.56,46.2 200.09,44.93 201.62,43.65 203.15,42.37 204.68,41.1 206.21,39.83 207.74,38.55 209.27,37.27 210.8,36" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="164" y1="165" x2="164" y2="75" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<circle cx="56" cy="165" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="164" cy="75" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="88.4" y="51" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<text x="225" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_g</text>
</svg>
:::

Entre les deux points orange, la courbe verte est au-dessus de la bleue : leurs abscisses, −2 et 1, bornent l'ensemble des solutions.

::: verifie À toi : une racine au dénominateur
Quel est l'ensemble de définition de x ↦ 5/√(x − 4) ?

---

Le radicande doit être positif ou nul, et la racine, au dénominateur, ne doit pas être nulle. Les deux conditions donnent x − 4 > 0 : l'ensemble de définition est ]4 ; +∞[.
:::

::: retenir
Ensemble de définition : toutes les conditions d'existence, vraies en même temps.
:::

## 🔁 Variations ; les courbes de −f, |f| et 2f

On connaît la courbe de f(x) = (x − 1)² − 2 sur [−1 ; 3].
Faut-il un nouveau tableau de valeurs pour tracer |f| ?

::: definition
Sur un intervalle I, f est **croissante** si a ≤ b entraîne f(a) ≤ f(b), **décroissante** si a ≤ b entraîne f(a) ≥ f(b), et **constante** si f(a) = f(b) pour tous a et b de I. Elle est **monotone** sur I si elle est croissante ou décroissante sur I.
:::

::: figure Replier sous l'axe : la courbe de |f| se déduit de celle de f
<svg viewBox="0 0 380 215">
<title>À gauche la courbe de f sur [−1 ; 3], avec f(x) = (x − 1)² − 2 ; à droite celle de |f|, obtenue en repliant au-dessus de l'axe des abscisses la partie située en dessous</title>
<line x1="15" y1="110" x2="175" y2="110" stroke="#0f172a" stroke-width="1.4"/>
<line x1="63" y1="190" x2="63" y2="30" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="175,110 167,106 167,114" fill="#0f172a"/>
<polygon points="63,30 59,38 67,38" fill="#0f172a"/>
<line x1="95" y1="113" x2="95" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="95" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="159" y1="113" x2="159" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="159" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="60" y1="174" x2="66" y2="174" stroke="#0f172a" stroke-width="1.2"/>
<text x="57" y="178" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="60" y1="46" x2="66" y2="46" stroke="#0f172a" stroke-width="1.2"/>
<text x="57" y="50" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<polyline points="31,46 32.07,50.23 33.13,54.39 34.2,58.48 35.27,62.5 36.33,66.44 37.4,70.32 38.47,74.12 39.53,77.86 40.6,81.52 41.67,85.11 42.73,88.63 43.8,92.08 44.87,95.46 45.93,98.76 47,102 48.07,105.16 49.13,108.26 50.2,111.28 51.27,114.23 52.33,117.11 53.4,119.92 54.47,122.66 55.53,125.32 56.6,127.92 57.67,130.44 58.73,132.9 59.8,135.28 60.87,137.59 61.93,139.83 63,142 64.07,144.1 65.13,146.12 66.2,148.08 67.27,149.96 68.33,151.78 69.4,153.52 70.47,155.19 71.53,156.79 72.6,158.32 73.67,159.78 74.73,161.16 75.8,162.48 76.87,163.72 77.93,164.9 79,166 80.07,167.03 81.13,167.99 82.2,168.88 83.27,169.7 84.33,170.44 85.4,171.12 86.47,171.72 87.53,172.26 88.6,172.72 89.67,173.11 90.73,173.43 91.8,173.68 92.87,173.86 93.93,173.96 95,174 96.07,173.96 97.13,173.86 98.2,173.68 99.27,173.43 100.33,173.11 101.4,172.72 102.47,172.26 103.53,171.72 104.6,171.12 105.67,170.44 106.73,169.7 107.8,168.88 108.87,167.99 109.93,167.03 111,166 112.07,164.9 113.13,163.72 114.2,162.48 115.27,161.16 116.33,159.78 117.4,158.32 118.47,156.79 119.53,155.19 120.6,153.52 121.67,151.78 122.73,149.96 123.8,148.08 124.87,146.12 125.93,144.1 127,142 128.07,139.83 129.13,137.59 130.2,135.28 131.27,132.9 132.33,130.44 133.4,127.92 134.47,125.32 135.53,122.66 136.6,119.92 137.67,117.11 138.73,114.23 139.8,111.28 140.87,108.26 141.93,105.16 143,102 144.07,98.76 145.13,95.46 146.2,92.08 147.27,88.63 148.33,85.11 149.4,81.52 150.47,77.86 151.53,74.12 152.6,70.32 153.67,66.44 154.73,62.5 155.8,58.48 156.87,54.39 157.93,50.23 159,46" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="31" cy="46" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<circle cx="159" cy="46" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<text x="95" y="188.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<line x1="200" y1="110" x2="360" y2="110" stroke="#0f172a" stroke-width="1.4"/>
<line x1="248" y1="190" x2="248" y2="30" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="360,110 352,106 352,114" fill="#0f172a"/>
<polygon points="248,30 244,38 252,38" fill="#0f172a"/>
<line x1="280" y1="113" x2="280" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="280" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="344" y1="113" x2="344" y2="107" stroke="#0f172a" stroke-width="1.2"/>
<text x="344" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="245" y1="174" x2="251" y2="174" stroke="#0f172a" stroke-width="1.2"/>
<text x="242" y="178" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="245" y1="46" x2="251" y2="46" stroke="#0f172a" stroke-width="1.2"/>
<text x="242" y="50" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<polyline points="216,46 217.07,50.23 218.13,54.39 219.2,58.48 220.27,62.5 221.33,66.44 222.4,70.32 223.47,74.12 224.53,77.86 225.6,81.52 226.67,85.11 227.73,88.63 228.8,92.08 229.87,95.46 230.93,98.76 232,102 233.07,105.16 234.13,108.26 235.2,111.28 236.27,114.23 237.33,117.11 238.4,119.92 239.47,122.66 240.53,125.32 241.6,127.92 242.67,130.44 243.73,132.9 244.8,135.28 245.87,137.59 246.93,139.83 248,142 249.07,144.1 250.13,146.12 251.2,148.08 252.27,149.96 253.33,151.78 254.4,153.52 255.47,155.19 256.53,156.79 257.6,158.32 258.67,159.78 259.73,161.16 260.8,162.48 261.87,163.72 262.93,164.9 264,166 265.07,167.03 266.13,167.99 267.2,168.88 268.27,169.7 269.33,170.44 270.4,171.12 271.47,171.72 272.53,172.26 273.6,172.72 274.67,173.11 275.73,173.43 276.8,173.68 277.87,173.86 278.93,173.96 280,174 281.07,173.96 282.13,173.86 283.2,173.68 284.27,173.43 285.33,173.11 286.4,172.72 287.47,172.26 288.53,171.72 289.6,171.12 290.67,170.44 291.73,169.7 292.8,168.88 293.87,167.99 294.93,167.03 296,166 297.07,164.9 298.13,163.72 299.2,162.48 300.27,161.16 301.33,159.78 302.4,158.32 303.47,156.79 304.53,155.19 305.6,153.52 306.67,151.78 307.73,149.96 308.8,148.08 309.87,146.12 310.93,144.1 312,142 313.07,139.83 314.13,137.59 315.2,135.28 316.27,132.9 317.33,130.44 318.4,127.92 319.47,125.32 320.53,122.66 321.6,119.92 322.67,117.11 323.73,114.23 324.8,111.28 325.87,108.26 326.93,105.16 328,102 329.07,98.76 330.13,95.46 331.2,92.08 332.27,88.63 333.33,85.11 334.4,81.52 335.47,77.86 336.53,74.12 337.6,70.32 338.67,66.44 339.73,62.5 340.8,58.48 341.87,54.39 342.93,50.23 344,46" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/>
<polyline points="216,46 216.16,46.62 216.31,47.25 216.47,47.87 216.62,48.49 216.78,49.11 216.94,49.72 217.09,50.34 217.25,50.95 217.41,51.56 217.56,52.17 217.72,52.78 217.87,53.39 218.03,53.99 218.19,54.6 218.34,55.2 218.5,55.8 218.66,56.4 218.81,57 218.97,57.6 219.12,58.19 219.28,58.79 219.44,59.38 219.59,59.97 219.75,60.56 219.91,61.14 220.06,61.73 220.22,62.31 220.37,62.9 220.53,63.48 220.69,64.06 220.84,64.64 221,65.21 221.15,65.79 221.31,66.36 221.47,66.94 221.62,67.51 221.78,68.08 221.94,68.64 222.09,69.21 222.25,69.77 222.4,70.34 222.56,70.9 222.72,71.46 222.87,72.02 223.03,72.57 223.19,73.13 223.34,73.68 223.5,74.24 223.65,74.79 223.81,75.34 223.97,75.88 224.12,76.43 224.28,76.97 224.44,77.52 224.59,78.06 224.75,78.6 224.9,79.14 225.06,79.68 225.22,80.21 225.37,80.75 225.53,81.28 225.69,81.81 225.84,82.34 226,82.87 226.15,83.39 226.31,83.92 226.47,84.44 226.62,84.96 226.78,85.48 226.93,86 227.09,86.52 227.25,87.04 227.4,87.55 227.56,88.06 227.72,88.57 227.87,89.08 228.03,89.59 228.18,90.1 228.34,90.6 228.5,91.11 228.65,91.61 228.81,92.11 228.97,92.61 229.12,93.11 229.28,93.6 229.43,94.1 229.59,94.59 229.75,95.08 229.9,95.57 230.06,96.06 230.22,96.55 230.37,97.03 230.53,97.51 230.68,98 230.84,98.48 231,98.96 231.15,99.43 231.31,99.91 231.46,100.39 231.62,100.86 231.78,101.33 231.93,101.8 232.09,102.27 232.25,102.74 232.4,103.2 232.56,103.66 232.71,104.13 232.87,104.59 233.03,105.05 233.18,105.51 233.34,105.96 233.5,106.42 233.65,106.87 233.81,107.32 233.96,107.77 234.12,108.22 234.28,108.67 234.43,109.11 234.59,109.56 234.75,110" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="234.75,110 235.5,107.88 236.25,105.8 237.01,103.76 237.76,101.75 238.52,99.78 239.27,97.84 240.02,95.94 240.78,94.07 241.53,92.24 242.29,90.44 243.04,88.68 243.8,86.96 244.55,85.27 245.3,83.62 246.06,82 246.81,80.42 247.57,78.87 248.32,77.36 249.08,75.88 249.83,74.44 250.58,73.04 251.34,71.67 252.09,70.34 252.85,69.04 253.6,67.78 254.36,66.55 255.11,65.36 255.86,64.2 256.62,63.08 257.37,62 258.13,60.95 258.88,59.94 259.64,58.96 260.39,58.02 261.14,57.11 261.9,56.24 262.65,55.4 263.41,54.6 264.16,53.84 264.92,53.11 265.67,52.42 266.42,51.76 267.18,51.14 267.93,50.55 268.69,50 269.44,49.48 270.19,49 270.95,48.56 271.7,48.15 272.46,47.78 273.21,47.44 273.97,47.14 274.72,46.87 275.47,46.64 276.23,46.44 276.98,46.28 277.74,46.16 278.49,46.07 279.25,46.02 280,46 280.75,46.02 281.51,46.07 282.26,46.16 283.02,46.28 283.77,46.44 284.53,46.64 285.28,46.87 286.03,47.14 286.79,47.44 287.54,47.78 288.3,48.15 289.05,48.56 289.81,49 290.56,49.48 291.31,50 292.07,50.55 292.82,51.14 293.58,51.76 294.33,52.42 295.08,53.11 295.84,53.84 296.59,54.6 297.35,55.4 298.1,56.24 298.86,57.11 299.61,58.02 300.36,58.96 301.12,59.94 301.87,60.95 302.63,62 303.38,63.08 304.14,64.2 304.89,65.36 305.64,66.55 306.4,67.78 307.15,69.04 307.91,70.34 308.66,71.67 309.42,73.04 310.17,74.44 310.92,75.88 311.68,77.36 312.43,78.87 313.19,80.42 313.94,82 314.7,83.62 315.45,85.27 316.2,86.96 316.96,88.68 317.71,90.44 318.47,92.24 319.22,94.07 319.98,95.94 320.73,97.84 321.48,99.78 322.24,101.75 322.99,103.76 323.75,105.8 324.5,107.88 325.25,110" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="325.25,110 325.41,109.56 325.57,109.11 325.72,108.67 325.88,108.22 326.04,107.77 326.19,107.32 326.35,106.87 326.5,106.42 326.66,105.96 326.82,105.51 326.97,105.05 327.13,104.59 327.29,104.13 327.44,103.66 327.6,103.2 327.75,102.74 327.91,102.27 328.07,101.8 328.22,101.33 328.38,100.86 328.54,100.39 328.69,99.91 328.85,99.43 329,98.96 329.16,98.48 329.32,98 329.47,97.51 329.63,97.03 329.78,96.55 329.94,96.06 330.1,95.57 330.25,95.08 330.41,94.59 330.57,94.1 330.72,93.6 330.88,93.11 331.03,92.61 331.19,92.11 331.35,91.61 331.5,91.11 331.66,90.6 331.82,90.1 331.97,89.59 332.13,89.08 332.28,88.57 332.44,88.06 332.6,87.55 332.75,87.04 332.91,86.52 333.07,86 333.22,85.48 333.38,84.96 333.53,84.44 333.69,83.92 333.85,83.39 334,82.87 334.16,82.34 334.31,81.81 334.47,81.28 334.63,80.75 334.78,80.21 334.94,79.68 335.1,79.14 335.25,78.6 335.41,78.06 335.56,77.52 335.72,76.97 335.88,76.43 336.03,75.88 336.19,75.34 336.35,74.79 336.5,74.24 336.66,73.68 336.81,73.13 336.97,72.57 337.13,72.02 337.28,71.46 337.44,70.9 337.6,70.34 337.75,69.77 337.91,69.21 338.06,68.64 338.22,68.08 338.38,67.51 338.53,66.94 338.69,66.36 338.85,65.79 339,65.21 339.16,64.64 339.31,64.06 339.47,63.48 339.63,62.9 339.78,62.31 339.94,61.73 340.09,61.14 340.25,60.56 340.41,59.97 340.56,59.38 340.72,58.79 340.88,58.19 341.03,57.6 341.19,57 341.34,56.4 341.5,55.8 341.66,55.2 341.81,54.6 341.97,53.99 342.13,53.39 342.28,52.78 342.44,52.17 342.59,51.56 342.75,50.95 342.91,50.34 343.06,49.72 343.22,49.11 343.38,48.49 343.53,47.87 343.69,47.25 343.84,46.62 344,46" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="216" cy="46" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="344" cy="46" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="280" cy="46" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="280" y="36.4" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_|f|</text>
</svg>
:::

Là où la courbe de f est sous l'axe, on prend son symétrique par rapport à l'axe des abscisses ; ailleurs, rien ne bouge.

::: exemple Les variations de −f, |f| et 2f

1. f est décroissante sur [−1 ; 1] et croissante sur [1 ; 3] ; elle s'annule en 1 − √2 et en 1 + √2.
2. −f change chaque ordonnée en son opposée : l'ordre des images est renversé. −f est croissante sur [−1 ; 1] et décroissante sur [1 ; 3].
3. |f| vaut f là où f est positive et −f là où f est négative : elle est décroissante sur [−1 ; 1 − √2], croissante sur [1 − √2 ; 1], décroissante sur [1 ; 1 + √2], croissante sur [1 + √2 ; 3].
4. 2f double chaque ordonnée sans changer l'ordre : mêmes variations que f, avec 2f(1) = −4.

:::

::: piege
**Erreur : donner à |f| les variations de f.** La courbe se ressemble en partie, d'où la tentation. Mais là où f est négative, |f| = −f : le sens de variation y est **renversé**.
:::

::: propriete
−f : symétrique de C_f par rapport à l'axe des abscisses, variations renversées. 2f : ordonnées doublées, mêmes variations. |f| : C_f là où f ≥ 0, C_(−f) là où f ≤ 0. Cas limite : si f ≥ 0 partout, |f| = f.
:::

::: verifie À toi : un point qui voyage
Le point A(4 ; −3) est sur C_f. Quels points obtient-on sur les courbes de −f, de |f| et de 2f ?

---

L'abscisse ne change pas, seule l'ordonnée est transformée : (4 ; 3) pour −f (opposée), (4 ; 3) pour |f| (valeur absolue de −3), (4 ; −6) pour 2f (double).
:::

::: retenir
On transforme les ordonnées, jamais les abscisses ; multiplier par un négatif renverse les variations.
:::

## 🪞 Fonctions paires, fonctions impaires

Tu dois tracer x ↦ x² et x ↦ x³/3 en ne calculant que pour x ≥ 0.
Comment obtenir l'autre moitié ?

::: definition
Soit f définie sur D, avec **−x dans D pour tout x de D**. f est **paire** si f(−x) = f(x) pour tout x de D ; f est **impaire** si f(−x) = −f(x) pour tout x de D.
:::

::: figure Deux symétries : par rapport à l'axe des ordonnées, ou par rapport à l'origine
<svg viewBox="0 0 385 220">
<title>À gauche une courbe symétrique par rapport à l'axe des ordonnées, à droite une courbe symétrique par rapport à l'origine</title>
<line x1="15" y1="146" x2="175" y2="146" stroke="#0f172a" stroke-width="1.4"/>
<line x1="95" y1="202" x2="95" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="175,146 167,142 167,150" fill="#0f172a"/>
<polygon points="95,20 91,28 99,28" fill="#0f172a"/>
<polyline points="31,34 32.07,37.7 33.13,41.34 34.2,44.92 35.27,48.44 36.33,51.89 37.4,55.28 38.47,58.61 39.53,61.88 40.6,65.08 41.67,68.22 42.73,71.3 43.8,74.32 44.87,77.28 45.93,80.17 47,83 48.07,85.77 49.13,88.48 50.2,91.12 51.27,93.7 52.33,96.22 53.4,98.68 54.47,101.08 55.53,103.41 56.6,105.68 57.67,107.89 58.73,110.04 59.8,112.12 60.87,114.14 61.93,116.1 63,118 64.07,119.84 65.13,121.61 66.2,123.32 67.27,124.97 68.33,126.56 69.4,128.08 70.47,129.54 71.53,130.94 72.6,132.28 73.67,133.56 74.73,134.77 75.8,135.92 76.87,137.01 77.93,138.04 79,139 80.07,139.9 81.13,140.74 82.2,141.52 83.27,142.24 84.33,142.89 85.4,143.48 86.47,144.01 87.53,144.48 88.6,144.88 89.67,145.22 90.73,145.5 91.8,145.72 92.87,145.88 93.93,145.97 95,146 96.07,145.97 97.13,145.88 98.2,145.72 99.27,145.5 100.33,145.22 101.4,144.88 102.47,144.48 103.53,144.01 104.6,143.48 105.67,142.89 106.73,142.24 107.8,141.52 108.87,140.74 109.93,139.9 111,139 112.07,138.04 113.13,137.01 114.2,135.92 115.27,134.77 116.33,133.56 117.4,132.28 118.47,130.94 119.53,129.54 120.6,128.08 121.67,126.56 122.73,124.97 123.8,123.32 124.87,121.61 125.93,119.84 127,118 128.07,116.1 129.13,114.14 130.2,112.12 131.27,110.04 132.33,107.89 133.4,105.68 134.47,103.41 135.53,101.08 136.6,98.68 137.67,96.22 138.73,93.7 139.8,91.12 140.87,88.48 141.93,85.77 143,83 144.07,80.17 145.13,77.28 146.2,74.32 147.27,71.3 148.33,68.22 149.4,65.08 150.47,61.88 151.53,58.61 152.6,55.28 153.67,51.89 154.73,48.44 155.8,44.92 156.87,41.34 157.93,37.7 159,34" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="47" cy="83" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="143" cy="83" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="47" y1="83" x2="143" y2="83" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<line x1="47" y1="146" x2="47" y2="83" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="143" y1="146" x2="143" y2="83" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<text x="47" y="161.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−x</text>
<text x="143" y="161.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="95" y="196.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">paire</text>
<line x1="205" y1="111" x2="365" y2="111" stroke="#0f172a" stroke-width="1.4"/>
<line x1="285" y1="202" x2="285" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="365,111 357,107 357,115" fill="#0f172a"/>
<polygon points="285,20 281,28 289,28" fill="#0f172a"/>
<polyline points="221,185.67 222.07,182 223.13,178.45 224.2,175.02 225.27,171.71 226.33,168.51 227.4,165.43 228.47,162.46 229.53,159.61 230.6,156.85 231.67,154.21 232.73,151.67 233.8,149.23 234.87,146.89 235.93,144.65 237,142.5 238.07,140.45 239.13,138.48 240.2,136.61 241.27,134.82 242.33,133.12 243.4,131.51 244.47,129.97 245.53,128.51 246.6,127.13 247.67,125.82 248.73,124.59 249.8,123.42 250.87,122.33 251.93,121.3 253,120.33 254.07,119.43 255.13,118.59 256.2,117.8 257.27,117.08 258.33,116.4 259.4,115.78 260.47,115.21 261.53,114.68 262.6,114.2 263.67,113.77 264.73,113.37 265.8,113.02 266.87,112.7 267.93,112.42 269,112.17 270.07,111.95 271.13,111.76 272.2,111.6 273.27,111.46 274.33,111.35 275.4,111.25 276.47,111.18 277.53,111.12 278.6,111.07 279.67,111.04 280.73,111.02 281.8,111.01 282.87,111 283.93,111 285,111 286.07,111 287.13,111 288.2,110.99 289.27,110.98 290.33,110.96 291.4,110.93 292.47,110.88 293.53,110.82 294.6,110.75 295.67,110.65 296.73,110.54 297.8,110.4 298.87,110.24 299.93,110.05 301,109.83 302.07,109.58 303.13,109.3 304.2,108.98 305.27,108.63 306.33,108.23 307.4,107.8 308.47,107.32 309.53,106.79 310.6,106.22 311.67,105.6 312.73,104.92 313.8,104.2 314.87,103.41 315.93,102.57 317,101.67 318.07,100.7 319.13,99.67 320.2,98.58 321.27,97.41 322.33,96.18 323.4,94.87 324.47,93.49 325.53,92.03 326.6,90.49 327.67,88.88 328.73,87.18 329.8,85.39 330.87,83.52 331.93,81.55 333,79.5 334.07,77.35 335.13,75.11 336.2,72.77 337.27,70.33 338.33,67.79 339.4,65.15 340.47,62.39 341.53,59.54 342.6,56.57 343.67,53.49 344.73,50.29 345.8,46.98 346.87,43.55 347.93,40 349,36.33" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="237" cy="142.5" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="333" cy="79.5" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="237" y1="142.5" x2="333" y2="79.5" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<line x1="237" y1="111" x2="237" y2="142.5" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="333" y1="111" x2="333" y2="79.5" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<text x="237" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−x</text>
<text x="333" y="126.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="313.8" y="192.2" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">impaire</text>
</svg>
:::

Les points orange d'abscisses x et −x ont la même ordonnée dans le cas pair, des ordonnées opposées dans le cas impair. Cette symétrie de la courbe caractérise la parité, dans un repère orthogonal pour le cas pair.

::: exemple La parité de f(x) = x³/(x² − 1)

1. f est définie quand x² − 1 ≠ 0, sur ℝ\{1 ; −1} : avec chaque x, cet ensemble contient −x.
2. f(−x) = (−x)³/((−x)² − 1) = −x³/(x² − 1), car le cube garde le signe et le carré le perd.
3. Donc f(−x) = −f(x) : f est impaire, sa courbe est symétrique par rapport à l'origine.

:::

::: piege
**Erreur : calculer f(−x) sans regarder D.** Pour h(x) = x² sur [−1 ; 2], l'égalité h(−x) = h(x) se vérifie quand les deux nombres existent, et l'on conclut « paire ». Or 2 est dans D et −2 n'y est pas : h n'est ni paire ni impaire.
:::

::: propriete
On vérifie D d'abord, f(−x) ensuite. Une fonction peut n'être ni paire ni impaire, comme x ↦ x + 1. Cas limite : une fonction impaire définie en 0 vérifie f(0) = 0.
:::

::: verifie À toi : pourquoi f(0) = 0 ?
f est impaire et 0 est dans son ensemble de définition. Justifie que f(0) = 0.

---

En x = 0, la définition donne f(−0) = −f(0). Comme −0 = 0, on a f(0) = −f(0), donc 2f(0) = 0 et f(0) = 0.
:::

::: retenir
Parité = ensemble de définition symétrique, puis comparaison de f(−x) avec f(x) et −f(x).
:::

## ✂️ Restriction d'une fonction

Une parabole est tracée sur ℝ, mais le problème ne garde que les x de [0 ; 3], par exemple parce que x est une durée bornée.
Quelle fonction étudie-t-on alors ?

::: definition
Soit f définie sur E et D une partie de E. La **restriction** de f à D est la fonction g définie sur D par g(x) = f(x).
:::

::: figure La restriction ne garde qu'un arc de la courbe
<svg viewBox="0 0 310 250">
<title>Parabole de f(x) = x² − 2x − 3 en pointillés et, en trait épais, l'arc d'abscisses comprises entre 0 et 3, courbe de la restriction g</title>
<line x1="25" y1="132" x2="285" y2="132" stroke="#0f172a" stroke-width="1.4"/>
<line x1="105" y1="224" x2="105" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="285,132 277,128 277,136" fill="#0f172a"/>
<polygon points="105,20 101,28 109,28" fill="#0f172a"/>
<line x1="65" y1="135" x2="65" y2="129" stroke="#0f172a" stroke-width="1.2"/>
<text x="54" y="147" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="145" y1="135" x2="145" y2="129" stroke="#0f172a" stroke-width="1.2"/>
<text x="145" y="147" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="225" y1="135" x2="225" y2="129" stroke="#0f172a" stroke-width="1.2"/>
<text x="233" y="147" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="102" y1="212" x2="108" y2="212" stroke="#0f172a" stroke-width="1.2"/>
<text x="99" y="216" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text>
<line x1="102" y1="32" x2="108" y2="32" stroke="#0f172a" stroke-width="1.2"/>
<text x="99" y="36" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<polyline points="27,37.95 29,43.8 31,49.55 33,55.2 35,60.75 37,66.2 39,71.55 41,76.8 43,81.95 45,87 47,91.95 49,96.8 51,101.55 53,106.2 55,110.75 57,115.2 59,119.55 61,123.8 63,127.95 65,132 67,135.95 69,139.8 71,143.55 73,147.2 75,150.75 77,154.2 79,157.55 81,160.8 83,163.95 85,167 87,169.95 89,172.8 91,175.55 93,178.2 95,180.75 97,183.2 99,185.55 101,187.8 103,189.95 105,192 107,193.95 109,195.8 111,197.55 113,199.2 115,200.75 117,202.2 119,203.55 121,204.8 123,205.95 125,207 127,207.95 129,208.8 131,209.55 133,210.2 135,210.75 137,211.2 139,211.55 141,211.8 143,211.95 145,212 147,211.95 149,211.8 151,211.55 153,211.2 155,210.75 157,210.2 159,209.55 161,208.8 163,207.95 165,207 167,205.95 169,204.8 171,203.55 173,202.2 175,200.75 177,199.2 179,197.55 181,195.8 183,193.95 185,192 187,189.95 189,187.8 191,185.55 193,183.2 195,180.75 197,178.2 199,175.55 201,172.8 203,169.95 205,167 207,163.95 209,160.8 211,157.55 213,154.2 215,150.75 217,147.2 219,143.55 221,139.8 223,135.95 225,132 227,127.95 229,123.8 231,119.55 233,115.2 235,110.75 237,106.2 239,101.55 241,96.8 243,91.95 245,87 247,81.95 249,76.8 251,71.55 253,66.2 255,60.75 257,55.2 259,49.55 261,43.8 263,37.95 265,32 267,25.95" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/>
<polyline points="105,192 106,192.99 107,193.95 108,194.89 109,195.8 110,196.69 111,197.55 112,198.39 113,199.2 114,199.99 115,200.75 116,201.49 117,202.2 118,202.89 119,203.55 120,204.19 121,204.8 122,205.39 123,205.95 124,206.49 125,207 126,207.49 127,207.95 128,208.39 129,208.8 130,209.19 131,209.55 132,209.89 133,210.2 134,210.49 135,210.75 136,210.99 137,211.2 138,211.39 139,211.55 140,211.69 141,211.8 142,211.89 143,211.95 144,211.99 145,212 146,211.99 147,211.95 148,211.89 149,211.8 150,211.69 151,211.55 152,211.39 153,211.2 154,210.99 155,210.75 156,210.49 157,210.2 158,209.89 159,209.55 160,209.19 161,208.8 162,208.39 163,207.95 164,207.49 165,207 166,206.49 167,205.95 168,205.39 169,204.8 170,204.19 171,203.55 172,202.89 173,202.2 174,201.49 175,200.75 176,199.99 177,199.2 178,198.39 179,197.55 180,196.69 181,195.8 182,194.89 183,193.95 184,192.99 185,192 186,190.99 187,189.95 188,188.89 189,187.8 190,186.69 191,185.55 192,184.39 193,183.2 194,181.99 195,180.75 196,179.49 197,178.2 198,176.89 199,175.55 200,174.19 201,172.8 202,171.39 203,169.95 204,168.49 205,167 206,165.49 207,163.95 208,162.39 209,160.8 210,159.19 211,157.55 212,155.89 213,154.2 214,152.49 215,150.75 216,148.99 217,147.2 218,145.39 219,143.55 220,141.69 221,139.8 222,137.89 223,135.95 224,133.99 225,132" fill="none" stroke="#b45309" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="105" cy="192" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="225" cy="132" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="247" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<text x="209" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_g</text>
</svg>
:::

L'arc orange est la courbe de g : ce sont les points de C_f dont l'abscisse appartient à D = [0 ; 3].

::: exemple Restreindre f(x) = x² − 2x − 3 à [0 ; 3]

1. g est définie sur [0 ; 3] seulement, avec g(x) = x² − 2x − 3 : la formule ne change pas, l'ensemble change.
2. On écrit f(x) = (x − 1)² − 4 : le minimum −4, atteint en 1, reste sur l'arc car 1 appartient à [0 ; 3].
3. Le maximum de g vaut g(3) = 0, alors que f n'a pas de maximum sur ℝ.

:::

::: exemple Se débarrasser d'une valeur absolue

1. Soit f(x) = |x + 5| − 3x sur ℝ, et g sa restriction à [−5 ; +∞[.
2. Sur cet intervalle x + 5 ≥ 0, donc |x + 5| = x + 5.
3. g(x) = x + 5 − 3x = 5 − 2x : la restriction est affine, f ne l'est pas sur ℝ.

:::

::: piege
**Erreur : prêter à g les propriétés de f sans regarder D.** La formule est la même, d'où la confusion. Mais un maximum ou un minimum, une symétrie ou un sens de variation dépendent de l'ensemble sur lequel on se place.
:::

::: propriete
La courbe de g est la partie de C_f d'abscisses dans D. Cas limite : si f est croissante sur E, toute restriction à un intervalle contenu dans E l'est aussi ; la réciproque n'est pas vraie.
:::

::: verifie À toi : de l'autre côté
Avec f(x) = |x + 5| − 3x, donne l'expression de la restriction de f à ]−∞ ; −5].

---

Sur cet intervalle x + 5 ≤ 0, donc |x + 5| = −x − 5. La restriction vaut −x − 5 − 3x = −4x − 5.
:::

::: retenir
Restreindre, c'est garder la formule et réduire l'ensemble : la courbe perd des points.
:::

## 🏔️ Maximum, minimum ; fonction majorée, minorée, bornée

La courbe de f(x) = 4/(x² + 2) − 1 descend des deux côtés sans passer sous la hauteur −1.
Ce nombre −1 est-il un minimum ?

::: definition
f admet un **maximum** sur D en un réel x₀ de D si f(x) ≤ f(x₀) pour tout x de D, un **minimum** si f(x₀) ≤ f(x). Un **extremum** est un maximum ou un minimum. f est **majorée** sur D s'il existe M tel que f(x) ≤ M pour tout x de D ; M est alors un **majorant** de f. f est **minorée** s'il existe m tel que m ≤ f(x) pour tout x de D ; m est un **minorant**. f est **bornée** si elle est majorée et minorée.
:::

::: figure La courbe touche y = 1, mais reste au-dessus de y = −1
<svg viewBox="0 0 380 220">
<title>Courbe de x ↦ 4/(x² + 2) − 1, comprise entre la droite y = −1, qu'elle n'atteint pas, et la droite y = 1, qu'elle touche en x = 0</title>
<line x1="20" y1="108" x2="360" y2="108" stroke="#0f172a" stroke-width="1.4"/>
<line x1="190" y1="196" x2="190" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="360,108 352,104 352,112" fill="#0f172a"/>
<polygon points="190,20 186,28 194,28" fill="#0f172a"/>
<line x1="54" y1="111" x2="54" y2="105" stroke="#0f172a" stroke-width="1.2"/>
<text x="54" y="123" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text>
<line x1="122" y1="111" x2="122" y2="105" stroke="#0f172a" stroke-width="1.2"/>
<text x="122" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="258" y1="111" x2="258" y2="105" stroke="#0f172a" stroke-width="1.2"/>
<text x="258" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="326" y1="111" x2="326" y2="105" stroke="#0f172a" stroke-width="1.2"/>
<text x="326" y="123" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<polyline points="26.8,154.21 28.16,154.08 29.52,153.94 30.88,153.8 32.24,153.65 33.6,153.5 34.96,153.35 36.32,153.19 37.68,153.03 39.04,152.87 40.4,152.7 41.76,152.53 43.12,152.35 44.48,152.17 45.84,151.99 47.2,151.8 48.56,151.6 49.92,151.41 51.28,151.2 52.64,150.99 54,150.78 55.36,150.56 56.72,150.33 58.08,150.1 59.44,149.86 60.8,149.62 62.16,149.37 63.52,149.11 64.88,148.85 66.24,148.57 67.6,148.29 68.96,148.01 70.32,147.71 71.68,147.41 73.04,147.1 74.4,146.78 75.76,146.45 77.12,146.11 78.48,145.76 79.84,145.4 81.2,145.03 82.56,144.64 83.92,144.25 85.28,143.85 86.64,143.43 88,143 89.36,142.56 90.72,142.1 92.08,141.63 93.44,141.14 94.8,140.64 96.16,140.13 97.52,139.59 98.88,139.04 100.24,138.47 101.6,137.89 102.96,137.28 104.32,136.65 105.68,136.01 107.04,135.34 108.4,134.65 109.76,133.94 111.12,133.2 112.48,132.44 113.84,131.65 115.2,130.84 116.56,129.99 117.92,129.12 119.28,128.23 120.64,127.29 122,126.33 123.36,125.34 124.72,124.31 126.08,123.25 127.44,122.15 128.8,121.02 130.16,119.84 131.52,118.63 132.88,117.38 134.24,116.09 135.6,114.75 136.96,113.38 138.32,111.96 139.68,110.5 141.04,108.99 142.4,107.44 143.76,105.85 145.12,104.21 146.48,102.53 147.84,100.81 149.2,99.05 150.56,97.24 151.92,95.4 153.28,93.52 154.64,91.61 156,89.67 157.36,87.7 158.72,85.71 160.08,83.7 161.44,81.69 162.8,79.67 164.16,77.65 165.52,75.64 166.88,73.66 168.24,71.7 169.6,69.78 170.96,67.91 172.32,66.1 173.68,64.36 175.04,62.71 176.4,61.15 177.76,59.69 179.12,58.36 180.48,57.15 181.84,56.08 183.2,55.16 184.56,54.39 185.92,53.79 187.28,53.35 188.64,53.09 190,53 191.36,53.09 192.72,53.35 194.08,53.79 195.44,54.39 196.8,55.16 198.16,56.08 199.52,57.15 200.88,58.36 202.24,59.69 203.6,61.15 204.96,62.71 206.32,64.36 207.68,66.1 209.04,67.91 210.4,69.78 211.76,71.7 213.12,73.66 214.48,75.64 215.84,77.65 217.2,79.67 218.56,81.69 219.92,83.7 221.28,85.71 222.64,87.7 224,89.67 225.36,91.61 226.72,93.52 228.08,95.4 229.44,97.24 230.8,99.05 232.16,100.81 233.52,102.53 234.88,104.21 236.24,105.85 237.6,107.44 238.96,108.99 240.32,110.5 241.68,111.96 243.04,113.38 244.4,114.75 245.76,116.09 247.12,117.38 248.48,118.63 249.84,119.84 251.2,121.02 252.56,122.15 253.92,123.25 255.28,124.31 256.64,125.34 258,126.33 259.36,127.29 260.72,128.23 262.08,129.12 263.44,129.99 264.8,130.84 266.16,131.65 267.52,132.44 268.88,133.2 270.24,133.94 271.6,134.65 272.96,135.34 274.32,136.01 275.68,136.65 277.04,137.28 278.4,137.89 279.76,138.47 281.12,139.04 282.48,139.59 283.84,140.13 285.2,140.64 286.56,141.14 287.92,141.63 289.28,142.1 290.64,142.56 292,143 293.36,143.43 294.72,143.85 296.08,144.25 297.44,144.64 298.8,145.03 300.16,145.4 301.52,145.76 302.88,146.11 304.24,146.45 305.6,146.78 306.96,147.1 308.32,147.41 309.68,147.71 311.04,148.01 312.4,148.29 313.76,148.57 315.12,148.85 316.48,149.11 317.84,149.37 319.2,149.62 320.56,149.86 321.92,150.1 323.28,150.33 324.64,150.56 326,150.78 327.36,150.99 328.72,151.2 330.08,151.41 331.44,151.6 332.8,151.8 334.16,151.99 335.52,152.17 336.88,152.35 338.24,152.53 339.6,152.7 340.96,152.87 342.32,153.03 343.68,153.19 345.04,153.35 346.4,153.5 347.76,153.65 349.12,153.8 350.48,153.94 351.84,154.08 353.2,154.21" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="20" y1="53" x2="360" y2="53" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<line x1="20" y1="163" x2="360" y2="163" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/>
<circle cx="190" cy="53" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<text x="312.4" y="45.3" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1</text>
<text x="312.4" y="179.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = −1</text>
</svg>
:::

La droite du haut correspond au majorant M = 1, atteint : c'est le maximum. Celle du bas correspond au minorant m = −1, jamais atteint.

::: exemple Encadrer f(x) = 4/(x² + 2) − 1 sur ℝ

1. x² + 2 ≥ 2, donc 0 < 4/(x² + 2) ≤ 2 : l'inverse d'un nombre positif renverse l'ordre.
2. En retranchant 1 : −1 < f(x) ≤ 1, donc f est bornée.
3. f(0) = 1 : le maximum de f est 1, atteint en 0.
4. L'égalité f(x) = −1 exigerait 4/(x² + 2) = 0, impossible : −1 est un minorant, pas un minimum.

:::

::: piege
**Erreur : appeler minimum tout minorant.** −1, comme −10, est sous toute la courbe. Un **minimum** doit en plus être une valeur **atteinte** par f, en un réel de D.
:::

::: propriete
Un maximum de f sur D est un majorant atteint. Cas limite : une fonction bornée peut n'avoir ni maximum ni minimum, comme x ↦ x sur ]0 ; 1[.
:::

::: verifie À toi : bornée, et après ?
g(x) = 5 − |x − 2| sur ℝ est-elle majorée ? minorée ? A-t-elle un maximum ?

---

|x − 2| ≥ 0 donne g(x) ≤ 5, avec égalité en x = 2 : g est majorée et son maximum est 5. Elle n'est pas minorée, car |x − 2| dépasse tout nombre quand x grandit.
:::

::: retenir
Majorant : au-dessus de toutes les valeurs ; maximum : un majorant qui est lui-même une valeur.
:::

## 🪜 Fonctions affines par intervalles et partie entière

Une cuve contient 10 litres.
Elle se remplit pendant 3 h jusqu'à 70 litres, reste pleine 2 h, puis se vide régulièrement et se trouve à sec à l'instant t = 10 h. Comment écrire le volume d(t) à tout instant ?

::: definition
Une fonction **affine par intervalles** est définie sur une réunion d'intervalles et sa restriction à chacun d'eux est affine. La **partie entière** E(x) d'un réel x est le plus grand entier inférieur ou égal à x.
:::

::: figure Trois segments, trois expressions affines
<svg viewBox="0 0 220 210">
<title>Ligne brisée donnant le volume d'eau de la cuve : montée de 10 à 70 litres en 3 heures, palier jusqu'à 5 heures, descente jusqu'à 0 à 10 heures</title>
<line x1="20" y1="175.8" x2="200" y2="175.8" stroke="#0f172a" stroke-width="1.4"/>
<line x1="35" y1="194.8" x2="35" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="200,175.8 192,171.8 192,179.8" fill="#0f172a"/>
<polygon points="35,20 31,28 39,28" fill="#0f172a"/>
<line x1="80" y1="178.8" x2="80" y2="172.8" stroke="#0f172a" stroke-width="1.2"/>
<text x="80" y="190.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="110" y1="178.8" x2="110" y2="172.8" stroke="#0f172a" stroke-width="1.2"/>
<text x="110" y="190.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="185" y1="178.8" x2="185" y2="172.8" stroke="#0f172a" stroke-width="1.2"/>
<text x="185" y="190.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text>
<line x1="32" y1="156.8" x2="38" y2="156.8" stroke="#0f172a" stroke-width="1.2"/>
<text x="29" y="160.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text>
<line x1="32" y1="42.8" x2="38" y2="42.8" stroke="#0f172a" stroke-width="1.2"/>
<text x="29" y="46.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text>
<polyline points="35,156.8 80,42.8 110,42.8 185,175.8" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="35" cy="156.8" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<circle cx="80" cy="42.8" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<circle cx="110" cy="42.8" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<circle cx="185" cy="175.8" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<line x1="80" y1="175.8" x2="80" y2="42.8" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="110" y1="175.8" x2="110" y2="42.8" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="35" y1="42.8" x2="80" y2="42.8" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<text x="54.5" y="27.6" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d (litres)</text>
<text x="194" y="160.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (h)</text>
</svg>
:::

Chaque segment de la ligne brisée correspond à un intervalle de temps et à une expression affine.

::: exemple Le volume d(t)

1. Sur [0 ; 3] : la cuve gagne 60 L en 3 h, soit 20 L par heure, donc d(t) = 20t + 10.
2. Sur [3 ; 5] : le volume ne change pas, d(t) = 70.
3. Sur [5 ; 10] : elle perd 70 L en 5 h, soit 14 L par heure, donc d(t) = 70 − 14(t − 5) = 140 − 14t.
4. Contrôle aux raccords : 20 × 3 + 10 = 70 et 140 − 14 × 5 = 70.

:::

La partie entière est l'exemple d'une fonction en paliers.

::: figure La partie entière monte d'une marche à chaque entier
<svg viewBox="0 0 250 215">
<title>Courbe en escalier de la partie entière sur [−2 ; 3[ : sur chaque intervalle [n ; n + 1[, un palier de hauteur n, fermé à gauche et ouvert à droite</title>
<line x1="20" y1="110.2" x2="230.8" y2="110.2" stroke="#0f172a" stroke-width="1.4"/>
<line x1="108.4" y1="198.6" x2="108.4" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="230.8,110.2 222.8,106.2 222.8,114.2" fill="#0f172a"/>
<polygon points="108.4,15 104.4,23 112.4,23" fill="#0f172a"/>
<line x1="40.4" y1="113.2" x2="40.4" y2="107.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="40.4" y="125.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="74.4" y1="113.2" x2="74.4" y2="107.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="74.4" y="125.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="142.4" y1="113.2" x2="142.4" y2="107.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="142.4" y="125.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="176.4" y1="113.2" x2="176.4" y2="107.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="176.4" y="125.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="210.4" y1="113.2" x2="210.4" y2="107.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="210.4" y="125.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="105.4" y1="178.2" x2="111.4" y2="178.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="102.4" y="182.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="105.4" y1="42.2" x2="111.4" y2="42.2" stroke="#0f172a" stroke-width="1.2"/>
<text x="102.4" y="46.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="40.4" y1="178.2" x2="74.4" y2="178.2" stroke="#b45309" stroke-width="3"/>
<circle cx="40.4" cy="178.2" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="74.4" cy="178.2" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="74.4" y1="144.2" x2="108.4" y2="144.2" stroke="#b45309" stroke-width="3"/>
<circle cx="74.4" cy="144.2" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="108.4" cy="144.2" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="108.4" y1="110.2" x2="142.4" y2="110.2" stroke="#b45309" stroke-width="3"/>
<circle cx="108.4" cy="110.2" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="142.4" cy="110.2" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="142.4" y1="76.2" x2="176.4" y2="76.2" stroke="#b45309" stroke-width="3"/>
<circle cx="142.4" cy="76.2" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="176.4" cy="76.2" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="176.4" y1="42.2" x2="210.4" y2="42.2" stroke="#b45309" stroke-width="3"/>
<circle cx="176.4" cy="42.2" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="210.4" cy="42.2" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
</svg>
:::

::: exemple Lire E(x)

1. 2 ≤ 2,7 < 3, donc E(2,7) = 2.
2. −2 ≤ −1,4 < −1, donc E(−1,4) = −2 : le plus grand entier **inférieur** à −1,4 est −2.
3. Sur un entier, on garde l'entier : E(3) = 3.

:::

::: piege
**Erreur : effacer la virgule.** Écrire E(−1,4) = −1 marche « comme pour 2,7 », mais −1 est plus grand que −1,4. On cherche l'entier à **gauche** du nombre sur la droite graduée.
:::

::: propriete
Si x appartient à [n ; n + 1[, avec n entier, alors E(x) = n. La restriction de E à chaque [n ; n + 1[ est donc constante. Cas limite : la borne n + 1 appartient à la marche suivante.
:::

::: verifie À toi : un palier dilaté
Que vaut E(x/2) quand x appartient à [4 ; 6[ ?

---

Si 4 ≤ x < 6, alors 2 ≤ x/2 < 3 : x/2 est dans [2 ; 3[, donc E(x/2) = 2.
:::

::: retenir
Sur chaque intervalle, une expression ; pour E, n ≤ x < n + 1 donne E(x) = n.
:::

## 🌱 La fonction √f

Un rectangle a pour périmètre 12 et pour côtés x et 6 − x.
Le carré de même aire a pour côté √(x(6 − x)). Comment ce côté varie-t-il, sans calcul nouveau ?

::: propriete
Soit f une fonction **définie et positive** sur un intervalle I. Si f est croissante sur I, √f l'est aussi ; si f est décroissante sur I, √f l'est aussi ; si f est majorée sur I, √f est majorée sur I.
:::

::: figure La racine garde le sens de variation : même abscisse du sommet, hauteur 3 au lieu de 9
<svg viewBox="0 0 285 235">
<title>Courbes de f(x) = 6x − x² et de sa racine carrée sur [0 ; 6] : elles montent jusqu'à x = 3 puis descendent ; les sommets ont pour ordonnées 9 et 3</title>
<line x1="20" y1="195" x2="260" y2="195" stroke="#0f172a" stroke-width="1.4"/>
<line x1="50" y1="209.4" x2="50" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="260,195 252,191 252,199" fill="#0f172a"/>
<polygon points="50,15 46,23 54,23" fill="#0f172a"/>
<line x1="140" y1="198" x2="140" y2="192" stroke="#0f172a" stroke-width="1.2"/>
<text x="140" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="230" y1="198" x2="230" y2="192" stroke="#0f172a" stroke-width="1.2"/>
<text x="230" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="47" y1="141" x2="53" y2="141" stroke="#0f172a" stroke-width="1.2"/>
<text x="44" y="145" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="47" y1="33" x2="53" y2="33" stroke="#0f172a" stroke-width="1.2"/>
<text x="44" y="37" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text>
<polyline points="50,195 51.5,189.65 53,184.38 54.5,179.21 56,174.12 57.5,169.12 59,164.22 60.5,159.41 62,154.68 63.5,150.04 65,145.5 66.5,141.04 68,136.68 69.5,132.4 71,128.22 72.5,124.12 74,120.12 75.5,116.21 77,112.38 78.5,108.65 80,105 81.5,101.44 83,97.98 84.5,94.61 86,91.32 87.5,88.12 89,85.02 90.5,82 92,79.08 93.5,76.25 95,73.5 96.5,70.84 98,68.28 99.5,65.81 101,63.42 102.5,61.12 104,58.92 105.5,56.8 107,54.78 108.5,52.85 110,51 111.5,49.24 113,47.58 114.5,46.01 116,44.52 117.5,43.12 119,41.82 120.5,40.6 122,39.48 123.5,38.45 125,37.5 126.5,36.65 128,35.88 129.5,35.21 131,34.62 132.5,34.12 134,33.72 135.5,33.4 137,33.18 138.5,33.04 140,33 141.5,33.05 143,33.18 144.5,33.41 146,33.72 147.5,34.12 149,34.62 150.5,35.2 152,35.88 153.5,36.64 155,37.5 156.5,38.45 158,39.48 159.5,40.61 161,41.82 162.5,43.12 164,44.52 165.5,46.01 167,47.58 168.5,49.24 170,51 171.5,52.85 173,54.78 174.5,56.81 176,58.92 177.5,61.12 179,63.42 180.5,65.8 182,68.28 183.5,70.84 185,73.5 186.5,76.25 188,79.08 189.5,82 191,85.02 192.5,88.12 194,91.32 195.5,94.6 197,97.98 198.5,101.44 200,105 201.5,108.65 203,112.38 204.5,116.21 206,120.12 207.5,124.12 209,128.22 210.5,132.41 212,136.68 213.5,141.04 215,145.5 216.5,150.05 218,154.68 219.5,159.4 221,164.22 222.5,169.12 224,174.12 225.5,179.21 227,184.38 228.5,189.65 230,195" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="50,195 50.45,189.61 50.9,187.38 51.35,185.68 51.8,184.25 52.25,183 52.7,181.87 53.15,180.84 53.6,179.88 54.05,178.98 54.5,178.14 54.95,177.34 55.4,176.58 55.85,175.85 56.3,175.15 56.75,174.48 57.2,173.84 57.65,173.21 58.1,172.61 58.55,172.03 59,171.46 59.45,170.91 59.9,170.38 60.35,169.86 60.8,169.35 61.25,168.86 61.7,168.38 62.15,167.9 62.6,167.44 63.05,166.99 63.5,166.55 63.95,166.12 64.4,165.7 64.85,165.29 65.3,164.88 65.75,164.48 66.2,164.09 66.65,163.71 67.1,163.33 67.55,162.96 68,162.6 68.45,162.24 68.9,161.89 69.35,161.55 69.8,161.21 70.25,160.87 70.7,160.55 71.15,160.22 71.6,159.9 72.05,159.59 72.5,159.28 72.95,158.98 73.4,158.68 73.85,158.38 74.3,158.09 74.75,157.81 75.2,157.53 75.65,157.25 76.1,156.97 76.55,156.7 77,156.44 77.45,156.17 77.9,155.91 78.35,155.66 78.8,155.41 79.25,155.16 79.7,154.91 80.15,154.67 80.6,154.43 81.05,154.2 81.5,153.96 81.95,153.73 82.4,153.51 82.85,153.28 83.3,153.06 83.75,152.85 84.2,152.63 84.65,152.42 85.1,152.21 85.55,152 86,151.8 86.45,151.6 86.9,151.4 87.35,151.2 87.8,151.01 88.25,150.82 88.7,150.63 89.15,150.45 89.6,150.26 90.05,150.08 90.5,149.9 90.95,149.72 91.4,149.55 91.85,149.38 92.3,149.21 92.75,149.04 93.2,148.88 93.65,148.71 94.1,148.55 94.55,148.39 95,148.23 95.45,148.08 95.9,147.93 96.35,147.78 96.8,147.63 97.25,147.48 97.7,147.34 98.15,147.19 98.6,147.05 99.05,146.91 99.5,146.78 99.95,146.64 100.4,146.51 100.85,146.38 101.3,146.25 101.75,146.12 102.2,145.99 102.65,145.87 103.1,145.75 103.55,145.63 104,145.51 104.45,145.39 104.9,145.28 105.35,145.16 105.8,145.05 106.25,144.94 106.7,144.83 107.15,144.73 107.6,144.62 108.05,144.52 108.5,144.42 108.95,144.32 109.4,144.22 109.85,144.12 110.3,144.03 110.75,143.93 111.2,143.84 111.65,143.75 112.1,143.66 112.55,143.57 113,143.49 113.45,143.4 113.9,143.32 114.35,143.24 114.8,143.16 115.25,143.08 115.7,143.01 116.15,142.93 116.6,142.86 117.05,142.79 117.5,142.71 117.95,142.65 118.4,142.58 118.85,142.51 119.3,142.45 119.75,142.38 120.2,142.32 120.65,142.26 121.1,142.2 121.55,142.15 122,142.09 122.45,142.04 122.9,141.98 123.35,141.93 123.8,141.88 124.25,141.83 124.7,141.79 125.15,141.74 125.6,141.7 126.05,141.65 126.5,141.61 126.95,141.57 127.4,141.53 127.85,141.49 128.3,141.46 128.75,141.42 129.2,141.39 129.65,141.36 130.1,141.33 130.55,141.3 131,141.27 131.45,141.24 131.9,141.22 132.35,141.2 132.8,141.17 133.25,141.15 133.7,141.13 134.15,141.11 134.6,141.1 135.05,141.08 135.5,141.07 135.95,141.05 136.4,141.04 136.85,141.03 137.3,141.02 137.75,141.02 138.2,141.01 138.65,141.01 139.1,141 139.55,141 140,141 140.45,141 140.9,141 141.35,141.01 141.8,141.01 142.25,141.02 142.7,141.02 143.15,141.03 143.6,141.04 144.05,141.05 144.5,141.07 144.95,141.08 145.4,141.1 145.85,141.11 146.3,141.13 146.75,141.15 147.2,141.17 147.65,141.2 148.1,141.22 148.55,141.24 149,141.27 149.45,141.3 149.9,141.33 150.35,141.36 150.8,141.39 151.25,141.42 151.7,141.46 152.15,141.49 152.6,141.53 153.05,141.57 153.5,141.61 153.95,141.65 154.4,141.7 154.85,141.74 155.3,141.79 155.75,141.83 156.2,141.88 156.65,141.93 157.1,141.98 157.55,142.04 158,142.09 158.45,142.15 158.9,142.2 159.35,142.26 159.8,142.32 160.25,142.38 160.7,142.45 161.15,142.51 161.6,142.58 162.05,142.65 162.5,142.71 162.95,142.79 163.4,142.86 163.85,142.93 164.3,143.01 164.75,143.08 165.2,143.16 165.65,143.24 166.1,143.32 166.55,143.4 167,143.49 167.45,143.57 167.9,143.66 168.35,143.75 168.8,143.84 169.25,143.93 169.7,144.03 170.15,144.12 170.6,144.22 171.05,144.32 171.5,144.42 171.95,144.52 172.4,144.62 172.85,144.73 173.3,144.83 173.75,144.94 174.2,145.05 174.65,145.16 175.1,145.28 175.55,145.39 176,145.51 176.45,145.63 176.9,145.75 177.35,145.87 177.8,145.99 178.25,146.12 178.7,146.25 179.15,146.38 179.6,146.51 180.05,146.64 180.5,146.78 180.95,146.91 181.4,147.05 181.85,147.19 182.3,147.34 182.75,147.48 183.2,147.63 183.65,147.78 184.1,147.93 184.55,148.08 185,148.23 185.45,148.39 185.9,148.55 186.35,148.71 186.8,148.88 187.25,149.04 187.7,149.21 188.15,149.38 188.6,149.55 189.05,149.72 189.5,149.9 189.95,150.08 190.4,150.26 190.85,150.45 191.3,150.63 191.75,150.82 192.2,151.01 192.65,151.2 193.1,151.4 193.55,151.6 194,151.8 194.45,152 194.9,152.21 195.35,152.42 195.8,152.63 196.25,152.85 196.7,153.06 197.15,153.28 197.6,153.51 198.05,153.73 198.5,153.96 198.95,154.2 199.4,154.43 199.85,154.67 200.3,154.91 200.75,155.16 201.2,155.41 201.65,155.66 202.1,155.91 202.55,156.17 203,156.44 203.45,156.7 203.9,156.97 204.35,157.25 204.8,157.53 205.25,157.81 205.7,158.09 206.15,158.38 206.6,158.68 207.05,158.98 207.5,159.28 207.95,159.59 208.4,159.9 208.85,160.22 209.3,160.55 209.75,160.87 210.2,161.21 210.65,161.55 211.1,161.89 211.55,162.24 212,162.6 212.45,162.96 212.9,163.33 213.35,163.71 213.8,164.09 214.25,164.48 214.7,164.88 215.15,165.29 215.6,165.7 216.05,166.12 216.5,166.55 216.95,166.99 217.4,167.44 217.85,167.9 218.3,168.38 218.75,168.86 219.2,169.35 219.65,169.86 220.1,170.38 220.55,170.91 221,171.46 221.45,172.03 221.9,172.61 222.35,173.21 222.8,173.84 223.25,174.48 223.7,175.15 224.15,175.85 224.6,176.58 225.05,177.34 225.5,178.14 225.95,178.98 226.4,179.88 226.85,180.84 227.3,181.87 227.75,183 228.2,184.25 228.65,185.68 229.1,187.38 229.55,189.61 230,195" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="50" y1="33" x2="140" y2="33" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="50" y1="141" x2="140" y2="141" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="140" y1="195" x2="140" y2="33" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<text x="197" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<text x="107" y="171.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_√f</text>
</svg>
:::

La courbe bleue est celle de f, la verte celle de √f : elles montent et descendent sur les mêmes intervalles.

::: exemple Étudier h(x) = √(6x − x²)

1. f(x) = 6x − x² = x(6 − x) est positive ou nulle exactement sur [0 ; 6] : c'est l'ensemble de définition de h.
2. f(x) = 9 − (x − 3)² : f est croissante sur [0 ; 3], décroissante sur [3 ; 6].
3. Par le théorème, h a les mêmes variations.
4. f ≤ 9, donc h ≤ √9 = 3, avec égalité en 3 : le côté est maximal quand le rectangle est lui-même un carré de côté 3.

:::

::: piege
**Erreur : garder le majorant de f pour √f, ou oublier sa racine.** De f(x) ≤ 9 on tire h(x) ≤ √9 = 3. Annoncer 9 n'est pas faux comme majorant, mais ce n'est pas le maximum : il n'est pas atteint.
:::

Cas limite : si 0 < f(x) < 1, alors √f(x) > f(x) ; un majorant de f plus petit que 1 n'est donc pas toujours un majorant de √f.

Courbes translatées : celle de √(x + 2) − 3 est celle de √x translatée de −2i⃗ − 3j⃗. De même, x² + 4x + 1 = (x + 2)² − 3 translate la courbe de x² de −2i⃗ − 3j⃗, et (2x + 3)/(x + 1) = 2 + 1/(x + 1) translate celle de 1/x de −i⃗ + 2j⃗. Dans chaque cas, x + b décale la courbe de −b i⃗, et + c la décale de c j⃗.

::: verifie À toi : variations de x ↦ √(10 − 5x)
Donne l'ensemble de définition et le sens de variation.

---

On a 10 − 5x ≥ 0 si et seulement si x ≤ 2. Sur ]−∞ ; 2], f(x) = 10 − 5x est positive et décroissante, donc √f est décroissante.
:::

::: retenir
√f vit là où f ≥ 0 et, sur un intervalle, varie comme f.
:::

## ➕ Opérations sur les fonctions

On additionne f(x) = x/2 et g(x) = √x.
La somme monte-t-elle forcément, et que se passe-t-il avec un produit ou un quotient ?

::: definition
Pour f et g définies sur D : (f + g)(x) = f(x) + g(x), (fg)(x) = f(x)g(x), (λf)(x) = λf(x). Si g(x) ≠ 0 sur D, on définit aussi 1/g et f/g.
:::

::: figure La somme de deux fonctions croissantes est croissante
<svg viewBox="0 0 300 250">
<title>Courbes de f(x) = x/2, de g(x) = √x et de leur somme f + g sur l'intervalle allant de 0 à 4,6 : les trois montent</title>
<line x1="25" y1="205" x2="277" y2="205" stroke="#0f172a" stroke-width="1.4"/>
<line x1="52" y1="227.8" x2="52" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="277,205 269,201 269,209" fill="#0f172a"/>
<polygon points="52,15 48,23 56,23" fill="#0f172a"/>
<line x1="97" y1="208" x2="97" y2="202" stroke="#0f172a" stroke-width="1.2"/>
<text x="97" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="232" y1="208" x2="232" y2="202" stroke="#0f172a" stroke-width="1.2"/>
<text x="232" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="49" y1="167" x2="55" y2="167" stroke="#0f172a" stroke-width="1.2"/>
<text x="46" y="171" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="49" y1="129" x2="55" y2="129" stroke="#0f172a" stroke-width="1.2"/>
<text x="46" y="133" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="49" y1="53" x2="55" y2="53" stroke="#0f172a" stroke-width="1.2"/>
<text x="46" y="57" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<polyline points="52,205 53.72,204.27 55.45,203.54 57.17,202.81 58.9,202.09 60.62,201.36 62.35,200.63 64.07,199.9 65.8,199.17 67.53,198.44 69.25,197.72 70.97,196.99 72.7,196.26 74.42,195.53 76.15,194.8 77.88,194.08 79.6,193.35 81.32,192.62 83.05,191.89 84.77,191.16 86.5,190.43 88.22,189.71 89.95,188.98 91.67,188.25 93.4,187.52 95.12,186.79 96.85,186.06 98.57,185.34 100.3,184.61 102.02,183.88 103.75,183.15 105.47,182.42 107.2,181.69 108.92,180.96 110.65,180.24 112.37,179.51 114.1,178.78 115.82,178.05 117.55,177.32 119.27,176.6 121,175.87 122.72,175.14 124.45,174.41 126.17,173.68 127.9,172.95 129.62,172.22 131.35,171.5 133.07,170.77 134.8,170.04 136.52,169.31 138.25,168.58 139.97,167.85 141.7,167.13 143.43,166.4 145.15,165.67 146.88,164.94 148.6,164.21 150.32,163.48 152.05,162.76 153.77,162.03 155.5,161.3 157.22,160.57 158.95,159.84 160.67,159.12 162.4,158.39 164.12,157.66 165.85,156.93 167.58,156.2 169.3,155.47 171.03,154.75 172.75,154.02 174.47,153.29 176.2,152.56 177.92,151.83 179.65,151.1 181.38,150.38 183.1,149.65 184.83,148.92 186.55,148.19 188.28,147.46 190,146.73 191.72,146 193.45,145.28 195.17,144.55 196.9,143.82 198.62,143.09 200.35,142.36 202.07,141.63 203.8,140.91 205.53,140.18 207.25,139.45 208.97,138.72 210.7,137.99 212.42,137.27 214.15,136.54 215.87,135.81 217.6,135.08 219.32,134.35 221.05,133.62 222.77,132.89 224.5,132.17 226.22,131.44 227.95,130.71 229.67,129.98 231.4,129.25 233.12,128.53 234.85,127.8 236.57,127.07 238.3,126.34 240.02,125.61 241.75,124.88 243.47,124.16 245.2,123.43 246.92,122.7 248.65,121.97 250.37,121.24 252.1,120.51 253.82,119.79 255.55,119.06 257.27,118.33 259,117.6" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="52,205 52.69,200.29 53.38,198.35 54.07,196.85 54.76,195.59 55.45,194.48 56.14,193.47 56.83,192.55 57.52,191.69 58.21,190.88 58.9,190.12 59.59,189.39 60.28,188.7 60.97,188.03 61.66,187.39 62.35,186.78 63.04,186.18 63.73,185.6 64.42,185.04 65.11,184.49 65.8,183.96 66.49,183.44 67.18,182.93 67.87,182.43 68.56,181.95 69.25,181.47 69.94,181.01 70.63,180.55 71.32,180.1 72.01,179.66 72.7,179.23 73.39,178.8 74.08,178.38 74.77,177.97 75.46,177.56 76.15,177.16 76.84,176.77 77.53,176.38 78.22,175.99 78.91,175.61 79.6,175.24 80.29,174.87 80.98,174.51 81.67,174.14 82.36,173.79 83.05,173.43 83.74,173.09 84.43,172.74 85.12,172.4 85.81,172.06 86.5,171.73 87.19,171.4 87.88,171.07 88.57,170.74 89.26,170.42 89.95,170.1 90.64,169.79 91.33,169.47 92.02,169.16 92.71,168.86 93.4,168.55 94.09,168.25 94.78,167.95 95.47,167.65 96.16,167.36 96.85,167.06 97.54,166.77 98.23,166.48 98.92,166.2 99.61,165.91 100.3,165.63 100.99,165.35 101.68,165.07 102.37,164.8 103.06,164.52 103.75,164.25 104.44,163.98 105.13,163.71 105.82,163.44 106.51,163.18 107.2,162.91 107.89,162.65 108.58,162.39 109.27,162.13 109.96,161.87 110.65,161.62 111.34,161.36 112.03,161.11 112.72,160.86 113.41,160.61 114.1,160.36 114.79,160.11 115.48,159.87 116.17,159.62 116.86,159.38 117.55,159.14 118.24,158.9 118.93,158.66 119.62,158.42 120.31,158.18 121,157.95 121.69,157.71 122.38,157.48 123.07,157.24 123.76,157.01 124.45,156.78 125.14,156.55 125.83,156.33 126.52,156.1 127.21,155.87 127.9,155.65 128.59,155.42 129.28,155.2 129.97,154.98 130.66,154.76 131.35,154.54 132.04,154.32 132.73,154.1 133.42,153.89 134.11,153.67 134.8,153.45 135.49,153.24 136.18,153.03 136.87,152.81 137.56,152.6 138.25,152.39 138.94,152.18 139.63,151.97 140.32,151.76 141.01,151.56 141.7,151.35 142.39,151.14 143.08,150.94 143.77,150.73 144.46,150.53 145.15,150.33 145.84,150.13 146.53,149.92 147.22,149.72 147.91,149.52 148.6,149.32 149.29,149.13 149.98,148.93 150.67,148.73 151.36,148.53 152.05,148.34 152.74,148.14 153.43,147.95 154.12,147.76 154.81,147.56 155.5,147.37 156.19,147.18 156.88,146.99 157.57,146.8 158.26,146.61 158.95,146.42 159.64,146.23 160.33,146.04 161.02,145.85 161.71,145.67 162.4,145.48 163.09,145.29 163.78,145.11 164.47,144.92 165.16,144.74 165.85,144.56 166.54,144.37 167.23,144.19 167.92,144.01 168.61,143.83 169.3,143.65 169.99,143.47 170.68,143.29 171.37,143.11 172.06,142.93 172.75,142.75 173.44,142.58 174.13,142.4 174.82,142.22 175.51,142.05 176.2,141.87 176.89,141.69 177.58,141.52 178.27,141.35 178.96,141.17 179.65,141 180.34,140.83 181.03,140.65 181.72,140.48 182.41,140.31 183.1,140.14 183.79,139.97 184.48,139.8 185.17,139.63 185.86,139.46 186.55,139.29 187.24,139.12 187.93,138.96 188.62,138.79 189.31,138.62 190,138.45 190.69,138.29 191.38,138.12 192.07,137.96 192.76,137.79 193.45,137.63 194.14,137.46 194.83,137.3 195.52,137.14 196.21,136.97 196.9,136.81 197.59,136.65 198.28,136.49 198.97,136.33 199.66,136.17 200.35,136 201.04,135.84 201.73,135.68 202.42,135.52 203.11,135.37 203.8,135.21 204.49,135.05 205.18,134.89 205.87,134.73 206.56,134.58 207.25,134.42 207.94,134.26 208.63,134.11 209.32,133.95 210.01,133.79 210.7,133.64 211.39,133.48 212.08,133.33 212.77,133.17 213.46,133.02 214.15,132.87 214.84,132.71 215.53,132.56 216.22,132.41 216.91,132.26 217.6,132.1 218.29,131.95 218.98,131.8 219.67,131.65 220.36,131.5 221.05,131.35 221.74,131.2 222.43,131.05 223.12,130.9 223.81,130.75 224.5,130.6 225.19,130.45 225.88,130.3 226.57,130.16 227.26,130.01 227.95,129.86 228.64,129.71 229.33,129.57 230.02,129.42 230.71,129.27 231.4,129.13 232.09,128.98 232.78,128.84 233.47,128.69 234.16,128.55 234.85,128.4 235.54,128.26 236.23,128.11 236.92,127.97 237.61,127.82 238.3,127.68 238.99,127.54 239.68,127.4 240.37,127.25 241.06,127.11 241.75,126.97 242.44,126.83 243.13,126.69 243.82,126.54 244.51,126.4 245.2,126.26 245.89,126.12 246.58,125.98 247.27,125.84 247.96,125.7 248.65,125.56 249.34,125.42 250.03,125.28 250.72,125.15 251.41,125.01 252.1,124.87 252.79,124.73 253.48,124.59 254.17,124.46 254.86,124.32 255.55,124.18 256.24,124.04 256.93,123.91 257.62,123.77 258.31,123.64 259,123.5" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="52,205 52.69,200 53.38,197.76 54.07,195.98 54.76,194.42 55.45,193.02 56.14,191.73 56.83,190.51 57.52,189.36 58.21,188.26 58.9,187.21 59.59,186.19 60.28,185.2 60.97,184.25 61.66,183.32 62.35,182.41 63.04,181.52 63.73,180.65 64.42,179.79 65.11,178.95 65.8,178.13 66.49,177.32 67.18,176.52 67.87,175.73 68.56,174.96 69.25,174.19 69.94,173.43 70.63,172.68 71.32,171.94 72.01,171.21 72.7,170.49 73.39,169.77 74.08,169.06 74.77,168.36 75.46,167.66 76.15,166.97 76.84,166.28 77.53,165.6 78.22,164.92 78.91,164.25 79.6,163.59 80.29,162.93 80.98,162.27 81.67,161.62 82.36,160.97 83.05,160.32 83.74,159.68 84.43,159.05 85.12,158.42 85.81,157.79 86.5,157.16 87.19,156.54 87.88,155.92 88.57,155.3 89.26,154.69 89.95,154.08 90.64,153.47 91.33,152.87 92.02,152.27 92.71,151.67 93.4,151.07 94.09,150.48 94.78,149.89 95.47,149.3 96.16,148.71 96.85,148.13 97.54,147.54 98.23,146.96 98.92,146.39 99.61,145.81 100.3,145.24 100.99,144.67 101.68,144.1 102.37,143.53 103.06,142.96 103.75,142.4 104.44,141.84 105.13,141.28 105.82,140.72 106.51,140.16 107.2,139.61 107.89,139.05 108.58,138.5 109.27,137.95 109.96,137.4 110.65,136.85 111.34,136.31 112.03,135.76 112.72,135.22 113.41,134.68 114.1,134.14 114.79,133.6 115.48,133.06 116.17,132.53 116.86,131.99 117.55,131.46 118.24,130.93 118.93,130.4 119.62,129.87 120.31,129.34 121,128.81 121.69,128.29 122.38,127.76 123.07,127.24 123.76,126.71 124.45,126.19 125.14,125.67 125.83,125.15 126.52,124.64 127.21,124.12 127.9,123.6 128.59,123.09 129.28,122.57 129.97,122.06 130.66,121.55 131.35,121.04 132.04,120.53 132.73,120.02 133.42,119.51 134.11,119 134.8,118.49 135.49,117.99 136.18,117.48 136.87,116.98 137.56,116.48 138.25,115.97 138.94,115.47 139.63,114.97 140.32,114.47 141.01,113.97 141.7,113.48 142.39,112.98 143.08,112.48 143.77,111.99 144.46,111.49 145.15,111 145.84,110.5 146.53,110.01 147.22,109.52 147.91,109.03 148.6,108.54 149.29,108.05 149.98,107.56 150.67,107.07 151.36,106.58 152.05,106.1 152.74,105.61 153.43,105.12 154.12,104.64 154.81,104.15 155.5,103.67 156.19,103.19 156.88,102.7 157.57,102.22 158.26,101.74 158.95,101.26 159.64,100.78 160.33,100.3 161.02,99.82 161.71,99.34 162.4,98.87 163.09,98.39 163.78,97.91 164.47,97.44 165.16,96.96 165.85,96.49 166.54,96.01 167.23,95.54 167.92,95.07 168.61,94.59 169.3,94.12 169.99,93.65 170.68,93.18 171.37,92.71 172.06,92.24 172.75,91.77 173.44,91.3 174.13,90.83 174.82,90.36 175.51,89.9 176.2,89.43 176.89,88.96 177.58,88.5 178.27,88.03 178.96,87.57 179.65,87.1 180.34,86.64 181.03,86.17 181.72,85.71 182.41,85.25 183.1,84.79 183.79,84.32 184.48,83.86 185.17,83.4 185.86,82.94 186.55,82.48 187.24,82.02 187.93,81.56 188.62,81.1 189.31,80.65 190,80.19 190.69,79.73 191.38,79.27 192.07,78.82 192.76,78.36 193.45,77.9 194.14,77.45 194.83,76.99 195.52,76.54 196.21,76.09 196.9,75.63 197.59,75.18 198.28,74.72 198.97,74.27 199.66,73.82 200.35,73.37 201.04,72.92 201.73,72.46 202.42,72.01 203.11,71.56 203.8,71.11 204.49,70.66 205.18,70.21 205.87,69.77 206.56,69.32 207.25,68.87 207.94,68.42 208.63,67.97 209.32,67.53 210.01,67.08 210.7,66.63 211.39,66.19 212.08,65.74 212.77,65.29 213.46,64.85 214.15,64.4 214.84,63.96 215.53,63.51 216.22,63.07 216.91,62.63 217.6,62.18 218.29,61.74 218.98,61.3 219.67,60.86 220.36,60.41 221.05,59.97 221.74,59.53 222.43,59.09 223.12,58.65 223.81,58.21 224.5,57.77 225.19,57.33 225.88,56.89 226.57,56.45 227.26,56.01 227.95,55.57 228.64,55.13 229.33,54.69 230.02,54.26 230.71,53.82 231.4,53.38 232.09,52.94 232.78,52.51 233.47,52.07 234.16,51.63 234.85,51.2 235.54,50.76 236.23,50.33 236.92,49.89 237.61,49.46 238.3,49.02 238.99,48.59 239.68,48.15 240.37,47.72 241.06,47.29 241.75,46.85 242.44,46.42 243.13,45.99 243.82,45.55 244.51,45.12 245.2,44.69 245.89,44.26 246.58,43.83 247.27,43.39 247.96,42.96 248.65,42.53 249.34,42.1 250.03,41.67 250.72,41.24 251.41,40.81 252.1,40.38 252.79,39.95 253.48,39.52 254.17,39.09 254.86,38.67 255.55,38.24 256.24,37.81 256.93,37.38 257.62,36.95 258.31,36.53 259,36.1" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="232" y1="205" x2="232" y2="53" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="52" y1="53" x2="232" y2="53" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
<text x="263.5" y="30.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f + g</text>
<text x="263.5" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text>
<text x="263.5" y="140.4" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text>
</svg>
:::

À chaque abscisse, l'ordonnée verte est la somme des ordonnées bleue et orange : en x = 4, 2 + 2 = 4.

::: exemple Variations de f + g sur [0 ; +∞[

1. a ≤ b entraîne a/2 ≤ b/2 : f est croissante.
2. a ≤ b entraîne √a ≤ √b : g est croissante.
3. On ajoute membre à membre deux inégalités de même sens : f(a) + g(a) ≤ f(b) + g(b). La somme est croissante.

:::

::: piege
**Erreur : étendre la règle au produit.** x ↦ x est croissante sur ℝ, mais son produit par elle-même, x ↦ x², ne l'est pas. On ne multiplie pas des inégalités dont les membres peuvent être négatifs : la règle vaut pour la somme.
:::

::: propriete
Sur un même intervalle, la somme de deux fonctions croissantes est croissante, celle de deux fonctions décroissantes est décroissante. Cas limite : une croissante plus une décroissante, on ne conclut rien par cette règle.
:::

::: verifie À toi : un quotient
f(x) = x + 2 et g(x) = x² − 9. Où f/g est-elle définie, et que vaut (f/g)(1) ?

---

Il faut g(x) ≠ 0, donc x ≠ 3 et x ≠ −3 : f/g est définie sur ℝ\{3 ; −3}. Puis (f/g)(1) = 3/(−8) = −3/8.
:::

::: retenir
Sommes et produits se calculent point par point ; un quotient exclut les zéros du dénominateur ; la somme de deux fonctions de même sens garde ce sens, le produit pas toujours.
:::

> 🏆 Tu sais désormais fabriquer une fonction et prévoir sa courbe. Au chapitre suivant, on demandera à cette courbe de se tracer sans lever le crayon.
