# 🚀 Mouvement dans un champ gravitationnel — du ballon au satellite

> 💡 «Une seule cause, l'attraction d'un astre, courbe la trajectoire d'un ballon comme celle d'une lune.»

Au chapitre de la dynamique, on remontait d'un mouvement aux forces. Ici la force est connue : près du sol c'est le poids, loin de la Terre c'est l'attraction gravitationnelle. On en déduit le mouvement. Huit notions : les équations d'un projectile, sa trajectoire, sa flèche et sa portée, l'exploitation de mesures, les lois de Kepler, le satellite en orbite circulaire, sa période, le satellite stationnaire. On suppose acquis : la deuxième loi de Newton, le repère de Frenet et le champ de gravitation. Dans tout le cours, l'action de l'air est négligée et, près du sol, g = 9,8 m/s².

## 🎾 Chute libre avec vitesse initiale : les équations horaires

Une raquette frappe une balle à 15 m/s, vers le haut et vers l'avant, sous un angle de 37° avec l'horizontale.
Où sera la balle une demi-seconde plus tard, et dans quelle direction ira-t-elle ?

::: definition
**Projectile** — Solide lancé avec une vitesse initiale v⃗₀ et soumis à son seul poids : il est en **chute libre**. La deuxième loi de Newton donne m g⃗ = m a⃗, donc a⃗ = g⃗ à chaque instant.
:::

::: figure Seul le poids agit : au point G, l'accélération est verticale vers le bas, quelle que soit la direction du mouvement
<svg viewBox="0 0 340 210"><title>Lancer oblique depuis O : vitesse initiale faisant l'angle alpha avec l'axe des x, accélération verticale vers le bas au point G</title><line x1="50" y1="180" x2="317" y2="180" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,180 317,183.6 317,176.4" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="38" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,30 53.6,38 46.4,38" fill="#0f172a"/><text x="322" y="197" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="38" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><text x="38" y="197" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="50,180 56.1,171.1 62.1,162.7 68.2,154.8 74.2,147.3 80.3,140.2 86.4,133.6 92.4,127.5 98.5,121.8 104.6,116.6 110.6,111.8 116.7,107.5 122.7,103.6 128.8,100.2 134.9,97.3 140.9,94.8 147,92.7 153,91.1 159.1,90 165.2,89.3 171.2,89.1 177.3,89.3 183.3,90 189.4,91.1 195.5,92.7 201.5,94.8 207.6,97.3 213.7,100.2 219.7,103.6 225.8,107.5 231.8,111.8 237.9,116.6 244,121.8 250,127.5 256.1,133.6 262.1,140.2 268.2,147.3 274.3,154.8 280.3,162.7 286.4,171.1 292.4,180" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/><line x1="50" y1="180" x2="95.5" y2="111.8" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="99.9,105.1 98.5,113.8 92.5,109.8" fill="#1d4ed8"/><text x="84" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><path d="M80 180 A30 30 0 0 0 66.6 155" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="88" y="165" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="234.8" cy="114.1" r="5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="234.8" y1="114.1" x2="234.8" y2="154.1" stroke="#c2410c" stroke-width="2.4"/><polygon points="234.8,162.1 231.2,154.1 238.4,154.1" fill="#c2410c"/><text x="248.8" y="154.1" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><text x="242.8" y="104.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text></svg>
:::

Sur la figure, le repère est (O, i⃗, k⃗), k⃗ vertical vers le haut, et α est l'angle de v⃗₀ avec i⃗. Les conditions initiales sont x = z = 0, v_x = v₀ cos α et v_z = v₀ sin α. On primitive a_x = 0 et a_z = −g :

$$ v_x = v₀ cos α    v_z = −g t + v₀ sin α $$
$$ x = (v₀ cos α) t    z = −½ g t² + (v₀ sin α) t $$

La coordonnée hors du plan reste nulle : le mouvement a lieu dans le plan vertical qui contient v⃗₀. Ces équations valent jusqu'au premier choc.

::: exemple La balle de la raquette (cos 37° = 0,80 ; sin 37° = 0,60)

1. On projette v⃗₀, car les conditions initiales portent sur les composantes : v_x = 12 m/s et v_z(0) = 9,0 m/s.
2. À t = 0,50 s, x = 12 × 0,50 = 6,0 m et z = −4,9 × 0,25 + 9,0 × 0,50 = 3,3 m.
3. La vitesse a pour composantes 12 et 9,0 − 4,9 = 4,1 m/s, soit v = √(12² + 4,1²) = 12,7 m/s.
4. Son angle θ avec l'horizontale vérifie tan θ = v_z/v_x = 4,1/12, donc θ = 19° : elle monte encore.

:::

::: piege
**Erreur : garder une force « du lancer » après le contact.** La raquette a quitté la balle : elle ne la pousse plus. Il ne reste que le poids, et v_x ne change pas.
:::

::: propriete
**Cas particuliers** — Lancer sous l'horizontale : α est négatif, v_z(0) = −v₀ sin β, où β est l'angle sous l'horizontale. Lancer vertical : v_x = 0, le mouvement est rectiligne, vers le haut (α = 90°) ou vers le bas (α = −90°). Si O n'est pas le point de départ, on ajoute les coordonnées initiales.
:::

::: verifie À toi : une pierre vers le haut
Du bord d'un toit à h = 12 m du sol, on lance une pierre verticalement vers le haut à 7,0 m/s. O est au sol. Écris z(t) et donne la date du point le plus haut.

---

La position initiale s'ajoute : z = −4,9 t² + 7,0 t + 12. Au plus haut, la pierre rebrousse chemin : v_z = −9,8 t + 7,0 = 0, soit t = 0,71 s.
:::

::: retenir
a⃗ = g⃗ ; horizontalement mouvement uniforme, verticalement uniformément varié.
:::

## 🌈 La trajectoire parabolique

Un photographe voit la courbe décrite par la balle, sans pouvoir lire les dates.
Quelle relation lie directement z à x ?

::: propriete
**Équation cartésienne** — On tire t = x/(v₀ cos α) de la première équation horaire et on le reporte dans la seconde. Pour un tir non vertical depuis O :

$$ z = −(g / (2 v₀² cos² α)) x² + (tan α) x $$

C'est un arc de **parabole**. D'un point de hauteur h, à la verticale de O, on ajoute h.
:::

::: figure Lancé de la hauteur h, le projectile décrit un arc de parabole et touche le sol en I, où z = 0
<svg viewBox="0 0 340 200"><title>Trajectoire parabolique d'un projectile lancé d'un point de hauteur h, qui touche le sol au point I</title><line x1="20" y1="170" x2="325" y2="170" stroke="#94a3b8" stroke-width="1.4"/><line x1="60" y1="170" x2="60" y2="28" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,20 63.6,28 56.4,28" fill="#0f172a"/><line x1="60" y1="170" x2="317" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,170 317,173.6 317,166.4" fill="#0f172a"/><text x="48" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><text x="322" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="48" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="60,102 64,99 68,96.2 72,93.6 76,91.2 80,88.9 84,86.8 88,84.9 92,83.2 96,81.6 100,80.2 104,79 108,78 112,77.2 116,76.5 120,76 124,75.7 128,75.5 132,75.6 136,75.8 140,76.2 144,76.7 148,77.5 152,78.4 156,79.5 160,80.8 164,82.2 168,83.8 172,85.6 176,87.6 180,89.8 184,92.1 188,94.6 192,97.3 196,100.2 200,103.2 204,106.4 208,109.8 212,113.4 216,117.1 220,121 224,125.1 228,129.4 232,133.9 236,138.5 240,143.3 244,148.3 248,153.5 252,158.8 256,164.3 260,170" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="60" cy="102" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="260" cy="170" r="4.4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="48" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text><text x="260" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="60" y1="102" x2="97.3" y2="73.4" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="103.7,68.6 99.5,76.3 95.1,70.6" fill="#1d4ed8"/><text x="99.7" y="60.6" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text></svg>
:::

L'abscisse du point I de la figure est la solution positive de z(x) = 0.

::: exemple La balle devant un mur à 12 m

1. Avec v₀ = 15 m/s et α = 37° : g/(2 × 12²) = 0,034, donc z = −0,034 x² + 0,75 x.
2. Le mur est une abscisse : on remplace x par 12, et z = −4,9 + 9,0 = 4,1 m.
3. La date du choc vient de x = 12 t : t = 1,0 s.
4. La balle descend-elle ? v_z = 9,0 − 9,8 × 1,0 = −0,80 m/s : oui, à peine.

:::

::: methode
**Atteindre ou franchir** — Cible fixe : écrire z(x_cible). Obstacle de hauteur l : exiger z > l à son abscisse. Cible mobile : écrire ses équations, puis imposer même x et même z **à la même date**. Cas limite : tir vertical, pas d'équation z(x), on travaille avec z(t).
:::

::: methode
**Lire une équation donnée** — Comparer terme à terme : le coefficient de x vaut tan α ; celui de x² vaut −g/(2 v₀² cos² α) ; le terme constant est la hauteur de départ. Cas limite : lancer horizontal, pas de terme en x.
:::

::: methode
**Vitesse en un point** — Calculer t, puis v_x et v_z ; la valeur est √(v_x² + v_z²). Deux vitesses sont perpendiculaires quand leur produit scalaire v_x v'_x + v_z v'_z est nul. Exemple avec la balle : à t = 1,0 s, v⃗ = 12 i⃗ − 0,80 k⃗ et v⃗₀ = 12 i⃗ + 9,0 k⃗ ; le produit vaut 144 − 7,2 = 137, donc elles ne sont pas perpendiculaires.
:::

::: verifie À toi : lancer horizontal
Une bille quitte horizontalement, à 3,0 m/s, une table de 0,80 m. O est au sol sous le bord. Écris z(x) et trouve l'abscisse du point de chute.

---

α = 0 : z = 0,80 − (9,8/(2 × 9,0)) x² = 0,80 − 0,544 x². z = 0 donne x = √(0,80/0,544) = 1,2 m.
:::

::: retenir
On élimine t : z(x) est une parabole, qui ne contient aucune date.
:::

## 🏔️ Flèche, portée et durée du vol

Un joueur veut envoyer un ballon par-dessus un muret et le faire retomber loin.
Jusqu'où monte le ballon, et jusqu'où va-t-il ?

::: definition
**Flèche et portée** — La **flèche** z_S est la hauteur maximale par rapport au sol. La **portée** x_P est l'abscisse du point d'impact P sur le sol.
:::

Pour un tir depuis le sol horizontal, au sommet v_z = 0, puis au retour z = 0 :

$$ t_S = v₀ sin α / g    z_S = v₀² sin² α / (2 g) $$
$$ t_P = 2 v₀ sin α / g    x_P = v₀² sin 2α / g $$

::: figure Avec la même vitesse, les tirs à 37° et à 53° retombent au même point P ; le second monte plus haut
<svg viewBox="0 0 340 200"><title>Deux trajectoires de même vitesse initiale, à 37 et 53 degrés : la plus haute est celle à 53 degrés, elles retombent au même point P</title><line x1="20" y1="170" x2="325" y2="170" stroke="#94a3b8" stroke-width="1.4"/><polyline points="40,170 46.6,165.1 53.2,160.6 59.8,156.3 66.4,152.1 73.1,148.3 79.7,144.7 86.3,141.3 92.9,138.3 99.5,135.4 106.1,132.8 112.7,130.5 119.3,128.3 126,126.5 132.6,124.9 139.2,123.5 145.8,122.4 152.4,121.5 159,120.9 165.6,120.5 172.2,120.4 178.9,120.5 185.5,120.9 192.1,121.5 198.7,122.4 205.3,123.5 211.9,124.9 218.5,126.5 225.1,128.3 231.8,130.5 238.4,132.8 245,135.4 251.6,138.3 258.2,141.3 264.8,144.7 271.4,148.3 278,152.1 284.7,156.3 291.3,160.6 297.9,165.1 304.5,170" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><polyline points="40,170 46.6,161.4 53.2,153.3 59.8,145.5 66.4,138.3 73.1,131.4 79.7,125.1 86.3,119.1 92.9,113.6 99.5,108.5 106.1,103.9 112.7,99.7 119.3,95.9 126,92.7 132.6,89.8 139.2,87.3 145.8,85.3 152.4,83.8 159,82.7 165.6,82.1 172.2,81.9 178.9,82.1 185.5,82.7 192.1,83.8 198.7,85.3 205.3,87.3 211.9,89.8 218.5,92.7 225.1,95.9 231.8,99.7 238.4,103.9 245,108.5 251.6,113.6 258.2,119.1 264.8,125.1 271.4,131.4 278,138.3 284.7,145.5 291.3,153.3 297.9,161.4 304.5,170" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><circle cx="40" cy="170" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="304.5" cy="170" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="40" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="304.5" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="172" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 37°</text><text x="172" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 53°</text></svg>
:::

Sur la figure, la hauteur de chaque sommet est z_S et la distance OP est x_P.

::: exemple La balle à 15 m/s et 37°

1. Sommet : t_S = 9,0/9,8 = 0,92 s, puis z_S = 9,0²/19,6 = 4,1 m.
2. Retour au sol : par symétrie, t_P = 2 t_S = 1,84 s.
3. Portée : x_P = v_x t_P = 12 × 1,84 = 22 m.
4. Au sommet la vitesse est horizontale, de valeur v_x = 12 m/s : elle est minimale mais non nulle.

:::

::: piege
**Erreur : « au sommet, la balle s'arrête ».** Seule v_z s'annule. Un tir vertical est le seul cas où la vitesse entière s'annule.
:::

::: propriete
**Angles et portée** — Sur sol horizontal, à v₀ donnée, la portée est maximale pour 45°. Deux angles complémentaires (α et 90° − α) donnent la même portée. Le quotient z_S/x_P vaut (tan α)/4. Cas limite : α = 90°, la portée est nulle et la flèche vaut v₀²/(2 g). Si le départ est à la hauteur h, t_S ne change pas, on ajoute h à z_S, et t_P et x_P se calculent en écrivant z = 0.
:::

::: verifie À toi : l'autre angle
Le tir à 15 m/s sous 53° a-t-il la même portée ? Quelle est sa durée ?

---

37° + 53° = 90° : même portée, 22 m. Ici v_z(0) = 12 m/s, donc t_P = 2 × 12/9,8 = 2,45 s : plus long que sous 37°.
:::

::: retenir
Sommet : v_z = 0 ; impact au sol : z = 0.
:::

## 📈 Retrouver le lancer à partir de mesures

Un logiciel de vidéo livre les courbes v_x(t) et v_z(t) d'un ballon.
Quelle était la vitesse de départ ?

::: figure La composante horizontale est constante ; la composante verticale décroît régulièrement et s'annule à t = 1,5 s
<svg viewBox="0 0 340 235"><title>Graphes de la composante horizontale, constante à 8 m/s, et de la composante verticale, qui décroît de 14,7 m/s à moins 14,7 m/s en 3 s</title><line x1="100" y1="29" x2="100" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="29" x2="140" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="180" y1="29" x2="180" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="220" y1="29" x2="220" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="29" x2="260" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="300" y1="29" x2="300" y2="221" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="125" x2="317" y2="125" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,125 317,128.6 317,121.4" fill="#0f172a"/><line x1="60" y1="227" x2="60" y2="20" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,12 63.6,20 56.4,20" fill="#0f172a"/><text x="322" y="157" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="68" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><line x1="56" y1="36.8" x2="64" y2="36.8" stroke="#0f172a" stroke-width="1.6"/><text x="52" y="40.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14,7</text><line x1="56" y1="77" x2="64" y2="77" stroke="#0f172a" stroke-width="1.6"/><text x="52" y="81" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="56" y1="213.2" x2="64" y2="213.2" stroke="#0f172a" stroke-width="1.6"/><text x="52" y="217.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−14,7</text><line x1="180" y1="121" x2="180" y2="129" stroke="#0f172a" stroke-width="1.6"/><text x="180" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text><line x1="300" y1="121" x2="300" y2="129" stroke="#0f172a" stroke-width="1.6"/><text x="300" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="60" y1="77" x2="300" y2="77" stroke="#0f6e56" stroke-width="2.6"/><line x1="60" y1="36.8" x2="300" y2="213.2" stroke="#1d4ed8" stroke-width="2.6"/><text x="292" y="69" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v<tspan font-size="9" dy="3">x</tspan></text><text x="268" y="211.2" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v<tspan font-size="9" dy="3">z</tspan></text></svg>
:::

La droite verte donne v_x = v₀ cos α. La droite bleue a pour ordonnée à l'origine v₀ sin α et pour pente −g.

::: exemple Le ballon filmé

1. À t = 0 : v_x = 8,0 m/s et v_z = 14,7 m/s, d'où v₀ = √(8,0² + 14,7²) = 16,7 m/s.
2. L'angle vérifie tan α = 14,7/8,0, soit α = 61°.
3. La pente vaut (0 − 14,7)/1,5 = −9,8 m/s², ce qui contrôle g.
4. Le sommet est à la date où la droite bleue coupe l'axe : t_S = 1,5 s.

:::

::: methode
**Tirs d'essai** — Lancer horizontal, z compté **vers le bas** depuis le point de départ : z = g x²/(2 v₀²). Le graphe z = f(x²) est une droite par l'origine, de pente g/(2 v₀²). Lancer vertical depuis la hauteur h, durée de vol t connue : écrire z(t) = 0 et isoler v₀. Cas limite : sans départ horizontal, la droite z(x²) n'existe plus.
:::

::: piege
**Erreur : prendre v₀ pour la somme des composantes, 8,0 + 14,7.** Les composantes sont perpendiculaires : on prend la racine de la somme des carrés.
:::

::: verifie À toi
Un tir horizontal donne une droite z = f(x²) de pente 0,30 m⁻¹. Que vaut v₀ ?

---

La pente est g/(2 v₀²), donc v₀ = √(9,8/0,60) = 4,0 m/s.
:::

::: retenir
Graphe → composantes initiales ou pente → v₀.
:::

## 🪐 Les trois lois de Kepler

En 1609, Kepler publie ce qu'il a tiré des positions de Mars : la trajectoire n'est pas un cercle parfait.
Comment les planètes se déplacent-elles autour du Soleil ?

::: propriete
**Lois de Kepler** (référentiel héliocentrique) — 1. Chaque planète décrit une **ellipse** dont le centre du Soleil occupe un **foyer**. 2. Le segment Soleil-planète balaie des **aires égales en des durées égales**. 3. T²/a³ est le même pour toutes les planètes, a étant le **demi-grand axe** (le rayon, si l'orbite est un cercle).
:::

::: figure Les deux secteurs colorés ont la même aire et sont parcourus en la même durée : l'arc BC est plus long que l'arc DE
<svg viewBox="0 0 340 240"><title>Ellipse dont le Soleil S occupe un foyer : deux secteurs d'aires égales, l'un étroit et long loin du Soleil, l'autre large et court près de lui</title><ellipse cx="180" cy="120" rx="120" ry="96" fill="none" stroke="#94a3b8" stroke-width="1.6"/><polygon points="108,120 76.3,71.8 74.4,74.4 72.6,77.1 70.9,80 69.3,82.9 67.8,85.9 66.4,89 65.1,92.2 64,95.5 63,98.8 62.1,102.3 61.3,105.7 60.8,109.3 60.3,112.8 60.1,116.4 60,120 60.1,123.6 60.3,127.2 60.8,130.7 61.3,134.3 62.1,137.7 63,141.2 64,144.5 65.1,147.8 66.4,151 67.8,154.1 69.3,157.1 70.9,160 72.6,162.9 74.4,165.6 76.3,168.2" fill="#fde68a" stroke="#0f172a" stroke-width="1"/><polygon points="108,120 298.8,133.5 299,132.6 299.1,131.7 299.2,130.8 299.4,129.9 299.5,129 299.6,128.1 299.7,127.2 299.7,126.3 299.8,125.4 299.9,124.5 299.9,123.6 300,122.7 300,121.8 300,120.9 300,120 300,119.1 300,118.2 300,117.3 299.9,116.4 299.9,115.5 299.8,114.6 299.7,113.7 299.7,112.8 299.6,111.9 299.5,111 299.4,110.1 299.2,109.2 299.1,108.3 299,107.4 298.8,106.5" fill="#bfdbfe" stroke="#0f172a" stroke-width="1"/><circle cx="108" cy="120" r="7" fill="#f59e0b" stroke="#0f172a" stroke-width="1"/><text x="122" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><circle cx="76.3" cy="71.8" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="64.3" y="75.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="76.3" cy="168.2" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="64.3" y="174.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="298.8" cy="133.5" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="310.8" y="139.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="298.8" cy="106.5" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="310.8" y="108.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

L'arc BC, près du Soleil, est parcouru en autant de temps que l'arc DE, plus court : la planète va donc plus vite près du Soleil.

::: exemple Retrouver l'année de Mars

1. La Terre : r = 1,50·10¹¹ m et T = 1,00 an ; Mars : r = 2,28·10¹¹ m.
2. Les deux tournent autour du Soleil, donc T²/r³ est le même : T_M = (r_M/r_T)^(3/2) × 1,00 an.
3. 2,28/1,50 = 1,52 et 1,52^(3/2) = 1,87 : Mars met 1,87 an, contre 1,88 an mesuré.

:::

::: piege
**Erreur : placer le Soleil au centre de l'ellipse, ou donner à la planète une vitesse de valeur constante.** Le Soleil est à un foyer, et la vitesse varie avec la distance.
:::

::: propriete
**Un astre central, une constante** — Les lois valent aussi pour les satellites d'une planète : T²/a³ = K. K dépend de l'astre central et non de l'objet en orbite. Cas limite : sur un cercle, les aires égales imposent une vitesse de valeur constante.
:::

::: verifie À toi : deux constantes
Pour les planètes, K = 3,0·10⁻¹⁹ s²·m⁻³ ; pour Io, satellite de Jupiter, T = 1,53·10⁵ s et r = 4,22·10⁸ m. Calcule K pour Jupiter et compare.

---

K = (1,53·10⁵)²/(4,22·10⁸)³ = 3,1·10⁻¹⁶ s²·m⁻³, environ mille fois plus grand : l'astre central n'est pas le même.
:::

::: retenir
Ellipse, aires égales, T²/a³ = constante propre à l'astre central.
:::

## 🛰️ Le satellite en orbite circulaire

Un vaisseau tourne autour de la Lune à 100 km du sol, moteurs éteints.
Pourquoi garde-t-il la même vitesse en valeur, alors qu'il est attiré ?

::: propriete
**Accélération d'un satellite** — Soumis à la seule attraction d'un astre sphérique de masse M, à la distance r = R + h de son centre O, il a a⃗ = 𝒢⃗ : elle est **centripète** et de valeur G M/r². La masse du satellite a disparu.
:::

::: figure Le vecteur N⃗ pointe vers O, comme la force ; le vecteur T⃗ suit le mouvement
<svg viewBox="0 0 300 240"><title>Satellite S sur une orbite circulaire de centre O, avec le vecteur tangent T dans le sens du mouvement et le vecteur normal N dirigé vers O</title><circle cx="150" cy="135" r="85" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="150" cy="135" r="28" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="150" cy="135" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="138" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="150" y1="135" x2="150" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="150" cy="50" r="6" fill="#e5e7eb" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="50" x2="88" y2="50" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="80,50 88,46.4 88,53.6" fill="#1d4ed8"/><text x="74" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="150" y1="50" x2="150" y2="84" stroke="#c2410c" stroke-width="2.4"/><polygon points="150,92 146.4,84 153.6,84" fill="#c2410c"/><text x="166" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="164" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><polygon points="65,142 61,131 69,131" fill="#0f172a"/></svg>
:::

Selon les conditions de lancement, l'orbite est elliptique ou circulaire ; on se limite ici au cercle. Dans le repère de Frenet (S, T⃗, N⃗) de la figure, a⃗ = (dv/dt) T⃗ + (v²/r) N⃗. Comme a⃗ = (G M/r²) N⃗, on identifie : dv/dt = 0 sur T⃗ et v²/r = G M/r² sur N⃗.

::: exemple Le vaisseau lunaire (M = 7,35·10²² kg ; R = 1,74·10⁶ m ; G = 6,67·10⁻¹¹ SI)

1. Référentiel lié au centre de la Lune et à des étoiles fixes : la Terre et le Soleil sont négligés. Pour un satellite de la Terre, ce référentiel s'appelle **géocentrique**.
2. r = R + h = 1,84·10⁶ m, car la distance se compte depuis le centre.
3. a = G M/r² = 1,45 m/s², dirigée vers O.
4. dv/dt = 0 : la valeur de v est constante, le mouvement est **circulaire uniforme**.

:::

::: piege
**Erreur : « l'attraction est compensée, donc le satellite ne tombe pas ».** Il n'y a qu'une force, et a⃗ n'est pas nulle : elle change la direction de v⃗ sans changer sa valeur. Autre erreur fréquente : prendre r = h au lieu de R + h.
:::

::: verifie À toi : à une altitude égale au rayon
Exprime la valeur de l'accélération d'un satellite à h = R avec g₀, champ au sol.

---

r = 2R et a = G M/(2R)² ; comme g₀ = G M/R², a = g₀/4, soit 2,45 m/s² pour la Terre.
:::

::: retenir
Sur une orbite circulaire, l'attraction est toute sur N⃗ : dv/dt = 0, donc la valeur de la vitesse est constante.
:::

## ⏱️ Vitesse, période et troisième loi retrouvée

L'ingénieur connaît le rayon de l'orbite et doit prévoir le retour du satellite au même point.
Combien de temps dure un tour ?

::: propriete
**Vitesse et période** — De v²/r = G M/r² et T = 2πr/v :

$$ v = √(G M / r)    T = 2π √(r³ / (G M)) $$
$$ T² / r³ = 4π² / (G M) $$

On retrouve la troisième loi : la constante ne dépend que de l'astre central. Au sol g₀ = G M/R², donc G M = g₀ R².
:::

::: exemple Un tour autour de la Lune, puis la masse de Mars

1. v = √(6,67·10⁻¹¹ × 7,35·10²² / 1,84·10⁶) = 1,63·10³ m/s.
2. T = 2π × 1,84·10⁶ / 1,63·10³ = 7,1·10³ s, soit environ 1 h 58 min.
3. En sens inverse, Phobos tourne autour de Mars avec r = 9,38·10⁶ m et T = 2,754·10⁴ s.
4. M = 4π² r³/(G T²) = 6,4·10²³ kg : une orbite « pèse » l'astre central.

:::

::: piege
**Erreur : croire qu'un satellite plus haut va plus vite, ou qu'un satellite plus lourd tourne autrement.** v = √(G M/r) diminue quand r augmente et ne contient pas la masse du satellite.
:::

::: propriete
**Comparer sans calculer G M** — Autour du même astre : v₂/v₁ = √(r₁/r₂) et T₂/T₁ = (r₂/r₁)^(3/2). Cas limite : deux satellites sur la même orbite ont même v et même T, donc restent immobiles l'un par rapport à l'autre.
:::

::: verifie À toi
Le rayon d'une orbite est multiplié par 9. Par combien la période est-elle multipliée ?

---

T₂/T₁ = 9^(3/2) = 27 : un tour dure vingt-sept fois plus longtemps.
:::

::: retenir
v = √(G M/r), T = 2πr/v, T²/r³ = 4π²/(G M).
:::

## 📡 Le satellite géostationnaire

Une antenne parabolique de télévision reste pointée vers le même point du ciel, jour et nuit.
Comment un satellite peut-il sembler immobile ?

::: definition
**Satellite géostationnaire** — Satellite immobile pour un observateur lié à la Terre : orbite circulaire **dans le plan de l'équateur**, parcourue **dans le sens de rotation** de la Terre, avec une **période égale à celle de la rotation**, 86 164 s (23 h 56 min).
:::

::: figure Vu de dessus le pôle nord N, le satellite S et le point A de l'équateur tournent ensemble
<svg viewBox="0 0 320 250"><title>Vue depuis le dessus du pôle nord N : la Terre tourne dans le sens direct, le satellite S reste à la verticale du point A de l'équateur</title><circle cx="160" cy="125" r="100" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="160" cy="125" r="30" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="160" cy="125" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="160" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="160" y1="125" x2="260" y2="125" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="190" cy="125" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="260" cy="125" r="6" fill="#e5e7eb" stroke="#0f172a" stroke-width="1"/><text x="196" y="143" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="274" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="260" y1="125" x2="260" y2="88" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="260,80 263.6,88 256.4,88" fill="#1d4ed8"/><text x="274" y="93" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M133 157.2 A42 42 0 0 1 120.5 110.6" fill="none"/><polyline points="145,83.7 138,86.9 131.7,91.3 126.3,96.7 121.9,103 118.7,110 116.7,117.4 116,125 116.7,132.6 118.7,140 121.9,147 126.3,153.3" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><line x1="126.3" y1="153.3" x2="127.6" y2="154.8" stroke="#0f172a" stroke-width="1.6"/><polygon points="132.7,160.9 124.8,157.1 130.3,152.5" fill="#0f172a"/></svg>
:::

Sur la figure, le segment NS passe toujours par A : A et S ont la même vitesse angulaire. Ces satellites relaient les télécommunications et surveillent la météo.

::: exemple L'altitude imposée

1. La période fixe le rayon : r³ = g₀ R² T²/(4π²).
2. Avec g₀ = 9,8 m/s², R = 6,4·10⁶ m et T = 86 164 s : r = 4,23·10⁷ m.
3. h = r − R = 3,59·10⁷ m, proche de la valeur officielle 35 786 km.

:::

::: piege
**Erreur : croire qu'il suffit d'avoir la bonne période.** Une orbite inclinée sur l'équateur donne un satellite qui oscille vers le nord puis vers le sud dans le ciel.
:::

::: propriete
**Astre quelconque** — Un satellite « stationnaire » autour d'une planète tourne dans son plan équatorial, dans son sens de rotation, avec sa période de rotation. Cas limite : si la période orbitale est différente, l'objet se déplace dans le ciel de la planète.
:::

::: verifie À toi
Un satellite circulaire équatorial a une période de 12 h. Est-il géostationnaire ?

---

Non : la Terre met environ 24 h à tourner. Il fait deux tours pendant que la Terre en fait un.
:::

::: retenir
Géostationnaire : équateur, même sens, T = 86 164 s, h ≈ 35 786 km.
:::

> 🏆 Du ballon au satellite, la même loi a tout prévu. Prochaine étape : les particules chargées dans un champ électrique.
