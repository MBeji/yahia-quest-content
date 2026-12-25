# 🎯 Fonctions trigonométriques — les courbes qui se répètent

> 💡 «Comprends un seul motif, et tu connais toute la courbe.»

Une grande roue, une marée, un courant alternatif : le même motif revient sans fin. Huit notions pour le décrire : la périodicité, sin, cos et tan, leurs limites et dérivées, puis sin(ωx + φ) et ses usages. Les angles sont en radians.

## 🔁 Fonction périodique

Un signal monte pendant 2 secondes, redescend pendant 1 seconde, puis recommence à l’identique.
Que vaut-il à l’instant 20, sans dessiner tous les motifs ?

::: definition
Soit f définie sur une partie D de ℝ et T un réel non nul. f est **périodique de période T** si, pour tout x de D, x + T appartient à D et f(x + T) = f(x).
:::

::: figure Le motif orange, tracé sur [0 ; 3], se recopie par translations horizontales de 3 en 3
<svg viewBox="0 0 340 170">
<title>Courbe en dents de scie de période 3 : le motif tracé sur [0 ; 3] se répète à gauche et à droite</title>
<line x1="10.0" y1="120.4" x2="334.0" y2="120.4" stroke="#0f172a" stroke-width="1.4"/>
<line x1="122.9" y1="160.0" x2="122.9" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,120.4 326.0,116.4 326.0,124.4" fill="#0f172a"/>
<polygon points="122.9,6.0 118.9,14.0 126.9,14.0" fill="#0f172a"/>
<text x="330.0" y="113.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="132.9" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="114.9" y="133.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="28.6,120.4 91.4,45.8 122.9,120.4 185.7,45.8 217.1,120.4 280.0,45.8 311.4,120.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="122.9,120.4 185.7,45.8 217.1,120.4" fill="none" stroke="#b45309" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="28.6" y1="117.4" x2="28.6" y2="123.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="28.6" y="135.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text>
<line x1="185.7" y1="117.4" x2="185.7" y2="123.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="185.7" y="135.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="217.1" y1="117.4" x2="217.1" y2="123.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="217.1" y="135.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="311.4" y1="117.4" x2="311.4" y2="123.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="311.4" y="135.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="119.9" y1="45.8" x2="125.9" y2="45.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="115.9" y="49.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="122.9" y1="45.8" x2="185.7" y2="45.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="185.7" y1="120.4" x2="185.7" y2="45.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
</svg>
:::

La figure traduit l’égalité f(x + 3) = f(x) : un pas de 3 vers la droite ne change pas la hauteur.

::: exemple Le signal à l’instant 20

1. Sur [0 ; 2], f(x) = x ; sur [2 ; 3], f(x) = 6 − 2x ; la période est 3.
2. On retire des périodes entières pour revenir dans [0 ; 3] : 20 = 2 + 6 × 3.
3. Donc f(20) = f(2) = 2.
4. Pour un négatif, on ajoute : −5 + 2 × 3 = 1, donc f(−5) = f(1) = 1.

:::

::: propriete
Si f est périodique de période T, sa courbe se déduit de celle de sa restriction à [a ; a + |T|] par les translations de vecteurs kT i⃗, k ∈ ℤ.

- Si f est définie sur ℝ, tout kT, avec k entier non nul, est aussi une période : ici 6, 9 ou −3.
- Si T est une période commune à f et à g (définies sur ℝ), c’est une période de f + g.
:::

::: piege
**Erreur : appliquer la formule du motif hors de son intervalle.** Calculer f(20) par 6 − 2 × 20 = −34 est tentant, car cette formule est écrite dans l’énoncé. Elle ne vaut que sur [2 ; 3] : on ramène d’abord 20 dans [0 ; 3].
:::

::: verifie À toi : un motif en parabole
g est périodique de période 4 et g(x) = x² sur [−2 ; 2[. Que vaut g(11) ?

---

11 − 3 × 4 = −1, qui appartient à [−2 ; 2[. Donc g(11) = g(−1) = 1.
:::

::: retenir
Pour calculer f(x), on ramène x dans l’intervalle connu en ajoutant ou retirant des périodes entières.
:::

## 〰️ Les fonctions sinus et cosinus

Un point M parcourt le cercle trigonométrique : après un tour complet, il revient au même endroit.
Comment évoluent ses coordonnées pendant le tour ?

::: definition
Soit x un réel et M le point du cercle trigonométrique de coordonnées (cos x ; sin x). Les fonctions **sinus** et **cosinus**, périodiques de période 2π, associent à x les réels sin x et cos x.
:::

::: figure Les deux courbes ont la même forme ; celle de sin passe par O, celle de cos par le point (0 ; 1)
<svg viewBox="0 0 340 180">
<title>Courbes de sin et de cos entre −π et 2π</title>
<line x1="10.0" y1="94.6" x2="334.0" y2="94.6" stroke="#0f172a" stroke-width="1.4"/>
<line x1="123.5" y1="170.0" x2="123.5" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,94.6 326.0,90.6 326.0,98.6" fill="#0f172a"/>
<polygon points="123.5,6.0 119.5,14.0 127.5,14.0" fill="#0f172a"/>
<text x="330.0" y="87.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="133.5" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="115.5" y="107.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="32.2,94.6 33.9,97.3 35.6,100.1 37.4,102.8 39.1,105.4 40.8,108.1 42.5,110.6 44.2,113.2 45.9,115.6 47.6,118.0 49.3,120.3 51.1,122.5 52.8,124.7 54.5,126.7 56.2,128.6 57.9,130.4 59.6,132.0 61.3,133.6 63.0,135.0 64.7,136.2 66.5,137.4 68.2,138.3 69.9,139.1 71.6,139.8 73.3,140.3 75.0,140.7 76.7,140.8 78.4,140.9 80.1,140.7 81.9,140.4 83.6,140.0 85.3,139.4 87.0,138.6 88.7,137.7 90.4,136.6 92.1,135.4 93.8,134.1 95.6,132.6 97.3,130.9 99.0,129.2 100.7,127.3 102.4,125.3 104.1,123.3 105.8,121.1 107.5,118.8 109.2,116.4 111.0,114.0 112.7,111.5 114.4,108.9 116.1,106.3 117.8,103.6 119.5,101.0 121.2,98.3 122.9,95.5 124.7,92.8 126.4,90.1 128.1,87.4 129.8,84.7 131.5,82.1 133.2,79.5 134.9,76.9 136.6,74.4 138.3,72.0 140.1,69.7 141.8,67.4 143.5,65.3 145.2,63.2 146.9,61.3 148.6,59.5 150.3,57.7 152.0,56.2 153.7,54.7 155.5,53.4 157.2,52.3 158.9,51.2 160.6,50.4 162.3,49.7 164.0,49.1 165.7,48.7 167.4,48.5 169.2,48.4 170.9,48.5 172.6,48.7 174.3,49.1 176.0,49.7 177.7,50.4 179.4,51.2 181.1,52.3 182.8,53.4 184.6,54.7 186.3,56.2 188.0,57.7 189.7,59.5 191.4,61.3 193.1,63.2 194.8,65.3 196.5,67.4 198.2,69.7 200.0,72.0 201.7,74.4 203.4,76.9 205.1,79.5 206.8,82.1 208.5,84.7 210.2,87.4 211.9,90.1 213.7,92.8 215.4,95.5 217.1,98.3 218.8,101.0 220.5,103.6 222.2,106.3 223.9,108.9 225.6,111.5 227.3,114.0 229.1,116.4 230.8,118.8 232.5,121.1 234.2,123.3 235.9,125.3 237.6,127.3 239.3,129.2 241.0,130.9 242.7,132.6 244.5,134.1 246.2,135.4 247.9,136.6 249.6,137.7 251.3,138.6 253.0,139.4 254.7,140.0 256.4,140.4 258.2,140.7 259.9,140.9 261.6,140.8 263.3,140.7 265.0,140.3 266.7,139.8 268.4,139.1 270.1,138.3 271.8,137.4 273.6,136.2 275.3,135.0 277.0,133.6 278.7,132.0 280.4,130.4 282.1,128.6 283.8,126.7 285.5,124.7 287.3,122.5 289.0,120.3 290.7,118.0 292.4,115.6 294.1,113.2 295.8,110.6 297.5,108.1 299.2,105.4 300.9,102.8 302.7,100.1 304.4,97.3 306.1,94.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="32.2,140.9 33.9,140.8 35.6,140.6 37.4,140.2 39.1,139.6 40.8,138.9 42.5,138.0 44.2,137.0 45.9,135.8 47.6,134.5 49.3,133.1 51.1,131.5 52.8,129.8 54.5,128.0 56.2,126.0 57.9,124.0 59.6,121.8 61.3,119.6 63.0,117.2 64.7,114.8 66.5,112.3 68.2,109.8 69.9,107.2 71.6,104.5 73.3,101.9 75.0,99.2 76.7,96.4 78.4,93.7 80.1,91.0 81.9,88.3 83.6,85.6 85.3,82.9 87.0,80.3 88.7,77.8 90.4,75.3 92.1,72.8 93.8,70.5 95.6,68.2 97.3,66.0 99.0,63.9 100.7,61.9 102.4,60.1 104.1,58.3 105.8,56.7 107.5,55.2 109.2,53.8 111.0,52.6 112.7,51.6 114.4,50.6 116.1,49.9 117.8,49.3 119.5,48.8 121.2,48.5 122.9,48.4 124.7,48.4 126.4,48.6 128.1,48.9 129.8,49.4 131.5,50.1 133.2,50.9 134.9,51.9 136.6,53.0 138.3,54.3 140.1,55.7 141.8,57.2 143.5,58.9 145.2,60.7 146.9,62.6 148.6,64.6 150.3,66.7 152.0,68.9 153.7,71.2 155.5,73.6 157.2,76.1 158.9,78.6 160.6,81.2 162.3,83.8 164.0,86.5 165.7,89.2 167.4,91.9 169.2,94.6 170.9,97.3 172.6,100.1 174.3,102.8 176.0,105.4 177.7,108.1 179.4,110.6 181.1,113.2 182.8,115.6 184.6,118.0 186.3,120.3 188.0,122.5 189.7,124.7 191.4,126.7 193.1,128.6 194.8,130.4 196.5,132.0 198.2,133.6 200.0,135.0 201.7,136.2 203.4,137.4 205.1,138.3 206.8,139.1 208.5,139.8 210.2,140.3 211.9,140.7 213.7,140.8 215.4,140.9 217.1,140.7 218.8,140.4 220.5,140.0 222.2,139.4 223.9,138.6 225.6,137.7 227.3,136.6 229.1,135.4 230.8,134.1 232.5,132.6 234.2,130.9 235.9,129.2 237.6,127.3 239.3,125.3 241.0,123.3 242.7,121.1 244.5,118.8 246.2,116.4 247.9,114.0 249.6,111.5 251.3,108.9 253.0,106.3 254.7,103.6 256.4,101.0 258.2,98.3 259.9,95.5 261.6,92.8 263.3,90.1 265.0,87.4 266.7,84.7 268.4,82.1 270.1,79.5 271.8,76.9 273.6,74.4 275.3,72.0 277.0,69.7 278.7,67.4 280.4,65.3 282.1,63.2 283.8,61.3 285.5,59.5 287.3,57.7 289.0,56.2 290.7,54.7 292.4,53.4 294.1,52.3 295.8,51.2 297.5,50.4 299.2,49.7 300.9,49.1 302.7,48.7 304.4,48.5 306.1,48.4" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="32.2" y1="91.6" x2="32.2" y2="97.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="23.2" y="109.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text>
<line x1="214.8" y1="91.6" x2="214.8" y2="97.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="205.8" y="109.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text>
<line x1="306.1" y1="91.6" x2="306.1" y2="97.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="297.1" y="109.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text>
<line x1="169.2" y1="91.6" x2="169.2" y2="97.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="169.2" y="109.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text>
<line x1="120.5" y1="48.4" x2="126.5" y2="48.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="116.5" y="45.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="120.5" y1="140.9" x2="126.5" y2="140.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="116.5" y="144.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<text x="183.2" y="43.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sin</text>
<text x="306.1" y="41.4" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cos</text>
</svg>
:::

| x | 0 | π/6 | π/4 | π/3 | π/2 | π |
|---|---|---|---|---|---|---|
| cos x | 1 | √3/2 | √2/2 | 1/2 | 0 | −1 |
| sin x | 0 | 1/2 | √2/2 | √3/2 | 1 | 0 |

::: propriete
- sin est **impaire** : sin(−x) = −sin x. cos est **paire** : cos(−x) = cos x.
- Sur [0 ; π], cos décroît de 1 à −1.
- Sur [−π/2 ; π/2], sin croît de −1 à 1 ; elle décroît sur [π/2 ; π] et sur [−π ; −π/2].
- cos croît sur [−π ; 0].
- Pour tout réel a, x ↦ sin(x + a) et x ↦ cos(x + a) sont périodiques de période 2π.
:::

::: exemple Courbes qui viennent de celle de sin

1. y = sin(x + 1) : translation de la courbe de sin, de vecteur −i⃗.
2. y = |sin x| : les arches situées sous l’axe sont repliées au-dessus.
3. y = sin|x| : pour x ≥ 0 c’est la courbe de sin ; la fonction est paire, on complète par symétrie par rapport à l’axe des ordonnées.

:::

::: figure La courbe orange de |sin x| reste au-dessus de l’axe ou sur lui ; la bleue, en tirets, de sin|x| est symétrique par rapport à l’axe des ordonnées
<svg viewBox="0 0 340 170">
<title>Courbes de x ↦ |sin x| et de x ↦ sin|x| entre −2π et 2π</title>
<line x1="10.0" y1="85.0" x2="334.0" y2="85.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="170.0" y1="160.0" x2="170.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,85.0 326.0,81.0 326.0,89.0" fill="#0f172a"/>
<polygon points="170.0,6.0 166.0,14.0 174.0,14.0" fill="#0f172a"/>
<text x="330.0" y="78.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="180.0" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="162.0" y="98.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="27.7,85.0 28.6,83.3 29.5,81.6 30.4,79.9 31.3,78.3 32.2,76.6 33.0,74.9 33.9,73.3 34.8,71.7 35.7,70.1 36.6,68.5 37.5,66.9 38.4,65.4 39.3,63.9 40.2,62.5 41.0,61.0 41.9,59.7 42.8,58.3 43.7,57.0 44.6,55.7 45.5,54.5 46.4,53.3 47.3,52.2 48.2,51.1 49.0,50.1 49.9,49.1 50.8,48.2 51.7,47.4 52.6,46.6 53.5,45.8 54.4,45.2 55.3,44.5 56.2,44.0 57.1,43.5 57.9,43.1 58.8,42.7 59.7,42.4 60.6,42.2 61.5,42.0 62.4,41.9 63.3,41.9 64.2,41.9 65.1,42.0 65.9,42.2 66.8,42.4 67.7,42.7 68.6,43.1 69.5,43.5 70.4,44.0 71.3,44.5 72.2,45.2 73.1,45.8 74.0,46.6 74.8,47.4 75.7,48.2 76.6,49.1 77.5,50.1 78.4,51.1 79.3,52.2 80.2,53.3 81.1,54.5 82.0,55.7 82.8,57.0 83.7,58.3 84.6,59.7 85.5,61.0 86.4,62.5 87.3,63.9 88.2,65.4 89.1,66.9 90.0,68.5 90.8,70.1 91.7,71.7 92.6,73.3 93.5,74.9 94.4,76.6 95.3,78.3 96.2,79.9 97.1,81.6 98.0,83.3 98.9,85.0 99.7,83.3 100.6,81.6 101.5,79.9 102.4,78.3 103.3,76.6 104.2,74.9 105.1,73.3 106.0,71.7 106.9,70.1 107.7,68.5 108.6,66.9 109.5,65.4 110.4,63.9 111.3,62.5 112.2,61.0 113.1,59.7 114.0,58.3 114.9,57.0 115.7,55.7 116.6,54.5 117.5,53.3 118.4,52.2 119.3,51.1 120.2,50.1 121.1,49.1 122.0,48.2 122.9,47.4 123.8,46.6 124.6,45.8 125.5,45.2 126.4,44.5 127.3,44.0 128.2,43.5 129.1,43.1 130.0,42.7 130.9,42.4 131.8,42.2 132.6,42.0 133.5,41.9 134.4,41.9 135.3,41.9 136.2,42.0 137.1,42.2 138.0,42.4 138.9,42.7 139.8,43.1 140.7,43.5 141.5,44.0 142.4,44.5 143.3,45.2 144.2,45.8 145.1,46.6 146.0,47.4 146.9,48.2 147.8,49.1 148.7,50.1 149.5,51.1 150.4,52.2 151.3,53.3 152.2,54.5 153.1,55.7 154.0,57.0 154.9,58.3 155.8,59.7 156.7,61.0 157.5,62.5 158.4,63.9 159.3,65.4 160.2,66.9 161.1,68.5 162.0,70.1 162.9,71.7 163.8,73.3 164.7,74.9 165.6,76.6 166.4,78.3 167.3,79.9 168.2,81.6 169.1,83.3 170.0,85.0 170.9,83.3 171.8,81.6 172.7,79.9 173.6,78.3 174.4,76.6 175.3,74.9 176.2,73.3 177.1,71.7 178.0,70.1 178.9,68.5 179.8,66.9 180.7,65.4 181.6,63.9 182.5,62.5 183.3,61.0 184.2,59.7 185.1,58.3 186.0,57.0 186.9,55.7 187.8,54.5 188.7,53.3 189.6,52.2 190.5,51.1 191.3,50.1 192.2,49.1 193.1,48.2 194.0,47.4 194.9,46.6 195.8,45.8 196.7,45.2 197.6,44.5 198.5,44.0 199.3,43.5 200.2,43.1 201.1,42.7 202.0,42.4 202.9,42.2 203.8,42.0 204.7,41.9 205.6,41.9 206.5,41.9 207.4,42.0 208.2,42.2 209.1,42.4 210.0,42.7 210.9,43.1 211.8,43.5 212.7,44.0 213.6,44.5 214.5,45.2 215.4,45.8 216.2,46.6 217.1,47.4 218.0,48.2 218.9,49.1 219.8,50.1 220.7,51.1 221.6,52.2 222.5,53.3 223.4,54.5 224.3,55.7 225.1,57.0 226.0,58.3 226.9,59.7 227.8,61.0 228.7,62.5 229.6,63.9 230.5,65.4 231.4,66.9 232.3,68.5 233.1,70.1 234.0,71.7 234.9,73.3 235.8,74.9 236.7,76.6 237.6,78.3 238.5,79.9 239.4,81.6 240.3,83.3 241.1,85.0 242.0,83.3 242.9,81.6 243.8,79.9 244.7,78.3 245.6,76.6 246.5,74.9 247.4,73.3 248.3,71.7 249.2,70.1 250.0,68.5 250.9,66.9 251.8,65.4 252.7,63.9 253.6,62.5 254.5,61.0 255.4,59.7 256.3,58.3 257.2,57.0 258.0,55.7 258.9,54.5 259.8,53.3 260.7,52.2 261.6,51.1 262.5,50.1 263.4,49.1 264.3,48.2 265.2,47.4 266.0,46.6 266.9,45.8 267.8,45.2 268.7,44.5 269.6,44.0 270.5,43.5 271.4,43.1 272.3,42.7 273.2,42.4 274.1,42.2 274.9,42.0 275.8,41.9 276.7,41.9 277.6,41.9 278.5,42.0 279.4,42.2 280.3,42.4 281.2,42.7 282.1,43.1 282.9,43.5 283.8,44.0 284.7,44.5 285.6,45.2 286.5,45.8 287.4,46.6 288.3,47.4 289.2,48.2 290.1,49.1 291.0,50.1 291.8,51.1 292.7,52.2 293.6,53.3 294.5,54.5 295.4,55.7 296.3,57.0 297.2,58.3 298.1,59.7 299.0,61.0 299.8,62.5 300.7,63.9 301.6,65.4 302.5,66.9 303.4,68.5 304.3,70.1 305.2,71.7 306.1,73.3 307.0,74.9 307.8,76.6 308.7,78.3 309.6,79.9 310.5,81.6 311.4,83.3 312.3,85.0" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="27.7,85.0 28.6,86.7 29.5,88.4 30.4,90.1 31.3,91.7 32.2,93.4 33.0,95.1 33.9,96.7 34.8,98.3 35.7,99.9 36.6,101.5 37.5,103.1 38.4,104.6 39.3,106.1 40.2,107.5 41.0,109.0 41.9,110.3 42.8,111.7 43.7,113.0 44.6,114.3 45.5,115.5 46.4,116.7 47.3,117.8 48.2,118.9 49.0,119.9 49.9,120.9 50.8,121.8 51.7,122.6 52.6,123.4 53.5,124.2 54.4,124.8 55.3,125.5 56.2,126.0 57.1,126.5 57.9,126.9 58.8,127.3 59.7,127.6 60.6,127.8 61.5,128.0 62.4,128.1 63.3,128.1 64.2,128.1 65.1,128.0 65.9,127.8 66.8,127.6 67.7,127.3 68.6,126.9 69.5,126.5 70.4,126.0 71.3,125.5 72.2,124.8 73.1,124.2 74.0,123.4 74.8,122.6 75.7,121.8 76.6,120.9 77.5,119.9 78.4,118.9 79.3,117.8 80.2,116.7 81.1,115.5 82.0,114.3 82.8,113.0 83.7,111.7 84.6,110.3 85.5,109.0 86.4,107.5 87.3,106.1 88.2,104.6 89.1,103.1 90.0,101.5 90.8,99.9 91.7,98.3 92.6,96.7 93.5,95.1 94.4,93.4 95.3,91.7 96.2,90.1 97.1,88.4 98.0,86.7 98.9,85.0 99.7,83.3 100.6,81.6 101.5,79.9 102.4,78.3 103.3,76.6 104.2,74.9 105.1,73.3 106.0,71.7 106.9,70.1 107.7,68.5 108.6,66.9 109.5,65.4 110.4,63.9 111.3,62.5 112.2,61.0 113.1,59.7 114.0,58.3 114.9,57.0 115.7,55.7 116.6,54.5 117.5,53.3 118.4,52.2 119.3,51.1 120.2,50.1 121.1,49.1 122.0,48.2 122.9,47.4 123.8,46.6 124.6,45.8 125.5,45.2 126.4,44.5 127.3,44.0 128.2,43.5 129.1,43.1 130.0,42.7 130.9,42.4 131.8,42.2 132.6,42.0 133.5,41.9 134.4,41.9 135.3,41.9 136.2,42.0 137.1,42.2 138.0,42.4 138.9,42.7 139.8,43.1 140.7,43.5 141.5,44.0 142.4,44.5 143.3,45.2 144.2,45.8 145.1,46.6 146.0,47.4 146.9,48.2 147.8,49.1 148.7,50.1 149.5,51.1 150.4,52.2 151.3,53.3 152.2,54.5 153.1,55.7 154.0,57.0 154.9,58.3 155.8,59.7 156.7,61.0 157.5,62.5 158.4,63.9 159.3,65.4 160.2,66.9 161.1,68.5 162.0,70.1 162.9,71.7 163.8,73.3 164.7,74.9 165.6,76.6 166.4,78.3 167.3,79.9 168.2,81.6 169.1,83.3 170.0,85.0 170.9,83.3 171.8,81.6 172.7,79.9 173.6,78.3 174.4,76.6 175.3,74.9 176.2,73.3 177.1,71.7 178.0,70.1 178.9,68.5 179.8,66.9 180.7,65.4 181.6,63.9 182.5,62.5 183.3,61.0 184.2,59.7 185.1,58.3 186.0,57.0 186.9,55.7 187.8,54.5 188.7,53.3 189.6,52.2 190.5,51.1 191.3,50.1 192.2,49.1 193.1,48.2 194.0,47.4 194.9,46.6 195.8,45.8 196.7,45.2 197.6,44.5 198.5,44.0 199.3,43.5 200.2,43.1 201.1,42.7 202.0,42.4 202.9,42.2 203.8,42.0 204.7,41.9 205.6,41.9 206.5,41.9 207.4,42.0 208.2,42.2 209.1,42.4 210.0,42.7 210.9,43.1 211.8,43.5 212.7,44.0 213.6,44.5 214.5,45.2 215.4,45.8 216.2,46.6 217.1,47.4 218.0,48.2 218.9,49.1 219.8,50.1 220.7,51.1 221.6,52.2 222.5,53.3 223.4,54.5 224.3,55.7 225.1,57.0 226.0,58.3 226.9,59.7 227.8,61.0 228.7,62.5 229.6,63.9 230.5,65.4 231.4,66.9 232.3,68.5 233.1,70.1 234.0,71.7 234.9,73.3 235.8,74.9 236.7,76.6 237.6,78.3 238.5,79.9 239.4,81.6 240.3,83.3 241.1,85.0 242.0,86.7 242.9,88.4 243.8,90.1 244.7,91.7 245.6,93.4 246.5,95.1 247.4,96.7 248.3,98.3 249.2,99.9 250.0,101.5 250.9,103.1 251.8,104.6 252.7,106.1 253.6,107.5 254.5,109.0 255.4,110.3 256.3,111.7 257.2,113.0 258.0,114.3 258.9,115.5 259.8,116.7 260.7,117.8 261.6,118.9 262.5,119.9 263.4,120.9 264.3,121.8 265.2,122.6 266.0,123.4 266.9,124.2 267.8,124.8 268.7,125.5 269.6,126.0 270.5,126.5 271.4,126.9 272.3,127.3 273.2,127.6 274.1,127.8 274.9,128.0 275.8,128.1 276.7,128.1 277.6,128.1 278.5,128.0 279.4,127.8 280.3,127.6 281.2,127.3 282.1,126.9 282.9,126.5 283.8,126.0 284.7,125.5 285.6,124.8 286.5,124.2 287.4,123.4 288.3,122.6 289.2,121.8 290.1,120.9 291.0,119.9 291.8,118.9 292.7,117.8 293.6,116.7 294.5,115.5 295.4,114.3 296.3,113.0 297.2,111.7 298.1,110.3 299.0,109.0 299.8,107.5 300.7,106.1 301.6,104.6 302.5,103.1 303.4,101.5 304.3,99.9 305.2,98.3 306.1,96.7 307.0,95.1 307.8,93.4 308.7,91.7 309.6,90.1 310.5,88.4 311.4,86.7 312.3,85.0" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/>
<line x1="27.7" y1="82.0" x2="27.7" y2="88.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="27.7" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2π</text>
<line x1="98.9" y1="82.0" x2="98.9" y2="88.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="98.9" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text>
<line x1="241.1" y1="82.0" x2="241.1" y2="88.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="241.1" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text>
<line x1="312.3" y1="82.0" x2="312.3" y2="88.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="312.3" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π</text>
<line x1="167.0" y1="41.9" x2="173.0" y2="41.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="163.0" y="38.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="167.0" y1="128.1" x2="173.0" y2="128.1" stroke="#0f172a" stroke-width="1.4"/>
<text x="163.0" y="132.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<text x="63.3" y="33.9" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = |sin x|</text>
<text x="276.7" y="144.1" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = sin|x|</text>
</svg>
:::

::: piege
**Erreur : déplacer la courbe dans le sens du signe écrit.** Pour y = sin(x + 1), on est tenté de translater vers la droite à cause du « + ». Or la valeur que sin prend en 1, la nouvelle fonction la prend dès x = 0 : le déplacement est vers la gauche, de vecteur −i⃗.
:::

::: verifie À toi : ranger sans calculatrice
Range dans l’ordre croissant cos 1, cos 2 et cos(−0,5).

---

cos est paire : cos(−0,5) = cos 0,5. Or cos décroît sur [0 ; π] : cos 2 < cos 1 < cos(−0,5).
:::

::: retenir
sin impaire, cos paire, période 2π ; les variations sur [−π ; π] suffisent pour reconstruire les courbes.
:::

## 🎯 Trois limites en 0

À la calculatrice en radians, sin 0,1 / 0,1 donne environ 0,998.
Le quotient sin x / x s’approche-t-il vraiment de 1 quand x tend vers 0 ?

::: propriete
lim (x→0) sin x / x = 1, lim (x→0) (1 − cos x)/x = 0 et lim (x→0) (1 − cos x)/x² = 1/2.
:::

::: figure Le secteur OAB contient le triangle OAB et tient dans le triangle OAC
<svg viewBox="0 0 300 270">
<title>Quart de cercle de rayon 1 : triangle OAB, secteur OAB et triangle OAC, H projeté de B</title>
<polygon points="34.5,232.0 219.3,232.0 163.3,100.7" fill="#0f6e56" opacity="0.14"/>
<polyline points="34.5,49.0 36.0,49.0 37.6,49.0 39.1,49.0 40.6,49.1 42.2,49.1 43.7,49.2 45.3,49.3 46.8,49.4 48.3,49.5 49.9,49.6 51.4,49.7 53.0,49.9 54.5,50.0 56.0,50.2 57.6,50.4 59.1,50.6 60.7,50.8 62.2,51.0 63.7,51.3 65.3,51.5 66.8,51.8 68.4,52.1 69.9,52.3 71.4,52.7 73.0,53.0 74.5,53.3 76.1,53.6 77.6,54.0 79.1,54.4 80.7,54.8 82.2,55.2 83.8,55.6 85.3,56.0 86.9,56.5 88.4,56.9 89.9,57.4 91.5,57.9 93.0,58.4 94.6,58.9 96.1,59.4 97.6,60.0 99.2,60.5 100.7,61.1 102.3,61.7 103.8,62.3 105.3,62.9 106.9,63.6 108.4,64.2 110.0,64.9 111.5,65.6 113.0,66.3 114.6,67.0 116.1,67.8 117.7,68.5 119.2,69.3 120.7,70.1 122.3,70.9 123.8,71.8 125.4,72.6 126.9,73.5 128.4,74.4 130.0,75.3 131.5,76.2 133.1,77.2 134.6,78.1 136.1,79.1 137.7,80.1 139.2,81.2 140.8,82.2 142.3,83.3 143.8,84.4 145.4,85.6 146.9,86.7 148.5,87.9 150.0,89.1 151.5,90.4 153.1,91.6 154.6,92.9 156.2,94.2 157.7,95.6 159.2,97.0 160.8,98.4 162.3,99.8 163.9,101.3 165.4,102.8 166.9,104.4 168.5,105.9 170.0,107.6 171.6,109.2 173.1,110.9 174.6,112.7 176.2,114.5 177.7,116.3 179.3,118.2 180.8,120.2 182.3,122.2 183.9,124.2 185.4,126.4 187.0,128.6 188.5,130.8 190.0,133.2 191.6,135.6 193.1,138.1 194.7,140.7 196.2,143.4 197.7,146.2 199.3,149.2 200.8,152.2 202.4,155.5 203.9,158.9 205.4,162.5 207.0,166.3 208.5,170.4 210.1,174.9 211.6,179.7 213.1,185.2 214.7,191.4 216.2,198.7 217.8,208.4 219.3,232.0" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="34.5" y1="232.0" x2="256.3" y2="232.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.5" y1="232.0" x2="34.5" y2="34.3" stroke="#0f172a" stroke-width="1.4"/>
<line x1="34.5" y1="232.0" x2="219.3" y2="43.5" stroke="#0f172a" stroke-width="1.6"/>
<line x1="219.3" y1="232.0" x2="219.3" y2="43.5" stroke="#b45309" stroke-width="2.4"/>
<line x1="219.3" y1="232.0" x2="163.3" y2="100.7" stroke="#0f6e56" stroke-width="2"/>
<line x1="163.3" y1="232.0" x2="163.3" y2="100.7" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="34.5" cy="232.0" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="219.3" cy="232.0" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="163.3" cy="100.7" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="219.3" cy="43.5" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="163.3" cy="232.0" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<text x="24.5" y="246.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="219.3" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="155.3" y="93.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="231.3" y="43.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<text x="163.3" y="248.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<text x="75.4" y="226.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<polyline points="60.4,232.0 60.3,231.0 60.3,230.0 60.2,229.0 60.0,227.9 59.8,226.9 59.6,225.9 59.4,224.9 59.0,224.0 58.7,223.0 58.3,222.0 57.9,221.1 57.4,220.2 56.9,219.3 56.4,218.4 55.8,217.6 55.2,216.7 54.6,215.9 53.9,215.1 53.2,214.4 52.5,213.6" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/>
</svg>
:::

Les trois aires, rangées de la plus petite à la plus grande, donnent sin x/2 ≤ x/2 ≤ sin x/(2 cos x).

::: exemple D’où viennent ces limites

1. Pour 0 < x < π/2, les aires donnent sin x ≤ x ≤ sin x / cos x, donc cos x ≤ sin x / x ≤ 1.
2. Par parité, c’est encore vrai pour −π/2 < x < 0 : l’écart |sin x / x − 1| est au plus |cos x − 1|, qui tend vers 0. D’où la limite 1.
3. (1 − cos x)/x² = (sin x / x)² × 1/(1 + cos x), qui tend vers 1 × 1/2.
4. Enfin (1 − cos x)/x = x × (1 − cos x)/x², qui tend vers 0 × 1/2 = 0.

:::

::: propriete
Pour a ≠ 0, quand x tend vers 0, le réel ax tend vers 0, donc sin(ax)/(ax) tend vers 1 et **sin(ax)/x tend vers a**.
:::

::: exemple Un quotient de deux sinus

sin 3x / sin 4x = (sin 3x / x) / (sin 4x / x), pour x non nul voisin de 0.
La limite en 0 est donc 3/4.

:::

::: piege
**Erreur : lire 1 devant tout quotient « sinus sur x ».** Dire que sin 5x / x tend vers 1 est tentant à cause de la forme. La limite usuelle demande le même réel en haut et en bas : sin 5x / x = 5 × sin 5x/(5x), qui tend vers 5.
:::

::: verifie À toi : avec un cosinus
Quelle est la limite en 0 de (1 − cos 2x)/x² ?

---

On écrit (1 − cos 2x)/x² = 4 × (1 − cos 2x)/(2x)², qui tend vers 4 × 1/2 = 2.
:::

::: retenir
Faire apparaître le même réel dans le sinus (ou le cosinus) et au dénominateur, puis appliquer la limite usuelle.
:::

## 📐 Dériver sinus et cosinus

La limite de sin h / h dit que la courbe de sin a pour pente 1 à l’origine.
Quelle est sa pente en un réel quelconque ?

::: propriete
sin et cos sont dérivables sur ℝ, et pour tout réel x : **(sin)′(x) = cos x** et **(cos)′(x) = −sin x**.
:::

::: figure La pente vaut 1 en O, puis 0 au sommet : ce sont cos 0 et cos(π/2)
<svg viewBox="0 0 340 210">
<title>Courbe de sin sur [0 ; π] avec sa tangente y = x en O et sa tangente horizontale au point d’abscisse π/2</title>
<line x1="10.0" y1="156.9" x2="334.0" y2="156.9" stroke="#0f172a" stroke-width="1.4"/>
<line x1="60.0" y1="200.0" x2="60.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,156.9 326.0,152.9 326.0,160.9" fill="#0f172a"/>
<polygon points="60.0,6.0 56.0,14.0 64.0,14.0" fill="#0f172a"/>
<text x="330.0" y="149.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="70.0" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="52.0" y="169.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="60.0,156.9 61.4,155.5 62.9,154.0 64.3,152.6 65.8,151.1 67.2,149.6 68.6,148.2 70.1,146.8 71.5,145.3 73.0,143.9 74.4,142.4 75.8,141.0 77.3,139.6 78.7,138.2 80.2,136.8 81.6,135.4 83.0,134.0 84.5,132.6 85.9,131.2 87.4,129.9 88.8,128.5 90.2,127.2 91.7,125.9 93.1,124.5 94.6,123.2 96.0,122.0 97.4,120.7 98.9,119.4 100.3,118.2 101.8,116.9 103.2,115.7 104.6,114.5 106.1,113.3 107.5,112.2 109.0,111.0 110.4,109.9 111.8,108.7 113.3,107.7 114.7,106.6 116.2,105.5 117.6,104.5 119.0,103.5 120.5,102.5 121.9,101.5 123.4,100.5 124.8,99.6 126.2,98.7 127.7,97.8 129.1,96.9 130.6,96.1 132.0,95.2 133.4,94.5 134.9,93.7 136.3,92.9 137.8,92.2 139.2,91.5 140.6,90.8 142.1,90.2 143.5,89.6 145.0,89.0 146.4,88.4 147.8,87.9 149.3,87.3 150.7,86.8 152.2,86.4 153.6,85.9 155.0,85.5 156.5,85.2 157.9,84.8 159.4,84.5 160.8,84.2 162.2,83.9 163.7,83.7 165.1,83.4 166.6,83.3 168.0,83.1 169.4,83.0 170.9,82.9 172.3,82.8 173.8,82.8 175.2,82.8 176.6,82.8 178.1,82.8 179.5,82.9 181.0,83.0 182.4,83.1 183.8,83.3 185.3,83.4 186.7,83.7 188.2,83.9 189.6,84.2 191.0,84.5 192.5,84.8 193.9,85.2 195.4,85.5 196.8,85.9 198.2,86.4 199.7,86.8 201.1,87.3 202.5,87.9 204.0,88.4 205.4,89.0 206.9,89.6 208.3,90.2 209.7,90.8 211.2,91.5 212.6,92.2 214.1,92.9 215.5,93.7 216.9,94.5 218.4,95.2 219.8,96.1 221.3,96.9 222.7,97.8 224.1,98.7 225.6,99.6 227.0,100.5 228.5,101.5 229.9,102.5 231.3,103.5 232.8,104.5 234.2,105.5 235.7,106.6 237.1,107.7 238.5,108.7 240.0,109.9 241.4,111.0 242.9,112.2 244.3,113.3 245.7,114.5 247.2,115.7 248.6,116.9 250.1,118.2 251.5,119.4 252.9,120.7 254.4,122.0 255.8,123.2 257.3,124.5 258.7,125.9 260.1,127.2 261.6,128.5 263.0,129.9 264.5,131.2 265.9,132.6 267.3,134.0 268.8,135.4 270.2,136.8 271.7,138.2 273.1,139.6 274.5,141.0 276.0,142.4 277.4,143.9 278.9,145.3 280.3,146.8 281.7,148.2 283.2,149.6 284.6,151.1 286.1,152.6 287.5,154.0 288.9,155.5 290.4,156.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="60.0,156.9 71.0,145.8 82.0,134.7 93.0,123.5 104.0,112.4 115.0,101.3 126.0,90.2 137.0,79.0 148.0,67.9 159.0,56.8 170.0,45.7" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="109.2" y1="82.8" x2="241.2" y2="82.8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="60.0" cy="156.9" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="175.2" cy="82.8" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="175.2" y1="156.9" x2="175.2" y2="82.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="175.2" y1="153.9" x2="175.2" y2="159.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="175.2" y="171.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text>
<line x1="290.4" y1="153.9" x2="290.4" y2="159.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="290.4" y="171.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text>
<line x1="57.0" y1="82.8" x2="63.0" y2="82.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="53.0" y="86.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="174.0" y="45.7" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x</text>
<text x="245.2" y="82.8" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1</text>
<text x="264.7" y="119.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sin</text>
</svg>
:::

La dérivée de sin se lit sur cos : positive sur ]−π/2 ; π/2[, où sin monte.

::: exemple Un produit puis une somme : h(x) = x sin x + cos x

1. (x sin x)′ = 1 × sin x + x × cos x.
2. (cos x)′ = −sin x.
3. En additionnant, h′(x) = x cos x.

:::

::: exemple Une limite lue comme un nombre dérivé

1. (sin x − 1/2)/(x − π/6) est le quotient (sin x − sin(π/6))/(x − π/6).
2. Sa limite en π/6 est le nombre dérivé de sin en π/6, soit cos(π/6) = √3/2.

:::

::: propriete
Approximation affine : f(a + h) ≈ f(a) + f′(a)h pour h voisin de 0. En 0 : sin h ≈ h et cos h ≈ 1. Par exemple sin 0,02 ≈ 0,02.
:::

::: piege
**Erreur : oublier le signe moins du cosinus.** Écrire (cos x)′ = sin x est tentant, car (sin x)′ = cos x sans signe. Or cos décroît sur [0 ; π], où sin est positif : la dérivée doit y être négative.
:::

::: verifie À toi : une puissance
Dérive f(x) = cos³x.

---

Avec u = cos, (u³)′ = 3u²u′ : f′(x) = −3 cos²x sin x.
:::

::: retenir
sin se dérive en cos ; cos se dérive en −sin ; les règles du produit et des puissances restent valables.
:::

## 📈 La fonction tangente

La pente d’une demi-droite d’angle x avec l’axe des abscisses est sin x / cos x.
Comment varie cette pente quand l’angle grandit ?

::: definition
La fonction **tangente** est tan : x ↦ sin x / cos x, définie pour x ≠ π/2 + kπ, k ∈ ℤ.
:::

::: propriete
tan est impaire, périodique de période π, et dérivable en tout réel de son domaine, avec **(tan)′(x) = 1 + tan²x**.
Sur ]−π/2 ; π/2[, elle croît de −∞ à +∞ : les droites x = π/2 + kπ sont des asymptotes verticales.
:::

::: figure Trois branches identiques, décalées de π, chacune croissante entre deux asymptotes
<svg viewBox="0 0 340 260">
<title>Courbe de tan en trois branches, avec ses asymptotes verticales en pointillés</title>
<line x1="10.0" y1="130.0" x2="334.0" y2="130.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="170.0" y1="250.0" x2="170.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,130.0 326.0,126.0 326.0,134.0" fill="#0f172a"/>
<polygon points="170.0,6.0 166.0,14.0 174.0,14.0" fill="#0f172a"/>
<text x="330.0" y="123.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="180.0" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="162.0" y="143.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="47.1,233.6 47.9,223.1 48.6,214.4 49.3,207.0 50.1,200.7 50.8,195.3 51.5,190.6 52.3,186.4 53.0,182.7 53.7,179.3 54.4,176.3 55.2,173.6 55.9,171.0 56.6,168.7 57.4,166.6 58.1,164.6 58.8,162.8 59.5,161.0 60.3,159.4 61.0,157.9 61.7,156.4 62.5,155.1 63.2,153.8 63.9,152.5 64.6,151.4 65.4,150.2 66.1,149.1 66.8,148.1 67.6,147.1 68.3,146.1 69.0,145.2 69.8,144.3 70.5,143.4 71.2,142.5 71.9,141.7 72.7,140.9 73.4,140.1 74.1,139.3 74.9,138.5 75.6,137.8 76.3,137.0 77.0,136.3 77.8,135.6 78.5,134.9 79.2,134.2 80.0,133.5 80.7,132.8 81.4,132.1 82.1,131.4 82.9,130.7 83.6,130.0 84.3,129.3 85.1,128.6 85.8,127.9 86.5,127.2 87.3,126.5 88.0,125.8 88.7,125.1 89.4,124.4 90.2,123.7 90.9,123.0 91.6,122.2 92.4,121.5 93.1,120.7 93.8,119.9 94.5,119.1 95.3,118.3 96.0,117.5 96.7,116.6 97.5,115.7 98.2,114.8 98.9,113.9 99.6,112.9 100.4,111.9 101.1,110.9 101.8,109.8 102.6,108.6 103.3,107.5 104.0,106.2 104.8,104.9 105.5,103.6 106.2,102.1 106.9,100.6 107.7,99.0 108.4,97.2 109.1,95.4 109.9,93.4 110.6,91.3 111.3,89.0 112.0,86.4 112.8,83.7 113.5,80.7 114.2,77.3 115.0,73.6 115.7,69.4 116.4,64.7 117.1,59.3 117.9,53.0 118.6,45.6 119.3,36.9 120.1,26.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="133.5,233.6 134.3,223.1 135.0,214.4 135.7,207.0 136.5,200.7 137.2,195.3 137.9,190.6 138.6,186.4 139.4,182.7 140.1,179.3 140.8,176.3 141.6,173.6 142.3,171.0 143.0,168.7 143.7,166.6 144.5,164.6 145.2,162.8 145.9,161.0 146.7,159.4 147.4,157.9 148.1,156.4 148.9,155.1 149.6,153.8 150.3,152.5 151.0,151.4 151.8,150.2 152.5,149.1 153.2,148.1 154.0,147.1 154.7,146.1 155.4,145.2 156.1,144.3 156.9,143.4 157.6,142.5 158.3,141.7 159.1,140.9 159.8,140.1 160.5,139.3 161.2,138.5 162.0,137.8 162.7,137.0 163.4,136.3 164.2,135.6 164.9,134.9 165.6,134.2 166.4,133.5 167.1,132.8 167.8,132.1 168.5,131.4 169.3,130.7 170.0,130.0 170.7,129.3 171.5,128.6 172.2,127.9 172.9,127.2 173.6,126.5 174.4,125.8 175.1,125.1 175.8,124.4 176.6,123.7 177.3,123.0 178.0,122.2 178.8,121.5 179.5,120.7 180.2,119.9 180.9,119.1 181.7,118.3 182.4,117.5 183.1,116.6 183.9,115.7 184.6,114.8 185.3,113.9 186.0,112.9 186.8,111.9 187.5,110.9 188.2,109.8 189.0,108.6 189.7,107.5 190.4,106.2 191.1,104.9 191.9,103.6 192.6,102.1 193.3,100.6 194.1,99.0 194.8,97.2 195.5,95.4 196.3,93.4 197.0,91.3 197.7,89.0 198.4,86.4 199.2,83.7 199.9,80.7 200.6,77.3 201.4,73.6 202.1,69.4 202.8,64.7 203.5,59.3 204.3,53.0 205.0,45.6 205.7,36.9 206.5,26.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="219.9,233.6 220.7,223.1 221.4,214.4 222.1,207.0 222.9,200.7 223.6,195.3 224.3,190.6 225.0,186.4 225.8,182.7 226.5,179.3 227.2,176.3 228.0,173.6 228.7,171.0 229.4,168.7 230.1,166.6 230.9,164.6 231.6,162.8 232.3,161.0 233.1,159.4 233.8,157.9 234.5,156.4 235.2,155.1 236.0,153.8 236.7,152.5 237.4,151.4 238.2,150.2 238.9,149.1 239.6,148.1 240.4,147.1 241.1,146.1 241.8,145.2 242.5,144.3 243.3,143.4 244.0,142.5 244.7,141.7 245.5,140.9 246.2,140.1 246.9,139.3 247.6,138.5 248.4,137.8 249.1,137.0 249.8,136.3 250.6,135.6 251.3,134.9 252.0,134.2 252.7,133.5 253.5,132.8 254.2,132.1 254.9,131.4 255.7,130.7 256.4,130.0 257.1,129.3 257.9,128.6 258.6,127.9 259.3,127.2 260.0,126.5 260.8,125.8 261.5,125.1 262.2,124.4 263.0,123.7 263.7,123.0 264.4,122.2 265.1,121.5 265.9,120.7 266.6,119.9 267.3,119.1 268.1,118.3 268.8,117.5 269.5,116.6 270.2,115.7 271.0,114.8 271.7,113.9 272.4,112.9 273.2,111.9 273.9,110.9 274.6,109.8 275.4,108.6 276.1,107.5 276.8,106.2 277.5,104.9 278.3,103.6 279.0,102.1 279.7,100.6 280.5,99.0 281.2,97.2 281.9,95.4 282.6,93.4 283.4,91.3 284.1,89.0 284.8,86.4 285.6,83.7 286.3,80.7 287.0,77.3 287.7,73.6 288.5,69.4 289.2,64.7 289.9,59.3 290.7,53.0 291.4,45.6 292.1,36.9 292.9,26.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="40.4" y1="241.4" x2="40.4" y2="21.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="40.4" y1="127.0" x2="40.4" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="22.4" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3π/2</text>
<line x1="126.8" y1="241.4" x2="126.8" y2="21.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="126.8" y1="127.0" x2="126.8" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="142.8" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π/2</text>
<line x1="213.2" y1="241.4" x2="213.2" y2="21.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="213.2" y1="127.0" x2="213.2" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="224.2" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text>
<line x1="299.6" y1="241.4" x2="299.6" y2="21.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="299.6" y1="127.0" x2="299.6" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="317.6" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3π/2</text>
<line x1="256.4" y1="127.0" x2="256.4" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="265.4" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text>
<line x1="83.6" y1="127.0" x2="83.6" y2="133.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="74.6" y="145.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text>
</svg>
:::

La branche centrale se recopie par translations kπ i⃗.

::: exemple La dérivée et la tangente en π/4

1. tan = sin / cos, et la règle du quotient donne (cos x × cos x − sin x × (−sin x))/cos²x.
2. Cela vaut 1/cos²x, c’est-à-dire 1 + tan²x, qui est positif.
3. tan(π/4) = 1 et la pente vaut 1 + 1² = 2.
4. La tangente en π/4 a pour équation y = 2x + 1 − π/2.

:::

::: piege
**Erreur : « tan est croissante sur son ensemble de définition ».** La dérivée est partout positive, d’où la tentation. Or π/4 < 3π/4 et tan(π/4) = 1 > tan(3π/4) = −1. La croissance ne vaut que sur chaque intervalle ]−π/2 + kπ ; π/2 + kπ[.
:::

::: verifie À toi : deux limites usuelles
Quelle est la limite en 0 de tan 2x / sin x ?

---

tan x / x = (sin x / x) × 1/cos x tend vers 1. Donc (tan 2x / x) / (sin x / x) tend vers 2/1 = 2.
:::

::: retenir
tan : période π, impaire, dérivée 1 + tan²x, asymptotes aux zéros de cos.
:::

## 🎚️ Les fonctions sin(ωx + φ) et cos(ωx + φ)

Une tension alternative s’écrit U(t) = U_m sin(ωt + φ), où U_m est la tension maximale.
Au bout de quelle durée se répète-t-elle ?

::: propriete
Soit ω ≠ 0 et φ deux réels. f : x ↦ sin(ωx + φ) et g : x ↦ cos(ωx + φ) sont périodiques de période 2π/ω et dérivables sur ℝ :
f′(x) = ω cos(ωx + φ) et g′(x) = −ω sin(ωx + φ).

Si ω < 0, le réel 2π/|ω| est aussi une période, positive.
:::

::: exemple Étudier f(x) = sin(2x + π/3)

1. La période est π : on étudie sur [0 ; π].
2. f′(x) = 2 cos(2x + π/3), nulle pour 2x + π/3 = π/2 ou 3π/2, soit x = π/12 ou 7π/12.
3. f croît sur [0 ; π/12], décroît sur [π/12 ; 7π/12], croît sur [7π/12 ; π].
4. f(0) = √3/2, f(π/12) = 1, f(7π/12) = −1 et f(π) = √3/2.

:::

::: figure Un motif complet de longueur π : un sommet en π/12, un creux en 7π/12, deux tangentes horizontales
<svg viewBox="0 0 340 200">
<title>Courbe de sin(2x + π/3) sur [0 ; π] : maximum au point d’abscisse π/12, minimum au point d’abscisse 7π/12</title>
<line x1="10.0" y1="102.7" x2="334.0" y2="102.7" stroke="#0f172a" stroke-width="1.4"/>
<line x1="43.3" y1="190.0" x2="43.3" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,102.7 326.0,98.7 326.0,106.7" fill="#0f172a"/>
<polygon points="43.3,6.0 39.3,14.0 47.3,14.0" fill="#0f172a"/>
<text x="330.0" y="95.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="53.3" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="35.3" y="115.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="43.3,55.8 44.8,54.7 46.4,53.8 47.9,52.9 49.4,52.1 50.9,51.4 52.5,50.7 54.0,50.2 55.5,49.7 57.1,49.3 58.6,49.0 60.1,48.7 61.7,48.6 63.2,48.5 64.7,48.5 66.3,48.6 67.8,48.8 69.3,49.1 70.8,49.4 72.4,49.9 73.9,50.4 75.4,51.0 77.0,51.6 78.5,52.4 80.0,53.2 81.6,54.1 83.1,55.1 84.6,56.1 86.2,57.3 87.7,58.5 89.2,59.7 90.8,61.0 92.3,62.4 93.8,63.9 95.3,65.4 96.9,67.0 98.4,68.6 99.9,70.3 101.5,72.0 103.0,73.8 104.5,75.6 106.1,77.5 107.6,79.4 109.1,81.3 110.7,83.3 112.2,85.3 113.7,87.3 115.2,89.4 116.8,91.4 118.3,93.5 119.8,95.6 121.4,97.8 122.9,99.9 124.4,102.0 126.0,104.1 127.5,106.3 129.0,108.4 130.6,110.5 132.1,112.6 133.6,114.7 135.2,116.7 136.7,118.8 138.2,120.8 139.7,122.8 141.3,124.8 142.8,126.7 144.3,128.6 145.9,130.4 147.4,132.2 148.9,134.0 150.5,135.7 152.0,137.4 153.5,139.0 155.1,140.5 156.6,142.0 158.1,143.5 159.6,144.8 161.2,146.1 162.7,147.4 164.2,148.5 165.8,149.6 167.3,150.7 168.8,151.6 170.4,152.5 171.9,153.3 173.4,154.0 175.0,154.7 176.5,155.2 178.0,155.7 179.6,156.1 181.1,156.4 182.6,156.7 184.1,156.8 185.7,156.9 187.2,156.9 188.7,156.8 190.3,156.6 191.8,156.3 193.3,156.0 194.9,155.6 196.4,155.1 197.9,154.5 199.5,153.8 201.0,153.0 202.5,152.2 204.0,151.3 205.6,150.3 207.1,149.3 208.6,148.2 210.2,147.0 211.7,145.7 213.2,144.4 214.8,143.0 216.3,141.5 217.8,140.0 219.4,138.4 220.9,136.8 222.4,135.1 224.0,133.4 225.5,131.6 227.0,129.8 228.5,127.9 230.1,126.0 231.6,124.1 233.1,122.1 234.7,120.1 236.2,118.1 237.7,116.0 239.3,114.0 240.8,111.9 242.3,109.8 243.9,107.7 245.4,105.5 246.9,103.4 248.4,101.3 250.0,99.2 251.5,97.0 253.0,94.9 254.6,92.8 256.1,90.7 257.6,88.7 259.2,86.6 260.7,84.6 262.2,82.6 263.8,80.7 265.3,78.7 266.8,76.9 268.4,75.0 269.9,73.2 271.4,71.4 272.9,69.7 274.5,68.1 276.0,66.4 277.5,64.9 279.1,63.4 280.6,62.0 282.1,60.6 283.7,59.3 285.2,58.0 286.7,56.9 288.3,55.8" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="63.7" y1="102.7" x2="63.7" y2="48.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="63.7" cy="48.5" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="36.4" y1="48.5" x2="91.0" y2="48.5" stroke="#b45309" stroke-width="2"/>
<line x1="186.2" y1="102.7" x2="186.2" y2="156.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="186.2" cy="156.9" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="158.9" y1="156.9" x2="213.5" y2="156.9" stroke="#b45309" stroke-width="2"/>
<line x1="63.7" y1="99.7" x2="63.7" y2="105.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="69.7" y="117.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/12</text>
<line x1="186.2" y1="99.7" x2="186.2" y2="105.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="186.2" y="94.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7π/12</text>
<line x1="288.3" y1="99.7" x2="288.3" y2="105.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="288.3" y="117.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text>
<line x1="40.3" y1="48.5" x2="46.3" y2="48.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="36.3" y="52.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<line x1="40.3" y1="156.9" x2="46.3" y2="156.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="36.3" y="160.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
</svg>
:::

::: piege
**Erreur : prendre 2π ou 2πω pour la période.** Pour cos 3x, répondre 6π est tentant car 3 multiplie x. Mais le « tour » est fini quand 3x a augmenté de 2π, donc quand x a augmenté de 2π/3.
:::

::: verifie À toi : une autre pulsation
Soit g(x) = cos(πx/4). Donne une période et g′(x).

---

ω = π/4, donc 2π/ω = 8 est une période. Et g′(x) = −(π/4) sin(πx/4).
:::

::: retenir
Période 2π/ω (ω > 0) ; dériver fait sortir le facteur ω.
:::

## 🔍 Lire une sinusoïde ; équations et inéquations

Un oscilloscope affiche la courbe ci-dessous, de la forme y = a sin(ωx + φ) avec a > 0 et ω > 0.
Quels sont a, ω et φ ?

::: figure La courbe part de 1,5, atteint son premier sommet en 2π/3 et son premier creux en 8π/3
<svg viewBox="0 0 340 210">
<title>Sinusoïde entre 0 et 4π : valeur 1,5 en 0, maximum 3 en 2π/3, minimum −3 en 8π/3</title>
<line x1="10.0" y1="107.3" x2="334.0" y2="107.3" stroke="#0f172a" stroke-width="1.4"/>
<line x1="49.3" y1="200.0" x2="49.3" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="334.0,107.3 326.0,103.3 326.0,111.3" fill="#0f172a"/>
<polygon points="49.3,6.0 45.3,14.0 53.3,14.0" fill="#0f172a"/>
<text x="330.0" y="100.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="59.3" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="41.3" y="120.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="49.3,73.1 50.9,70.7 52.6,68.5 54.2,66.3 55.8,64.2 57.5,62.1 59.1,60.2 60.7,58.2 62.4,56.4 64.0,54.6 65.6,53.0 67.3,51.4 68.9,49.9 70.5,48.4 72.2,47.1 73.8,45.9 75.4,44.7 77.1,43.7 78.7,42.7 80.4,41.9 82.0,41.2 83.6,40.5 85.3,40.0 86.9,39.5 88.5,39.2 90.2,39.0 91.8,38.8 93.4,38.8 95.1,38.9 96.7,39.1 98.3,39.4 100.0,39.8 101.6,40.3 103.2,40.9 104.9,41.6 106.5,42.5 108.1,43.4 109.8,44.4 111.4,45.5 113.0,46.7 114.7,48.0 116.3,49.4 117.9,50.9 119.6,52.4 121.2,54.1 122.8,55.8 124.5,57.6 126.1,59.5 127.8,61.5 129.4,63.5 131.0,65.6 132.7,67.8 134.3,70.0 135.9,72.3 137.6,74.6 139.2,77.0 140.8,79.4 142.5,81.9 144.1,84.4 145.7,87.0 147.4,89.6 149.0,92.2 150.6,94.8 152.3,97.5 153.9,100.1 155.5,102.8 157.2,105.5 158.8,108.2 160.4,110.9 162.1,113.5 163.7,116.2 165.3,118.9 167.0,121.5 168.6,124.1 170.2,126.7 171.9,129.3 173.5,131.8 175.2,134.3 176.8,136.8 178.4,139.2 180.1,141.5 181.7,143.8 183.3,146.1 185.0,148.2 186.6,150.4 188.2,152.4 189.9,154.4 191.5,156.3 193.1,158.2 194.8,159.9 196.4,161.6 198.0,163.2 199.7,164.7 201.3,166.1 202.9,167.4 204.6,168.7 206.2,169.8 207.8,170.9 209.5,171.8 211.1,172.7 212.7,173.4 214.4,174.1 216.0,174.6 217.6,175.0 219.3,175.4 220.9,175.6 222.6,175.7 224.2,175.7 225.8,175.6 227.5,175.5 229.1,175.2 230.7,174.8 232.4,174.2 234.0,173.6 235.6,172.9 237.3,172.1 238.9,171.2 240.5,170.2 242.2,169.1 243.8,167.9 245.4,166.6 247.1,165.2 248.7,163.7 250.3,162.1 252.0,160.5 253.6,158.8 255.2,156.9 256.9,155.1 258.5,153.1 260.1,151.1 261.8,149.0 263.4,146.8 265.0,144.6 266.7,142.3 268.3,139.9 270.0,137.6 271.6,135.1 273.2,132.7 274.9,130.1 276.5,127.6 278.1,125.0 279.8,122.4 281.4,119.8 283.0,117.1 284.7,114.4 286.3,111.8 287.9,109.1 289.6,106.4 291.2,103.7 292.8,101.0 294.5,98.3 296.1,95.7 297.7,93.0 299.4,90.4 301.0,87.8 302.6,85.3 304.3,82.7 305.9,80.3 307.5,77.8 309.2,75.4 310.8,73.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="49.3" cy="73.1" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="92.9" cy="38.8" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="49.3" y1="38.8" x2="92.9" y2="38.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="92.9" y1="107.3" x2="92.9" y2="38.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="49.3" y1="175.7" x2="223.6" y2="175.7" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="223.6" cy="175.7" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="92.9" y1="104.3" x2="92.9" y2="110.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="92.9" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2π/3</text>
<line x1="223.6" y1="104.3" x2="223.6" y2="110.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="223.6" y="99.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8π/3</text>
<line x1="310.8" y1="104.3" x2="310.8" y2="110.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="310.8" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4π</text>
<line x1="46.3" y1="38.8" x2="52.3" y2="38.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="42.3" y="42.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="46.3" y1="175.7" x2="52.3" y2="175.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="42.3" y="179.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text>
<line x1="46.3" y1="73.1" x2="52.3" y2="73.1" stroke="#0f172a" stroke-width="1.4"/>
<text x="42.3" y="77.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text>
</svg>
:::

::: methode
1. **a** (amplitude) : la valeur maximale.
2. **T** : la distance entre deux sommets, ou le double de la distance d’un sommet au creux suivant ; puis ω = 2π/T.
3. **φ** : la valeur en 0 donne sin φ ; le sens de variation en 0 donne le signe de cos φ.
:::

::: exemple La courbe de l’oscilloscope

1. a = 3, T = 2 × (8π/3 − 2π/3) = 4π, donc ω = 1/2.
2. f(0) = 1,5 donne sin φ = 1/2 ; la courbe monte en 0, donc cos φ > 0 : φ = π/6 convient.
3. y = 3 sin(x/2 + π/6). Ajouter 2kπ à φ ne change rien.

:::

::: propriete
Lu sur le cercle, avec k ∈ ℤ :

- cos X = cos α ⇔ X = α + 2kπ ou X = −α + 2kπ.
- sin X = sin α ⇔ X = α + 2kπ ou X = π − α + 2kπ.
- tan X = tan α ⇔ X = α + kπ (X et α dans le domaine).
:::

::: figure Les points de l’arc vert ont une ordonnée au moins égale à 1/2
<svg viewBox="0 0 280 270">
<title>Cercle trigonométrique et droite d’ordonnée 1/2 : l’arc situé au-dessus va de π/6 à 5π/6</title>
<line x1="10.0" y1="135.0" x2="274.0" y2="135.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="140.0" y1="260.0" x2="140.0" y2="6.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="274.0,135.0 266.0,131.0 266.0,139.0" fill="#0f172a"/>
<polygon points="140.0,6.0 136.0,14.0 144.0,14.0" fill="#0f172a"/>
<text x="270.0" y="128.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="150.0" y="13.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<polyline points="48.1,135.0 49.3,120.6 50.4,114.7 51.6,110.2 52.7,106.4 53.9,103.1 55.0,100.2 56.2,97.6 57.3,95.1 58.5,92.8 59.6,90.7 60.8,88.7 61.9,86.8 63.1,85.0 64.2,83.3 65.4,81.6 66.5,80.1 67.7,78.6 68.8,77.2 70.0,75.8 71.1,74.5 72.3,73.2 73.4,72.0 74.6,70.8 75.7,69.6 76.9,68.5 78.0,67.5 79.1,66.4 80.3,65.4 81.4,64.5 82.6,63.5 83.7,62.6 84.9,61.8 86.0,60.9 87.2,60.1 88.3,59.3 89.5,58.6 90.6,57.8 91.8,57.1 92.9,56.4 94.1,55.7 95.2,55.1 96.4,54.4 97.5,53.8 98.7,53.3 99.8,52.7 101.0,52.1 102.1,51.6 103.3,51.1 104.4,50.6 105.6,50.1 106.7,49.7 107.9,49.3 109.0,48.8 110.1,48.4 111.3,48.0 112.4,47.7 113.6,47.3 114.7,47.0 115.9,46.7 117.0,46.4 118.2,46.1 119.3,45.8 120.5,45.6 121.6,45.3 122.8,45.1 123.9,44.9 125.1,44.7 126.2,44.5 127.4,44.3 128.5,44.2 129.7,44.0 130.8,43.9 132.0,43.8 133.1,43.7 134.3,43.6 135.4,43.6 136.6,43.5 137.7,43.5 138.9,43.5 140.0,43.5 141.1,43.5 142.3,43.5 143.4,43.5 144.6,43.6 145.7,43.6 146.9,43.7 148.0,43.8 149.2,43.9 150.3,44.0 151.5,44.2 152.6,44.3 153.8,44.5 154.9,44.7 156.1,44.9 157.2,45.1 158.4,45.3 159.5,45.6 160.7,45.8 161.8,46.1 163.0,46.4 164.1,46.7 165.3,47.0 166.4,47.3 167.6,47.7 168.7,48.0 169.9,48.4 171.0,48.8 172.1,49.3 173.3,49.7 174.4,50.1 175.6,50.6 176.7,51.1 177.9,51.6 179.0,52.1 180.2,52.7 181.3,53.3 182.5,53.8 183.6,54.4 184.8,55.1 185.9,55.7 187.1,56.4 188.2,57.1 189.4,57.8 190.5,58.6 191.7,59.3 192.8,60.1 194.0,60.9 195.1,61.8 196.3,62.6 197.4,63.5 198.6,64.5 199.7,65.4 200.9,66.4 202.0,67.5 203.1,68.5 204.3,69.6 205.4,70.8 206.6,72.0 207.7,73.2 208.9,74.5 210.0,75.8 211.2,77.2 212.3,78.6 213.5,80.1 214.6,81.6 215.8,83.3 216.9,85.0 218.1,86.8 219.2,88.7 220.4,90.7 221.5,92.8 222.7,95.1 223.8,97.6 225.0,100.2 226.1,103.1 227.3,106.4 228.4,110.2 229.6,114.7 230.7,120.6 231.9,135.0" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="48.1,135.0 49.3,149.4 50.4,155.3 51.6,159.8 52.7,163.6 53.9,166.9 55.0,169.8 56.2,172.4 57.3,174.9 58.5,177.2 59.6,179.3 60.8,181.3 61.9,183.2 63.1,185.0 64.2,186.7 65.4,188.4 66.5,189.9 67.7,191.4 68.8,192.8 70.0,194.2 71.1,195.5 72.3,196.8 73.4,198.0 74.6,199.2 75.7,200.4 76.9,201.5 78.0,202.5 79.1,203.6 80.3,204.6 81.4,205.5 82.6,206.5 83.7,207.4 84.9,208.2 86.0,209.1 87.2,209.9 88.3,210.7 89.5,211.4 90.6,212.2 91.8,212.9 92.9,213.6 94.1,214.3 95.2,214.9 96.4,215.6 97.5,216.2 98.7,216.7 99.8,217.3 101.0,217.9 102.1,218.4 103.3,218.9 104.4,219.4 105.6,219.9 106.7,220.3 107.9,220.7 109.0,221.2 110.1,221.6 111.3,222.0 112.4,222.3 113.6,222.7 114.7,223.0 115.9,223.3 117.0,223.6 118.2,223.9 119.3,224.2 120.5,224.4 121.6,224.7 122.8,224.9 123.9,225.1 125.1,225.3 126.2,225.5 127.4,225.7 128.5,225.8 129.7,226.0 130.8,226.1 132.0,226.2 133.1,226.3 134.3,226.4 135.4,226.4 136.6,226.5 137.7,226.5 138.9,226.5 140.0,226.5 141.1,226.5 142.3,226.5 143.4,226.5 144.6,226.4 145.7,226.4 146.9,226.3 148.0,226.2 149.2,226.1 150.3,226.0 151.5,225.8 152.6,225.7 153.8,225.5 154.9,225.3 156.1,225.1 157.2,224.9 158.4,224.7 159.5,224.4 160.7,224.2 161.8,223.9 163.0,223.6 164.1,223.3 165.3,223.0 166.4,222.7 167.6,222.3 168.7,222.0 169.9,221.6 171.0,221.2 172.1,220.7 173.3,220.3 174.4,219.9 175.6,219.4 176.7,218.9 177.9,218.4 179.0,217.9 180.2,217.3 181.3,216.7 182.5,216.2 183.6,215.6 184.8,214.9 185.9,214.3 187.1,213.6 188.2,212.9 189.4,212.2 190.5,211.4 191.7,210.7 192.8,209.9 194.0,209.1 195.1,208.2 196.3,207.4 197.4,206.5 198.6,205.5 199.7,204.6 200.9,203.6 202.0,202.5 203.1,201.5 204.3,200.4 205.4,199.2 206.6,198.0 207.7,196.8 208.9,195.5 210.0,194.2 211.2,192.8 212.3,191.4 213.5,189.9 214.6,188.4 215.8,186.7 216.9,185.0 218.1,183.2 219.2,181.3 220.4,179.3 221.5,177.2 222.7,174.9 223.8,172.4 225.0,169.8 226.1,166.9 227.3,163.6 228.4,159.8 229.6,155.3 230.7,149.4 231.9,135.0" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="219.5,89.2 217.9,86.5 216.1,83.8 214.3,81.2 212.4,78.6 210.4,76.2 208.3,73.7 206.1,71.4 203.8,69.2 201.5,67.0 199.0,64.9 196.5,62.9 194.0,60.9 191.4,59.1 188.7,57.4 185.9,55.7 183.1,54.2 180.3,52.7 177.4,51.4 174.4,50.1 171.4,49.0 168.4,47.9 165.3,47.0 162.2,46.2 159.1,45.5 155.9,44.9 152.8,44.4 149.6,44.0 146.4,43.7 143.2,43.5 140.0,43.5 136.8,43.5 133.6,43.7 130.4,44.0 127.2,44.4 124.1,44.9 120.9,45.5 117.8,46.2 114.7,47.0 111.6,47.9 108.6,49.0 105.6,50.1 102.6,51.4 99.7,52.7 96.9,54.2 94.1,55.7 91.3,57.4 88.6,59.1 86.0,60.9 83.5,62.9 81.0,64.9 78.5,67.0 76.2,69.2 73.9,71.4 71.7,73.7 69.6,76.2 67.6,78.6 65.7,81.2 63.9,83.8 62.1,86.5 60.5,89.2" fill="none" stroke="#0f6e56" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="29.8" y1="89.2" x2="250.2" y2="89.2" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/>
<circle cx="219.5" cy="89.2" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="60.5" cy="89.2" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<text x="236.5" y="82.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/6</text>
<text x="40.5" y="82.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5π/6</text>
<text x="264.2" y="106.2" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1/2</text>
</svg>
:::

::: exemple Une inéquation et une équation

1. Dans [0 ; 2π], sin x ≥ 1/2 équivaut à x ∈ [π/6 ; 5π/6], d’après le cercle.
2. 2 cos 2x = 1 s’écrit cos 2x = cos(π/3), donc 2x = ±π/3 + 2kπ.
3. D’où x = π/6 + kπ ou x = −π/6 + kπ.

:::

::: piege
**Erreur : ne garder qu’une famille de solutions.** Pour sin x = 1/2, répondre « π/6 + 2kπ » est tentant car la calculatrice donne π/6. Le point symétrique par rapport à l’axe des ordonnées convient aussi : 5π/6 + 2kπ.
:::

::: verifie À toi : avec la tangente
Résous tan x = 1 dans ]−π ; π[.

---

x = π/4 + kπ : dans l’intervalle, π/4 et −3π/4.
:::

::: retenir
Amplitude, période, valeur et sens en 0 pour lire ; cercle pour résoudre, puis ajouter les périodes.
:::

## 📦 Optimiser une figure avec un angle

On inscrit un rectangle dans un demi-disque de rayon 1, sa base sur le diamètre.
Quelle position du sommet M donne la plus grande aire ?

::: figure Quand θ grandit, le rectangle s’amincit et monte
<svg viewBox="0 0 320 190">
<title>Demi-disque de rayon 1 et rectangle inscrit, M sur le cercle repéré par l’angle θ</title>
<rect x="65.3" y="82.6" width="183.8" height="68.0" fill="#0f6e56" opacity="0.14" stroke="#0f6e56" stroke-width="1.6"/>
<polyline points="44.2,150.6 45.6,132.1 47.1,124.6 48.5,118.8 49.9,114.0 51.3,109.9 52.7,106.1 54.1,102.7 55.5,99.6 56.9,96.7 58.4,93.9 59.8,91.4 61.2,88.9 62.6,86.6 64.0,84.5 65.4,82.4 66.8,80.4 68.2,78.5 69.6,76.6 71.1,74.9 72.5,73.2 73.9,71.6 75.3,70.0 76.7,68.5 78.1,67.0 79.5,65.6 80.9,64.2 82.4,62.9 83.8,61.7 85.2,60.4 86.6,59.2 88.0,58.1 89.4,57.0 90.8,55.9 92.2,54.8 93.6,53.8 95.1,52.8 96.5,51.9 97.9,51.0 99.3,50.1 100.7,49.2 102.1,48.4 103.5,47.6 104.9,46.8 106.4,46.1 107.8,45.4 109.2,44.7 110.6,44.0 112.0,43.3 113.4,42.7 114.8,42.1 116.2,41.5 117.6,41.0 119.1,40.4 120.5,39.9 121.9,39.4 123.3,38.9 124.7,38.5 126.1,38.1 127.5,37.7 128.9,37.3 130.4,36.9 131.8,36.6 133.2,36.2 134.6,35.9 136.0,35.6 137.4,35.4 138.8,35.1 140.2,34.9 141.6,34.7 143.1,34.5 144.5,34.3 145.9,34.1 147.3,34.0 148.7,33.9 150.1,33.8 151.5,33.7 152.9,33.6 154.4,33.6 155.8,33.6 157.2,33.6 158.6,33.6 160.0,33.6 161.4,33.6 162.8,33.7 164.2,33.8 165.6,33.9 167.1,34.0 168.5,34.1 169.9,34.3 171.3,34.5 172.7,34.7 174.1,34.9 175.5,35.1 176.9,35.4 178.4,35.6 179.8,35.9 181.2,36.2 182.6,36.6 184.0,36.9 185.4,37.3 186.8,37.7 188.2,38.1 189.6,38.5 191.1,38.9 192.5,39.4 193.9,39.9 195.3,40.4 196.7,41.0 198.1,41.5 199.5,42.1 200.9,42.7 202.4,43.3 203.8,44.0 205.2,44.7 206.6,45.4 208.0,46.1 209.4,46.8 210.8,47.6 212.2,48.4 213.6,49.2 215.1,50.1 216.5,51.0 217.9,51.9 219.3,52.8 220.7,53.8 222.1,54.8 223.5,55.9 224.9,57.0 226.4,58.1 227.8,59.2 229.2,60.4 230.6,61.7 232.0,62.9 233.4,64.2 234.8,65.6 236.2,67.0 237.6,68.5 239.1,70.0 240.5,71.6 241.9,73.2 243.3,74.9 244.7,76.6 246.1,78.5 247.5,80.4 248.9,82.4 250.4,84.5 251.8,86.6 253.2,88.9 254.6,91.4 256.0,93.9 257.4,96.7 258.8,99.6 260.2,102.7 261.6,106.1 263.1,109.9 264.5,114.0 265.9,118.8 267.3,124.6 268.7,132.1 270.1,150.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="21.6" y1="150.6" x2="292.7" y2="150.6" stroke="#0f172a" stroke-width="1.4"/>
<line x1="157.2" y1="150.6" x2="249.1" y2="82.6" stroke="#b45309" stroke-width="2"/>
<circle cx="249.1" cy="82.6" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="157.2" cy="150.6" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="270.1" cy="150.6" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<polyline points="179.8,150.6 179.8,149.9 179.7,149.1 179.7,148.4 179.6,147.7 179.5,147.0 179.4,146.3 179.2,145.6 179.1,144.8 178.9,144.1 178.7,143.5 178.5,142.8 178.2,142.1 178.0,141.4 177.7,140.7 177.4,140.1 177.0,139.5 176.7,138.8 176.3,138.2 176.0,137.6 175.6,137.0" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/>
<text x="260.1" y="78.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="157.2" y="166.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="270.1" y="166.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="188.8" y="144.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text>
</svg>
:::

::: methode
Choisir l’angle et son intervalle, exprimer la grandeur, dériver, étudier le signe, puis répondre à la question posée.
:::

::: exemple Le rectangle du demi-disque

1. M(cos θ ; sin θ) avec 0 < θ < π/2 : base 2 cos θ, hauteur sin θ.
2. A(θ) = 2 cos θ sin θ, donc A′(θ) = 2(cos²θ − sin²θ) = 2(cos θ − sin θ)(cos θ + sin θ).
3. Sur ]0 ; π/2[, cos θ + sin θ > 0 ; cos θ − sin θ est positif avant π/4, négatif après.
4. L’aire est maximale pour θ = π/4 et vaut A(π/4) = 1.

:::

::: piege
**Erreur : répondre par l’angle au lieu de la grandeur.** À « quelle est l’aire maximale ? », répondre π/4 est tentant, car c’est la solution de A′(θ) = 0. L’aire maximale est A(π/4) = 1.
:::

::: verifie À toi : un maximum
Quel est le maximum de f(θ) = θ + 2 cos θ sur [0 ; π/2] ?

---

f′(θ) = 1 − 2 sin θ s’annule en π/6, positive avant, négative après. Le maximum est f(π/6) = π/6 + √3.
:::

::: retenir
L’angle est la variable ; la réponse est la grandeur demandée, avec son unité.
:::

> 🏆 Tu sais lire, dériver et régler une courbe périodique. Place aux suites réelles : des valeurs qu’on suit pas à pas.
