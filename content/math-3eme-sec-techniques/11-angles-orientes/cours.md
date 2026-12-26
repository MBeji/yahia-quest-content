# 🧭 Angles orientés — donner un sens à une rotation

> 💡 «Un quart de tour ne suffit pas à décrire un mouvement : il faut dire de quel côté on tourne.»

Broche d'un tour, bras d'un robot, aiguille d'un appareil de mesure : pour commander une rotation, une mesure sans sens ne suffit pas. Huit notions construisent l'angle orienté, chacune vérifiée sur place. Les angles sont en radians.

## 🔄 Orienter le plan

Un repère peint sur le mandrin d'un tour part de A. Le mandrin tourne d'un sixième de tour autour de O.
Le repère est-il arrivé en M ou en N ?

::: definition
Le sens contraire de celui des aiguilles d'une montre est le **sens positif**, ou **direct**, ou **trigonométrique**. L'autre est le **sens négatif**, ou **indirect**, ou **rétrograde**.
Le **plan orienté** est le plan dont tous les cercles sont orientés ainsi. Un **cercle trigonométrique** est un cercle orienté de rayon 1.
Le couple de demi-droites ([Ox), [Oy)) définit l'**angle orienté** noté (ox⃗, oy⃗).
:::

::: figure De A, le sens direct (+) mène vers M et le sens indirect vers N : même angle géométrique, deux rotations différentes
<svg viewBox="0 0 340 230"><title>Cercle orienté : deux points à un sixième de tour de A</title><circle cx="170.0" cy="115.0" r="80" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="170.0" y1="115.0" x2="250.0" y2="115.0" stroke="#0f172a" stroke-width="2"/><line x1="170.0" y1="115.0" x2="210.0" y2="45.7" stroke="#0f6e56" stroke-width="2.4"/><line x1="170.0" y1="115.0" x2="210.0" y2="184.3" stroke="#d97706" stroke-width="2.4"/><polyline points="200.0,115.0 200.0,114.6 200.0,114.2 200.0,113.8 200.0,113.4 199.9,113.0 199.9,112.6 199.9,112.3 199.8,111.9 199.8,111.5 199.7,111.1 199.7,110.7 199.6,110.3 199.6,109.9 199.5,109.5 199.4,109.1 199.3,108.8 199.3,108.4 199.2,108.0 199.1,107.6 199.0,107.2 198.9,106.9 198.8,106.5 198.7,106.1 198.5,105.7 198.4,105.4 198.3,105.0 198.1,104.6 198.0,104.2 197.9,103.9 197.7,103.5 197.6,103.2 197.4,102.8 197.2,102.4 197.1,102.1 196.9,101.7 196.7,101.4 196.5,101.0 196.4,100.7 196.2,100.3 196.0,100.0 195.8,99.7 195.6,99.3 195.4,99.0 195.2,98.7 194.9,98.3 194.7,98.0 194.5,97.7 194.3,97.4 194.0,97.1 193.8,96.7 193.6,96.4 193.3,96.1 193.1,95.8 192.8,95.5 192.6,95.2 192.3,94.9 192.0,94.6 191.8,94.3 191.5,94.1 191.2,93.8 190.9,93.5 190.7,93.2 190.4,93.0 190.1,92.7 189.8,92.4 189.5,92.2 189.2,91.9 188.9,91.7 188.6,91.4 188.3,91.2 187.9,91.0 187.6,90.7 187.3,90.5 187.0,90.3 186.7,90.1 186.3,89.8 186.0,89.6 185.7,89.4 185.3,89.2 185.0,89.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M185.0 89.0 L194.8 90.2 L190.6 97.1 z" fill="#0f6e56"/><polyline points="212.0,115.0 212.0,115.5 212.0,116.1 212.0,116.6 211.9,117.2 211.9,117.7 211.9,118.3 211.8,118.8 211.8,119.4 211.7,119.9 211.6,120.5 211.6,121.0 211.5,121.6 211.4,122.1 211.3,122.7 211.2,123.2 211.1,123.7 211.0,124.3 210.8,124.8 210.7,125.3 210.6,125.9 210.4,126.4 210.3,126.9 210.1,127.5 209.9,128.0 209.8,128.5 209.6,129.0 209.4,129.5 209.2,130.1 209.0,130.6 208.8,131.1 208.6,131.6 208.4,132.1 208.1,132.6 207.9,133.1 207.7,133.6 207.4,134.1 207.2,134.6 206.9,135.0 206.6,135.5 206.4,136.0 206.1,136.5 205.8,136.9 205.5,137.4 205.2,137.9 204.9,138.3 204.6,138.8 204.3,139.2 204.0,139.7 203.7,140.1 203.3,140.6 203.0,141.0 202.6,141.4 202.3,141.9 201.9,142.3 201.6,142.7 201.2,143.1 200.8,143.5 200.5,143.9 200.1,144.3 199.7,144.7 199.3,145.1 198.9,145.5 198.5,145.8 198.1,146.2 197.7,146.6 197.3,146.9 196.9,147.3 196.4,147.6 196.0,148.0 195.6,148.3 195.1,148.7 194.7,149.0 194.2,149.3 193.8,149.6 193.3,149.9 192.9,150.2 192.4,150.5 191.9,150.8 191.5,151.1 191.0,151.4" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M191.0 151.4 L196.6 143.3 L200.8 150.1 z" fill="#d97706"/><polyline points="134.3,24.8 133.2,25.2 132.2,25.7 131.1,26.1 130.1,26.6 129.0,27.1 128.0,27.6 127.0,28.1 126.0,28.6 124.9,29.1 123.9,29.6 122.9,30.2 121.9,30.7 121.0,31.3 120.0,31.9 119.0,32.5 118.0,33.1 117.1,33.7 116.1,34.3 115.2,35.0 114.2,35.6 113.3,36.3 112.4,37.0 111.5,37.7 110.5,38.4 109.6,39.1 108.8,39.8 107.9,40.5 107.0,41.2 106.1,42.0 105.3,42.7 104.4,43.5 103.6,44.3 102.8,45.1 102.0,45.9 101.1,46.7 100.3,47.5 99.6,48.3 98.8,49.2 98.0,50.0 97.2,50.9 96.5,51.7 95.7,52.6 95.0,53.5 94.3,54.4 93.6,55.2 92.9,56.2 92.2,57.1 91.5,58.0 90.9,58.9 90.2,59.8 89.6,60.8 88.9,61.7 88.3,62.7 87.7,63.7 87.1,64.6 86.5,65.6 85.9,66.6 85.4,67.6 84.8,68.6 84.3,69.6 83.7,70.6 83.2,71.6 82.7,72.7 82.2,73.7 81.8,74.7 81.3,75.8 80.8,76.8 80.4,77.9 80.0,78.9 79.5,80.0 79.1,81.1 78.7,82.1 78.4,83.2 78.0,84.3 77.6,85.4 77.3,86.5 77.0,87.6 76.6,88.7 76.3,89.8 76.0,90.9" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M76.0 90.9 L74.6 81.1 L82.3 83.3 z" fill="#0f172a"/><circle cx="170.0" cy="115.0" r="3.8" fill="#0f172a"/><circle cx="250.0" cy="115.0" r="3.8" fill="#0f172a"/><circle cx="210.0" cy="45.7" r="3.8" fill="#0f6e56"/><circle cx="210.0" cy="184.3" r="3.8" fill="#d97706"/><text x="157.0" y="119.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="264.0" y="119.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="217.5" y="37.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="217.5" y="201.8" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="66.0" y="50.5" text-anchor="middle" font-size="18" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text></svg>
:::

L'angle géométrique AOM^ et l'angle géométrique AON^ sont égaux ; les angles orientés (OA⃗, OM⃗) et (OA⃗, ON⃗) ne le sont pas.

::: exemple Retrouver le point

1. Le programme de la machine demande le sens direct : on tourne à l'inverse des aiguilles d'une montre.
2. En partant de A, on monte : le repère arrive en M.
3. Pour aller ensuite de M vers A par le plus court chemin, on redescend, donc dans le sens indirect : (OM⃗, OA⃗) n'est pas (OA⃗, OM⃗).

:::

::: piege
**Erreur : lire (ox⃗, oy⃗) et (oy⃗, ox⃗) comme le même angle.** Elle tente parce que l'angle géométrique xOy^ est le même. L'angle orienté part de la première demi-droite et va vers la seconde.
:::

::: verifie À toi : l'aiguille
L'aiguille des heures passe de 12 à 3. Dans quel sens tourne-t-elle ?

---

Dans le sens des aiguilles d'une montre, c'est-à-dire le sens indirect. Passer de 3 à 12 par le même quart de cercle serait le sens direct.
:::

::: retenir
Sens direct : contraire aux aiguilles d'une montre. Dans (ox⃗, oy⃗), l'ordre compte.
:::

## ♾️ Les mesures d'un angle orienté

Un plateau indexé amène une pièce de [Ox) à [Oy) en tournant de π/3 dans le sens direct. Un autre réglage lui fait faire d'abord deux tours complets.
Quel nombre décrit chacune de ces deux rotations ?

::: definition
Une **mesure** de l'angle orienté (ox⃗, oy⃗) est notée (ox⃗, oy⃗)^ (le manuel pose un chapeau sur le couple). Si α est l'une d'elles, toutes les mesures sont les réels α + k.2π, k ∈ ℤ. On écrit (ox⃗, oy⃗)^ = α + k.2π, k ∈ ℤ.
:::

::: figure La spirale fait un tour de plus que le petit arc et finit pourtant sur la même demi-droite [Oy)
<svg viewBox="0 0 340 230"><title>Un tour de plus, et la demi-droite revient à la même place</title><line x1="170.0" y1="115.0" x2="270.0" y2="115.0" stroke="#0f172a" stroke-width="2"/><line x1="170.0" y1="115.0" x2="240.7" y2="44.3" stroke="#0f6e56" stroke-width="2.4"/><polyline points="202.0,115.0 202.0,114.7 202.0,114.4 202.0,114.1 202.0,113.7 202.0,113.4 201.9,113.1 201.9,112.8 201.9,112.5 201.9,112.2 201.8,111.9 201.8,111.6 201.8,111.2 201.7,110.9 201.7,110.6 201.7,110.3 201.6,110.0 201.6,109.7 201.5,109.4 201.4,109.1 201.4,108.8 201.3,108.4 201.3,108.1 201.2,107.8 201.1,107.5 201.0,107.2 201.0,106.9 200.9,106.6 200.8,106.3 200.7,106.0 200.6,105.7 200.5,105.4 200.4,105.1 200.3,104.8 200.2,104.5 200.1,104.2 200.0,103.9 199.9,103.6 199.8,103.3 199.7,103.0 199.6,102.8 199.4,102.5 199.3,102.2 199.2,101.9 199.1,101.6 198.9,101.3 198.8,101.0 198.7,100.8 198.5,100.5 198.4,100.2 198.2,99.9 198.1,99.6 197.9,99.4 197.8,99.1 197.6,98.8 197.4,98.5 197.3,98.3 197.1,98.0 197.0,97.7 196.8,97.5 196.6,97.2 196.4,97.0 196.3,96.7 196.1,96.4 195.9,96.2 195.7,95.9 195.5,95.7 195.3,95.4 195.1,95.2 194.9,94.9 194.7,94.7 194.5,94.5 194.3,94.2 194.1,94.0 193.9,93.7 193.7,93.5 193.5,93.3 193.3,93.0 193.1,92.8 192.8,92.6 192.6,92.4" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M192.6 92.4 L201.8 96.0 L196.0 101.6 z" fill="#0f6e56"/><polyline points="218.0,115.0 218.2,110.7 218.1,106.4 217.6,102.1 216.6,97.8 215.3,93.6 213.6,89.4 211.5,85.4 209.1,81.6 206.3,78.0 203.1,74.6 199.7,71.5 195.9,68.7 191.9,66.2 187.7,64.0 183.2,62.3 178.6,60.9 173.8,59.9 168.9,59.4 164.0,59.3 159.0,59.6 154.0,60.4 149.1,61.6 144.3,63.3 139.6,65.4 135.1,67.9 130.8,70.9 126.7,74.2 123.0,77.9 119.5,82.0 116.4,86.4 113.7,91.0 111.4,96.0 109.5,101.1 108.1,106.4 107.2,111.9 106.7,117.5 106.8,123.1 107.3,128.7 108.4,134.4 109.9,139.9 112.0,145.3 114.5,150.5 117.6,155.5 121.0,160.3 124.9,164.7 129.2,168.9 133.9,172.6 138.9,175.9 144.3,178.8 149.9,181.3 155.7,183.2 161.8,184.6 167.9,185.5 174.2,185.8 180.5,185.6 186.8,184.8 193.0,183.5 199.1,181.6 205.1,179.1 210.8,176.1 216.3,172.6 221.5,168.6 226.4,164.1 230.8,159.2 234.9,153.9 238.4,148.2 241.5,142.2 244.0,135.9 246.0,129.3 247.4,122.6 248.2,115.8 248.4,108.8 247.9,101.9 246.9,94.9 245.2,88.1 242.9,81.4 240.0,74.9 236.6,68.6 232.5,62.6 228.0,57.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M228.0 57.0 L236.3 62.2 L229.7 66.7 z" fill="#d97706"/><circle cx="170.0" cy="115.0" r="3.8" fill="#0f172a"/><text x="157.0" y="123.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="282.0" y="119.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="249.2" y="40.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Tours en plus, tours en moins

1. Deux tours directs puis π/3 : la mesure est π/3 + 2 × 2π = 13π/3.
2. Un tour dans le sens indirect retire 2π : π/3 − 2π = −5π/3 mène aussi à [Oy).
3. 17π/4 et −7π/4 mesurent-ils le même angle ? Leur différence est 24π/4 = 6π = 3 × 2π, un nombre entier de tours : oui.

:::

::: propriete
Pour [Ox) donnée et α réel, il existe une **unique** demi-droite [Oy) telle que (ox⃗, oy⃗)^ = α + k.2π, k ∈ ℤ.
Angle nul : k.2π. Angle plat (demi-droites opposées) : π + k.2π. Angle droit direct : π/2 + k.2π. Angle droit indirect : −π/2 + k.2π, avec k ∈ ℤ.
:::

::: piege
**Erreur : ajouter π au lieu de 2π.** Elle tente parce que π « revient sur la même droite ». Un demi-tour mène à la demi-droite opposée : π/3 + π ne mesure pas (ox⃗, oy⃗).
:::

::: verifie À toi : même angle ?
Les réels 5π/6 et −19π/6 mesurent-ils le même angle orienté ?

---

5π/6 − (−19π/6) = 24π/6 = 4π = 2 × 2π : la différence compte deux tours, donc oui.
:::

::: retenir
Deux réels mesurent le même angle orienté quand leur différence est un multiple entier de 2π.
:::

## 🎯 La mesure principale

Le codeur d'un arbre affiche une rotation de 43π/8 radians depuis sa position de départ.
Quelle petite rotation place l'arbre exactement au même endroit ?

::: definition
La **mesure principale** d'un angle orienté est sa mesure θ telle que −π < θ ≤ π. Alors |θ| est la mesure de l'angle géométrique xOy^.
:::

::: exemple Réduire une mesure

1. 43π/8 vaut un peu plus de 5π. On retire des tours entiers : 43π/8 − 3 × 2π = −5π/8.
2. −5π/8 est bien dans ]−π, π] : c'est la mesure principale, et l'angle géométrique vaut 5π/8.
3. Pour −17π/3, on ajoute trois tours : −17π/3 + 6π = π/3. La mesure principale est π/3.

:::

::: piege
**Erreur : donner 5π/3 comme mesure principale.** Elle tente parce que 5π/3 est une mesure correcte et positive. Elle dépasse π : la mesure principale est 5π/3 − 2π = −π/3.
:::

::: methode
1. Choisir l'entier k qui place α + k.2π dans ]−π, π].
2. Vérifier les bornes : π convient, −π ne convient pas.
3. Pour l'angle géométrique, prendre la valeur absolue du résultat.
:::

::: verifie À toi : réduire
Donner la mesure principale d'un angle dont 23π/4 est une mesure, puis son angle géométrique.

---

23π/4 − 3 × 2π = −π/4. La mesure principale est −π/4 et l'angle géométrique mesure π/4.
:::

::: retenir
Mesure principale : dans ]−π, π] ; sa valeur absolue est l'angle géométrique.
:::

## 🔗 La relation de Chasles

Un bras articulé tourne de [Ox) à [Oy) de 3π/4, puis de [Oy) à [Oz) de π/2.
Quelle rotation l'amène directement de [Ox) à [Oz) ?

::: propriete
Pour toutes demi-droites [Ox), [Oy), [Oz) du plan orienté :
(ox⃗, oz⃗)^ = (ox⃗, oy⃗)^ + (oy⃗, oz⃗)^ + k.2π, k ∈ ℤ.
Conséquence : (oy⃗, ox⃗)^ = −(ox⃗, oy⃗)^ + k.2π, k ∈ ℤ.
:::

::: figure L'arc vert puis l'arc orange couvrent ensemble le grand arc noir
<svg viewBox="0 0 320 210"><title>Aller de ox à oy puis de oy à oz revient à aller de ox à oz</title><line x1="150.0" y1="170.0" x2="290.0" y2="170.0" stroke="#0f172a" stroke-width="2"/><line x1="150.0" y1="170.0" x2="263.3" y2="87.7" stroke="#0f6e56" stroke-width="2.4"/><line x1="150.0" y1="170.0" x2="67.7" y2="56.7" stroke="#0f172a" stroke-width="2"/><polyline points="220.0,170.0 220.0,169.5 220.0,168.9 220.0,168.4 220.0,167.8 219.9,167.3 219.9,166.7 219.9,166.2 219.9,165.6 219.8,165.1 219.8,164.5 219.7,164.0 219.7,163.4 219.6,162.9 219.6,162.3 219.5,161.8 219.4,161.2 219.4,160.7 219.3,160.1 219.2,159.6 219.1,159.0 219.1,158.5 219.0,158.0 218.9,157.4 218.8,156.9 218.7,156.3 218.5,155.8 218.4,155.3 218.3,154.7 218.2,154.2 218.1,153.7 217.9,153.1 217.8,152.6 217.7,152.1 217.5,151.5 217.4,151.0 217.2,150.5 217.1,149.9 216.9,149.4 216.7,148.9 216.6,148.4 216.4,147.8 216.2,147.3 216.0,146.8 215.9,146.3 215.7,145.8 215.5,145.3 215.3,144.7 215.1,144.2 214.9,143.7 214.7,143.2 214.5,142.7 214.2,142.2 214.0,141.7 213.8,141.2 213.6,140.7 213.3,140.2 213.1,139.7 212.9,139.2 212.6,138.7 212.4,138.2 212.1,137.7 211.9,137.2 211.6,136.8 211.3,136.3 211.1,135.8 210.8,135.3 210.5,134.8 210.3,134.4 210.0,133.9 209.7,133.4 209.4,133.0 209.1,132.5 208.8,132.0 208.5,131.6 208.2,131.1 207.9,130.7 207.6,130.2 207.3,129.7 207.0,129.3 206.6,128.9" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M206.6 128.9 L215.1 133.9 L208.6 138.5 z" fill="#0f6e56"/><polyline points="195.3,137.1 194.6,136.2 194.0,135.3 193.3,134.5 192.6,133.6 191.9,132.8 191.1,132.0 190.4,131.2 189.6,130.4 188.8,129.6 188.0,128.9 187.2,128.1 186.4,127.4 185.5,126.7 184.7,126.0 183.8,125.4 182.9,124.7 182.0,124.1 181.1,123.4 180.2,122.8 179.3,122.3 178.3,121.7 177.4,121.1 176.4,120.6 175.4,120.1 174.4,119.6 173.4,119.1 172.4,118.7 171.4,118.3 170.4,117.9 169.4,117.5 168.3,117.1 167.3,116.7 166.3,116.4 165.2,116.1 164.1,115.8 163.1,115.5 162.0,115.3 160.9,115.1 159.8,114.9 158.8,114.7 157.7,114.5 156.6,114.4 155.5,114.3 154.4,114.2 153.3,114.1 152.2,114.0 151.1,114.0 150.0,114.0 148.9,114.0 147.8,114.0 146.7,114.1 145.6,114.2 144.5,114.3 143.4,114.4 142.3,114.5 141.2,114.7 140.2,114.9 139.1,115.1 138.0,115.3 136.9,115.5 135.9,115.8 134.8,116.1 133.7,116.4 132.7,116.7 131.7,117.1 130.6,117.5 129.6,117.9 128.6,118.3 127.6,118.7 126.6,119.1 125.6,119.6 124.6,120.1 123.6,120.6 122.6,121.1 121.7,121.7 120.7,122.3 119.8,122.8 118.9,123.4 118.0,124.1 117.1,124.7" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M117.1 124.7 L122.3 116.3 L126.8 122.9 z" fill="#d97706"/><polyline points="255.0,170.0 255.0,167.1 254.8,164.2 254.6,161.4 254.4,158.5 254.0,155.6 253.6,152.8 253.1,149.9 252.5,147.1 251.8,144.3 251.1,141.5 250.2,138.7 249.3,136.0 248.4,133.3 247.3,130.6 246.2,127.9 245.0,125.3 243.7,122.7 242.4,120.1 241.0,117.6 239.5,115.1 238.0,112.7 236.4,110.3 234.7,107.9 233.0,105.6 231.2,103.4 229.3,101.2 227.4,99.0 225.4,96.9 223.4,94.9 221.3,92.9 219.1,91.0 216.9,89.1 214.7,87.3 212.4,85.5 210.0,83.9 207.6,82.2 205.2,80.7 202.7,79.2 200.2,77.8 197.7,76.4 195.1,75.2 192.5,74.0 189.8,72.8 187.1,71.8 184.4,70.8 181.7,69.9 178.9,69.1 176.1,68.3 173.3,67.6 170.5,67.0 167.6,66.5 164.8,66.0 161.9,65.7 159.1,65.4 156.2,65.2 153.3,65.1 150.4,65.0 147.5,65.0 144.6,65.1 141.8,65.3 138.9,65.6 136.0,65.9 133.2,66.4 130.3,66.9 127.5,67.4 124.7,68.1 121.9,68.8 119.1,69.6 116.4,70.5 113.7,71.5 111.0,72.5 108.3,73.6 105.7,74.8 103.1,76.1 100.5,77.4 98.0,78.8 95.5,80.3 93.0,81.8 90.6,83.4 88.3,85.1" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M88.3 85.1 L93.6 76.7 L98.0 83.4 z" fill="#0f172a"/><circle cx="150.0" cy="170.0" r="3.8" fill="#0f172a"/><text x="138.0" y="184.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="304.0" y="174.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="274.6" y="84.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="59.5" y="49.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text></svg>
:::

::: exemple Additionner, puis retrouver un angle manquant

1. Pour le bras : 3π/4 + π/2 = 5π/4, de mesure principale −3π/4.
2. Si (ox⃗, oy⃗)^ = π/5 et (ox⃗, oz⃗)^ = −π/2 à 2π près, Chasles donne (oy⃗, oz⃗)^ = (ox⃗, oz⃗)^ − (ox⃗, oy⃗)^.
3. Soit −π/2 − π/5 = −7π/10, déjà dans ]−π, π].

:::

::: piege
**Erreur : additionner deux mesures dont les couples ne s'enchaînent pas.** Elle tente parce qu'on voit deux nombres et une somme. Il faut que la seconde demi-droite du premier couple soit la première du second ; sinon on retourne un couple en changeant le signe.
:::

::: verifie À toi : deux rotations égales
(ox⃗, oy⃗)^ = 2π/3 et (oy⃗, oz⃗)^ = 2π/3. Quelle est la mesure principale de (ox⃗, oz⃗) ?

---

La somme vaut 4π/3, qui dépasse π. On retire un tour : −2π/3.
:::

::: retenir
Chasles : les couples s'enchaînent, les mesures s'ajoutent, à 2π près.
:::

## 🪞 Images par une symétrie ou une translation

Deux pièces d'une carrosserie sont symétriques : la droite et la gauche. Une rotation programmée de x vers y sert à percer la première.
Quelle rotation programmer sur la pièce symétrique ?

::: propriete
Si [O′x′) et [O′y′) sont les images de [Ox) et [Oy) :
- par la **symétrie orthogonale** S_Δ : (o′x′⃗, o′y′⃗)^ = −(ox⃗, oy⃗)^ + k.2π ;
- par la **translation** t_u⃗ : (o′x′⃗, o′y′⃗)^ = (ox⃗, oy⃗)^ + k.2π, avec k ∈ ℤ.
:::

::: figure À gauche on tourne de x vers y dans le sens direct ; dans l'image, de x′ vers y′ on tourne dans le sens indirect
<svg viewBox="0 0 340 200"><title>La symétrie d’axe D retourne le sens de rotation</title><line x1="170.0" y1="20.0" x2="170.0" y2="190.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="55.0" y1="165.0" x2="134.9" y2="135.9" stroke="#0f172a" stroke-width="2"/><line x1="55.0" y1="165.0" x2="84.1" y2="85.1" stroke="#0f6e56" stroke-width="2.4"/><polyline points="100.1,148.6 99.9,148.1 99.7,147.6 99.5,147.1 99.3,146.6 99.1,146.1 98.9,145.7 98.7,145.2 98.5,144.7 98.3,144.2 98.0,143.8 97.8,143.3 97.6,142.8 97.3,142.4 97.1,141.9 96.8,141.5 96.6,141.0 96.3,140.5 96.0,140.1 95.8,139.7 95.5,139.2 95.2,138.8 94.9,138.3 94.6,137.9 94.3,137.5 94.0,137.0 93.7,136.6 93.4,136.2 93.1,135.8 92.8,135.4 92.4,135.0 92.1,134.5 91.8,134.1 91.4,133.7 91.1,133.4 90.7,133.0 90.4,132.6 90.0,132.2 89.7,131.8 89.3,131.4 88.9,131.1 88.6,130.7 88.2,130.3 87.8,130.0 87.4,129.6 87.0,129.3 86.6,128.9 86.3,128.6 85.9,128.2 85.5,127.9 85.0,127.6 84.6,127.2 84.2,126.9 83.8,126.6 83.4,126.3 83.0,126.0 82.5,125.7 82.1,125.4 81.7,125.1 81.2,124.8 80.8,124.5 80.3,124.2 79.9,124.0 79.5,123.7 79.0,123.4 78.5,123.2 78.1,122.9 77.6,122.7 77.2,122.4 76.7,122.2 76.2,122.0 75.8,121.7 75.3,121.5 74.8,121.3 74.3,121.1 73.9,120.9 73.4,120.7 72.9,120.5 72.4,120.3 71.9,120.1 71.4,119.9" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M71.4 119.9 L81.3 119.4 L78.4 126.8 z" fill="#0f6e56"/><line x1="285.0" y1="165.0" x2="205.1" y2="135.9" stroke="#0f172a" stroke-width="2"/><line x1="285.0" y1="165.0" x2="255.9" y2="85.1" stroke="#d97706" stroke-width="2.4"/><polyline points="239.9,148.6 240.1,148.1 240.3,147.6 240.5,147.1 240.7,146.6 240.9,146.1 241.1,145.7 241.3,145.2 241.5,144.7 241.7,144.2 242.0,143.8 242.2,143.3 242.4,142.8 242.7,142.4 242.9,141.9 243.2,141.5 243.4,141.0 243.7,140.5 244.0,140.1 244.2,139.7 244.5,139.2 244.8,138.8 245.1,138.3 245.4,137.9 245.7,137.5 246.0,137.0 246.3,136.6 246.6,136.2 246.9,135.8 247.2,135.4 247.6,135.0 247.9,134.5 248.2,134.1 248.6,133.7 248.9,133.4 249.3,133.0 249.6,132.6 250.0,132.2 250.3,131.8 250.7,131.4 251.1,131.1 251.4,130.7 251.8,130.3 252.2,130.0 252.6,129.6 253.0,129.3 253.4,128.9 253.7,128.6 254.1,128.2 254.5,127.9 255.0,127.6 255.4,127.2 255.8,126.9 256.2,126.6 256.6,126.3 257.0,126.0 257.5,125.7 257.9,125.4 258.3,125.1 258.8,124.8 259.2,124.5 259.7,124.2 260.1,124.0 260.5,123.7 261.0,123.4 261.5,123.2 261.9,122.9 262.4,122.7 262.8,122.4 263.3,122.2 263.8,122.0 264.2,121.7 264.7,121.5 265.2,121.3 265.7,121.1 266.1,120.9 266.6,120.7 267.1,120.5 267.6,120.3 268.1,120.1 268.6,119.9" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M268.6 119.9 L261.6 126.8 L258.7 119.4 z" fill="#d97706"/><circle cx="55.0" cy="165.0" r="3.8" fill="#0f172a"/><circle cx="285.0" cy="165.0" r="3.8" fill="#0f172a"/><text x="184.0" y="34.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="43.0" y="177.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="299.0" y="177.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O′</text><text x="147.1" y="136.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="88.5" y="77.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="192.9" y="136.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x′</text><text x="251.5" y="77.4" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y′</text></svg>
:::

::: exemple Percer la pièce symétrique

1. Sur la première pièce, (ox⃗, oy⃗)^ = 2π/5.
2. La pièce symétrique est son image par S_Δ : la mesure change de signe, soit −2π/5.
3. On fait ensuite glisser cette pièce sur le tapis (translation) : la mesure reste −2π/5.

:::

::: piege
**Erreur : garder la même mesure après une symétrie orthogonale.** Elle tente parce que la symétrie conserve les angles géométriques. Elle renverse le sens : la mesure orientée est remplacée par son opposée.
:::

::: verifie À toi : deux transformations
(ox⃗, oy⃗)^ = −π/4. On applique une translation, puis une symétrie orthogonale. Quelle mesure obtient-on ?

---

La translation garde −π/4 ; la symétrie orthogonale donne π/4.
:::

::: retenir
Symétrie orthogonale : mesure opposée. Translation : mesure conservée.
:::

## ➡️ L'angle orienté de deux vecteurs

Sur une charpente triangulaire, deux barres sont représentées par des vecteurs qui ne partent pas du même nœud.
Comment définir l'angle orienté de ces deux vecteurs ?

::: definition
u⃗ et v⃗ sont non nuls, et A, B, C sont tels que AB⃗ = u⃗ et AC⃗ = v⃗. L'**angle orienté** (u⃗, v⃗) est celui des demi-droites [AB) et [AC). Il ne dépend pas du point A choisi.
:::

::: propriete
Pour u⃗, v⃗, w⃗ non nuls, à k.2π près (k ∈ ℤ) :
- (u⃗, u⃗)^ = 0 et (u⃗, −u⃗)^ = π ;
- (v⃗, u⃗)^ = −(u⃗, v⃗)^ ;
- (u⃗, w⃗)^ = (u⃗, v⃗)^ + (v⃗, w⃗)^ (Chasles) ;
- (u⃗, −v⃗)^ = (−u⃗, v⃗)^ = (u⃗, v⃗)^ + π ;
- (−u⃗, −v⃗)^ = (u⃗, v⃗)^.

Dans tout triangle ABC : (AB⃗, AC⃗)^ + (CA⃗, CB⃗)^ + (BC⃗, BA⃗)^ = π + n.2π, n ∈ ℤ.
Si ABC est isocèle de sommet principal A : (BC⃗, BA⃗)^ = (CA⃗, CB⃗)^ + n.2π, n ∈ ℤ.
:::

::: figure ABC est direct : aux trois sommets, la flèche tourne dans le sens direct
<svg viewBox="0 0 330 215"><title>Triangle équilatéral direct : la flèche de (AB, AC) tourne dans le sens direct</title><path d="M65.0 185.0 L255.0 185.0 L160.0 20.5 z" fill="#0f6e56" opacity="0.10"/><line x1="65.0" y1="185.0" x2="255.0" y2="185.0" stroke="#0f172a" stroke-width="2"/><line x1="255.0" y1="185.0" x2="160.0" y2="20.5" stroke="#0f172a" stroke-width="2"/><line x1="160.0" y1="20.5" x2="65.0" y2="185.0" stroke="#0f172a" stroke-width="2"/><polyline points="101.0,185.0 101.0,184.5 101.0,184.1 101.0,183.6 101.0,183.1 100.9,182.6 100.9,182.2 100.8,181.7 100.8,181.2 100.8,180.8 100.7,180.3 100.6,179.8 100.6,179.4 100.5,178.9 100.4,178.4 100.3,178.0 100.2,177.5 100.1,177.1 100.0,176.6 99.9,176.1 99.8,175.7 99.6,175.2 99.5,174.8 99.4,174.3 99.2,173.9 99.1,173.4 98.9,173.0 98.8,172.5 98.6,172.1 98.4,171.7 98.3,171.2 98.1,170.8 97.9,170.4 97.7,169.9 97.5,169.5 97.3,169.1 97.1,168.7 96.9,168.2 96.6,167.8 96.4,167.4 96.2,167.0 95.9,166.6 95.7,166.2 95.4,165.8 95.2,165.4 94.9,165.0 94.7,164.6 94.4,164.2 94.1,163.8 93.8,163.5 93.6,163.1 93.3,162.7 93.0,162.3 92.7,162.0 92.4,161.6 92.1,161.3 91.8,160.9 91.4,160.6 91.1,160.2 90.8,159.9 90.5,159.5 90.1,159.2 89.8,158.9 89.4,158.6 89.1,158.2 88.7,157.9 88.4,157.6 88.0,157.3 87.7,157.0 87.3,156.7 86.9,156.4 86.5,156.2 86.2,155.9 85.8,155.6 85.4,155.3 85.0,155.1 84.6,154.8 84.2,154.6 83.8,154.3 83.4,154.1 83.0,153.8" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M83.0 153.8 L92.8 155.1 L88.6 161.9 z" fill="#0f6e56"/><polyline points="237.0,153.8 236.6,154.1 236.2,154.3 235.8,154.6 235.4,154.8 235.0,155.1 234.6,155.3 234.2,155.6 233.8,155.9 233.5,156.2 233.1,156.4 232.7,156.7 232.3,157.0 232.0,157.3 231.6,157.6 231.3,157.9 230.9,158.2 230.6,158.6 230.2,158.9 229.9,159.2 229.5,159.5 229.2,159.9 228.9,160.2 228.6,160.6 228.2,160.9 227.9,161.3 227.6,161.6 227.3,162.0 227.0,162.3 226.7,162.7 226.4,163.1 226.2,163.5 225.9,163.8 225.6,164.2 225.3,164.6 225.1,165.0 224.8,165.4 224.6,165.8 224.3,166.2 224.1,166.6 223.8,167.0 223.6,167.4 223.4,167.8 223.1,168.2 222.9,168.7 222.7,169.1 222.5,169.5 222.3,169.9 222.1,170.4 221.9,170.8 221.7,171.2 221.6,171.7 221.4,172.1 221.2,172.5 221.1,173.0 220.9,173.4 220.8,173.9 220.6,174.3 220.5,174.8 220.4,175.2 220.2,175.7 220.1,176.1 220.0,176.6 219.9,177.1 219.8,177.5 219.7,178.0 219.6,178.4 219.5,178.9 219.4,179.4 219.4,179.8 219.3,180.3 219.2,180.8 219.2,181.2 219.2,181.7 219.1,182.2 219.1,182.6 219.0,183.1 219.0,183.6 219.0,184.1 219.0,184.5 219.0,185.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M219.0 185.0 L215.2 175.9 L223.2 176.1 z" fill="#d97706"/><polyline points="142.0,51.6 142.4,51.9 142.8,52.1 143.2,52.3 143.7,52.5 144.1,52.7 144.5,52.9 144.9,53.1 145.4,53.3 145.8,53.5 146.2,53.7 146.7,53.9 147.1,54.1 147.5,54.2 148.0,54.4 148.4,54.5 148.9,54.7 149.3,54.8 149.8,55.0 150.2,55.1 150.7,55.2 151.1,55.3 151.6,55.5 152.1,55.6 152.5,55.7 153.0,55.8 153.4,55.9 153.9,55.9 154.4,56.0 154.8,56.1 155.3,56.1 155.8,56.2 156.2,56.3 156.7,56.3 157.2,56.3 157.6,56.4 158.1,56.4 158.6,56.4 159.1,56.4 159.5,56.5 160.0,56.5 160.5,56.5 160.9,56.4 161.4,56.4 161.9,56.4 162.4,56.4 162.8,56.3 163.3,56.3 163.8,56.3 164.2,56.2 164.7,56.1 165.2,56.1 165.6,56.0 166.1,55.9 166.6,55.9 167.0,55.8 167.5,55.7 167.9,55.6 168.4,55.5 168.9,55.3 169.3,55.2 169.8,55.1 170.2,55.0 170.7,54.8 171.1,54.7 171.6,54.5 172.0,54.4 172.5,54.2 172.9,54.1 173.3,53.9 173.8,53.7 174.2,53.5 174.6,53.3 175.1,53.1 175.5,52.9 175.9,52.7 176.3,52.5 176.8,52.3 177.2,52.1 177.6,51.9 178.0,51.6" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M178.0 51.6 L172.1 59.5 L168.2 52.5 z" fill="#0f172a"/><circle cx="65.0" cy="185.0" r="3.8" fill="#0f172a"/><circle cx="255.0" cy="185.0" r="3.8" fill="#0f172a"/><circle cx="160.0" cy="20.5" r="3.8" fill="#0f172a"/><text x="52.0" y="195.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="268.0" y="195.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="160.0" y="12.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text></svg>
:::

::: exemple Deux calculs sur des triangles

1. ABC est équilatéral direct : (AB⃗, AC⃗)^ = π/3.
2. Pour (AB⃗, CA⃗), on remplace AC⃗ par son opposé : π/3 + π = 4π/3, de mesure principale −2π/3.
3. Autre triangle, isocèle en A avec (AB⃗, AC⃗)^ = 2π/5 : les deux autres angles sont égaux, de somme π − 2π/5, donc chacun vaut 3π/10.

:::

::: piege
**Erreur : lire (AB⃗, CA⃗) comme l'angle en A du triangle.** Elle tente parce que les trois lettres sont là. CA⃗ pointe vers A : c'est l'opposé de AC⃗, et il faut ajouter π.
:::

::: verifie À toi : au sommet B
ABC est équilatéral direct. Quelle est la mesure principale de (BA⃗, BC⃗) ?

---

Comme ABC est direct, (BC⃗, BA⃗)^ = π/3. On échange les vecteurs : (BA⃗, BC⃗)^ = −π/3.
:::

::: retenir
Un vecteur remplacé par son opposé : on ajoute π. Les deux remplacés : rien ne change.
:::

## ⊥ Colinéarité, orthogonalité et ensembles de points

Un capteur M observe deux bornes A et B d'un atelier.
Où se trouve M quand il les voit alignées, ou sous un angle droit ?

::: propriete
u⃗ et v⃗ non nuls sont **colinéaires** si et seulement si (u⃗, v⃗)^ = kπ, et **orthogonaux** si et seulement si (u⃗, v⃗)^ = π/2 + kπ, avec k ∈ ℤ.
Pour A et B distincts et M différent de A et de B, on a les équivalences suivantes :
- (MA⃗, MB⃗)^ = π + k.2π : M est sur le segment [AB] ;
- (MA⃗, MB⃗)^ = k.2π : M est sur la droite (AB), hors du segment ;
- (MA⃗, MB⃗)^ = π/2 + kπ : M est sur le cercle de diamètre [AB] ;
- (MA⃗, MB⃗)^ = π/2 + k.2π ou −π/2 + k.2π : M est sur un seul des deux demi-cercles.

Dans les quatre cas, k ∈ ℤ.
:::

::: figure Sur le demi-cercle vert (MA⃗, MB⃗) est droit direct ; sur le demi-cercle orange (NA⃗, NB⃗) est droit indirect
<svg viewBox="0 0 340 240"><title>Le cercle de diamètre AB, coupé en deux demi-cercles par la droite (AB)</title><polyline points="255.0,120.0 254.9,116.7 254.7,113.3 254.4,110.0 254.0,106.7 253.4,103.4 252.7,100.2 251.8,96.9 250.8,93.7 249.7,90.6 248.5,87.5 247.2,84.4 245.7,81.4 244.2,78.5 242.5,75.6 240.7,72.8 238.8,70.0 236.8,67.4 234.6,64.8 232.4,62.3 230.1,59.9 227.7,57.6 225.2,55.4 222.6,53.2 220.0,51.2 217.2,49.3 214.4,47.5 211.5,45.8 208.6,44.3 205.6,42.8 202.5,41.5 199.4,40.3 196.3,39.2 193.1,38.2 189.8,37.3 186.6,36.6 183.3,36.0 180.0,35.6 176.7,35.3 173.3,35.1 170.0,35.0 166.7,35.1 163.3,35.3 160.0,35.6 156.7,36.0 153.4,36.6 150.2,37.3 146.9,38.2 143.7,39.2 140.6,40.3 137.5,41.5 134.4,42.8 131.4,44.3 128.5,45.8 125.6,47.5 122.8,49.3 120.0,51.2 117.4,53.2 114.8,55.4 112.3,57.6 109.9,59.9 107.6,62.3 105.4,64.8 103.2,67.4 101.2,70.0 99.3,72.8 97.5,75.6 95.8,78.5 94.3,81.4 92.8,84.4 91.5,87.5 90.3,90.6 89.2,93.7 88.2,96.9 87.3,100.2 86.6,103.4 86.0,106.7 85.6,110.0 85.3,113.3 85.1,116.7 85.0,120.0" fill="none" stroke="#0f6e56" stroke-width="2.8"/><polyline points="85.0,120.0 85.1,123.3 85.3,126.7 85.6,130.0 86.0,133.3 86.6,136.6 87.3,139.8 88.2,143.1 89.2,146.3 90.3,149.4 91.5,152.5 92.8,155.6 94.3,158.6 95.8,161.5 97.5,164.4 99.3,167.2 101.2,170.0 103.2,172.6 105.4,175.2 107.6,177.7 109.9,180.1 112.3,182.4 114.8,184.6 117.4,186.8 120.0,188.8 122.8,190.7 125.6,192.5 128.5,194.2 131.4,195.7 134.4,197.2 137.5,198.5 140.6,199.7 143.7,200.8 146.9,201.8 150.2,202.7 153.4,203.4 156.7,204.0 160.0,204.4 163.3,204.7 166.7,204.9 170.0,205.0 173.3,204.9 176.7,204.7 180.0,204.4 183.3,204.0 186.6,203.4 189.8,202.7 193.1,201.8 196.3,200.8 199.4,199.7 202.5,198.5 205.6,197.2 208.6,195.7 211.5,194.2 214.4,192.5 217.2,190.7 220.0,188.8 222.6,186.8 225.2,184.6 227.7,182.4 230.1,180.1 232.4,177.7 234.6,175.2 236.8,172.6 238.8,170.0 240.7,167.2 242.5,164.4 244.2,161.5 245.7,158.6 247.2,155.6 248.5,152.5 249.7,149.4 250.8,146.3 251.8,143.1 252.7,139.8 253.4,136.6 254.0,133.3 254.4,130.0 254.7,126.7 254.9,123.3 255.0,120.0" fill="none" stroke="#d97706" stroke-width="2.8"/><line x1="85.0" y1="120.0" x2="255.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><line x1="206.2" y1="43.1" x2="85.0" y2="120.0" stroke="#0f6e56" stroke-width="2"/><line x1="206.2" y1="43.1" x2="255.0" y2="120.0" stroke="#0f6e56" stroke-width="2"/><line x1="133.8" y1="196.9" x2="85.0" y2="120.0" stroke="#d97706" stroke-width="2"/><line x1="133.8" y1="196.9" x2="255.0" y2="120.0" stroke="#d97706" stroke-width="2"/><circle cx="85.0" cy="120.0" r="3.8" fill="#0f172a"/><circle cx="255.0" cy="120.0" r="3.8" fill="#0f172a"/><circle cx="206.2" cy="43.1" r="3.8" fill="#0f6e56"/><circle cx="133.8" cy="196.9" r="3.8" fill="#d97706"/><text x="71.0" y="124.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="269.0" y="124.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="212.6" y="34.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="127.4" y="215.0" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text></svg>
:::

::: exemple Placer le capteur

1. Le capteur voit A et B sous un angle droit : le triangle AMB est rectangle en M, donc M est sur le cercle de diamètre [AB].
2. A est à gauche et B à droite. En un point du demi-cercle du haut, on tourne de MA⃗ vers MB⃗ dans le sens direct.
3. La condition (MA⃗, MB⃗)^ = π/2 à 2π près retient donc ce demi-cercle, sans A ni B.

:::

::: piege
**Erreur : écrire colinéaires quand (u⃗, v⃗)^ = k.2π seulement.** Elle tente parce qu'on pense à deux vecteurs de même sens. Les vecteurs de sens contraires sont aussi colinéaires : leur mesure est π, d'où kπ.
:::

::: verifie À toi : le milieu
M est le milieu de [AB]. Quelle est la mesure principale de (MA⃗, MB⃗) ?

---

MA⃗ et MB⃗ sont opposés : la mesure principale est π.
:::

::: retenir
Colinéaires : kπ. Orthogonaux : π/2 + kπ. Avec k.2π à la place, on précise le sens.
:::

## 📐 Repère direct ou indirect

La table d'une fraiseuse a deux axes perpendiculaires. Un technicien échange par erreur les noms des deux axes.
La machine tourne-t-elle encore dans le même sens ?

::: definition
Soit (O, i⃗, j⃗) un repère orthonormé du plan orienté. Il est **direct** si (i⃗, j⃗)^ = π/2 + k2π, k ∈ ℤ. Il est **indirect** si (i⃗, j⃗)^ = −π/2 + k2π, k ∈ ℤ.
:::

::: figure La flèche va de i⃗ vers j⃗ : sens direct à gauche, sens indirect à droite
<svg viewBox="0 0 340 185"><title>À gauche un repère direct, à droite un repère indirect</title><line x1="45.0" y1="120.0" x2="120.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><path d="M120.0 120.0 L111.0 124.0 L111.0 116.0 z" fill="#0f172a"/><line x1="45.0" y1="120.0" x2="45.0" y2="45.0" stroke="#0f6e56" stroke-width="2"/><path d="M45.0 45.0 L49.0 54.0 L41.0 54.0 z" fill="#0f6e56"/><polyline points="71.0,120.0 71.0,119.5 71.0,119.0 71.0,118.5 70.9,118.0 70.9,117.5 70.8,116.9 70.8,116.4 70.7,115.9 70.6,115.4 70.5,114.9 70.4,114.4 70.3,113.9 70.2,113.4 70.0,112.9 69.9,112.5 69.7,112.0 69.6,111.5 69.4,111.0 69.2,110.5 69.0,110.1 68.8,109.6 68.6,109.1 68.4,108.7 68.2,108.2 67.9,107.7 67.7,107.3 67.4,106.9 67.2,106.4 66.9,106.0 66.6,105.6 66.3,105.1 66.0,104.7 65.7,104.3 65.4,103.9 65.1,103.5 64.8,103.1 64.4,102.7 64.1,102.4 63.7,102.0 63.4,101.6 63.0,101.3 62.6,100.9 62.3,100.6 61.9,100.2 61.5,99.9 61.1,99.6 60.7,99.3 60.3,99.0 59.9,98.7 59.4,98.4 59.0,98.1 58.6,97.8 58.1,97.6 57.7,97.3 57.3,97.1 56.8,96.8 56.3,96.6 55.9,96.4 55.4,96.2 54.9,96.0 54.5,95.8 54.0,95.6 53.5,95.4 53.0,95.3 52.5,95.1 52.1,95.0 51.6,94.8 51.1,94.7 50.6,94.6 50.1,94.5 49.6,94.4 49.1,94.3 48.6,94.2 48.1,94.2 47.5,94.1 47.0,94.1 46.5,94.0 46.0,94.0 45.5,94.0 45.0,94.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M45.0 94.0 L54.1 90.3 L53.9 98.3 z" fill="#d97706"/><circle cx="45.0" cy="120.0" r="3.8" fill="#0f172a"/><text x="120.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i⃗</text><text x="60.0" y="55.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j⃗</text><text x="35.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="45.0" y="169.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">direct</text><line x1="295.0" y1="120.0" x2="220.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><path d="M220.0 120.0 L229.0 116.0 L229.0 124.0 z" fill="#0f172a"/><line x1="295.0" y1="120.0" x2="295.0" y2="45.0" stroke="#0f6e56" stroke-width="2"/><path d="M295.0 45.0 L299.0 54.0 L291.0 54.0 z" fill="#0f6e56"/><polyline points="269.0,120.0 269.0,119.5 269.0,119.0 269.0,118.5 269.1,118.0 269.1,117.5 269.2,116.9 269.2,116.4 269.3,115.9 269.4,115.4 269.5,114.9 269.6,114.4 269.7,113.9 269.8,113.4 270.0,112.9 270.1,112.5 270.3,112.0 270.4,111.5 270.6,111.0 270.8,110.5 271.0,110.1 271.2,109.6 271.4,109.1 271.6,108.7 271.8,108.2 272.1,107.7 272.3,107.3 272.6,106.9 272.8,106.4 273.1,106.0 273.4,105.6 273.7,105.1 274.0,104.7 274.3,104.3 274.6,103.9 274.9,103.5 275.2,103.1 275.6,102.7 275.9,102.4 276.3,102.0 276.6,101.6 277.0,101.3 277.4,100.9 277.7,100.6 278.1,100.2 278.5,99.9 278.9,99.6 279.3,99.3 279.7,99.0 280.1,98.7 280.6,98.4 281.0,98.1 281.4,97.8 281.9,97.6 282.3,97.3 282.7,97.1 283.2,96.8 283.7,96.6 284.1,96.4 284.6,96.2 285.1,96.0 285.5,95.8 286.0,95.6 286.5,95.4 287.0,95.3 287.5,95.1 287.9,95.0 288.4,94.8 288.9,94.7 289.4,94.6 289.9,94.5 290.4,94.4 290.9,94.3 291.4,94.2 291.9,94.2 292.5,94.1 293.0,94.1 293.5,94.0 294.0,94.0 294.5,94.0 295.0,94.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M295.0 94.0 L286.1 98.3 L285.9 90.3 z" fill="#d97706"/><circle cx="295.0" cy="120.0" r="3.8" fill="#0f172a"/><text x="220.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i⃗</text><text x="280.0" y="55.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j⃗</text><text x="305.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="295.0" y="169.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">indirect</text></svg>
:::

::: exemple Retourner un axe
(O, i⃗, j⃗) est direct. Que dire de (O, i⃗, −j⃗) ?

1. Un seul vecteur est remplacé par son opposé : on ajoute π.
2. (i⃗, −j⃗)^ = π/2 + π = 3π/2, de mesure principale −π/2.
3. Le repère (O, i⃗, −j⃗) est indirect.

:::

::: piege
**Erreur : croire qu'échanger i⃗ et j⃗ ne change rien.** Elle tente parce que les deux axes restent à leur place. (j⃗, i⃗)^ = −π/2 : le repère (O, j⃗, i⃗) est indirect.
:::

::: verifie À toi : l'autre axe
(O, i⃗, j⃗) est direct. Le repère (O, −i⃗, j⃗) l'est-il ?

---

(−i⃗, j⃗)^ = π/2 + π = 3π/2, de mesure principale −π/2 : il est indirect.
:::

::: retenir
Repère direct : (i⃗, j⃗)^ = π/2 + k2π ; indirect : −π/2 + k2π.
:::

> 🏆 Tu sais dire de combien on tourne, et de quel côté. Prochaine étape : les formules trigonométriques.
