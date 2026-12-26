# ⚔️ Fonctions circulaires — apprivoiser les phénomènes qui recommencent

> 💡 «Ce qui tourne ou vibre repasse par les mêmes valeurs : étudie un seul motif, puis recopie-le.»

Courant alternatif, piston, corde qui vibre : ces grandeurs reviennent sans cesse sur leurs pas. Les fonctions sinus et cosinus les décrivent, x étant un réel (un angle en radians). Six notions, chacune vérifiée sur place.

## 🔁 Réduire le domaine d'étude

Une manivelle de longueur 1 dm tourne ; quand elle a tourné de x radians, son extrémité est à la hauteur sin x (en dm). Après un tour complet, elle revient au même endroit.
Faut-il vraiment étudier le sinus sur ℝ tout entier ?

::: definition
Les fonctions sinus et cosinus sont définies sur ℝ et **périodiques de période 2π** : sin(x + 2π) = sin x et cos(x + 2π) = cos x.
Le sinus est **impair** : sin(−x) = −sin x. Le cosinus est **pair** : cos(−x) = cos x.
:::

::: figure La courbe du sinus se répète tous les 2π ; le motif épais, sur [−π, π], est symétrique par rapport à O
<svg viewBox="0 0 380 170"><title>Courbe du sinus sur [−2π, 2π]</title><path d="M24 86.1 H366 M194.0 154 V16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M372 86.1 l-8 -4 l0 8 z M194.0 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="368.0" y="78.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="203.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="30.00,86.14 31.37,83.90 32.73,81.67 34.10,79.45 35.47,77.25 36.83,75.07 38.20,72.92 39.57,70.81 40.93,68.75 42.30,66.73 43.67,64.76 45.03,62.85 46.40,61.01 47.77,59.23 49.13,57.53 50.50,55.90 51.87,54.36 53.23,52.91 54.60,51.55 55.97,50.28 57.33,49.11 58.70,48.04 60.07,47.08 61.43,46.22 62.80,45.47 64.17,44.84 65.53,44.31 66.90,43.91 68.27,43.61 69.63,43.44 71.00,43.38 72.37,43.44 73.73,43.61 75.10,43.91 76.47,44.31 77.83,44.84 79.20,45.47 80.57,46.22 81.93,47.08 83.30,48.04 84.67,49.11 86.03,50.28 87.40,51.55 88.77,52.91 90.13,54.36 91.50,55.90 92.87,57.53 94.23,59.23 95.60,61.01 96.97,62.85 98.33,64.76 99.70,66.73 101.07,68.75 102.43,70.81 103.80,72.92 105.17,75.07 106.53,77.25 107.90,79.45 109.27,81.67 110.63,83.90 112.00,86.14 113.37,88.38 114.73,90.61 116.10,92.83 117.47,95.03 118.83,97.20 120.20,99.35 121.57,101.46 122.93,103.53 124.30,105.55 125.67,107.52 127.03,109.43 128.40,111.27 129.77,113.05 131.13,114.75 132.50,116.37 133.87,117.91 135.23,119.37 136.60,120.73 137.97,122.00 139.33,123.17 140.70,124.24 142.07,125.20 143.43,126.06 144.80,126.80 146.17,127.44 147.53,127.96 148.90,128.37 150.27,128.66 151.63,128.84 153.00,128.90 154.37,128.84 155.73,128.66 157.10,128.37 158.47,127.96 159.83,127.44 161.20,126.80 162.57,126.06 163.93,125.20 165.30,124.24 166.67,123.17 168.03,122.00 169.40,120.73 170.77,119.37 172.13,117.91 173.50,116.37 174.87,114.75 176.23,113.05 177.60,111.27 178.97,109.43 180.33,107.52 181.70,105.55 183.07,103.53 184.43,101.46 185.80,99.35 187.17,97.20 188.53,95.03 189.90,92.83 191.27,90.61 192.63,88.38 194.00,86.14 195.37,83.90 196.73,81.67 198.10,79.45 199.47,77.25 200.83,75.07 202.20,72.92 203.57,70.81 204.93,68.75 206.30,66.73 207.67,64.76 209.03,62.85 210.40,61.01 211.77,59.23 213.13,57.53 214.50,55.90 215.87,54.36 217.23,52.91 218.60,51.55 219.97,50.28 221.33,49.11 222.70,48.04 224.07,47.08 225.43,46.22 226.80,45.47 228.17,44.84 229.53,44.31 230.90,43.91 232.27,43.61 233.63,43.44 235.00,43.38 236.37,43.44 237.73,43.61 239.10,43.91 240.47,44.31 241.83,44.84 243.20,45.47 244.57,46.22 245.93,47.08 247.30,48.04 248.67,49.11 250.03,50.28 251.40,51.55 252.77,52.91 254.13,54.36 255.50,55.90 256.87,57.53 258.23,59.23 259.60,61.01 260.97,62.85 262.33,64.76 263.70,66.73 265.07,68.75 266.43,70.81 267.80,72.92 269.17,75.07 270.53,77.25 271.90,79.45 273.27,81.67 274.63,83.90 276.00,86.14 277.37,88.38 278.73,90.61 280.10,92.83 281.47,95.03 282.83,97.20 284.20,99.35 285.57,101.46 286.93,103.53 288.30,105.55 289.67,107.52 291.03,109.43 292.40,111.27 293.77,113.05 295.13,114.75 296.50,116.37 297.87,117.91 299.23,119.37 300.60,120.73 301.97,122.00 303.33,123.17 304.70,124.24 306.07,125.20 307.43,126.06 308.80,126.80 310.17,127.44 311.53,127.96 312.90,128.37 314.27,128.66 315.63,128.84 317.00,128.90 318.37,128.84 319.73,128.66 321.10,128.37 322.47,127.96 323.83,127.44 325.20,126.80 326.57,126.06 327.93,125.20 329.30,124.24 330.67,123.17 332.03,122.00 333.40,120.73 334.77,119.37 336.13,117.91 337.50,116.37 338.87,114.75 340.23,113.05 341.60,111.27 342.97,109.43 344.33,107.52 345.70,105.55 347.07,103.53 348.43,101.46 349.80,99.35 351.17,97.20 352.53,95.03 353.90,92.83 355.27,90.61 356.63,88.38 358.00,86.14" fill="none" stroke="#94a3b8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polyline points="112.00,86.14 113.03,87.82 114.05,89.49 115.07,91.16 116.10,92.83 117.12,94.48 118.15,96.12 119.17,97.74 120.20,99.35 121.23,100.94 122.25,102.50 123.27,104.04 124.30,105.55 125.33,107.03 126.35,108.48 127.38,109.89 128.40,111.27 129.43,112.61 130.45,113.91 131.47,115.16 132.50,116.37 133.53,117.54 134.55,118.65 135.57,119.72 136.60,120.73 137.62,121.69 138.65,122.60 139.68,123.44 140.70,124.24 141.73,124.97 142.75,125.64 143.77,126.25 144.80,126.80 145.82,127.29 146.85,127.72 147.88,128.07 148.90,128.37 149.93,128.60 150.95,128.76 151.97,128.86 153.00,128.90 154.03,128.86 155.05,128.76 156.07,128.60 157.10,128.37 158.12,128.07 159.15,127.72 160.17,127.29 161.20,126.80 162.22,126.25 163.25,125.64 164.28,124.97 165.30,124.24 166.33,123.44 167.35,122.60 168.38,121.69 169.40,120.73 170.43,119.72 171.45,118.65 172.47,117.54 173.50,116.37 174.53,115.16 175.55,113.91 176.57,112.61 177.60,111.27 178.62,109.89 179.65,108.48 180.67,107.03 181.70,105.55 182.72,104.04 183.75,102.50 184.78,100.94 185.80,99.35 186.83,97.74 187.85,96.12 188.88,94.48 189.90,92.83 190.93,91.16 191.95,89.49 192.97,87.82 194.00,86.14 195.03,84.46 196.05,82.78 197.08,81.11 198.10,79.45 199.12,77.80 200.15,76.16 201.17,74.53 202.20,72.92 203.23,71.34 204.25,69.77 205.27,68.24 206.30,66.73 207.32,65.25 208.35,63.80 209.38,62.38 210.40,61.01 211.42,59.67 212.45,58.37 213.48,57.11 214.50,55.90 215.53,54.74 216.55,53.62 217.58,52.56 218.60,51.55 219.62,50.59 220.65,49.68 221.67,48.83 222.70,48.04 223.72,47.31 224.75,46.63 225.77,46.02 226.80,45.47 227.83,44.98 228.85,44.56 229.88,44.20 230.90,43.91 231.92,43.68 232.95,43.51 233.97,43.41 235.00,43.38 236.03,43.41 237.05,43.51 238.08,43.68 239.10,43.91 240.12,44.20 241.15,44.56 242.17,44.98 243.20,45.47 244.23,46.02 245.25,46.63 246.28,47.31 247.30,48.04 248.32,48.83 249.35,49.68 250.38,50.59 251.40,51.55 252.42,52.56 253.45,53.62 254.48,54.74 255.50,55.90 256.52,57.11 257.55,58.37 258.58,59.67 259.60,61.01 260.62,62.38 261.65,63.80 262.68,65.25 263.70,66.73 264.73,68.24 265.75,69.77 266.77,71.34 267.80,72.92 268.83,74.53 269.85,76.16 270.88,77.80 271.90,79.45 272.92,81.11 273.95,82.78 274.98,84.46 276.00,86.14" fill="none" stroke="#0f6e56" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M30.0 83.1 v6" stroke="#0f172a" stroke-width="1.2"/><text x="30.0" y="101.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2π</text><path d="M112.0 83.1 v6" stroke="#0f172a" stroke-width="1.2"/><text x="123.0" y="79.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text><path d="M276.0 83.1 v6" stroke="#0f172a" stroke-width="1.2"/><text x="284.0" y="79.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text><path d="M358.0 83.1 v6" stroke="#0f172a" stroke-width="1.2"/><text x="366.0" y="101.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text><path d="M191.0 43.4 h6" stroke="#0f172a" stroke-width="1.2"/><text x="187.0" y="47.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><path d="M191.0 128.9 h6" stroke="#0f172a" stroke-width="1.2"/><text x="201.0" y="132.9" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text></svg>
:::

La courbe entière s'obtient en faisant glisser le motif épais de 2π vers la droite ou vers la gauche : M(x ; sin x) et M'(x + 2π ; sin x) sont tous deux sur la courbe.

::: exemple Jusqu'où réduire l'étude du cosinus ?

1. La période 2π permet de n'étudier cos que sur un intervalle de longueur 2π : on prend [−π, π], centré en 0.
2. Le cosinus est pair : la courbe est symétrique par rapport à (Oy). Il suffit donc d'étudier [0, π].
3. On trace sur [0, π], on complète par symétrie, puis par les translations de vecteurs 2kπ i⃗, k entier relatif.

:::

::: piege
**Erreur : compléter la courbe du sinus par symétrie par rapport à (Oy).** Elle tente parce que c'est le geste du cosinus. Le sinus est impair : sa courbe est symétrique par rapport à l'origine O.
:::

::: methode
1. Prendre un intervalle d'une période, centré en 0.
2. Utiliser la parité pour ne garder que sa moitié positive.
3. Reconstruire : symétrie d'abord, translations ensuite.
:::

Cas limite : tout intervalle de longueur 2π convient pour une période, par exemple [π, 3π] ; mais la parité relie x et −x, elle demande un intervalle centré en 0.

::: verifie À toi : une autre portion
Tu connais la courbe du sinus sur [0, π]. Comment obtenir la portion située sur [−2π, −π] ?

---

L'intervalle [−2π, −π] est [0, π] décalé de 2π vers la gauche. On translate la portion connue du vecteur −2π i⃗, sans calcul.
:::

::: retenir
Sinus : impair ; cosinus : pair ; les deux : période 2π. Étude sur [0, π].
:::

## ⚡ Dériver et calculer des limites

La charge d'un circuit oscillant est q(t) = sin 5t. Juste après l'instant 0, on veut connaître le rapport q(t)/t.
Vers quel nombre tend sin 5t / t quand t tend vers 0 ?

::: propriete Rappel : les dérivées
Pour a ≠ 0, les fonctions x ↦ sin(ax + b) et x ↦ cos(ax + b) sont dérivables sur ℝ :
- (sin(ax + b))' = a cos(ax + b) ;
- (cos(ax + b))' = −a sin(ax + b).

Et lim x→0 sin x / x = 1.
:::

| t | 0,1 | 0,01 | 0,001 |
| --- | --- | --- | --- |
| sin 5t / t | 4,794 | 4,998 | 5,000 |

Les valeurs s'approchent de 5, le coefficient de t, et non de 1.

::: exemple Trois limites et une dérivée

1. sin 5t / t = 5 × (sin 5t)/(5t) ; 5t tend vers 0, donc la limite vaut 5 × 1 = 5.
2. sin 3t / sin 7t = (sin 3t / t) / (sin 7t / t) : la limite vaut 3/7.
3. cos t / (t − π/2) = (cos t − cos(π/2)) / (t − π/2) : c'est un taux d'accroissement. Sa limite en π/2 est le nombre dérivé du cosinus, −sin(π/2) = −1.
4. h(x) = cos((π − 3x)/2) : ici a = −3/2, donc h'(x) = (3/2) sin((π − 3x)/2).

:::

::: piege
**Erreur : écrire lim t→0 sin 5t / t = 1.** Elle tente parce qu'on reconnaît « sinus sur t ». La limite vaut 1 quand le dénominateur est exactement l'angle : sin 5t / (5t).
:::

::: methode
1. Pour une dérivée, repérer a, le coefficient de x, avec son signe.
2. Pour une limite en 0, faire apparaître sin X / X avec le même X en haut et en bas.
3. En un autre point, reconnaître un taux d'accroissement et dériver.
:::

Cas limite : sin αt / sin βt tend vers α/β quand t tend vers 0, pour α et β non nuls.

::: verifie À toi : une limite et une dérivée
Calculer lim t→0 sin 2t / (3t), puis la dérivée de x ↦ cos(4 − x).

---

sin 2t / (3t) = (2/3) × sin 2t / (2t), qui tend vers 2/3. Pour cos(4 − x), a = −1 : la dérivée est −(−1) sin(4 − x) = sin(4 − x).
:::

::: retenir
Le coefficient de x sort en facteur dans la dérivée comme dans la limite.
:::

## 📈 Les courbes du sinus et du cosinus

Sur [0, π], le sinus part de 0 et revient à 0, le cosinus part de 1 et finit à −1.
Comment tracer les deux courbes avec précision, sans calculer des dizaines de points ?

::: propriete
(sin x)' = cos x et (cos x)' = −sin x. Sur [0, π] : le sinus croît sur [0, π/2] puis décroît sur [π/2, π] ; le cosinus décroît de 1 à −1.
:::

| x | 0 | π/2 | π |
| --- | --- | --- | --- |
| sin x | 0 | 1 | 0 |
| cos x | 1 | 0 | −1 |

Au-delà de π, la période et la parité donnent la suite : sin x = −sin(2π − x) et cos x = cos(2π − x). Ainsi sin(3π/2) = −sin(π/2) = −1 et cos(3π/2) = cos(π/2) = 0.

| x | 0 | | π/2 | | π | | 3π/2 | | 2π |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sin x | 0 | + | 1 | + | 0 | − | −1 | − | 0 |
| cos x | 1 | + | 0 | − | −1 | − | 0 | + | 1 |

::: figure La flèche, de vecteur (π/2) i⃗, envoie le sommet de la courbe C du cosinus sur un sommet de la courbe S du sinus
<svg viewBox="0 0 380 190"><title>Courbes C du cosinus et S du sinus</title><path d="M24 99.5 H366 M123.7 174 V16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M372 99.5 l-8 -4 l0 8 z M123.7 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="368.0" y="91.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="132.7" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="30.00,143.85 32.05,143.74 34.10,143.43 36.15,142.91 38.20,142.18 40.25,141.26 42.30,140.13 44.35,138.82 46.40,137.32 48.45,135.64 50.50,133.79 52.55,131.78 54.60,129.61 56.65,127.31 58.70,124.87 60.75,122.32 62.80,119.65 64.85,116.90 66.90,114.05 68.95,111.15 71.00,108.18 73.05,105.18 75.10,102.15 77.15,99.10 79.20,96.06 81.25,93.04 83.30,90.04 85.35,87.09 87.40,84.20 89.45,81.38 91.50,78.65 93.55,76.02 95.60,73.50 97.65,71.10 99.70,68.83 101.75,66.71 103.80,64.74 105.85,62.94 107.90,61.31 109.95,59.86 112.00,58.60 114.05,57.54 116.10,56.67 118.15,56.00 120.20,55.54 122.25,55.28 124.30,55.24 126.35,55.40 128.40,55.78 130.45,56.36 132.50,57.14 134.55,58.12 136.60,59.30 138.65,60.67 140.70,62.22 142.75,63.95 144.80,65.85 146.85,67.90 148.90,70.11 150.95,72.45 153.00,74.92 155.05,77.51 157.10,80.20 159.15,82.99 161.20,85.85 163.25,88.77 165.30,91.75 167.35,94.76 169.40,97.80 171.45,100.84 173.50,103.88 175.55,106.90 177.60,109.88 179.65,112.82 181.70,115.69 183.75,118.48 185.80,121.19 187.85,123.79 189.90,126.28 191.95,128.64 194.00,130.87 196.05,132.95 198.10,134.87 200.15,136.62 202.20,138.20 204.25,139.59 206.30,140.80 208.35,141.81 210.40,142.62 212.45,143.23 214.50,143.63 216.55,143.83 218.60,143.81 220.65,143.59 222.70,143.16 224.75,142.52 226.80,141.68 228.85,140.64 230.90,139.40 232.95,137.98 235.00,136.38 237.05,134.60 239.10,132.66 241.15,130.56 243.20,128.31 245.25,125.93 247.30,123.43 249.35,120.81 251.40,118.09 253.45,115.28 255.50,112.40 257.55,109.46 259.60,106.47 261.65,103.45 263.70,100.41 265.75,97.36 267.80,94.33 269.85,91.32 271.90,88.35 273.95,85.43 276.00,82.58 278.05,79.81 280.10,77.13 282.15,74.56 284.20,72.11 286.25,69.78 288.30,67.60 290.35,65.57 292.40,63.69 294.45,61.99 296.50,60.46 298.55,59.12 300.60,57.97 302.65,57.01 304.70,56.26 306.75,55.71 308.80,55.37 310.85,55.23 312.90,55.31 314.95,55.59 317.00,56.08 319.05,56.78 321.10,57.68 323.15,58.77 325.20,60.06 327.25,61.53 329.30,63.19 331.35,65.01 333.40,67.00 335.45,69.14 337.50,71.43 339.55,73.85 341.60,76.39 343.65,79.04 345.70,81.78 347.75,84.61 349.80,87.51 351.85,90.47 353.90,93.47 355.95,96.50 358.00,99.54" fill="none" stroke="#d97706" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="30.00,99.54 32.05,102.58 34.10,105.61 36.15,108.61 38.20,111.57 40.25,114.47 42.30,117.29 44.35,120.04 46.40,122.69 48.45,125.23 50.50,127.65 52.55,129.93 54.60,132.07 56.65,134.06 58.70,135.89 60.75,137.54 62.80,139.02 64.85,140.30 66.90,141.40 68.95,142.30 71.00,142.99 73.05,143.49 75.10,143.77 77.15,143.84 79.20,143.71 81.25,143.37 83.30,142.82 85.35,142.06 87.40,141.11 89.45,139.96 91.50,138.61 93.55,137.09 95.60,135.38 97.65,133.51 99.70,131.48 101.75,129.29 103.80,126.97 105.85,124.51 107.90,121.94 109.95,119.27 112.00,116.49 114.05,113.64 116.10,110.73 118.15,107.76 120.20,104.75 122.25,101.71 124.30,98.67 126.35,95.63 128.40,92.61 130.45,89.62 132.50,86.68 134.55,83.80 136.60,80.99 138.65,78.27 140.70,75.65 142.75,73.14 144.80,70.76 146.85,68.52 148.90,66.42 150.95,64.48 153.00,62.70 155.05,61.09 157.10,59.67 159.15,58.44 161.20,57.40 163.25,56.56 165.30,55.92 167.35,55.49 169.40,55.26 171.45,55.25 173.50,55.44 175.55,55.85 177.60,56.45 179.65,57.27 181.70,58.28 183.75,59.48 185.80,60.88 187.85,62.46 189.90,64.21 191.95,66.13 194.00,68.21 196.05,70.43 198.10,72.80 200.15,75.29 202.20,77.89 204.25,80.59 206.30,83.39 208.35,86.26 210.40,89.20 212.45,92.18 214.50,95.20 216.55,98.23 218.60,101.28 220.65,104.31 222.70,107.33 224.75,110.30 226.80,113.23 228.85,116.09 230.90,118.87 232.95,121.57 235.00,124.15 237.05,126.63 239.10,128.97 241.15,131.17 243.20,133.23 245.25,135.13 247.30,136.86 249.35,138.41 251.40,139.78 253.45,140.95 255.50,141.94 257.55,142.72 259.60,143.30 261.65,143.67 263.70,143.84 265.75,143.79 267.80,143.54 269.85,143.08 271.90,142.41 273.95,141.54 276.00,140.47 278.05,139.21 280.10,137.76 282.15,136.14 284.20,134.33 286.25,132.37 288.30,130.25 290.35,127.98 292.40,125.58 294.45,123.06 296.50,120.42 298.55,117.69 300.60,114.87 302.65,111.98 304.70,109.03 306.75,106.04 308.80,103.01 310.85,99.97 312.90,96.93 314.95,93.90 317.00,90.89 319.05,87.93 321.10,85.02 323.15,82.18 325.20,79.42 327.25,76.76 329.30,74.20 331.35,71.77 333.40,69.46 335.45,67.30 337.50,65.29 339.55,63.44 341.60,61.76 343.65,60.26 345.70,58.94 347.75,57.82 349.80,56.89 351.85,56.17 353.90,55.65 355.95,55.34 358.00,55.23" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M30.0 96.5 v6" stroke="#0f172a" stroke-width="1.2"/><text x="20.0" y="114.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text><path d="M217.4 96.5 v6" stroke="#0f172a" stroke-width="1.2"/><text x="210.4" y="114.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text><path d="M311.1 96.5 v6" stroke="#0f172a" stroke-width="1.2"/><text x="321.1" y="114.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text><path d="M120.7 143.8 h6" stroke="#0f172a" stroke-width="1.2"/><text x="116.7" y="147.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="123.7" y1="55.2" x2="170.6" y2="55.2" stroke="#0f172a" stroke-width="1.6"/><path d="M171.6 55.2 l-8 -4 l0 8 z" fill="#0f172a"/><circle cx="123.7" cy="55.2" r="3.8" fill="#0f172a"/><circle cx="170.6" cy="55.2" r="3.8" fill="#0f172a"/><text x="147.1" y="43.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text><text x="311.1" y="46.0" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="95.6" y="157.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

Toute la courbe C, déplacée de π/2 vers la droite, recouvre la courbe S : S est l'image de C par la translation de vecteur (π/2) i⃗. Cela traduit l'égalité sin(x + π/2) = cos x, admise ici pour tout réel x.

::: exemple Tangentes remarquables

1. Sinus en O : sin 0 = 0 et cos 0 = 1, la tangente est y = x.
2. Sinus en π/2 : cos(π/2) = 0, la tangente est horizontale, y = 1.
3. Sinus en π : sin π = 0 et cos π = −1, la tangente est y = −x + π.
4. Cosinus en π/2 : cos(π/2) = 0 et −sin(π/2) = −1, la tangente est y = −x + π/2.

:::

::: piege
**Erreur : croire que la courbe de x ↦ sin(x + k) est celle du sinus translatée de k i⃗.** Elle tente parce qu'on lit « + k ». La courbe est translatée de −k i⃗ : en x = −k, on retrouve la valeur sin 0.
:::

::: methode
1. Placer les points des abscisses 0, π/2 et π avec leurs tangentes.
2. Tracer l'arc, puis compléter par la parité sur [−π, 0].
3. Recopier le motif par les translations de vecteurs 2kπ i⃗.
:::

Cas limite : avec k = 2π, la courbe de sin(x + 2π) est celle du sinus : la translation la superpose à elle-même.

::: verifie À toi : une tangente plus loin
Donner sans refaire d'étude la tangente à la courbe du sinus au point d'abscisse 3π.

---

sin 3π = 0 et cos 3π = cos π = −1. La tangente est y = −(x − 3π), soit y = −x + 3π.
:::

::: retenir
y = sin(x + k) : on translate la courbe du sinus de −k i⃗ ; en particulier cos x = sin(x + π/2).
:::

## 🧭 Étudier sin(ax + b) et cos(ax + b)

Un capteur délivre g(x) = sin(2x − π/6). La courbe ressemble à celle du sinus, mais elle est resserrée et décalée.
Sur quel intervalle l'étudier, et où atteint-elle ses extremums ?

::: propriete
Pour a ≠ 0, x ↦ sin(ax + b) et x ↦ cos(ax + b) ont pour période 2π/|a|. On les étudie sur un intervalle de longueur 2π/|a|, puis on translate.
:::

::: figure La courbe de g : le motif épais sur [0, π] se répète, et ses extremums sont en π/3 et 5π/6
<svg viewBox="0 0 380 200"><title>Courbe de g sur [0, 2π]</title><path d="M24 101.6 H366 M55.6 184 V16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M372 101.6 l-8 -4 l0 8 z M55.6 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="368.0" y="93.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="64.6" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="202.16,127.23 203.08,125.47 203.99,123.67 204.91,121.83 205.82,119.96 206.74,118.07 207.66,116.15 208.57,114.20 209.49,112.24 210.40,110.26 211.32,108.27 212.23,106.26 213.15,104.25 214.07,102.24 214.98,100.22 215.90,98.21 216.81,96.20 217.73,94.20 218.64,92.21 219.56,90.24 220.48,88.28 221.39,86.34 222.31,84.43 223.22,82.54 224.14,80.69 225.05,78.86 225.97,77.07 226.89,75.32 227.80,73.61 228.72,71.94 229.63,70.32 230.55,68.74 231.46,67.22 232.38,65.75 233.29,64.33 234.21,62.97 235.13,61.67 236.04,60.44 236.96,59.26 237.87,58.15 238.79,57.11 239.70,56.14 240.62,55.23 241.54,54.40 242.45,53.64 243.37,52.96 244.28,52.35 245.20,51.81 246.11,51.36 247.03,50.97 247.95,50.67 248.86,50.45 249.78,50.30 250.69,50.24 251.61,50.25 252.52,50.34 253.44,50.51 254.36,50.76 255.27,51.09 256.19,51.50 257.10,51.98 258.02,52.54 258.93,53.18 259.85,53.89 260.77,54.67 261.68,55.53 262.60,56.45 263.51,57.45 264.43,58.51 265.34,59.65 266.26,60.84 267.18,62.10 268.09,63.42 269.01,64.80 269.92,66.23 270.84,67.72 271.75,69.26 272.67,70.85 273.59,72.49 274.50,74.17 275.42,75.90 276.33,77.67 277.25,79.47 278.16,81.30 279.08,83.17 280.00,85.07 280.91,86.99 281.83,88.93 282.74,90.89 283.66,92.87 284.57,94.87 285.49,96.87 286.41,98.88 287.32,100.89 288.24,102.91 289.15,104.92 290.07,106.93 290.98,108.93 291.90,110.92 292.82,112.90 293.73,114.85 294.65,116.79 295.56,118.70 296.48,120.59 297.39,122.45 298.31,124.27 299.23,126.06 300.14,127.81 301.06,129.52 301.97,131.19 302.89,132.82 303.80,134.39 304.72,135.92 305.64,137.39 306.55,138.80 307.47,140.16 308.38,141.46 309.30,142.70 310.21,143.87 311.13,144.98 312.04,146.02 312.96,147.00 313.88,147.90 314.79,148.73 315.71,149.49 316.62,150.18 317.54,150.79 318.45,151.32 319.37,151.78 320.29,152.16 321.20,152.46 322.12,152.68 323.03,152.83 323.95,152.90 324.86,152.88 325.78,152.79 326.70,152.62 327.61,152.37 328.53,152.04 329.44,151.63 330.36,151.15 331.27,150.59 332.19,149.96 333.11,149.25 334.02,148.46 334.94,147.61 335.85,146.68 336.77,145.68 337.68,144.62 338.60,143.49 339.52,142.29 340.43,141.03 341.35,139.71 342.26,138.34 343.18,136.90 344.09,135.41 345.01,133.87 345.93,132.28 346.84,130.64 347.76,128.96 348.67,127.23" fill="none" stroke="#94a3b8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polyline points="55.65,127.23 56.57,125.47 57.48,123.67 58.40,121.83 59.31,119.96 60.23,118.07 61.14,116.15 62.06,114.20 62.98,112.24 63.89,110.26 64.81,108.27 65.72,106.26 66.64,104.25 67.55,102.24 68.47,100.22 69.39,98.21 70.30,96.20 71.22,94.20 72.13,92.21 73.05,90.24 73.96,88.28 74.88,86.34 75.80,84.43 76.71,82.54 77.63,80.69 78.54,78.86 79.46,77.07 80.37,75.32 81.29,73.61 82.21,71.94 83.12,70.32 84.04,68.74 84.95,67.22 85.87,65.75 86.78,64.33 87.70,62.97 88.61,61.67 89.53,60.44 90.45,59.26 91.36,58.15 92.28,57.11 93.19,56.14 94.11,55.23 95.02,54.40 95.94,53.64 96.86,52.96 97.77,52.35 98.69,51.81 99.60,51.36 100.52,50.97 101.43,50.67 102.35,50.45 103.27,50.30 104.18,50.24 105.10,50.25 106.01,50.34 106.93,50.51 107.84,50.76 108.76,51.09 109.68,51.50 110.59,51.98 111.51,52.54 112.42,53.18 113.34,53.89 114.25,54.67 115.17,55.53 116.09,56.45 117.00,57.45 117.92,58.51 118.83,59.65 119.75,60.84 120.66,62.10 121.58,63.42 122.50,64.80 123.41,66.23 124.33,67.72 125.24,69.26 126.16,70.85 127.07,72.49 127.99,74.17 128.91,75.90 129.82,77.67 130.74,79.47 131.65,81.30 132.57,83.17 133.48,85.07 134.40,86.99 135.32,88.93 136.23,90.89 137.15,92.87 138.06,94.87 138.98,96.87 139.89,98.88 140.81,100.89 141.73,102.91 142.64,104.92 143.56,106.93 144.47,108.93 145.39,110.92 146.30,112.90 147.22,114.85 148.14,116.79 149.05,118.70 149.97,120.59 150.88,122.45 151.80,124.27 152.71,126.06 153.63,127.81 154.55,129.52 155.46,131.19 156.38,132.82 157.29,134.39 158.21,135.92 159.12,137.39 160.04,138.80 160.95,140.16 161.87,141.46 162.79,142.70 163.70,143.87 164.62,144.98 165.53,146.02 166.45,147.00 167.36,147.90 168.28,148.73 169.20,149.49 170.11,150.18 171.03,150.79 171.94,151.32 172.86,151.78 173.77,152.16 174.69,152.46 175.61,152.68 176.52,152.83 177.44,152.90 178.35,152.88 179.27,152.79 180.18,152.62 181.10,152.37 182.02,152.04 182.93,151.63 183.85,151.15 184.76,150.59 185.68,149.96 186.59,149.25 187.51,148.46 188.43,147.61 189.34,146.68 190.26,145.68 191.17,144.62 192.09,143.49 193.00,142.29 193.92,141.03 194.84,139.71 195.75,138.34 196.67,136.90 197.58,135.41 198.50,133.87 199.41,132.28 200.33,130.64 201.25,128.96 202.16,127.23" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><line x1="104.5" y1="101.6" x2="104.5" y2="50.2" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="177.7" y1="101.6" x2="177.7" y2="152.9" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><circle cx="55.6" cy="127.2" r="3.8" fill="#0f172a"/><circle cx="104.5" cy="50.2" r="3.8" fill="#0f172a"/><circle cx="177.7" cy="152.9" r="3.8" fill="#0f172a"/><circle cx="202.2" cy="127.2" r="3.8" fill="#0f172a"/><path d="M104.5 98.6 v6" stroke="#0f172a" stroke-width="1.2"/><text x="104.5" y="116.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/3</text><path d="M177.7 98.6 v6" stroke="#0f172a" stroke-width="1.2"/><text x="177.7" y="94.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5π/6</text><path d="M202.2 98.6 v6" stroke="#0f172a" stroke-width="1.2"/><text x="210.2" y="94.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text><path d="M348.7 98.6 v6" stroke="#0f172a" stroke-width="1.2"/><text x="348.7" y="116.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text><path d="M52.6 50.2 h6" stroke="#0f172a" stroke-width="1.2"/><text x="48.6" y="54.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><path d="M52.6 152.9 h6" stroke="#0f172a" stroke-width="1.2"/><text x="48.6" y="156.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text></svg>
:::

Le motif épais occupe une longueur π, la moitié de la période du sinus, car x est multiplié par 2.

::: exemple Le capteur g(x) = sin(2x − π/6)

1. La période vaut 2π/2 = π : on étudie g sur [0, π].
2. g'(x) = 2 cos(2x − π/6). On pose X = 2x − π/6 : quand x décrit [0, π], X décrit [−π/6, 11π/6].
3. Dans cet intervalle, cos X = 0 pour X = π/2 et X = 3π/2, c'est-à-dire x = π/3 et x = 5π/6.
4. cos X est positif, puis négatif, puis positif : g croît de −1/2 à 1, décroît de 1 à −1, puis croît de −1 à −1/2.
5. La courbe entière s'obtient par les translations de vecteurs kπ i⃗.

| x | 0 | | π/3 | | 5π/6 | | π |
| --- | --- | --- | --- | --- | --- | --- | --- |
| g'(x) | | + | 0 | − | 0 | + | |
| g(x) | −1/2 | ↗ | 1 | ↘ | −1 | ↗ | −1/2 |

:::

::: piege
**Erreur : annoncer un extremum en x = π/2 parce que cos(π/2) = 0.** Elle tente parce que la valeur vient vite. C'est X = 2x − π/6 qui vaut π/2, donc x = π/3.
:::

::: methode
1. Calculer la période, choisir un intervalle de cette longueur.
2. Dériver, poser X = ax + b et encadrer X.
3. Lire les zéros et le signe en X sur la courbe du sinus ou du cosinus, revenir à x, dresser le tableau.
4. Tracer un motif, puis le translater.
:::

Cas limite : si a est négatif, X décroît quand x croît, et l'encadrement de X se renverse ; la période reste 2π/|a|.

::: verifie À toi : f(x) = cos 2x
Donner le sens de variation de f(x) = cos 2x sur [0, π].

---

La période est π. f'(x) = −2 sin 2x, et X = 2x décrit [0, 2π] : sin X est positif puis négatif, avec un zéro en X = π, soit x = π/2. f décroît de 1 à −1, puis croît jusqu'à 1.
:::

::: retenir
Étudier en x, lire les zéros et le signe en X = ax + b.
:::

## 🌊 La sinusoïde : amplitude et phase

À l'oscilloscope, une tension u s'affiche en fonction de t : ses creux et ses crêtes sont à −3 et 3, et elle repasse par zéro en montant à t = π/4.
Comment retrouver sa formule à partir de l'écran ?

::: definition
Une courbe d'équation y = b sin(ax + c), avec ab ≠ 0, s'appelle une **sinusoïde**.
Son amplitude est |b| (la hauteur de l'axe à une crête), sa période 2π/|a|, et c est la **phase**. Quand a > 0, a s'appelle aussi la **pulsation**, notée w.
:::

::: figure L'amplitude 3 se mesure de l'axe à la crête ; la première montée par zéro se fait à t = π/4
<svg viewBox="0 0 370 200"><title>Sinusoïde u sur [0, 11π/4]</title><path d="M24 101.8 H356 M47.4 184 V16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M362 101.8 l-8 -4 l0 8 z M47.4 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="358.0" y="93.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="56.4" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><polyline points="47.40,141.14 49.28,138.96 51.15,136.67 53.03,134.28 54.91,131.79 56.79,129.22 58.67,126.57 60.55,123.84 62.43,121.05 64.31,118.20 66.18,115.31 68.06,112.37 69.94,109.41 71.82,106.42 73.70,103.42 75.58,100.42 77.46,97.42 79.34,94.43 81.22,91.46 83.09,88.52 84.97,85.63 86.85,82.77 88.73,79.98 90.61,77.25 92.49,74.59 94.37,72.00 96.25,69.51 98.12,67.11 100.00,64.81 101.88,62.62 103.76,60.54 105.64,58.58 107.52,56.75 109.40,55.05 111.28,53.49 113.15,52.06 115.03,50.79 116.91,49.66 118.79,48.68 120.67,47.86 122.55,47.19 124.43,46.68 126.31,46.34 128.18,46.15 130.06,46.13 131.94,46.27 133.82,46.57 135.70,47.04 137.58,47.66 139.46,48.44 141.34,49.37 143.21,50.46 145.09,51.70 146.97,53.08 148.85,54.61 150.73,56.27 152.61,58.07 154.49,59.99 156.37,62.04 158.24,64.20 160.12,66.47 162.00,68.84 163.88,71.31 165.76,73.87 167.64,76.51 169.52,79.23 171.40,82.01 173.27,84.84 175.15,87.73 177.03,90.66 178.91,93.62 180.79,96.60 182.67,99.60 184.55,102.60 186.43,105.61 188.30,108.60 190.18,111.57 192.06,114.51 193.94,117.42 195.82,120.28 197.70,123.08 199.58,125.83 201.46,128.50 203.33,131.10 205.21,133.61 207.09,136.03 208.97,138.35 210.85,140.56 212.73,142.66 214.61,144.64 216.49,146.49 218.37,148.22 220.24,149.81 222.12,151.25 224.00,152.56 225.88,153.72 227.76,154.72 229.64,155.57 231.52,156.27 233.40,156.80 235.27,157.18 237.15,157.39 239.03,157.44 240.91,157.33 242.79,157.06 244.67,156.63 246.55,156.03 248.43,155.28 250.30,154.37 252.18,153.31 254.06,152.10 255.94,150.74 257.82,149.24 259.70,147.60 261.58,145.83 263.46,143.93 265.33,141.91 267.21,139.77 269.09,137.52 270.97,135.16 272.85,132.71 274.73,130.16 276.61,127.54 278.49,124.84 280.36,122.07 282.24,119.24 284.12,116.37 286.00,113.45 287.88,110.49 289.76,107.51 291.64,104.51 293.52,101.51 295.39,98.51 297.27,95.51 299.15,92.54 301.03,89.59 302.91,86.67 304.79,83.80 306.67,80.99 308.55,78.23 310.42,75.54 312.30,72.93 314.18,70.41 316.06,67.97 317.94,65.63 319.82,63.40 321.70,61.28 323.58,59.28 325.45,57.40 327.33,55.65 329.21,54.04 331.09,52.56 332.97,51.23 334.85,50.05 336.73,49.02 338.61,48.14 340.48,47.41 342.36,46.85 344.24,46.44 346.12,46.20 348.00,46.12" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/><line x1="47.4" y1="46.1" x2="129.4" y2="46.1" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="47.4" y1="157.4" x2="238.7" y2="157.4" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M44.4 46.1 h6" stroke="#0f172a" stroke-width="1.2"/><text x="40.4" y="50.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><path d="M44.4 157.4 h6" stroke="#0f172a" stroke-width="1.2"/><text x="40.4" y="161.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><circle cx="74.7" cy="101.8" r="3.8" fill="#0f172a"/><text x="78.9" y="117.6" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/4</text><path d="M184.0 98.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="170.0" y="116.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5π/4</text><path d="M293.3 98.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="307.3" y="116.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9π/4</text></svg>
:::

Une période complète va d'une montée par zéro à la suivante, de π/4 à 9π/4.

::: exemple Lire la tension à l'écran

1. La crête est à 3 : u(t) = 3 sin(wt + φ), où w > 0.
2. La période est 9π/4 − π/4 = 2π, donc w = 1.
3. À t = π/4, u est nulle en montant : π/4 + φ = 0, donc φ = −π/4 et u(t) = 3 sin(t − π/4).

:::

::: definition
Un mobile a un **mouvement vibratoire simple** quand il se déplace sur une droite avec une loi horaire x(t) = a cos(wt + φ), où w ≠ 0. Sa vitesse est x'(t), son accélération x''(t).
Les courbes de x, x' et x'' s'appellent les **diagrammes** des espaces, des vitesses et des accélérations.
:::

::: exemple Suivre un mobile

1. Pour x(t) = 2 cos(3t + π/3), on a a = 2 et w = 3.
2. On dérive deux fois : x'(t) = −6 sin(3t + π/3), puis x''(t) = −18 cos(3t + π/3).
3. Un sinus et un cosinus vont de −1 à 1 : la vitesse maximale est 6 = a × w, l'accélération maximale est 18 = a × w².
4. La vitesse s'annule quand le sinus est nul : le mobile est alors en x = 2 ou en x = −2.

:::

::: piege
**Erreur : prendre pour amplitude l'écart entre le creux et la crête, soit 6.** Elle tente parce que c'est ce qu'on mesure d'un bout à l'autre de l'écran. L'amplitude est la moitié : 3.
:::

::: methode
1. Lire la crête : elle donne |b|.
2. Mesurer une période T : w = 2π/T.
3. Repérer une montée par zéro t₀ : φ = −w t₀, quand b > 0.
:::

Cas limite : la phase n'est définie qu'à un multiple de 2π près ; u(t) = 3 sin(t + 7π/4) est la même tension.

::: verifie À toi : une amplitude négative ?
Donner l'amplitude et la période de la sinusoïde u(t) = −5 sin 2t.

---

Ici b = −5 et a = 2. L'amplitude est |−5| = 5, jamais un nombre négatif ; la période est 2π/2 = π. Le signe moins retourne la courbe : elle part de 0 en descendant.
:::

::: retenir
Sinusoïde b sin(wt + φ) : crête |b|, période 2π/|w|, φ = le décalage de départ.
:::

## 🪞 Courbes déduites

Un redresseur transforme la tension sin t en |sin t| : les alternances négatives sont retournées.
Comment obtenir la nouvelle courbe sans rien recalculer ?

::: propriete Rappel du chapitre 5
|f(x)| retourne par symétrie d'axe (Ox) ce qui est sous l'axe ; f(x) + k translate la courbe de k j⃗.
:::

::: figure Le redressement : la courbe en pointillés sous l'axe est rabattue au-dessus, et le motif recommence tous les π
<svg viewBox="0 0 380 160"><title>Sinus et sa valeur absolue sur [0, 3π]</title><path d="M24 82.8 H366 M46.2 144 V16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M372 82.8 l-8 -4 l0 8 z M46.2 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="368.0" y="74.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="55.2" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><polyline points="46.20,82.80 47.47,81.31 48.74,79.82 50.01,78.33 51.29,76.86 52.56,75.39 53.83,73.93 55.10,72.49 56.38,71.06 57.65,69.65 58.92,68.26 60.19,66.89 61.46,65.55 62.74,64.23 64.01,62.95 65.28,61.69 66.55,60.46 67.82,59.27 69.10,58.12 70.37,57.01 71.64,55.93 72.91,54.90 74.19,53.90 75.46,52.96 76.73,52.06 78.00,51.20 79.27,50.40 80.55,49.65 81.82,48.94 83.09,48.29 84.36,47.69 85.64,47.15 86.91,46.66 88.18,46.23 89.45,45.85 90.72,45.53 92.00,45.27 93.27,45.06 94.54,44.92 95.81,44.83 97.09,44.80 98.36,44.83 99.63,44.92 100.90,45.06 102.17,45.27 103.45,45.53 104.72,45.85 105.99,46.23 107.26,46.66 108.53,47.15 109.81,47.69 111.08,48.29 112.35,48.94 113.62,49.65 114.90,50.40 116.17,51.20 117.44,52.06 118.71,52.96 119.98,53.90 121.26,54.90 122.53,55.93 123.80,57.01 125.07,58.12 126.35,59.27 127.62,60.46 128.89,61.69 130.16,62.95 131.43,64.23 132.71,65.55 133.98,66.89 135.25,68.26 136.52,69.65 137.79,71.06 139.07,72.49 140.34,73.93 141.61,75.39 142.88,76.86 144.16,78.33 145.43,79.82 146.70,81.31 147.97,82.80 149.24,84.29 150.52,85.78 151.79,87.27 153.06,88.74 154.33,90.21 155.61,91.67 156.88,93.11 158.15,94.54 159.42,95.95 160.69,97.34 161.97,98.71 163.24,100.05 164.51,101.37 165.78,102.65 167.05,103.91 168.33,105.14 169.60,106.33 170.87,107.48 172.14,108.59 173.42,109.67 174.69,110.70 175.96,111.70 177.23,112.64 178.50,113.54 179.78,114.40 181.05,115.20 182.32,115.95 183.59,116.66 184.87,117.31 186.14,117.91 187.41,118.45 188.68,118.94 189.95,119.37 191.23,119.75 192.50,120.07 193.77,120.33 195.04,120.54 196.32,120.68 197.59,120.77 198.86,120.80 200.13,120.77 201.40,120.68 202.68,120.54 203.95,120.33 205.22,120.07 206.49,119.75 207.76,119.37 209.04,118.94 210.31,118.45 211.58,117.91 212.85,117.31 214.13,116.66 215.40,115.95 216.67,115.20 217.94,114.40 219.21,113.54 220.49,112.64 221.76,111.70 223.03,110.70 224.30,109.67 225.58,108.59 226.85,107.48 228.12,106.33 229.39,105.14 230.66,103.91 231.94,102.65 233.21,101.37 234.48,100.05 235.75,98.71 237.02,97.34 238.30,95.95 239.57,94.54 240.84,93.11 242.11,91.67 243.39,90.21 244.66,88.74 245.93,87.27 247.20,85.78 248.47,84.29 249.75,82.80 251.02,81.31 252.29,79.82 253.56,78.33 254.84,76.86 256.11,75.39 257.38,73.93 258.65,72.49 259.92,71.06 261.20,69.65 262.47,68.26 263.74,66.89 265.01,65.55 266.28,64.23 267.56,62.95 268.83,61.69 270.10,60.46 271.37,59.27 272.65,58.12 273.92,57.01 275.19,55.93 276.46,54.90 277.73,53.90 279.01,52.96 280.28,52.06 281.55,51.20 282.82,50.40 284.10,49.65 285.37,48.94 286.64,48.29 287.91,47.69 289.18,47.15 290.46,46.66 291.73,46.23 293.00,45.85 294.27,45.53 295.54,45.27 296.82,45.06 298.09,44.92 299.36,44.83 300.63,44.80 301.91,44.83 303.18,44.92 304.45,45.06 305.72,45.27 306.99,45.53 308.27,45.85 309.54,46.23 310.81,46.66 312.08,47.15 313.36,47.69 314.63,48.29 315.90,48.94 317.17,49.65 318.44,50.40 319.72,51.20 320.99,52.06 322.26,52.96 323.53,53.90 324.81,54.90 326.08,55.93 327.35,57.01 328.62,58.12 329.89,59.27 331.17,60.46 332.44,61.69 333.71,62.95 334.98,64.23 336.25,65.55 337.53,66.89 338.80,68.26 340.07,69.65 341.34,71.06 342.62,72.49 343.89,73.93 345.16,75.39 346.43,76.86 347.70,78.33 348.98,79.82 350.25,81.31 351.52,82.80" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><polyline points="46.20,82.80 47.89,80.81 49.59,78.83 51.29,76.86 52.98,74.90 54.68,72.96 56.38,71.06 58.07,69.18 59.77,67.34 61.46,65.55 63.16,63.80 64.86,62.10 66.55,60.46 68.25,58.89 69.95,57.37 71.64,55.93 73.34,54.56 75.03,53.27 76.73,52.06 78.43,50.93 80.12,49.89 81.82,48.94 83.52,48.09 85.21,47.32 86.91,46.66 88.60,46.09 90.30,45.63 92.00,45.27 93.69,45.01 95.39,44.85 97.09,44.80 98.78,44.85 100.48,45.01 102.17,45.27 103.87,45.63 105.57,46.09 107.26,46.66 108.96,47.32 110.65,48.09 112.35,48.94 114.05,49.89 115.74,50.93 117.44,52.06 119.14,53.27 120.83,54.56 122.53,55.93 124.22,57.37 125.92,58.89 127.62,60.46 129.31,62.10 131.01,63.80 132.71,65.55 134.40,67.34 136.10,69.18 137.79,71.06 139.49,72.96 141.19,74.90 142.88,76.86 144.58,78.83 146.28,80.81 147.97,82.80" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polyline points="147.97,82.80 149.67,80.81 151.36,78.83 153.06,76.86 154.76,74.90 156.45,72.96 158.15,71.06 159.85,69.18 161.54,67.34 163.24,65.55 164.93,63.80 166.63,62.10 168.33,60.46 170.02,58.89 171.72,57.37 173.42,55.93 175.11,54.56 176.81,53.27 178.50,52.06 180.20,50.93 181.90,49.89 183.59,48.94 185.29,48.09 186.99,47.32 188.68,46.66 190.38,46.09 192.07,45.63 193.77,45.27 195.47,45.01 197.16,44.85 198.86,44.80 200.56,44.85 202.25,45.01 203.95,45.27 205.64,45.63 207.34,46.09 209.04,46.66 210.73,47.32 212.43,48.09 214.13,48.94 215.82,49.89 217.52,50.93 219.21,52.06 220.91,53.27 222.61,54.56 224.30,55.93 226.00,57.37 227.70,58.89 229.39,60.46 231.09,62.10 232.78,63.80 234.48,65.55 236.18,67.34 237.87,69.18 239.57,71.06 241.27,72.96 242.96,74.90 244.66,76.86 246.35,78.83 248.05,80.81 249.75,82.80" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polyline points="249.75,82.80 251.44,80.81 253.14,78.83 254.84,76.86 256.53,74.90 258.23,72.96 259.92,71.06 261.62,69.18 263.32,67.34 265.01,65.55 266.71,63.80 268.41,62.10 270.10,60.46 271.80,58.89 273.49,57.37 275.19,55.93 276.89,54.56 278.58,53.27 280.28,52.06 281.98,50.93 283.67,49.89 285.37,48.94 287.06,48.09 288.76,47.32 290.46,46.66 292.15,46.09 293.85,45.63 295.54,45.27 297.24,45.01 298.94,44.85 300.63,44.80 302.33,44.85 304.03,45.01 305.72,45.27 307.42,45.63 309.11,46.09 310.81,46.66 312.51,47.32 314.20,48.09 315.90,48.94 317.60,49.89 319.29,50.93 320.99,52.06 322.68,53.27 324.38,54.56 326.08,55.93 327.77,57.37 329.47,58.89 331.17,60.46 332.86,62.10 334.56,63.80 336.25,65.55 337.95,67.34 339.65,69.18 341.34,71.06 343.04,72.96 344.74,74.90 346.43,76.86 348.13,78.83 349.82,80.81 351.52,82.80" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M148.0 79.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="148.0" y="97.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text><path d="M249.7 79.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="249.7" y="97.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text><path d="M351.5 79.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="351.5" y="97.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3π</text><path d="M43.2 44.8 h6" stroke="#0f172a" stroke-width="1.2"/><text x="39.2" y="48.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><path d="M43.2 120.8 h6" stroke="#0f172a" stroke-width="1.2"/><text x="39.2" y="124.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text></svg>
:::

Les arches sont toutes identiques : sur [π, 2π], la courbe du sinus est l'arche de [0, π] décalée de π et passée sous l'axe, et le redressement la remet au-dessus.

::: exemple Trois constructions

1. |sin t| : on retourne les arches négatives. La période devient π au lieu de 2π.
2. h(x) = cos x + |cos x| : si cos x ≥ 0, h(x) = 2 cos x ; sinon h(x) = 0. La courbe alterne une arche de hauteur 2 et un segment sur l'axe.
3. y = 2 sin 2x − 1 : on trace y = 2 sin 2x, puis on la descend du vecteur −j⃗. Elle oscille entre −3 et 1.

:::

::: piege
**Erreur : donner à |cos x| la période 2π du cosinus sans vérifier.** Elle tente parce que la courbe vient du cosinus. Le retournement rend les deux moitiés identiques : la plus petite période est π.
:::

::: methode
1. Tracer la courbe de départ.
2. Étudier le signe pour savoir ce qui change.
3. Retourner ou translater, puis relire la période sur le dessin.
:::

Cas limite : |f| ne change rien quand f est déjà positive, par exemple |2 + sin x| = 2 + sin x.

::: verifie À toi : une troisième déduite
Comment tracer y = |cos x| − 1 à partir de la courbe du cosinus ?

---

On retourne d'abord les parties négatives pour obtenir |cos x|, puis on translate du vecteur −j⃗. La courbe oscille entre −1 et 0.
:::

::: retenir
|sin x| et |cos x| : les arches sous l'axe sont retournées, et la période devient π.
:::

> 🏆 Tu sais décrire une vibration : sa période, ses crêtes, sa phase et sa vitesse. Prochaine étape : les suites réelles, qui avancent pas à pas.
