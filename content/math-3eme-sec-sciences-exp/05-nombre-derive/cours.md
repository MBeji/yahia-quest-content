# 🎯 Nombre dérivé — la pente en un point

> 💡 «La vitesse moyenne raconte un trajet ; la vitesse à un instant demande une limite.»

Tu sais calculer le coefficient directeur d'une droite et la limite d'un quotient en 0/0. Ce chapitre réunit les deux pour mesurer la pente d'une courbe en un seul point. Huit notions, dans l'ordre du manuel.

## 🚀 Nombre dérivé en un réel

Une bille roule sur un plan incliné : après t secondes elle a parcouru d(t) = t² mètres.
Entre 1 s et 3 s, sa vitesse moyenne est 4 m/s. Mais à quelle vitesse va-t-elle à l'instant précis t = 1 ?

::: definition
Soit f définie sur un intervalle ouvert I et a un réel de I. f est **dérivable en a** s'il existe un réel ℓ tel que (f(a + h) − f(a))/h tend vers ℓ quand h tend vers 0, ou encore (f(x) − f(a))/(x − a) tend vers ℓ quand x tend vers a.
Ce réel ℓ est le **nombre dérivé** de f en a, noté **f′(a)**.
:::

::: figure Les droites (AB) puis (AC) pivotent autour de A et se rapprochent de la tangente de pente 2
<svg viewBox="0 0 340 240">
<title>Courbe de d(t) = t² avec le point A(1 ; 1), les droites (AB) vers B(3 ; 9) et (AC) vers C(2 ; 4), et la tangente en A de pente 2</title>
<line x1="8" y1="189.28" x2="336" y2="189.28" stroke="#0f172a" stroke-width="1.4"/>
<line x1="45.2" y1="236" x2="45.2" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,189.28 328,185.28 328,193.28" fill="#0f172a"/>
<polygon points="45.2,4 41.2,12 49.2,12" fill="#0f172a"/>
<line x1="123.2" y1="186.28" x2="123.2" y2="192.28" stroke="#0f172a" stroke-width="1.2"/>
<text x="123.2" y="205.28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="201.2" y1="186.28" x2="201.2" y2="192.28" stroke="#0f172a" stroke-width="1.2"/>
<text x="201.2" y="205.28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="279.2" y1="186.28" x2="279.2" y2="192.28" stroke="#0f172a" stroke-width="1.2"/>
<text x="279.2" y="205.28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="42.2" y1="172.58" x2="48.2" y2="172.58" stroke="#0f172a" stroke-width="1.2"/>
<text x="39.2" y="176.58" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="42.2" y1="122.5" x2="48.2" y2="122.5" stroke="#0f172a" stroke-width="1.2"/>
<text x="39.2" y="126.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="42.2" y1="39.04" x2="48.2" y2="39.04" stroke="#0f172a" stroke-width="1.2"/>
<text x="39.2" y="43.04" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text>
<polyline points="45.2,189.28 47.28,189.26 49.36,189.23 51.44,189.17 53.52,189.09 55.6,188.98 57.68,188.85 59.76,188.69 61.84,188.52 63.92,188.31 66,188.09 68.08,187.84 70.16,187.57 72.24,187.27 74.32,186.95 76.4,186.6 78.48,186.24 80.56,185.85 82.64,185.43 84.72,184.99 86.8,184.53 88.88,184.04 90.96,183.53 93.04,183 95.12,182.44 97.2,181.86 99.28,181.25 101.36,180.62 103.44,179.97 105.52,179.29 107.6,178.59 109.68,177.87 111.76,177.12 113.84,176.35 115.92,175.55 118,174.73 120.08,173.89 122.16,173.02 124.24,172.13 126.32,171.22 128.4,170.28 130.48,169.32 132.56,168.34 134.64,167.33 136.72,166.29 138.8,165.24 140.88,164.16 142.96,163.05 145.04,161.93 147.12,160.77 149.2,159.6 151.28,158.4 153.36,157.18 155.44,155.93 157.52,154.66 159.6,153.37 161.68,152.05 163.76,150.71 165.84,149.34 167.92,147.95 170,146.54 172.08,145.11 174.16,143.65 176.24,142.16 178.32,140.65 180.4,139.12 182.48,137.57 184.56,135.99 186.64,134.39 188.72,132.76 190.8,131.11 192.88,129.44 194.96,127.74 197.04,126.02 199.12,124.27 201.2,122.5 203.28,120.71 205.36,118.9 207.44,117.06 209.52,115.19 211.6,113.3 213.68,111.39 215.76,109.46 217.84,107.5 219.92,105.52 222,103.51 224.08,101.48 226.16,99.43 228.24,97.35 230.32,95.25 232.4,93.12 234.48,90.98 236.56,88.8 238.64,86.61 240.72,84.39 242.8,82.14 244.88,79.88 246.96,77.59 249.04,75.27 251.12,72.93 253.2,70.57 255.28,68.18 257.36,65.77 259.44,63.34 261.52,60.88 263.6,58.4 265.68,55.9 267.76,53.37 269.84,50.82 271.92,48.24 274,45.64 276.08,43.02 278.16,40.37 280.24,37.7 282.32,35.01 284.4,32.29 286.48,29.55 288.56,26.78 290.64,23.99 292.72,21.18 294.8,18.34" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="60.8" y1="226" x2="298.7" y2="22.35" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="6 3"/>
<line x1="68.6" y1="207.64" x2="310.4" y2="52.39" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="3 3"/>
<line x1="45.2" y1="205.97" x2="318.2" y2="89.12" stroke="#b45309" stroke-width="2.2"/>
<circle cx="123.2" cy="172.58" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="201.2" cy="122.5" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="279.2" cy="39.04" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<text x="114.2" y="166.58" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="191.2" y="118.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<text x="268.2" y="39.04" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="314.2" y="106.12" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente 2</text>
</svg>
:::

La pente de (AB) est 4, celle de (AC) est 3 : en rapprochant le second point de A, on s'approche de 2.

::: exemple La vitesse de la bille à t = 1

1. Entre 1 et 1 + h (h ≠ 0), la vitesse moyenne est (d(1 + h) − d(1))/h : distance divisée par durée.
2. d(1 + h) = (1 + h)² = 1 + 2h + h², donc le quotient vaut (2h + h²)/h = 2 + h : on simplifie par h, qui n'est pas nul.
3. Quand h tend vers 0, 2 + h tend vers 2 : d′(1) = 2. La **vitesse instantanée** à t = 1 est 2 m/s.

:::

::: exemple Sans habillage : f(x) = x² + 3x en −2

1. f(−2) = −2 et f(−2 + h) = (4 − 4h + h²) + (−6 + 3h) = −2 − h + h².
2. Le quotient vaut (−h + h²)/h = h − 1.
3. Il tend vers −1 quand h tend vers 0 : f′(−2) = −1.

:::

::: piege
**Erreur : écrire (a + h)² = a² + h².** L'écriture tente parce qu'elle « distribue » le carré. Avec f(x) = x² + 3x en −2, on obtient alors (3h + h²)/h = h + 3 et f′(−2) = 3 au lieu de −1. Le double produit 2ah compte dans la pente : il ne disparaît pas après division par h.
:::

::: propriete
Méthode : calculer f(a + h) − f(a), diviser par h, simplifier, puis faire tendre h vers 0. Remplacer h par 0 avant de simplifier donne 0/0, qui ne permet pas de conclure.
:::

::: verifie À toi : en 3
Soit f(x) = x² − 5. Calculer f′(3).

---

f(3 + h) − f(3) = 6h + h², et le quotient 6 + h tend vers 6 : f′(3) = 6.
:::

::: retenir
f′(a) est la limite de (f(a + h) − f(a))/h quand h tend vers 0, lorsque cette limite est un réel.
:::

## 📐 Tangente à une courbe

La pente limite trouvée plus haut appartient à une droite.
Laquelle, et comment l'écrire ?

::: propriete
Dans un repère, si f est dérivable en a, sa courbe admet au point A(a ; f(a)) une **tangente** de coefficient directeur f′(a), d'équation :

y = f′(a)(x − a) + f(a)

Le vecteur u⃗ de coordonnées (1 ; f′(a)) est un **vecteur directeur** de cette tangente.
:::

::: figure La tangente T en A(2 ; 0) suit le vecteur u : une unité vers la droite, deux vers le haut
<svg viewBox="0 0 340 240">
<title>Courbe de f(x) = x² − 2x, tangente au point A(2 ; 0) d'équation y = 2x − 4, et vecteur u de coordonnées (1 ; 2) tracé à partir de A</title>
<line x1="8" y1="157.1" x2="336" y2="157.1" stroke="#0f172a" stroke-width="1.4"/>
<line x1="71.78" y1="236" x2="71.78" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,157.1 328,153.1 328,161.1" fill="#0f172a"/>
<polygon points="71.78,4 67.78,12 75.78,12" fill="#0f172a"/>
<line x1="129.56" y1="154.1" x2="129.56" y2="160.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="129.56" y="173.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="187.33" y1="154.1" x2="187.33" y2="160.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="194.33" y="173.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="245.11" y1="154.1" x2="245.11" y2="160.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="245.11" y="173.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="302.89" y1="154.1" x2="302.89" y2="160.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="302.89" y="173.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="68.78" y1="210.1" x2="74.78" y2="210.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="65.78" y="214.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="68.78" y1="104.1" x2="74.78" y2="104.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="65.78" y="108.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="68.78" y1="51.1" x2="74.78" y2="51.1" stroke="#0f172a" stroke-width="1.2"/>
<text x="65.78" y="55.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<polyline points="14,77.6 16.14,81.49 18.29,85.32 20.43,89.06 22.57,92.74 24.71,96.34 26.86,99.87 29,103.33 31.14,106.71 33.28,110.03 35.43,113.26 37.57,116.43 39.71,119.52 41.85,122.54 44,125.49 46.14,128.36 48.28,131.16 50.42,133.89 52.57,136.55 54.71,139.13 56.85,141.64 58.99,144.08 61.14,146.44 63.28,148.73 65.42,150.95 67.56,153.09 69.71,155.17 71.85,157.17 73.99,159.09 76.14,160.95 78.28,162.73 80.42,164.43 82.56,166.07 84.71,167.63 86.85,169.12 88.99,170.54 91.13,171.88 93.28,173.15 95.42,174.35 97.56,175.47 99.7,176.53 101.85,177.5 103.99,178.41 106.13,179.24 108.27,180 110.42,180.69 112.56,181.31 114.7,181.85 116.84,182.32 118.99,182.71 121.13,183.04 123.27,183.29 125.41,183.46 127.56,183.57 129.7,183.6 131.84,183.56 133.99,183.44 136.13,183.26 138.27,183 140.41,182.66 142.56,182.26 144.7,181.78 146.84,181.23 148.98,180.6 151.13,179.91 153.27,179.14 155.41,178.29 157.55,177.38 159.7,176.39 161.84,175.33 163.98,174.19 166.12,172.98 168.27,171.7 170.41,170.35 172.55,168.92 174.69,167.43 176.84,165.85 178.98,164.21 181.12,162.49 183.26,160.7 185.41,158.84 187.55,156.9 189.69,154.89 191.84,152.81 193.98,150.65 196.12,148.43 198.26,146.13 200.41,143.75 202.55,141.31 204.69,138.79 206.83,136.19 208.98,133.53 211.12,130.79 213.26,127.98 215.4,125.1 217.55,122.14 219.69,119.11 221.83,116.01 223.97,112.83 226.12,109.58 228.26,106.26 230.4,102.87 232.54,99.4 234.69,95.86 236.83,92.25 238.97,88.56 241.11,84.8 243.26,80.97 245.4,77.07 247.54,73.09 249.69,69.04 251.83,64.92 253.97,60.72 256.11,56.45 258.26,52.11 260.4,47.7 262.54,43.21 264.68,38.65 266.83,34.02 268.97,29.31 271.11,24.53" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="118" y1="220.7" x2="320.22" y2="35.2" stroke="#b45309" stroke-width="1.8"/>
<line x1="187.33" y1="157.1" x2="245.11" y2="104.1" stroke="#1d4ed8" stroke-width="3"/>
<polygon points="245.11,104.1 241.52,113.5 235.44,106.87" fill="#1d4ed8"/>
<line x1="187.33" y1="157.1" x2="245.11" y2="157.1" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="3 3"/>
<line x1="245.11" y1="157.1" x2="245.11" y2="104.1" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="3 3"/>
<circle cx="187.33" cy="157.1" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<text x="180.33" y="149.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="255.11" y="108.1" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<text x="32" y="77.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<text x="308.22" y="35.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text>
</svg>
:::

::: exemple La tangente à f(x) = x² − 2x en 2

1. f(2) = 0 : le point de contact est A(2 ; 0).
2. (f(2 + h) − f(2))/h = (2h + h²)/h = 2 + h, donc f′(2) = 2.
3. T : y = 2(x − 2) + 0, soit y = 2x − 4, de vecteur directeur u⃗(1 ; 2).

:::

::: piege
**Erreur : écrire y = f′(a)x + f(a).** La forme ressemble à y = mx + p. Ici elle donne y = 2x, une droite qui passe par O(0 ; 0) et non par A(2 ; 0). f(a) est l'ordonnée au point d'abscisse a, pas en 0 : il faut (x − a).
:::

Sur une courbe déjà tracée avec sa tangente, f′(a) se lit : on prend deux points **de la tangente** et on divise l'écart des ordonnées par l'écart des abscisses. Si f′(a) = 0, la tangente est parallèle à l'axe des abscisses.

::: figure La tangente en A coupe l'axe en P, tout près du point où la courbe le coupe
<svg viewBox="0 0 340 240">
<title>Courbe de f(x) = x² − 5 et sa tangente au point A(2 ; −1), qui coupe l'axe des abscisses au point P d'abscisse 2,25, près de la racine de 5</title>
<line x1="8" y1="108.22" x2="336" y2="108.22" stroke="#0f172a" stroke-width="1.4"/>
<line x1="54" y1="236" x2="54" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,108.22 328,104.22 328,112.22" fill="#0f172a"/>
<polygon points="54,4 50,12 58,12" fill="#0f172a"/>
<line x1="134" y1="105.22" x2="134" y2="111.22" stroke="#0f172a" stroke-width="1.2"/>
<text x="134" y="124.22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="214" y1="105.22" x2="214" y2="111.22" stroke="#0f172a" stroke-width="1.2"/>
<text x="214" y="101.22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="51" y1="206.37" x2="57" y2="206.37" stroke="#0f172a" stroke-width="1.2"/>
<text x="48" y="210.37" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−5</text>
<line x1="51" y1="127.85" x2="57" y2="127.85" stroke="#0f172a" stroke-width="1.2"/>
<text x="48" y="131.85" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<polyline points="54,206.37 56.07,206.36 58.13,206.32 60.2,206.25 62.27,206.16 64.33,206.04 66.4,205.9 68.47,205.73 70.53,205.53 72.6,205.31 74.67,205.06 76.73,204.79 78.8,204.48 80.87,204.16 82.93,203.8 85,203.42 87.07,203.02 89.13,202.58 91.2,202.13 93.27,201.64 95.33,201.13 97.4,200.59 99.47,200.03 101.53,199.44 103.6,198.82 105.67,198.18 107.73,197.51 109.8,196.82 111.87,196.1 113.93,195.35 116,194.58 118.07,193.78 120.13,192.96 122.2,192.1 124.27,191.23 126.33,190.32 128.4,189.39 130.47,188.44 132.53,187.45 134.6,186.45 136.67,185.41 138.73,184.35 140.8,183.26 142.87,182.15 144.93,181.01 147,179.84 149.07,178.65 151.13,177.43 153.2,176.19 155.27,174.92 157.33,173.62 159.4,172.3 161.47,170.95 163.53,169.57 165.6,168.17 167.67,166.74 169.73,165.29 171.8,163.81 173.87,162.3 175.93,160.77 178,159.21 180.07,157.63 182.13,156.01 184.2,154.38 186.27,152.71 188.33,151.02 190.4,149.31 192.47,147.56 194.53,145.8 196.6,144 198.67,142.18 200.73,140.33 202.8,138.46 204.87,136.56 206.93,134.63 209,132.68 211.07,130.7 213.13,128.7 215.2,126.67 217.27,124.61 219.33,122.53 221.4,120.42 223.47,118.29 225.53,116.12 227.6,113.94 229.67,111.72 231.73,109.48 233.8,107.22 235.87,104.92 237.93,102.6 240,100.26 242.07,97.89 244.13,95.49 246.2,93.07 248.27,90.62 250.33,88.14 252.4,85.64 254.47,83.11 256.53,80.56 258.6,77.98 260.67,75.37 262.73,72.74 264.8,70.08 266.87,67.39 268.93,64.68 271,61.94 273.07,59.18 275.13,56.39 277.2,53.57 279.27,50.73 281.33,47.86 283.4,44.96 285.47,42.04 287.53,39.1 289.6,36.12 291.67,33.12 293.73,30.1 295.8,27.04 297.87,23.97 299.93,20.86 302,17.73" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="134" y1="206.37" x2="302" y2="41.48" stroke="#b45309" stroke-width="1.8"/>
<line x1="214" y1="108.22" x2="214" y2="127.85" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<circle cx="214" cy="127.85" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="234" cy="108.22" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="224" y="137.85" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="232" y="100.22" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<text x="280" y="27.73" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
</svg>
:::

::: exemple Approcher √5 par la méthode de Newton

1. √5 est la solution positive de f(x) = x² − 5 = 0. On part de a = 2 : f(2) = −1 et (f(2 + h) − f(2))/h = 4 + h, donc f′(2) = 4.
2. La tangente est y = 4(x − 2) − 1 = 4x − 9.
3. Elle coupe l'axe des abscisses en x = 9/4 = 2,25, valeur approchée de √5 (√5 ≃ 2,236).
4. On peut recommencer avec la tangente au point d'abscisse 2,25 pour affiner.

:::

::: verifie À toi : la tangente en 3
Pour la fonction f(x) = x² − 2x, écrire la tangente au point d'abscisse 3.

---

f(3) = 3 et (f(3 + h) − f(3))/h = 4 + h, donc f′(3) = 4. La tangente est y = 4(x − 3) + 3 = 4x − 9.
:::

::: retenir
Tangente en a : y = f′(a)(x − a) + f(a), de vecteur directeur (1 ; f′(a)).
:::

## 🔍 Continuité et approximation affine

Sans calculatrice,
combien vaut à peu près l'aire d'un carré de côté 5,002 ?

::: propriete
Soit f définie sur un intervalle ouvert I et a un réel de I. Si f est dérivable en a, alors f est continue en a.
:::

La réciproque est fausse : une courbe peut être continue en un point sans y être dérivable (voir la section Nombres dérivés à droite et à gauche).

::: definition
Si f est dérivable en a, le réel f(a) + f′(a)h est une **approximation affine** de f(a + h), et on écrit f(a + h) ≃ f(a) + f′(a)h pour h voisin de 0.
:::

::: figure À l'abscisse 1,5 la tangente donne N, d'ordonnée 2, proche de M, d'ordonnée 2,25 ; l'écart se réduit près de A
<svg viewBox="0 0 340 240">
<title>Courbe de x ↦ x², tangente au point A(1 ; 1) d'équation y = 2x − 1 ; à l'abscisse 1,5 la courbe est au point M d'ordonnée 2,25 et la tangente au point N d'ordonnée 2</title>
<line x1="8" y1="181.63" x2="336" y2="181.63" stroke="#0f172a" stroke-width="1.4"/>
<line x1="58.57" y1="236" x2="58.57" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,181.63 328,177.63 328,185.63" fill="#0f172a"/>
<polygon points="58.57,4 54.57,12 62.57,12" fill="#0f172a"/>
<line x1="185.92" y1="178.63" x2="185.92" y2="184.63" stroke="#0f172a" stroke-width="1.2"/>
<text x="185.92" y="197.63" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="249.59" y1="178.63" x2="249.59" y2="184.63" stroke="#0f172a" stroke-width="1.2"/>
<text x="249.59" y="197.63" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text>
<line x1="55.57" y1="132.33" x2="61.57" y2="132.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="52.57" y="136.33" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="55.57" y1="83.02" x2="61.57" y2="83.02" stroke="#0f172a" stroke-width="1.2"/>
<text x="52.57" y="93.02" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="55.57" y1="70.7" x2="61.57" y2="70.7" stroke="#0f172a" stroke-width="1.2"/>
<text x="52.57" y="70.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,25</text>
<polyline points="58.57,181.63 60.48,181.62 62.39,181.58 64.3,181.53 66.21,181.45 68.12,181.35 70.03,181.23 71.94,181.08 73.85,180.92 75.76,180.73 77.67,180.52 79.58,180.29 81.49,180.03 83.4,179.75 85.31,179.45 87.22,179.13 89.13,178.79 91.04,178.42 92.96,178.03 94.87,177.62 96.78,177.19 98.69,176.74 100.6,176.26 102.51,175.76 104.42,175.24 106.33,174.69 108.24,174.13 110.15,173.54 112.06,172.93 113.97,172.3 115.88,171.64 117.79,170.97 119.7,170.27 121.61,169.55 123.52,168.8 125.43,168.04 127.34,167.25 129.25,166.44 131.16,165.61 133.07,164.76 134.98,163.88 136.89,162.98 138.8,162.06 140.71,161.12 142.62,160.15 144.53,159.16 146.44,158.16 148.35,157.12 150.26,156.07 152.17,154.99 154.08,153.9 155.99,152.77 157.9,151.63 159.81,150.47 161.72,149.28 163.63,148.07 165.54,146.84 167.45,145.59 169.36,144.31 171.27,143.01 173.18,141.69 175.09,140.35 177,138.99 178.91,137.6 180.82,136.19 182.73,134.76 184.64,133.31 186.56,131.83 188.47,130.33 190.38,128.81 192.29,127.27 194.2,125.71 196.11,124.12 198.02,122.51 199.93,120.88 201.84,119.23 203.75,117.55 205.66,115.86 207.57,114.14 209.48,112.4 211.39,110.63 213.3,108.85 215.21,107.04 217.12,105.21 219.03,103.36 220.94,101.48 222.85,99.58 224.76,97.66 226.67,95.72 228.58,93.76 230.49,91.77 232.4,89.77 234.31,87.74 236.22,85.68 238.13,83.61 240.04,81.51 241.95,79.39 243.86,77.25 245.77,75.09 247.68,72.91 249.59,70.7 251.5,68.47 253.41,66.22 255.32,63.94 257.23,61.65 259.14,59.33 261.05,56.99 262.96,54.62 264.87,52.24 266.78,49.83 268.69,47.4 270.6,44.95 272.51,42.48 274.42,39.98 276.33,37.46 278.24,34.92 280.16,32.36 282.07,29.78 283.98,27.17 285.89,24.54 287.8,21.89" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="77.67" y1="216.14" x2="319.63" y2="28.79" stroke="#b45309" stroke-width="1.8"/>
<line x1="249.59" y1="181.63" x2="249.59" y2="70.7" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<line x1="58.57" y1="70.7" x2="249.59" y2="70.7" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<line x1="58.57" y1="83.02" x2="249.59" y2="83.02" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<circle cx="185.92" cy="132.33" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="249.59" cy="70.7" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="249.59" cy="83.02" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="177.92" y="126.33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="245.59" y="62.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="259.59" y="92.02" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text>
</svg>
:::

La hauteur lue sur la tangente, f(1) + f′(1) × 0,5 = 2, remplace la hauteur de la courbe.

::: exemple L'aire du carré

1. Ici f(x) = x², a = 5 et h = 0,002, car 5,002 = a + h.
2. (f(5 + h) − f(5))/h = 10 + h : f′(5) = 10, et f(5) = 25.
3. f(5,002) ≃ 25 + 10 × 0,002 = 25,02. La valeur exacte est 25,020004.

:::

::: exemple Un écart négatif

1. 4,99 = 5 + h avec h = −0,01.
2. 4,99² ≃ 25 + 10 × (−0,01) = 24,9. La valeur exacte est 24,9001.

:::

::: piege
**Erreur : se tromper de h.** Écrire 4,99² ≃ 25 + 10 × 4,99 remplace h par x ; prendre h = + 0,01 donne 25,1, au-dessus de 25 alors que 4,99 est plus petit que 5. h est l'écart x − a, avec son signe.
:::

::: verifie À toi : avec des données
f(2) = 3 et f′(2) = −5. Donner une valeur approchée de f(2,01).

---

h = 0,01, donc f(2,01) ≃ 3 + (−5) × 0,01 = 2,95.
:::

::: retenir
Dérivable en a entraîne continue en a, et f(a + h) ≃ f(a) + f′(a)h pour h voisin de 0.
:::

## 📚 Fonctions usuelles

Faudra-t-il refaire un quotient à chaque fois ?
Non : le calcul général se fait une fois.

::: propriete
| fonction | nombre dérivé en a | condition |
|---|---|---|
| x ↦ β (constante) | 0 | a réel |
| x ↦ αx + β | α | a réel |
| x ↦ (x − α)² + β | 2(a − α) | a réel |
| x ↦ 1/(αx + β) | −α/(αa + β)² | αa + β ≠ 0 |
| x ↦ √(x + α) | 1/(2√(a + α)) | a > −α |
| x ↦ (αx + β)/(λx + γ) | (αγ − λβ)/(λa + γ)² | λa + γ ≠ 0 |
:::

Voici d'où vient une ligne : pour f(x) = (x − α)² + β, la différence f(a + h) − f(a) vaut 2(a − α)h + h², donc le quotient 2(a − α) + h tend vers 2(a − α).

::: exemple Appliquer le tableau

1. f(x) = 1/(2x + 1) en 1 : α = 2 et αa + β = 3, donc f′(1) = −2/9.
2. g(x) = (3x + 1)/(x + 2) en 1 : α = 3, β = 1, λ = 1, γ = 2, donc g′(1) = (6 − 1)/3² = 5/9.

:::

::: exemple Reconnaître un nombre dérivé

1. On cherche la limite en 4 de (√x − 2)/(x − 4), qui est en 0/0.
2. Avec f(x) = √x, on a f(4) = 2 : le quotient est (f(x) − f(4))/(x − 4).
3. Sa limite est donc f′(4) = 1/(2√4) = 1/4.

:::

::: piege
**Erreur : écrire que le nombre dérivé de 1/(3 − x) en 1 vaut −1/(3 − 1)².** Le 1 du numérateur fait oublier α, le coefficient de x. Ici α = −1, donc le nombre dérivé vaut −(−1)/2² = 1/4, et non −1/4.
:::

::: verifie À toi : une racine
Calculer le nombre dérivé en 2 de x ↦ √(x + 7).

---

α = 7 et a + α = 9 > 0 : le nombre dérivé vaut 1/(2√9) = 1/6.
:::

::: retenir
Pour une fonction usuelle, comparer avec la forme du tableau pour lire α, β, λ, γ, puis appliquer la formule. Dans 1/(αx + β), α passe au numérateur, avec un signe −.
:::

## 🧮 Opérations et racine carrée

On connaît f(x) = x² + 2 et g(x) = 3x − 2 en 1 : f(1) = 3, f′(1) = 2, g(1) = 1, g′(1) = 3.
Que vaut le nombre dérivé de leur produit ?

::: propriete
Soit f et g définies sur un intervalle ouvert I contenant a, dérivables en a, et α, β deux réels.

- (αf + βg)′(a) = αf′(a) + βg′(a)
- (fg)′(a) = f′(a)g(a) + g′(a)f(a)
- pour k entier, k > 1 : (fᵏ)′(a) = k f′(a) f(a)ᵏ⁻¹
- si f(a) ≠ 0 : (1/f)′(a) = −f′(a)/f(a)²
- si f(a) ≠ 0 : (g/f)′(a) = (g′(a)f(a) − g(a)f′(a))/f(a)²
- (admis) si f est positive sur I et f(a) > 0 : (√f)′(a) = f′(a)/(2√f(a))

Un polynôme b₀ + b₁x + … + bₙxⁿ a pour nombre dérivé en a : b₁ + 2b₂a + … + nbₙaⁿ⁻¹.
:::

::: exemple Les opérations sur f et g

1. Produit : (fg)′(1) = 2 × 1 + 3 × 3 = 11.
2. Puissance : (f³)′(1) = 3 × 2 × 3² = 54.
3. Quotient g/f : (3 × 3 − 1 × 2)/3² = 7/9.
4. Racine : f est positive et f(1) = 3 > 0, donc (√f)′(1) = 2/(2√3) = 1/√3.

:::

::: piege
**Erreur : (fg)′ = f′g′ ou (f³)′ = 3f².** La somme se dérive terme à terme, et l'on croit que le reste suit. Ici f′(1)g′(1) = 6, pas 11 ; et 3f(1)² = 27, pas 54 : il manque le facteur f′(1).
:::

Deux droites non verticales sont parallèles quand elles ont le même coefficient directeur ; dans un repère orthonormé, elles sont perpendiculaires quand le produit des coefficients vaut −1.

::: exemple Une tangente parallèle à y = 9x

1. Soit p(x) = x³ − 3x : p′(a) = 3a² − 3.
2. La tangente en a est parallèle à y = 9x quand 3a² − 3 = 9.
3. a² = 4, donc a = −2 ou a = 2.

:::

::: verifie À toi : un produit
u(2) = 5, u′(2) = 1, v(2) = 2 et v′(2) = −3. Calculer (uv)′(2).

---

u′(2)v(2) + v′(2)u(2) = 1 × 2 + (−3) × 5 = −13.
:::

::: retenir
Somme : terme à terme. Produit : f′g + g′f. Puissance et racine : garder le facteur f′(a).
:::

## ↔️ Nombres dérivés à droite et à gauche

Une courbe est faite de la parabole y = x² jusqu'à x = 1, puis de la droite y = 2 − x.
Elle ne saute pas en 1. A-t-elle pour autant une tangente à cet endroit ?

::: definition
f est définie sur un intervalle [a ; b[ (à droite) ou ]b ; a] (à gauche).
Le **nombre dérivé à droite** f′_d(a) est la limite finie de (f(a + h) − f(a))/h quand h tend vers 0⁺ ; le **nombre dérivé à gauche** f′_g(a), la limite finie quand h tend vers 0⁻.
Pour f′_d(a), la courbe admet en A(a ; f(a)) la **demi-tangente** y = f′_d(a)(x − a) + f(a), x ≥ a, de vecteur directeur (1 ; f′_d(a)). Pour f′_g(a) : même équation avec f′_g(a) et x ≤ a, de vecteur directeur (−1 ; −f′_g(a)).
:::

::: figure Deux demi-tangentes partent de A avec des pentes différentes : la courbe fait une pointe
<svg viewBox="0 0 340 240">
<title>Courbe de f, égale à x² pour x ≤ 1 et à 2 − x pour x > 1, avec en A(1 ; 1) la demi-tangente à gauche de pente 2 ; à droite la courbe est sa propre demi-tangente de pente −1</title>
<line x1="8" y1="155.33" x2="336" y2="155.33" stroke="#0f172a" stroke-width="1.4"/>
<line x1="108.96" y1="236" x2="108.96" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,155.33 328,151.33 328,159.33" fill="#0f172a"/>
<polygon points="108.96,4 104.96,12 112.96,12" fill="#0f172a"/>
<line x1="41.13" y1="152.33" x2="41.13" y2="158.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="41.13" y="171.33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="176.78" y1="152.33" x2="176.78" y2="158.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="176.78" y="171.33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="105.96" y1="100.97" x2="111.96" y2="100.97" stroke="#0f172a" stroke-width="1.2"/>
<text x="102.96" y="104.97" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="105.96" y1="46.62" x2="111.96" y2="46.62" stroke="#0f172a" stroke-width="1.2"/>
<text x="102.96" y="50.62" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<polyline points="17.39,56.26 18.72,59.12 20.05,61.93 21.38,64.7 22.7,67.43 24.03,70.11 25.36,72.76 26.69,75.36 28.02,77.92 29.35,80.44 30.67,82.92 32,85.36 33.33,87.75 34.66,90.11 35.99,92.42 37.32,94.69 38.64,96.91 39.97,99.1 41.3,101.25 42.63,103.35 43.96,105.41 45.28,107.43 46.61,109.41 47.94,111.34 49.27,113.24 50.6,115.09 51.93,116.9 53.25,118.67 54.58,120.4 55.91,122.08 57.24,123.73 58.57,125.33 59.9,126.89 61.22,128.41 62.55,129.89 63.88,131.32 65.21,132.72 66.54,134.07 67.87,135.38 69.19,136.65 70.52,137.88 71.85,139.06 73.18,140.21 74.51,141.31 75.83,142.37 77.16,143.39 78.49,144.37 79.82,145.3 81.15,146.2 82.48,147.05 83.8,147.86 85.13,148.63 86.46,149.35 87.79,150.04 89.12,150.68 90.45,151.28 91.77,151.84 93.1,152.36 94.43,152.84 95.76,153.28 97.09,153.67 98.42,154.02 99.74,154.33 101.07,154.6 102.4,154.83 103.73,155.01 105.06,155.15 106.38,155.26 107.71,155.32 109.04,155.33 110.37,155.31 111.7,155.24 113.03,155.14 114.35,154.99 115.68,154.8 117.01,154.57 118.34,154.29 119.67,153.98 121,153.62 122.32,153.22 123.65,152.78 124.98,152.3 126.31,151.78 127.64,151.21 128.97,150.6 130.29,149.95 131.62,149.26 132.95,148.53 134.28,147.76 135.61,146.94 136.93,146.08 138.26,145.18 139.59,144.24 140.92,143.26 142.25,142.24 143.58,141.17 144.9,140.06 146.23,138.91 147.56,137.72 148.89,136.49 150.22,135.22 151.55,133.9 152.87,132.54 154.2,131.14 155.53,129.7 156.86,128.22 158.19,126.7 159.52,125.13 160.84,123.52 162.17,121.87 163.5,120.18 164.83,118.45 166.16,116.67 167.48,114.86 168.81,113 170.14,111.1 171.47,109.16 172.8,107.17 174.13,105.15 175.45,103.08 176.78,100.97" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="176.78,100.97 177.97,101.93 179.16,102.88 180.34,103.83 181.53,104.78 182.72,105.73 183.9,106.68 185.09,107.63 186.28,108.58 187.47,109.54 188.65,110.49 189.84,111.44 191.03,112.39 192.21,113.34 193.4,114.29 194.59,115.24 195.77,116.19 196.96,117.15 198.15,118.1 199.33,119.05 200.52,120 201.71,120.95 202.9,121.9 204.08,122.85 205.27,123.81 206.46,124.76 207.64,125.71 208.83,126.66 210.02,127.61 211.2,128.56 212.39,129.51 213.58,130.46 214.77,131.42 215.95,132.37 217.14,133.32 218.33,134.27 219.51,135.22 220.7,136.17 221.89,137.12 223.07,138.07 224.26,139.03 225.45,139.98 226.63,140.93 227.82,141.88 229.01,142.83 230.2,143.78 231.38,144.73 232.57,145.68 233.76,146.64 234.94,147.59 236.13,148.54 237.32,149.49 238.5,150.44 239.69,151.39 240.88,152.34 242.07,153.29 243.25,154.25 244.44,155.2 245.63,156.15 246.81,157.1 248,158.05 249.19,159 250.37,159.95 251.56,160.91 252.75,161.86 253.93,162.81 255.12,163.76 256.31,164.71 257.5,165.66 258.68,166.61 259.87,167.56 261.06,168.52 262.24,169.47 263.43,170.42 264.62,171.37 265.8,172.32 266.99,173.27 268.18,174.22 269.37,175.17 270.55,176.13 271.74,177.08 272.93,178.03 274.11,178.98 275.3,179.93 276.49,180.88 277.67,181.83 278.86,182.78 280.05,183.74 281.23,184.69 282.42,185.64 283.61,186.59 284.8,187.54 285.98,188.49 287.17,189.44 288.36,190.39 289.54,191.35 290.73,192.3 291.92,193.25 293.1,194.2 294.29,195.15 295.48,196.1 296.67,197.05 297.85,198.01 299.04,198.96 300.23,199.91 301.41,200.86 302.6,201.81 303.79,202.76 304.97,203.71 306.16,204.66 307.35,205.62 308.53,206.57 309.72,207.52 310.91,208.47 312.1,209.42 313.28,210.37 314.47,211.32 315.66,212.27 316.84,213.23 318.03,214.18 319.22,215.13" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="176.78" y1="100.97" x2="125.91" y2="182.51" stroke="#b45309" stroke-width="2.2"/>
<polygon points="125.91,182.51 126.86,172.5 134.49,177.26" fill="#b45309"/>
<line x1="176.78" y1="100.97" x2="251.39" y2="160.77" stroke="#7c3aed" stroke-width="3"/>
<polygon points="251.39,160.77 241.55,158.65 247.18,151.63" fill="#7c3aed"/>
<circle cx="176.78" cy="100.97" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<text x="178.78" y="90.97" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="133.91" y="190.51" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente 2</text>
<text x="251.39" y="188.77" text-anchor="middle" font-size="12" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente −1</text>
</svg>
:::

::: propriete
Soit f définie sur un intervalle ouvert I et a dans I. f est dérivable en a si, et seulement si, elle est dérivable à droite et à gauche en a **et** f′_g(a) = f′_d(a). Dans ce cas, f′(a) = f′_g(a) = f′_d(a).
:::

::: exemple La courbe en x = 1

1. f(1) = 1² = 1, et 2 − x vaut aussi 1 en 1.
2. À gauche (h < 0) : ((1 + h)² − 1)/h = 2 + h tend vers 2 : f′_g(1) = 2.
3. À droite (h > 0) : (2 − (1 + h) − 1)/h = −1 : f′_d(1) = −1.
4. 2 ≠ −1 : f n'est pas dérivable en 1.

:::

::: piege
**Erreur : « la courbe est continue, donc dérivable ».** Le tracé ne saute pas, et l'on s'arrête là. Or l'implication va de dérivable vers continue, pas l'inverse : ici f est continue en 1 et non dérivable en 1. De même x ↦ |x| en 0, avec f′_g(0) = −1 et f′_d(0) = 1.
:::

::: verifie À toi : une valeur absolue
Pour g(x) = |x − 4|, donner g′_g(4) et g′_d(4).

---

g(4) = 0. Pour h < 0 le quotient |h|/h vaut −1, pour h > 0 il vaut 1 : g′_g(4) = −1 et g′_d(4) = 1.
:::

::: retenir
Dérivable en a : deux nombres dérivés, à gauche et à droite, qui existent et sont égaux.
:::

## 🗺️ Dérivabilité sur un intervalle

La courbe de f(x) = |x + 1| + |x − 1| a deux pointes.
Sur quels intervalles peut-on dire que f est dérivable ?

::: definition
a et b désignent des réels ou, du côté ouvert, l'infini.

- f est **dérivable sur ]a ; b[** si elle est dérivable en tout réel de ]a ; b[.
- **Sur [a ; b[** : sur ]a ; b[, et à droite en a.
- **Sur ]a ; b]** : sur ]a ; b[, et à gauche en b.
- **Sur [a ; b]** : sur ]a ; b[, à droite en a et à gauche en b.
:::

::: figure Trois morceaux droits : pentes −2, 0 et 2, avec deux pointes aux abscisses −1 et 1
<svg viewBox="0 0 340 240">
<title>Courbe de f(x) = |x + 1| + |x − 1| : segment descendant avant −1, palier à la hauteur 2 entre −1 et 1, segment montant après 1</title>
<line x1="8" y1="199.5" x2="336" y2="199.5" stroke="#0f172a" stroke-width="1.4"/>
<line x1="170" y1="236" x2="170" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,199.5 328,195.5 328,203.5" fill="#0f172a"/>
<polygon points="170,4 166,12 174,12" fill="#0f172a"/>
<line x1="66" y1="196.5" x2="66" y2="202.5" stroke="#0f172a" stroke-width="1.2"/>
<text x="66" y="215.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="118" y1="196.5" x2="118" y2="202.5" stroke="#0f172a" stroke-width="1.2"/>
<text x="118" y="215.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="222" y1="196.5" x2="222" y2="202.5" stroke="#0f172a" stroke-width="1.2"/>
<text x="222" y="215.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="274" y1="196.5" x2="274" y2="202.5" stroke="#0f172a" stroke-width="1.2"/>
<text x="274" y="215.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="167" y1="133.25" x2="173" y2="133.25" stroke="#0f172a" stroke-width="1.2"/>
<text x="164" y="127.25" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="167" y1="67" x2="173" y2="67" stroke="#0f172a" stroke-width="1.2"/>
<text x="164" y="71" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<polyline points="29.6,20.62 32.2,23.94 34.8,27.25 37.4,30.56 40,33.88 42.6,37.19 45.2,40.5 47.8,43.81 50.4,47.12 53,50.44 55.6,53.75 58.2,57.06 60.8,60.38 63.4,63.69 66,67 68.6,70.31 71.2,73.62 73.8,76.94 76.4,80.25 79,83.56 81.6,86.87 84.2,90.19 86.8,93.5 89.4,96.81 92,100.12 94.6,103.44 97.2,106.75 99.8,110.06 102.4,113.38 105,116.69 107.6,120 110.2,123.31 112.8,126.62 115.4,129.94 118,133.25 120.6,133.25 123.2,133.25 125.8,133.25 128.4,133.25 131,133.25 133.6,133.25 136.2,133.25 138.8,133.25 141.4,133.25 144,133.25 146.6,133.25 149.2,133.25 151.8,133.25 154.4,133.25 157,133.25 159.6,133.25 162.2,133.25 164.8,133.25 167.4,133.25 170,133.25 172.6,133.25 175.2,133.25 177.8,133.25 180.4,133.25 183,133.25 185.6,133.25 188.2,133.25 190.8,133.25 193.4,133.25 196,133.25 198.6,133.25 201.2,133.25 203.8,133.25 206.4,133.25 209,133.25 211.6,133.25 214.2,133.25 216.8,133.25 219.4,133.25 222,133.25 224.6,129.94 227.2,126.62 229.8,123.31 232.4,120 235,116.69 237.6,113.38 240.2,110.06 242.8,106.75 245.4,103.44 248,100.12 250.6,96.81 253.2,93.5 255.8,90.19 258.4,86.87 261,83.56 263.6,80.25 266.2,76.94 268.8,73.62 271.4,70.31 274,67 276.6,63.69 279.2,60.37 281.8,57.06 284.4,53.75 287,50.44 289.6,47.12 292.2,43.81 294.8,40.5 297.4,37.19 300,33.88 302.6,30.56 305.2,27.25 307.8,23.94 310.4,20.62" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="118" cy="133.25" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="222" cy="133.25" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<line x1="118" y1="199.5" x2="118" y2="133.25" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<line x1="222" y1="199.5" x2="222" y2="133.25" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="3 3"/>
<text x="58.4" y="47.12" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente −2</text>
<text x="281.6" y="47.12" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente 2</text>
<text x="196" y="124.25" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente 0</text>
</svg>
:::

::: exemple Lire la dérivabilité de f

1. Sur ]−1 ; 1[, f(x) = 2 : f est dérivable en chaque point, de nombre dérivé 0.
2. En −1, à droite, le quotient vaut 0 ; en 1, à gauche, il vaut 0. Donc f est dérivable sur [−1 ; 1].
3. En −1 pourtant, f′_g(−1) = −2 ≠ 0 : f n'est pas dérivable **en** −1.

:::

::: exemple f(x) = x√x sur [0 ; +∞[

1. Sur ]0 ; +∞[, c'est le produit de deux fonctions dérivables : f y est dérivable.
2. En 0, le quotient h√h/h = √h tend vers 0 : f est dérivable à droite en 0.
3. Donc f est dérivable sur [0 ; +∞[.

:::

::: piege
**Erreur : exiger les deux côtés à une borne fermée.** En lisant « f n'est pas dérivable en 1 », on rejette « dérivable sur [−1 ; 1] ». Or, à la borne 1, seul le côté intérieur (la gauche) est demandé.
:::

::: propriete
Les polynômes sont dérivables sur ℝ. Les quotients de polynômes le sont sur tout intervalle où le dénominateur ne s'annule pas. Si f est dérivable sur un intervalle ouvert et y est strictement positive, √f y est dérivable. Quand f(a) = 0, ce résultat ne dit rien : il faut revenir au quotient.
:::

::: verifie À toi : une racine
Sur quel intervalle ouvert peut-on affirmer que x ↦ √(6 − 2x) est dérivable ?

---

6 − 2x est un polynôme dérivable, strictement positif pour x < 3 : sur ]−∞ ; 3[. En 3, il faut étudier le quotient à part.
:::

::: retenir
Sur un intervalle : chaque point intérieur, plus le seul côté intérieur à chaque borne fermée.
:::

## 🏔️ Demi-tangente verticale

Au bout d'un demi-cercle, la courbe plonge à la verticale sur l'axe.
Que devient alors le quotient des pentes ?

::: propriete
Soit f continue en a à droite (ou à gauche). Si (f(a + h) − f(a))/h tend vers +∞ ou vers −∞ quand h tend vers 0⁺ (ou 0⁻), la courbe admet au point d'abscisse a une **demi-tangente verticale**. f n'est alors pas dérivable de ce côté.
:::

::: figure Aux deux extrémités du demi-cercle, la demi-tangente est verticale et monte
<svg viewBox="0 0 340 228">
<title>Demi-cercle courbe de f(x) = √(4 − x²) entre −2 et 2, avec une demi-tangente verticale dirigée vers le haut en chacun des deux points extrêmes</title>
<line x1="8" y1="170.13" x2="336" y2="170.13" stroke="#0f172a" stroke-width="1.4"/>
<line x1="170" y1="224" x2="170" y2="4" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,170.13 328,166.13 328,174.13" fill="#0f172a"/>
<polygon points="170,4 166,12 174,12" fill="#0f172a"/>
<line x1="72.5" y1="167.13" x2="72.5" y2="173.13" stroke="#0f172a" stroke-width="1.2"/>
<text x="72.5" y="186.13" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="267.5" y1="167.13" x2="267.5" y2="173.13" stroke="#0f172a" stroke-width="1.2"/>
<text x="267.5" y="186.13" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="167" y1="72.63" x2="173" y2="72.63" stroke="#0f172a" stroke-width="1.2"/>
<text x="164" y="66.63" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<polyline points="267.5,170.13 267.44,166.72 267.26,163.32 266.97,159.93 266.55,156.56 266.02,153.19 265.37,149.85 264.6,146.54 263.72,143.25 262.73,140 261.62,136.78 260.4,133.6 259.07,130.47 257.63,127.38 256.09,124.35 254.44,121.38 252.68,118.46 250.83,115.6 248.88,112.82 246.83,110.1 244.69,107.45 242.46,104.89 240.14,102.4 237.73,99.99 235.24,97.67 232.67,95.44 230.03,93.3 227.31,91.25 224.52,89.29 221.67,87.44 218.75,85.69 215.77,84.04 212.74,82.49 209.66,81.06 206.52,79.73 203.35,78.51 200.13,77.4 196.87,76.4 193.59,75.52 190.27,74.76 186.93,74.11 183.57,73.58 180.19,73.16 176.8,72.86 173.4,72.69 170,72.63 166.6,72.69 163.2,72.86 159.81,73.16 156.43,73.58 153.07,74.11 149.73,74.76 146.41,75.52 143.13,76.4 139.87,77.4 136.65,78.51 133.48,79.73 130.34,81.06 127.26,82.49 124.23,84.04 121.25,85.69 118.33,87.44 115.48,89.29 112.69,91.25 109.97,93.3 107.33,95.44 104.76,97.67 102.27,99.99 99.86,102.4 97.54,104.89 95.31,107.45 93.17,110.1 91.12,112.82 89.17,115.6 87.32,118.46 85.56,121.38 83.91,124.35 82.37,127.38 80.93,130.47 79.6,133.6 78.38,136.78 77.27,140 76.28,143.25 75.4,146.54 74.63,149.85 73.98,153.19 73.45,156.56 73.03,159.93 72.74,163.32 72.56,166.72 72.5,170.13" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<line x1="72.5" y1="170.13" x2="72.5" y2="82.38" stroke="#b45309" stroke-width="2.4"/>
<polygon points="72.5,82.38 77,91.38 68,91.38" fill="#b45309"/>
<line x1="267.5" y1="170.13" x2="267.5" y2="82.38" stroke="#b45309" stroke-width="2.4"/>
<polygon points="267.5,82.38 272,91.38 263,91.38" fill="#b45309"/>
<circle cx="72.5" cy="170.13" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="267.5" cy="170.13" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<text x="232.75" y="77.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
</svg>
:::

::: exemple f(x) = √(4 − x²) en −2

1. f(−2) = 0 et f(−2 + h) = √(4h − h²) = √(h(4 − h)), pour 0 < h < 4. f est continue à droite en −2, car √(4h − h²) tend vers 0.
2. Le quotient est √(h(4 − h))/h = √((4 − h)/h).
3. Il tend vers +∞ quand h tend vers 0⁺ : demi-tangente verticale au point (−2 ; 0), dirigée vers le haut.

:::

Le sens se lit sur les ordonnées : si f(x) est au-dessus de f(a) près de a, du côté étudié, la demi-tangente monte ; en dessous, elle descend. En 2, la courbe est au-dessus de 0 à gauche : la demi-tangente monte, bien que le quotient, avec h < 0, tende vers −∞.

::: piege
**Erreur : lire « la limite est infinie » comme « f′(a) = +∞ » ou « tangente horizontale ».** L'infini n'est pas un réel : il n'y a pas de nombre dérivé. Et une pente sans limite correspond à une droite verticale ; l'horizontale correspond à une pente nulle.
:::

::: verifie À toi : une racine
f(x) = √(x − 1) sur [1 ; +∞[. Étudier la dérivabilité à droite en 1.

---

√h tend vers 0 = f(1) : f est continue à droite en 1. Le quotient √h/h = 1/√h tend vers +∞ : f n'est pas dérivable à droite en 1, et sa courbe a en (1 ; 0) une demi-tangente verticale dirigée vers le haut.
:::

::: retenir
f continue du côté étudié et quotient de limite infinie : pas de nombre dérivé de ce côté, demi-tangente verticale.
:::

> 🏆 Tu sais mesurer la pente d'une courbe en un point. Au chapitre suivant, on la calculera en tous les points à la fois.
