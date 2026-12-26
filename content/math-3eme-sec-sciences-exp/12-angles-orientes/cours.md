# 🧭 Angles orientés — mesurer un angle avec son sens

> 💡 «Tourner vers la gauche ou vers la droite : la même ouverture, et pourtant pas le même angle.»

Jusqu'ici, un angle avait une ouverture : entre 0 et π radians. Ici, il a aussi un sens. Huit notions, dans l'ordre : les arcs orientés, les angles orientés et leurs règles, le cercle, puis les bases et le déterminant. **Dans tout le chapitre, le plan est orienté dans le sens direct.**

## 🔄 Arcs orientés et mesures

Sur une piste ronde, deux coureurs partent de A et s'arrêtent en B, l'un dans un sens, l'autre dans l'autre.
Ils ne suivent pas le même chemin, et le plus souvent pas la même distance. Comment le dire avec un nombre ?

::: definition
Orienter un cercle, c'est choisir un sens de parcours. Le **sens direct** est le sens contraire des aiguilles d'une montre ; l'autre est le **sens indirect**. Un **cercle trigonométrique** est un cercle de rayon 1 orienté dans le sens direct.

Sur un cercle orienté, l'**arc orienté** d'origine A et d'extrémité B, noté ⌢AB, est celui des deux arcs qui va de A à B dans le sens du cercle.
:::

Sur un cercle orienté de rayon 1, soit L la longueur de l'arc géométrique associé à ⌢AB (avec A ≠ B). On appelle **mesure** de ⌢AB, notée mes ⌢AB, tout réel L + 2kπ, k ∈ ℤ. Les mesures de ⌢AA sont les réels 2kπ.

::: figure L'arc bleu ⌢AB va de A à B dans le sens direct ; l'arc en pointillés complète le cercle
<svg viewBox="0 0 320 275">
<title>L'arc orienté d'origine A et d'extrémité B</title>
<circle cx="160.0" cy="130.0" r="90.0" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/>
<polyline points="237.9,85.0 236.9,83.2 235.8,81.4 234.6,79.7 233.4,78.0 232.2,76.3 230.9,74.6 229.6,73.0 228.3,71.4 226.9,69.8 225.5,68.2 224.0,66.7 222.5,65.3 221.0,63.8 219.4,62.4 217.9,61.1 216.2,59.7 214.6,58.4 212.9,57.2 211.2,56.0 209.5,54.8 207.7,53.7 205.9,52.6 204.1,51.5 202.3,50.5 200.4,49.6 198.5,48.7 196.6,47.8 194.7,47.0 192.7,46.2 190.8,45.4 188.8,44.7 186.8,44.1 184.8,43.5 182.8,42.9 180.8,42.4 178.7,42.0 176.7,41.6 174.6,41.2 172.5,40.9 170.4,40.6 168.4,40.4 166.3,40.2 164.2,40.1 162.1,40.0 160.0,40.0 157.9,40.0 155.8,40.1 153.7,40.2 151.6,40.4 149.6,40.6 147.5,40.9 145.4,41.2 143.3,41.6 141.3,42.0 139.2,42.4 137.2,42.9 135.2,43.5 133.2,44.1 131.2,44.7 129.2,45.4 127.3,46.2 125.3,47.0 123.4,47.8 121.5,48.7 119.6,49.6 117.7,50.5 115.9,51.5 114.1,52.6 112.3,53.7 110.5,54.8 108.8,56.0 107.1,57.2 105.4,58.4 103.8,59.7 102.1,61.1 100.6,62.4 99.0,63.8 97.5,65.3 96.0,66.7 94.5,68.2 93.1,69.8 91.7,71.4 90.4,73.0 89.1,74.6 87.8,76.3 86.6,78.0 85.4,79.7 84.2,81.4 83.1,83.2 82.1,85.0" fill="none" stroke="#1d4ed8" stroke-width="3.2" stroke-linejoin="round"/>
<polygon points="82.1,85.0 83.2,75.0 90.8,80.0" fill="#1d4ed8"/>
<polyline points="123.1,231.5 123.9,231.8 124.6,232.0 125.4,232.3 126.2,232.6 127.0,232.8 127.8,233.1 128.6,233.3 129.4,233.6 130.2,233.8 131.0,234.0 131.8,234.3 132.7,234.5 133.5,234.7 134.3,234.9 135.1,235.1 135.9,235.3 136.7,235.5 137.5,235.6 138.4,235.8 139.2,236.0 140.0,236.1 140.8,236.3 141.7,236.4 142.5,236.6 143.3,236.7 144.1,236.8 145.0,236.9 145.8,237.1 146.6,237.2 147.5,237.3 148.3,237.4 149.1,237.5 150.0,237.5 150.8,237.6 151.6,237.7 152.5,237.7 153.3,237.8 154.1,237.8 155.0,237.9 155.8,237.9 156.6,237.9 157.5,238.0 158.3,238.0 159.2,238.0 160.0,238.0 160.8,238.0 161.7,238.0 162.5,238.0 163.4,237.9 164.2,237.9 165.0,237.9 165.9,237.8 166.7,237.8 167.5,237.7 168.4,237.7 169.2,237.6 170.0,237.5 170.9,237.5 171.7,237.4 172.5,237.3 173.4,237.2 174.2,237.1 175.0,236.9 175.9,236.8 176.7,236.7 177.5,236.6 178.3,236.4 179.2,236.3 180.0,236.1 180.8,236.0 181.6,235.8 182.5,235.6 183.3,235.5 184.1,235.3 184.9,235.1 185.7,234.9 186.5,234.7 187.3,234.5 188.2,234.3 189.0,234.0 189.8,233.8 190.6,233.6 191.4,233.3 192.2,233.1 193.0,232.8 193.8,232.6 194.6,232.3 195.4,232.0 196.1,231.8 196.9,231.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/>
<polygon points="196.9,231.5 189.9,238.7 187.0,230.1" fill="#0f172a"/>
<circle cx="160.0" cy="130.0" r="3.5" fill="#0f172a"/>
<circle cx="237.9" cy="85.0" r="3.5" fill="#0f172a"/>
<circle cx="82.1" cy="85.0" r="3.5" fill="#0f172a"/>
<text x="160.0" y="254.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens direct</text>
<text x="160.0" y="148.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="251.9" y="83.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="68.1" y="83.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="160.0" y="30.5" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">⌢AB</text>
</svg>
:::

Deux mesures x et y d'un même arc diffèrent d'un nombre entier de tours. On écrit **x ≡ y [2π]** : « x est congru à y modulo 2π ».

::: propriete
Sur un cercle orienté de rayon 1 :

- tout arc orienté ⌢AB a une **unique** mesure dans [0 ; 2π[ : la longueur de son arc géométrique (0 pour ⌢AA) ;
- pour tout point M et tout réel x, il existe un unique point N tel que mes ⌢MN = x.
:::

::: exemple Placer le point N tel que mes ⌢AN ≡ −17π/3 [2π]

1. On ajoute des tours entiers, ici trois : −17π/3 + 6π = π/3.
2. π/3 est dans [0 ; 2π[ : c'est la mesure cherchée.
3. N est à un sixième de tour de A, dans le sens direct.

:::

::: piege
**Erreur : ajouter π au lieu de 2π.** Pour mes ⌢AB ≡ −π/3, il est tentant d'écrire −π/3 + π = 2π/3. Or π est un demi-tour : on arrive au point diamétralement opposé. La bonne mesure est −π/3 + 2π = 5π/3.
:::

::: verifie À toi : revenir dans [0 ; 2π[
On a mes ⌢AB ≡ 31π/6 [2π]. Donne la mesure de ⌢AB dans [0 ; 2π[.

---

31π/6 − 4π = 7π/6.
:::

::: retenir
mes ⌢AB est définie à 2kπ près ; une seule mesure est dans [0 ; 2π[.
:::

## 🔗 Chasles sur les arcs, symétries et translations

Tu vas de A à B, puis de B à C, toujours sur le même cercle.
Que vaut l'arc qui va directement de A à C ?

::: propriete Arcs orientés (admises)
Pour tous points A, B, C d'un cercle orienté de rayon 1 :

- **relation de Chasles** : mes ⌢AB + mes ⌢BC ≡ mes ⌢AC [2π] ;
- mes ⌢AB ≡ −mes ⌢BA [2π].
:::

La relation de Chasles se lit comme un relais : la lettre B, extrémité du premier arc, est l'origine du second.

::: propriete Transformations (admises)
Une **symétrie axiale** transforme les mesures des arcs orientés en leurs opposés. Une **translation** les conserve.
:::

::: figure Le trajet bleu de A vers B suit le sens direct ; son image orange va de A′ à B′ dans le sens indirect
<svg viewBox="0 0 340 200">
<title>Une symétrie axiale renverse le sens de parcours</title>
<line x1="170.0" y1="189.9" x2="170.0" y2="10.1" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="6 4"/>
<circle cx="80.1" cy="100.0" r="62.0" fill="none" stroke="#64748b" stroke-width="1.2"/>
<polyline points="138.4,78.8 137.9,77.7 137.5,76.6 137.0,75.4 136.5,74.3 136.0,73.3 135.5,72.2 135.0,71.1 134.4,70.0 133.8,69.0 133.2,68.0 132.6,66.9 131.9,65.9 131.2,64.9 130.5,63.9 129.8,63.0 129.1,62.0 128.4,61.1 127.6,60.1 126.8,59.2 126.0,58.3 125.2,57.5 124.4,56.6 123.5,55.7 122.6,54.9 121.8,54.1 120.9,53.3 120.0,52.5 119.0,51.7 118.1,51.0 117.1,50.3 116.2,49.6 115.2,48.9 114.2,48.2 113.2,47.5 112.1,46.9 111.1,46.3 110.1,45.7 109.0,45.1 107.9,44.6 106.8,44.1 105.8,43.6 104.7,43.1 103.5,42.6 102.4,42.2 101.3,41.7 100.2,41.3 99.0,41.0 97.9,40.6 96.7,40.3 95.6,40.0 94.4,39.7 93.2,39.4 92.0,39.2 90.9,38.9 89.7,38.7 88.5,38.6 87.3,38.4 86.1,38.3 84.9,38.2 83.7,38.1 82.5,38.0 81.3,38.0 80.1,38.0 78.9,38.0 77.7,38.0 76.5,38.1 75.3,38.2 74.1,38.3 72.9,38.4 71.7,38.6 70.5,38.7 69.3,38.9 68.2,39.2 67.0,39.4 65.8,39.7 64.6,40.0 63.5,40.3 62.3,40.6 61.2,41.0 60.0,41.3 58.9,41.7 57.8,42.2 56.7,42.6 55.5,43.1 54.4,43.6 53.4,44.1 52.3,44.6 51.2,45.1 50.1,45.7 49.1,46.3" fill="none" stroke="#1d4ed8" stroke-width="3.2" stroke-linejoin="round"/>
<polygon points="49.1,46.3 55.0,38.2 59.2,46.2" fill="#1d4ed8"/>
<circle cx="138.4" cy="78.8" r="3.5" fill="#0f172a"/>
<circle cx="49.1" cy="46.3" r="3.5" fill="#0f172a"/>
<circle cx="259.9" cy="100.0" r="62.0" fill="none" stroke="#64748b" stroke-width="1.2"/>
<polyline points="201.6,78.8 202.1,77.7 202.5,76.6 203.0,75.4 203.5,74.3 204.0,73.3 204.5,72.2 205.0,71.1 205.6,70.0 206.2,69.0 206.8,68.0 207.4,66.9 208.1,65.9 208.8,64.9 209.5,63.9 210.2,63.0 210.9,62.0 211.6,61.1 212.4,60.1 213.2,59.2 214.0,58.3 214.8,57.5 215.6,56.6 216.5,55.7 217.4,54.9 218.2,54.1 219.1,53.3 220.0,52.5 221.0,51.7 221.9,51.0 222.9,50.3 223.8,49.6 224.8,48.9 225.8,48.2 226.8,47.5 227.9,46.9 228.9,46.3 229.9,45.7 231.0,45.1 232.1,44.6 233.2,44.1 234.2,43.6 235.3,43.1 236.5,42.6 237.6,42.2 238.7,41.7 239.8,41.3 241.0,41.0 242.1,40.6 243.3,40.3 244.4,40.0 245.6,39.7 246.8,39.4 248.0,39.2 249.1,38.9 250.3,38.7 251.5,38.6 252.7,38.4 253.9,38.3 255.1,38.2 256.3,38.1 257.5,38.0 258.7,38.0 259.9,38.0 261.1,38.0 262.3,38.0 263.5,38.1 264.7,38.2 265.9,38.3 267.1,38.4 268.3,38.6 269.5,38.7 270.7,38.9 271.8,39.2 273.0,39.4 274.2,39.7 275.4,40.0 276.5,40.3 277.7,40.6 278.8,41.0 280.0,41.3 281.1,41.7 282.2,42.2 283.3,42.6 284.5,43.1 285.6,43.6 286.6,44.1 287.7,44.6 288.8,45.1 289.9,45.7 290.9,46.3" fill="none" stroke="#c2410c" stroke-width="3.2" stroke-linejoin="round"/>
<polygon points="290.9,46.3 280.8,46.2 285.0,38.2" fill="#c2410c"/>
<circle cx="201.6" cy="78.8" r="3.5" fill="#0f172a"/>
<circle cx="290.9" cy="46.3" r="3.5" fill="#0f172a"/>
<text x="182.0" y="19.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text>
<text x="151.4" y="76.7" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="36.1" y="42.2" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="188.6" y="76.7" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text>
<text x="303.9" y="42.2" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B′</text>
</svg>
:::

::: exemple mes ⌢AB ≡ 3π/4 et mes ⌢CB ≡ π/3 : calculer mes ⌢AC

1. On retourne le second arc : mes ⌢BC ≡ −π/3.
2. Chasles : mes ⌢AC ≡ 3π/4 − π/3.
3. Donc mes ⌢AC ≡ 5π/12 [2π].

:::

::: piege
**Erreur : additionner sans regarder les lettres.** Avec l'exemple précédent, on est tenté d'écrire 3π/4 + π/3. Mais ⌢AB et ⌢CB ne s'enchaînent pas : il faut d'abord remplacer ⌢CB par ⌢BC, dont la mesure est l'opposée.
:::

::: verifie À toi : deux images
On a mes ⌢MN ≡ 2π/7. Donne la mesure dans [0 ; 2π[ de l'arc image par une translation, puis par une symétrie axiale.

---

La translation conserve : 2π/7. La symétrie oppose : −2π/7 + 2π = 12π/7.
:::

::: retenir
Chasles : l'extrémité de l'un est l'origine du suivant. Symétrie axiale : mesures opposées. Translation : mesures conservées.
:::

## 📐 Angle orienté et mesure principale

Un bateau met le cap au nord, puis vise un phare à l'est : un quart de tour vers la droite. Vers la gauche, il aurait visé l'ouest.
Comment mesurer l'angle qui mène d'une direction à l'autre, sens compris ?

::: definition
Soit u⃗ et v⃗ deux vecteurs non nuls, avec u⃗ = OE⃗ et v⃗ = OF⃗. Le cercle trigonométrique de centre O coupe les demi-droites [OE) et [OF) en A et B. On appelle **mesure de l'angle orienté (u⃗, v⃗)** toute mesure de l'arc orienté ⌢AB.
:::

Une mesure de (u⃗, v⃗) se note (u⃗, v⃗)^. Elle ne dépend pas du point O choisi. Comme les arcs, les angles orientés sont changés en leurs opposés par une symétrie axiale et conservés par une translation.

::: figure L'angle orienté (u⃗, v⃗) se mesure sur l'arc vert, de A vers B dans le sens direct
<svg viewBox="0 0 320 260">
<title>Angle orienté de deux vecteurs et arc ⌢AB du cercle trigonométrique</title>
<circle cx="150.0" cy="160.0" r="82.0" fill="none" stroke="#64748b" stroke-width="1.2"/>
<polyline points="229.2,138.8 228.6,136.7 228.0,134.7 227.3,132.6 226.6,130.6 225.8,128.6 224.9,126.6 224.0,124.7 223.1,122.8 222.1,120.9 221.0,119.0 219.9,117.2 218.8,115.3 217.6,113.6 216.3,111.8 215.1,110.1 213.7,108.4 212.4,106.7 210.9,105.1 209.5,103.6 208.0,102.0 206.4,100.5 204.9,99.1 203.3,97.6 201.6,96.3 199.9,94.9 198.2,93.7 196.4,92.4 194.7,91.2 192.8,90.1 191.0,89.0 189.1,87.9 187.2,86.9 185.3,86.0 183.4,85.1 181.4,84.2 179.4,83.4 177.4,82.7 175.3,82.0 173.3,81.4 171.2,80.8 169.1,80.3 167.0,79.8 164.9,79.4 162.8,79.0 160.7,78.7 158.6,78.4 156.4,78.3 154.3,78.1 152.1,78.0 150.0,78.0 147.9,78.0 145.7,78.1 143.6,78.3 141.4,78.4 139.3,78.7 137.2,79.0 135.1,79.4 133.0,79.8 130.9,80.3 128.8,80.8 126.7,81.4 124.7,82.0 122.6,82.7 120.6,83.4 118.6,84.2 116.6,85.1 114.7,86.0 112.8,86.9 110.9,87.9 109.0,89.0 107.2,90.1 105.3,91.2 103.6,92.4 101.8,93.7 100.1,94.9 98.4,96.3 96.7,97.6 95.1,99.1 93.6,100.5 92.0,102.0 90.5,103.6 89.1,105.1 87.6,106.7 86.3,108.4 84.9,110.1 83.7,111.8 82.4,113.6 81.2,115.3 80.1,117.2 79.0,119.0" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linejoin="round"/>
<polygon points="79.0,119.0 80.2,109.0 87.7,114.0" fill="#0f6e56"/>
<line x1="150.0" y1="160.0" x2="288.6" y2="122.9" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="288.6,122.9 281.1,129.5 278.8,120.8" fill="#1d4ed8"/>
<line x1="150.0" y1="160.0" x2="36.4" y2="94.4" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="36.4,94.4 46.4,95.0 41.9,102.8" fill="#c2410c"/>
<circle cx="229.2" cy="138.8" r="3.5" fill="#0f172a"/>
<circle cx="79.0" cy="119.0" r="3.5" fill="#0f172a"/>
<circle cx="150.0" cy="160.0" r="3.5" fill="#0f172a"/>
<text x="150.0" y="179.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="247.0" y="157.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="62.0" y="133.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<path d="M287.6,102.9 L298.6,102.9 M295.1,100.1 L298.6,102.9 L295.1,105.7" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="292.6" y="114.8" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<path d="M27.4,74.4 L38.4,74.4 M34.9,71.6 L38.4,74.4 L34.9,77.2" fill="none" stroke="#c2410c" stroke-width="1.3"/>
<text x="32.4" y="86.3" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text>
</svg>
:::

::: propriete
- Si α est une mesure de (u⃗, v⃗), toutes les mesures sont les α + 2kπ, k ∈ ℤ.
- Pour a > 0 et b > 0, (au⃗, bv⃗)^ ≡ (u⃗, v⃗)^ [2π].
- (u⃗, u⃗)^ ≡ 0 [2π] et (u⃗, −u⃗)^ ≡ π [2π].
- Pour un vecteur u⃗ non nul et un réel α, il existe un unique vecteur unitaire v⃗ (de norme 1) tel que (u⃗, v⃗)^ ≡ α [2π].
- (u⃗, v⃗)^ ≡ (u⃗, w⃗)^ [2π] si et seulement si v⃗ et w⃗ sont colinéaires et de même sens.
:::

::: definition
L'angle orienté (u⃗, v⃗) a une unique mesure dans ]−π ; π] : c'est sa **mesure principale**.
:::

Sa valeur absolue est la mesure de l'angle géométrique des deux vecteurs ; son signe dit dans quel sens on tourne.

::: figure L'arc vert, parcouru dans le sens indirect, donne la mesure principale −π/4 ; l'arc en pointillés donne une autre mesure, 7π/4
<svg viewBox="0 0 320 230">
<title>Deux mesures du même angle orienté</title>
<line x1="110.0" y1="115.0" x2="250.3" y2="34.0" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="250.3,34.0 244.8,42.4 240.3,34.6" fill="#1d4ed8"/>
<line x1="110.0" y1="115.0" x2="266.5" y2="156.9" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="266.5,156.9 256.6,158.9 259.0,150.3" fill="#c2410c"/>
<polyline points="187.9,70.0 188.3,70.7 188.7,71.4 189.1,72.1 189.5,72.7 189.8,73.4 190.2,74.1 190.5,74.8 190.9,75.5 191.2,76.3 191.6,77.0 191.9,77.7 192.2,78.4 192.5,79.1 192.8,79.8 193.1,80.6 193.4,81.3 193.7,82.0 194.0,82.7 194.3,83.5 194.6,84.2 194.8,85.0 195.1,85.7 195.3,86.4 195.6,87.2 195.8,87.9 196.1,88.7 196.3,89.4 196.5,90.2 196.7,90.9 196.9,91.7 197.1,92.5 197.3,93.2 197.5,94.0 197.7,94.8 197.9,95.5 198.0,96.3 198.2,97.1 198.3,97.8 198.5,98.6 198.6,99.4 198.8,100.1 198.9,100.9 199.0,101.7 199.1,102.5 199.2,103.3 199.3,104.0 199.4,104.8 199.5,105.6 199.6,106.4 199.7,107.2 199.7,107.9 199.8,108.7 199.8,109.5 199.9,110.3 199.9,111.1 199.9,111.9 200.0,112.6 200.0,113.4 200.0,114.2 200.0,115.0 200.0,115.8 200.0,116.6 200.0,117.4 199.9,118.1 199.9,118.9 199.9,119.7 199.8,120.5 199.8,121.3 199.7,122.1 199.7,122.8 199.6,123.6 199.5,124.4 199.4,125.2 199.3,126.0 199.2,126.7 199.1,127.5 199.0,128.3 198.9,129.1 198.8,129.9 198.6,130.6 198.5,131.4 198.3,132.2 198.2,132.9 198.0,133.7 197.9,134.5 197.7,135.2 197.5,136.0 197.3,136.8 197.1,137.5 196.9,138.3" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linejoin="round"/>
<polygon points="196.9,138.3 194.7,128.5 203.4,130.6" fill="#0f6e56"/>
<polyline points="153.6,89.8 152.0,87.2 150.3,84.7 148.3,82.3 146.3,80.0 144.0,77.8 141.7,75.8 139.3,74.0 136.7,72.3 134.0,70.7 131.3,69.3 128.5,68.1 125.6,67.1 122.6,66.2 119.6,65.5 116.6,65.0 113.5,64.7 110.4,64.6 107.4,64.7 104.3,64.9 101.2,65.4 98.2,66.0 95.3,66.8 92.3,67.8 89.5,69.0 86.7,70.3 84.0,71.8 81.5,73.5 79.0,75.3 76.6,77.3 74.4,79.4 72.3,81.6 70.3,84.0 68.5,86.5 66.8,89.0 65.3,91.7 64.0,94.5 62.8,97.3 61.8,100.3 61.0,103.2 60.4,106.2 59.9,109.3 59.7,112.4 59.6,115.4 59.7,118.5 60.0,121.6 60.5,124.6 61.2,127.6 62.1,130.6 63.1,133.5 64.3,136.3 65.7,139.0 67.3,141.7 69.0,144.3 70.8,146.7 72.8,149.0 75.0,151.3 77.3,153.3 79.7,155.3 82.2,157.0 84.8,158.6 87.5,160.1 90.3,161.4 93.2,162.5 96.1,163.4 99.1,164.2 102.1,164.8 105.2,165.2 108.2,165.4 111.3,165.4 114.4,165.2 117.4,164.8 120.5,164.3 123.5,163.6 126.4,162.7 129.3,161.6 132.1,160.3 134.8,158.9 137.4,157.3 140.0,155.5 142.4,153.6 144.7,151.6 146.9,149.4 148.9,147.1 150.8,144.6 152.5,142.1 154.1,139.4 155.5,136.7 156.7,133.9 157.8,131.0 158.7,128.0" fill="none" stroke="#64748b" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 4"/>
<polygon points="158.7,128.0 159.2,138.1 150.9,134.5" fill="#64748b"/>
<circle cx="110.0" cy="115.0" r="3.5" fill="#0f172a"/>
<text x="106.0" y="136.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<text x="260.3" y="32.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<text x="278.5" y="165.8" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<text x="226.7" y="105.6" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π/4</text>
<text x="33.2" y="119.9" text-anchor="middle" font-size="14" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7π/4</text>
</svg>
:::

::: exemple Mesures principales de 50π/3 et de −59π/4

1. Un tour vaut 2π = 6π/3 : on divise 50 par 6. 50 = 6 × 8 + 2, donc 50π/3 = 8 × 2π + 2π/3. Mesure principale : **2π/3**.
2. Un tour vaut 8π/4 : on divise −59 par 8. −59 = 8 × (−8) + 5, donc −59π/4 ≡ 5π/4.
3. 5π/4 dépasse π : on retire un tour. Mesure principale : 5π/4 − 2π = **−3π/4**.

:::

::: piege
**Erreur : croire que la mesure principale est toujours positive.** Sur la figure, 7π/4 est bien une mesure de (IF⃗, IG⃗), mais elle n'est pas dans ]−π ; π]. La mesure principale est −π/4.
:::

::: verifie À toi : réduire
Donne la mesure principale d'un angle dont une mesure est 95π/6.

---

95 = 12 × 7 + 11, donc 95π/6 ≡ 11π/6. Comme 11π/6 > π, on retire 2π : −π/6.
:::

::: retenir
Mesure principale : dans ]−π ; π] ; retirer des tours entiers, jamais des demi-tours.
:::

## ⊥ Colinéarité et orthogonalité

Deux trains se croisent sur des rails parallèles : leurs vitesses ont la même direction et des sens contraires.
Un mur, lui, fait un quart de tour avec le sol. Comment lire ces positions sur la mesure d'un angle ?

::: propriete
Pour u⃗ et v⃗ non nuls :

- (u⃗, v⃗)^ ≡ 0 [2π] ⇔ u⃗ et v⃗ colinéaires **de même sens** ;
- (u⃗, v⃗)^ ≡ π [2π] ⇔ u⃗ et v⃗ colinéaires **de sens opposés** ;
- u⃗ et v⃗ sont orthogonaux ⇔ (u⃗, v⃗)^ ≡ π/2 [2π] ou (u⃗, v⃗)^ ≡ 3π/2 [2π].
:::

Pour des droites, le sens des vecteurs ne compte pas. Avec A ≠ B et C ≠ D :

- (AB) et (CD) sont parallèles ⇔ (AB⃗, CD⃗)^ = kπ, k ∈ ℤ ;
- (AB) et (CD) sont perpendiculaires ⇔ (AB⃗, CD⃗)^ = π/2 + kπ, k ∈ ℤ.

::: figure v⃗ et w⃗ sont tous deux orthogonaux à u⃗, mais (u⃗, v⃗)^ vaut π/2 et (u⃗, w⃗)^ vaut −π/2
<svg viewBox="0 0 300 240">
<title>Deux vecteurs orthogonaux à u⃗ : le signe de l'angle les distingue</title>
<line x1="110.0" y1="120.0" x2="250.0" y2="120.0" stroke="#0f172a" stroke-width="2.2"/>
<polygon points="250.0,120.0 241.0,124.5 241.0,115.5" fill="#0f172a"/>
<line x1="110.0" y1="120.0" x2="110.0" y2="22.0" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="110.0,22.0 114.5,31.0 105.5,31.0" fill="#1d4ed8"/>
<line x1="110.0" y1="120.0" x2="110.0" y2="218.0" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="110.0,218.0 105.5,209.0 114.5,209.0" fill="#c2410c"/>
<polyline points="119.8,120.0 119.8,110.2 110.0,110.2" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/>
<polyline points="141.5,120.0 141.5,119.5 141.5,118.9 141.5,118.4 141.4,117.8 141.4,117.3 141.3,116.7 141.3,116.2 141.2,115.6 141.1,115.1 141.0,114.5 140.9,114.0 140.8,113.5 140.7,112.9 140.6,112.4 140.4,111.8 140.3,111.3 140.1,110.8 140.0,110.3 139.8,109.7 139.6,109.2 139.4,108.7 139.2,108.2 139.0,107.7 138.8,107.2 138.5,106.7 138.3,106.2 138.1,105.7 137.8,105.2 137.6,104.7 137.3,104.2 137.0,103.8 136.7,103.3 136.4,102.8 136.1,102.4 135.8,101.9 135.5,101.5 135.2,101.0 134.8,100.6 134.5,100.2 134.1,99.8 133.8,99.3 133.4,98.9 133.0,98.5 132.7,98.1 132.3,97.7 131.9,97.3 131.5,97.0 131.1,96.6 130.7,96.2 130.2,95.9 129.8,95.5 129.4,95.2 129.0,94.8 128.5,94.5 128.1,94.2 127.6,93.9 127.2,93.6 126.7,93.3 126.2,93.0 125.8,92.7 125.3,92.4 124.8,92.2 124.3,91.9 123.8,91.7 123.3,91.5 122.8,91.2 122.3,91.0 121.8,90.8 121.3,90.6 120.8,90.4 120.3,90.2 119.7,90.0 119.2,89.9 118.7,89.7 118.2,89.6 117.6,89.4 117.1,89.3 116.5,89.2 116.0,89.1 115.5,89.0 114.9,88.9 114.4,88.8 113.8,88.7 113.3,88.7 112.7,88.6 112.2,88.6 111.6,88.5 111.1,88.5 110.5,88.5 110.0,88.5" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/>
<polygon points="110.0,88.5 119.2,84.4 118.8,93.4" fill="#1d4ed8"/>
<polyline points="141.5,120.0 141.5,120.5 141.5,121.1 141.5,121.6 141.4,122.2 141.4,122.7 141.3,123.3 141.3,123.8 141.2,124.4 141.1,124.9 141.0,125.5 140.9,126.0 140.8,126.5 140.7,127.1 140.6,127.6 140.4,128.2 140.3,128.7 140.1,129.2 140.0,129.7 139.8,130.3 139.6,130.8 139.4,131.3 139.2,131.8 139.0,132.3 138.8,132.8 138.5,133.3 138.3,133.8 138.1,134.3 137.8,134.8 137.6,135.3 137.3,135.8 137.0,136.2 136.7,136.7 136.4,137.2 136.1,137.6 135.8,138.1 135.5,138.5 135.2,139.0 134.8,139.4 134.5,139.8 134.1,140.2 133.8,140.7 133.4,141.1 133.0,141.5 132.7,141.9 132.3,142.3 131.9,142.7 131.5,143.0 131.1,143.4 130.7,143.8 130.2,144.1 129.8,144.5 129.4,144.8 129.0,145.2 128.5,145.5 128.1,145.8 127.6,146.1 127.2,146.4 126.7,146.7 126.2,147.0 125.8,147.3 125.3,147.6 124.8,147.8 124.3,148.1 123.8,148.3 123.3,148.5 122.8,148.8 122.3,149.0 121.8,149.2 121.3,149.4 120.8,149.6 120.3,149.8 119.7,150.0 119.2,150.1 118.7,150.3 118.2,150.4 117.6,150.6 117.1,150.7 116.5,150.8 116.0,150.9 115.5,151.0 114.9,151.1 114.4,151.2 113.8,151.3 113.3,151.3 112.7,151.4 112.2,151.4 111.6,151.5 111.1,151.5 110.5,151.5 110.0,151.5" fill="none" stroke="#c2410c" stroke-width="2" stroke-linejoin="round"/>
<polygon points="110.0,151.5 118.8,146.6 119.2,155.6" fill="#c2410c"/>
<circle cx="110.0" cy="120.0" r="3.5" fill="#0f172a"/>
<path d="M245.0,100.0 L256.0,100.0 M252.5,97.2 L256.0,100.0 L252.5,102.8" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<text x="250.0" y="111.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<path d="M90.0,19.0 L101.0,19.0 M97.5,16.2 L101.0,19.0 L97.5,21.8" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="95.0" y="30.9" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text>
<path d="M90.0,207.0 L101.0,207.0 M97.5,204.2 L101.0,207.0 L97.5,209.8" fill="none" stroke="#c2410c" stroke-width="1.3"/>
<text x="95.0" y="218.9" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">w</text>
<text x="153.4" y="86.4" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/2</text>
<text x="156.2" y="163.4" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π/2</text>
</svg>
:::

::: exemple Que dire de (AB) et (CD) si (AB⃗, CD⃗)^ ≡ 7π [2π] ?

1. 7π − 6π = π : la mesure principale est π.
2. AB⃗ et CD⃗ sont colinéaires, de sens opposés.
3. Les droites (AB) et (CD) sont donc parallèles.

:::

::: piege
**Erreur : oublier la moitié des cas.** « Orthogonaux, donc (u⃗, v⃗)^ ≡ π/2 [2π] » : c'est oublier −π/2, c'est-à-dire 3π/2. Les deux cas s'écrivent ensemble (u⃗, v⃗)^ = π/2 + kπ.
:::

::: verifie À toi : quelle position ?
On a (u⃗, v⃗)^ ≡ 27π/2 [2π]. Que dire de u⃗ et v⃗ ?

---

27π/2 − 14π = −π/2 : u⃗ et v⃗ sont orthogonaux.
:::

::: retenir
0 : même sens ; π : sens opposés ; ±π/2 : orthogonaux.
:::

## 🧮 Règles de calcul sur les angles orientés

Un robot tourne de π/3 dans le sens direct, puis de π/4 encore. En tout, il a tourné de 7π/12.
Peut-on calculer ainsi sur les vecteurs, sans figure ?

::: propriete
Pour tous vecteurs non nuls :

- **Chasles** : (u⃗, w⃗)^ ≡ (u⃗, v⃗)^ + (v⃗, w⃗)^ [2π] ;
- **ordre** : (v⃗, u⃗)^ ≡ −(u⃗, v⃗)^ [2π] ;
- **un vecteur opposé** : (−u⃗, v⃗)^ ≡ (u⃗, −v⃗)^ ≡ π + (u⃗, v⃗)^ [2π] ;
- **deux vecteurs opposés** : (−u⃗, −v⃗)^ ≡ (u⃗, v⃗)^ [2π] ;
- pour a et b non nuls : (au⃗, bv⃗)^ ≡ (u⃗, v⃗)^ si ab > 0, et π + (u⃗, v⃗)^ si ab < 0, modulo 2π ;
- (u⃗, v⃗)^ ≡ (u′⃗, v′⃗)^ ⇔ (u⃗, u′⃗)^ ≡ (v⃗, v′⃗)^ [2π].
:::

::: figure De u⃗ à w⃗ (vert), on tourne d'abord de u⃗ à v⃗ (bleu), puis de v⃗ à w⃗ (orange)
<svg viewBox="0 0 320 230">
<title>Relation de Chasles sur les angles orientés</title>
<line x1="130.0" y1="190.0" x2="289.5" y2="161.9" stroke="#0f172a" stroke-width="2.2"/>
<polygon points="289.5,161.9 281.5,167.9 279.9,159.0" fill="#0f172a"/>
<line x1="130.0" y1="190.0" x2="222.9" y2="57.3" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="222.9,57.3 221.4,67.3 214.1,62.1" fill="#1d4ed8"/>
<line x1="130.0" y1="190.0" x2="25.9" y2="65.9" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="25.9,65.9 35.1,69.9 28.2,75.7" fill="#c2410c"/>
<polyline points="192.0,179.1 191.9,178.5 191.8,178.0 191.7,177.4 191.6,176.9 191.5,176.4 191.4,175.8 191.3,175.3 191.1,174.8 191.0,174.2 190.9,173.7 190.7,173.2 190.6,172.6 190.4,172.1 190.2,171.6 190.1,171.1 189.9,170.5 189.7,170.0 189.6,169.5 189.4,169.0 189.2,168.5 189.0,167.9 188.8,167.4 188.6,166.9 188.4,166.4 188.2,165.9 188.0,165.4 187.8,164.9 187.6,164.4 187.3,163.9 187.1,163.4 186.9,162.9 186.6,162.4 186.4,161.9 186.1,161.4 185.9,160.9 185.6,160.4 185.4,159.9 185.1,159.5 184.8,159.0 184.6,158.5 184.3,158.0 184.0,157.6 183.7,157.1 183.4,156.6 183.1,156.2 182.8,155.7 182.5,155.2 182.2,154.8 181.9,154.3 181.6,153.9 181.3,153.4 181.0,153.0 180.6,152.5 180.3,152.1 180.0,151.6 179.6,151.2 179.3,150.8 179.0,150.4 178.6,149.9 178.3,149.5 177.9,149.1 177.5,148.7 177.2,148.3 176.8,147.8 176.4,147.4 176.1,147.0 175.7,146.6 175.3,146.2 174.9,145.8 174.5,145.5 174.2,145.1 173.8,144.7 173.4,144.3 173.0,143.9 172.6,143.6 172.2,143.2 171.7,142.8 171.3,142.5 170.9,142.1 170.5,141.7 170.1,141.4 169.6,141.0 169.2,140.7 168.8,140.4 168.4,140.0 167.9,139.7 167.5,139.4 167.0,139.0 166.6,138.7 166.1,138.4" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/>
<polygon points="166.1,138.4 176.1,140.1 170.7,147.3" fill="#1d4ed8"/>
<polyline points="166.1,138.4 165.4,137.9 164.6,137.4 163.8,136.9 163.1,136.4 162.3,135.9 161.5,135.4 160.7,135.0 159.9,134.5 159.1,134.1 158.3,133.7 157.5,133.3 156.6,132.9 155.8,132.5 155.0,132.2 154.1,131.8 153.3,131.5 152.4,131.1 151.5,130.8 150.7,130.5 149.8,130.2 148.9,129.9 148.1,129.6 147.2,129.4 146.3,129.1 145.4,128.9 144.5,128.7 143.6,128.5 142.7,128.3 141.8,128.1 140.9,128.0 140.0,127.8 139.1,127.7 138.2,127.5 137.3,127.4 136.4,127.3 135.5,127.2 134.6,127.2 133.7,127.1 132.7,127.1 131.8,127.0 130.9,127.0 130.0,127.0 129.1,127.0 128.2,127.0 127.3,127.1 126.3,127.1 125.4,127.2 124.5,127.2 123.6,127.3 122.7,127.4 121.8,127.5 120.9,127.7 120.0,127.8 119.1,128.0 118.2,128.1 117.3,128.3 116.4,128.5 115.5,128.7 114.6,128.9 113.7,129.1 112.8,129.4 111.9,129.6 111.1,129.9 110.2,130.2 109.3,130.5 108.5,130.8 107.6,131.1 106.7,131.5 105.9,131.8 105.0,132.2 104.2,132.5 103.4,132.9 102.5,133.3 101.7,133.7 100.9,134.1 100.1,134.5 99.3,135.0 98.5,135.4 97.7,135.9 96.9,136.4 96.2,136.9 95.4,137.4 94.6,137.9 93.9,138.4 93.1,138.9 92.4,139.5 91.6,140.0 90.9,140.6 90.2,141.2 89.5,141.7" fill="none" stroke="#c2410c" stroke-width="2.4" stroke-linejoin="round"/>
<polygon points="89.5,141.7 93.8,132.7 99.4,139.8" fill="#c2410c"/>
<polyline points="231.9,172.0 231.5,169.7 231.0,167.3 230.4,165.0 229.8,162.6 229.2,160.3 228.4,158.0 227.7,155.7 226.8,153.5 226.0,151.2 225.0,149.0 224.1,146.8 223.0,144.6 221.9,142.5 220.8,140.3 219.6,138.2 218.4,136.2 217.1,134.1 215.8,132.1 214.4,130.1 213.0,128.2 211.6,126.3 210.1,124.4 208.5,122.6 206.9,120.7 205.3,119.0 203.6,117.2 201.9,115.5 200.1,113.9 198.4,112.3 196.5,110.7 194.7,109.2 192.8,107.7 190.8,106.3 188.9,104.9 186.9,103.5 184.8,102.2 182.8,101.0 180.7,99.8 178.6,98.6 176.5,97.5 174.3,96.5 172.1,95.4 169.9,94.5 167.7,93.6 165.4,92.7 163.1,91.9 160.8,91.2 158.5,90.5 156.2,89.9 153.9,89.3 151.5,88.8 149.2,88.3 146.8,87.9 144.4,87.5 142.0,87.2 139.6,86.9 137.2,86.8 134.8,86.6 132.4,86.5 130.0,86.5 127.6,86.5 125.2,86.6 122.8,86.8 120.4,86.9 118.0,87.2 115.6,87.5 113.2,87.9 110.8,88.3 108.5,88.8 106.1,89.3 103.8,89.9 101.5,90.5 99.2,91.2 96.9,91.9 94.6,92.7 92.3,93.6 90.1,94.5 87.9,95.4 85.7,96.5 83.5,97.5 81.4,98.6 79.3,99.8 77.2,101.0 75.2,102.2 73.1,103.5 71.1,104.9 69.2,106.3 67.2,107.7 65.3,109.2 63.5,110.7" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 4"/>
<polygon points="63.5,110.7 67.5,101.5 73.3,108.3" fill="#0f6e56"/>
<circle cx="130.0" cy="190.0" r="3.5" fill="#0f172a"/>
<path d="M292.5,145.9 L303.5,145.9 M300.0,143.1 L303.5,145.9 L300.0,148.7" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<text x="297.5" y="157.8" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<path d="M225.9,41.3 L236.9,41.3 M233.4,38.5 L236.9,41.3 L233.4,44.1" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="230.9" y="53.2" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text>
<path d="M12.9,49.9 L23.9,49.9 M20.4,47.1 L23.9,49.9 L20.4,52.7" fill="none" stroke="#c2410c" stroke-width="1.3"/>
<text x="17.9" y="61.8" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">w</text>
<text x="130.0" y="209.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
</svg>
:::

::: propriete Somme des angles d'un triangle
Pour un triangle ABC : (AB⃗, AC⃗)^ + (BC⃗, BA⃗)^ + (CA⃗, CB⃗)^ ≡ π [2π].
:::

Dans un quadrilatère PQRS, la somme des quatre angles (PQ⃗, PS⃗)^ + (QR⃗, QP⃗)^ + (RS⃗, RQ⃗)^ + (SP⃗, SR⃗)^ est congrue à 0 modulo 2π.

::: exemple (u⃗, v⃗)^ ≡ π/5 et (v⃗, w⃗)^ ≡ π/2 : trouver (−2u⃗, 3w⃗)

1. Chasles : (u⃗, w⃗)^ ≡ π/5 + π/2 ≡ 7π/10.
2. Ici a = −2 et b = 3, donc ab < 0 : on ajoute π, ce qui donne 17π/10.
3. Mesure principale : 17π/10 − 2π = **−3π/10**.

:::

::: piege
**Erreur : changer le signe de l'angle avec celui d'un vecteur.** Pour (−u⃗, v⃗), il est tentant d'écrire −(u⃗, v⃗)^. Opposer un vecteur ajoute un demi-tour ; c'est échanger les deux vecteurs qui change le signe.
:::

::: verifie À toi : le troisième angle
Dans un triangle ABC, (AB⃗, AC⃗)^ ≡ π/7 et (CA⃗, CB⃗)^ ≡ 2π/7. Calcule (BC⃗, BA⃗)^.

---

(BC⃗, BA⃗)^ ≡ π − π/7 − 2π/7 ≡ 4π/7 [2π].
:::

::: retenir
Échanger les vecteurs : opposé. Opposer un seul vecteur : + π. Enchaîner : Chasles.
:::

## ⭕ Angle inscrit, angle au centre, tangente

Des spectateurs sont assis sur un cercle qui passe par les deux poteaux d'un but.
Voient-ils tous le but sous le même angle ?

Un angle est **inscrit** dans un cercle quand son sommet est sur le cercle et que ses côtés recoupent ce cercle (l'un d'eux peut être tangent). L'**angle au centre** associé à l'angle inscrit de côtés [MA) et [MB) est celui de sommet O et de côtés [OA) et [OB).

::: propriete Théorème
Soit un cercle de centre O. Pour tous points distincts A, B, M du cercle :

(OA⃗, OB⃗)^ ≡ 2(MA⃗, MB⃗)^ [2π].

Si (AT) est tangente au cercle en A : (OA⃗, OB⃗)^ ≡ 2(AT⃗, AB⃗)^ [2π].
:::

Si 2x ≡ a [2π], alors 2x = a + 2kπ, donc **x = a/2 + kπ, k ∈ ℤ**. Il reste donc deux valeurs modulo 2π, a/2 et a/2 + π : une pour chaque arc.

::: figure Les angles de sommets M (bleu) et N (orange) interceptent la corde [AB] de part et d'autre ; l'angle au centre est en vert
<svg viewBox="0 0 320 270">
<title>Angles inscrits et angle au centre sur la corde [AB]</title>
<circle cx="160.0" cy="135.0" r="105.0" fill="none" stroke="#0f172a" stroke-width="1.4"/>
<line x1="160.0" y1="135.0" x2="69.1" y2="187.5" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/>
<line x1="160.0" y1="135.0" x2="250.9" y2="187.5" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/>
<polyline points="138.2,147.6 138.5,148.1 138.8,148.6 139.1,149.1 139.4,149.6 139.8,150.0 140.1,150.5 140.5,151.0 140.9,151.4 141.3,151.9 141.7,152.3 142.1,152.7 142.5,153.1 142.9,153.5 143.4,153.9 143.8,154.3 144.3,154.7 144.7,155.0 145.2,155.4 145.7,155.7 146.2,156.1 146.6,156.4 147.1,156.7 147.7,157.0 148.2,157.3 148.7,157.5 149.2,157.8 149.8,158.0 150.3,158.3 150.8,158.5 151.4,158.7 151.9,158.9 152.5,159.1 153.1,159.2 153.6,159.4 154.2,159.5 154.8,159.6 155.3,159.8 155.9,159.9 156.5,160.0 157.1,160.0 157.7,160.1 158.2,160.1 158.8,160.2 159.4,160.2 160.0,160.2 160.6,160.2 161.2,160.2 161.8,160.1 162.3,160.1 162.9,160.0 163.5,160.0 164.1,159.9 164.7,159.8 165.2,159.6 165.8,159.5 166.4,159.4 166.9,159.2 167.5,159.1 168.1,158.9 168.6,158.7 169.2,158.5 169.7,158.3 170.2,158.0 170.8,157.8 171.3,157.5 171.8,157.3 172.3,157.0 172.9,156.7 173.4,156.4 173.8,156.1 174.3,155.7 174.8,155.4 175.3,155.0 175.7,154.7 176.2,154.3 176.6,153.9 177.1,153.5 177.5,153.1 177.9,152.7 178.3,152.3 178.7,151.9 179.1,151.4 179.5,151.0 179.9,150.5 180.2,150.0 180.6,149.6 180.9,149.1 181.2,148.6 181.5,148.1 181.8,147.6" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/>
<polygon points="181.8,147.6 180.6,157.6 173.1,152.6" fill="#0f6e56"/>
<line x1="132.8" y1="33.6" x2="69.1" y2="187.5" stroke="#1d4ed8" stroke-width="1.8"/>
<line x1="132.8" y1="33.6" x2="250.9" y2="187.5" stroke="#1d4ed8" stroke-width="1.8"/>
<line x1="187.2" y1="236.4" x2="69.1" y2="187.5" stroke="#c2410c" stroke-width="1.8"/>
<line x1="187.2" y1="236.4" x2="250.9" y2="187.5" stroke="#c2410c" stroke-width="1.8"/>
<circle cx="160.0" cy="135.0" r="3.5" fill="#0f172a"/>
<circle cx="69.1" cy="187.5" r="3.5" fill="#0f172a"/>
<circle cx="250.9" cy="187.5" r="3.5" fill="#0f172a"/>
<circle cx="132.8" cy="33.6" r="3.5" fill="#0f172a"/>
<circle cx="187.2" cy="236.4" r="3.5" fill="#0f172a"/>
<text x="160.0" y="126.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="55.1" y="198.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="264.9" y="198.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="128.8" y="23.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="191.2" y="257.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text>
</svg>
:::

::: propriete (admises)
Soit A, B, M, N quatre points distincts d'un cercle.

- Si M et N sont sur le même arc ⌢AB : (MA⃗, MB⃗)^ ≡ (NA⃗, NB⃗)^ [2π].
- Si M est sur ⌢AB et N sur ⌢BA : (MA⃗, MB⃗)^ ≡ (NA⃗, NB⃗)^ + π [2π].

Si α est la mesure de (OA⃗, OB⃗) dans ]0 ; 2π[, alors (MA⃗, MB⃗)^ ≡ α/2 pour M sur ⌢BA, et α/2 + π pour M sur ⌢AB.
:::

::: exemple (OA⃗, OB⃗)^ ≡ −4π/7 et M sur ⌢BA : calculer (MA⃗, MB⃗)^

1. La mesure de (OA⃗, OB⃗) dans ]0 ; 2π[ est −4π/7 + 2π = 10π/7.
2. M est sur ⌢BA : (MA⃗, MB⃗)^ ≡ 5π/7 [2π].
3. Sur l'autre arc, on trouverait 5π/7 + π, soit la mesure principale −2π/7.

:::

::: piege
**Erreur : diviser par 2 en gardant 2kπ.** De 2(MA⃗, MB⃗)^ ≡ −4π/7 [2π], on tire (MA⃗, MB⃗)^ = −2π/7 + kπ, k ∈ ℤ. Écrire (MA⃗, MB⃗)^ ≡ −2π/7 [2π] perd la valeur 5π/7, celle de l'autre arc.
:::

::: verifie À toi : avec la tangente
(AT) est tangente en A à un cercle de centre O, B est un autre point du cercle et (AT⃗, AB⃗)^ ≡ 2π/5. Calcule (OA⃗, OB⃗)^.

---

(OA⃗, OB⃗)^ ≡ 2 × 2π/5 ≡ 4π/5 [2π].
:::

::: retenir
Angle au centre = double de l'angle inscrit, modulo 2π ; même arc : mêmes angles ; arcs différents : écart de π.
:::

## 🎯 L'ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π]

Un photographe veut voir deux colonnes A et B sous un angle orienté donné. Où peut-il se placer ?

Soit A ≠ B. Deux cas se lisent directement :

- θ ≡ 0 [2π] : la droite (AB) privée du segment [AB] ;
- θ ≡ π [2π] : le segment [AB] privé de A et B.

::: propriete Théorème
Soit θ ≠ kπ et T un point tel que (AT⃗, AB⃗)^ ≡ θ [2π]. Il existe un unique cercle passant par A et B et tangent à (AT) en A. L'ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π] est l'un des deux arcs de ce cercle, **privé de A et B** :

- ⌢BA si la mesure principale de θ est dans ]0 ; π[ ;
- ⌢AB si elle est dans ]−π ; 0[.
:::

On obtient ainsi un critère de **cocyclicité** : si A, B, M ne sont pas alignés et N est distinct de A et B, alors N est sur le cercle (ABM) si et seulement si 2(NA⃗, NB⃗)^ ≡ 2(MA⃗, MB⃗)^ [2π].

Par exemple, si (MA⃗, MB⃗)^ ≡ π/5 et (NA⃗, NB⃗)^ ≡ 3π/10, les doubles sont 2π/5 et 3π/5, non congrus modulo 2π : N n'est pas sur le cercle (ABM).

::: figure L'arc bleu, ouvert en A et B, est l'ensemble des points M tels que (MA⃗, MB⃗)^ vaut π/3
<svg viewBox="0 0 320 300">
<title>L'arc ⌢BA du cercle tangent à (AT) en A</title>
<polyline points="255.0,190.0 257.4,185.5 259.7,180.9 261.7,176.2 263.5,171.5 265.1,166.6 266.4,161.7 267.6,156.7 268.4,151.7 269.1,146.6 269.5,141.5 269.7,136.4 269.6,131.3 269.3,126.2 268.8,121.1 268.0,116.1 267.0,111.1 265.8,106.1 264.3,101.3 262.6,96.4 260.7,91.7 258.6,87.1 256.3,82.5 253.7,78.1 250.9,73.8 248.0,69.6 244.8,65.6 241.5,61.8 238.0,58.0 234.3,54.5 230.5,51.1 226.5,47.9 222.4,44.9 218.1,42.1 213.7,39.5 209.2,37.1 204.6,34.9 199.9,33.0 195.1,31.2 190.2,29.7 185.3,28.4 180.3,27.4 175.3,26.5 170.2,25.9 165.1,25.6 160.0,25.5 154.9,25.6 149.8,25.9 144.7,26.5 139.7,27.4 134.7,28.4 129.8,29.7 124.9,31.2 120.1,33.0 115.4,34.9 110.8,37.1 106.3,39.5 101.9,42.1 97.6,44.9 93.5,47.9 89.5,51.1 85.7,54.5 82.0,58.0 78.5,61.8 75.2,65.6 72.0,69.6 69.1,73.8 66.3,78.1 63.7,82.5 61.4,87.1 59.3,91.7 57.4,96.4 55.7,101.3 54.2,106.1 53.0,111.1 52.0,116.1 51.2,121.1 50.7,126.2 50.4,131.3 50.3,136.4 50.5,141.5 50.9,146.6 51.6,151.7 52.4,156.7 53.6,161.7 54.9,166.6 56.5,171.5 58.3,176.2 60.3,180.9 62.6,185.5 65.0,190.0" fill="none" stroke="#1d4ed8" stroke-width="3.2" stroke-linejoin="round"/>
<polygon points="65.0,190.0 57.3,183.5 65.6,180.0" fill="#1d4ed8"/>
<polyline points="65.0,190.0 66.3,192.2 67.7,194.4 69.1,196.5 70.5,198.6 72.0,200.7 73.6,202.7 75.2,204.7 76.8,206.6 78.5,208.6 80.2,210.4 82.0,212.3 83.8,214.1 85.7,215.8 87.6,217.5 89.5,219.2 91.5,220.8 93.5,222.4 95.5,223.9 97.6,225.4 99.7,226.8 101.9,228.2 104.1,229.5 106.3,230.8 108.5,232.0 110.8,233.2 113.1,234.3 115.4,235.4 117.7,236.4 120.1,237.3 122.5,238.2 124.9,239.1 127.3,239.9 129.8,240.6 132.2,241.3 134.7,241.9 137.2,242.5 139.7,243.0 142.2,243.4 144.7,243.8 147.3,244.1 149.8,244.4 152.3,244.6 154.9,244.7 157.4,244.8 160.0,244.8 162.6,244.8 165.1,244.7 167.7,244.6 170.2,244.4 172.7,244.1 175.3,243.8 177.8,243.4 180.3,243.0 182.8,242.5 185.3,241.9 187.8,241.3 190.2,240.6 192.7,239.9 195.1,239.1 197.5,238.2 199.9,237.3 202.3,236.4 204.6,235.4 206.9,234.3 209.2,233.2 211.5,232.0 213.7,230.8 215.9,229.5 218.1,228.2 220.3,226.8 222.4,225.4 224.5,223.9 226.5,222.4 228.5,220.8 230.5,219.2 232.4,217.5 234.3,215.8 236.2,214.1 238.0,212.3 239.8,210.4 241.5,208.6 243.2,206.6 244.8,204.7 246.4,202.7 248.0,200.7 249.5,198.6 250.9,196.5 252.3,194.4 253.7,192.2 255.0,190.0" fill="none" stroke="#64748b" stroke-width="1.3" stroke-linejoin="round" stroke-dasharray="4 4"/>
<line x1="43.6" y1="153.0" x2="114.9" y2="276.4" stroke="#c2410c" stroke-width="1.8"/>
<line x1="65.0" y1="190.0" x2="255.0" y2="190.0" stroke="#0f172a" stroke-width="1.8"/>
<polyline points="79.2,214.7 79.5,214.5 79.8,214.3 80.1,214.2 80.4,214.0 80.7,213.8 80.9,213.6 81.2,213.4 81.5,213.3 81.8,213.1 82.0,212.9 82.3,212.7 82.5,212.5 82.8,212.3 83.1,212.0 83.3,211.8 83.6,211.6 83.8,211.4 84.1,211.2 84.3,211.0 84.6,210.7 84.8,210.5 85.0,210.3 85.3,210.0 85.5,209.8 85.7,209.6 86.0,209.3 86.2,209.1 86.4,208.8 86.6,208.6 86.8,208.3 87.0,208.1 87.3,207.8 87.5,207.5 87.7,207.3 87.9,207.0 88.1,206.8 88.3,206.5 88.4,206.2 88.6,205.9 88.8,205.7 89.0,205.4 89.2,205.1 89.3,204.8 89.5,204.5 89.7,204.2 89.8,204.0 90.0,203.7 90.2,203.4 90.3,203.1 90.5,202.8 90.6,202.5 90.8,202.2 90.9,201.9 91.0,201.6 91.2,201.3 91.3,201.0 91.4,200.7 91.5,200.4 91.7,200.1 91.8,199.7 91.9,199.4 92.0,199.1 92.1,198.8 92.2,198.5 92.3,198.2 92.4,197.9 92.5,197.5 92.6,197.2 92.7,196.9 92.7,196.6 92.8,196.2 92.9,195.9 92.9,195.6 93.0,195.3 93.1,194.9 93.1,194.6 93.2,194.3 93.2,194.0 93.3,193.6 93.3,193.3 93.3,193.0 93.4,192.6 93.4,192.3 93.4,192.0 93.5,191.7 93.5,191.3 93.5,191.0 93.5,190.7 93.5,190.3 93.5,190.0" fill="none" stroke="#c2410c" stroke-width="1.8" stroke-linejoin="round"/>
<polygon points="93.5,190.0 97.7,199.1 88.7,198.9" fill="#c2410c"/>
<line x1="197.5" y1="32.1" x2="65.0" y2="190.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="197.5" y1="32.1" x2="255.0" y2="190.0" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="65.0" cy="190.0" r="4" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<circle cx="255.0" cy="190.0" r="4" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<circle cx="197.5" cy="32.1" r="3.5" fill="#0f172a"/>
<circle cx="100.6" cy="251.7" r="3.5" fill="#0f172a"/>
<text x="50.0" y="194.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="270.0" y="194.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="201.5" y="22.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="114.6" y="256.6" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text>
<text x="107.8" y="213.0" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/3</text>
</svg>
:::

::: exemple Construire l'ensemble pour θ = π/3

1. On place T tel que (AT⃗, AB⃗)^ ≡ π/3.
2. Le centre du cercle est à l'intersection de la médiatrice de [AB] et de la perpendiculaire en A à (AT).
3. θ est dans ]0 ; π[ : on garde l'arc ⌢BA, sans A ni B.

:::

::: piege
**Erreur : prendre tout le cercle.** Sur l'autre arc, l'angle (MA⃗, MB⃗)^ vaut θ + π, pas θ. Tout le cercle privé de A et B correspond à 2(MA⃗, MB⃗)^ ≡ 2θ [2π].
:::

::: verifie À toi : un angle droit
Quel est l'ensemble des points M tels que (MA⃗, MB⃗)^ ≡ −π/2 [2π] ?

---

Le demi-cercle ⌢AB de diamètre [AB], privé de A et B.
:::

::: retenir
θ ≠ kπ : un arc ouvert (⌢BA si θ > 0, ⌢AB si θ < 0, θ étant pris en mesure principale) ; θ = 0 ou π : des morceaux de la droite (AB).
:::

## 🧱 Bases orthonormées et déterminant

Sur un cahier, l'axe des ordonnées monte ; sur l'écran d'un téléphone, il descend souvent.
L'axe des abscisses n'a pas bougé. Qu'est-ce que cela change au repère ?

::: definition
Une base (i⃗, j⃗) avec ‖i⃗‖ = ‖j⃗‖ = 1 est **orthonormée directe** si (i⃗, j⃗)^ ≡ π/2 [2π], **orthonormée indirecte** si (i⃗, j⃗)^ ≡ −π/2 [2π].
:::

::: figure À gauche, on tourne de i⃗ vers j⃗ dans le sens direct ; à droite, de i⃗ vers j′⃗ dans le sens indirect
<svg viewBox="0 0 340 190">
<title>Une base directe et une base indirecte</title>
<line x1="42.5" y1="120.0" x2="117.5" y2="120.0" stroke="#0f172a" stroke-width="2.2"/>
<polygon points="117.5,120.0 108.5,124.5 108.5,115.5" fill="#0f172a"/>
<line x1="42.5" y1="120.0" x2="42.5" y2="45.0" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="42.5,45.0 47.0,54.0 38.0,54.0" fill="#1d4ed8"/>
<polyline points="74.0,120.0 74.0,119.5 74.0,118.9 74.0,118.4 73.9,117.8 73.9,117.3 73.8,116.7 73.8,116.2 73.7,115.6 73.6,115.1 73.5,114.5 73.4,114.0 73.3,113.5 73.2,112.9 73.1,112.4 72.9,111.8 72.8,111.3 72.6,110.8 72.5,110.3 72.3,109.7 72.1,109.2 71.9,108.7 71.7,108.2 71.5,107.7 71.3,107.2 71.0,106.7 70.8,106.2 70.6,105.7 70.3,105.2 70.1,104.7 69.8,104.2 69.5,103.8 69.2,103.3 68.9,102.8 68.6,102.4 68.3,101.9 68.0,101.5 67.7,101.0 67.3,100.6 67.0,100.2 66.6,99.8 66.3,99.3 65.9,98.9 65.5,98.5 65.2,98.1 64.8,97.7 64.4,97.3 64.0,97.0 63.6,96.6 63.2,96.2 62.7,95.9 62.3,95.5 61.9,95.2 61.5,94.8 61.0,94.5 60.6,94.2 60.1,93.9 59.7,93.6 59.2,93.3 58.7,93.0 58.2,92.7 57.8,92.4 57.3,92.2 56.8,91.9 56.3,91.7 55.8,91.5 55.3,91.2 54.8,91.0 54.3,90.8 53.8,90.6 53.3,90.4 52.8,90.2 52.2,90.0 51.7,89.9 51.2,89.7 50.7,89.6 50.1,89.4 49.6,89.3 49.0,89.2 48.5,89.1 48.0,89.0 47.4,88.9 46.9,88.8 46.3,88.7 45.8,88.7 45.2,88.6 44.7,88.6 44.1,88.5 43.6,88.5 43.0,88.5 42.5,88.5" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linejoin="round"/>
<polygon points="42.5,88.5 51.7,84.4 51.3,93.4" fill="#1d4ed8"/>
<polyline points="51.5,120.0 51.5,111.0 42.5,111.0" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/>
<circle cx="42.5" cy="120.0" r="3.5" fill="#0f172a"/>
<line x1="222.5" y1="52.5" x2="297.5" y2="52.5" stroke="#0f172a" stroke-width="2.2"/>
<polygon points="297.5,52.5 288.5,57.0 288.5,48.0" fill="#0f172a"/>
<line x1="222.5" y1="52.5" x2="222.5" y2="127.5" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="222.5,127.5 218.0,118.5 227.0,118.5" fill="#c2410c"/>
<polyline points="254.0,52.5 254.0,53.0 254.0,53.6 254.0,54.1 253.9,54.7 253.9,55.2 253.8,55.8 253.8,56.3 253.7,56.9 253.6,57.4 253.5,58.0 253.4,58.5 253.3,59.0 253.2,59.6 253.1,60.1 252.9,60.7 252.8,61.2 252.6,61.7 252.5,62.2 252.3,62.8 252.1,63.3 251.9,63.8 251.7,64.3 251.5,64.8 251.3,65.3 251.0,65.8 250.8,66.3 250.6,66.8 250.3,67.3 250.1,67.8 249.8,68.2 249.5,68.7 249.2,69.2 248.9,69.7 248.6,70.1 248.3,70.6 248.0,71.0 247.7,71.5 247.3,71.9 247.0,72.3 246.6,72.7 246.3,73.2 245.9,73.6 245.5,74.0 245.2,74.4 244.8,74.8 244.4,75.2 244.0,75.5 243.6,75.9 243.2,76.3 242.7,76.6 242.3,77.0 241.9,77.3 241.5,77.7 241.0,78.0 240.6,78.3 240.1,78.6 239.7,78.9 239.2,79.2 238.7,79.5 238.2,79.8 237.8,80.1 237.3,80.3 236.8,80.6 236.3,80.8 235.8,81.0 235.3,81.3 234.8,81.5 234.3,81.7 233.8,81.9 233.3,82.1 232.8,82.3 232.2,82.5 231.7,82.6 231.2,82.8 230.7,82.9 230.1,83.1 229.6,83.2 229.0,83.3 228.5,83.4 228.0,83.5 227.4,83.6 226.9,83.7 226.3,83.8 225.8,83.8 225.2,83.9 224.7,83.9 224.1,84.0 223.6,84.0 223.0,84.0 222.5,84.0" fill="none" stroke="#c2410c" stroke-width="2.2" stroke-linejoin="round"/>
<polygon points="222.5,84.0 231.3,79.1 231.7,88.1" fill="#c2410c"/>
<polyline points="231.5,52.5 231.5,61.5 222.5,61.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/>
<circle cx="222.5" cy="52.5" r="3.5" fill="#0f172a"/>
<path d="M122.5,113.0 L133.5,113.0 M130.0,110.2 L133.5,113.0 L130.0,115.8" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<text x="127.5" y="124.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text>
<path d="M23.5,38.0 L34.5,38.0 M31.0,35.2 L34.5,38.0 L31.0,40.8" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="28.5" y="49.9" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text>
<path d="M302.5,45.5 L313.5,45.5 M310.0,42.7 L313.5,45.5 L310.0,48.3" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<text x="307.5" y="57.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text>
<path d="M203.5,120.5 L214.5,120.5 M211.0,117.7 L214.5,120.5 L211.0,123.3" fill="none" stroke="#c2410c" stroke-width="1.3"/>
<text x="208.5" y="132.4" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j′</text>
</svg>
:::

::: definition
Soit u⃗ et v⃗ non nuls, et u′⃗ le vecteur tel que ‖u′⃗‖ = ‖u⃗‖ et (u⃗, u′⃗)^ ≡ π/2 [2π]. Le **déterminant** de (u⃗, v⃗) est le réel dét(u⃗, v⃗) = v⃗·u′⃗ (produit scalaire). Si l'un des vecteurs est nul, il vaut 0.
:::

::: propriete
- dét(u⃗, v⃗) = 0 ⇔ u⃗ et v⃗ sont colinéaires.
- dét(v⃗, u⃗) = −dét(u⃗, v⃗).
- Base orthonormée directe : dét(u⃗, v⃗) = 1 ; indirecte : dét(u⃗, v⃗) = −1.
:::

::: figure ABCD est un parallélogramme ; u′⃗ est AB⃗ tourné d'un quart de tour direct, et H est le projeté de D sur sa droite
<svg viewBox="0 0 390 255">
<title>Le déterminant : produit scalaire de v⃗ par le vecteur u′⃗</title>
<line x1="242.0" y1="225.0" x2="366.7" y2="153.0" stroke="#64748b" stroke-width="1.4"/>
<line x1="174.7" y1="153.0" x2="366.7" y2="153.0" stroke="#64748b" stroke-width="1.4"/>
<line x1="50.0" y1="225.0" x2="242.0" y2="225.0" stroke="#0f172a" stroke-width="2.2"/>
<polygon points="242.0,225.0 233.0,229.5 233.0,220.5" fill="#0f172a"/>
<line x1="50.0" y1="225.0" x2="174.7" y2="153.0" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="174.7,153.0 169.2,161.4 164.7,153.6" fill="#1d4ed8"/>
<line x1="50.0" y1="225.0" x2="50.0" y2="33.0" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="50.0,33.0 54.5,42.0 45.5,42.0" fill="#c2410c"/>
<line x1="174.7" y1="153.0" x2="50.0" y2="153.0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 4"/>
<polyline points="50.0,161.6 58.6,161.6 58.6,153.0" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/>
<polyline points="93.2,225.0 93.2,224.7 93.2,224.5 93.2,224.2 93.2,224.0 93.2,223.7 93.2,223.5 93.2,223.2 93.2,223.0 93.1,222.7 93.1,222.5 93.1,222.2 93.1,222.0 93.1,221.7 93.1,221.5 93.0,221.2 93.0,221.0 93.0,220.7 93.0,220.5 92.9,220.2 92.9,220.0 92.9,219.7 92.8,219.5 92.8,219.2 92.8,219.0 92.7,218.7 92.7,218.5 92.7,218.2 92.6,218.0 92.6,217.7 92.5,217.5 92.5,217.3 92.5,217.0 92.4,216.8 92.4,216.5 92.3,216.3 92.3,216.0 92.2,215.8 92.1,215.5 92.1,215.3 92.0,215.0 92.0,214.8 91.9,214.5 91.9,214.3 91.8,214.1 91.7,213.8 91.7,213.6 91.6,213.3 91.5,213.1 91.5,212.9 91.4,212.6 91.3,212.4 91.2,212.1 91.2,211.9 91.1,211.7 91.0,211.4 90.9,211.2 90.8,210.9 90.8,210.7 90.7,210.5 90.6,210.2 90.5,210.0 90.4,209.8 90.3,209.5 90.2,209.3 90.1,209.1 90.1,208.8 90.0,208.6 89.9,208.4 89.8,208.1 89.7,207.9 89.6,207.7 89.5,207.4 89.4,207.2 89.3,207.0 89.2,206.7 89.0,206.5 88.9,206.3 88.8,206.1 88.7,205.8 88.6,205.6 88.5,205.4 88.4,205.2 88.3,204.9 88.1,204.7 88.0,204.5 87.9,204.3 87.8,204.1 87.7,203.8 87.5,203.6 87.4,203.4" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/>
<polygon points="87.4,203.4 95.7,209.1 87.9,213.5" fill="#1d4ed8"/>
<circle cx="50.0" cy="225.0" r="3" fill="#0f172a"/>
<circle cx="242.0" cy="225.0" r="3" fill="#0f172a"/>
<circle cx="366.7" cy="153.0" r="3" fill="#0f172a"/>
<circle cx="174.7" cy="153.0" r="3" fill="#0f172a"/>
<circle cx="50.0" cy="153.0" r="3" fill="#0f172a"/>
<text x="40.0" y="239.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="248.0" y="242.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="376.7" y="147.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<text x="178.7" y="143.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<text x="37.0" y="157.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<path d="M63.0,32.0 L74.0,32.0 M70.5,29.2 L74.0,32.0 L70.5,34.8" fill="none" stroke="#c2410c" stroke-width="1.3"/>
<text x="68.0" y="43.9" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u′</text>
<text x="114.8" y="212.9" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/6</text>
</svg>
:::

::: exemple AB = 4, AD = 3 et (AB⃗, AD⃗)^ ≡ π/6 : calculer dét(AB⃗, AD⃗)

1. u′⃗ a pour norme 4, et l'angle géométrique entre u′⃗ et AD⃗ vaut π/2 − π/6 = π/3.
2. dét(AB⃗, AD⃗) = AD⃗·u′⃗ = 3 × 4 × cos(π/3).
3. Donc dét(AB⃗, AD⃗) = **6**. Sur la figure : AH = 1,5 et 4 × 1,5 = 6.

:::

::: piege
**Erreur : confondre déterminant et produit scalaire.** AB⃗·AD⃗ utiliserait l'angle entre AB⃗ et AD⃗. Le déterminant utilise u′⃗ : il est nul pour des vecteurs colinéaires, alors que le produit scalaire est nul pour des vecteurs orthogonaux.
:::

::: verifie À toi : le signe
‖u⃗‖ = 2, ‖v⃗‖ = 5 et (u⃗, v⃗)^ ≡ −π/2. Calcule dét(u⃗, v⃗).

---

u′⃗ et v⃗ sont de sens opposés : dét(u⃗, v⃗) = −2 × 5 = −10.
:::

::: retenir
dét(u⃗, v⃗) = v⃗·u′⃗, avec u′⃗ = u⃗ tourné de π/2 ; nul si colinéaires ; change de signe si on échange u⃗ et v⃗.
:::
