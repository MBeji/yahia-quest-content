# 🛰️ Cinématique de translation : généralités

> 💡 «Un jeu vidéo, un drone ou un bras de robot recalculent sans cesse trois choses : la position, la vitesse et l'accélération.»

La **cinématique** décrit les mouvements sans chercher leurs causes (les forces viennent plus tard). Ce chapitre donne le langage commun à tous les mouvements : repère, position, vitesse, accélération. Prérequis : projeter un vecteur sur deux axes, le théorème de Pythagore, dériver un polynôme.

## 🧭 Repère et trajectoire

La nuit, un vélo roule en ligne droite avec une petite lampe fixée sur la valve d'une roue.
Un piéton arrêté et un observateur placé sur l'axe de la roue voient-ils la même courbe ?

::: definition
**Trajectoire** — La trajectoire d'un point matériel (un corps assimilé à un point) est l'ensemble des positions successives qu'il occupe, **par rapport à un repère d'espace donné**. Décrire un mouvement demande un repère d'espace R(O, i⃗, j⃗, k⃗), lié au référentiel choisi (le sol, un wagon, une roue), et un repère de temps (une origine des dates et une horloge).
:::

::: figure La même valve, vue (a) par rapport au sol et (b) par rapport au moyeu de la roue
<svg viewBox="0 0 340 196"><title>La valve d une roue : cycloïde par rapport au sol, cercle par rapport au moyeu</title><line x1="10" y1="72" x2="330" y2="72" stroke="#94a3b8" stroke-width="1.6"/><polyline points="18,72 18,71.9 18,71.5 18.1,70.8 18.3,69.9 18.6,68.8 19,67.4 19.5,65.8 20.3,64.1 21.2,62.1 22.3,60 23.7,57.8 25.3,55.4 27.2,53 29.3,50.5 31.7,48 34.3,45.5 37.3,43 40.4,40.6 43.8,38.2 47.5,36 51.4,33.9 55.5,31.9 59.7,30.2 64.2,28.6 68.8,27.2 73.6,26.1 78.4,25.2 83.4,24.5 88.4,24.1 93.4,24 98.4,24.1 103.4,24.5 108.4,25.2 113.2,26.1 118,27.2 122.6,28.6 127.1,30.2 131.3,31.9 135.4,33.9 139.3,36 143,38.2 146.4,40.6 149.5,43 152.5,45.5 155.1,48 157.5,50.5 159.6,53 161.5,55.4 163.1,57.8 164.4,60 165.6,62.1 166.5,64.1 167.3,65.8 167.8,67.4 168.2,68.8 168.5,69.9 168.7,70.8 168.8,71.5 168.8,71.9 168.8,72 168.8,71.9 168.8,71.5 168.9,70.8 169.1,69.9 169.4,68.8 169.8,67.4 170.3,65.8 171.1,64.1 172,62.1 173.1,60 174.5,57.8 176.1,55.4 178,53 180.1,50.5 182.5,48 185.1,45.5 188,43 191.2,40.6 194.6,38.2 198.3,36 202.2,33.9 206.3,31.9 210.5,30.2 215,28.6 219.6,27.2 224.4,26.1 229.2,25.2 234.2,24.5 239.2,24.1 244.2,24 249.2,24.1 254.2,24.5 259.2,25.2 264,26.1 268.8,27.2 273.4,28.6 277.8,30.2 282.1,31.9 286.2,33.9 290.1,36 293.8,38.2 297.2,40.6 300.3,43 303.2,45.5 305.9,48 308.3,50.5 310.4,53 312.3,55.4 313.9,57.8 315.2,60 316.4,62.1 317.3,64.1 318.1,65.8 318.6,67.4 319,68.8 319.3,69.9 319.5,70.8 319.6,71.5 319.6,71.9 319.6,72" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="93.4" cy="48" r="24" fill="none" stroke="#94a3b8" stroke-width="1.4"/><circle cx="93.4" cy="24" r="4.2" fill="#c2410c"/><circle cx="93.4" cy="48" r="3" fill="#0f172a"/><text x="170" y="95" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) repère lié au sol</text><circle cx="170" cy="142" r="24" fill="none" stroke="#0f6e56" stroke-width="2.2"/><circle cx="170" cy="142" r="3" fill="#0f172a"/><line x1="170" y1="142" x2="170" y2="118" stroke="#94a3b8" stroke-width="1.4"/><circle cx="170" cy="118" r="4.2" fill="#c2410c"/><text x="170" y="188" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) repère lié au moyeu</text><text x="93.4" y="16" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">valve</text></svg>
:::

Sur la figure, l'arche (a) est appelée **cycloïde** ; le cercle (b) est centré sur le moyeu, c'est-à-dire sur l'axe de la roue.

::: exemple Deux descriptions d'une même valve

Valeur d'illustration : la valve est à 30 cm de l'axe et tout au bord de la roue, qui roule sans glisser.

1. Par rapport au moyeu, la distance de la valve à l'axe est constante : la trajectoire est un cercle de rayon 30 cm.
2. Par rapport au sol, l'axe avance pendant que la valve tourne autour de lui : la courbe est une cycloïde.
3. Entre deux contacts de la valve avec le sol, la roue fait un tour : le vélo avance de 2π × 0,30 ≈ 1,9 m, largeur d'une arche.

:::

::: piege
**Erreur : parler de « la » trajectoire d'un corps sans dire par rapport à quoi.** On pense au sol sans le dire. La valve décrit un cercle pour le moyeu et une cycloïde pour le sol : les deux réponses sont justes, chacune dans son repère.
:::

::: propriete
**Relativité du mouvement** — Repos, mouvement et trajectoire dépendent du repère. Cas limite : le centre de la roue est immobile dans le repère lié au moyeu, mais il avance par rapport au sol.
:::

::: verifie À toi : le centre de la roue
Quelle est la trajectoire du centre de la roue par rapport au sol, si la route est horizontale et droite ?

---

Le centre reste à 30 cm au-dessus de la route pendant que le vélo avance : sa trajectoire est une droite horizontale.
:::

::: retenir
Avant de décrire un mouvement, on précise le repère d'espace et le repère de temps.
:::

## 📍 Vecteur position et lois horaires

La tête d'une table traçante se déplace au-dessus d'une feuille. Le programme qui la pilote connaît à chaque date deux nombres : son x et son y.
Comment en déduire la figure qu'elle dessine ?

::: definition
**Vecteur position** — Dans le repère R(O, i⃗, j⃗), le point M de coordonnées x et y est repéré par :

$$ OM⃗ = x i⃗ + y j⃗ $$

Les fonctions x(t) et y(t) sont les **lois horaires** (ou équations horaires). En éliminant t entre elles, on obtient l'**équation cartésienne** y = h(x) de la trajectoire.
:::

::: figure La trajectoire x = 4t − 2, y = 2t² pour t ≥ 0, et le vecteur position OM⃗ du point M à t = 1,5 s
<svg viewBox="0 0 310 212"><title>Trajectoire parabolique d un point et son vecteur position OM</title><line x1="30" y1="190" x2="254" y2="190" stroke="#0f172a" stroke-width="1.6"/><polygon points="262,190 254,193.4 254,186.6" fill="#0f172a"/><line x1="90" y1="200" x2="90" y2="20" stroke="#0f172a" stroke-width="1.6"/><polygon points="90,12 93.4,20 86.6,20" fill="#0f172a"/><polyline points="54,190 56.6,190 59.3,189.8 61.9,189.6 64.6,189.2 67.2,188.8 69.8,188.3 72.5,187.6 75.1,186.9 77.8,186.1 80.4,185.2 83,184.1 85.7,183 88.3,181.8 91,180.5 93.6,179.1 96.2,177.6 98.9,176 101.5,174.3 104.2,172.5 106.8,170.6 109.4,168.7 112.1,166.6 114.7,164.4 117.4,162.1 120,159.8 122.6,157.3 125.3,154.7 127.9,152.1 130.6,149.3 133.2,146.4 135.8,143.5 138.5,140.4 141.1,137.3 143.8,134 146.4,130.7 149,127.3 151.7,123.7 154.3,120.1 157,116.4 159.6,112.6 162.2,108.6 164.9,104.6 167.5,100.5 170.2,96.3 172.8,92 175.4,87.6 178.1,83.1 180.7,78.5 183.4,73.8 186,69 188.6,64.1 191.3,59.1 193.9,54 196.6,48.9 199.2,43.6 201.8,38.2 204.5,32.7 207.1,27.2 209.8,21.5 212.4,15.8" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><line x1="162" y1="109" x2="162" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="90" y1="109" x2="162" y2="109" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="90" y1="190" x2="156" y2="115.7" stroke="#c2410c" stroke-width="2.6"/><polygon points="162,109 158.8,118.2 153.2,113.2" fill="#c2410c"/><line x1="90" y1="190" x2="101" y2="190" stroke="#1d4ed8" stroke-width="3"/><polygon points="108,190 101,192.9 101,187.1" fill="#1d4ed8"/><line x1="90" y1="190" x2="90" y2="179" stroke="#1d4ed8" stroke-width="3"/><polygon points="90,172 92.9,179 87.1,179" fill="#1d4ed8"/><circle cx="162" cy="109" r="4.2" fill="#c2410c"/><circle cx="54" cy="190" r="4.2" fill="#0f6e56"/><text x="174" y="113" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="54" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t = 0</text><text x="102" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="81" y="183" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><text x="81" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="162" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="81" y="113" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,5</text><text x="268" y="194" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="112" y="16" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y (m)</text><text x="130" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OM</text></svg>
:::

Sur la figure, OM⃗ part de l'origine et aboutit à M : ses coordonnées sont x = 4 m et y = 4,5 m.

::: exemple De la date à la courbe

Valeurs d'illustration : x = 4t − 2 et y = 2t² (en m, t en s, t ≥ 0).

1. À t = 1,5 s : x = 4 × 1,5 − 2 = 4 et y = 2 × 1,5² = 4,5, donc OM⃗ = 4 i⃗ + 4,5 j⃗.
2. La distance à l'origine est la valeur de OM⃗ : √(4² + 4,5²) ≈ 6,0 m, par le théorème de Pythagore.
3. On isole la date dans la loi la plus simple : t = (x + 2)/4.
4. On reporte dans y(t) : y = (x + 2)²/8, une parabole. Comme t ≥ 0, on n'en parcourt que la partie x ≥ −2.

:::

::: piege
**Erreur : oublier que les dates limitent la trajectoire.** L'équation y = (x + 2)²/8 existe pour tout x, mais le mobile part de x = −2 à t = 0 et ne parcourt jamais la partie x < −2.
:::

::: propriete
**Sur une droite ou dans un plan** — Sur une droite, un seul axe suffit : OM⃗ = x i⃗. Dans un plan, il en faut deux. Cas limite : si x(t) est constante, on ne peut pas isoler t à partir de x ; la trajectoire est portée par la droite verticale x = constante.
:::

::: verifie À toi : une coordonnée constante
Un point a pour lois horaires x = 5 et y = 3t − 6 (en m et s, t ≥ 0). Quelle est sa trajectoire, et à quelle date coupe-t-il l'axe (O, i⃗) ?

---

x reste égal à 5 : le point monte sur la droite verticale x = 5, à partir de (5 ; −6). Il coupe (O, i⃗) quand y = 0, soit t = 2 s.
:::

::: retenir
OM⃗ = x i⃗ + y j⃗ ; on élimine t entre x(t) et y(t) pour avoir la trajectoire, sans oublier les dates permises.
:::

## 📏 L'abscisse curviligne

Un coureur est repéré le long d'une piste courbe par la distance qu'il a parcourue depuis la ligne de départ, et non par x et y.
Comment transformer cette idée en une coordonnée précise, qui distingue l'avant et l'arrière ?

::: definition
**Abscisse curviligne** — Sur la trajectoire, on choisit une origine O0 et un sens positif. L'**abscisse curviligne** s du point M est la valeur algébrique de l'arc O0M, en mètres : positive si, depuis O0, on atteint M dans le sens positif, négative dans l'autre sens. Sur un cercle de rayon R et de centre O, avec θ l'angle (OO0⃗, OM⃗) en **radians** :

$$ s = R θ $$
:::

::: figure L'arc O0M de longueur s, l'angle θ au centre et le sens positif choisi
<svg viewBox="0 0 300 215"><title>Abscisse curviligne s du point M sur un cercle de centre O et de rayon R</title><circle cx="150" cy="115" r="85" fill="none" stroke="#94a3b8" stroke-width="1.6"/><polyline points="235,115 234.9,112 234.8,109.1 234.5,106.1 234.2,103.2 233.7,100.2 233.1,97.3 232.5,94.4 231.7,91.6 230.8,88.7 229.9,85.9 228.8,83.2 227.7,80.4 226.4,77.7 225.1,75.1 223.6,72.5 222.1,70 220.5,67.5 218.8,65 217,62.7 215.1,60.4 213.2,58.1 211.1,56 209,53.9 206.9,51.8 204.6,49.9 202.3,48 200,46.2 197.5,44.5 195,42.9 192.5,41.4 189.9,39.9 187.3,38.6 184.6,37.3 181.8,36.2 179.1,35.1" fill="none" stroke="#0f6e56" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="115" x2="235" y2="115" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="115" x2="179.1" y2="35.1" stroke="#0f172a" stroke-width="1.4"/><polyline points="174,115 173.9,112.9 173.6,110.8 173.2,108.8 172.6,106.8 171.8,104.9 170.8,103 169.7,101.2 168.4,99.6 167,98 165.4,96.6 163.8,95.3 162,94.2 160.1,93.2 158.2,92.4" fill="none" stroke="#c2410c" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><text x="181.1" y="93.2" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="235" cy="115" r="4.2" fill="#0f172a"/><circle cx="179.1" cy="35.1" r="4.2" fill="#c2410c"/><circle cx="150" cy="115" r="3" fill="#0f172a"/><text x="251" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O0</text><text x="187.1" y="27.1" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="139" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="236.4" y="58.9" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="190" y="130" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><polyline points="141.4,16.4 134.5,17.2 127.7,18.5 121.1,20.3 114.5,22.6 108.2,25.3 102,28.4 96.1,32 90.4,35.9 85.1,40.3 80,45" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="80" y1="45" x2="76.8" y2="48.6" stroke="#0f172a" stroke-width="1.6"/><polygon points="70.9,55.4 74,46.1 79.7,51.1" fill="#0f172a"/><text x="74.4" y="31" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text></svg>
:::

Sur la figure, l'arc épais va de O0 à M dans le sens positif : s est positif.

::: exemple Sur un rond-point

Valeurs d'illustration : un piéton suit un rond-point de rayon R = 20 m ; θ augmente de π/6 à 3π/4.

1. Au départ : s1 = R θ1 = 20 × π/6 ≈ 10,5 m.
2. À l'arrivée : s2 = 20 × 3π/4 ≈ 47,1 m.
3. L'arc parcouru vaut s2 − s1 = 20 × (3π/4 − π/6) ≈ 36,7 m ; il est positif car le piéton avance dans le sens positif.

:::

::: piege
**Erreur : garder les degrés dans s = R θ.** La relation suppose θ en radians. Pour un quart de tour sur R = 20 m, l'arc est 20 × π/2 ≈ 31 m ; écrire 20 × 90 donnerait 1 800 m, bien plus que le tour complet.
:::

::: propriete
**Ce que dit le signe** — s repère une position, pas une distance parcourue : si le mobile repart dans le sens négatif, s diminue. Cas limite : en O0, s = 0.
:::

::: verifie À toi : retrouver l'angle
Sur le rond-point de rayon 20 m, un point a pour abscisse curviligne s = −31,4 m. Que vaut θ ?

---

θ = s/R = −31,4 / 20 ≈ −1,57 rad, soit −π/2 : un quart de tour depuis O0, dans le sens contraire au sens positif.
:::

::: retenir
s = arc O0M, valeur algébrique en m ; sur un cercle, s = R θ avec θ en radians.
:::

## 🎡 Le mouvement de translation

Dans une grande roue, la roue tourne, mais chaque cabine reste droite : son plancher ne s'incline jamais.
La cabine tourne-t-elle, elle aussi ?

::: definition
**Translation** — Un solide est en mouvement de **translation** si tout segment joignant deux de ses points garde la même direction pendant le mouvement. La translation est **rectiligne** si ses points décrivent des droites (ascenseur), **circulaire** s'ils décrivent des cercles de même rayon (cabine de grande roue).
:::

::: figure Trois positions d'une cabine : le segment AB reste horizontal ; A et B décrivent deux cercles de même rayon, décalés (tirets)
<svg viewBox="0 0 340 215"><title>Trois positions d une cabine de grande roue : le plancher AB reste horizontal, A et B décrivent deux cercles de même rayon</title><circle cx="170" cy="95" r="66" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="170" cy="95" r="4.2" fill="#0f172a"/><circle cx="156" cy="125" r="66" fill="none" stroke="#0f6e56" stroke-width="1.3" stroke-dasharray="5 4"/><circle cx="184" cy="125" r="66" fill="none" stroke="#c2410c" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="170" y1="95" x2="170" y2="29" stroke="#94a3b8" stroke-width="1.2"/><circle cx="170" cy="29" r="3" fill="#0f172a"/><line x1="170" y1="29" x2="156" y2="41" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="29" x2="184" y2="41" stroke="#0f172a" stroke-width="1.6"/><rect x="156" y="41" width="28" height="18" rx="4" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="156" y1="59" x2="184" y2="59" stroke="#0f172a" stroke-width="3"/><circle cx="156" cy="59" r="4.2" fill="#0f6e56"/><circle cx="184" cy="59" r="4.2" fill="#c2410c"/><line x1="170" y1="95" x2="112.8" y2="128" stroke="#94a3b8" stroke-width="1.2"/><circle cx="112.8" cy="128" r="3" fill="#0f172a"/><line x1="112.8" y1="128" x2="98.8" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="112.8" y1="128" x2="126.8" y2="140" stroke="#0f172a" stroke-width="1.6"/><rect x="98.8" y="140" width="28" height="18" rx="4" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="98.8" y1="158" x2="126.8" y2="158" stroke="#0f172a" stroke-width="3"/><circle cx="98.8" cy="158" r="4.2" fill="#0f6e56"/><circle cx="126.8" cy="158" r="4.2" fill="#c2410c"/><line x1="170" y1="95" x2="227.2" y2="128" stroke="#94a3b8" stroke-width="1.2"/><circle cx="227.2" cy="128" r="3" fill="#0f172a"/><line x1="227.2" y1="128" x2="213.2" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="227.2" y1="128" x2="241.2" y2="140" stroke="#0f172a" stroke-width="1.6"/><rect x="213.2" y="140" width="28" height="18" rx="4" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="213.2" y1="158" x2="241.2" y2="158" stroke="#0f172a" stroke-width="3"/><circle cx="213.2" cy="158" r="4.2" fill="#0f6e56"/><circle cx="241.2" cy="158" r="4.2" fill="#c2410c"/><text x="146" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="194" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, les deux cercles en tirets ont le rayon de la roue mais des centres différents : A et B suivent des trajectoires superposables, sans suivre la même.

::: exemple Reconnaître une translation

1. Le plateau d'un ascenseur : un segment tracé sur le plateau garde sa direction, les points montent suivant des droites. Translation rectiligne.
2. La cabine de la grande roue : AB reste horizontal, A et B décrivent des cercles. Translation circulaire.
3. L'aiguille d'une horloge : le segment qui joint le centre à la pointe change de direction. Ce n'est pas une translation, c'est une rotation.

:::

::: piege
**Erreur : croire qu'une translation est forcément en ligne droite.** C'est la direction des segments du solide qui compte, pas la forme de la trajectoire. La cabine est en translation alors que ses points tournent.
:::

::: propriete
**Un point suffit** — En translation, AB⃗ est constant, donc OB⃗ = OA⃗ + AB⃗ : en dérivant, A et B ont à chaque instant la même vitesse et la même accélération. On étudie alors un seul point du solide, souvent son centre d'inertie G. Cas limite : dans une rotation, ce n'est plus vrai.
:::

::: verifie À toi : l'essuie-glace d'autocar
La raclette d'un essuie-glace reste verticale pendant que ses deux extrémités décrivent des arcs de cercle. Quel est son mouvement ?

---

Un segment de la raclette garde sa direction : c'est une translation, et elle est circulaire puisque ses points décrivent des arcs de cercle.
:::

::: retenir
Translation : les segments du solide gardent leur direction ; tous les points ont alors même vitesse et même accélération.
:::

## ➡️ Le vecteur vitesse

La tête de la table traçante passe de M1 à M2 en quelques centièmes de seconde. Son déplacement divisé par la durée donne une vitesse « en gros ».
Comment obtenir la vitesse à un instant précis ?

::: definition
**Vecteur vitesse** — La vitesse moyenne entre t1 et t2 est M1M2⃗ / (t2 − t1). Quand t2 tend vers t1, elle devient le **vecteur vitesse instantanée** :

$$ v⃗ = dOM⃗/dt = (dx/dt) i⃗ + (dy/dt) j⃗ $$

Sa valeur est ‖v⃗‖ = √(v_x² + v_y²), en m·s⁻¹. Il est **tangent** à la trajectoire, dans le **sens du mouvement**. Avec l'abscisse curviligne : v⃗ = v u⃗, où u⃗ est le vecteur unitaire tangent dans le sens positif et v = ds/dt est une valeur **algébrique**. Sur un cercle, θ̇ = dθ/dt est la **vitesse angulaire**, en rad·s⁻¹.
:::

::: figure Trois cas : (a) valeur constante, direction variable ; (b) direction constante, valeur variable ; (c) sur un cercle, v⃗ est perpendiculaire au rayon
<svg viewBox="0 0 340 145"><title>Vecteurs vitesse dans un mouvement uniforme, rectiligne et circulaire</title><polyline points="12,80 13.5,77.1 15,74.2 16.5,71.3 18,68.6 19.5,66 21,63.5 22.5,61.3 24,59.2 25.5,57.3 27,55.8 28.5,54.4 30,53.4 31.5,52.6 33,52.2 34.5,52 36,52.2 37.5,52.6 39,53.4 40.5,54.4 42,55.8 43.5,57.3 45,59.2 46.5,61.3 48,63.5 49.5,66 51,68.6 52.5,71.3 54,74.2 55.5,77.1 57,80 58.5,82.9 60,85.8 61.5,88.7 63,91.4 64.5,94 66,96.5 67.5,98.7 69,100.8 70.5,102.7 72,104.2 73.5,105.6 75,106.6 76.5,107.4 78,107.8 79.5,108 81,107.8 82.5,107.4 84,106.6 85.5,105.6 87,104.2 88.5,102.7 90,100.8 91.5,98.7 93,96.5 94.5,94 96,91.4 97.5,88.7 99,85.8 100.5,82.9 102,80" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="21" y1="63.5" x2="32.8" y2="44.9" stroke="#c2410c" stroke-width="2.2"/><polygon points="37,38.2 35.6,46.7 29.9,43.2" fill="#c2410c"/><circle cx="21" cy="63.5" r="3" fill="#0f172a"/><line x1="49.8" y1="66.5" x2="60.9" y2="85.5" stroke="#c2410c" stroke-width="2.2"/><polygon points="64.9,92.4 58,87.2 63.8,83.8" fill="#c2410c"/><circle cx="49.8" cy="66.5" r="3" fill="#0f172a"/><line x1="79.5" y1="108" x2="101.5" y2="108" stroke="#c2410c" stroke-width="2.2"/><polygon points="109.5,108 101.5,111.4 101.5,104.6" fill="#c2410c"/><circle cx="79.5" cy="108" r="3" fill="#0f172a"/><line x1="120" y1="80" x2="228" y2="80" stroke="#94a3b8" stroke-width="1.8"/><line x1="126" y1="80" x2="134" y2="80" stroke="#c2410c" stroke-width="2.2"/><polygon points="142,80 134,83.4 134,76.6" fill="#c2410c"/><circle cx="126" cy="80" r="3" fill="#0f172a"/><line x1="156" y1="80" x2="174" y2="80" stroke="#c2410c" stroke-width="2.2"/><polygon points="182,80 174,83.4 174,76.6" fill="#c2410c"/><circle cx="156" cy="80" r="3" fill="#0f172a"/><line x1="196" y1="80" x2="222" y2="80" stroke="#c2410c" stroke-width="2.2"/><polygon points="230,80 222,83.4 222,76.6" fill="#c2410c"/><circle cx="196" cy="80" r="3" fill="#0f172a"/><circle cx="286" cy="72" r="36" fill="none" stroke="#94a3b8" stroke-width="1.8"/><circle cx="286" cy="72" r="2.6" fill="#0f172a"/><line x1="286" y1="72" x2="313.6" y2="48.9" stroke="#0f172a" stroke-width="1.2"/><line x1="313.6" y1="48.9" x2="298.2" y2="30.5" stroke="#c2410c" stroke-width="2.2"/><polygon points="293,24.3 300.7,28.3 295.6,32.6" fill="#c2410c"/><circle cx="313.6" cy="48.9" r="3" fill="#0f172a"/><text x="304" y="71" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="57" y="135" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) uniforme</text><text x="174" y="135" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) rectiligne</text><text x="286" y="135" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(c) circulaire</text></svg>
:::

Sur la figure, les flèches sont tangentes à la trajectoire : leur longueur représente la valeur de la vitesse.

::: exemple Le disque dur d'un ordinateur

Valeurs d'illustration : un disque tourne à 7 200 tours par minute ; un point est à R = 4,0 cm de l'axe.

1. 7 200 tr/min = 120 tours par seconde, et un tour vaut 2π rad : la **vitesse angulaire** est θ̇ = dθ/dt = 120 × 2π ≈ 754 rad·s⁻¹.
2. En dérivant s = R θ, où R est constant : v = ds/dt = R θ̇.
3. ‖v⃗‖ = R |θ̇| = 0,040 × 754 ≈ 30 m·s⁻¹, tangente au cercle du point.

:::

::: piege
**Erreur : confondre mouvement uniforme et vecteur vitesse constant.** « Uniforme » veut dire que la valeur de la vitesse est constante. Sur une courbe, la direction de v⃗ change, donc v⃗ varie.
:::

::: propriete
**Trois mouvements particuliers** — **Uniforme** : ‖v⃗‖ constante. **Rectiligne** : v⃗ garde la même direction ; son sens et sa valeur peuvent changer. **Circulaire** : v⃗ est perpendiculaire au rayon et ‖v⃗‖ = R |θ̇|. Cas limite : v⃗ est constant si le mouvement est à la fois uniforme et rectiligne (sans demi-tour).
:::

::: propriete
**Direction et graphe** — L'angle α de v⃗ avec i⃗ vérifie tan α = v_y/v_x (v_x ≠ 0) ; v⃗ fait 45° avec l'axe, au-dessus ou au-dessous, quand |v_y| = |v_x|. Sur le graphe de s(t), v = ds/dt est la pente de la tangente.
:::

::: verifie À toi : des lois horaires à la vitesse
Un mobile a pour lois horaires x = t² et y = 6t (m, s). Donne la valeur de sa vitesse à t = 4 s.

---

v_x = 2t = 8 m·s⁻¹ et v_y = 6 m·s⁻¹, donc ‖v⃗‖ = √(8² + 6²) = 10 m·s⁻¹.
:::

::: retenir
v⃗ = dOM⃗/dt, tangent, dans le sens du mouvement ; v⃗ = (ds/dt) u⃗ ; sur un cercle, ‖v⃗‖ = R |θ̇|.
:::

## 🔄 Le vecteur accélération

Deux motos roulent côte à côte à la même vitesse. L'une veut doubler l'autre.
Quelle grandeur dit que sa vitesse est en train de changer ?

::: definition
**Vecteur accélération** — L'accélération moyenne entre t et t' est Δv⃗ / (t' − t), avec Δv⃗ = v⃗' − v⃗. Quand t' tend vers t, elle devient l'**accélération instantanée**, en m·s⁻² :

$$ a⃗ = dv⃗/dt = d²OM⃗/dt² $$

Ses coordonnées sont a_x = dv_x/dt et a_y = dv_y/dt, et ‖a⃗‖ = √(a_x² + a_y²). Un vecteur vitesse qui change de valeur **ou de direction** signale une accélération.
:::

::: figure Construction de Δv⃗ = v⃗' − v⃗ : on reporte v⃗' à l'origine M, Δv⃗ joint le bout de v⃗ au bout de v⃗'
<svg viewBox="0 0 300 185"><title>Construction de la variation Δv entre les vecteurs vitesse en M et en M prime</title><polyline points="60,150 63.4,145.9 66.7,141.9 70.1,138 73.4,134.3 76.8,130.8 80.2,127.3 83.5,124.1 86.9,120.9 90.2,117.9 93.6,115.1 97,112.3 100.3,109.8 103.7,107.3 107,105 110.4,102.9 113.8,100.9 117.1,99 120.5,97.3 123.8,95.7 127.2,94.2 130.6,92.9 133.9,91.8 137.3,90.7 140.6,89.8 144,89.1 147.4,88.5 150.7,88 154.1,87.7 157.4,87.5 160.8,87.5 164.2,87.6 167.5,87.9 170.9,88.2 174.2,88.8 177.6,89.4 181,90.2 184.3,91.2 187.7,92.3 191,93.5 194.4,94.9 197.8,96.4 201.1,98.1 204.5,99.9 207.8,101.8 211.2,103.9 214.6,106.1 217.9,108.5 221.3,111 224.6,113.6 228,116.4" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="80" y1="127.5" x2="129.6" y2="77.9" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="136,71.5 132.3,80.5 127,75.2" fill="#1d4ed8"/><line x1="200" y1="97.5" x2="248" y2="121.5" stroke="#0f6e56" stroke-width="2.4"/><polygon points="256,125.5 246.3,124.9 249.6,118.1" fill="#0f6e56"/><line x1="80" y1="127.5" x2="128" y2="151.5" stroke="#0f6e56" stroke-width="2.4"/><polygon points="136,155.5 126.3,154.9 129.6,148.1" fill="#0f6e56"/><line x1="136" y1="71.5" x2="136" y2="145.5" stroke="#c2410c" stroke-width="2.8"/><polygon points="136,155.5 131.8,145.5 140.2,145.5" fill="#c2410c"/><circle cx="80" cy="127.5" r="4.2" fill="#0f172a"/><circle cx="200" cy="97.5" r="4.2" fill="#0f172a"/><text x="68" y="132.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="198" y="87.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M'</text><text x="120" y="74.5" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="266" y="131.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v'</text><text x="138" y="171.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v'</text><text x="152" y="113.5" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δv</text></svg>
:::

Sur la figure, Δv⃗ (et donc l'accélération moyenne) est dirigé vers l'intérieur de la courbure.

::: exemple Accélération à la date 1 s

Valeurs d'illustration : x = t³ et y = 4t − t² (m, s).

1. On dérive une première fois : v_x = 3t² et v_y = 4 − 2t.
2. On dérive une seconde fois : a_x = 6t et a_y = −2.
3. À t = 1 s : a⃗ = 6 i⃗ − 2 j⃗ et ‖a⃗‖ = √(36 + 4) ≈ 6,32 m·s⁻².

:::

::: piege
**Erreur : prendre la dérivée de la valeur de la vitesse pour l'accélération.** Sur une courbe, d‖v⃗‖/dt ne mesure que le changement de valeur. Un mobile à valeur de vitesse constante sur un virage a d‖v⃗‖/dt = 0, mais a⃗ ≠ 0⃗ puisque v⃗ tourne.
:::

::: propriete
**Quand l'accélération est-elle nulle ?** — a⃗ = 0⃗ pendant une durée si et seulement si le vecteur v⃗ y reste constant : mouvement rectiligne uniforme, ou repos.
:::

::: verifie À toi : et ces lois ?
Pour x = 4t + 1 et y = −2t, calcule a⃗ puis donne la nature du mouvement.

---

v_x = 4 et v_y = −2 sont constantes, donc a⃗ = 0⃗ : le mouvement est rectiligne uniforme.
:::

::: retenir
a⃗ = dv⃗/dt : on dérive les deux coordonnées de v⃗ séparément.
:::

## 🧩 Composantes tangentielle et normale

Une voiture freine dans un virage : sa vitesse diminue et sa direction change en même temps.
Peut-on séparer ces deux effets dans a⃗ ?

::: definition
**Base (t⃗, n⃗)** — En M, t⃗ (noté u⃗ plus haut) est unitaire, tangent à la trajectoire, dans le sens positif ; n⃗ est unitaire, perpendiculaire à t⃗, dirigé **vers la concavité** (l'intérieur du virage). Alors :

$$ a⃗ = a_t t⃗ + a_n n⃗ avec a_t = dv/dt et a_n = v²/R $$

v = ds/dt est la vitesse algébrique et R le **rayon de courbure** en M : celui du cercle qui épouse le mieux la courbe à cet endroit (sur un cercle, c'est son rayon).
:::

::: figure En M, la tangente et la normale (tirets) portent a_t et a_n, dont la somme est a⃗
<svg viewBox="0 0 280 225"><title>Décomposition du vecteur accélération en a_t sur la tangente et a_n sur la normale vers la concavité</title><polyline points="41.6,198.4 42,194.3 42.4,190.3 42.8,186.4 43.3,182.5 43.8,178.6 44.4,174.8 45.1,171 45.8,167.3 46.6,163.6 47.5,160 48.4,156.4 49.4,152.9 50.5,149.4 51.7,146 53,142.6 54.3,139.3 55.7,136 57.2,132.7 58.9,129.5 60.6,126.4 62.4,123.3 64.3,120.3 66.3,117.3 68.5,114.3 70.7,111.4 73.1,108.5 75.6,105.7 78.2,103 80.9,100.3 83.7,97.6 86.7,95 89.8,92.4 93.1,89.9 96.5,87.4 100,85 103.7,82.6 107.5,80.3 111.5,78 115.6,75.8 119.9,73.6 124.3,71.5 128.9,69.4 133.7,67.3 138.6,65.3 143.7,63.4 149,61.5 154.4,59.7 160,57.9 165.8,56.1 171.8,54.4 178,52.7 184.4,51.1 190.9,49.6 197.7,48.1 204.6,46.6 211.8,45.2 219.2,43.8 226.7,42.5 234.5,41.2 242.5,40" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><line x1="42.4" y1="123.4" x2="196" y2="21" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="68" y1="37" x2="160.8" y2="176.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="151.7" y1="50.5" x2="196" y2="117" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="2 3"/><line x1="144.3" y1="151.5" x2="196" y2="117" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="2 3"/><line x1="100" y1="85" x2="144.2" y2="55.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="151.7,50.5 146.3,58.7 142.1,52.4" fill="#1d4ed8"/><line x1="100" y1="85" x2="139.3" y2="144" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="144.3,151.5 136.2,146.1 142.5,141.9" fill="#1d4ed8"/><line x1="100" y1="85" x2="186.5" y2="113.8" stroke="#c2410c" stroke-width="2.8"/><polygon points="196,117 185.2,117.8 187.8,109.9" fill="#c2410c"/><circle cx="100" cy="85" r="4.2" fill="#0f172a"/><text x="86" y="79" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="149.7" y="40.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_t</text><text x="126.3" y="155.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_n</text><text x="208" y="121" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text></svg>
:::

Sur la figure, a_n⃗ pointe vers la concavité et a_t⃗, ici, est dans le sens du mouvement : la vitesse augmente.

::: exemple Le mobile de la section précédente, à t = 1 s

On a v⃗ = 3 i⃗ + 2 j⃗ et a⃗ = 6 i⃗ − 2 j⃗ ; le sens positif est celui du mouvement.

1. La valeur de la vitesse est v = √(3² + 2²) = √13 m·s⁻¹, et le vecteur unitaire tangent est t⃗ = v⃗/v.
2. a_t est la **projection de a⃗ sur la tangente** : a_t = (v_x a_x + v_y a_y)/v = (3 × 6 − 2 × 2)/√13 = 14/√13 ≈ 3,88 m·s⁻². Dériver v = √(v_x² + v_y²) donne la même expression.
3. Les deux composantes sont perpendiculaires : a² = a_t² + a_n², donc a_n = √(40 − 196/13) ≈ 4,99 m·s⁻².
4. Enfin R = v²/a_n = 13 / 4,99 ≈ 2,6 m.

:::

::: piege
**Erreur : soustraire les valeurs, a_n = ‖a⃗‖ − a_t.** Les deux composantes sont perpendiculaires : c'est leurs carrés qu'on retranche. Ici 6,32 − 3,88 = 2,44 est faux ; la bonne valeur est 4,99.
:::

::: methode
**Accélération et mouvement** — 1. a_n = 0 à tout instant où le mobile se déplace : la trajectoire est rectiligne. 2. a_t = 0 à tout instant : le mouvement est uniforme ; il est circulaire uniforme si, de plus, R reste constant (et fini) dans le plan. 3. Sur un virage, a⃗ n'est jamais dirigé vers l'extérieur, car a_n = v²/R est positive ou nulle. 4. Si a_t et v ont le même signe, ‖v⃗‖ augmente ; sinon elle diminue. 5. a_t = (v_x a_x + v_y a_y)/v si le sens positif est celui du mouvement ; a_t = 0 à un instant où v⃗ ≠ 0⃗ si a⃗ y est perpendiculaire à v⃗.
:::

::: verifie À toi : ralentit-il ?
Sur un virage, à un instant donné, v = ds/dt = −4,0 m·s⁻¹, dv/dt = +3,0 m·s⁻² et R = 8,0 m. La valeur de la vitesse augmente-t-elle ? Que vaut a_n ?

---

v et a_t sont de signes contraires : la valeur de la vitesse diminue, bien que dv/dt soit positive. a_n = v²/R = 16/8,0 = 2,0 m·s⁻².
:::

::: retenir
a_t = dv/dt (valeur de la vitesse), a_n = v²/R (direction), a² = a_t² + a_n².
:::

## ⏪ Remonter de l'accélération à la position

L'accéléromètre d'un téléphone mesure a⃗. Pour estimer où va le téléphone, l'application doit refaire le chemin à l'envers.
Que faut-il connaître en plus de a⃗ ?

::: definition
**Primitive et conditions initiales** — Remonter de a⃗ à v⃗, puis de v⃗ à OM⃗, c'est chercher sur chaque coordonnée la fonction dont la dérivée est connue : une **primitive**. Elle n'est fixée qu'à une constante près, que donne une **condition initiale** (v⃗ ou OM⃗ à une date connue).
:::

::: figure On descend en dérivant et on remonte par primitive, avec une condition initiale à chaque remontée
<svg viewBox="0 0 340 155"><title>On passe de la position à la vitesse puis à l accélération en dérivant, et on remonte par primitive avec les conditions initiales</title><rect x="15" y="58" width="70" height="34" rx="4" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="50" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OM(t)</text><rect x="135" y="58" width="70" height="34" rx="4" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(t)</text><rect x="255" y="58" width="70" height="34" rx="4" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="290" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a(t)</text><line x1="89" y1="62" x2="123" y2="62" stroke="#0f6e56" stroke-width="2"/><polygon points="131,62 123,65.4 123,58.6" fill="#0f6e56"/><text x="110" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">dériver</text><line x1="131" y1="88" x2="97" y2="88" stroke="#c2410c" stroke-width="2"/><polygon points="89,88 97,84.6 97,91.4" fill="#c2410c"/><text x="110" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">primitive</text><line x1="209" y1="62" x2="243" y2="62" stroke="#0f6e56" stroke-width="2"/><polygon points="251,62 243,65.4 243,58.6" fill="#0f6e56"/><text x="230" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">dériver</text><line x1="251" y1="88" x2="217" y2="88" stroke="#c2410c" stroke-width="2"/><polygon points="209,88 217,84.6 217,91.4" fill="#c2410c"/><text x="230" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">primitive</text><text x="170" y="130" text-anchor="middle" font-size="11" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">primitive : une constante à fixer</text><text x="170" y="146" text-anchor="middle" font-size="11" font-weight="600" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">par une condition initiale</text></svg>
:::

Sur la figure (vecteurs OM⃗, v⃗, a⃗), chaque flèche de retour demande une information de plus.

::: exemple D'une accélération aux lois horaires

Valeurs d'illustration : a⃗ = 6t i⃗ + 4 j⃗ ; à t = 0, v⃗ = −2 j⃗ et OM⃗ = 3 i⃗.

1. Primitives : v_x = 3t² + C1 et v_y = 4t + C2.
2. À t = 0 : v_x = 0 donne C1 = 0 et v_y = −2 donne C2 = −2.
3. De nouveau : x = t³ + C3 et y = 2t² − 2t + C4.
4. À t = 0 : x = 3 et y = 0, donc x = t³ + 3 et y = 2t² − 2t. On vérifie en redérivant deux fois.

:::

::: piege
**Erreur : oublier les constantes.** Écrire x = t³ placerait le mobile en O à t = 0, alors qu'il est en x = 3. Chaque primitive demande sa condition.
:::

::: methode
1. Écrire a_x et a_y. 2. Primitive, puis constante par la vitesse initiale. 3. Primitive, puis constante par la position initiale. 4. Éliminer t si l'on veut la trajectoire.
:::

::: verifie À toi : remonter à la vitesse
a⃗ = 2 i⃗ + 6t j⃗ et à t = 0, v⃗ = −4 i⃗. Quelle est la valeur de la vitesse à t = 1 s ?

---

v_x = 2t − 4 et v_y = 3t². À t = 1 s, v⃗ = −2 i⃗ + 3 j⃗, donc ‖v⃗‖ = √13 ≈ 3,6 m·s⁻¹.
:::

::: retenir
De a⃗ à v⃗ à OM⃗ : primitive de chaque coordonnée, et chaque constante fixée par une condition initiale.
:::
