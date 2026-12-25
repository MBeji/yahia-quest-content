# 🧵 Continuité — tracer sans lever le crayon

> 💡 «Une petite variation de x, une petite variation de f(x) : voilà ce que promet une fonction continue.»

Tu sais lire une courbe et repérer un saut. Ce chapitre donne un sens précis à « la courbe ne saute pas », puis s'en sert pour deux choses : trouver l'image d'un intervalle et prouver qu'une équation a une solution. Huit notions, dans l'ordre du manuel.

## 🔬 Continuité en un réel

Une machine calcule y = 3x − 1.
On veut une sortie à moins de 0,3 de la valeur 5, obtenue en x = 2. Avec quelle précision faut-il régler x autour de 2 ?

::: definition
Soit f définie sur un intervalle ouvert I et a un réel de I. f est **continue en a** si, pour tout nombre β > 0, il existe un nombre α > 0 tel que si x appartient à I et |x − a| < α, alors |f(x) − f(a)| < β. Sinon, f est **discontinue en a**.
:::

::: figure La bande verte autour de 2 envoie la courbe à l'intérieur de la bande bleue autour de 5
<svg viewBox="0 0 340 240">
<title>La droite y = 3x − 1, la bande horizontale autour de 5 et la bande verticale autour de 2</title>
<rect x="58" y="80" width="252" height="13.33" fill="#dbeafe"/>
<rect x="191" y="20" width="14" height="200" fill="#dcfce7"/>
<line x1="30" y1="197.78" x2="310" y2="197.78" stroke="#0f172a" stroke-width="1.4"/>
<line x1="58" y1="220" x2="58" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="310,197.78 302,193.78 302,201.78" fill="#0f172a"/>
<polygon points="58,20 54,28 62,28" fill="#0f172a"/>
<line x1="58" y1="86.67" x2="198" y2="86.67" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="198" y1="197.78" x2="198" y2="86.67" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/>
<polyline points="58,220 61.5,216.67 65,213.33 68.5,210 72,206.67 75.5,203.33 79,200 82.5,196.67 86,193.33 89.5,190 93,186.67 96.5,183.33 100,180 103.5,176.67 107,173.33 110.5,170 114,166.67 117.5,163.33 121,160 124.5,156.67 128,153.33 131.5,150 135,146.67 138.5,143.33 142,140 145.5,136.67 149,133.33 152.5,130 156,126.67 159.5,123.33 163,120 166.5,116.67 170,113.33 173.5,110 177,106.67 180.5,103.33 184,100 187.5,96.67 191,93.33 194.5,90 198,86.67 201.5,83.33 205,80 208.5,76.67 212,73.33 215.5,70 219,66.67 222.5,63.33 226,60 229.5,56.67 233,53.33 236.5,50 240,46.67 243.5,43.33 247,40 250.5,36.67 254,33.33 257.5,30 261,26.67 264.5,23.33 268,20" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="198" cy="86.67" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="198" y1="194.78" x2="198" y2="200.78" stroke="#0f172a" stroke-width="1.2"/>
<text x="198" y="212.78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="55" y1="86.67" x2="61" y2="86.67" stroke="#0f172a" stroke-width="1.2"/>
<text x="51" y="90.67" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<line x1="55" y1="153.33" x2="61" y2="153.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="51" y="157.33" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<text x="310" y="107.33" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bande |y − 5| &lt; 0,3</text>
<text x="208.5" y="213.33" text-anchor="start" font-size="12" font-weight="700" fill="#15803d" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">|x − 2| &lt; 0,1</text>
<text x="260" y="24" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
</svg>
:::

β mesure la largeur tolérée autour de f(a), et α la précision à exiger autour de a.

::: exemple Trouver α pour f(x) = 3x − 1 en 2

1. f(2) = 5, donc |f(x) − f(2)| = |3x − 6| = 3 × |x − 2| : on fait apparaître l'écart sur x.
2. Pour β = 0,3 : 3 × |x − 2| < 0,3 dès que |x − 2| < 0,1. Donc α = 0,1 convient.
3. Pour un β quelconque, α = β/3 convient : il y a toujours un α, donc f est continue en 2.

:::

::: piege
**Erreur : croire qu'il suffit que f(a) existe.** La fonction dessinée ci-dessous est bien définie en 2, et h(2) = 1. Pourtant, juste après 2, h(x) vaut 3 : pour β = 1, aucun α ne convient.
:::

::: figure Définie en 2, mais discontinue en 2 : le tracé saute
<svg viewBox="0 0 320 200">
<title>Une fonction définie en 2 dont le tracé fait un saut en 2</title>
<line x1="30" y1="168" x2="290" y2="168" stroke="#0f172a" stroke-width="1.4"/>
<line x1="82" y1="185" x2="82" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="290,168 282,164 282,172" fill="#0f172a"/>
<polygon points="82,15 78,23 86,23" fill="#0f172a"/>
<polyline points="30,134 32.6,134 35.2,134 37.8,134 40.4,134 43,134 45.6,134 48.2,134 50.8,134 53.4,134 56,134 58.6,134 61.2,134 63.8,134 66.4,134 69,134 71.6,134 74.2,134 76.8,134 79.4,134 82,134 84.6,134 87.2,134 89.8,134 92.4,134 95,134 97.6,134 100.2,134 102.8,134 105.4,134 108,134 110.6,134 113.2,134 115.8,134 118.4,134 121,134 123.6,134 126.2,134 128.8,134 131.4,134 134,134 136.6,134 139.2,134 141.8,134 144.4,134 147,134 149.6,134 152.2,134 154.8,134 157.4,134 160,134 162.6,134 165.2,134 167.8,134 170.4,134 173,134 175.6,134 178.2,134 180.8,134 183.4,134 186,134" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="186,66 187.73,66 189.47,66 191.2,66 192.93,66 194.67,66 196.4,66 198.13,66 199.87,66 201.6,66 203.33,66 205.07,66 206.8,66 208.53,66 210.27,66 212,66 213.73,66 215.47,66 217.2,66 218.93,66 220.67,66 222.4,66 224.13,66 225.87,66 227.6,66 229.33,66 231.07,66 232.8,66 234.53,66 236.27,66 238,66 239.73,66 241.47,66 243.2,66 244.93,66 246.67,66 248.4,66 250.13,66 251.87,66 253.6,66 255.33,66 257.07,66 258.8,66 260.53,66 262.27,66 264,66 265.73,66 267.47,66 269.2,66 270.93,66 272.67,66 274.4,66 276.13,66 277.87,66 279.6,66 281.33,66 283.07,66 284.8,66 286.53,66 288.27,66 290,66" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="186" cy="134" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="186" cy="66" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="186" y1="168" x2="186" y2="66" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="186" y1="165" x2="186" y2="171" stroke="#0f172a" stroke-width="1.2"/>
<text x="186" y="183" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="79" y1="134" x2="85" y2="134" stroke="#0f172a" stroke-width="1.2"/>
<text x="75" y="138" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text>
<text x="73" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="79" y1="66" x2="85" y2="66" stroke="#0f172a" stroke-width="1.2"/>
<text x="75" y="70" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="269.2" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_h</text>
</svg>
:::

::: propriete
Un tracé continu de C_f sur un intervalle ouvert I montre que f est continue en tout réel de I. Un saut du tracé au point A(a ; f(a)) montre que f est discontinue en a. Cas limite : une pointe (un angle) n'est pas un saut.
:::

::: verifie À toi : une autre précision
Pour g(x) = 2x + 3, quel α convient en a = 1 quand β = 0,5 ?

---

g(1) = 5 et |g(x) − 5| = 2 × |x − 1|. Cette quantité est inférieure à 0,5 dès que |x − 1| < 0,25 : α = 0,25 convient.
:::

::: retenir
Continue en a : pour tout β > 0, on trouve α > 0 qui garde f(x) à moins de β de f(a).
:::

## 🧱 Les fonctions usuelles

Faudra-t-il chercher un α pour chaque nouvelle formule,
par exemple x⁴ − 3x + 2 ? Non : des résultats admis le font une fois pour toutes.

::: propriete
(Théorème admis.) Les fonctions constantes, affines, x ↦ x² et plus généralement les fonctions **polynômes** sont continues en tout réel. x ↦ 1/x est continue en tout réel non nul. x ↦ √x est continue en tout réel strictement positif. Toute fonction **rationnelle** est continue en tout réel où elle est définie.
:::

::: figure Le tracé de x ↦ 1/x est continu de chaque côté de 0
<svg viewBox="0 0 320 220">
<title>La courbe de x ↦ 1/x : deux branches, de part et d'autre de 0</title>
<line x1="30" y1="110" x2="290" y2="110" stroke="#0f172a" stroke-width="1.4"/>
<line x1="154.35" y1="205" x2="154.35" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="290,110 282,106 282,114" fill="#0f172a"/>
<polygon points="154.35,15 150.35,23 158.35,23" fill="#0f172a"/>
<polyline points="41.3,116.88 43.04,116.99 44.78,117.1 46.52,117.22 48.26,117.34 50,117.46 51.74,117.58 53.48,117.72 55.22,117.85 56.96,117.99 58.7,118.14 60.44,118.29 62.18,118.44 63.92,118.61 65.66,118.77 67.4,118.95 69.14,119.13 70.88,119.32 72.62,119.52 74.36,119.73 76.1,119.94 77.84,120.17 79.58,120.41 81.32,120.66 83.06,120.92 84.79,121.19 86.53,121.48 88.27,121.78 90.01,122.1 91.75,122.43 93.49,122.79 95.23,123.16 96.97,123.56 98.71,123.99 100.45,124.44 102.19,124.92 103.93,125.44 105.67,125.99 107.41,126.58 109.15,127.22 110.89,127.91 112.63,128.65 114.37,129.46 116.11,130.35 117.85,131.32 119.59,132.39 121.33,133.57 123.07,134.88 124.81,136.34 126.55,137.99 128.29,139.86 130.02,141.99 131.76,144.46 133.5,147.33 135.24,150.73 136.98,154.81 138.72,159.8 140.46,166.04 142.2,174.07 143.94,184.78 145.68,199.79" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="163.01,20.21 164.75,35.22 166.49,45.93 168.23,53.96 169.97,60.2 171.71,65.19 173.45,69.27 175.19,72.67 176.93,75.54 178.67,78.01 180.41,80.14 182.15,82.01 183.89,83.66 185.63,85.12 187.37,86.43 189.11,87.61 190.85,88.68 192.59,89.65 194.33,90.54 196.07,91.35 197.81,92.09 199.55,92.78 201.29,93.42 203.03,94.01 204.77,94.56 206.5,95.08 208.24,95.56 209.98,96.01 211.72,96.44 213.46,96.84 215.2,97.21 216.94,97.57 218.68,97.9 220.42,98.22 222.16,98.52 223.9,98.81 225.64,99.08 227.38,99.34 229.12,99.59 230.86,99.83 232.6,100.06 234.34,100.27 236.08,100.48 237.82,100.68 239.56,100.87 241.3,101.05 243.04,101.23 244.78,101.39 246.52,101.56 248.26,101.71 250,101.86 251.73,102.01 253.47,102.15 255.21,102.28 256.95,102.42 258.69,102.54 260.43,102.66 262.17,102.78 263.91,102.9 265.65,103.01 267.39,103.12" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="192.03" y1="107" x2="192.03" y2="113" stroke="#0f172a" stroke-width="1.2"/>
<text x="192.03" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="116.67" y1="107" x2="116.67" y2="113" stroke="#0f172a" stroke-width="1.2"/>
<text x="116.67" y="103" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="151.35" y1="89.35" x2="157.35" y2="89.35" stroke="#0f172a" stroke-width="1.2"/>
<text x="147.35" y="93.35" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="151.35" y1="130.65" x2="157.35" y2="130.65" stroke="#0f172a" stroke-width="1.2"/>
<text x="161.35" y="134.65" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<circle cx="192.03" cy="89.35" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="116.67" cy="130.65" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<text x="252.32" y="92.06" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1/x</text>
</svg>
:::

En 0, x ↦ 1/x n'est pas définie : ses deux branches correspondent aux x < 0 et aux x > 0.

::: exemple Justifier la continuité en un réel

1. f(x) = x⁴ − 3x + 2 est un polynôme : elle est continue en tout réel, donc en a = −1.
2. g(x) = (x + 1)/(x − 3) est rationnelle ; elle est définie pour x ≠ 3.
3. En a = 2, g est définie : elle y est donc continue.

:::

::: piege
**Erreur : dire qu'une fonction rationnelle est continue partout.** La phrase est tentante parce qu'elle est vraie pour les polynômes. Or g n'est pas définie en 3 : on ne peut pas y parler de continuité de g.
:::

::: methode
Nomme la famille (polynôme, rationnelle, x ↦ √x, x ↦ 1/x), puis vérifie que le réel a est permis par cette famille.
:::

::: verifie À toi : deux zéros à écarter
En quels réels la fonction x ↦ (x² + 1)/(x² − 4) est-elle continue ?

---

C'est une fonction rationnelle, définie quand x² − 4 ≠ 0, donc x ≠ 2 et x ≠ −2. Elle est continue en tout réel différent de 2 et de −2.
:::

::: retenir
Polynôme : continue partout ; rationnelle : continue là où elle est définie.
:::

## ➕ Valeur absolue et opérations

La fonction m(x) = |x² − 4x| + 1/(x + 1) n'appartient à aucune famille.
Comment justifier sa continuité en 2 ?

::: propriete
Soit f et g définies sur un intervalle ouvert I, a un réel de I et k un réel. Si f est continue en a, alors |f| l'est. Si f et g sont continues en a, alors f + g, fg et kf le sont ; 1/f l'est si f(a) ≠ 0 ; f/g l'est si g(a) ≠ 0.
:::

::: exemple La continuité de m en 2

1. x ↦ x² − 4x est un polynôme, continu en 2 ; sa valeur absolue est donc continue en 2.
2. x ↦ x + 1 est continue en 2 et vaut 3, non nul : son inverse est continu en 2.
3. m est la somme de deux fonctions continues en 2 : elle est continue en 2.

:::

::: figure f saute en 0, mais la courbe de |f| est d'un seul trait
<svg viewBox="0 0 360 170">
<title>À gauche f saute en 0 ; à droite la courbe de |f| est une droite d'un seul trait</title>
<line x1="15" y1="85" x2="155" y2="85" stroke="#0f172a" stroke-width="1.4"/>
<line x1="85" y1="150" x2="85" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="155,85 147,81 147,89" fill="#0f172a"/>
<polygon points="85,20 81,28 89,28" fill="#0f172a"/>
<polyline points="15,128.33 16.17,128.33 17.33,128.33 18.5,128.33 19.67,128.33 20.83,128.33 22,128.33 23.17,128.33 24.33,128.33 25.5,128.33 26.67,128.33 27.83,128.33 29,128.33 30.17,128.33 31.33,128.33 32.5,128.33 33.67,128.33 34.83,128.33 36,128.33 37.17,128.33 38.33,128.33 39.5,128.33 40.67,128.33 41.83,128.33 43,128.33 44.17,128.33 45.33,128.33 46.5,128.33 47.67,128.33 48.83,128.33 50,128.33 51.17,128.33 52.33,128.33 53.5,128.33 54.67,128.33 55.83,128.33 57,128.33 58.17,128.33 59.33,128.33 60.5,128.33 61.67,128.33 62.83,128.33 64,128.33 65.17,128.33 66.33,128.33 67.5,128.33 68.67,128.33 69.83,128.33 71,128.33 72.17,128.33 73.33,128.33 74.5,128.33 75.67,128.33 76.83,128.33 78,128.33 79.17,128.33 80.33,128.33 81.5,128.33 82.67,128.33 83.83,128.33 85,128.33" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="85,41.67 86.17,41.67 87.33,41.67 88.5,41.67 89.67,41.67 90.83,41.67 92,41.67 93.17,41.67 94.33,41.67 95.5,41.67 96.67,41.67 97.83,41.67 99,41.67 100.17,41.67 101.33,41.67 102.5,41.67 103.67,41.67 104.83,41.67 106,41.67 107.17,41.67 108.33,41.67 109.5,41.67 110.67,41.67 111.83,41.67 113,41.67 114.17,41.67 115.33,41.67 116.5,41.67 117.67,41.67 118.83,41.67 120,41.67 121.17,41.67 122.33,41.67 123.5,41.67 124.67,41.67 125.83,41.67 127,41.67 128.17,41.67 129.33,41.67 130.5,41.67 131.67,41.67 132.83,41.67 134,41.67 135.17,41.67 136.33,41.67 137.5,41.67 138.67,41.67 139.83,41.67 141,41.67 142.17,41.67 143.33,41.67 144.5,41.67 145.67,41.67 146.83,41.67 148,41.67 149.17,41.67 150.33,41.67 151.5,41.67 152.67,41.67 153.83,41.67 155,41.67" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="85" cy="41.67" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="85" cy="128.33" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="82" y1="41.67" x2="88" y2="41.67" stroke="#0f172a" stroke-width="1.2"/>
<text x="78" y="45.67" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text>
<text x="76" y="34.67" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="82" y1="128.33" x2="88" y2="128.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="92" y="132.33" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<text x="120" y="32.67" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<line x1="195" y1="85" x2="335" y2="85" stroke="#0f172a" stroke-width="1.4"/>
<line x1="265" y1="150" x2="265" y2="20" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="335,85 327,81 327,89" fill="#0f172a"/>
<polygon points="265,20 261,28 269,28" fill="#0f172a"/>
<polyline points="195,41.67 196.17,41.67 197.33,41.67 198.5,41.67 199.67,41.67 200.83,41.67 202,41.67 203.17,41.67 204.33,41.67 205.5,41.67 206.67,41.67 207.83,41.67 209,41.67 210.17,41.67 211.33,41.67 212.5,41.67 213.67,41.67 214.83,41.67 216,41.67 217.17,41.67 218.33,41.67 219.5,41.67 220.67,41.67 221.83,41.67 223,41.67 224.17,41.67 225.33,41.67 226.5,41.67 227.67,41.67 228.83,41.67 230,41.67 231.17,41.67 232.33,41.67 233.5,41.67 234.67,41.67 235.83,41.67 237,41.67 238.17,41.67 239.33,41.67 240.5,41.67 241.67,41.67 242.83,41.67 244,41.67 245.17,41.67 246.33,41.67 247.5,41.67 248.67,41.67 249.83,41.67 251,41.67 252.17,41.67 253.33,41.67 254.5,41.67 255.67,41.67 256.83,41.67 258,41.67 259.17,41.67 260.33,41.67 261.5,41.67 262.67,41.67 263.83,41.67 265,41.67" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="265,41.67 266.17,41.67 267.33,41.67 268.5,41.67 269.67,41.67 270.83,41.67 272,41.67 273.17,41.67 274.33,41.67 275.5,41.67 276.67,41.67 277.83,41.67 279,41.67 280.17,41.67 281.33,41.67 282.5,41.67 283.67,41.67 284.83,41.67 286,41.67 287.17,41.67 288.33,41.67 289.5,41.67 290.67,41.67 291.83,41.67 293,41.67 294.17,41.67 295.33,41.67 296.5,41.67 297.67,41.67 298.83,41.67 300,41.67 301.17,41.67 302.33,41.67 303.5,41.67 304.67,41.67 305.83,41.67 307,41.67 308.17,41.67 309.33,41.67 310.5,41.67 311.67,41.67 312.83,41.67 314,41.67 315.17,41.67 316.33,41.67 317.5,41.67 318.67,41.67 319.83,41.67 321,41.67 322.17,41.67 323.33,41.67 324.5,41.67 325.67,41.67 326.83,41.67 328,41.67 329.17,41.67 330.33,41.67 331.5,41.67 332.67,41.67 333.83,41.67 335,41.67" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="265" cy="41.67" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="262" y1="41.67" x2="268" y2="41.67" stroke="#0f172a" stroke-width="1.2"/>
<text x="258" y="45.67" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text>
<text x="256" y="34.67" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<text x="300" y="32.67" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_|f|</text>
</svg>
:::

Ici f(x) = 2 si x ≥ 0 et −2 si x < 0 : la valeur absolue replie la branche basse sur la branche haute.

::: piege
**Erreur : lire le théorème à l'envers.** « |f| est continue en a, donc f aussi » est faux : la fonction dessinée le montre en 0. Le théorème ne va que de f vers |f|.
:::

::: verifie À toi : un quotient avec valeur absolue
Justifie la continuité de x ↦ |x − 5|/(x² + 1) en a = 5.

---

x ↦ |x − 5| est continue en 5, comme valeur absolue d'une fonction affine. x ↦ x² + 1 est continue en 5 et vaut 26, non nul. Le quotient est donc continu en 5.
:::

::: retenir
Somme, produit, |f| : la continuité se transmet ; pour un quotient, le dénominateur doit être non nul en a.
:::

## 🌱 La racine carrée d'une fonction

Pour q(x) = √((x − 1)/(x + 2)), la racine porte sur un quotient.
Est-elle continue en 3 ?

::: propriete
Soit f définie et **positive** sur un intervalle ouvert I, et a un réel de I. Si f est continue en a, alors √f est continue en a.
:::

::: figure La courbe de q se trace d'un seul trait autour du point d'abscisse 3
<svg viewBox="0 0 330 215">
<title>La courbe de q : elle part du point d'abscisse 1 et passe par le point d'abscisse 3 sans saut</title>
<line x1="30" y1="169.29" x2="300" y2="169.29" stroke="#0f172a" stroke-width="1.4"/>
<line x1="46.88" y1="195" x2="46.88" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="300,169.29 292,165.29 292,173.29" fill="#0f172a"/>
<polygon points="46.88,15 42.88,23 50.88,23" fill="#0f172a"/>
<polyline points="80.62,169.29 81.13,160.22 81.64,156.49 82.14,153.66 82.65,151.28 83.16,149.21 83.66,147.34 84.17,145.64 84.68,144.07 85.18,142.61 85.69,141.23 86.19,139.93 86.7,138.7 87.21,137.52 87.71,136.4 88.22,135.33 88.72,134.29 89.23,133.3 89.74,132.34 90.24,131.42 90.75,130.52" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="90.75,130.52 93.96,125.43 97.16,121.11 100.37,117.35 103.58,114.02 106.78,111.03 109.99,108.33 113.19,105.86 116.4,103.59 119.61,101.5 122.81,99.56 126.02,97.75 129.23,96.06 132.43,94.48 135.64,93 138.84,91.6 142.05,90.28 145.26,89.03 148.46,87.85 151.67,86.73 154.88,85.66 158.08,84.64 161.29,83.67 164.49,82.75 167.7,81.86 170.91,81.01 174.11,80.2 177.32,79.42 180.53,78.68 183.73,77.96 186.94,77.27 190.14,76.61 193.35,75.97 196.56,75.35 199.76,74.75 202.97,74.18 206.18,73.63 209.38,73.09 212.59,72.57 215.79,72.07 219,71.58 222.21,71.11 225.41,70.66 228.62,70.21 231.83,69.78 235.03,69.37 238.24,68.96 241.44,68.57 244.65,68.19 247.86,67.81 251.06,67.45 254.27,67.1 257.48,66.76 260.68,66.42 263.89,66.1 267.09,65.78 270.3,65.47 273.51,65.17 276.71,64.88 279.92,64.59 283.12,64.31" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="80.62" cy="169.29" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="148.12" cy="87.97" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="148.12" y1="169.29" x2="148.12" y2="87.97" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="46.88" y1="87.97" x2="148.12" y2="87.97" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="80.62" y1="166.29" x2="80.62" y2="172.29" stroke="#0f172a" stroke-width="1.2"/>
<text x="80.62" y="184.29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="148.12" y1="166.29" x2="148.12" y2="172.29" stroke="#0f172a" stroke-width="1.2"/>
<text x="148.12" y="184.29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="43.88" y1="87.97" x2="49.88" y2="87.97" stroke="#0f172a" stroke-width="1.2"/>
<text x="39.88" y="91.97" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q(3)</text>
<line x1="43.88" y1="40.71" x2="49.88" y2="40.71" stroke="#0f172a" stroke-width="1.2"/>
<text x="39.88" y="44.71" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="259.5" y="56.54" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_q</text>
</svg>
:::

Le point marqué est (3 ; q(3)) : de part et d'autre, la courbe ne fait aucun saut.

::: exemple La continuité de q en 3

1. f(x) = (x − 1)/(x + 2) est rationnelle et définie en 3 : elle est continue en 3.
2. Sur I = ]1 ; +∞[, numérateur et dénominateur sont positifs : f est positive sur I, et 3 est dans I.
3. Le théorème s'applique : q = √f est continue en 3, avec q(3) = √(2/5).

:::

::: piege
**Erreur : ne regarder que la continuité de f.** x ↦ x − 5 est continue en 3, mais √(x − 5) n'existe pas en 3. Il faut aussi que f soit positive sur un intervalle ouvert autour de a.
:::

::: verifie À toi : une racine toujours définie
Pourquoi x ↦ √(x² − 2x + 5) est-elle continue en tout réel ?

---

x² − 2x + 5 = (x − 1)² + 4 : ce polynôme est continu et positif sur ℝ. Sa racine carrée est donc continue en tout réel.
:::

::: retenir
√f est continue en a si f est continue en a et positive sur un intervalle ouvert contenant a.
:::

## ↔️ Continuité à droite, à gauche

La partie entière E monte par paliers.
En 2, elle saute : mais saute-t-elle des deux côtés ?

::: definition
Soit f définie sur un intervalle I et a dans I. f est **continue à droite en a** si, pour tout β > 0, il existe α > 0 tel que si x ∈ I et 0 ≤ x − a < α, alors |f(x) − f(a)| < β. **Continue à gauche en a** : même phrase avec 0 ≤ a − x < α.
:::

::: figure La partie entière : le point plein est toujours au début du palier
<svg viewBox="0 0 320 215">
<title>La partie entière sur l'intervalle de 0 à 4 : des paliers, point plein à gauche, point vide à droite</title>
<line x1="30" y1="170.45" x2="290" y2="170.45" stroke="#0f172a" stroke-width="1.4"/>
<line x1="56.53" y1="195" x2="56.53" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="290,170.45 282,166.45 282,174.45" fill="#0f172a"/>
<polygon points="56.53,15 52.53,23 60.53,23" fill="#0f172a"/>
<polyline points="56.53,170.45 57.41,170.45 58.3,170.45 59.18,170.45 60.07,170.45 60.95,170.45 61.84,170.45 62.72,170.45 63.61,170.45 64.49,170.45 65.37,170.45 66.26,170.45 67.14,170.45 68.03,170.45 68.91,170.45 69.8,170.45 70.68,170.45 71.56,170.45 72.45,170.45 73.33,170.45 74.22,170.45 75.1,170.45 75.99,170.45 76.87,170.45 77.76,170.45 78.64,170.45 79.52,170.45 80.41,170.45 81.29,170.45 82.18,170.45 83.06,170.45 83.95,170.45 84.83,170.45 85.71,170.45 86.6,170.45 87.48,170.45 88.37,170.45 89.25,170.45 90.14,170.45 91.02,170.45 91.9,170.45 92.79,170.45 93.67,170.45 94.56,170.45 95.44,170.45 96.33,170.45 97.21,170.45 98.1,170.45 98.98,170.45 99.86,170.45 100.75,170.45 101.63,170.45 102.52,170.45 103.4,170.45 104.29,170.45 105.17,170.45 106.05,170.45 106.94,170.45 107.82,170.45 108.71,170.45 109.59,170.45" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="56.53" cy="170.45" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="109.59" cy="170.45" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<polyline points="109.59,129.55 110.48,129.55 111.36,129.55 112.24,129.55 113.13,129.55 114.01,129.55 114.9,129.55 115.78,129.55 116.67,129.55 117.55,129.55 118.44,129.55 119.32,129.55 120.2,129.55 121.09,129.55 121.97,129.55 122.86,129.55 123.74,129.55 124.63,129.55 125.51,129.55 126.39,129.55 127.28,129.55 128.16,129.55 129.05,129.55 129.93,129.55 130.82,129.55 131.7,129.55 132.59,129.55 133.47,129.55 134.35,129.55 135.24,129.55 136.12,129.55 137.01,129.55 137.89,129.55 138.78,129.55 139.66,129.55 140.54,129.55 141.43,129.55 142.31,129.55 143.2,129.55 144.08,129.55 144.97,129.55 145.85,129.55 146.73,129.55 147.62,129.55 148.5,129.55 149.39,129.55 150.27,129.55 151.16,129.55 152.04,129.55 152.93,129.55 153.81,129.55 154.69,129.55 155.58,129.55 156.46,129.55 157.35,129.55 158.23,129.55 159.12,129.55 160,129.55 160.88,129.55 161.77,129.55 162.65,129.55" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="109.59" cy="129.55" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="162.65" cy="129.55" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<polyline points="162.65,88.64 163.54,88.64 164.42,88.64 165.31,88.64 166.19,88.64 167.07,88.64 167.96,88.64 168.84,88.64 169.73,88.64 170.61,88.64 171.5,88.64 172.38,88.64 173.27,88.64 174.15,88.64 175.03,88.64 175.92,88.64 176.8,88.64 177.69,88.64 178.57,88.64 179.46,88.64 180.34,88.64 181.22,88.64 182.11,88.64 182.99,88.64 183.88,88.64 184.76,88.64 185.65,88.64 186.53,88.64 187.41,88.64 188.3,88.64 189.18,88.64 190.07,88.64 190.95,88.64 191.84,88.64 192.72,88.64 193.61,88.64 194.49,88.64 195.37,88.64 196.26,88.64 197.14,88.64 198.03,88.64 198.91,88.64 199.8,88.64 200.68,88.64 201.56,88.64 202.45,88.64 203.33,88.64 204.22,88.64 205.1,88.64 205.99,88.64 206.87,88.64 207.76,88.64 208.64,88.64 209.52,88.64 210.41,88.64 211.29,88.64 212.18,88.64 213.06,88.64 213.95,88.64 214.83,88.64 215.71,88.64" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="162.65" cy="88.64" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="215.71" cy="88.64" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<polyline points="215.71,47.73 216.6,47.73 217.48,47.73 218.37,47.73 219.25,47.73 220.14,47.73 221.02,47.73 221.9,47.73 222.79,47.73 223.67,47.73 224.56,47.73 225.44,47.73 226.33,47.73 227.21,47.73 228.1,47.73 228.98,47.73 229.86,47.73 230.75,47.73 231.63,47.73 232.52,47.73 233.4,47.73 234.29,47.73 235.17,47.73 236.05,47.73 236.94,47.73 237.82,47.73 238.71,47.73 239.59,47.73 240.48,47.73 241.36,47.73 242.24,47.73 243.13,47.73 244.01,47.73 244.9,47.73 245.78,47.73 246.67,47.73 247.55,47.73 248.44,47.73 249.32,47.73 250.2,47.73 251.09,47.73 251.97,47.73 252.86,47.73 253.74,47.73 254.63,47.73 255.51,47.73 256.39,47.73 257.28,47.73 258.16,47.73 259.05,47.73 259.93,47.73 260.82,47.73 261.7,47.73 262.59,47.73 263.47,47.73 264.35,47.73 265.24,47.73 266.12,47.73 267.01,47.73 267.89,47.73 268.78,47.73" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="215.71" cy="47.73" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="268.78" cy="47.73" r="3.8" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
<line x1="109.59" y1="167.45" x2="109.59" y2="173.45" stroke="#0f172a" stroke-width="1.2"/>
<text x="109.59" y="185.45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="53.53" y1="129.55" x2="59.53" y2="129.55" stroke="#0f172a" stroke-width="1.2"/>
<text x="49.53" y="133.55" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="162.65" y1="167.45" x2="162.65" y2="173.45" stroke="#0f172a" stroke-width="1.2"/>
<text x="162.65" y="185.45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="53.53" y1="88.64" x2="59.53" y2="88.64" stroke="#0f172a" stroke-width="1.2"/>
<text x="49.53" y="92.64" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="215.71" y1="167.45" x2="215.71" y2="173.45" stroke="#0f172a" stroke-width="1.2"/>
<text x="215.71" y="185.45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="53.53" y1="47.73" x2="59.53" y2="47.73" stroke="#0f172a" stroke-width="1.2"/>
<text x="49.53" y="51.73" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="242.24" y="38.73" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_E</text>
</svg>
:::

À droite de 2, E(x) reste égal à E(2) = 2 ; à gauche, E(x) vaut 1. Donc E est continue à droite en 2, pas à gauche.

::: exemple Les deux côtés d'un raccord
Soit g(x) = 2x − 1 si x ≤ 2, et g(x) = x² si x > 2.

1. g(2) = 3, avec l'expression valable en 2.
2. Sur ]−∞ ; 2], g est affine : elle est continue à gauche en 2.
3. Pour x > 2, g(x) > 4, donc |g(x) − 3| > 1 : avec β = 1, aucun α ne convient à droite.

:::

::: piege
**Erreur : tester un seul côté.** La branche de gauche passe bien par le point (2 ; 3), et l'on conclut trop vite « g est continue en 2 ». Il manque le côté droit.
:::

::: propriete
Si f est définie sur un intervalle ouvert contenant a : f est continue en a si et seulement si elle est continue à droite **et** à gauche en a. Pour f positive sur un intervalle I, continue à droite (ou à gauche) en a, √f l'est aussi : ainsi √x est continue à droite en 0.
:::

::: verifie À toi : au bord du domaine
Que dire de x ↦ √(6 − 3x) en 2 ?

---

Elle n'est définie que pour x ≤ 2. La fonction x ↦ 6 − 3x est positive sur ]−∞ ; 2] et continue à gauche en 2 : sa racine est continue à gauche en 2.
:::

::: retenir
Continue en a = continue à droite et à gauche ; au bord d'un domaine, un seul côté a un sens.
:::

## 📏 Continuité sur un intervalle

On impose : f(x) = −2 si x ≤ −1, f(x) = x² si x ≥ 2, f affine entre les deux, et aucun saut.
Quelle droite relie les morceaux ?

::: definition
f est **continue sur ]a ; b[** si elle est continue en tout réel de ]a ; b[. Sur ]a ; b], il faut en plus la continuité à gauche en b ; sur [a ; b[, à droite en a ; sur [a ; b], les deux. Les bornes ouvertes peuvent être infinies.
:::

::: figure La droite y = 2x raccorde les deux morceaux sans saut
<svg viewBox="0 0 340 230">
<title>Une courbe en trois morceaux raccordés sans saut aux points d'abscisses −1 et 2</title>
<line x1="20" y1="145.23" x2="320" y2="145.23" stroke="#0f172a" stroke-width="1.4"/>
<line x1="176.72" y1="215" x2="176.72" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="320,145.23 312,141.23 312,149.23" fill="#0f172a"/>
<polygon points="176.72,15 172.72,23 180.72,23" fill="#0f172a"/>
<polyline points="20,191.74 21.87,191.74 23.73,191.74 25.6,191.74 27.46,191.74 29.33,191.74 31.19,191.74 33.06,191.74 34.93,191.74 36.79,191.74 38.66,191.74 40.52,191.74 42.39,191.74 44.25,191.74 46.12,191.74 47.99,191.74 49.85,191.74 51.72,191.74 53.58,191.74 55.45,191.74 57.31,191.74 59.18,191.74 61.04,191.74 62.91,191.74 64.78,191.74 66.64,191.74 68.51,191.74 70.37,191.74 72.24,191.74 74.1,191.74 75.97,191.74 77.84,191.74 79.7,191.74 81.57,191.74 83.43,191.74 85.3,191.74 87.16,191.74 89.03,191.74 90.9,191.74 92.76,191.74 94.63,191.74 96.49,191.74 98.36,191.74 100.22,191.74 102.09,191.74 103.96,191.74 105.82,191.74 107.69,191.74 109.55,191.74 111.42,191.74 113.28,191.74 115.15,191.74 117.01,191.74 118.88,191.74 120.75,191.74 122.61,191.74 124.48,191.74 126.34,191.74 128.21,191.74 130.07,191.74 131.94,191.74" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="131.94,191.74 134.18,189.42 136.42,187.09 138.66,184.77 140.9,182.44 143.13,180.12 145.37,177.79 147.61,175.47 149.85,173.14 152.09,170.81 154.33,168.49 156.57,166.16 158.81,163.84 161.04,161.51 163.28,159.19 165.52,156.86 167.76,154.53 170,152.21 172.24,149.88 174.48,147.56 176.72,145.23 178.96,142.91 181.19,140.58 183.43,138.26 185.67,135.93 187.91,133.6 190.15,131.28 192.39,128.95 194.63,126.63 196.87,124.3 199.1,121.98 201.34,119.65 203.58,117.33 205.82,115 208.06,112.67 210.3,110.35 212.54,108.02 214.78,105.7 217.01,103.37 219.25,101.05 221.49,98.72 223.73,96.4 225.97,94.07 228.21,91.74 230.45,89.42 232.69,87.09 234.93,84.77 237.16,82.44 239.4,80.12 241.64,77.79 243.88,75.47 246.12,73.14 248.36,70.81 250.6,68.49 252.84,66.16 255.07,63.84 257.31,61.51 259.55,59.19 261.79,56.86 264.03,54.53 266.27,52.21" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="266.27,52.21 266.53,51.67 266.79,51.12 267.05,50.57 267.31,50.03 267.57,49.48 267.84,48.92 268.1,48.37 268.36,47.82 268.62,47.26 268.88,46.7 269.14,46.14 269.4,45.58 269.66,45.02 269.93,44.46 270.19,43.89 270.45,43.32 270.71,42.76 270.97,42.19 271.23,41.61 271.49,41.04 271.75,40.46 272.01,39.89 272.28,39.31 272.54,38.73 272.8,38.15 273.06,37.57 273.32,36.98 273.58,36.4 273.84,35.81 274.1,35.22 274.37,34.63 274.63,34.03 274.89,33.44 275.15,32.84 275.41,32.25 275.67,31.65 275.93,31.05 276.19,30.45 276.46,29.84 276.72,29.24 276.98,28.63 277.24,28.02 277.5,27.41 277.76,26.8 278.02,26.19 278.28,25.57 278.54,24.96 278.81,24.34 279.07,23.72 279.33,23.1 279.59,22.48 279.85,21.85 280.11,21.23 280.37,20.6 280.63,19.97 280.9,19.34 281.16,18.71 281.42,18.07 281.68,17.44 281.94,16.8" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="131.94" cy="191.74" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="266.27" cy="52.21" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="131.94" y1="145.23" x2="131.94" y2="191.74" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="266.27" y1="145.23" x2="266.27" y2="52.21" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="176.72" y1="52.21" x2="266.27" y2="52.21" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="176.72" y1="191.74" x2="131.94" y2="191.74" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="131.94" y1="142.23" x2="131.94" y2="148.23" stroke="#0f172a" stroke-width="1.2"/>
<text x="131.94" y="138.23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="266.27" y1="142.23" x2="266.27" y2="148.23" stroke="#0f172a" stroke-width="1.2"/>
<text x="266.27" y="160.23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="173.72" y1="52.21" x2="179.72" y2="52.21" stroke="#0f172a" stroke-width="1.2"/>
<text x="169.72" y="56.21" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<line x1="173.72" y1="191.74" x2="179.72" y2="191.74" stroke="#0f172a" stroke-width="1.2"/>
<text x="183.72" y="195.74" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<text x="230.45" y="108.02" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 2x</text>
</svg>
:::

::: exemple Trouver la partie affine

1. La continuité en −1 impose à la droite la valeur −2.
2. La continuité en 2 lui impose la valeur 2² = 4.
3. Sa pente vaut (4 − (−2))/(2 − (−1)) = 2 ; passant par (2 ; 4), elle a pour équation y = 2x.

:::

::: piege
**Erreur : exiger les deux côtés aux bornes.** Sur [2 ; 3], la partie entière vaut 2 puis 3 en x = 3 : E n'est pas continue à gauche en 3. Elle est continue sur [2 ; 3[, pas sur [2 ; 3] ; en 2, le seul côté droit suffit. E est continue **sur** [2 ; 3[, et pourtant discontinue **en** 2 : sur [2 ; 3[, on ne regarde pas ce qui se passe avant 2.
:::

::: propriete
Une fonction continue sur I est continue sur tout intervalle inclus dans I. Un polynôme est continu sur tout intervalle de ℝ ; une rationnelle, sur tout intervalle contenu dans son ensemble de définition.
:::

::: verifie À toi : le bon intervalle
La fonction x ↦ (2x + 3)/(x − 1) est-elle continue sur [−1 ; 0] ? Et sur [0 ; 2] ?

---

Elle est rationnelle, définie sauf en 1. [−1 ; 0] est inclus dans son ensemble de définition : elle y est continue. [0 ; 2] contient 1, où elle n'est pas définie : on ne peut pas l'y dire continue.
:::

::: retenir
Sur un intervalle : l'intérieur d'abord, puis le seul côté utile à chaque borne fermée.
:::

## 🎞️ Image d'un intervalle

Entre x = −2 et x = 1,
quelles valeurs prend x² ? Les bornes donnent 4 et 1 : est-ce pour autant [1 ; 4] ?

::: definition
L'image d'une partie A par f est l'ensemble f(A) = {f(x) ; x ∈ A}.
:::

::: propriete
(Théorème admis.) L'image d'un **intervalle** par une fonction **continue** est un intervalle.
:::

::: figure L'image de I = [−2 ; 1] par x ↦ x² se lit sur l'axe des ordonnées
<svg viewBox="0 0 330 225">
<title>La parabole y = x² sur l'intervalle I de −2 à 1 et son image f(I) portée par l'axe des ordonnées</title>
<line x1="30" y1="173.33" x2="300" y2="173.33" stroke="#0f172a" stroke-width="1.4"/>
<line x1="180" y1="205" x2="180" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="300,173.33 292,169.33 292,177.33" fill="#0f172a"/>
<polygon points="180,15 176,23 184,23" fill="#0f172a"/>
<polyline points="80,46.67 82.5,52.92 85,59.02 87.5,64.95 90,70.73 92.5,76.35 95,81.82 97.5,87.12 100,92.27 102.5,97.25 105,102.08 107.5,106.75 110,111.27 112.5,115.62 115,119.82 117.5,123.85 120,127.73 122.5,131.45 125,135.02 127.5,138.42 130,141.67 132.5,144.75 135,147.68 137.5,150.45 140,153.07 142.5,155.52 145,157.82 147.5,159.95 150,161.93 152.5,163.75 155,165.42 157.5,166.92 160,168.27 162.5,169.45 165,170.48 167.5,171.35 170,172.07 172.5,172.62 175,173.02 177.5,173.25 180,173.33 182.5,173.25 185,173.02 187.5,172.62 190,172.07 192.5,171.35 195,170.48 197.5,169.45 200,168.27 202.5,166.92 205,165.42 207.5,163.75 210,161.93 212.5,159.95 215,157.82 217.5,155.52 220,153.07 222.5,150.45 225,147.68 227.5,144.75 230,141.67" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="80" cy="46.67" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="230" cy="141.67" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="180" cy="173.33" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<line x1="80" y1="173.33" x2="80" y2="46.67" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="180" y1="46.67" x2="80" y2="46.67" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="230" y1="173.33" x2="230" y2="141.67" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="180" y1="141.67" x2="230" y2="141.67" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="80" y1="173.33" x2="230" y2="173.33" stroke="#15803d" stroke-width="5"/>
<line x1="180" y1="173.33" x2="180" y2="46.67" stroke="#1d4ed8" stroke-width="5"/>
<line x1="80" y1="170.33" x2="80" y2="176.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="80" y="188.33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text>
<line x1="230" y1="170.33" x2="230" y2="176.33" stroke="#0f172a" stroke-width="1.2"/>
<text x="230" y="188.33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="177" y1="141.67" x2="183" y2="141.67" stroke="#0f172a" stroke-width="1.2"/>
<text x="173" y="145.67" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="177" y1="46.67" x2="183" y2="46.67" stroke="#0f172a" stroke-width="1.2"/>
<text x="187" y="50.67" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<text x="130" y="190.33" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<text x="189" y="91" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f(I)</text>
</svg>
:::

L'intervalle vert I est sur l'axe des abscisses ; le segment bleu f(I) rassemble les hauteurs atteintes.

::: exemple L'image de [−2 ; 1] par f(x) = x²

1. f est décroissante sur [−2 ; 0] : on descend de f(−2) = 4 à f(0) = 0.
2. f est croissante sur [0 ; 1] : on remonte de 0 à f(1) = 1.
3. f est continue : elle atteint tout ce qui est entre 0 et 4, donc f([−2 ; 1]) = [0 ; 4].

:::

::: piege
**Erreur : prendre les images des deux bornes.** [1 ; 4] oublie que la courbe descend jusqu'à 0 entre les bornes. Il faut d'abord regarder les variations.
:::

::: methode
Découpe l'intervalle là où le sens de variation change. Sur un morceau [u ; v] : croissante donne [f(u) ; f(v)], décroissante donne [f(v) ; f(u)]. Réunis. Cas limite : si f est strictement monotone, une borne exclue donne une borne exclue. Sur un intervalle infini, on lit la courbe : x ↦ x² envoie [2 ; +∞[ sur [4 ; +∞[.
:::

::: verifie À toi : une fonction décroissante
Quelle est l'image de [−1 ; 2[ par x ↦ 1 − x³ ?

---

x ↦ x³ est croissante, donc x ↦ 1 − x³ est strictement décroissante et continue. L'ordre s'inverse : f(2) = −7 est exclue et f(−1) = 2 est prise. L'image est ]−7 ; 2].
:::

::: retenir
Variations d'abord, images ensuite ; la continuité assure que tout ce qui est entre est atteint.
:::

## 🎯 L'équation f(x) = k

L'équation x³ + x − 1 = 0 ne se résout avec aucune formule connue de toi.
A-t-elle pourtant une solution ?

::: propriete
(Théorème admis.) Soit f **continue** sur un intervalle I, a et b dans I avec a < b. Pour tout réel k compris entre f(a) et f(b), l'équation f(x) = k possède **au moins** une solution dans [a ; b].
:::

::: figure La courbe passe sous l'axe puis au-dessus : elle le traverse
<svg viewBox="0 0 320 235">
<title>La courbe de x³ + x − 1 passe de −1 à 1 entre 0 et 1 et coupe l'axe des abscisses en α</title>
<line x1="40" y1="125.34" x2="300" y2="125.34" stroke="#0f172a" stroke-width="1.4"/>
<line x1="67.86" y1="215" x2="67.86" y2="15" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="300,125.34 292,121.34 292,129.34" fill="#0f172a"/>
<polygon points="67.86,15 63.86,23 71.86,23" fill="#0f172a"/>
<polyline points="67.86,194.31 71.42,192.99 74.98,191.66 78.54,190.33 82.1,188.99 85.65,187.64 89.21,186.27 92.77,184.89 96.33,183.49 99.89,182.06 103.45,180.61 107.01,179.12 110.57,177.61 114.13,176.06 117.69,174.47 121.25,172.84 124.81,171.17 128.37,169.45 131.93,167.69 135.49,165.86 139.05,163.99 142.61,162.05 146.17,160.06 149.73,158 153.29,155.87 156.85,153.68 160.4,151.41 163.96,149.06 167.52,146.64 171.08,144.13 174.64,141.54 178.2,138.87 181.76,136.1 185.32,133.24 188.88,130.28 192.44,127.23 196,124.07 199.56,120.81 203.12,117.44 206.68,113.95 210.24,110.36 213.8,106.65 217.36,102.82 220.92,98.86 224.48,94.78 228.04,90.58 231.6,86.24 235.15,81.77 238.71,77.16 242.27,72.41 245.83,67.52 249.39,62.48 252.95,57.3 256.51,51.96 260.07,46.47 263.63,40.82 267.19,35.01 270.75,29.04 274.31,22.9 277.87,16.59 281.43,10.11" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="67.86" cy="194.31" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="253.57" cy="56.38" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="1.8"/>
<circle cx="194.58" cy="125.34" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.8"/>
<line x1="253.57" y1="125.34" x2="253.57" y2="56.38" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="67.86" y1="56.38" x2="253.57" y2="56.38" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="253.57" y1="122.34" x2="253.57" y2="128.34" stroke="#0f172a" stroke-width="1.2"/>
<text x="253.57" y="140.34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="64.86" y1="56.38" x2="70.86" y2="56.38" stroke="#0f172a" stroke-width="1.2"/>
<text x="60.86" y="60.38" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="64.86" y1="194.31" x2="70.86" y2="194.31" stroke="#0f172a" stroke-width="1.2"/>
<text x="60.86" y="198.31" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<text x="190.58" y="115.34" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text>
<text x="285.86" y="28.18" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
</svg>
:::

α est l'abscisse du point bleu, où C_f coupe l'axe : sa hauteur est k = 0.

::: exemple Prouver puis approcher la solution

1. f(x) = x³ + x − 1 est un polynôme, continu sur [0 ; 1].
2. f(0) = −1 et f(1) = 1 : 0 est entre les deux, donc f(x) = 0 a au moins une solution α dans [0 ; 1].
3. Milieux successifs : f(0,5) < 0 donc α ∈ [0,5 ; 1] ; f(0,75) > 0 donc α ∈ [0,5 ; 0,75].
4. Balayage : f(0,6) = −0,184 et f(0,7) = 0,043, donc 0,6 < α < 0,7. À 0,1 près, 0,6 est la valeur approchée de α **par défaut**, 0,7 celle **par excès**.

:::

::: piege
**Erreur : conclure qu'il n'y a pas de solution.** Pour x² = 1 sur [−2 ; 2], k = 1 n'est pas entre f(−2) = 4 et f(2) = 4, et pourtant −1 et 1 sont solutions. Le théorème donne une condition suffisante, pas nécessaire.
:::

::: methode
Vérifie la continuité, calcule f(a) et f(b), place k. Pour approcher, garde à chaque étape la moitié (ou le pas) où f(x) − k change de signe. Pour un polynôme de degré 3, trois intervalles sans point commun avec changement de signe donnent exactement trois solutions.
:::

::: verifie À toi : un seul pas
On admet que x³ + x − 3 = 0 a une seule solution α, située dans [1 ; 2]. Dans quelle moitié de cet intervalle est-elle ?

---

On pose h(x) = x³ + x − 3 : h(1) = −1, h(1,5) = 1,875. h est continue et change de signe sur [1 ; 1,5] : une solution s'y trouve, et c'est α puisqu'elle est seule.
:::

::: retenir
f continue et k entre f(a) et f(b) : au moins une solution dans [a ; b].
:::

> 🏆 Tu sais prouver qu'une courbe ne saute pas et qu'elle passe par une hauteur donnée. Au chapitre suivant, on regardera où elle va : les limites.
