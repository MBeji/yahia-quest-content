# 🚄 Cinématique d'un solide en translation — décrire le mouvement sans chercher ses causes

> 💡 «Avant de demander pourquoi un corps bouge, il faut savoir dire précisément comment il bouge : où il est, à quelle vitesse il va, comment cette vitesse change.»

La cinématique décrit les mouvements sans s'occuper de leurs causes, qui viendront au chapitre suivant. Huit notions te donnent les outils de cette description : le référentiel, le vecteur position et les équations horaires, le vecteur vitesse, le vecteur accélération, puis trois mouvements types, le mouvement rectiligne uniforme, le mouvement rectiligne uniformément varié et le mouvement rectiligne sinusoïdal (deux notions). Tu auras besoin des vecteurs, des dérivées et des fonctions sinus et cosinus.

## 🧭 Le référentiel et ses repères

Sur un char de carnaval qui avance à vitesse constante, un clown fait osciller un yo-yo muni d'une petite lampe, de haut en bas, à un rythme régulier.
Pour le clown, la lampe monte et descend sur une droite verticale. Pour un spectateur sur le trottoir, la lampe suit-elle la même trajectoire ?

::: definition
**Référentiel** — Un référentiel est formé de trois éléments : un **objet de référence** (le char, la Terre, le Soleil…), un **repère d'espace** R(O, i⃗, j⃗, k⃗) lié à cet objet (une origine O et trois axes, le plus souvent orthonormés) et un **repère de temps** (une origine des temps t = 0 et une horloge). L'unité de temps est la seconde (s).

Un instant est repéré par sa **date** t, un nombre algébrique : une date antérieure à l'origine des temps est négative. Le repos ou le mouvement d'un corps n'a de sens que dans un référentiel donné : un voyageur endormi dans un train qui roule est au repos dans le référentiel du train et en mouvement dans le référentiel terrestre.
:::

::: figure (a) Dans le référentiel du char, la lampe oscille sur un segment vertical ; (b) dans le référentiel terrestre, la même lampe décrit une courbe ondulée pendant que le char avance
<svg viewBox="0 0 340 198"><title>La lampe du yo-yo : segment vertical dans le référentiel du char, courbe ondulée dans le référentiel terrestre</title><text x="75" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a)</text><line x1="75" y1="45" x2="75" y2="150" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="75" y1="98" x2="75" y2="57" stroke="#0f6e56" stroke-width="1.8"/><polygon points="75,50 77.9,57 72.1,57" fill="#0f6e56"/><line x1="75" y1="98" x2="75" y2="139" stroke="#0f6e56" stroke-width="1.8"/><polygon points="75,146 72.1,139 77.9,139" fill="#0f6e56"/><circle cx="75" cy="50" r="4.2" fill="#0f6e56"/><circle cx="75" cy="74" r="4.2" fill="#0f6e56"/><circle cx="75" cy="98" r="4.2" fill="#0f6e56"/><circle cx="75" cy="122" r="4.2" fill="#0f6e56"/><circle cx="75" cy="146" r="4.2" fill="#0f6e56"/><text x="75" y="172" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">segment vertical</text><text x="250" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b)</text><polyline points="170,98 171,94.2 172,90.5 173,86.8 174,83.2 175,79.6 176,76.2 177,72.9 178,69.8 179,66.8 180,64.1 181,61.5 182,59.2 183,57.1 184,55.2 185,53.7 186,52.3 187,51.3 188,50.6 189,50.1 190,50 191,50.1 192,50.6 193,51.3 194,52.3 195,53.7 196,55.2 197,57.1 198,59.2 199,61.5 200,64.1 201,66.8 202,69.8 203,72.9 204,76.2 205,79.6 206,83.2 207,86.8 208,90.5 209,94.2 210,98 211,101.8 212,105.5 213,109.2 214,112.8 215,116.4 216,119.8 217,123.1 218,126.2 219,129.2 220,131.9 221,134.5 222,136.8 223,138.9 224,140.8 225,142.3 226,143.7 227,144.7 228,145.4 229,145.9 230,146 231,145.9 232,145.4 233,144.7 234,143.7 235,142.3 236,140.8 237,138.9 238,136.8 239,134.5 240,131.9 241,129.2 242,126.2 243,123.1 244,119.8 245,116.4 246,112.8 247,109.2 248,105.5 249,101.8 250,98 251,94.2 252,90.5 253,86.8 254,83.2 255,79.6 256,76.2 257,72.9 258,69.8 259,66.8 260,64.1 261,61.5 262,59.2 263,57.1 264,55.2 265,53.7 266,52.3 267,51.3 268,50.6 269,50.1 270,50 271,50.1 272,50.6 273,51.3 274,52.3 275,53.7 276,55.2 277,57.1 278,59.2 279,61.5 280,64.1 281,66.8 282,69.8 283,72.9 284,76.2 285,79.6 286,83.2 287,86.8 288,90.5 289,94.2 290,98 291,101.8 292,105.5 293,109.2 294,112.8 295,116.4 296,119.8 297,123.1 298,126.2 299,129.2 300,131.9 301,134.5 302,136.8 303,138.9 304,140.8 305,142.3 306,143.7 307,144.7 308,145.4 309,145.9 310,146 311,145.9 312,145.4 313,144.7 314,143.7 315,142.3 316,140.8 317,138.9 318,136.8 319,134.5 320,131.9 321,129.2 322,126.2 323,123.1 324,119.8 325,116.4 326,112.8 327,109.2 328,105.5 329,101.8 330,98" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="98" r="3.8" fill="#0f6e56"/><circle cx="190" cy="50" r="3.8" fill="#0f6e56"/><circle cx="210" cy="98" r="3.8" fill="#0f6e56"/><circle cx="230" cy="146" r="3.8" fill="#0f6e56"/><circle cx="250" cy="98" r="3.8" fill="#0f6e56"/><circle cx="270" cy="50" r="3.8" fill="#0f6e56"/><circle cx="290" cy="98" r="3.8" fill="#0f6e56"/><circle cx="310" cy="146" r="3.8" fill="#0f6e56"/><circle cx="330" cy="98" r="3.8" fill="#0f6e56"/><line x1="165" y1="160" x2="335" y2="160" stroke="#94a3b8" stroke-width="1.4"/><line x1="190" y1="172" x2="292" y2="172" stroke="#0f172a" stroke-width="1.8"/><polygon points="300,172 292,175.4 292,168.6" fill="#0f172a"/><text x="250" y="190" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens du char</text></svg>
:::

Sur la figure, (a) et (b) montrent le même mouvement de la même lampe : seul change le référentiel dans lequel on l'observe, donc la forme de la trajectoire.

::: exemple Décrire le mouvement de la lampe dans deux référentiels

Valeurs d'illustration : le char avance à 2 m/s en ligne droite ; le yo-yo effectue une oscillation par seconde.

1. Dans le référentiel du char, le repère est lié au plateau : le char y est immobile, donc la lampe se déplace seulement de haut en bas. Sa trajectoire est un segment vertical (figure (a)).
2. Dans le référentiel terrestre, le repère est lié au sol : à l'oscillation verticale s'ajoute l'avancée du char. Pendant une oscillation de 1 s, le char avance de 2 m/s × 1 s = 2 m.
3. La lampe monte et descend tout en avançant : sa trajectoire est une courbe ondulée, dont le motif se répète tous les 2 m (figure (b)).
4. Vérification : la hauteur de la lampe est mesurée perpendiculairement au déplacement du char, donc elle varie de la même façon dans les deux référentiels. Seule la direction de l'avancée distingue les deux trajectoires.

:::

::: piege
**Erreur : croire que le repos, le mouvement et la trajectoire d'un corps sont les mêmes dans tous les référentiels.** L'erreur tente parce que, dans la vie courante, on pense toujours au sol sans le dire. Mais la lampe suit un segment vertical pour le clown et une courbe ondulée pour le spectateur : il faut d'abord nommer le référentiel, puis décrire le mouvement.
:::

Les référentiels usuels se distinguent par leur objet de référence et par l'origine de leur repère. Dans les trois premiers, les axes sont dirigés vers des étoiles lointaines pratiquement fixes.

| Référentiel                    | Objet de référence               | Origine du repère                        | Mouvements étudiés                     |
| ------------------------------ | -------------------------------- | ---------------------------------------- | -------------------------------------- |
| de Copernic                    | le système solaire               | centre d'inertie du système solaire      | planètes, étoiles                      |
| héliocentrique                 | le Soleil                        | centre du Soleil                         | planètes                               |
| géocentrique (de Coriolis)     | la Terre                         | centre de la Terre                       | Lune, satellites artificiels           |
| terrestre (de laboratoire)     | la Terre ou un corps à son contact | un point de la surface de la Terre ou de ce corps | mouvements à la surface de la Terre |

Dans le tableau, la dernière colonne guide le choix : un mouvement qui se produit à la surface de la Terre, comme celui d'une bille sur une table de billard, s'étudie dans le référentiel terrestre, dont l'origine est un point de la table.

::: propriete
**Les grandeurs cinématiques dépendent du référentiel** — Trajectoire, coordonnées, vitesse et accélération se définissent toujours par rapport à un référentiel. Cas limite : un même corps peut être au repos dans un référentiel et en mouvement dans un autre sans contradiction, comme une lampe posée sur le plateau du char.
:::

::: verifie À toi : une bille de billard
Dans quel référentiel étudie-t-on naturellement le mouvement d'une bille poussée sur une table de billard ? Précise l'objet de référence et l'origine du repère.

---

La bille se déplace à la surface de la Terre : le référentiel adapté est le référentiel terrestre (ou de laboratoire). Son objet de référence est la Terre, ou la table qui est à son contact, et l'origine du repère est un point de la table. Un autre référentiel, comme le géocentrique, serait inutilement compliqué ici.
:::

::: retenir
Un mouvement se décrit toujours dans un référentiel (objet de référence, repère d'espace, repère de temps) ; trajectoire, vitesse et accélération en dépendent.
:::

## 📍 Le vecteur position et les équations horaires

Un point mobile se déplace dans un plan, rapporté à un repère orthonormé (O, i⃗, j⃗) gradué en mètres. À la date t = 1 s, il passe par le point M0 : deux nombres, 2 et 3, suffisent à le situer.
Où se trouvera-t-il à la date t = 2 s, et sur quelle courbe se déplace-t-il ?

::: definition
**Vecteur position et équations horaires** — La position M du mobile à la date t est repérée par ses **coordonnées cartésiennes** x, y (et z dans l'espace) dans le repère (O, i⃗, j⃗, k⃗). Le **vecteur position** est :

$$ OM⃗ = x i⃗ + y j⃗ + z k⃗ $$

Les fonctions x(t), y(t), z(t) sont les **équations horaires** (ou équations paramétriques) du mouvement. En éliminant t entre elles, on obtient l'**équation cartésienne de la trajectoire**, qui relie x et y sans la date.
:::

::: figure La trajectoire (arc de parabole) et le vecteur position OM⃗ qui relie l'origine O au point M0 de coordonnées 2 m et 3 m
<svg viewBox="0 0 340 180"><title>Trajectoire en arc de parabole, repère (O, i, j) et vecteur position OM du point M0 de coordonnées (2 ; 3)</title><line x1="28" y1="150" x2="310" y2="150" stroke="#0f172a" stroke-width="1.6"/><polygon points="318,150 310,153.4 310,146.6" fill="#0f172a"/><line x1="52" y1="160" x2="52" y2="48" stroke="#0f172a" stroke-width="1.6"/><polygon points="52,40 55.4,48 48.6,48" fill="#0f172a"/><polyline points="30,122.3 32.2,120.6 34.4,119 36.6,117.4 38.8,115.8 41,114.2 43.2,112.7 45.4,111.2 47.6,109.7 49.8,108.3 52,106.9 54.2,105.5 56.4,104.1 58.6,102.8 60.8,101.5 63,100.2 65.2,98.9 67.4,97.7 69.6,96.5 71.8,95.3 74,94.1 76.2,93 78.4,91.9 80.6,90.8 82.8,89.8 85,88.7 87.2,87.7 89.4,86.8 91.6,85.8 93.8,84.9 96,84 98.2,83.1 100.4,82.3 102.6,81.5 104.8,80.7 107,79.9 109.2,79.2 111.4,78.5 113.6,77.8 115.8,77.1 118,76.5 120.2,75.9 122.4,75.3 124.6,74.8 126.8,74.3 129,73.8 131.2,73.3 133.4,72.9 135.6,72.4 137.8,72 140,71.7 142.2,71.3 144.4,71 146.6,70.7 148.8,70.5 151,70.2 153.2,70 155.4,69.9 157.6,69.7 159.8,69.6 162,69.5 164.2,69.4 166.4,69.4 168.6,69.3 170.8,69.3 173,69.4 175.2,69.4 177.4,69.5 179.6,69.6 181.8,69.8 184,69.9 186.2,70.1 188.4,70.3 190.6,70.6 192.8,70.8 195,71.1 197.2,71.5 199.4,71.8 201.6,72.2 203.8,72.6 206,73 208.2,73.5 210.4,73.9 212.6,74.4 214.8,75 217,75.5 219.2,76.1 221.4,76.7 223.6,77.4 225.8,78 228,78.7 230.2,79.4 232.4,80.2 234.6,81 236.8,81.7 239,82.6 241.2,83.4 243.4,84.3 245.6,85.2 247.8,86.1 250,87.1 252.2,88.1 254.4,89.1 256.6,90.1 258.8,91.2 261,92.2 263.2,93.4 265.4,94.5 267.6,95.7 269.8,96.9 272,98.1 274.2,99.3 276.4,100.6 278.6,101.9 280.8,103.2 283,104.6 285.2,105.9 287.4,107.4 289.6,108.8 291.8,110.2 294,111.7" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="52" y1="150" x2="67" y2="150" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="74,150 67,152.9 67,147.1" fill="#1d4ed8"/><line x1="52" y1="150" x2="52" y2="135" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="52,128 54.9,135 49.1,135" fill="#1d4ed8"/><text x="63" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="43" y="143" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><line x1="96" y1="150" x2="96" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="84" x2="96" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="150" x2="87.2" y2="94.6" stroke="#c2410c" stroke-width="2.4"/><polygon points="92,87 90.4,96.6 84,92.6" fill="#c2410c"/><circle cx="96" cy="84" r="4.6" fill="#c2410c"/><text x="112" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M0</text><text x="86" y="166" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="40" y="88" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="43" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="74" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OM</text><text x="310" y="166" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="76" y="44" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y (m)</text></svg>
:::

Sur la figure, OM⃗ part de O et aboutit à M0 : sa composante suivant l'axe horizontal est 2 i⃗ et sa composante suivant l'axe vertical est 3 j⃗, soit OM⃗ = 2 i⃗ + 3 j⃗.

> 🗡️ Sur une trajectoire curviligne orientée, on peut aussi repérer M par l'abscisse curviligne s = AM, valeur algébrique de l'arc qui part d'un point origine A.

::: exemple Du mouvement à la trajectoire

Valeurs du manuel : équations horaires x = 5t − 3 et y = −1,5t² + 5t − 0,5 (x et y en m, t en s).

1. À t = 1 s, on remplace t dans chaque équation horaire : x = 5 × 1 − 3 = 2 m et y = −1,5 × 1² + 5 × 1 − 0,5 = 3 m. On retrouve M0, avec OM⃗ = 2 i⃗ + 3 j⃗.
2. À t = 2 s : x = 5 × 2 − 3 = 7 m et y = −1,5 × 4 + 10 − 0,5 = 3,5 m, donc OM⃗ = 7 i⃗ + 3,5 j⃗.
3. Pour la trajectoire, on isole t dans x(t) : t = (x + 3)/5, car on cherche une relation sans la date.
4. On reporte dans y(t) : y = −1,5·(x + 3)²/25 + (x + 3) − 0,5 = −0,06x² + 0,64x + 1,96. C'est l'équation d'un arc de parabole.
5. Vérification : pour x = 2, y = −0,06 × 4 + 0,64 × 2 + 1,96 = 3, et pour x = 7, y = 3,5 : M0 et la position à t = 2 s sont bien sur la courbe.

:::

::: piege
**Erreur : prendre l'équation de la trajectoire pour une équation horaire.** L'erreur tente parce que y = −0,06x² + 0,64x + 1,96 « donne y » comme le fait y(t). Mais elle ne contient pas la date : elle dit par où passe le mobile, pas quand. Pour savoir où il est à t = 2 s, il faut x(t) et y(t) : on trouve (7 ; 3,5).
:::

::: propriete
**Équations horaires et trajectoire** — Les équations horaires donnent la position à chaque date ; l'équation de la trajectoire n'en garde que la forme : le même arc peut être parcouru plus ou moins vite. Cas limite : si x(t) est constante (x = 4 par exemple), on ne peut pas isoler t ; la trajectoire est la droite verticale d'équation x = 4. Pour un mouvement rectiligne, un seul axe (O, i⃗) suffit : OM⃗ = x i⃗.
:::

::: verifie À toi : d'autres équations horaires
Un mobile a pour équations horaires x = 2t + 1 et y = t² (en m et en s). Donne son vecteur position à t = 3 s, puis l'équation cartésienne de sa trajectoire.

---

À t = 3 s, on remplace t : x = 2 × 3 + 1 = 7 m et y = 3² = 9 m, donc OM⃗ = 7 i⃗ + 9 j⃗. Pour la trajectoire, on isole t = (x − 1)/2 dans x(t) puis on le reporte dans y(t) : y = (x − 1)²/4. Vérification : pour x = 7, y = 36/4 = 9, comme à t = 3 s.
:::

::: retenir
La position est repérée par OM⃗ = x i⃗ + y j⃗ + z k⃗ ; x(t), y(t), z(t) sont les équations horaires ; éliminer t donne l'équation de la trajectoire, qui ne contient pas la date.
:::

## ➡️ Le vecteur vitesse instantanée

Entre t = 1 s et t = 2 s, le mobile précédent passe de M0(2 ; 3) à M(7 ; 3,5) : son déplacement est M0M⃗ = 5 i⃗ + 0,5 j⃗ en 1 s. Mais il ne suit pas la droite M0M, il suit la parabole.
Quelle est sa vitesse exactement à la date t = 1 s ?

::: definition
**Vecteur vitesse** — Le vecteur vitesse moyenne entre les dates t et t + Δt est v⃗m = MM'⃗ / Δt, où M' est la position à t + Δt. Quand Δt tend vers 0, il devient le **vecteur vitesse instantanée**, dérivée du vecteur position par rapport au temps :

$$ v⃗ = lim MM'⃗ / Δt = dOM⃗/dt = (dx/dt) i⃗ + (dy/dt) j⃗ + (dz/dt) k⃗ $$

Ses coordonnées sont v_x = dx/dt, v_y = dy/dt, v_z = dz/dt, et sa valeur est ‖v⃗‖ = √(v_x² + v_y² + v_z²), en m·s⁻¹.
:::

::: figure Quand Δt diminue, la corde MM'⃗ devient MM''⃗ puis se rapproche de la tangente en M, qui porte le vecteur vitesse instantanée v⃗ (schéma hors échelle)
<svg viewBox="0 0 340 190"><title>Les vecteurs vitesse moyenne MM' et MM'' se rapprochent du vecteur vitesse instantanée v tangent à la trajectoire en M quand Δt diminue</title><polyline points="50,178 54,172.1 58,166.5 62,161.1 66,155.9 70,151 74,146.3 78,141.9 82,137.7 86,133.7 90,130 94,126.5 98,123.3 102,120.3 106,117.5 110,115 114,112.7 118,110.7 122,108.9 126,107.3 130,106 134,104.9 138,104.1 142,103.5 146,103.1 150,103 154,103.1 158,103.5 162,104.1 166,104.9 170,106 174,107.3 178,108.9 182,110.7 186,112.7 190,115 194,117.5 198,120.3 202,123.3 206,126.5 210,130 214,133.7 218,137.7 222,141.9 226,146.3 230,151 234,155.9 238,161.1 242,166.5 246,172.1 250,178" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><line x1="90" y1="130" x2="209" y2="139.6" stroke="#94a3b8" stroke-width="2.0"/><polygon points="217,140.2 208.8,143 209.3,136.3" fill="#94a3b8"/><line x1="90" y1="130" x2="130" y2="108.1" stroke="#1d4ed8" stroke-width="2.0"/><polygon points="137,104.2 131.6,111 128.4,105.1" fill="#1d4ed8"/><line x1="90" y1="130" x2="145.7" y2="79.8" stroke="#c2410c" stroke-width="2.8"/><polygon points="153.2,73.1 148.6,82.9 142.9,76.7" fill="#c2410c"/><circle cx="90" cy="130" r="4.4" fill="#0f172a"/><text x="86" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><circle cx="220" cy="139.7" r="4.4" fill="#94a3b8"/><text x="232" y="155.7" text-anchor="middle" font-size="12" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M'</text><circle cx="140" cy="103.8" r="4.4" fill="#1d4ed8"/><text x="150" y="119.8" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M''</text><text x="167.2" y="67.1" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="224" y="173.7" text-anchor="middle" font-size="11" font-weight="600" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δt grand</text><text x="176" y="139.8" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δt plus petit</text></svg>
:::

Sur la figure, les deux cordes pivotent autour de M quand Δt diminue ; à la limite, la corde se confond avec la tangente à la trajectoire en M, qui porte v⃗.

::: exemple Vitesse du mobile à la date 1 s

Les équations horaires sont celles de la notion précédente.

1. Pour Δt = 1 s, on divise le déplacement par la durée : v⃗m = (5 ; 0,5) m/s.
2. Pour Δt = 0,1 s, la position à t = 1,1 s est x = 2,5 m et y = 3,185 m, donc v⃗m = (0,5 / 0,1 ; 0,185 / 0,1) = (5 ; 1,85) m/s.
3. Pour Δt = 0,01 s, on trouve v⃗m = (5 ; 1,985) m/s : la composante verticale se rapproche de 2.
4. La limite exacte s'obtient en dérivant les équations horaires : v_x = dx/dt = 5 m/s et v_y = dy/dt = −3t + 5, soit 2 m/s à t = 1 s. Donc v⃗ = 5 i⃗ + 2 j⃗.
5. La valeur est ‖v⃗‖ = √(5² + 2²) = √29 = 5,39 m/s. L'angle α de v⃗ avec i⃗ vérifie tan α = v_y / v_x = 2/5, soit α = 21,8°.
6. Vérification : la pente de la tangente à la parabole en x = 2 vaut dy/dx = −0,12 × 2 + 0,64 = 0,40 = 2/5 : v⃗ est bien tangent à la trajectoire.

:::

::: piege
**Erreur : additionner les composantes pour obtenir la valeur de la vitesse.** L'erreur tente parce qu'on additionne volontiers des distances : v_x + v_y = 5 + 2 = 7 m/s. Mais les composantes sont les côtés d'un triangle rectangle dont ‖v⃗‖ est l'hypoténuse : ‖v⃗‖ = √29 = 5,39 m/s, valeur plus petite que 7 m/s.
:::

::: propriete
**Direction, sens et solide en translation** — v⃗ est tangent à la trajectoire et orienté dans le sens du mouvement. Un solide en translation a le même mouvement en tous ses points : on étudie celui de son centre d'inertie G. En laboratoire, un carton de largeur e passe devant un capteur pendant Δt, et v ≈ e/Δt à condition que Δt soit faible devant la durée du trajet. Valeurs d'illustration : e = 4,0 cm et Δt = 20 ms donnent v = 0,040 / 0,020 = 2,0 m/s. Cas limite : si le mobile s'arrête, v⃗ = 0⃗.
:::

::: verifie À toi : valeur et direction
À une date donnée, un mobile a pour coordonnées v_x = 6 m/s et v_y = 8 m/s. Calcule ‖v⃗‖ et l'angle α que v⃗ fait avec i⃗.

---

La valeur est ‖v⃗‖ = √(6² + 8²) = √100 = 10 m/s : on utilise l'hypoténuse du triangle des composantes. L'angle vérifie tan α = v_y / v_x = 8/6 = 1,33, d'où α = 53,1°.
:::

::: retenir
v⃗ = dOM⃗/dt est tangent à la trajectoire, dans le sens du mouvement ; ‖v⃗‖ = √(v_x² + v_y² + v_z²).
:::

## 🔄 Le vecteur accélération instantanée

À t = 1 s, le mobile a pour vitesse v⃗ = 5 i⃗ + 2 j⃗, de valeur 5,39 m/s. À t = 1,1 s, v⃗ = 5 i⃗ + 1,7 j⃗, de valeur 5,28 m/s : la valeur de la vitesse a baissé d'environ 0,10 m/s en 0,1 s, alors que le vecteur vitesse a varié de −0,3 j⃗ en 0,1 s.
Laquelle de ces deux variations mesure l'accélération ?

::: definition
**Vecteur accélération** — Le vecteur accélération moyenne est a⃗m = Δv⃗ / Δt. Sa limite quand Δt tend vers 0 est le **vecteur accélération instantanée**, dérivée du vecteur vitesse :

$$ a⃗ = dv⃗/dt = d²OM⃗/dt² = (dv_x/dt) i⃗ + (dv_y/dt) j⃗ + (dv_z/dt) k⃗ $$

Ses coordonnées sont a_x = dv_x/dt = d²x/dt², a_y et a_z de même, et sa valeur est ‖a⃗‖ = √(a_x² + a_y² + a_z²), en m·s⁻². L'accélération mesure la variation du vecteur vitesse par unité de temps, pas seulement celle de sa valeur.
:::

::: definition
**Repère de Frenet** — Pour une trajectoire plane, le repère de Frenet (M, T⃗, N⃗) est lié au mobile : son origine est la position M, T⃗ est unitaire et tangent à la trajectoire (dans le sens positif choisi) et N⃗ est unitaire, perpendiculaire à T⃗ et dirigé vers l'intérieur de la concavité. Dans ce repère :

$$ a⃗ = a_T T⃗ + a_N N⃗ avec a_T = dv/dt et a_N = v² / r $$

a_T traduit la variation de la valeur de la vitesse, a_N le changement de direction de v⃗ ; r est le rayon de courbure en M.
:::

::: figure En M0 : le repère de Frenet (T⃗, N⃗) et le vecteur accélération a⃗, vertical et dirigé vers le bas, décomposé en a⃗_T et a⃗_N
<svg viewBox="0 0 340 200"><title>Au point M0 de la trajectoire : repère de Frenet (T, N), vecteur accélération a vertical et ses composantes a_T et a_N</title><polyline points="-26,274.9 -21.6,268.9 -17.2,263.1 -12.8,257.4 -8.4,251.8 -4,246.3 0.4,240.9 4.8,235.6 9.2,230.4 13.6,225.3 18,220.3 22.4,215.4 26.8,210.7 31.2,206 35.6,201.5 40,197 44.4,192.7 48.8,188.4 53.2,184.3 57.6,180.2 62,176.3 66.4,172.5 70.8,168.8 75.2,165.2 79.6,161.7 84,158.3 88.4,155 92.8,151.8 97.2,148.7 101.6,145.7 106,142.9 110.4,140.1 114.8,137.5 119.2,134.9 123.6,132.5 128,130.1 132.4,127.9 136.8,125.8 141.2,123.7 145.6,121.8 150,120 154.4,118.3 158.8,116.7 163.2,115.2 167.6,113.8 172,112.5 176.4,111.3 180.8,110.3 185.2,109.3 189.6,108.4 194,107.7 198.4,107 202.8,106.5 207.2,106 211.6,105.7 216,105.5 220.4,105.4 224.8,105.3 229.2,105.4 233.6,105.6 238,105.9 242.4,106.3 246.8,106.8 251.2,107.5 255.6,108.2 260,109 264.4,109.9 268.8,111 273.2,112.1 277.6,113.4 282,114.7 286.4,116.2 290.8,117.7 295.2,119.4 299.6,121.2 304,123.1" fill="none" stroke="#0f172a" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="120" x2="169.5" y2="112.2" stroke="#0f6e56" stroke-width="2.4"/><polygon points="177.9,108.9 170.9,115.7 168.1,108.7" fill="#0f6e56"/><line x1="150" y1="120" x2="157.8" y2="139.5" stroke="#0f6e56" stroke-width="2.4"/><polygon points="161.1,147.9 154.3,140.9 161.3,138.1" fill="#0f6e56"/><line x1="127.2" y1="129.1" x2="150" y2="186" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="172.8" y1="176.9" x2="150" y2="186" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="150" y1="120" x2="134.7" y2="126.1" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="127.2,129.1 133.4,123 135.9,129.3" fill="#1d4ed8"/><line x1="150" y1="120" x2="169.8" y2="169.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="172.8,176.9 166.7,170.7 172.9,168.2" fill="#1d4ed8"/><line x1="150" y1="120" x2="150" y2="176" stroke="#c2410c" stroke-width="2.8"/><polygon points="150,186 145.8,176 154.2,176" fill="#c2410c"/><circle cx="150" cy="120" r="4.6" fill="#0f172a"/><text x="136" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M0</text><text x="187.9" y="104.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="173.1" y="145.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="138" y="190" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><text x="121.2" y="145.1" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_T</text><text x="182.8" y="180.9" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_N</text></svg>
:::

Sur la figure, a⃗ est projeté sur T⃗ et sur N⃗ : la projection sur T⃗ est a⃗_T, dirigée à l'opposé de T⃗, et la projection sur N⃗ est a⃗_N, dirigée dans le sens de N⃗.

::: exemple Accélération et repère de Frenet à la date 1 s

Même mobile, v⃗ = 5 i⃗ + 2 j⃗ à t = 1 s.

1. On dérive v_x = 5 et v_y = −3t + 5 : a_x = 0 et a_y = −3 m/s². Donc a⃗ = −3 j⃗ : vecteur constant, vertical, vers le bas, de valeur 3 m/s².
2. Dans le repère de Frenet, T⃗ est le vecteur unitaire de v⃗ : T⃗ = (cos α ; sin α) = (0,928 ; 0,371). Le vecteur N⃗ lui est perpendiculaire et pointe vers le bas, côté concavité : N⃗ = (sin α ; −cos α) = (0,371 ; −0,928).
3. On projette a⃗ sur T⃗ : a_T = a⃗·T⃗ = (−3) × 0,371 = −1,11 m/s². Le signe négatif indique que la valeur de la vitesse diminue.
4. On projette a⃗ sur N⃗ : a_N = a⃗·N⃗ = (−3) × (−0,928) = 2,79 m/s², positif car a⃗ est dirigé vers l'intérieur de la concavité.
5. Comme a_N = v²/r, le rayon de courbure est r = v² / a_N = 29 / 2,785 = 10,41 m, avec v² = 5² + 2² = 29 (on garde 2,785 pour ne pas cumuler les arrondis).
6. Vérification : a_T² + a_N² = 1,24 + 7,76 = 9,00 = ‖a⃗‖², et la valeur de la vitesse passe bien de 5,39 m/s à 5,28 m/s entre t = 1 s et t = 1,1 s.

:::

::: piege
**Erreur : croire qu'une vitesse de valeur constante entraîne une accélération nulle.** L'erreur tente parce qu'on associe l'accélération au compteur qui monte. Mais une voiture à 20 m/s constants dans un virage circulaire de rayon 50 m change sans cesse la direction de v⃗ : a_T = 0, mais a_N = v²/r = 400/50 = 8 m/s², donc a⃗ n'est pas nul. L'accélération est nulle seulement si le vecteur vitesse est constant.
:::

::: propriete
**Cas particuliers** — Sur une trajectoire rectiligne, r est infini donc a_N = 0 : a⃗ = (dv/dt) T⃗ est porté par la trajectoire. Sur un cercle parcouru à valeur de vitesse constante, a_T = 0 donc a⃗ = (v²/r) N⃗ : il est radial et centripète, dirigé vers le centre. Dans tous les cas a_N = v²/r est positif ou nul (nul en trajectoire rectiligne) : quand il n'est pas nul, a⃗ est dirigé vers l'intérieur de la concavité. Pour un solide en translation, on étudie l'accélération de G ; en trajectoire rectiligne, a⃗ = (d²x/dt²) i⃗.
:::

::: verifie À toi : un manège
Un point d'un manège se trouve à 4,0 m du centre et tourne à la vitesse constante de 6,0 m/s. Donne la valeur et la direction de son accélération.

---

La valeur de la vitesse est constante, donc a_T = dv/dt = 0 : a⃗ se réduit à sa composante normale. Sa valeur est a_N = v²/r = 6,0² / 4,0 = 9,0 m/s², et a⃗ est radial, dirigé vers le centre du manège.
:::

::: retenir
a⃗ = dv⃗/dt = d²OM⃗/dt² ; dans le repère de Frenet, a⃗ = (dv/dt) T⃗ + (v²/r) N⃗ : a⃗ n'est pas nul quand la direction de v⃗ change.
:::

## 🛤️ Le mouvement rectiligne uniforme

Une voiture roule à 72 km/h constants sur une autoroute rectiligne. À la date t = 0, elle passe devant un panneau situé à 500 m de l'origine O de l'axe.
À quelle date atteindra-t-elle le point situé à 2 500 m de O ?

::: definition
**Mouvement rectiligne uniforme** — Un mouvement est rectiligne uniforme si la trajectoire est une droite et si le vecteur vitesse garde la même direction, le même sens et la même valeur : a⃗ = 0⃗ et v⃗ = v₀ i⃗ = constante. Dans le repère (O, i⃗) porté par la trajectoire, la vitesse v = dx/dt = v₀ est constante, donc x est une fonction affine du temps :

$$ x = v₀ t + x₀ $$

x₀ est l'**abscisse initiale**, c'est-à-dire l'abscisse à la date t = 0.
:::

::: figure Graphe de x en fonction de t (valeurs d'illustration) : la droite part de 500 m à t = 0 et sa pente Δx/Δt est la vitesse v₀
<svg viewBox="0 0 340 212"><title>Graphe de l'abscisse x en fonction de la date t : une droite qui coupe l'axe des abscisses en x0 et dont la pente est v0</title><line x1="52" y1="190" x2="312" y2="190" stroke="#0f172a" stroke-width="1.6"/><polygon points="320,190 312,193.4 312,186.6" fill="#0f172a"/><line x1="52" y1="190" x2="52" y2="32" stroke="#0f172a" stroke-width="1.6"/><polygon points="52,24 55.4,32 48.6,32" fill="#0f172a"/><polyline points="52,165 316,45" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="52" cy="165" r="4.4" fill="#c2410c"/><circle cx="272" cy="65" r="4.4" fill="#c2410c"/><line x1="52" y1="65" x2="272" y2="65" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="272" y1="65" x2="272" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="165" x2="272" y2="165" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="272" y1="165" x2="272" y2="65" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="46" y="169" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">500</text><text x="46" y="69" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2500</text><text x="272" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="52" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="312" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="74" y="22" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="170" y="161" text-anchor="middle" font-size="11" font-weight="600" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δt</text><text x="282" y="119" text-anchor="start" font-size="11" font-weight="600" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δx</text></svg>
:::

Sur la figure, la droite coupe l'axe vertical en x₀ = 500 m et sa pente vaut Δx/Δt = 2 000 / 100 = 20 m/s, c'est la vitesse v₀ de la voiture.

::: exemple Quand la voiture atteint le point d'abscisse 2 500 m

Valeurs d'illustration : v = 72 km/h, x₀ = 500 m.

1. On choisit l'axe (O, i⃗) porté par l'autoroute et orienté dans le sens du mouvement : x₀ = 500 m et v₀ est positive.
2. On convertit : v₀ = 72 / 3,6 = 20 m/s, car x est en mètres et t en secondes.
3. L'équation horaire est x = 20 t + 500 (x en m, t en s).
4. On cherche x = 2 500 m : 20 t = 2 500 − 500 = 2 000, donc t = 100 s.
5. Vérification : en 100 s, la voiture parcourt 20 × 100 = 2 000 m, de 500 m à 2 500 m.

:::

::: piege
**Erreur : écrire x = v₀ t en oubliant l'abscisse initiale.** L'erreur tente parce que x = vt est la formule de la vitesse constante vue en classe. Mais elle suppose x₀ = 0, c'est-à-dire un passage en O à t = 0. Ici elle donnerait 20 t = 2 500, soit t = 125 s : faux, car la voiture est déjà à 500 m et n'a que 2 000 m à parcourir.
:::

::: propriete
**Signe de la vitesse et rencontre de deux mobiles** — Si v₀ > 0, x croît ; si v₀ < 0, le mobile va dans le sens contraire de i⃗ et x décroît ; si v₀ = 0, il reste au repos en x₀. Deux mobiles étudiés dans le même repère et avec la même origine des temps se croisent à la date où leurs abscisses sont égales : x_A(t) = x_B(t). Si ces abscisses ne deviennent jamais égales, l'écart est minimal à la date où les deux vitesses sont égales.
:::

::: verifie À toi : une moto en sens inverse
À t = 0, une moto se trouve à l'abscisse 3 000 m et roule à 30 m/s dans le sens contraire de i⃗. À quelle date et à quelle abscisse croise-t-elle la voiture de l'exemple ?

---

La vitesse de la moto est négative : x_M = −30 t + 3 000. Elle croise la voiture quand les abscisses sont égales : 20 t + 500 = −30 t + 3 000, donc 50 t = 2 500 et t = 50 s. L'abscisse est x = 20 × 50 + 500 = 1 500 m, et x_M = −30 × 50 + 3 000 = 1 500 m le confirme.
:::

::: retenir
Mouvement rectiligne uniforme : a⃗ = 0⃗, v constante, x = v₀ t + x₀ ; deux mobiles se croisent quand leurs abscisses sont égales.
:::

## 🎢 Le mouvement rectiligne uniformément varié

Une bille est lancée vers le haut d'un plan incliné bien lisse, à 6 m/s. Elle ralentit, s'arrête un instant, puis redescend en accélérant, alors que son accélération reste la même tout au long du trajet.
À quelle date et à quelle abscisse s'arrête-t-elle, et comment savoir, à chaque date, si elle ralentit ou si elle accélère ?

::: definition
**Mouvement rectiligne uniformément varié** — Un mouvement rectiligne est uniformément varié si son accélération est constante et non nulle : a⃗ = a i⃗ avec a = constante ≠ 0. En cherchant les fonctions dont les dérivées sont a puis v, on obtient :

$$ v = a t + v₀ $$

$$ x = ½ a t² + v₀ t + x₀ $$

v₀ est la vitesse initiale et x₀ l'abscisse initiale (valeurs à t = 0).
:::

::: definition
**Accéléré ou retardé** — Le mouvement est **uniformément accéléré** si a⃗·v⃗ ⩾ 0 : la valeur de la vitesse augmente (l'égalité correspond à un départ du repos). Il est **uniformément retardé** si a⃗·v⃗ < 0 : a⃗ est de sens contraire à v⃗ et la valeur de la vitesse diminue.
:::

::: figure Graphe de v en fonction de t (valeurs d'illustration : v₀ = 6 m/s, a = −2 m/s²) : la droite coupe l'axe du temps à t = 3 s ; a·v < 0 avant cette date et a·v > 0 après
<svg viewBox="0 0 340 200"><title>Graphe de la vitesse v en fonction de la date t : une droite de pente négative, qui coupe l'axe du temps à t = 3 s</title><polygon points="52,22 166,100 52,100" fill="#c2410c" opacity="0.10"/><polygon points="166,100 280,178 166,178" fill="#0f6e56" opacity="0.12"/><line x1="52" y1="100" x2="288" y2="100" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,100 288,103.4 288,96.6" fill="#0f172a"/><line x1="52" y1="190" x2="52" y2="22" stroke="#0f172a" stroke-width="1.6"/><polygon points="52,14 55.4,22 48.6,22" fill="#0f172a"/><polyline points="52,22 280,178" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="52" cy="22" r="4.4" fill="#c2410c"/><circle cx="166" cy="100" r="4.4" fill="#c2410c"/><circle cx="280" cy="178" r="4.4" fill="#c2410c"/><text x="46" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="46" y="182" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−6</text><text x="166" y="92" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="92" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="288" y="115" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="78" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><text x="90" y="84.4" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a·v < 0</text><text x="204" y="159.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a·v > 0</text></svg>
:::

Sur la figure, la pente de la droite est a = −2 m/s² ; avant t = 3 s, v est positive et a négative donc a·v < 0 ; après, v et a sont négatives donc a·v > 0.

::: exemple Lancer une bille sur un plan incliné

Valeurs d'illustration : axe (O, i⃗) parallèle au plan, orienté vers le haut ; la bille part de O (x₀ = 0) avec v₀ = 6 m/s ; son accélération constante est a = −2 m/s².

1. On remplace dans les formules : v = −2t + 6 et x = −t² + 6t (SI).
2. À t = 0, a·v = (−2) × 6 < 0 : le mouvement est retardé, la bille ralentit.
3. Elle s'arrête quand v = 0 : −2t + 6 = 0 donne t = 3 s, et x(3) = −9 + 18 = 9 m. Le point le plus haut est à 9 m de O.
4. À t = 4 s, v = −2 × 4 + 6 = −2 m/s : la bille redescend. On a a·v = (−2) × (−2) = 4 > 0 : le mouvement est accéléré, bien que a soit négative.
5. Elle repasse en O quand x = 0 : t(6 − t) = 0 donne t = 6 s, avec v(6) = −6 m/s, soit la valeur du lancement mais en sens contraire.
6. Vérification : entre t = 0 et t = 6 s, v passe de 6 m/s à −6 m/s, soit Δv = −12 m/s = a × 6 s.

:::

::: piege
**Erreur : croire qu'une accélération négative signifie que le mouvement est retardé.** L'erreur tente parce qu'on associe « négatif » à « freiner ». Mais après t = 3 s, a = −2 m/s² et la valeur de la vitesse augmente, parce que v est négative elle aussi. Ce n'est pas le signe de a seul qui décide, c'est le signe du produit a·v : même sens pour accélérer, sens contraires pour ralentir.
:::

::: propriete
**Relation entre les carrés des vitesses** — Pour deux dates t₁ et t₂ quelconques, v₂² − v₁² = 2a(x₂ − x₁). On l'obtient en développant (a t₂ + v₀)² − (a t₁ + v₀)² = 2a[(½ a t₂² + v₀ t₂) − (½ a t₁² + v₀ t₁)] = 2a(x₂ − x₁). Elle relie vitesses et positions sans faire intervenir la date. Pour la bille, de O (v₁ = 6, x₁ = 0) au point le plus haut (v₂ = 0, x₂ = 9) : 0 − 36 = 2 × (−2) × 9 = −36. Cas limite : pour un départ du repos en O (v₀ = 0, x₀ = 0), x = ½ a t² et v² = 2a x ; le graphe de v² en fonction de x est une droite passant par l'origine, de pente 2a, et le graphe de x en fonction de t² est une droite de pente a/2.
:::

::: figure Graphe de v² en fonction de x pour un départ du repos avec a = 2 m/s² (valeurs d'illustration) : une droite passant par l'origine, de pente 2a = 4 m/s²
<svg viewBox="0 0 340 212"><title>Graphe de v² en fonction de x : une droite passant par l'origine, passant par les points (1 ; 4) et (4 ; 16)</title><line x1="52" y1="190" x2="308" y2="190" stroke="#0f172a" stroke-width="1.6"/><polygon points="316,190 308,193.4 308,186.6" fill="#0f172a"/><line x1="52" y1="190" x2="52" y2="28" stroke="#0f172a" stroke-width="1.6"/><polygon points="52,20 55.4,28 48.6,28" fill="#0f172a"/><polyline points="52,190 304,28" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="172" r="4.4" fill="#c2410c"/><line x1="80" y1="172" x2="80" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="172" x2="80" y2="172" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="80" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="46" y="176" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><circle cx="164" cy="118" r="4.4" fill="#c2410c"/><line x1="164" y1="118" x2="164" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="118" x2="164" y2="118" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="164" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="46" y="122" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="308" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="92" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v² (m²/s²)</text><text x="44" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text></svg>
:::

Sur la figure, la droite passe par (1 ; 4) et (4 ; 16) : sa pente (16 − 4) / (4 − 1) = 4 m/s² est bien 2a avec a = 2 m/s².

::: verifie À toi : un chariot qui démarre
Un chariot part du repos et atteint la vitesse de 3,0 m/s après avoir parcouru 4,5 m, avec une accélération constante. Calcule a, puis la durée du parcours.

---

Départ du repos : v² = 2a x, donc a = v² / (2x) = 9,0 / 9,0 = 1,0 m/s². La durée vient de v = a t : t = 3,0 / 1,0 = 3,0 s. Vérification : x = ½ a t² = ½ × 1,0 × 9,0 = 4,5 m, la distance donnée.
:::

::: retenir
Accélération constante : v = a t + v₀ et x = ½ a t² + v₀ t + x₀ ; accéléré si a⃗·v⃗ ⩾ 0, retardé si a⃗·v⃗ < 0 ; v₂² − v₁² = 2a(x₂ − x₁).
:::

## 〰️ Le mouvement rectiligne sinusoïdal : élongation, période, phase

Une masse accrochée à un ressort vertical est écartée de 3 cm de sa position d'équilibre O, puis lâchée sans vitesse initiale : elle oscille entre +3 cm et −3 cm. Un stylet solidaire de la masse écrit sur un papier qui défile à vitesse constante, et la courbe obtenue est une sinusoïde.
Quelle équation décrit cette courbe, et quelles grandeurs la caractérisent ?

::: definition
**Mouvement rectiligne sinusoïdal** — Un point est en mouvement rectiligne sinusoïdal si sa trajectoire est un segment [AB] de milieu O et si son abscisse (ou élongation) dans le repère (O, i⃗) est une fonction sinusoïdale du temps :

$$ x(t) = X_m sin(2πt/T + φ_x) = X_m sin(ωt + φ_x) $$

C'est l'équation horaire du mouvement. Le mobile se retrouve à la même position, avec le même mouvement, après chaque durée T : on dit qu'il a effectué une oscillation.
:::

::: figure Graphe de x(t) = 3·10⁻² sin(10 t) (unités SI) : sinusoïde comprise entre −Xm et +Xm, qui se reproduit à l'identique après une période T
<svg viewBox="0 0 340 190"><title>Graphe de x(t) = 3·10⁻² sin(10 t) : une sinusoïde d'amplitude Xm et de période T</title><line x1="50" y1="100" x2="322" y2="100" stroke="#0f172a" stroke-width="1.6"/><polygon points="330,100 322,103.4 322,96.6" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="22" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,14 53.4,22 46.6,22" fill="#0f172a"/><line x1="50" y1="40" x2="320" y2="40" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="50" y1="160" x2="320" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><polyline points="50,100 51.4,96.2 52.8,92.5 54.1,88.8 55.5,85.1 56.9,81.5 58.3,77.9 59.7,74.5 61.1,71.1 62.4,67.9 63.8,64.7 65.2,61.8 66.6,58.9 68,56.3 69.4,53.8 70.7,51.5 72.1,49.3 73.5,47.4 74.9,45.7 76.3,44.2 77.6,42.9 79,41.9 80.4,41.1 81.8,40.5 83.2,40.1 84.6,40 85.9,40.1 87.3,40.5 88.7,41.1 90.1,41.9 91.5,42.9 92.9,44.2 94.2,45.7 95.6,47.4 97,49.3 98.4,51.5 99.8,53.8 101.1,56.3 102.5,58.9 103.9,61.8 105.3,64.7 106.7,67.9 108.1,71.1 109.4,74.5 110.8,77.9 112.2,81.5 113.6,85.1 115,88.8 116.4,92.5 117.7,96.2 119.1,100 120.5,103.8 121.9,107.5 123.3,111.2 124.6,114.9 126,118.5 127.4,122.1 128.8,125.5 130.2,128.9 131.6,132.1 132.9,135.3 134.3,138.2 135.7,141.1 137.1,143.7 138.5,146.2 139.8,148.5 141.2,150.7 142.6,152.6 144,154.3 145.4,155.8 146.8,157.1 148.1,158.1 149.5,158.9 150.9,159.5 152.3,159.9 153.7,160 155.1,159.9 156.4,159.5 157.8,158.9 159.2,158.1 160.6,157.1 162,155.8 163.3,154.3 164.7,152.6 166.1,150.7 167.5,148.5 168.9,146.2 170.3,143.7 171.6,141.1 173,138.2 174.4,135.3 175.8,132.1 177.2,128.9 178.6,125.5 179.9,122.1 181.3,118.5 182.7,114.9 184.1,111.2 185.5,107.5 186.8,103.8 188.2,100 189.6,96.2 191,92.5 192.4,88.8 193.8,85.1 195.1,81.5 196.5,77.9 197.9,74.5 199.3,71.1 200.7,67.9 202.1,64.7 203.4,61.8 204.8,58.9 206.2,56.3 207.6,53.8 209,51.5 210.3,49.3 211.7,47.4 213.1,45.7 214.5,44.2 215.9,42.9 217.3,41.9 218.6,41.1 220,40.5 221.4,40.1 222.8,40 224.2,40.1 225.6,40.5 226.9,41.1 228.3,41.9 229.7,42.9 231.1,44.2 232.5,45.7 233.8,47.4 235.2,49.3 236.6,51.5 238,53.8 239.4,56.3 240.8,58.9 242.1,61.8 243.5,64.7 244.9,67.9 246.3,71.1 247.7,74.5 249.1,77.9 250.4,81.5 251.8,85.1 253.2,88.8 254.6,92.5 256,96.2 257.3,100 258.7,103.8 260.1,107.5 261.5,111.2 262.9,114.9 264.3,118.5 265.6,122.1 267,125.5 268.4,128.9 269.8,132.1 271.2,135.3 272.6,138.2 273.9,141.1 275.3,143.7 276.7,146.2 278.1,148.5 279.5,150.7 280.8,152.6 282.2,154.3 283.6,155.8 285,157.1 286.4,158.1 287.8,158.9 289.1,159.5 290.5,159.9 291.9,160 293.3,159.9 294.7,159.5 296,158.9 297.4,158.1 298.8,157.1 300.2,155.8 301.6,154.3 303,152.6 304.3,150.7 305.7,148.5 307.1,146.2 308.5,143.7 309.9,141.1 311.3,138.2 312.6,135.3 314,132.1 315.4,128.9 316.8,125.5 318.2,122.1 319.5,118.5 320.9,114.9 322.3,111.2 323.7,107.5 325.1,103.8 326.5,100" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="50" y1="100" x2="50" y2="176" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="188.2" y1="100" x2="188.2" y2="176" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="51" y1="168" x2="180.2" y2="168" stroke="#0f172a" stroke-width="1.6"/><polygon points="187.2,168 180.2,170.9 180.2,165.1" fill="#0f172a"/><line x1="187.2" y1="168" x2="58" y2="168" stroke="#0f172a" stroke-width="1.6"/><polygon points="51,168 58,165.1 58,170.9" fill="#0f172a"/><text x="119.1" y="162" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="44" y="44" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Xm</text><text x="44" y="164" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−Xm</text><text x="324" y="114" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="74" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><circle cx="84.6" cy="40" r="4.2" fill="#c2410c"/></svg>
:::

Sur le graphe, l'amplitude est l'écart entre l'axe du temps et un sommet de la courbe, et la période est la durée entre deux sommets successifs.

| Grandeur                      | Notation  | Expression ou lecture      | Unité |
| ----------------------------- | --------- | -------------------------- | ----- |
| amplitude (élongation maximale) | X_m     | x varie entre −X_m et +X_m | m     |
| période                       | T         | durée d'une oscillation    | s     |
| fréquence                     | N         | N = 1/T                    | Hz    |
| pulsation                     | ω         | ω = 2π/T = 2πN             | rad/s |
| phase à la date t             | ωt + φ_x  | angle                      | rad   |
| phase initiale                | φ_x       | déterminée par x(0) et v(0) | rad  |

Dans le tableau, la période est lue sur le graphe, la pulsation se déduit de T, et la phase est l'argument du sinus.

::: exemple Lire les grandeurs d'une équation horaire

Valeurs du manuel : x(t) = 3·10⁻² sin(10 t) (SI), mouvement dessiné par le stylet. Ici on prend t = 0 à un passage de G par O dans le sens de i⃗, et non à l'instant du lâcher.

1. On compare avec X_m sin(ωt + φ_x) : X_m = 3·10⁻² m, ω = 10 rad/s et φ_x = 0.
2. La période vient de ω = 2π/T : T = 2π / 10 = 0,2π = 0,63 s.
3. La fréquence est N = 1/T = 1 / 0,63 = 1,59 Hz : le mobile effectue environ 1,6 oscillations par seconde.
4. À t = 0,1 s, la phase vaut 10 × 0,1 = 1 rad (calculatrice en radians) : x = 3·10⁻² × sin(1) = 2,5·10⁻² m.
5. Vérification : |x| = 2,5 cm ne dépasse pas X_m = 3 cm, et à t = T/4 = 0,157 s la phase vaut π/2, donc x = X_m. Avec t = 0 au lâcher en +X_m, l'équation serait x = 3·10⁻² sin(10 t + π/2).

:::

::: piege
**Erreur : lire le coefficient de t comme une fréquence ou une période.** L'erreur tente parce que le nombre 10 est écrit juste devant t. Mais c'est la pulsation ω = 10 rad/s, pas une fréquence : N = ω/2π = 1,59 Hz, et non 10 Hz ; T = 2π/ω = 0,63 s, et non 1/10 = 0,1 s.
:::

::: propriete
**Phase initiale et conditions initiales** — À t = 0, x(0) = X_m sin φ_x et v(0) = dx/dt = X_m ω cos φ_x. L'équation sin φ_x = x(0)/X_m a deux solutions entre 0 et 2π, notées φ et π − φ ; le signe de v(0) tranche, car cos φ_x a le signe de v(0). Pour x(0) = X_m/2 : φ_x = π/6 si v(0) > 0 et φ_x = 5π/6 si v(0) < 0. Cas limite : un mobile lâché sans vitesse en x = +X_m vérifie sin φ_x = 1 et cos φ_x = 0, donc φ_x = π/2.
:::

::: verifie À toi : une autre équation horaire
Un mobile a pour équation horaire x(t) = 5·10⁻² sin(4π t + π/2) (SI). Donne X_m, T, N et l'abscisse à t = 0.

---

On compare avec X_m sin(ωt + φ_x) : X_m = 5·10⁻² m, ω = 4π rad/s et φ_x = π/2. La période est T = 2π/ω = 2π/4π = 0,50 s et la fréquence N = 1/T = 2,0 Hz. À t = 0, x(0) = 5·10⁻² × sin(π/2) = 5·10⁻² m : le mobile part de l'élongation maximale.
:::

::: retenir
Mouvement rectiligne sinusoïdal : x(t) = X_m sin(ωt + φ_x), ω = 2π/T = 2πN, N = 1/T ; φ_x se détermine avec x(0) et le signe de v(0).
:::

## 📈 Vitesse et accélération du mouvement rectiligne sinusoïdal

Un capteur relève, pour un mobile en mouvement rectiligne sinusoïdal, une vitesse de valeur maximale V_m = 0,6 m/s, une période T = 0,2π s, et à t = 0 une vitesse de 0,3 m/s qui est en train de décroître.
Quelle est l'amplitude du mouvement, quelle est son équation horaire, et où la vitesse et l'accélération sont-elles maximales ?

::: definition
**Vitesse et accélération sinusoïdales** — En dérivant x(t) = X_m sin(ωt + φ_x), on obtient la vitesse puis l'accélération :

$$ v(t) = V_m sin(ωt + φ_v) avec V_m = ω X_m et φ_v = φ_x + π/2 $$

$$ a(t) = −ω² x(t) = A_m sin(ωt + φ_a) avec A_m = ω² X_m et φ_a = φ_x + π $$

v est en m/s, a en m/s². L'accélération est proportionnelle à l'élongation et de signe opposé.
:::

::: figure Segment AB de milieu O, le mobile passant en O vers B (échelles différentes pour v et a) : en O, v est maximale et a est nulle ; en A et en B, v est nulle et a, dirigée vers O, est maximale en valeur absolue
<svg viewBox="0 0 340 190"><title>Segment AB de milieu O : vecteur vitesse (en haut) et vecteur accélération (en bas) aux points A, O et B</title><line x1="40" y1="105" x2="300" y2="105" stroke="#0f172a" stroke-width="2.0"/><circle cx="50" cy="105" r="4.6" fill="#0f172a"/><text x="50" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="170" cy="105" r="4.6" fill="#0f172a"/><text x="170" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="290" cy="105" r="4.6" fill="#0f172a"/><text x="290" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="170" y1="56" x2="230" y2="56" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="240,56 230,60.2 230,51.8" fill="#1d4ed8"/><text x="206" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><circle cx="50" cy="56" r="4" fill="none" stroke="#1d4ed8" stroke-width="2"/><text x="50" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v = 0</text><circle cx="290" cy="56" r="4" fill="none" stroke="#1d4ed8" stroke-width="2"/><text x="290" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v = 0</text><line x1="50" y1="62" x2="50" y2="98" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><line x1="170" y1="62" x2="170" y2="98" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><line x1="290" y1="62" x2="290" y2="98" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><line x1="50" y1="156" x2="102" y2="156" stroke="#c2410c" stroke-width="2.8"/><polygon points="112,156 102,160.2 102,151.8" fill="#c2410c"/><text x="84" y="176" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="290" y1="156" x2="238" y2="156" stroke="#c2410c" stroke-width="2.8"/><polygon points="228,156 238,151.8 238,160.2" fill="#c2410c"/><text x="256" y="176" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><circle cx="170" cy="156" r="4" fill="none" stroke="#c2410c" stroke-width="2"/><text x="170" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a = 0</text><line x1="50" y1="132" x2="50" y2="150" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><line x1="170" y1="132" x2="170" y2="150" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><line x1="290" y1="132" x2="290" y2="150" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/></svg>
:::

Sur la figure, la rangée du haut montre v : nulle en A et en B où le mobile rebrousse chemin, maximale en O. La rangée du bas montre a : nulle en O, dirigée vers O aux extrémités, comme le dit a = −ω² x.

::: exemple Reconstituer le mouvement à partir de la vitesse

Valeurs du manuel : V_m = 0,6 m/s, T = 0,2π s, v(0) = 0,3 m/s avec v décroissante à t = 0.

1. La pulsation est ω = 2π/T = 2π / 0,2π = 10 rad/s.
2. L'amplitude vient de V_m = ω X_m : X_m = 0,6 / 10 = 0,06 m.
3. À t = 0, V_m sin φ_v = 0,3 donne sin φ_v = 0,5, donc φ_v = π/6 ou 5π/6. Comme v décroît, dv/dt(0) = V_m ω cos φ_v < 0, donc cos φ_v < 0 : φ_v = 5π/6.
4. On en tire φ_x = φ_v − π/2 = 5π/6 − 3π/6 = π/3, et l'équation horaire x(t) = 0,06 sin(10 t + π/3).
5. L'amplitude de l'accélération est A_m = ω² X_m = 100 × 0,06 = 6 m/s², et a(t) = −100 x(t).
6. Vérification : x(0) = 0,06 sin(π/3) = 0,052 m et v²/ω² + x² = (0,3/10)² + 0,052² = 0,0009 + 0,0027 = 0,0036 = 0,06² = X_m².

:::

::: piege
**Erreur : placer le maximum de la vitesse aux extrémités du segment.** L'erreur tente parce que l'accélération y est maximale et qu'on mélange les deux. Mais en A et en B le mobile s'arrête pour repartir en sens inverse : v = 0. C'est en O, où a = −ω² × 0 = 0, qu'il passe le plus vite, avec |v| = V_m.
:::

::: propriete
**Relations entre x, v et a** — Les deux relations v²/ω² + x² = X_m² et d²x/dt² + ω² x = 0 découlent de x = X_m sin(ωt + φ_x). Plus |x| est grand, plus |v| est petit. Cas limites : en x = ±X_m, v = 0 et |a| = A_m ; en x = 0, |v| = V_m et a = 0. Valeurs d'illustration : X_m = 0,06 m, ω = 10 rad/s, x = 0,03 m donnent |v| = ω √(X_m² − x²) = 10 × √(0,0036 − 0,0009) = 0,52 m/s.
:::

::: verifie À toi : amplitudes de v et de a
Un mobile effectue un mouvement rectiligne sinusoïdal d'amplitude X_m = 0,10 m et de période T = 1,0 s. Calcule V_m, A_m et la valeur de a quand x = +0,04 m.

---

On calcule d'abord ω = 2π/T = 6,28 rad/s. Alors V_m = ω X_m = 0,628 m/s et A_m = ω² X_m = 39,5 × 0,10 = 3,95 m/s². Pour x = +0,04 m, a = −ω² x = −39,5 × 0,04 = −1,58 m/s² : le signe négatif traduit une accélération dirigée vers O.
:::

::: retenir
v = V_m sin(ωt + φ_v) avec V_m = ωX_m, a = −ω² x avec A_m = ω²X_m ; v est maximale en O (où a = 0) et nulle aux extrémités (où |a| est maximale).
:::

> 🏆 Tu sais maintenant choisir un référentiel, repérer un point, calculer vitesse et accélération par dérivation, décomposer l'accélération dans le repère de Frenet et décrire les mouvements rectiligne uniforme, uniformément varié et sinusoïdal : tu es prêt à chercher leurs causes avec les lois de Newton.
