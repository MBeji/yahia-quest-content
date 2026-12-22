# 🛰️ Cinématique d'un solide en translation — repérer, dériver, prévoir

> 💡 «Une position, deux dérivations : voilà tout le mouvement. Encore faut-il savoir lire ce que chaque dérivée raconte.»

La cinématique décrit un mouvement sans en chercher les causes : où est le mobile, à quelle vitesse il va, comment cette vitesse change. Huit notions suffisent. On suppose acquis : les vecteurs et leurs composantes, les dérivées et les primitives, les fonctions sinus et cosinus.

## 🧭 Référentiel et solide en translation

Dans un train qui roule, la valise posée sur la banquette ne bouge pas pour le voyageur, mais elle file devant le garde-barrière.
Qui a raison, et que faut-il préciser avant de décrire le mouvement d'un solide ?

::: definition
**Référentiel** — Un **objet de référence** (la Terre, un train, le Soleil), un **repère d'espace** R(O, i⃗, j⃗, k⃗) lié à lui et un **repère de temps** (une origine t = 0 et une horloge). La **date** t est un nombre algébrique, en secondes.
:::

Un solide est en **translation** quand tout segment joignant deux de ses points reste parallèle à lui-même : tous ses points ont alors des trajectoires superposables, et il suffit d'étudier un point, le **centre d'inertie** G. La translation est **rectiligne** si G décrit une droite, **curviligne** sinon.

::: figure La benne du téléphérique suit un câble courbe en restant horizontale : le segment AB reste parallèle à lui-même
<svg viewBox="0 0 330 170"><title>Trois positions d'une benne le long d'un câble courbe : le segment AB reste horizontal</title><polyline points="20,77 23,75.9 26,74.9 29,73.9 32,72.9 35,71.9 38,70.9 41,70 44,69.1 47,68.2 50,67.3 53,66.4 56,65.6 59,64.8 62,64 65,63.2 68,62.5 71,61.8 74,61.1 77,60.4 80,59.7 83,59.1 86,58.5 89,57.9 92,57.3 95,56.8 98,56.2 101,55.7 104,55.2 107,54.8 110,54.3 113,53.9 116,53.5 119,53.1 122,52.8 125,52.4 128,52.1 131,51.8 134,51.6 137,51.3 140,51.1 143,50.9 146,50.7 149,50.5 152,50.4 155,50.3 158,50.2 161,50.1 164,50 167,50 170,50 173,50 176,50 179,50.1 182,50.2 185,50.3 188,50.4 191,50.5 194,50.7 197,50.9 200,51.1 203,51.3 206,51.6 209,51.8 212,52.1 215,52.4 218,52.8 221,53.1 224,53.5 227,53.9 230,54.3 233,54.8 236,55.2 239,55.7 242,56.2 245,56.8 248,57.3 251,57.9 254,58.5 257,59.1 260,59.7 263,60.4 266,61.1 269,61.8 272,62.5 275,63.2 278,64 281,64.8 284,65.6 287,66.4 290,67.3 293,68.2 296,69.1 299,70 302,70.9 305,71.9 308,72.9 311,73.9 314,74.9 317,75.9 320,77" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linejoin="round"/><line x1="60" y1="64.5" x2="60" y2="86.5" stroke="#0f172a" stroke-width="1.2"/><rect x="36" y="86.52" width="48" height="26" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><circle cx="46" cy="99.5" r="3" fill="#0f172a"/><circle cx="74" cy="99.5" r="3" fill="#0f172a"/><line x1="46" y1="99.5" x2="74" y2="99.5" stroke="#b91c1c" stroke-width="2"/><text x="46" y="126.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="74" y="126.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="170" y1="50" x2="170" y2="72" stroke="#0f172a" stroke-width="1.2"/><rect x="146" y="72.0" width="48" height="26" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><circle cx="156" cy="85" r="3" fill="#0f172a"/><circle cx="184" cy="85" r="3" fill="#0f172a"/><line x1="156" y1="85" x2="184" y2="85" stroke="#b91c1c" stroke-width="2"/><text x="156" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="184" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="280" y1="64.5" x2="280" y2="86.5" stroke="#0f172a" stroke-width="1.2"/><rect x="256" y="86.52" width="48" height="26" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><circle cx="266" cy="99.5" r="3" fill="#0f172a"/><circle cx="294" cy="99.5" r="3" fill="#0f172a"/><line x1="266" y1="99.5" x2="294" y2="99.5" stroke="#b91c1c" stroke-width="2"/><text x="266" y="126.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="294" y="126.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, les trois segments rouges AB sont parallèles : c'est la translation, même sur une trajectoire courbe.

::: exemple Décrire la valise

1. Référentiel du train : la valise garde la même position par rapport au wagon, elle est **au repos**.
2. Référentiel terrestre : sa position change au cours du temps, elle est **en mouvement**.
3. Conclusion : « la valise bouge » est une phrase incomplète tant qu'on n'a pas nommé le référentiel.

:::

::: piege
**Erreur : croire que le repos, le mouvement ou la trajectoire sont des propriétés du corps lui-même.** L'erreur tente parce qu'on pense spontanément depuis la Terre. Or ils dépendent du référentiel : on le nomme d'abord.
:::

::: propriete
**Quel référentiel ?** — **Terrestre** (laboratoire) pour les mouvements à la surface de la Terre ; **géocentrique** pour la Lune et les satellites artificiels ; **héliocentrique** et **de Copernic** pour les planètes. Cas limite : une porte qui s'ouvre n'est pas en translation, car ses segments tournent.
:::

::: verifie À toi
Une aiguille de montre et le tiroir qu'on tire : lequel est en translation ?

---

Le tiroir : chacun de ses segments reste parallèle à lui-même. L'aiguille tourne autour d'un axe, ses segments changent de direction.
:::

::: retenir
Sans référentiel, pas de mouvement ; un solide en translation se réduit à l'étude de son centre d'inertie G.
:::

## 📍 Vecteur position, équations horaires, trajectoire

Un drone de livraison est suivi par un ordinateur qui note, à chaque date, son abscisse x et son ordonnée y.
Comment passer de ces deux listes de nombres à la forme de son trajet ?

::: definition
**Vecteur position** — OM⃗ = x i⃗ + y j⃗ (+ z k⃗). Les fonctions x(t), y(t), z(t) sont les **équations horaires** ; la relation entre x et y obtenue en éliminant t est l'**équation cartésienne** de la trajectoire.
:::

::: exemple Du temps à la courbe (x = 2t − 1, y = 4t², en m, t ⩾ 0)

1. On tire t de la première équation, car elle est du premier degré : t = (x + 1)/2.
2. On remplace dans la seconde : y = 4 × (x + 1)²/4 = (x + 1)².
3. On garde la condition t ⩾ 0, donc x ⩾ −1 : la trajectoire est un **arc** de parabole.
4. Contrôle à t = 1 s : x = 1 m, y = 4 m, et (1 + 1)² = 4 ✓.

:::

::: piege
**Erreur : donner y = 4t² comme équation de la trajectoire.** C'est une équation horaire : elle donne y à la date t, mais ne relie pas y à x. L'équation de la trajectoire ne contient **pas** la date.
:::

::: methode
**Éliminer le temps** — Si x(t) est du premier degré, on isole t. Si x = R cos ωt et y = R sin ωt, on utilise cos² + sin² = 1 : x² + y² = R², un cercle. Cas limite : un mouvement sur l'axe Ox se réduit à OM⃗ = x i⃗.
:::

::: verifie À toi
x = 3 cos 2t et y = 3 sin 2t (en m). Quelle est la trajectoire ?

---

x² + y² = 9 cos² 2t + 9 sin² 2t = 9 : un cercle de centre O et de rayon 3 m. La date a disparu grâce à cos² + sin² = 1.
:::

::: retenir
Les équations horaires disent où à quelle date ; l'équation de la trajectoire dit par où, sans la date.
:::

## ➡️ Le vecteur vitesse

Le capteur d'un banc d'essai mesure qu'un carton de largeur e = 4,0 cm masque sa fente pendant Δt = 16 ms.
Il en tire e/Δt = 2,5 m/s. Comment définir la vitesse à un instant précis, et dans quelle direction ?

::: definition
**Vecteur vitesse instantanée** — v⃗ = dOM⃗/dt = v_x i⃗ + v_y j⃗ avec v_x = dx/dt et v_y = dy/dt (vecteurs i⃗ et j⃗ constants). Sa valeur est ‖v⃗‖ = √(v_x² + v_y²), en m/s. Il est **tangent** à la trajectoire, dans le **sens du mouvement**. La valeur e/Δt n'en est une bonne approximation que si Δt est très petit.
:::

::: figure En M, v⃗ est tangent à l'arc ; vx i⃗ et vy j⃗ sont ses composantes
<svg viewBox="0 0 340 225"><title>Arc de trajectoire et vecteur vitesse en M, tangent à la courbe, décomposé en vx i et vy j</title><line x1="20" y1="205" x2="321" y2="205" stroke="#0f172a" stroke-width="2"/><polygon points="330,205 321,209.1 321,200.9" fill="#0f172a"/><line x1="30" y1="215" x2="30" y2="19" stroke="#0f172a" stroke-width="2"/><polygon points="30,10 34,19 25.9,19" fill="#0f172a"/><text x="322" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="56" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y (m)</text><polyline points="30,205 34.5,206.3 39,207.4 43.5,208.2 48,208.6 52.5,208.8 57,208.6 61.5,208.2 66,207.4 70.5,206.3 75,205 79.5,203.3 84,201.4 88.5,199.2 93,196.6 97.5,193.8 102,190.6 106.5,187.2 111,183.4 115.5,179.3 120,175 124.5,170.3 129,165.4 133.5,160.1 138,154.6 142.5,148.8 147,142.6 151.5,136.1 156,129.4 160.5,122.3 165,115 169.5,107.3 174,99.4 178.5,91.1 183,82.6 187.5,73.8 192,64.6 196.5,55.1 201,45.4 205.5,35.3 210,25" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-linejoin="round"/><line x1="165" y1="115" x2="192" y2="115" stroke="#b45309" stroke-width="2.2"/><polygon points="201,115 192,119 192,111" fill="#b45309"/><line x1="165" y1="115" x2="165" y2="64" stroke="#b45309" stroke-width="2.2"/><polygon points="165,55 169.1,64 160.9,64" fill="#b45309"/><line x1="201" y1="115" x2="201" y2="55" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="165" y1="55" x2="201" y2="55" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="165" y1="115" x2="196.4" y2="62.7" stroke="#0f6e56" stroke-width="2.8"/><polygon points="201,55 199.8,64.8 192.9,60.6" fill="#0f6e56"/><circle cx="165" cy="115" r="4.2" fill="#b91c1c"/><text x="153" y="111" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="213" y="55" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗</text><text x="205" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vx i⃗</text><text x="143" y="61" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vy j⃗</text></svg>
:::

La flèche verte est v⃗ ; les deux flèches orange, v_x i⃗ et v_y j⃗, l'additionnent.

::: exemple Vitesse en M (x = 3t, y = 2t² − t, en m), à t = 1,5 s

1. On dérive chaque coordonnée : v_x = 3 m/s et v_y = 4t − 1.
2. On remplace la date : v_y = 4 × 1,5 − 1 = 5 m/s, d'où v⃗ = 3 i⃗ + 5 j⃗.
3. Les composantes sont perpendiculaires : ‖v⃗‖ = √(3² + 5²) = √34 = 5,83 m/s.
4. Direction : tan α = v_y/v_x = 5/3, soit α = 59° avec i⃗ ✓ (les deux composantes sont positives).

:::

::: piege
**Erreur : écrire ‖v⃗‖ = v_x + v_y = 8 m/s.** Les composantes sont perpendiculaires : la valeur est l'hypoténuse, √34, jamais la somme.
:::

::: methode
**Obtenir v⃗** — Dériver x puis y, remplacer la date, calculer la valeur, donner la direction par l'angle avec i⃗. Cas limite : si v⃗ = 0⃗ à une date (rebroussement), la tangente n'est plus donnée par v⃗.
:::

::: verifie À toi
OM⃗ = (t² + 1) i⃗ − 4t j⃗. Que vaut v⃗ à t = 1,5 s, et sa valeur ?

---

v⃗ = 2t i⃗ − 4 j⃗ = 3 i⃗ − 4 j⃗ à t = 1,5 s, donc ‖v⃗‖ = √(9 + 16) = 5 m/s. La constante 1 disparaît à la dérivation.
:::

::: retenir
v⃗ = dOM⃗/dt : tangent, dans le sens du mouvement, de valeur √(v_x² + v_y²).
:::

## 🎢 Le vecteur accélération et le repère de Frenet

Un grand huit prend un virage à vitesse de valeur constante : le passager est pourtant plaqué sur le côté.
Comment mesurer une variation de v⃗ qui ne touche pas sa valeur ?

::: definition
**Vecteur accélération** — a⃗ = dv⃗/dt = d²OM⃗/dt², de coordonnées a_x = dv_x/dt et a_y = dv_y/dt, en m/s². Dans le **repère de Frenet** (M, T⃗, N⃗), T⃗ est tangent, dans le sens du mouvement, et N⃗ normal, vers le centre de courbure. Sur une trajectoire circulaire : a⃗ = a_t T⃗ + a_n N⃗ avec a_t = dv/dt et a_n = v²/r (données sans démonstration). v désigne la valeur de la vitesse ; on admet la même forme pour une courbe, r étant le **rayon de courbure** au point M.
:::

::: figure a⃗ se décompose en une composante a_t T⃗ le long de la tangente et une composante a_n N⃗ vers le centre
<svg viewBox="0 0 320 210"><title>Mobile M sur un arc de cercle : a⃗ est la somme d'une composante tangentielle et d'une composante normale dirigée vers le centre O</title><polyline points="267.8,135.1 262.6,125 256.5,115.4 249.6,106.4 241.9,98.1 233.6,90.4 224.6,83.5 215,77.4 204.9,72.2 194.5,67.8 183.6,64.4 172.6,62 161.3,60.5 150,60 138.7,60.5 127.4,62 116.4,64.4 105.5,67.8 95.1,72.2 85,77.4 75.4,83.5 66.4,90.4 58.1,98.1 50.4,106.4" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-linejoin="round"/><line x1="245.7" y1="91.2" x2="218.3" y2="150.1" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="177.5" y1="131.1" x2="218.3" y2="150.1" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="204.9" y1="72.2" x2="237.6" y2="87.4" stroke="#b45309" stroke-width="2.4"/><polygon points="245.7,91.2 235.9,91.1 239.3,83.7" fill="#b45309"/><line x1="204.9" y1="72.2" x2="181.3" y2="122.9" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="177.5,131.1 177.6,121.2 184.9,124.6" fill="#1d4ed8"/><line x1="204.9" y1="72.2" x2="216.7" y2="141.2" stroke="#0f6e56" stroke-width="3"/><polygon points="218.3,150.1 212.7,141.9 220.7,140.6" fill="#0f6e56"/><circle cx="204.9" cy="72.2" r="4.2" fill="#b91c1c"/><text x="198.9" y="62.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="259.7" y="93.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">at T⃗</text><text x="157.5" y="135.1" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">an N⃗</text><text x="230.3" y="158.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a⃗</text><circle cx="150" cy="190" r="3" fill="#0f172a"/><text x="138" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

La composante orange change la **valeur** de v⃗, la bleue change sa **direction**. Sur un cercle, l'**abscisse curviligne** s (longueur d'arc depuis un point origine) donne v = ds/dt : si a_t est constante, v = a_t t + v₀ et s = ½ a_t t² + v₀ t + s₀.

::: exemple Un mouvement plan : v⃗ = 2t i⃗ + (3 − t²) j⃗ (SI), à t = 2 s

1. v⃗ = 4 i⃗ − j⃗, donc v = √17 = 4,12 m/s. On dérive : a⃗ = 2 i⃗ − 2t j⃗ = 2 i⃗ − 4 j⃗.
2. La composante tangentielle est la projection de a⃗ sur T⃗ = v⃗/v : a_t = (v_x a_x + v_y a_y)/v = 12/√17 = 2,91 m/s².
3. Les deux composantes sont perpendiculaires : a_n² = ‖a⃗‖² − a_t² = 20 − 144/17 = 196/17, soit a_n = 3,40 m/s².
4. Rayon de courbure : r = v²/a_n = 17/3,395 = 5,01 m ✓.

:::

::: piege
**Erreur : croire que a⃗ = 0⃗ dès que v⃗ = 0⃗.** Pour x = t² − 6t, v = 2t − 6 s'annule à t = 3 s, mais a = 2 m/s². L'accélération est la **variation** de v⃗, pas v⃗ lui-même.
:::

::: propriete
**Cas particuliers** — Trajectoire rectiligne : a_n = 0. Mouvement circulaire à valeur de vitesse constante : a_t = 0 et a⃗ = (v²/r) N⃗, **centripète**, non nul. a⃗ = 0⃗ pour le seul mouvement rectiligne uniforme.
:::

::: verifie À toi
Un mobile tourne sur un cercle de rayon 0,50 m à 2,0 m/s constants. Donne a⃗.

---

a_t = 0 (valeur constante) et a_n = v²/r = 4,0/0,50 = 8,0 m/s² : a⃗ = 8,0 N⃗, dirigé vers le centre.
:::

::: retenir
a⃗ = dv⃗/dt ; a_t = dv/dt change la valeur, a_n = v²/r change la direction.
:::

## 🚶 Mouvement rectiligne uniforme : a⃗ = 0⃗

Sur un rail, le chariot A part de x = 0 à 0,60 m/s ; 1,0 s plus tard, le chariot B quitte x = 3,0 m et vient vers lui à 0,40 m/s.
Où et quand se croisent-ils ?

::: definition
**Mouvement rectiligne uniforme** — v⃗ garde direction, sens et valeur : a⃗ = 0⃗ et x = v₀ t + x₀, où v₀ est la valeur algébrique constante de la vitesse et x₀ l'abscisse à t = 0.
:::

::: figure Les deux droites x(t) de A (bleue) et de B (orange) se coupent au point de rencontre R
<svg viewBox="0 0 350 210"><title>Positions x(t) des chariots A et B : les deux droites se coupent au point R</title><line x1="45" y1="185" x2="331" y2="185" stroke="#0f172a" stroke-width="2"/><polygon points="340,185 331,189.1 331,180.9" fill="#0f172a"/><line x1="45" y1="185" x2="45" y2="23" stroke="#0f172a" stroke-width="2"/><polygon points="45,14 49,23 41,23" fill="#0f172a"/><text x="328" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="72" y="16" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><line x1="100" y1="185" x2="100" y2="189" stroke="#0f172a" stroke-width="1.6"/><text x="100" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="155" y1="185" x2="155" y2="189" stroke="#0f172a" stroke-width="1.6"/><text x="155" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="210" y1="185" x2="210" y2="189" stroke="#0f172a" stroke-width="1.6"/><text x="210" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="265" y1="185" x2="265" y2="189" stroke="#0f172a" stroke-width="1.6"/><text x="265" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="320" y1="185" x2="320" y2="189" stroke="#0f172a" stroke-width="1.6"/><text x="320" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="41" y1="137" x2="45" y2="137" stroke="#0f172a" stroke-width="1.6"/><text x="34" y="141" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="41" y1="89" x2="45" y2="89" stroke="#0f172a" stroke-width="1.6"/><text x="34" y="93" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="41" y1="41" x2="45" y2="41" stroke="#0f172a" stroke-width="1.6"/><text x="34" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><polyline points="45,185 309,46.8" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><polyline points="100,41 309,114" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round"/><line x1="232" y1="185" x2="232" y2="87.1" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="45" y1="87.1" x2="232" y2="87.1" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="232" cy="87.1" r="4.2" fill="#b91c1c"/><text x="314.5" y="45.8" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="314.5" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="232" y="77.1" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text></svg>
:::

La pente de chaque droite est sa vitesse ; la rencontre est le point commun R.

::: exemple Rencontre des chariots

1. Même origine et même axe pour les deux : x_A = 0,60 t.
2. B part à t = 1,0 s, vers les x négatifs : x_B = 3,0 − 0,40 (t − 1,0), pour t ⩾ 1,0 s.
3. La rencontre impose x_A = x_B : 0,60 t = 3,4 − 0,40 t, donc t = 3,4 s.
4. x = 0,60 × 3,4 = 2,04 m ; contrôle avec B : 3,0 − 0,40 × 2,4 = 2,04 m ✓.

:::

::: piege
**Erreur : écrire x_B = 3,0 − 0,40 t.** Cela fait partir B à t = 0, alors que son horloge commence à t = 1,0 s : il faut (t − 1,0).
:::

::: methode
**Deux mobiles** — Un même repère, une même origine des temps, une loi x(t) par mobile, puis x_A = x_B. Cas limite : mêmes vitesses et positions différentes, les droites sont parallèles, pas de rencontre.
:::

::: verifie À toi
A part de x = 0 à 2,0 m/s ; au même instant, B part de x = 6,0 m dans le même sens à 0,50 m/s. Quand A rattrape-t-il B ?

---

2,0 t = 6,0 + 0,50 t donne 1,5 t = 6,0, soit t = 4,0 s, à x = 8,0 m : l'écart de 6,0 m se réduit de 1,5 m par seconde.
:::

::: retenir
MRU : a⃗ = 0⃗ et x = v₀ t + x₀ ; pour deux mobiles, on égale les abscisses.
:::

## 📈 Mouvement rectiligne uniformément varié

Une luge lancée à 18 m/s ralentit de 3 m/s à chaque seconde.
Sur quelle distance va-t-elle s'arrêter, et peut-on le savoir sans connaître la date ?

::: definition
**Mouvement rectiligne uniformément varié (MRUV)** — a⃗ est constant et colinéaire à la trajectoire. En primitivant a, puis v, avec les conditions initiales :
v = a t + v₀ et x = ½ a t² + v₀ t + x₀.
:::

En éliminant t = (v − v₀)/a entre ces deux lois (a ≠ 0), on obtient, entre deux positions 1 et 2 :
v₂² − v₁² = 2a (x₂ − x₁).

::: figure Positions d'un chariot à intervalles de 50 ms (valeur d'illustration) : les écarts augmentent d'une quantité constante
<svg viewBox="0 0 192 112"><title>Quatre positions M0 à M3 séparées de 1,0 puis 1,5 puis 2,0 cm</title><line x1="20" y1="50" x2="163" y2="50" stroke="#94a3b8" stroke-width="1.4"/><polygon points="172,50 163,54 163,46" fill="#94a3b8"/><circle cx="25" cy="50" r="4.5" fill="#0f6e56"/><text x="25" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M0</text><circle cx="51" cy="50" r="4.5" fill="#0f6e56"/><text x="51" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M1</text><circle cx="90" cy="50" r="4.5" fill="#0f6e56"/><text x="90" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M2</text><circle cx="142" cy="50" r="4.5" fill="#0f6e56"/><text x="142" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M3</text><line x1="25" y1="66" x2="51" y2="66" stroke="#b45309" stroke-width="1.4"/><line x1="25" y1="60" x2="25" y2="72" stroke="#b45309" stroke-width="1.4"/><line x1="51" y1="60" x2="51" y2="72" stroke="#b45309" stroke-width="1.4"/><text x="38" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="51" y1="66" x2="90" y2="66" stroke="#b45309" stroke-width="1.4"/><line x1="51" y1="60" x2="51" y2="72" stroke="#b45309" stroke-width="1.4"/><line x1="90" y1="60" x2="90" y2="72" stroke="#b45309" stroke-width="1.4"/><text x="70.5" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text><line x1="90" y1="66" x2="142" y2="66" stroke="#b45309" stroke-width="1.4"/><line x1="90" y1="60" x2="90" y2="72" stroke="#b45309" stroke-width="1.4"/><line x1="142" y1="60" x2="142" y2="72" stroke="#b45309" stroke-width="1.4"/><text x="116" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0</text><text x="83.5" y="104" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">distances en cm</text></svg>
:::

Sur des positions prises à intervalles réguliers τ, la distance parcourue pendant un intervalle vaut v τ + ½ a τ², v étant la vitesse au début. D'un intervalle au suivant, v augmente de a τ : les distances successives augmentent donc de a τ². Ici 0,5 cm = a × (0,050)², soit a = 2,0 m/s². De plus, le graphe de v² en fonction de x est une **droite** de pente 2a.

::: exemple La luge (axe dans le sens du départ, x₀ = 0)

1. a = −3 m/s² (la valeur diminue) et v₀ = 18 m/s, donc v = 18 − 3t et x = 18t − 1,5 t².
2. L'arrêt a lieu quand v = 0 : t = 6,0 s, et x = 108 − 54 = 54 m.
3. Sans la date : 0 − 18² = 2 × (−3) × d, donc d = 324/6 = 54 m ✓.

:::

::: piege
**Erreur : conclure « retardé » parce que a < 0.** Le signe de a dépend de l'axe choisi. Si v < 0 aussi, a⃗ et v⃗ ont le même sens et le mouvement est accéléré.
:::

::: propriete
**Accéléré ou retardé ?** — Accéléré si a⃗·v⃗ > 0, retardé si a⃗·v⃗ < 0. Cas limite : départ du repos (v₀ = 0), x = x₀ + ½ a t² et v² = 2a (x − x₀).
:::

::: verifie À toi
v = 8 − 2t (m/s). À t = 5 s, accéléré ou retardé ?

---

v = −2 m/s et a = −2 m/s² : a⃗ et v⃗ ont le même sens (a⃗·v⃗ > 0), le mouvement est accéléré, bien que a soit négative.
:::

::: retenir
MRUV : v = a t + v₀, x = ½ a t² + v₀ t + x₀, v₂² − v₁² = 2a Δx ; c'est a⃗·v⃗ qui dit accéléré ou retardé.
:::

## 🌊 Mouvement rectiligne sinusoïdal : l'élongation

L'aiguille d'une machine à coudre monte et descend autour d'une position moyenne, en revenant toujours au même point après la même durée.
Comment écrire sa position à toute date ?

::: definition
**Mouvement rectiligne sinusoïdal** — x(t) = Xm sin(ω t + φx), avec l'**amplitude** Xm > 0 (en m), la **pulsation** ω = 2π/T = 2π N (rad/s), la **période** T (s), la **fréquence** N = 1/T (Hz) et la **phase initiale** φx (rad).
:::

::: figure La courbe x(t) part de 3 cm en descendant, oscille entre ±6 cm et se répète toutes les 0,5 s
<svg viewBox="0 0 350 200"><title>Courbe x(t) partant de 3 cm en descendant, entre 6 cm et −6 cm, et se répétant toutes les 0,5 s</title><line x1="50" y1="100" x2="326" y2="100" stroke="#0f172a" stroke-width="2"/><polygon points="335,100 326,104 326,96" fill="#0f172a"/><line x1="50" y1="190" x2="50" y2="21" stroke="#0f172a" stroke-width="2"/><polygon points="50,12 54,21 46,21" fill="#0f172a"/><text x="335" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="80" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><line x1="50" y1="28" x2="325" y2="28" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="40" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="50" y1="64" x2="325" y2="64" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="40" y="68" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="50" y1="172" x2="325" y2="172" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="40" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−6</text><polyline points="50,64 51.6,68 53.3,72.1 55,76.3 56.6,80.6 58.2,85 59.9,89.5 61.5,94 63.2,98.5 64.8,103 66.5,107.5 68.2,112 69.8,116.4 71.5,120.8 73.1,125.1 74.8,129.3 76.4,133.4 78,137.3 79.7,141.1 81.3,144.7 83,148.2 84.7,151.4 86.3,154.5 88,157.4 89.6,160 91.2,162.4 92.9,164.5 94.6,166.4 96.2,168 97.8,169.3 99.5,170.4 101.2,171.2 102.8,171.7 104.5,172 106.1,171.9 107.8,171.6 109.4,171 111,170.1 112.7,168.9 114.4,167.5 116,165.8 117.7,163.8 119.3,161.6 121,159.1 122.6,156.4 124.2,153.5 125.9,150.4 127.6,147 129.2,143.5 130.8,139.8 132.5,136 134.2,132 135.8,127.9 137.4,123.7 139.1,119.4 140.8,115 142.4,110.5 144.1,106 145.7,101.5 147.3,97 149,92.5 150.6,88 152.3,83.6 153.9,79.2 155.6,74.9 157.2,70.7 158.9,66.6 160.6,62.7 162.2,58.9 163.9,55.3 165.5,51.8 167.1,48.6 168.8,45.5 170.4,42.6 172.1,40 173.8,37.6 175.4,35.5 177.1,33.6 178.7,32 180.3,30.7 182,29.6 183.7,28.8 185.3,28.3 187,28 188.6,28.1 190.2,28.4 191.9,29 193.6,29.9 195.2,31.1 196.8,32.5 198.5,34.2 200.2,36.2 201.8,38.4 203.5,40.9 205.1,43.6 206.8,46.5 208.4,49.6 210,53 211.7,56.5 213.3,60.2 215,64 216.7,68 218.3,72.1 220,76.3 221.6,80.6 223.2,85 224.9,89.5 226.6,94 228.2,98.5 229.9,103 231.5,107.5 233.2,112 234.8,116.4 236.5,120.8 238.1,125.1 239.8,129.3 241.4,133.4 243,137.3 244.7,141.1 246.3,144.7 248,148.2 249.7,151.4 251.3,154.5 252.9,157.4 254.6,160 256.2,162.4 257.9,164.5 259.6,166.4 261.2,168 262.9,169.3 264.5,170.4 266.1,171.2 267.8,171.7 269.5,172 271.1,171.9 272.8,171.6 274.4,171 276.1,170.1 277.7,168.9 279.4,167.5 281,165.8 282.6,163.8 284.3,161.6 285.9,159.1 287.6,156.4 289.2,153.5 290.9,150.4 292.5,147 294.2,143.5 295.9,139.8 297.5,136 299.1,132 300.8,127.9 302.5,123.7 304.1,119.4 305.8,115 307.4,110.5 309.1,106 310.7,101.5 312.4,97 314,92.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="50" cy="64" r="4.2" fill="#b91c1c"/><line x1="215" y1="64" x2="215" y2="100" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="215" cy="64" r="4.2" fill="#b91c1c"/><text x="215" y="115" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text></svg>
:::

La hauteur maximale est Xm, la durée d'un motif est T, le départ (ordonnée et pente) donne φx.

::: exemple Équation à partir du graphe (Xm = 6 cm, T = 0,50 s, x(0) = 3 cm, x décroît)

1. ω = 2π/T = 4π rad/s.
2. À t = 0 : sin φx = x(0)/Xm = 0,5, donc φx = π/6 ou 5π/6.
3. La vitesse v(0) a le signe de cos φx ; x décroît, donc cos φx < 0 : on garde φx = 5π/6.
4. x = 6 sin(4π t + 5π/6) (cm). Contrôle : x(0) = 6 × 0,5 = 3 cm ✓.

:::

::: piege
**Erreur : prendre φx = π/6 sans regarder la pente.** Les deux angles donnent le même x(0) ; seul le signe de la vitesse les départage.
:::

::: methode
**Trouver φx** — sin φx = x(0)/Xm, puis le signe de cos φx est celui de v(0). Cas limites : départ en Xm, φx = π/2 ; départ en O dans le sens positif, φx = 0.
:::

::: verifie À toi
Xm = 2 cm, et à t = 0 le mobile est en −Xm. Que vaut φx ?

---

sin φx = −1, donc φx = −π/2 (ou 3π/2) : à 2π près, un seul angle a un sinus égal à −1. La vitesse initiale est nulle, il n'y a rien à départager.
:::

::: retenir
x = Xm sin(ω t + φx) : Xm lu sur l'axe, ω = 2π/T, φx fixée par x(0) et le signe de v(0).
:::

## 🔁 Vitesse, accélération et équation différentielle

Une caméra suit l'aiguille : elle est immobile aux deux bouts de sa course et file au milieu.
Comment v et a dépendent-elles de la position ?

::: definition
**Vitesse et accélération** — En dérivant x : v = ω Xm cos(ω t + φx) = Vm sin(ω t + φv) avec Vm = ω Xm et φv = φx + π/2. En dérivant v : a = −ω² Xm sin(ω t + φx) = −ω² x, soit :
d²x/dt² + ω² x = 0.
:::

::: figure Sur une période (φx = 0) : quand x est maximale, v est nulle et a est minimale
<svg viewBox="0 0 340 218"><title>x, v et a sur une période, avec φx = 0 : à t = T/4, x est maximale, v est nulle et a est minimale</title><line x1="40" y1="40" x2="316" y2="40" stroke="#94a3b8" stroke-width="1.2"/><polygon points="325,40 316,44 316,36" fill="#94a3b8"/><line x1="40" y1="12" x2="40" y2="68" stroke="#0f172a" stroke-width="1.6"/><polyline points="40,40 43.2,38.1 46.5,36.2 49.8,34.4 53,32.6 56.2,30.8 59.5,29.1 62.8,27.5 66,25.9 69.2,24.4 72.5,23 75.8,21.8 79,20.6 82.2,19.5 85.5,18.6 88.8,17.8 92,17.2 95.2,16.7 98.5,16.3 101.8,16.1 105,16 108.2,16.1 111.5,16.3 114.8,16.7 118,17.2 121.2,17.8 124.5,18.6 127.8,19.5 131,20.6 134.2,21.8 137.5,23 140.8,24.4 144,25.9 147.2,27.5 150.5,29.1 153.8,30.8 157,32.6 160.2,34.4 163.5,36.2 166.8,38.1 170,40 173.2,41.9 176.5,43.8 179.8,45.6 183,47.4 186.2,49.2 189.5,50.9 192.8,52.5 196,54.1 199.2,55.6 202.5,57 205.8,58.2 209,59.4 212.2,60.5 215.5,61.4 218.8,62.2 222,62.8 225.2,63.3 228.5,63.7 231.8,63.9 235,64 238.2,63.9 241.5,63.7 244.8,63.3 248,62.8 251.2,62.2 254.5,61.4 257.8,60.5 261,59.4 264.2,58.2 267.5,57 270.8,55.6 274,54.1 277.2,52.5 280.5,50.9 283.8,49.2 287,47.4 290.2,45.6 293.5,43.8 296.8,41.9 300,40" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><text x="22" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="40" y1="105" x2="316" y2="105" stroke="#94a3b8" stroke-width="1.2"/><polygon points="325,105 316,109 316,101" fill="#94a3b8"/><line x1="40" y1="77" x2="40" y2="133" stroke="#0f172a" stroke-width="1.6"/><polyline points="40,81 43.2,81.1 46.5,81.3 49.8,81.7 53,82.2 56.2,82.8 59.5,83.6 62.8,84.5 66,85.6 69.2,86.8 72.5,88 75.8,89.4 79,90.9 82.2,92.5 85.5,94.1 88.8,95.8 92,97.6 95.2,99.4 98.5,101.2 101.8,103.1 105,105 108.2,106.9 111.5,108.8 114.8,110.6 118,112.4 121.2,114.2 124.5,115.9 127.8,117.5 131,119.1 134.2,120.6 137.5,122 140.8,123.2 144,124.4 147.2,125.5 150.5,126.4 153.8,127.2 157,127.8 160.2,128.3 163.5,128.7 166.8,128.9 170,129 173.2,128.9 176.5,128.7 179.8,128.3 183,127.8 186.2,127.2 189.5,126.4 192.8,125.5 196,124.4 199.2,123.2 202.5,122 205.8,120.6 209,119.1 212.2,117.5 215.5,115.9 218.8,114.2 222,112.4 225.2,110.6 228.5,108.8 231.8,106.9 235,105 238.2,103.1 241.5,101.2 244.8,99.4 248,97.6 251.2,95.8 254.5,94.1 257.8,92.5 261,90.9 264.2,89.4 267.5,88 270.8,86.8 274,85.6 277.2,84.5 280.5,83.6 283.8,82.8 287,82.2 290.2,81.7 293.5,81.3 296.8,81.1 300,81" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><text x="22" y="109" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="40" y1="170" x2="316" y2="170" stroke="#94a3b8" stroke-width="1.2"/><polygon points="325,170 316,174.1 316,165.9" fill="#94a3b8"/><line x1="40" y1="142" x2="40" y2="198" stroke="#0f172a" stroke-width="1.6"/><polyline points="40,170 43.2,171.9 46.5,173.8 49.8,175.6 53,177.4 56.2,179.2 59.5,180.9 62.8,182.5 66,184.1 69.2,185.6 72.5,187 75.8,188.2 79,189.4 82.2,190.5 85.5,191.4 88.8,192.2 92,192.8 95.2,193.3 98.5,193.7 101.8,193.9 105,194 108.2,193.9 111.5,193.7 114.8,193.3 118,192.8 121.2,192.2 124.5,191.4 127.8,190.5 131,189.4 134.2,188.2 137.5,187 140.8,185.6 144,184.1 147.2,182.5 150.5,180.9 153.8,179.2 157,177.4 160.2,175.6 163.5,173.8 166.8,171.9 170,170 173.2,168.1 176.5,166.2 179.8,164.4 183,162.6 186.2,160.8 189.5,159.1 192.8,157.5 196,155.9 199.2,154.4 202.5,153 205.8,151.8 209,150.6 212.2,149.5 215.5,148.6 218.8,147.8 222,147.2 225.2,146.7 228.5,146.3 231.8,146.1 235,146 238.2,146.1 241.5,146.3 244.8,146.7 248,147.2 251.2,147.8 254.5,148.6 257.8,149.5 261,150.6 264.2,151.8 267.5,153 270.8,154.4 274,155.9 277.2,157.5 280.5,159.1 283.8,160.8 287,162.6 290.2,164.4 293.5,166.2 296.8,168.1 300,170" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round"/><text x="22" y="174" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="105" y1="10" x2="105" y2="200" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><text x="105" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T/4</text><line x1="300" y1="10" x2="300" y2="200" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><text x="300" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="320" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text></svg>
:::

La droite pointillée, à t = T/4, montre x au maximum, v nulle et a au minimum : a a le signe opposé à x.

Avec x = Xm sin θ et v/ω = Xm cos θ, la relation cos² θ + sin² θ = 1 donne : v²/ω² + x² = Xm².

::: exemple Deux mesures suffisent : en x = 6,0 cm, v = 0,40 m/s ; en x = 8,0 cm, v = 0,30 m/s (en valeurs absolues)

1. On écrit la relation deux fois et on soustrait, pour éliminer Xm : (v₁² − v₂²)/ω² = x₂² − x₁².
2. ω² = (0,16 − 0,09)/(0,0064 − 0,0036) = 25, soit ω = 5,0 rad/s.
3. Xm² = x₁² + v₁²/ω² = 0,0036 + 0,0064 = 0,0100, soit Xm = 10 cm ✓.
4. Extrêmes : Vm = ω Xm = 0,50 m/s et |a|max = ω² Xm = 2,5 m/s².

:::

::: piege
**Erreur : placer la vitesse maximale aux extrémités.** Aux extrémités le mobile rebrousse chemin (v = 0) et |a| = ω² Xm ; en O, a = 0 et |v| = Vm.
:::

::: propriete
**Ce qui est en phase** — v est en quadrature avec x (φv = φx + π/2) ; a est en **opposition** avec x (φa = φx + π). Cas limite : à x = 0, a = 0 alors que |v| est maximale.
:::

::: verifie À toi
Un mobile a ω = 10 rad/s et x = −0,02 m. Que vaut a ?

---

a = −ω² x = −100 × (−0,02) = +2 m/s² : a est toujours dirigée vers O.
:::

::: retenir
a = −ω² x, v²/ω² + x² = Xm², Vm = ω Xm.
:::

> 🏆 Tu sais maintenant dériver, primitiver et lire un mouvement. Le chapitre suivant demandera d'où vient a⃗.
