# 🛰️ Cinématique d'un solide en translation — du repérage au mouvement sinusoïdal

> 💡 «Décrire un mouvement, c'est répondre à trois questions : où, à quelle vitesse, et comment cette vitesse change.»

La cinématique étudie les mouvements sans s'occuper des causes qui les produisent ni de la masse des corps : elle décrit, elle n'explique pas encore. Huit notions construisent cette description : le référentiel et la translation, le repérage d'un point, le vecteur vitesse, le vecteur accélération, le mouvement rectiligne uniforme, le mouvement rectiligne uniformément varié, puis le mouvement rectiligne sinusoïdal en deux temps. Tu auras besoin des vecteurs, des dérivées et des fonctions sinus et cosinus.

## 🎡 Référentiel et solide en translation

Dans une grande roue, la nacelle reste horizontale pendant que son point d'attache décrit un cercle. Un passager assis dedans ne la voit pas bouger, alors qu'un promeneur au sol la voit monter et descendre.
Comment dire ce qui bouge, et la nacelle tourne-t-elle sur elle-même ?

::: definition
**Référentiel** — Un référentiel associe un **objet de référence**, un **repère d'espace** lié à cet objet (une origine O et trois axes, le plus souvent orthonormés) et un **repère de temps** (une origine des temps et une horloge, l'unité étant la seconde). Un instant est repéré par sa **date** t, un nombre algébrique : la date d'un instant antérieur à l'origine des temps est négative.
:::

::: definition
**Solide en translation** — Un solide est en translation lorsque tout segment joignant deux de ses points garde la même direction au cours du mouvement. La translation est **rectiligne** si les points décrivent des droites, **curviligne** s'ils décrivent des courbes. Tous les points ont alors le même mouvement : on étudie celui du **centre d'inertie** G.
:::

::: figure La nacelle en quatre positions : le segment AB reste parallèle à lui-même, et le milieu de AB décrit le cercle en tirets
<svg viewBox="0 0 340 204"><title>Grande roue : quatre positions d'une nacelle, dont le segment AB reste horizontal</title><circle cx="170" cy="100" r="62" fill="none" stroke="#94a3b8" stroke-width="1.6"/><circle cx="170.0" cy="100.0" r="4" fill="#0f172a"/><line x1="170.0" y1="100.0" x2="170.0" y2="38.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="38.0" x2="155.0" y2="54.0" stroke="#0f172a" stroke-width="1.2"/><line x1="170.0" y1="38.0" x2="185.0" y2="54.0" stroke="#0f172a" stroke-width="1.2"/><line x1="155.0" y1="54.0" x2="185.0" y2="54.0" stroke="#c2410c" stroke-width="3"/><circle cx="155.0" cy="54.0" r="3" fill="#c2410c"/><circle cx="185.0" cy="54.0" r="3" fill="#c2410c"/><text x="143.0" y="58.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="197.0" y="58.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="170.0" y1="100.0" x2="232.0" y2="100.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="232.0" y1="100.0" x2="217.0" y2="116.0" stroke="#0f172a" stroke-width="1.2"/><line x1="232.0" y1="100.0" x2="247.0" y2="116.0" stroke="#0f172a" stroke-width="1.2"/><line x1="217.0" y1="116.0" x2="247.0" y2="116.0" stroke="#c2410c" stroke-width="3"/><circle cx="217.0" cy="116.0" r="3" fill="#c2410c"/><circle cx="247.0" cy="116.0" r="3" fill="#c2410c"/><line x1="170.0" y1="100.0" x2="108.0" y2="100.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="108.0" y1="100.0" x2="93.0" y2="116.0" stroke="#0f172a" stroke-width="1.2"/><line x1="108.0" y1="100.0" x2="123.0" y2="116.0" stroke="#0f172a" stroke-width="1.2"/><line x1="93.0" y1="116.0" x2="123.0" y2="116.0" stroke="#c2410c" stroke-width="3"/><circle cx="93.0" cy="116.0" r="3" fill="#c2410c"/><circle cx="123.0" cy="116.0" r="3" fill="#c2410c"/><line x1="170.0" y1="100.0" x2="170.0" y2="162.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="162.0" x2="155.0" y2="178.0" stroke="#0f172a" stroke-width="1.2"/><line x1="170.0" y1="162.0" x2="185.0" y2="178.0" stroke="#0f172a" stroke-width="1.2"/><line x1="155.0" y1="178.0" x2="185.0" y2="178.0" stroke="#c2410c" stroke-width="3"/><circle cx="155.0" cy="178.0" r="3" fill="#c2410c"/><circle cx="185.0" cy="178.0" r="3" fill="#c2410c"/><circle cx="170" cy="116" r="62" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 4"/></svg>
:::

Sur la figure, le segment [AB] garde la même direction aux quatre positions : la nacelle est en translation, et cette translation est circulaire, donc curviligne.

::: exemple Décrire la nacelle dans deux référentiels

1. Dans un référentiel lié à la nacelle, l'objet de référence est la nacelle elle-même : le passager assis garde des coordonnées constantes, il est au repos.
2. Dans le référentiel terrestre, l'objet de référence est la Terre : les coordonnées du passager changent avec la date, il est en mouvement.
3. Pour savoir si la nacelle tourne, on suit des segments qui lui sont liés : [AB] garde la même direction, le montant de la cabine reste vertical. La nacelle ne tourne donc pas sur elle-même.
4. Conclusion : la nacelle est en translation circulaire ; étudier un seul de ses points suffit à connaître le mouvement de tous les autres.

:::

::: piege
**Erreur : croire qu'un solide en translation se déplace forcément en ligne droite.** L'erreur tente parce que les premiers exemples vus sont un ascenseur ou un wagon sur une voie droite. Mais la translation concerne l'orientation du solide, pas la forme de la trajectoire : la nacelle décrit un cercle tout en restant en translation.
:::

Le choix du référentiel dépend du mouvement étudié. Les trois référentiels usuels sont les suivants.

| Référentiel                    | Origine du repère                                    | Axes                                    | Mouvements étudiés             |
| ------------------------------ | ---------------------------------------------------- | --------------------------------------- | ------------------------------ |
| héliocentrique (de Copernic)   | centre d'inertie du système solaire, proche du Soleil | dirigés vers des étoiles lointaines     | planètes                       |
| géocentrique                   | centre de la Terre                                   | dirigés vers des étoiles lointaines     | Lune, satellites artificiels   |
| terrestre (de laboratoire)     | un point de la surface ou d'un corps à son contact   | liés au sol ou à la table du laboratoire | mouvements près du sol         |

Dans le tableau, seule la dernière ligne a des axes qui suivent la Terre dans sa rotation : c'est le référentiel commode au laboratoire.

::: propriete
**Relativité du mouvement** — Repos, mouvement, trajectoire et vitesse dépendent du référentiel : on le nomme avant toute description. Cas limite : un même passager est au repos par rapport à la nacelle et en mouvement par rapport au sol, sans contradiction.
:::

::: verifie À toi : un tiroir et une porte
On ouvre un tiroir de bureau, puis une porte. Lequel des deux solides est en translation par rapport à la pièce ? Justifie.

---

Le tiroir coulisse : chaque segment qui lui est lié garde sa direction, il est en translation rectiligne. La porte pivote autour de ses gonds : un segment tracé sur elle, de la poignée aux gonds, change de direction, donc elle n'est pas en translation.
:::

::: retenir
Un mouvement se décrit dans un référentiel ; un solide est en translation si ses segments gardent leur direction, et l'étude de G suffit alors.
:::

## 📍 Repérer le mobile : position, équations horaires, trajectoire

Une goutte s'échappe de la buse d'une fontaine. Dans le plan du jet, ses coordonnées à la date t sont x = 3t et y = 4t − 5t² (en m, t en s, valeurs d'illustration).
Où est-elle à la date t = 0,2 s, et quelle courbe dessine le jet ?

::: definition
**Vecteur position** — La position M du mobile est repérée par ses coordonnées cartésiennes dans le repère (O, i⃗, j⃗, k⃗), rassemblées dans le **vecteur position** :

$$ OM⃗ = x i⃗ + y j⃗ + z k⃗ $$

Les fonctions x(t), y(t), z(t) sont les **équations horaires** du mouvement. La **trajectoire** est l'ensemble des positions occupées successivement ; éliminer t entre les équations horaires donne son équation cartésienne.
:::

Sur une trajectoire curviligne orientée, on peut aussi choisir un point A comme origine et repérer M par son **abscisse curviligne** s = AM, valeur algébrique de l'arc qui va de A à M.

::: figure La trajectoire de la goutte, le vecteur position à la date 0,2 s et le sommet du jet (même échelle sur les deux axes)
<svg viewBox="0 0 340 152"><title>Jet d'eau : trajectoire parabolique d'une goutte et vecteur position OM à la date 0,2 s</title><line x1="30.0" y1="130.0" x2="310.0" y2="130.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="318.0,130.0 310.0,133.4 310.0,126.6" fill="#0f172a"/><line x1="50.0" y1="142.0" x2="50.0" y2="32.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="50.0,24.0 53.4,32.0 46.6,32.0" fill="#0f172a"/><text x="318" y="120" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="70.0" y="24.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y (m)</text><text x="41.0" y="145.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="50.0,130.0 54.0,124.8 58.0,119.7 62.0,114.8 66.0,110.1 70.0,105.6 74.0,101.2 78.0,97.0 82.0,93.0 86.0,89.2 90.0,85.6 94.0,82.1 98.0,78.8 102.0,75.7 106.0,72.8 110.0,70.0 114.0,67.4 118.0,65.0 122.0,62.8 126.0,60.8 130.0,58.9 134.0,57.2 138.0,55.7 142.0,54.4 146.0,53.2 150.0,52.2 154.0,51.4 158.0,50.8 162.0,50.4 166.0,50.1 170.0,50.0 174.0,50.1 178.0,50.4 182.0,50.8 186.0,51.4 190.0,52.2 194.0,53.2 198.0,54.4 202.0,55.7 206.0,57.2 210.0,58.9 214.0,60.8 218.0,62.8 222.0,65.0 226.0,67.4 230.0,70.0 234.0,72.8 238.0,75.7 242.0,78.8 246.0,82.1 250.0,85.6 254.0,89.2 258.0,93.0 262.0,97.0 266.0,101.2 270.0,105.6 274.0,110.1 278.0,114.8 282.0,119.7 286.0,124.8 290.0,130.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="110.0" y1="130.0" x2="110.0" y2="70.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="50.0" y1="70.0" x2="110.0" y2="70.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="50.0" y1="130.0" x2="104.3" y2="75.7" stroke="#c2410c" stroke-width="2.4"/><polygon points="110.0,70.0 106.7,78.1 101.9,73.3" fill="#c2410c"/><circle cx="110.0" cy="70.0" r="4.6" fill="#c2410c"/><text x="104.0" y="61.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="110.0" y="145.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><text x="44.0" y="74.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><text x="290.0" y="145.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,4</text><circle cx="170.0" cy="50.0" r="3.6" fill="#0f172a"/><line x1="50.0" y1="50.0" x2="170.0" y2="50.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="44.0" y="54.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8</text><text x="170.0" y="41.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sommet</text><text x="96.0" y="112.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OM</text></svg>
:::

Sur la figure, OM⃗ part de l'origine et aboutit au point M d'abscisse 0,6 m et d'ordonnée 0,6 m ; la courbe est la trajectoire.

::: exemple Suivre la goutte

1. À t = 0,2 s, on remplace t dans chaque équation horaire : x = 3 × 0,2 = 0,6 m et y = 4 × 0,2 − 5 × 0,04 = 0,6 m, donc OM⃗ = 0,6 i⃗ + 0,6 j⃗.
2. Pour la trajectoire, on cherche une relation sans la date : on tire t = x/3 de la première équation.
3. On reporte dans la seconde : y = (4/3) x − (5/9) x². C'est l'équation d'une parabole.
4. La goutte revient à la hauteur de la buse quand y = 0 avec x non nul : x = (4/3) / (5/9) = 2,4 m.
5. Vérification : à x = 2,4 correspond t = 0,8 s, et y(0,8) = 3,2 − 3,2 = 0.

:::

::: piege
**Erreur : prendre l'équation de la trajectoire pour une équation horaire.** L'erreur tente parce que y = (4/3) x − (5/9) x² « donne y » tout comme y(t). Mais elle ne contient pas la date : elle dit par où passe la goutte, pas quand. Pour situer la goutte à une date, il faut x(t) et y(t).
:::

::: propriete
**Équations horaires et trajectoire** — Les premières donnent la position à chaque date, la seconde seulement la forme du chemin, qui peut être parcouru plus ou moins vite. Cas limite : pour un mouvement rectiligne, on prend l'axe (O, i⃗) porté par la trajectoire et OM⃗ = x i⃗ suffit.
:::

::: verifie À toi : un autre point mobile
Un point a pour équations horaires x = t + 2 et y = 2t² (en m, t en s). Donne son vecteur position à t = 1 s, puis l'équation de sa trajectoire.

---

À t = 1 s, x = 3 m et y = 2 m, donc OM⃗ = 3 i⃗ + 2 j⃗. On tire t = x − 2 de la première équation et on reporte : y = 2 (x − 2)². Pour x = 3, on retrouve y = 2.
:::

::: retenir
OM⃗ = x i⃗ + y j⃗ + z k⃗ ; les équations horaires donnent la position à chaque date, l'équation de la trajectoire ne contient pas la date.
:::

## ➡️ Le vecteur vitesse instantanée

Entre les dates 0,2 s et 0,5 s, la goutte passe de M à M' : on peut calculer une vitesse moyenne, mais la goutte ne suit pas la corde MM'.
Quelle est sa vitesse à la date 0,2 s exactement ?

::: definition
**Vecteur vitesse** — La vitesse moyenne entre t et t + Δt est v⃗m = MM'⃗ / Δt. Lorsque Δt tend vers 0, elle devient le **vecteur vitesse instantanée**, dérivée du vecteur position :

$$ v⃗ = dOM⃗/dt = (dx/dt) i⃗ + (dy/dt) j⃗ + (dz/dt) k⃗ $$

Sa valeur est ‖v⃗‖ = √(v_x² + v_y² + v_z²), en m/s.
:::

::: figure La corde MM' correspond à une longue durée, la corde MM'' à une durée plus courte ; le vecteur v⃗ est tangent en M
<svg viewBox="0 0 340 190"><title>Les cordes MM' et MM'' et le vecteur vitesse v tangent à la trajectoire en M</title><polyline points="44.0,184.6 49.0,178.7 54.0,172.9 59.0,167.2 64.0,161.7 69.0,156.3 74.0,151.1 79.0,146.0 84.0,141.0 89.0,136.2 94.0,131.5 99.0,127.0 104.0,122.6 109.0,118.3 114.0,114.2 119.0,110.2 124.0,106.4 129.0,102.7 134.0,99.1 139.0,95.7 144.0,92.4 149.0,89.2 154.0,86.2 159.0,83.3 164.0,80.6 169.0,78.0 174.0,75.5 179.0,73.2 184.0,71.0 189.0,69.0 194.0,67.1 199.0,65.3 204.0,63.7 209.0,62.2 214.0,60.9 219.0,59.7 224.0,58.6 229.0,57.7 234.0,56.9 239.0,56.2 244.0,55.7 249.0,55.3 254.0,55.1 259.0,55.0 264.0,55.0 269.0,55.2 274.0,55.5 279.0,56.0 284.0,56.6 289.0,57.3 294.0,58.2 299.0,59.2 304.0,60.4 309.0,61.7 314.0,63.1 319.0,64.7 324.0,66.4 329.0,68.2 334.0,70.2 339.0,72.3 344.0,74.6" fill="none" stroke="#0f172a" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round"/><line x1="140.0" y1="95.0" x2="312.1" y2="66.3" stroke="#94a3b8" stroke-width="2.0"/><polygon points="320.0,65.0 312.7,69.7 311.5,63.0" fill="#94a3b8"/><line x1="140.0" y1="95.0" x2="192.8" y2="68.6" stroke="#1d4ed8" stroke-width="2.0"/><polygon points="200.0,65.0 194.4,71.6 191.3,65.5" fill="#1d4ed8"/><line x1="140.0" y1="95.0" x2="227.7" y2="36.5" stroke="#c2410c" stroke-width="2.8"/><polygon points="236.0,31.0 230.0,40.0 225.3,33.1" fill="#c2410c"/><circle cx="140.0" cy="95.0" r="4.4" fill="#0f172a"/><circle cx="320.0" cy="65.0" r="4.4" fill="#94a3b8"/><circle cx="200.0" cy="65.0" r="4.4" fill="#1d4ed8"/><text x="132.0" y="89.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="322.0" y="55.0" text-anchor="middle" font-size="12" font-weight="600" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M'</text><text x="204.0" y="83.0" text-anchor="middle" font-size="12" font-weight="600" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M''</text><text x="246.0" y="29.0" text-anchor="middle" font-size="13" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Sur la figure, la corde pivote autour de M quand Δt diminue et se rapproche de la tangente, qui porte v⃗ ; son sens est celui du mouvement.

::: exemple La vitesse de la goutte à la date 0,2 s

1. Entre 0,2 s et 0,3 s, la goutte va de (0,6 ; 0,6) à (0,9 ; 0,75) : v⃗m a pour coordonnées 3 et 1,5 m/s.
2. Entre 0,2 s et 0,21 s, les coordonnées de v⃗m valent 3 et 1,95 m/s : la seconde se rapproche de 2.
3. La limite exacte s'obtient en dérivant : v_x = 3 et v_y = 4 − 10t, soit v_y = 2 m/s à t = 0,2 s. Donc v⃗ = 3 i⃗ + 2 j⃗.
4. Valeur : ‖v⃗‖ = √(3² + 2²) = √13 = 3,61 m/s.
5. Angle α avec i⃗ : tan α = v_y / v_x = 2/3, donc α = 33,7°.

:::

::: piege
**Erreur : additionner les coordonnées pour obtenir la valeur de la vitesse.** L'erreur tente parce que 3 + 2 = 5 se calcule de tête. Mais les coordonnées sont les côtés d'un triangle rectangle dont ‖v⃗‖ est l'hypoténuse : la valeur est 3,61 m/s, inférieure à la somme.
:::

Au laboratoire, on mesure cette vitesse sur un solide en translation qui porte un carton de largeur e. Un **capteur mesureur de temps** relève la durée Δt pendant laquelle le carton masque le faisceau : la valeur de la vitesse est v = e / Δt, à condition que Δt soit faible devant la durée du trajet. Un **capteur mesureur de vitesse**, à deux faisceaux écartés d'une distance connue, effectue lui-même cette division.

::: propriete
**Direction et sens** — v⃗ est tangent à la trajectoire et orienté dans le sens du mouvement. Cas limite : à un rebroussement sur une droite, v⃗ est nul à l'instant où le mobile change de sens.
:::

::: verifie À toi : un carton devant le capteur
Un chariot porte un carton de largeur 4,0 cm ; le capteur mesure une durée d'occultation de 50 ms. Quelle est sa vitesse ?

---

On convertit en unités SI, puis on divise la largeur par la durée : v = 0,040 / 0,050 = 0,80 m/s. Cette valeur décrit bien l'instant du passage parce que 50 ms est court devant la durée du trajet.
:::

::: retenir
v⃗ = dOM⃗/dt, tangent à la trajectoire dans le sens du mouvement ; ‖v⃗‖ = √(v_x² + v_y² + v_z²).
:::

## 🔄 Le vecteur accélération et le repère de Frenet

La goutte a pour vitesse 3 i⃗ + 2 j⃗ à la date 0,2 s et 3 i⃗ + 1 j⃗ à la date 0,3 s.
Comment mesurer ce changement, qui touche à la fois la valeur et la direction de la vitesse ?

::: definition
**Vecteur accélération** — C'est la dérivée du vecteur vitesse par rapport au temps :

$$ a⃗ = dv⃗/dt = d²OM⃗/dt² $$

Ses coordonnées sont a_x = dv_x/dt = d²x/dt² et de même pour a_y et a_z ; sa valeur est √(a_x² + a_y² + a_z²), en m/s².
:::

::: definition
**Repère de Frenet** — Pour une trajectoire plane, il a son origine au point mobile M, un vecteur unitaire T⃗ tangent (dans le sens positif choisi sur la trajectoire) et un vecteur unitaire N⃗ perpendiculaire, dirigé vers l'intérieur de la concavité. On admet que :

$$ a⃗ = a_T T⃗ + a_N N⃗ avec a_T = dv/dt et a_N = v²/r $$

v est la valeur de la vitesse quand T⃗ est orienté dans le sens du mouvement, r le rayon de courbure en M.
:::

L'**accélération tangentielle** a_T traduit la variation de la valeur de la vitesse ; l'**accélération normale** a_N traduit le changement de direction.

::: figure Au point M de la goutte, l'accélération a⃗ est verticale vers le bas ; elle est la somme de a⃗_T, portée par la tangente, et de a⃗_N, portée par la normale
<svg viewBox="0 0 340 204"><title>Au point M : repère de Frenet (T, N), accélération a verticale et ses composantes a_T et a_N</title><polyline points="60.0,168.0 64.2,162.5 68.4,157.1 72.6,151.8 76.8,146.6 81.0,141.6 85.2,136.8 89.4,132.0 93.6,127.4 97.8,122.9 102.0,118.5 106.2,114.3 110.4,110.2 114.6,106.2 118.8,102.4 123.0,98.7 127.2,95.1 131.4,91.7 135.6,88.4 139.8,85.2 144.0,82.1 148.2,79.2 152.4,76.4 156.6,73.8 160.8,71.2 165.0,68.8 169.2,66.6 173.4,64.4 177.6,62.4 181.8,60.5 186.0,58.8 190.2,57.2 194.4,55.7 198.6,54.3 202.8,53.1 207.0,52.0 211.2,51.1 215.4,50.2 219.6,49.5 223.8,49.0 228.0,48.5 232.2,48.2 236.4,48.0 240.6,48.0 244.8,48.1 249.0,48.3 253.2,48.6 257.4,49.1 261.6,49.7 265.8,50.5 270.0,51.3 274.2,52.3 278.4,53.5 282.6,54.7 286.8,56.1 291.0,57.6 295.2,59.3 299.4,61.1 303.6,63.0 307.8,65.0 312.0,67.2" fill="none" stroke="#0f172a" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round"/><line x1="99.2" y1="111.8" x2="150.0" y2="188.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="200.8" y1="154.2" x2="150.0" y2="188.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="150.0" y1="78.0" x2="105.9" y2="107.4" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="99.2,111.8 104.0,104.6 107.8,110.2" fill="#1d4ed8"/><line x1="150.0" y1="78.0" x2="196.3" y2="147.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="200.8,154.2 193.5,149.4 199.2,145.6" fill="#1d4ed8"/><line x1="150.0" y1="78.0" x2="150.0" y2="178.0" stroke="#c2410c" stroke-width="2.8"/><polygon points="150.0,188.0 145.8,178.0 154.2,178.0" fill="#c2410c"/><line x1="150.0" y1="78.0" x2="186.6" y2="53.6" stroke="#0f6e56" stroke-width="2.4"/><polygon points="193.3,49.2 188.5,56.4 184.7,50.8" fill="#0f6e56"/><line x1="150.0" y1="78.0" x2="174.4" y2="114.6" stroke="#0f6e56" stroke-width="2.4"/><polygon points="178.8,121.3 171.6,116.5 177.2,112.7" fill="#0f6e56"/><circle cx="150.0" cy="78.0" r="4.6" fill="#0f172a"/><text x="142.0" y="68.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="203.3" y="46.2" text-anchor="middle" font-size="13" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="190.8" y="125.3" text-anchor="middle" font-size="13" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="140.0" y="192.0" text-anchor="middle" font-size="13" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><text x="93.2" y="115.8" text-anchor="end" font-size="11" font-weight="600" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_T</text><text x="206.8" y="160.2" text-anchor="start" font-size="11" font-weight="600" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_N</text></svg>
:::

Sur la figure, a⃗_T est opposée à T⃗ : la goutte ralentit en montant ; a⃗_N est dans le sens de N⃗ : la trajectoire se courbe.

::: exemple Décomposer l'accélération de la goutte à la date 0,2 s

1. On dérive v_x = 3 et v_y = 4 − 10t : a_x = 0 et a_y = −10 m/s². Le vecteur a⃗ = −10 j⃗ est constant.
2. On projette a⃗ sur le vecteur vitesse : a_T = (a_x v_x + a_y v_y) / v = (0 − 20) / √13 = −5,55 m/s². Le signe négatif traduit une vitesse dont la valeur diminue.
3. Comme a² = a_T² + a_N², on a a_N = √(100 − 30,8) = 8,32 m/s².
4. De a_N = v²/r on tire r = v²/a_N = 13 / 8,32 = 1,56 m.
5. Vérification au sommet (t = 0,4 s) : v = 3 m/s, a⃗ est perpendiculaire à v⃗, donc a_N = 10 m/s² et r = 9/10 = 0,90 m, plus petit : la courbure y est la plus forte.

:::

::: piege
**Erreur : croire qu'une vitesse de valeur constante donne une accélération nulle.** L'erreur tente parce qu'on associe l'accélération à un compteur qui monte. Mais dans la grande roue de rayon 10 m, un point d'attache qui avance à 2 m/s constants change sans cesse de direction : a_T = 0, et a_N = 4/10 = 0,40 m/s².
:::

On peut aussi parcourir le chemin inverse : de a⃗ vers v⃗, puis vers OM⃗, en cherchant les fonctions qui ont la bonne dérivée et en fixant chaque constante par une **condition initiale**, c'est-à-dire une valeur connue à une date donnée, qui n'est pas forcément t = 0.

::: propriete
**Cas particuliers et primitives** — Trajectoire rectiligne : a_N = 0 et a⃗ est portée par la droite. Cercle parcouru à vitesse de valeur constante : a⃗ se réduit à a_N N⃗, dirigée vers le centre (accélération centripète). Exemple de remontée : a = 4 avec v = 3 à t = 1 s donne v = 4t − 1.
:::

::: verifie À toi : remonter à l'abscisse
Le même mobile (v = 4t − 1 en m/s) passe par l'abscisse 5 m à la date t = 1 s. Établis x(t).

---

Une fonction de dérivée 4t − 1 s'écrit 2t² − t + C. La condition x(1) = 5 donne 2 − 1 + C = 5, soit C = 4 : x = 2t² − t + 4 (en m). La constante n'est pas 5, car la condition est donnée à t = 1 s.
:::

::: retenir
a⃗ = dv⃗/dt ; dans le repère de Frenet, a_T = dv/dt et a_N = v²/r.
:::

## 🏊 Le mouvement rectiligne uniforme

Dans une piscine de 25 m, un nageur A part d'un bout à 1,5 m/s pendant qu'un nageur B part au même instant de l'autre bout à 1,0 m/s, vers A.
Où et quand se croisent-ils ?

::: definition
**Mouvement rectiligne uniforme** — La trajectoire est une droite et le vecteur vitesse garde même direction, même sens et même valeur : a⃗ = 0⃗. Sur l'axe (O, i⃗), v = v₀ est constante et

$$ x = v₀ t + x₀ $$

x₀ est l'**abscisse initiale**, à la date t = 0.
:::

::: figure Les abscisses des deux nageurs, comptées à partir du bout de départ de A : deux droites dont les pentes sont les vitesses algébriques
<svg viewBox="0 0 340 204"><title>Graphes des abscisses de deux nageurs en fonction du temps : deux droites qui se coupent à 10 s</title><line x1="52.0" y1="180.0" x2="314.0" y2="180.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="322.0,180.0 314.0,183.4 314.0,176.6" fill="#0f172a"/><line x1="52.0" y1="180.0" x2="52.0" y2="26.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="52.0,18.0 55.4,26.0 48.6,26.0" fill="#0f172a"/><text x="316.0" y="196.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="74.0" y="18.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><polyline points="52.0,180.0 304.0,62.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="52.0,40.0 304.0,118.4" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="232.0" cy="96.0" r="4.6" fill="#c2410c"/><line x1="232.0" y1="180.0" x2="232.0" y2="96.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52.0" y1="96.0" x2="232.0" y2="96.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="232.0" y="196.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="52.0" y="196.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="46.0" y="100.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="46.0" y="44.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><text x="296.0" y="54.4" text-anchor="middle" font-size="13" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="300.0" y="136.4" text-anchor="middle" font-size="13" font-weight="600" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, la droite de A monte (v₀ positive), celle de B descend (v₀ négative) ; leur intersection correspond au croisement.

::: exemple Le croisement des deux nageurs

1. On choisit O au bout de départ de A et i⃗ dirigé vers l'autre bout : A a x₀ = 0 et v₀ = +1,5 m/s ; B a x₀ = 25 m et v₀ = −1,0 m/s.
2. Équations horaires : x_A = 1,5 t et x_B = 25 − 1,0 t.
3. Ils se croisent quand leurs abscisses sont égales : 1,5 t = 25 − t, donc t = 10 s.
4. Abscisse : x = 1,5 × 10 = 15 m ; on vérifie avec B : 25 − 10 = 15 m.

:::

::: piege
**Erreur : oublier l'abscisse initiale.** L'erreur tente parce que « distance = vitesse × durée » suffit quand on part de O. Pour B, écrire x = −1,0 t le ferait partir de O au lieu de 25 m, et les deux droites ne se croiseraient qu'à la date 0.
:::

::: propriete
**Ce que dit le graphe x(t)** — La droite a pour pente v₀ et pour ordonnée à l'origine x₀. Sur une chronophotographie prise à intervalles égaux, les positions sont équidistantes. Cas limite : v₀ = 0, la droite est horizontale, le mobile est au repos.
:::

::: verifie À toi : un robot d'entrepôt
Un robot roule en ligne droite à vitesse constante. Il est à l'abscisse 8,0 m à la date 2 s et à l'abscisse 2,0 m à la date 6 s. Établis x(t).

---

La vitesse vaut (2,0 − 8,0) / (6 − 2) = −1,5 m/s. La condition x(2) = 8,0 donne 8,0 = −3,0 + x₀, soit x₀ = 11 m : x = −1,5 t + 11.
:::

::: retenir
Uniforme : a⃗ = 0⃗ et x = v₀t + x₀.
:::

## 📉 Le mouvement rectiligne uniformément varié

On lâche une bille sans vitesse initiale et on enregistre ses positions toutes les 0,10 s (chronophotographie). Les écarts entre positions voisines grandissent.
La variation de vitesse suit-elle une loi simple ?

::: definition
**Mouvement rectiligne uniformément varié** — La trajectoire est une droite et l'accélération a est constante et non nulle. On remonte alors à la vitesse puis à l'abscisse :

$$ v = a t + v₀ $$

$$ x = ½ a t² + v₀ t + x₀ $$

v₀ et x₀ sont les valeurs à la date t = 0.
:::

Le mouvement est **uniformément accéléré** tant que a⃗·v⃗ est positif (la valeur de la vitesse augmente) et **uniformément retardé** tant que a⃗·v⃗ est négatif (elle diminue). Au départ du repos, v est nulle à cet instant seulement, puis le mouvement est accéléré.

::: figure Positions à intervalles de temps égaux : (a) sans accélération, (b) a⃗ dans le sens de v⃗, (c) a⃗ de sens opposé à v⃗
<svg viewBox="0 0 340 200"><title>Trois chronophotographies : positions à intervalles de temps égaux, uniforme, accéléré, retardé</title><line x1="20.0" y1="38.0" x2="322.0" y2="38.0" stroke="#94a3b8" stroke-width="1.2"/><circle cx="30.0" cy="38.0" r="4.4" fill="#0f6e56"/><circle cx="88.0" cy="38.0" r="4.4" fill="#0f6e56"/><circle cx="146.0" cy="38.0" r="4.4" fill="#0f6e56"/><circle cx="204.0" cy="38.0" r="4.4" fill="#0f6e56"/><circle cx="262.0" cy="38.0" r="4.4" fill="#0f6e56"/><circle cx="320.0" cy="38.0" r="4.4" fill="#0f6e56"/><text x="22.0" y="16.0" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) uniforme</text><line x1="20.0" y1="100.0" x2="322.0" y2="100.0" stroke="#94a3b8" stroke-width="1.2"/><circle cx="30.0" cy="100.0" r="4.4" fill="#1d4ed8"/><circle cx="41.6" cy="100.0" r="4.4" fill="#1d4ed8"/><circle cx="76.4" cy="100.0" r="4.4" fill="#1d4ed8"/><circle cx="134.4" cy="100.0" r="4.4" fill="#1d4ed8"/><circle cx="215.6" cy="100.0" r="4.4" fill="#1d4ed8"/><circle cx="320.0" cy="100.0" r="4.4" fill="#1d4ed8"/><text x="22.0" y="78.0" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) accéléré</text><line x1="20.0" y1="162.0" x2="322.0" y2="162.0" stroke="#94a3b8" stroke-width="1.2"/><circle cx="30.0" cy="162.0" r="4.4" fill="#c2410c"/><circle cx="134.4" cy="162.0" r="4.4" fill="#c2410c"/><circle cx="215.6" cy="162.0" r="4.4" fill="#c2410c"/><circle cx="273.6" cy="162.0" r="4.4" fill="#c2410c"/><circle cx="308.4" cy="162.0" r="4.4" fill="#c2410c"/><circle cx="320.0" cy="162.0" r="4.4" fill="#c2410c"/><text x="22.0" y="140.0" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(c) retardé</text><line x1="146.0" y1="28.0" x2="176.0" y2="28.0" stroke="#0f172a" stroke-width="2"/><polygon points="184.0,28.0 176.0,31.4 176.0,24.6" fill="#0f172a"/><text x="193.0" y="30.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="134.4" y1="90.0" x2="164.4" y2="90.0" stroke="#0f172a" stroke-width="2"/><polygon points="172.4,90.0 164.4,93.4 164.4,86.6" fill="#0f172a"/><text x="181.4" y="92.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="134.4" y1="113.0" x2="154.4" y2="113.0" stroke="#c2410c" stroke-width="2"/><polygon points="162.4,113.0 154.4,116.4 154.4,109.6" fill="#c2410c"/><text x="171.4" y="118.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="215.6" y1="152.0" x2="245.6" y2="152.0" stroke="#0f172a" stroke-width="2"/><polygon points="253.6,152.0 245.6,155.4 245.6,148.6" fill="#0f172a"/><text x="262.6" y="154.0" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="215.6" y1="175.0" x2="195.6" y2="175.0" stroke="#c2410c" stroke-width="2"/><polygon points="187.6,175.0 195.6,171.6 195.6,178.4" fill="#c2410c"/><text x="178.6" y="180.0" text-anchor="middle" font-size="12" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="70.0" y1="190.0" x2="152.0" y2="190.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="160.0,190.0 152.0,193.4 152.0,186.6" fill="#0f172a"/><text x="230.0" y="194.0" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens du mouvement</text></svg>
:::

Sur la figure, les écarts sont constants en (a), croissants en (b) et décroissants en (c).

::: exemple Exploiter l'enregistrement de la chute

Axe vertical orienté vers le bas, origine à la première position. Relevé (valeurs d'illustration) :

| t (s)  | 0 | 0,10  | 0,20  | 0,30  | 0,40  | 0,50  |
| ------ | - | ----- | ----- | ----- | ----- | ----- |
| x (m)  | 0 | 0,049 | 0,196 | 0,441 | 0,784 | 1,225 |

1. Pour un départ du repos en O, on attend x = ½ a t² : x doit être proportionnelle à t².
2. On calcule x/t² : 0,049/0,01 = 4,9 ; 0,441/0,09 = 4,9 ; 1,225/0,25 = 4,9 m/s².
3. Le graphe x = f(t²) est donc une droite passant par l'origine, de pente a/2.
4. a = 2 × 4,9 = 9,8 m/s² : le mouvement est rectiligne uniformément accéléré.

:::

::: piege
**Erreur : déduire qu'un mouvement est retardé du seul signe de a.** L'erreur tente parce qu'on associe « négatif » à « freiner ». Un mobile qui recule (v = −2 m/s) avec a = −3 m/s² accélère : a⃗ et v⃗ ont le même sens. Il faut comparer les deux signes.
:::

::: propriete
**Relation indépendante de la date** — Entre deux positions, v₂² − v₁² = 2a (x₂ − x₁). On la démontre en développant (a t₂ + v₀)² − (a t₁ + v₀)² et en reconnaissant 2a (x₂ − x₁). Le graphe de v² en fonction de x est donc une droite de pente 2a. Cas limite : si le mobile rebrousse chemin, la distance parcourue se calcule en coupant le trajet à la date où v = 0.
:::

Quand un mouvement se compose de plusieurs phases, on lit le **diagramme des vitesses** v(t) : la pente de chaque segment est l'accélération de la phase, et la distance d'une phase se calcule avec ses équations horaires.

::: figure Diagramme des vitesses d'un tramway entre deux stations (valeurs d'illustration) : démarrage, palier, freinage
<svg viewBox="0 0 340 184"><title>Diagramme des vitesses d'un tramway entre deux stations</title><line x1="46.0" y1="160.0" x2="314.0" y2="160.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="322.0,160.0 314.0,163.4 314.0,156.6" fill="#0f172a"/><line x1="46.0" y1="160.0" x2="46.0" y2="30.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="46.0,22.0 49.4,30.0 42.6,30.0" fill="#0f172a"/><text x="322" y="148" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="72.0" y="18.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><polyline points="46.0,160.0 102.0,52.0 270.0,52.0 303.6,160.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="46.0" y1="52.0" x2="102.0" y2="52.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="102.0" y1="160.0" x2="102.0" y2="52.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="270.0" y1="160.0" x2="270.0" y2="52.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="40.0" y="56.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="46.0" y="176.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="102.0" y="176.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="270.0" y="176.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="303.6" y="176.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">46</text></svg>
:::

Sur la figure, la pente est positive de 0 à 10 s, nulle de 10 à 40 s et négative de 40 à 46 s.

::: verifie À toi : le tramway
Sur le diagramme, calcule l'accélération du freinage et la distance parcourue pendant cette phase.

---

La vitesse passe de 12 m/s à 0 en 6 s : a = −12/6 = −2,0 m/s². La relation des carrés donne 0 − 144 = 2 × (−2,0) × d, donc d = 36 m. Le mouvement est retardé, a⃗ étant opposée à v⃗.
:::

::: retenir
a constante : v = at + v₀, x = ½at² + v₀t + x₀, v₂² − v₁² = 2a(x₂ − x₁) ; a⃗·v⃗ positif accéléré, négatif retardé.
:::

## 🪡 Le mouvement rectiligne sinusoïdal : élongation, période, phase

L'aiguille d'une machine à coudre monte et descend entre deux positions distantes de 30 mm, 20 fois par seconde ; on modélise son mouvement par un mouvement sinusoïdal.
Comment écrire sa position à chaque instant ?

::: definition
**Mouvement rectiligne sinusoïdal** — La trajectoire est un segment [AB] de milieu O, avec A à l'abscisse −X_m et B à l'abscisse +X_m, et l'abscisse (élongation) est une fonction sinusoïdale du temps :

$$ x(t) = X_m sin(ωt + φ_x) avec ω = 2π/T $$

X_m est l'**amplitude**, T la **période** (durée d'une oscillation), N = 1/T la **fréquence** en Hz, ω la **pulsation** en rad/s, ωt + φ_x la **phase** et φ_x la **phase initiale**, en rad.
:::

::: figure Abscisse de l'aiguille, comptée depuis le milieu de sa course, sur deux périodes (échelle en mm)
<svg viewBox="0 0 340 184"><title>Graphe sinusoïdal de l'abscisse de l'aiguille : amplitude 15 mm, période 0,05 s</title><line x1="46.0" y1="100.0" x2="314.0" y2="100.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="322.0,100.0 314.0,103.4 314.0,96.6" fill="#0f172a"/><line x1="46.0" y1="178.0" x2="46.0" y2="26.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="46.0,18.0 49.4,26.0 42.6,26.0" fill="#0f172a"/><text x="322" y="116" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="72.0" y="14.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (mm)</text><polyline points="46.0,100.0 47.6,95.1 49.2,90.3 50.9,85.5 52.5,80.8 54.1,76.3 55.8,71.9 57.4,67.6 59.0,63.6 60.6,59.7 62.2,56.2 63.9,52.9 65.5,49.8 67.1,47.1 68.8,44.8 70.4,42.7 72.0,41.0 73.6,39.7 75.2,38.8 76.9,38.2 78.5,38.0 80.1,38.2 81.8,38.8 83.4,39.7 85.0,41.0 86.6,42.7 88.2,44.8 89.9,47.1 91.5,49.8 93.1,52.9 94.8,56.2 96.4,59.7 98.0,63.6 99.6,67.6 101.2,71.9 102.9,76.3 104.5,80.8 106.1,85.5 107.8,90.3 109.4,95.1 111.0,100.0 112.6,104.9 114.2,109.7 115.9,114.5 117.5,119.2 119.1,123.7 120.8,128.1 122.4,132.4 124.0,136.4 125.6,140.3 127.2,143.8 128.9,147.1 130.5,150.2 132.1,152.9 133.8,155.2 135.4,157.3 137.0,159.0 138.6,160.3 140.2,161.2 141.9,161.8 143.5,162.0 145.1,161.8 146.8,161.2 148.4,160.3 150.0,159.0 151.6,157.3 153.2,155.2 154.9,152.9 156.5,150.2 158.1,147.1 159.8,143.8 161.4,140.3 163.0,136.4 164.6,132.4 166.2,128.1 167.9,123.7 169.5,119.2 171.1,114.5 172.8,109.7 174.4,104.9 176.0,100.0 177.6,95.1 179.2,90.3 180.9,85.5 182.5,80.8 184.1,76.3 185.8,71.9 187.4,67.6 189.0,63.6 190.6,59.7 192.2,56.2 193.9,52.9 195.5,49.8 197.1,47.1 198.8,44.8 200.4,42.7 202.0,41.0 203.6,39.7 205.3,38.8 206.9,38.2 208.5,38.0 210.1,38.2 211.8,38.8 213.4,39.7 215.0,41.0 216.6,42.7 218.2,44.8 219.9,47.1 221.5,49.8 223.1,52.9 224.8,56.2 226.4,59.7 228.0,63.6 229.6,67.6 231.3,71.9 232.9,76.3 234.5,80.8 236.1,85.5 237.8,90.3 239.4,95.1 241.0,100.0 242.6,104.9 244.3,109.7 245.9,114.5 247.5,119.2 249.1,123.7 250.8,128.1 252.4,132.4 254.0,136.4 255.6,140.3 257.2,143.8 258.9,147.1 260.5,150.2 262.1,152.9 263.8,155.2 265.4,157.3 267.0,159.0 268.6,160.3 270.2,161.2 271.9,161.8 273.5,162.0 275.1,161.8 276.8,161.2 278.4,160.3 280.0,159.0 281.6,157.3 283.2,155.2 284.9,152.9 286.5,150.2 288.1,147.1 289.8,143.8 291.4,140.3 293.0,136.4 294.6,132.4 296.2,128.1 297.9,123.7 299.5,119.2 301.1,114.5 302.8,109.7 304.4,104.9 306.0,100.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="46.0" y1="38.0" x2="208.5" y2="38.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="46.0" y1="162.0" x2="143.5" y2="162.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="40.0" y="42.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+15</text><text x="40.0" y="166.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−15</text><line x1="78.5" y1="29.3" x2="200.5" y2="29.3" stroke="#c2410c" stroke-width="1.6"/><polygon points="208.5,29.3 200.5,32.7 200.5,25.9" fill="#c2410c"/><line x1="208.5" y1="29.3" x2="86.5" y2="29.3" stroke="#c2410c" stroke-width="1.6"/><polygon points="78.5,29.3 86.5,25.9 86.5,32.7" fill="#c2410c"/><text x="143.5" y="24.3" text-anchor="middle" font-size="13" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="160" y="92" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,05</text><text x="296" y="92" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,1</text></svg>
:::

Sur le graphe, la courbe reste entre −15 mm et +15 mm et se reproduit à l'identique après une durée T.

::: exemple L'équation horaire de l'aiguille

Origine des temps à un passage par O dans le sens de i⃗.

1. L'amplitude est la moitié de la course AB : X_m = 30/2 = 15 mm.
2. 20 oscillations par seconde donnent N = 20 Hz, donc T = 1/20 = 0,050 s.
3. La pulsation est ω = 2πN = 40π = 126 rad/s.
4. À t = 0, x = 0 donne sin φ_x = 0, et v positive donne φ_x = 0 : x = 15 sin(40π t), x en mm.
5. Vérification : à t = T/4 = 0,0125 s, la phase vaut π/2 et x = 15 mm, l'aiguille est en B.

:::

::: piege
**Erreur : lire le coefficient de t comme une fréquence.** L'erreur tente parce que 126 est écrit juste devant t. C'est la pulsation en rad/s ; la fréquence est ω/2π = 20 Hz.
:::

La phase est en radians : avant de calculer un sinus ou un cosinus, on règle la calculatrice en mode radian.

L'expérience classique est celle d'un solide suspendu à un ressort : écarté de sa position d'équilibre puis lâché, il porte un stylet qui trace une sinusoïde sur un papier défilant à vitesse constante.

::: propriete
**Trouver la phase initiale** — sin φ_x = x(0)/X_m a en général deux solutions sur un tour ; le signe de v(0), qui est celui de cos φ_x, tranche. Cas limite : lâché sans vitesse en x = +X_m, le mobile a φ_x = π/2, et en x = −X_m, φ_x = −π/2.
:::

::: verifie À toi : un lâcher sans vitesse
Un solide suspendu est lâché sans vitesse à la date 0 en x = −3,0 cm et effectue une oscillation en 0,50 s. Écris x(t).

---

L'amplitude est 3,0 cm et ω = 2π/0,50 = 4π rad/s. Au lâcher v(0) = 0 et x(0) = −X_m, donc sin φ_x = −1 et φ_x = −π/2 : x = 3,0 sin(4πt − π/2), en cm.
:::

::: retenir
x = X_m sin(ωt + φ_x), ω = 2π/T = 2πN ; X_m est la moitié de la longueur du segment.
:::

## 📈 Vitesse et accélération du mouvement sinusoïdal

Un mobile oscille sur un segment de 8,0 cm avec une période de 0,50 s ; à la date 0, il est à −2,0 cm et avance dans le sens de i⃗.
À quelle vitesse passe-t-il par O, et quand ?

::: definition
**Vitesse et accélération** — En dérivant x = X_m sin(ωt + φ_x) :

$$ v = ω X_m cos(ωt + φ_x) = V_m sin(ωt + φ_x + π/2) $$

$$ a = −ω² X_m sin(ωt + φ_x) = −ω² x $$

L'amplitude de la vitesse est V_m = ωX_m et celle de l'accélération A_m = ω²X_m. La relation a = −ω² x s'écrit aussi d²x/dt² + ω² x = 0.
:::

::: figure Abscisse et vitesse du mobile ; à la date t₁, l'abscisse est maximale et la vitesse est nulle
<svg viewBox="0 0 340 212"><title>Abscisse x et vitesse v du mobile en fonction du temps : v est nulle quand x est extrême</title><line x1="46.0" y1="54.0" x2="320.0" y2="54.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="328.0,54.0 320.0,57.4 320.0,50.6" fill="#0f172a"/><line x1="46.0" y1="96.0" x2="46.0" y2="16.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="46.0,8.0 49.4,16.0 42.6,16.0" fill="#0f172a"/><text x="54.0" y="8.0" text-anchor="start" font-size="11" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><polyline points="46.0,71.0 47.9,69.5 49.8,68.0 51.8,66.4 53.7,64.8 55.6,63.1 57.5,61.5 59.4,59.8 61.4,58.1 63.3,56.4 65.2,54.7 67.1,53.0 69.0,51.3 71.0,49.6 72.9,47.9 74.8,46.2 76.7,44.6 78.6,43.0 80.6,41.4 82.5,39.8 84.4,38.2 86.3,36.8 88.2,35.3 90.2,33.9 92.1,32.5 94.0,31.2 95.9,30.0 97.8,28.8 99.8,27.7 101.7,26.7 103.6,25.7 105.5,24.8 107.4,23.9 109.4,23.2 111.3,22.5 113.2,21.9 115.1,21.4 117.0,20.9 119.0,20.6 120.9,20.3 122.8,20.1 124.7,20.0 126.6,20.0 128.6,20.1 130.5,20.2 132.4,20.5 134.3,20.8 136.2,21.2 138.2,21.7 140.1,22.3 142.0,22.9 143.9,23.7 145.8,24.5 147.8,25.4 149.7,26.3 151.6,27.4 153.5,28.4 155.4,29.6 157.4,30.8 159.3,32.1 161.2,33.4 163.1,34.8 165.0,36.3 167.0,37.7 168.9,39.3 170.8,40.8 172.7,42.4 174.6,44.0 176.6,45.7 178.5,47.3 180.4,49.0 182.3,50.7 184.2,52.4 186.2,54.1 188.1,55.9 190.0,57.6 191.9,59.2 193.8,60.9 195.8,62.6 197.7,64.2 199.6,65.9 201.5,67.4 203.4,69.0 205.4,70.5 207.3,72.0 209.2,73.4 211.1,74.8 213.0,76.1 215.0,77.4 216.9,78.6 218.8,79.7 220.7,80.8 222.6,81.8 224.6,82.8 226.5,83.7 228.4,84.5 230.3,85.2 232.2,85.8 234.2,86.4 236.1,86.9 238.0,87.3 239.9,87.6 241.8,87.8 243.8,87.9 245.7,88.0 247.6,88.0 249.5,87.9 251.4,87.7 253.4,87.4 255.3,87.0 257.2,86.5 259.1,86.0 261.0,85.4 263.0,84.7 264.9,83.9 266.8,83.1 268.7,82.2 270.6,81.2 272.6,80.1 274.5,79.0 276.4,77.8 278.3,76.5 280.2,75.2 282.2,73.9 284.1,72.5 286.0,71.0 287.9,69.5 289.8,68.0 291.8,66.4 293.7,64.8 295.6,63.1 297.5,61.5 299.4,59.8 301.4,58.1 303.3,56.4 305.2,54.7 307.1,53.0 309.0,51.3 311.0,49.6 312.9,47.9 314.8,46.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="322.0" y="68.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><line x1="46.0" y1="156.0" x2="320.0" y2="156.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="328.0,156.0 320.0,159.4 320.0,152.6" fill="#0f172a"/><line x1="46.0" y1="198.0" x2="46.0" y2="118.0" stroke="#0f172a" stroke-width="2.0"/><polygon points="46.0,110.0 49.4,118.0 42.6,118.0" fill="#0f172a"/><text x="54.0" y="110.0" text-anchor="start" font-size="11" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><polyline points="46.0,126.6 47.9,125.7 49.8,125.0 51.8,124.3 53.7,123.8 55.6,123.3 57.5,122.8 59.4,122.5 61.4,122.3 63.3,122.1 65.2,122.0 67.1,122.0 69.0,122.1 71.0,122.3 72.9,122.6 74.8,122.9 76.7,123.3 78.6,123.8 80.6,124.4 82.5,125.1 84.4,125.9 86.3,126.7 88.2,127.6 90.2,128.6 92.1,129.6 94.0,130.7 95.9,131.9 97.8,133.1 99.8,134.4 101.7,135.8 103.6,137.2 105.5,138.6 107.4,140.1 109.4,141.7 111.3,143.2 113.2,144.8 115.1,146.4 117.0,148.1 119.0,149.8 120.9,151.5 122.8,153.2 124.7,154.9 126.6,156.6 128.6,158.3 130.5,160.0 132.4,161.7 134.3,163.3 136.2,165.0 138.2,166.6 140.1,168.3 142.0,169.8 143.9,171.4 145.8,172.9 147.8,174.3 149.7,175.8 151.6,177.1 153.5,178.4 155.4,179.7 157.4,180.9 159.3,182.0 161.2,183.1 163.1,184.1 165.0,185.0 167.0,185.9 168.9,186.6 170.8,187.3 172.7,188.0 174.6,188.5 176.6,189.0 178.5,189.3 180.4,189.6 182.3,189.8 184.2,190.0 186.2,190.0 188.1,189.9 190.0,189.8 191.9,189.6 193.8,189.3 195.8,188.9 197.7,188.4 199.6,187.9 201.5,187.2 203.4,186.5 205.4,185.7 207.3,184.9 209.2,183.9 211.1,182.9 213.0,181.8 215.0,180.7 216.9,179.5 218.8,178.2 220.7,176.9 222.6,175.5 224.6,174.1 226.5,172.6 228.4,171.1 230.3,169.6 232.2,168.0 234.2,166.4 236.1,164.7 238.0,163.1 239.9,161.4 241.8,159.7 243.8,158.0 245.7,156.3 247.6,154.6 249.5,152.9 251.4,151.2 253.4,149.5 255.3,147.8 257.2,146.2 259.1,144.5 261.0,143.0 263.0,141.4 264.9,139.9 266.8,138.4 268.7,136.9 270.6,135.6 272.6,134.2 274.5,132.9 276.4,131.7 278.3,130.5 280.2,129.4 282.2,128.4 284.1,127.4 286.0,126.6 287.9,125.7 289.8,125.0 291.8,124.3 293.7,123.8 295.6,123.3 297.5,122.8 299.4,122.5 301.4,122.3 303.3,122.1 305.2,122.0 307.1,122.0 309.0,122.1 311.0,122.3 312.9,122.6 314.8,122.9" fill="none" stroke="#c2410c" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="322.0" y="170.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><line x1="126.0" y1="20.0" x2="126.0" y2="156.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="126.0" y="206.0" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t₁</text><text x="40.0" y="24.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+4</text><text x="40.0" y="92.0" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><text x="40.0" y="126.0" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+0,50</text><text x="40.0" y="194.0" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−0,50</text></svg>
:::

Sur la figure, la courbe de v atteint ses sommets un quart de période avant celle de x : v est en avance de π/2 sur x, et a, opposée à x, est en opposition de phase avec x.

::: exemple Du segment à la date de passage par O

1. X_m = 8,0/2 = 4,0 cm et ω = 2π/0,50 = 4π rad/s.
2. À t = 0, sin φ_x = −2,0/4,0 = −0,5 et v positive impose cos φ_x positif : φ_x = −π/6. Donc x = 4,0 sin(4πt − π/6), en cm.
3. V_m = ωX_m = 4π × 0,040 = 0,50 m/s.
4. Le passage par O vérifie sin(4πt − π/6) = 0 ; la première date est donnée par 4πt = π/6, soit t = 1/24 s = 0,042 s.
5. En O, |v| = V_m = 0,50 m/s et a = 0 ; aux extrémités, v = 0 et |a| = ω² X_m = 6,3 m/s².

:::

::: piege
**Erreur : placer la vitesse maximale aux extrémités.** L'erreur tente parce que l'accélération y est maximale. Mais en A et B le mobile s'arrête pour repartir : v = 0. C'est en O qu'il passe le plus vite.
:::

::: propriete
**Entre x et v** — v²/ω² + x² = X_m² : plus le mobile est loin de O, plus il est lent. Le mouvement est accéléré quand le mobile se dirige vers O et retardé quand il s'en éloigne, car a⃗ est toujours dirigée vers O hors de ce point. Cas limite : en O, a = 0.
:::

::: verifie À toi : amplitudes
Un mobile a pour élongation x = 0,020 sin(10t) (SI). Calcule V_m, A_m et a quand x = +0,010 m.

---

On lit X_m = 0,020 m et ω = 10 rad/s : V_m = ωX_m = 0,20 m/s et A_m = ω²X_m = 2,0 m/s². Puis a = −ω²x = −100 × 0,010 = −1,0 m/s², dirigée vers O.
:::

::: retenir
V_m = ωX_m, a = −ω²x ; vitesse maximale en O, nulle en A et B.
:::

> 🏆 Tu sais maintenant choisir un référentiel, repérer un point, dériver et remonter entre position, vitesse et accélération, et reconnaître les mouvements uniforme, uniformément varié et sinusoïdal. Le chapitre suivant cherche leurs causes.
