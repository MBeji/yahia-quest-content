# ⚔️ Continuité — tracer sans lever le crayon, et le prouver

> 💡 «Un dessin montre un saut ; une limite comparée à une valeur le prouve.»

Tu sais maintenant calculer des limites, à droite et à gauche comprises. Ce chapitre les compare à la valeur de la fonction. Huit notions, chacune vérifiée sur place.

## 🎯 Continuité en un point

La position d'un chariot, en mètres, est x(t) = t² + 1 à la date t, en secondes. On relève x(1,99) = 4,9601 et x(2,01) = 5,0401, puis x(2) = 5.
Les positions voisines de la date 2 annoncent-elles bien la position prise à la date 2 ?

::: definition
Soit f une fonction définie sur un intervalle ouvert I de ℝ et x₀ ∈ I. On dit que f est **continue en x₀** si et seulement si f admet une limite en x₀ égale à f(x₀).
$$ lim x→x₀ f(x) = f(x₀) $$
:::

::: figure Trois comportements en 2 : seul le cas 1 se trace sans lever le crayon
<svg viewBox="0 0 390 190"><title>Trois comportements en x = 2</title><path d="M10 138.07 H115 M21.67 152 V22" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M121 138.07 l-8 -4 l0 8 z M21.67 16 l-4 8 l8 0 z" fill="#0f172a"/><text x="117" y="130.07" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="30.67" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M68.33 135.07 v6" stroke="#0f172a" stroke-width="1.2"/><text x="68.33" y="153.07" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><polyline points="21.67,114.86 23.07,114.16 24.47,113.46 25.87,112.77 27.27,112.07 28.67,111.38 30.07,110.68 31.47,109.98 32.87,109.29 34.27,108.59 35.67,107.89 37.07,107.2 38.47,106.5 39.87,105.8 41.27,105.11 42.67,104.41 44.07,103.71 45.47,103.02 46.87,102.32 48.27,101.62 49.67,100.93 51.07,100.23 52.47,99.54 53.87,98.84 55.27,98.14 56.67,97.45 58.07,96.75 59.47,96.05 60.87,95.36 62.27,94.66 63.67,93.96 65.07,93.27 66.47,92.57 67.87,91.88 69.27,91.18 70.67,90.48 72.07,89.79 73.47,89.09 74.87,88.39 76.27,87.7 77.67,87.0 79.07,86.3 80.47,85.61 81.87,84.91 83.27,84.21 84.67,83.52 86.07,82.82 87.47,82.12 88.87,81.43 90.27,80.73 91.67,80.04 93.07,79.34 94.47,78.64 95.87,77.95 97.27,77.25 98.67,76.55 100.07,75.86 101.47,75.16 102.87,74.46 104.27,73.77 105.67,73.07" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><circle cx="68.33" cy="91.64" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="65" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cas 1</text><path d="M140 138.07 H245 M151.67 152 V22" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M251 138.07 l-8 -4 l0 8 z M151.67 16 l-4 8 l8 0 z" fill="#0f172a"/><text x="247" y="130.07" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="160.67" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M198.33 135.07 v6" stroke="#0f172a" stroke-width="1.2"/><text x="198.33" y="153.07" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><polyline points="151.67,114.86 153.07,114.16 154.47,113.46 155.87,112.77 157.27,112.07 158.67,111.38 160.07,110.68 161.47,109.98 162.87,109.29 164.27,108.59 165.67,107.89 167.07,107.2 168.47,106.5 169.87,105.8 171.27,105.11 172.67,104.41 174.07,103.71 175.47,103.02 176.87,102.32 178.27,101.62 179.67,100.93 181.07,100.23 182.47,99.54 183.87,98.84 185.27,98.14 186.67,97.45 188.07,96.75 189.47,96.05 190.87,95.36 192.27,94.66 193.67,93.96 195.07,93.27 196.47,92.57 197.87,91.88 199.27,91.18 200.67,90.48 202.07,89.79 203.47,89.09 204.87,88.39 206.27,87.7 207.67,87.0 209.07,86.3 210.47,85.61 211.87,84.91 213.27,84.21 214.67,83.52 216.07,82.82 217.47,82.12 218.87,81.43 220.27,80.73 221.67,80.04 223.07,79.34 224.47,78.64 225.87,77.95 227.27,77.25 228.67,76.55 230.07,75.86 231.47,75.16 232.87,74.46 234.27,73.77 235.67,73.07" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><circle cx="198.33" cy="91.64" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="198.33" cy="45.21" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="195" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cas 2</text><path d="M270 138.07 H375 M281.67 152 V22" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M381 138.07 l-8 -4 l0 8 z M281.67 16 l-4 8 l8 0 z" fill="#0f172a"/><text x="377" y="130.07" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="290.67" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M328.33 135.07 v6" stroke="#0f172a" stroke-width="1.2"/><text x="328.33" y="153.07" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><polyline points="281.67,126.46 282.44,126.08 283.22,125.69 284.0,125.3 284.78,124.92 285.56,124.53 286.33,124.14 287.11,123.76 287.89,123.37 288.67,122.98 289.44,122.6 290.22,122.21 291.0,121.82 291.78,121.43 292.56,121.05 293.33,120.66 294.11,120.27 294.89,119.89 295.67,119.5 296.44,119.11 297.22,118.73 298.0,118.34 298.78,117.95 299.56,117.57 300.33,117.18 301.11,116.79 301.89,116.4 302.67,116.02 303.44,115.63 304.22,115.24 305.0,114.86 305.78,114.47 306.56,114.08 307.33,113.7 308.11,113.31 308.89,112.92 309.67,112.54 310.44,112.15 311.22,111.76 312.0,111.38 312.78,110.99 313.56,110.6 314.33,110.21 315.11,109.83 315.89,109.44 316.67,109.05 317.44,108.67 318.22,108.28 319.0,107.89 319.78,107.51 320.56,107.12 321.33,106.73 322.11,106.35 322.89,105.96 323.67,105.57 324.44,105.18 325.22,104.8 326.0,104.41 326.78,104.02 327.56,103.64 328.33,103.25" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="328.33,56.82 328.96,56.51 329.58,56.2 330.2,55.89 330.82,55.58 331.44,55.27 332.07,54.96 332.69,54.65 333.31,54.35 333.93,54.04 334.56,53.73 335.18,53.42 335.8,53.11 336.42,52.8 337.04,52.49 337.67,52.18 338.29,51.87 338.91,51.56 339.53,51.25 340.16,50.94 340.78,50.63 341.4,50.32 342.02,50.01 342.64,49.7 343.27,49.39 343.89,49.08 344.51,48.77 345.13,48.46 345.76,48.15 346.38,47.85 347.0,47.54 347.62,47.23 348.24,46.92 348.87,46.61 349.49,46.3 350.11,45.99 350.73,45.68 351.36,45.37 351.98,45.06 352.6,44.75 353.22,44.44 353.84,44.13 354.47,43.82 355.09,43.51 355.71,43.2 356.33,42.89 356.96,42.58 357.58,42.27 358.2,41.96 358.82,41.65 359.44,41.35 360.07,41.04 360.69,40.73 361.31,40.42 361.93,40.11 362.56,39.8 363.18,39.49 363.8,39.18 364.42,38.87 365.04,38.56 365.67,38.25" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><circle cx="328.33" cy="103.25" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="328.33" cy="56.82" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="325" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cas 3</text></svg>
:::

Cas 1 : la limite en 2 est la valeur f(2). Cas 2 : la limite existe, mais le point plein f(2) est ailleurs. Cas 3 : les deux côtés n'arrivent pas à la même hauteur.

::: exemple Deux points à examiner

1. Le chariot : lim t→2 (t² + 1) = 5, par les opérations sur les limites.
2. Or x(2) = 5 : la limite est la valeur, donc x est continue en 2.
3. Soit g(x) = (x² − 9)/(x − 3) si x ≠ 3, et g(3) = 5. Pour x ≠ 3, on simplifie : g(x) = x + 3, donc la limite en 3 vaut 6.
4. 6 ≠ g(3) = 5 : g n'est pas continue en 3. Sa courbe présente une « rupture ».

:::

::: piege
**Erreur : conclure que g est continue en 3 parce que la limite existe.** Elle tente parce que le calcul de limite a réussi. La définition demande une seconde chose : comparer cette limite à g(3).
:::

::: methode
1. Calculer f(x₀).
2. Calculer la limite de f en x₀.
3. Comparer : égalité, f est continue en x₀ ; sinon, elle ne l'est pas.
:::

Cas limite : avec g(3) = 6, la même formule donne une fonction continue en 3. Une seule valeur change la réponse.

::: verifie À toi : un point isolé
h(x) = 2x + 1 si x ≠ 4, et h(4) = 7. La fonction h est-elle continue en 4 ?

---

La limite en 4 se calcule avec les x voisins : 2 × 4 + 1 = 9. Or h(4) = 7. La limite diffère de la valeur : h n'est pas continue en 4.
:::

::: retenir
Continue en x₀ : la limite en x₀ existe **et** vaut f(x₀).
:::

## ↔️ Continuité à droite, continuité à gauche

Un relais applique une tension u(t) : 0 V tant que t < 3, puis 12 V dès que t ≥ 3 (t en secondes).
La valeur prise à l'instant 3 s'accorde-t-elle avec ce qui précède, ou avec ce qui suit ?

::: definition
Si f est définie sur [x₀, x₀ + h[, avec h > 0, f est **continue à droite en x₀** quand lim x→x₀⁺ f(x) = f(x₀).
Si f est définie sur ]x₀ − h, x₀], f est **continue à gauche en x₀** quand lim x→x₀⁻ f(x) = f(x₀).
:::

::: figure La tension saute à 3 s : le point plein, qui donne u(3), commence le palier de droite
<svg viewBox="0 0 340 190"><title>Tension qui passe de 0 V à 12 V à la date 3 s</title><path d="M30 157.35 H300 M61.76 175 V25" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M306 157.35 l-8 -4 l0 8 z M61.76 19 l-4 8 l8 0 z" fill="#0f172a"/><text x="302" y="149.35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="70.76" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u (V)</text><path d="M180.88 157.35 V51.47 H61.76" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="61.76,157.35 63.75,157.35 65.74,157.35 67.72,157.35 69.71,157.35 71.69,157.35 73.68,157.35 75.66,157.35 77.65,157.35 79.63,157.35 81.62,157.35 83.6,157.35 85.59,157.35 87.57,157.35 89.56,157.35 91.54,157.35 93.53,157.35 95.51,157.35 97.5,157.35 99.49,157.35 101.47,157.35 103.46,157.35 105.44,157.35 107.43,157.35 109.41,157.35 111.4,157.35 113.38,157.35 115.37,157.35 117.35,157.35 119.34,157.35 121.32,157.35 123.31,157.35 125.29,157.35 127.28,157.35 129.26,157.35 131.25,157.35 133.24,157.35 135.22,157.35 137.21,157.35 139.19,157.35 141.18,157.35 143.16,157.35 145.15,157.35 147.13,157.35 149.12,157.35 151.1,157.35 153.09,157.35 155.07,157.35 157.06,157.35 159.04,157.35 161.03,157.35 163.01,157.35 165.0,157.35 166.99,157.35 168.97,157.35 170.96,157.35 172.94,157.35 174.93,157.35 176.91,157.35 178.9,157.35 180.88,157.35" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="180.88,51.47 182.6,51.47 184.32,51.47 186.04,51.47 187.76,51.47 189.49,51.47 191.21,51.47 192.93,51.47 194.65,51.47 196.37,51.47 198.09,51.47 199.81,51.47 201.53,51.47 203.25,51.47 204.97,51.47 206.69,51.47 208.41,51.47 210.13,51.47 211.85,51.47 213.57,51.47 215.29,51.47 217.01,51.47 218.74,51.47 220.46,51.47 222.18,51.47 223.9,51.47 225.62,51.47 227.34,51.47 229.06,51.47 230.78,51.47 232.5,51.47 234.22,51.47 235.94,51.47 237.66,51.47 239.38,51.47 241.1,51.47 242.82,51.47 244.54,51.47 246.26,51.47 247.99,51.47 249.71,51.47 251.43,51.47 253.15,51.47 254.87,51.47 256.59,51.47 258.31,51.47 260.03,51.47 261.75,51.47 263.47,51.47 265.19,51.47 266.91,51.47 268.63,51.47 270.35,51.47 272.07,51.47 273.79,51.47 275.51,51.47 277.24,51.47 278.96,51.47 280.68,51.47 282.4,51.47 284.12,51.47" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M180.88 154.35 v6" stroke="#0f172a" stroke-width="1.2"/><text x="180.88" y="172.35" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><path d="M58.76 51.47 h6" stroke="#0f172a" stroke-width="1.2"/><text x="54.76" y="55.47" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><circle cx="180.88" cy="157.35" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="180.88" cy="51.47" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/></svg>
:::

Le point plein (3 ; 12) est la valeur u(3) ; le point vide (3 ; 0) marque la hauteur approchée par la gauche.

::: exemple Le relais, puis la partie entière

1. lim t→3⁺ u(t) = 12 = u(3) : u est continue à droite en 3.
2. lim t→3⁻ u(t) = 0, différent de u(3) : u n'est pas continue à gauche en 3.
3. Pour la partie entière E, sur [2, 3[ on a E(x) = 2 : la limite à droite en 2 vaut 2 = E(2).
4. Sur [1, 2[, E(x) = 1 : la limite à gauche en 2 vaut 1 ≠ E(2). E est continue à droite seulement en 2.

:::

::: piege
**Erreur : lire la valeur u(3) sur le palier de gauche.** Elle tente parce qu'on lit de gauche à droite. La condition « t ≥ 3 » dit que la date 3 appartient au palier de droite : u(3) = 12.
:::

::: methode
1. Lire quel morceau contient x₀ pour calculer f(x₀).
2. Calculer la limite du côté demandé avec la formule de ce côté.
3. Comparer les deux nombres.
:::

Cas limite : √(2 − x) n'existe que pour x ≤ 2. En 2, seule la continuité à gauche a un sens : la limite à gauche vaut 0, comme la valeur.

::: verifie À toi : quel côté ?
k(x) = x² − 1 si x ≤ 1, et k(x) = 2x si x > 1. De quel côté k est-elle continue en 1 ?

---

k(1) = 1² − 1 = 0. À gauche, x² − 1 tend vers 0 : k est continue à gauche. À droite, 2x tend vers 2 ≠ 0 : k n'est pas continue à droite.
:::

::: retenir
Chaque côté se juge seul : limite de ce côté égale à f(x₀).
:::

## 🔗 Les deux côtés à la fois

La force d'un ressort à deux régimes vaut F(x) = 4x pour x ≤ 2 et F(x) = x² + 4 pour x > 2 (x en cm, F en newtons).
Au changement de régime, la force subit-elle un à-coup ?

::: propriete
f est continue en x₀ si et seulement si f est continue à droite en x₀ **et** à gauche en x₀.
:::

::: figure Les deux lois de la force se rejoignent au point (2 ; 8) : aucun saut
<svg viewBox="0 0 340 230"><title>Deux lois raccordées au point (2 ; 8)</title><path d="M30 195.71 H280 M56.32 212 V22" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M286 195.71 l-8 -4 l0 8 z M56.32 16 l-4 8 l8 0 z" fill="#0f172a"/><text x="282" y="187.71" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><text x="65.32" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F (N)</text><path d="M187.89 195.71 V108.86 H56.32" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="56.32,195.71 58.51,194.27 60.7,192.82 62.89,191.37 65.09,189.92 67.28,188.48 69.47,187.03 71.67,185.58 73.86,184.13 76.05,182.69 78.25,181.24 80.44,179.79 82.63,178.34 84.82,176.9 87.02,175.45 89.21,174.0 91.4,172.55 93.6,171.1 95.79,169.66 97.98,168.21 100.18,166.76 102.37,165.31 104.56,163.87 106.75,162.42 108.95,160.97 111.14,159.52 113.33,158.08 115.53,156.63 117.72,155.18 119.91,153.73 122.11,152.29 124.3,150.84 126.49,149.39 128.68,147.94 130.88,146.5 133.07,145.05 135.26,143.6 137.46,142.15 139.65,140.7 141.84,139.26 144.04,137.81 146.23,136.36 148.42,134.91 150.61,133.47 152.81,132.02 155.0,130.57 157.19,129.12 159.39,127.68 161.58,126.23 163.77,124.78 165.96,123.33 168.16,121.89 170.35,120.44 172.54,118.99 174.74,117.54 176.93,116.1 179.12,114.65 181.32,113.2 183.51,111.75 185.7,110.3 187.89,108.86" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="187.89,108.86 189.21,107.98 190.53,107.1 191.84,106.21 193.16,105.31 194.47,104.41 195.79,103.49 197.11,102.56 198.42,101.63 199.74,100.69 201.05,99.74 202.37,98.78 203.68,97.81 205.0,96.83 206.32,95.85 207.63,94.85 208.95,93.85 210.26,92.84 211.58,91.82 212.89,90.79 214.21,89.75 215.53,88.7 216.84,87.65 218.16,86.58 219.47,85.51 220.79,84.43 222.11,83.34 223.42,82.24 224.74,81.13 226.05,80.02 227.37,78.89 228.68,77.76 230.0,76.62 231.32,75.46 232.63,74.31 233.95,73.14 235.26,71.96 236.58,70.77 237.89,69.58 239.21,68.38 240.53,67.17 241.84,65.95 243.16,64.72 244.47,63.48 245.79,62.23 247.11,60.98 248.42,59.71 249.74,58.44 251.05,57.16 252.37,55.87 253.68,54.57 255.0,53.26 256.32,51.95 257.63,50.62 258.95,49.29 260.26,47.95 261.58,46.6 262.89,45.24 264.21,43.87 265.53,42.49 266.84,41.11" fill="none" stroke="#d97706" stroke-width="2.6" stroke-linecap="round"/><circle cx="187.89" cy="108.86" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M187.89 192.71 v6" stroke="#0f172a" stroke-width="1.2"/><text x="187.89" y="210.71" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M53.32 108.86 h6" stroke="#0f172a" stroke-width="1.2"/><text x="49.32" y="112.86" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="151.26" y="151.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4x</text><text x="215.24" y="69.77" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x² + 4</text></svg>
:::

L'arc vert est la loi 4x et l'arc orange la loi x² + 4 : leur point commun est (2 ; F(2)).

::: exemple La force au changement de régime

1. F(2) = 4 × 2 = 8, car la condition x ≤ 2 contient 2.
2. À gauche : lim x→2⁻ 4x = 8 = F(2).
3. À droite : lim x→2⁺ (x² + 4) = 8 = F(2).
4. Les deux côtés conviennent : F est continue en 2.

:::

::: piege
**Erreur : vérifier un seul côté, puis conclure.** Elle tente parce que le morceau qui contient 2 donne tout de suite F(2) : ce calcul s'accorde avec lui-même. C'est l'autre morceau qui peut arriver à une autre hauteur.
:::

Cas limite : si un côté échoue, f n'est pas continue en x₀, même si l'autre côté convient.

::: verifie À toi : raccord ou saut ?
m(x) = 5 − x si x < 1, et m(x) = 3x + 1 si x ≥ 1. La fonction m est-elle continue en 1 ?

---

m(1) = 4, donné par 3x + 1. À droite, la limite vaut 4. À gauche, 5 − x tend vers 4 aussi. Les deux côtés valent m(1) : m est continue en 1.
:::

::: retenir
Continue en x₀ : à gauche et à droite, les deux.
:::

## 🔧 Choisir un paramètre pour raccorder

Une rampe a pour hauteur h(x) = x²/2 si x ≤ 4 et h(x) = mx − 4 si x > 4 (x en mètres, h en décimètres).
Quelle valeur du réel m évite la marche en x = 4 ?

::: figure Avec m = 1,5 la rampe a une marche en 4 ; avec m = 3 les deux morceaux se rejoignent
<svg viewBox="0 0 340 230"><title>Raccord de la rampe en x = 4</title><path d="M30 193.0 H290 M50.53 212 V22" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M296 193.0 l-8 -4 l0 8 z M50.53 16 l-4 8 l8 0 z" fill="#0f172a"/><text x="292" y="185.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="59.53" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h (dm)</text><path d="M187.37 193.0 V117.0 H50.53" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="50.53,193.0 52.81,192.98 55.09,192.92 57.37,192.81 59.65,192.66 61.93,192.47 64.21,192.24 66.49,191.97 68.77,191.65 71.05,191.29 73.33,190.89 75.61,190.45 77.89,189.96 80.18,189.43 82.46,188.86 84.74,188.25 87.02,187.6 89.3,186.9 91.58,186.16 93.86,185.38 96.14,184.56 98.42,183.69 100.7,182.78 102.98,181.83 105.26,180.84 107.54,179.81 109.82,178.73 112.11,177.61 114.39,176.45 116.67,175.25 118.95,174.0 121.23,172.71 123.51,171.38 125.79,170.01 128.07,168.6 130.35,167.14 132.63,165.64 134.91,164.1 137.19,162.52 139.47,160.89 141.75,159.22 144.04,157.51 146.32,155.76 148.6,153.97 150.88,152.13 153.16,150.25 155.44,148.33 157.72,146.37 160.0,144.36 162.28,142.31 164.56,140.22 166.84,138.09 169.12,135.92 171.4,133.7 173.68,131.44 175.96,129.14 178.25,126.8 180.53,124.41 182.81,121.98 185.09,119.51 187.37,117.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="187.37,117.0 188.79,115.81 190.22,114.63 191.64,113.44 193.07,112.25 194.5,111.06 195.92,109.88 197.35,108.69 198.77,107.5 200.2,106.31 201.62,105.12 203.05,103.94 204.47,102.75 205.9,101.56 207.32,100.38 208.75,99.19 210.18,98.0 211.6,96.81 213.03,95.62 214.45,94.44 215.88,93.25 217.3,92.06 218.73,90.88 220.15,89.69 221.58,88.5 223.0,87.31 224.43,86.12 225.86,84.94 227.28,83.75 228.71,82.56 230.13,81.38 231.56,80.19 232.98,79.0 234.41,77.81 235.83,76.62 237.26,75.44 238.68,74.25 240.11,73.06 241.54,71.88 242.96,70.69 244.39,69.5 245.81,68.31 247.24,67.12 248.66,65.94 250.09,64.75 251.51,63.56 252.94,62.38 254.36,61.19 255.79,60.0 257.21,58.81 258.64,57.62 260.07,56.44 261.49,55.25 262.92,54.06 264.34,52.88 265.77,51.69 267.19,50.5 268.62,49.31 270.04,48.12 271.47,46.94 272.89,45.75" fill="none" stroke="#d97706" stroke-width="2.6" stroke-linecap="round"/><polyline points="187.37,174.0 188.79,173.41 190.22,172.81 191.64,172.22 193.07,171.62 194.5,171.03 195.92,170.44 197.35,169.84 198.77,169.25 200.2,168.66 201.62,168.06 203.05,167.47 204.47,166.88 205.9,166.28 207.32,165.69 208.75,165.09 210.18,164.5 211.6,163.91 213.03,163.31 214.45,162.72 215.88,162.12 217.3,161.53 218.73,160.94 220.15,160.34 221.58,159.75 223.0,159.16 224.43,158.56 225.86,157.97 227.28,157.38 228.71,156.78 230.13,156.19 231.56,155.59 232.98,155.0 234.41,154.41 235.83,153.81 237.26,153.22 238.68,152.62 240.11,152.03 241.54,151.44 242.96,150.84 244.39,150.25 245.81,149.66 247.24,149.06 248.66,148.47 250.09,147.88 251.51,147.28 252.94,146.69 254.36,146.09 255.79,145.5 257.21,144.91 258.64,144.31 260.07,143.72 261.49,143.12 262.92,142.53 264.34,141.94 265.77,141.34 267.19,140.75 268.62,140.16 270.04,139.56 271.47,138.97 272.89,138.38" fill="none" stroke="#94a3b8" stroke-width="2.6" stroke-linecap="round"/><circle cx="187.37" cy="117.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="187.37" cy="174.0" r="4.5" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M187.37 190.0 v6" stroke="#0f172a" stroke-width="1.2"/><text x="187.37" y="208.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><path d="M47.53 117.0 h6" stroke="#0f172a" stroke-width="1.2"/><text x="43.53" y="121.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="231.79" y="60.0" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m = 3</text><text x="248.95" y="168.35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m = 1,5</text><text x="117.79" y="158.01" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x²/2</text></svg>
:::

La hauteur commune aux deux morceaux, en x = 4, est ce que l'équation doit imposer.

::: exemple La rampe, puis un point à combler

1. h(4) = 4²/2 = 8 : c'est le morceau qui contient 4.
2. La limite à droite vaut 4m − 4 : on remplace x par 4 dans le morceau affine.
3. h est continue en 4 si 4m − 4 = 8, soit m = 3.
4. Autre cas : f(x) = (x² − 25)/(x − 5) si x ≠ 5, et f(5) = a. Pour x ≠ 5, f(x) = x + 5.
5. La limite en 5 vaut 10 : f est continue en 5 si a = 10.

:::

::: piege
**Erreur : chercher a en remplaçant x par 5 dans le quotient de départ.** Elle tente parce que f(5) est demandé. Ce quotient donne 0/0 et ne s'applique que pour x ≠ 5 : on pose a égal à la **limite**.
:::

::: methode
1. Écrire f(x₀) et les limites, avec le paramètre.
2. Écrire l'égalité imposée par la continuité.
3. Résoudre l'équation, puis remplacer pour contrôler.
:::

Cas limite : il arrive qu'aucune valeur ne convienne. Si les limites à gauche et à droite diffèrent, aucune valeur f(x₀) ne les égale toutes les deux. Si l'une d'elles est infinie, aucune valeur ne convient non plus.

::: verifie À toi : trouve m
p(x) = x + m si x ≤ 2, et p(x) = x² si x > 2. Pour quel m la fonction p est-elle continue en 2 ?

---

p(2) = 2 + m, et la limite à droite vaut 2² = 4. La continuité demande 2 + m = 4, soit m = 2.
:::

::: retenir
Paramètre : écrire « limite = valeur », puis résoudre.
:::

## 📏 Continuité sur un intervalle

Sur une pièce de x = 0 à x = 4, un profil vaut x pour x ≤ 2, puis 5 − x pour x > 2.
Sur quelles parties de la pièce le profil se suit-il sans rupture ?

::: definition
Sur un intervalle ouvert I, f est **continue sur I** quand elle est continue en tout point de I.
Sur [a, b], avec a < b, f est continue quand elle est continue sur ]a, b[, à droite en a et à gauche en b.
:::

Pour [a, b[ on demande la continuité sur ]a, b[ et à droite en a. Pour ]a, b], sur ]a, b[ et à gauche en b. Sur [a, +∞[, on demande la continuité sur ]a, +∞[ et à droite en a ; sur ]−∞, a], sur ]−∞, a[ et à gauche en a.

::: figure Le profil se suit de 0 à 2 compris, puis de 2 exclu à 4 : le saut est juste après 2
<svg viewBox="0 0 340 205"><title>Fonction continue sur [0, 2] et sur ]2, 4]</title><path d="M30 163.18 H290 M58.89 185 V25" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M296 163.18 l-8 -4 l0 8 z M58.89 19 l-4 8 l8 0 z" fill="#0f172a"/><text x="292" y="155.18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="67.89" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M155.19 163.18 V90.45 H58.89" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M155.19 163.18 V54.09 H58.89" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="58.89,163.18 60.49,161.97 62.1,160.76 63.7,159.55 65.31,158.33 66.91,157.12 68.52,155.91 70.12,154.7 71.73,153.48 73.33,152.27 74.94,151.06 76.54,149.85 78.15,148.64 79.75,147.42 81.36,146.21 82.96,145.0 84.57,143.79 86.17,142.58 87.78,141.36 89.38,140.15 90.99,138.94 92.59,137.73 94.2,136.52 95.8,135.3 97.41,134.09 99.01,132.88 100.62,131.67 102.22,130.45 103.83,129.24 105.43,128.03 107.04,126.82 108.64,125.61 110.25,124.39 111.85,123.18 113.46,121.97 115.06,120.76 116.67,119.55 118.27,118.33 119.88,117.12 121.48,115.91 123.09,114.7 124.69,113.48 126.3,112.27 127.9,111.06 129.51,109.85 131.11,108.64 132.72,107.42 134.32,106.21 135.93,105.0 137.53,103.79 139.14,102.58 140.74,101.36 142.35,100.15 143.95,98.94 145.56,97.73 147.16,96.52 148.77,95.3 150.37,94.09 151.98,92.88 153.58,91.67 155.19,90.45" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="155.19,54.09 156.79,55.3 158.4,56.52 160.0,57.73 161.6,58.94 163.21,60.15 164.81,61.36 166.42,62.58 168.02,63.79 169.63,65.0 171.23,66.21 172.84,67.42 174.44,68.64 176.05,69.85 177.65,71.06 179.26,72.27 180.86,73.48 182.47,74.7 184.07,75.91 185.68,77.12 187.28,78.33 188.89,79.55 190.49,80.76 192.1,81.97 193.7,83.18 195.31,84.39 196.91,85.61 198.52,86.82 200.12,88.03 201.73,89.24 203.33,90.45 204.94,91.67 206.54,92.88 208.15,94.09 209.75,95.3 211.36,96.52 212.96,97.73 214.57,98.94 216.17,100.15 217.78,101.36 219.38,102.58 220.99,103.79 222.59,105.0 224.2,106.21 225.8,107.42 227.41,108.64 229.01,109.85 230.62,111.06 232.22,112.27 233.83,113.48 235.43,114.7 237.04,115.91 238.64,117.12 240.25,118.33 241.85,119.55 243.46,120.76 245.06,121.97 246.67,123.18 248.27,124.39 249.88,125.61 251.48,126.82" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><circle cx="58.89" cy="163.18" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="155.19" cy="90.45" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="155.19" cy="54.09" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="251.48" cy="126.82" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><path d="M155.19 160.18 v6" stroke="#0f172a" stroke-width="1.2"/><text x="155.19" y="178.18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M251.48 160.18 v6" stroke="#0f172a" stroke-width="1.2"/><text x="251.48" y="178.18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><path d="M55.89 90.45 h6" stroke="#0f172a" stroke-width="1.2"/><text x="51.89" y="94.45" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M55.89 54.09 h6" stroke="#0f172a" stroke-width="1.2"/><text x="51.89" y="58.09" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text></svg>
:::

Le point plein (2 ; 2) appartient au premier segment ; le second segment part du point vide (2 ; 3).

::: exemple Les intervalles du profil

1. Sur ]0, 2[ et ]2, 4[, le profil est affine : il y est continu.
2. En 0 à droite, en 2 à gauche et en 4 à gauche, la limite égale la valeur.
3. Le profil est donc continu sur [0, 2] et sur ]2, 4].
4. En 2, la limite à droite vaut 3 et la valeur 2 : il n'est pas continu sur [2, 4].

:::

::: piege
**Erreur : déduire de la continuité sur [0, 2] et sur ]2, 4] la continuité sur [0, 4].** Elle tente parce que les deux intervalles recouvrent [0, 4]. Il reste à contrôler la jonction : en 2, la continuité à droite manque.
:::

À la borne d'un domaine, comme 2 pour √(x − 2), la fonction n'existe que d'un côté : on y regarde ce seul côté. Quand le manuel dit que √(ax + b) est continue sur son domaine de définition, la borne est comprise en ce sens.

Sur un dessin, une courbe continue sur [a, b], avec f(a) et f(b) de signes contraires, coupe l'axe des abscisses au moins une fois.

::: verifie À toi : ouvert ou fermé
q(x) = 1/x sur ]0, 5]. Que faut-il vérifier pour dire que q est continue sur ]0, 5] ?

---

q doit être continue en tout point de ]0, 5[, puis à gauche en 5. La borne 0 n'appartient pas à l'intervalle : rien à vérifier en 0. Les deux conditions sont remplies.
:::

::: retenir
Sur un intervalle : chaque point intérieur, puis chaque borne incluse, de son côté.
:::

## 🧱 Les fonctions de référence et le domaine de continuité

Un corps lâché d'une hauteur h atteint le sol à la vitesse v(h) = √(20h), en prenant g = 10 m/s².
Faut-il calculer une limite en chaque hauteur pour savoir que v est continue ?

::: propriete
- Toute fonction **polynôme** est continue sur ℝ.
- Toute fonction **rationnelle** P(x)/Q(x) est continue sur son domaine de définition.
- La fonction x ↦ √(ax + b) est continue sur son domaine de définition.

:::

L'ensemble des réels en lesquels f est continue est son **domaine de continuité**, noté D_c.

::: exemple Trois domaines sans calcul de limite

1. v(h) = √(20h) est de la forme √(ax + b) : continue dès que 20h ≥ 0, donc sur [0, +∞[.
2. r(x) = x³ − 7x + 2 est un polynôme : D_c = ℝ.
3. s(x) = (x + 1)/(x² − 4) est rationnelle : x² − 4 = 0 pour x = 2 ou x = −2.
4. D_c = ℝ \ {−2, 2} : on retire toutes les valeurs qui annulent le dénominateur.

:::

::: piege
**Erreur : retirer seulement 2 pour le dénominateur x² − 4.** Elle tente parce que 2² = 4 vient tout de suite à l'esprit. Mais (−2)² = 4 aussi : les deux valeurs sont interdites.
:::

Cas limite : un dénominateur qui ne s'annule jamais, comme x² + 1, ne retire rien ; D_c = ℝ.

::: verifie À toi : détermine D_c
t(x) = 5x/(x² − 3x) : quel est son domaine de continuité ?

---

t est rationnelle : continue sur son domaine de définition. x² − 3x = x(x − 3) s'annule en 0 et en 3, donc D_c = ℝ \ {0, 3}. Simplifier par x ne rend pas 0 au domaine.
:::

::: retenir
Polynôme : ℝ. Rationnelle et √(ax + b) : leur domaine de définition.
:::

## ➕ Opérations sur les fonctions continues

Une grandeur d'un montage est donnée par w(x) = √(x + 4) + 1/(x − 1). Elle n'est ni un polynôme ni une rationnelle.
Peut-on tout de même conclure sans revenir à la définition ?

::: propriete
Soit f et g définies sur un intervalle ouvert I et continues en x₀ ∈ I.
- f + g, f × g et |f| sont continues en x₀.
- Si g(x₀) ≠ 0, f/g est continue en x₀.
- Si f(x) ≥ 0 pour tout x de I, √f est continue en x₀.

:::

::: exemple La grandeur w, puis une racine

1. √(x + 4) est continue pour x ≥ −4, comme toute √(ax + b).
2. 1/(x − 1) est rationnelle : continue pour x ≠ 1.
3. La somme demande les deux à la fois : D_c = [−4, 1[ ∪ ]1, +∞[.
4. Pour z(x) = √(x² + 9) : x² + 9 est continue et positive sur ℝ, donc z est continue sur ℝ.

:::

::: piege
**Erreur : réunir les domaines des deux termes au lieu de les croiser.** Elle tente parce qu'on « ajoute » les fonctions. Pour calculer w(x), il faut que les deux termes existent : on cumule les conditions.
:::

Cas limite : |f| peut être continue sans que f le soit. Si f vaut −1 pour x < 0 et 1 pour x ≥ 0, alors |f| vaut toujours 1.

::: verifie À toi : quel théorème ?
Pourquoi x ↦ |x² − 5x|/(x + 2) est-elle continue en 1 ?

---

x² − 5x est un polynôme, donc continu en 1, et sa valeur absolue aussi. x + 2 est continu et vaut 3 ≠ 0 en 1. Le quotient est donc continu en 1.
:::

::: retenir
Les opérations conservent la continuité ; surveiller le dénominateur et le signe sous la racine.
:::

## 🚀 Calculer une limite par continuité

Un montage de mesure affiche la tension f(x) = 2x − 1 + (x + 2)/(x² − 1), en volts, où x est la position d'un curseur. Le technicien amène ce curseur de plus en plus près de √3.
Vers quelle tension l'affichage tend-il : faut-il un tableau de valeurs, ou un seul calcul suffit-il ?

::: methode
1. Déterminer D_c et vérifier que x₀ lui appartient.
2. Remplacer x par x₀ : la limite est f(x₀).
:::

::: exemple La limite en √3

1. 2x − 1 est un polynôme et le quotient est rationnel : D_c = ℝ \ {−1, 1}.
2. √3 appartient à D_c : la limite vaut f(√3).
3. f(√3) = 2√3 − 1 + (√3 + 2)/(3 − 1).
4. f(√3) = 2√3 − 1 + √3/2 + 1 = 5√3/2.

:::

::: piege
**Erreur : remplacer x par x₀ sans vérifier que x₀ est dans D_c.** En 1, le quotient ci-dessus a un dénominateur nul. La méthode ne s'applique pas : on étudie la limite avec les outils du chapitre sur les limites.
:::

Cas limite : au point de jonction d'une fonction par morceaux, remplacer dans un seul morceau ne suffit pas. On calcule les deux limites latérales.

::: verifie À toi : une limite directe
Calcule la limite de √(2x + 6) + x² quand x tend vers 5.

---

√(2x + 6) est continue en 5 et x² aussi : leur somme l'est. On remplace : √16 + 25 = 29.
:::

::: retenir
Si f est continue en x₀, la limite en x₀ est f(x₀).
:::

> 🏆 Tu sais prouver qu'une courbe ne saute pas. Prochaine étape : regarder sa pente, avec la dérivabilité.
