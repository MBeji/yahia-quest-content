# 🔎 Lentilles minces — prévoir une image par le tracé et par le calcul

> 💡 «Trois rayons pour voir où se forme l'image, une relation pour le calculer.»

Un appareil photo, un projecteur, une loupe : dans chacun, une lentille fabrique une image dont il faut connaître la place, le sens et la taille. Huit notions y mènent : objets et images, lentille mince, foyers et vergence, constructions géométriques, relation de conjugaison, grandissement, lentilles associées, mesure d'une distance focale. On suppose acquis la propagation rectiligne de la lumière et les triangles semblables.

**Convention de tout le chapitre** : la lumière va de la gauche vers la droite et les distances sur l'axe sont des mesures algébriques comptées positivement dans ce sens. Ainsi OA < 0 signifie que A est avant la lentille, OA > 0 qu'il est après. Une hauteur est positive vers le haut.

## 👁️ Objets et images, réels ou virtuels

Dans un appareil photo, l'image se forme sur le capteur. À travers une loupe, un timbre paraît agrandi, mais aucune feuille de papier ne peut recueillir cette image-là.
Que signifie exactement « il y a une image en ce point » ?

::: definition
**Système optique, objet, image** — Un **système optique** est un ensemble de milieux transparents séparés par des surfaces polies. Pour lui, un **point objet** est le point de concours des rayons **qui arrivent**, un **point image** celui des rayons **qui sortent**. Le point est **réel** si les rayons eux-mêmes s'y coupent, **virtuel** si seuls leurs prolongements s'y coupent. Si A' est l'image de A, les deux points sont dits **conjugués**.
:::

::: figure Les rayons incidents visaient A, derrière la lentille (pointillés) : A est un objet virtuel. La lentille les réunit avant, en A' : image réelle
<svg viewBox="0 0 340 190"><title>Des rayons qui convergeaient vers un point A situé derrière la lentille sont réunis plus tôt en A prime</title><line x1="13" y1="95" x2="328" y2="95" stroke="#94a3b8" stroke-width="1.3"/><polygon points="326.8,95 319.8,98.4 319.8,91.6" fill="#94a3b8"/><line x1="130" y1="23" x2="130" y2="167" stroke="#0f6e56" stroke-width="2.6"/><polygon points="130,17 124,25 136,25" fill="#0f6e56"/><polygon points="130,173 124,165 136,165" fill="#0f6e56"/><line x1="58" y1="5" x2="130" y2="41" stroke="#1d4ed8" stroke-width="2"/><polygon points="97.1,24.6 89.4,24.4 92.4,18.4" fill="#1d4ed8"/><line x1="130" y1="41" x2="238" y2="95" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="130" y1="41" x2="223.6" y2="134.6" stroke="#1d4ed8" stroke-width="2"/><polygon points="207.4,118.4 200,115.8 204.8,111" fill="#1d4ed8"/><line x1="58" y1="185" x2="130" y2="149" stroke="#1d4ed8" stroke-width="2"/><polygon points="97.1,165.4 92.4,171.6 89.4,165.6" fill="#1d4ed8"/><line x1="130" y1="149" x2="238" y2="95" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="130" y1="149" x2="223.6" y2="55.4" stroke="#1d4ed8" stroke-width="2"/><polygon points="207.4,71.6 204.8,79 200,74.2" fill="#1d4ed8"/><circle cx="238" cy="95" r="3" fill="#0f172a"/><circle cx="184" cy="95" r="3" fill="#c2410c"/><text x="238" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="186" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="120" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur la figure, les pointillés prolongent les rayons incidents jusqu'en A, qu'ils n'atteignent jamais. Les rayons sortants, eux, passent vraiment par A'.

::: exemple Nommer les points de la figure

1. Les rayons arrivent sur la lentille en convergeant vers A : A est un point objet, puisqu'il s'agit des rayons qui arrivent.
2. Aucun rayon ne passe réellement en A, car la lentille les dévie avant : l'objet est virtuel, avec OA > 0.
3. Les rayons sortants se coupent en A' : image réelle, avec OA' > 0. Un écran placé en A' la recueille.
4. Retour inverse de la lumière : des rayons partant de A' vers la gauche ressortiraient de la lentille en s'écartant, comme s'ils venaient de A. A serait alors une image virtuelle de A'.

:::

::: piege
**Erreur : attendre sur un écran tout ce que l'œil voit.** On voit une image virtuelle en regardant à travers le système, ce qui la fait croire « posée quelque part ». Mais aucun rayon n'y converge : un écran placé à cet endroit ne montre pas l'image. Seule une image réelle se recueille.
:::

::: verifie
Des rayons issus d'une lampe ressortent d'un système en s'écartant, comme s'ils venaient d'un point P situé avant le système, différent de la lampe. Qu'est-ce que P ?

---

P est défini par les rayons qui sortent : c'est un point image. Seuls leurs prolongements y passent : image virtuelle.
:::

::: retenir
Objet : rayons qui arrivent ; image : rayons qui sortent ; réel par les rayons, virtuel par leurs prolongements.
:::

## 🔍 La lentille mince

Deux verres de même diamètre, l'un bombé au milieu, l'autre creusé. L'un peut concentrer la lumière du Soleil, l'autre l'étale.
À quoi les reconnaît-on, et quel rayon les traverse sans être dévié ?

::: definition
**Lentille sphérique mince** — Milieu transparent limité par deux surfaces dont l'une au moins est sphérique (l'autre peut être plane), d'épaisseur e au centre faible devant son diamètre. À **bords minces** (biconvexe, plan convexe, ménisque convergent), elle est **convergente** ; à **bords épais** (biconcave, plan concave, ménisque divergent), elle est **divergente**. Son **centre optique** O est le point que les rayons traversent sans déviation. L'**axe optique principal** joint les centres de courbure des faces ; toute autre droite passant par O est un **axe secondaire**.
:::

::: figure (1) Symbole d'une lentille convergente, (2) symbole d'une lentille divergente : dans les deux cas, les rayons qui passent par O gardent leur direction
<svg viewBox="0 0 340 170"><title>Rayons passant par le centre optique O d'une lentille convergente et d'une lentille divergente, non déviés</title><line x1="13" y1="85" x2="157" y2="85" stroke="#94a3b8" stroke-width="1.3"/><line x1="85" y1="27" x2="85" y2="143" stroke="#0f6e56" stroke-width="2.6"/><polygon points="85,21 79,29 91,29" fill="#0f6e56"/><polygon points="85,149 79,141 91,141" fill="#0f6e56"/><line x1="15" y1="125" x2="85" y2="85" stroke="#1d4ed8" stroke-width="2"/><polygon points="49.5,105.3 45.1,111.7 41.8,105.8" fill="#1d4ed8"/><line x1="85" y1="85" x2="155" y2="45" stroke="#1d4ed8" stroke-width="2"/><polygon points="130,59.3 125.6,65.7 122.3,59.8" fill="#1d4ed8"/><line x1="15" y1="85" x2="60" y2="85" stroke="#c2410c" stroke-width="2"/><polygon points="45.5,85 38.5,88.4 38.5,81.6" fill="#c2410c"/><circle cx="85" cy="85" r="3" fill="#0f172a"/><text x="95" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="183" y1="85" x2="327" y2="85" stroke="#94a3b8" stroke-width="1.3"/><line x1="255" y1="27" x2="255" y2="143" stroke="#0f6e56" stroke-width="2.6"/><polygon points="255,27 249,19 261,19" fill="#0f6e56"/><polygon points="255,143 249,151 261,151" fill="#0f6e56"/><line x1="185" y1="125" x2="255" y2="85" stroke="#1d4ed8" stroke-width="2"/><polygon points="219.5,105.3 215.1,111.7 211.8,105.8" fill="#1d4ed8"/><line x1="255" y1="85" x2="325" y2="45" stroke="#1d4ed8" stroke-width="2"/><polygon points="300,59.3 295.6,65.7 292.3,59.8" fill="#1d4ed8"/><line x1="185" y1="85" x2="230" y2="85" stroke="#c2410c" stroke-width="2"/><polygon points="215.5,85 208.5,88.4 208.5,81.6" fill="#c2410c"/><circle cx="255" cy="85" r="3" fill="#0f172a"/><text x="265" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="85" y="163" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(1)</text><text x="255" y="163" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(2)</text></svg>
:::

Sur chaque dessin, le rayon oblique suit un axe secondaire et le rayon horizontal l'axe principal : ni l'un ni l'autre ne change de direction.

::: exemple Reconnaître un ménisque

Valeurs d'illustration : un verre dont les deux faces sont courbées dans le même sens mesure 2,5 mm d'épaisseur au centre et 4,0 mm au bord.

1. La forme courbe ne suffit pas à conclure : un ménisque peut être de l'une ou l'autre famille, donc on compare le centre et le bord.
2. 2,5 mm < 4,0 mm : le bord est plus épais, c'est un ménisque divergent.
3. On le représente par le symbole (2) de la figure.

:::

::: propriete
**Conditions de Gauss** — Une lentille donne des images nettes si les rayons la traversent près de son centre optique et sont peu inclinés sur l'axe principal. On s'en approche en la **diaphragmant** : un cache opaque percé d'un trou centré arrête les rayons du bord. Sans cela, l'image d'un objet étendu peut être déformée.
:::

::: piege
**Erreur : classer une lentille d'après l'épaisseur de son centre, et appeler « divergente » celle qui est épaisse au milieu.** « Épais » fait penser à « bords épais », d'où la confusion. Le nom décrit les bords : un centre plus épais que les bords signifie des bords minces, donc une lentille convergente.
:::

::: verifie
Un verre plan d'un côté est plus mince sur son bord qu'en son milieu. Nature ?

---

Bords minces : lentille plan convexe, convergente.
:::

::: retenir
Bords minces : convergente ; bords épais : divergente ; par O, pas de déviation ; netteté dans les conditions de Gauss.
:::

## 🎯 Foyers, plans focaux et vergence

Au Soleil, une lentille convergente concentre la lumière en une petite tache capable d'enflammer un papier. Une lentille divergente, placée de même, ne donne pas cette tache.
Où se rassemble un faisceau parallèle, et comment chiffrer la « force » d'une lentille ?

::: definition
**Foyers et plans focaux** — Un faisceau parallèle à l'axe principal ressort en passant (convergente) ou en semblant provenir (divergente) du **foyer principal image F'**. Le **foyer principal objet F** est le symétrique de F' par rapport à O : des rayons issus de F (convergente) ou dirigés vers F (divergente) ressortent parallèles à l'axe. Les plans perpendiculaires à l'axe en F' et en F sont les **plans focaux** image et objet. Un faisceau parallèle à un axe secondaire donne un **foyer image secondaire** F'₁, intersection de cet axe et du plan focal image. De même, des rayons issus d'un point F₁ du plan focal objet (ou dirigés vers lui) ressortent parallèles à l'axe (OF₁) : F₁ est un **foyer objet secondaire**.
:::

::: figure Convergente : le faisceau incliné se rassemble en F'₁, dans le plan focal image (P'), à la hauteur où l'axe secondaire (le rayon par O) le coupe
<svg viewBox="0 0 340 200"><title>Faisceau parallèle incliné sur une lentille convergente : les rayons se coupent en F prime 1 du plan focal image</title><line x1="20" y1="95" x2="320" y2="95" stroke="#94a3b8" stroke-width="1.3"/><polygon points="319,95 312,98.4 312,91.6" fill="#94a3b8"/><line x1="150" y1="17" x2="150" y2="173" stroke="#0f6e56" stroke-width="2.6"/><polygon points="150,11 144,19 156,19" fill="#0f6e56"/><polygon points="150,179 144,171 156,171" fill="#0f6e56"/><line x1="230" y1="35" x2="230" y2="155" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="60" y1="87" x2="150" y2="60" stroke="#0f6e56" stroke-width="2"/><polygon points="103.9,73.8 98.1,79.1 96.2,72.6" fill="#0f6e56"/><line x1="150" y1="60" x2="270" y2="76.5" stroke="#0f6e56" stroke-width="2"/><polygon points="251.9,74 244.5,76.4 245.4,69.7" fill="#0f6e56"/><line x1="60" y1="122" x2="150" y2="95" stroke="#0f6e56" stroke-width="2"/><polygon points="103.9,108.8 98.1,114.1 96.2,107.6" fill="#0f6e56"/><line x1="150" y1="95" x2="270" y2="59" stroke="#0f6e56" stroke-width="2"/><polygon points="251.8,64.5 246,69.7 244.1,63.3" fill="#0f6e56"/><line x1="60" y1="157" x2="150" y2="130" stroke="#0f6e56" stroke-width="2"/><polygon points="103.9,143.8 98.1,149.1 96.2,142.6" fill="#0f6e56"/><line x1="150" y1="130" x2="270" y2="41.5" stroke="#0f6e56" stroke-width="2"/><polygon points="251.2,55.4 247.6,62.2 243.6,56.8" fill="#0f6e56"/><circle cx="230" cy="71" r="3" fill="#c2410c"/><circle cx="230" cy="95" r="3" fill="#0f172a"/><circle cx="70" cy="95" r="3" fill="#0f172a"/><text x="213" y="57" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₁</text><text x="221" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="70" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="140" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="230" y="169" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P')</text></svg>
:::

::: figure Divergente : après la lentille les rayons s'écartent ; leurs prolongements en pointillés se coupent en F', du côté d'où vient la lumière
<svg viewBox="0 0 340 190"><title>Faisceau parallèle à l'axe sur une lentille divergente : les prolongements des rayons émergents se coupent en F prime</title><line x1="35" y1="95" x2="315" y2="95" stroke="#94a3b8" stroke-width="1.3"/><polygon points="314.3,95 307.3,98.4 307.3,91.6" fill="#94a3b8"/><line x1="175" y1="25" x2="175" y2="165" stroke="#0f6e56" stroke-width="2.6"/><polygon points="175,25 169,17 181,17" fill="#0f6e56"/><polygon points="175,165 169,173 181,173" fill="#0f6e56"/><line x1="45" y1="65" x2="175" y2="65" stroke="#1d4ed8" stroke-width="2"/><polygon points="113.5,65 106.5,68.4 106.5,61.6" fill="#1d4ed8"/><line x1="95" y1="95" x2="175" y2="65" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="175" y1="65" x2="275" y2="27.5" stroke="#1d4ed8" stroke-width="2"/><polygon points="238.3,41.3 232.9,46.9 230.5,40.6" fill="#1d4ed8"/><line x1="45" y1="125" x2="175" y2="125" stroke="#1d4ed8" stroke-width="2"/><polygon points="113.5,125 106.5,128.4 106.5,121.6" fill="#1d4ed8"/><line x1="95" y1="95" x2="175" y2="125" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="175" y1="125" x2="275" y2="162.5" stroke="#1d4ed8" stroke-width="2"/><polygon points="238.3,148.7 230.5,149.4 232.9,143.1" fill="#1d4ed8"/><circle cx="95" cy="95" r="3" fill="#c2410c"/><circle cx="255" cy="95" r="3" fill="#0f172a"/><text x="95" y="111" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="255" y="111" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="185" y="111" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: definition
**Distance focale et vergence** — La **distance focale** f = OF = OF' est une distance, toujours positive. La **vergence** C est algébrique :

$$ C = 1 / OF' $$

Avec OF' en mètres, C s'exprime en **dioptries** (δ). Convergente : OF' = +f, C > 0. Divergente : OF' = −f, C < 0.
:::

::: exemple Deux vergences

Valeurs d'illustration : distance focale 12,5 cm pour une lentille convergente ; vergence −5,0 δ pour une autre lentille.

1. La dioptrie est l'inverse d'un mètre : 12,5 cm = 0,125 m.
2. Convergente : OF' = +0,125 m, donc C = 1 / 0,125 = +8,0 δ.
3. C < 0 : la seconde est divergente, et OF' = 1 / C = −0,20 m, soit f = 20 cm, F' étant avant la lentille.

:::

::: piege
**Erreur : écrire C = 1 / f quelle que soit la lentille, ou laisser f en centimètres.** f est positive, ce qui fait oublier le signe : il vient de OF', négatif pour une divergente. Et 1 / 12,5 = 0,08 n'est pas une valeur en dioptries : convertis d'abord.
:::

::: verifie
Une lentille a son foyer image 50 cm avant elle. Vergence ?

---

OF' = −0,50 m, donc C = −2,0 δ : lentille divergente.
:::

::: retenir
F et F' symétriques ; C = 1 / OF' (m⁻¹ = δ), signe de OF' ; un faisceau parallèle se rassemble, ou semble partir, d'un point du plan focal image.
:::

## ✏️ Construire l'image géométriquement

Avant tout calcul, un dessin à l'échelle dit où mettre l'écran, et si un écran sert à quelque chose.
Quels rayons tracer à partir d'un objet AB perpendiculaire à l'axe, A étant sur l'axe ?

::: methode
**Les trois rayons issus de B** — L'image d'un objet plan perpendiculaire à l'axe est plane et perpendiculaire à l'axe : il suffit de construire B', puis de le projeter sur l'axe en A'. Deux de ces rayons suffisent :

- par O : non dévié ;
- parallèle à l'axe : il ressort en passant, ou en semblant provenir, de F' ;
- passant par F, ou dirigé vers F : il ressort parallèle à l'axe.

:::

::: figure Convergente, objet au-delà de 2f : les rayons sortants se coupent en B', l'image est réelle, renversée, réduite (échelle verticale agrandie)
<svg viewBox="0 0 340 200"><title>Construction de l'image par une lentille convergente avec les trois rayons particuliers issus de B</title><line x1="11" y1="85" x2="329" y2="85" stroke="#94a3b8" stroke-width="1.3"/><polygon points="327.7,85 320.7,88.4 320.7,81.6" fill="#94a3b8"/><line x1="185" y1="7" x2="185" y2="163" stroke="#0f6e56" stroke-width="2.6"/><polygon points="185,1 179,9 191,9" fill="#0f6e56"/><polygon points="185,169 179,161 191,161" fill="#0f6e56"/><line x1="35" y1="85" x2="35" y2="31" stroke="#0f172a" stroke-width="2.6"/><polygon points="35,31 39,39 31,39" fill="#0f172a"/><line x1="285" y1="85" x2="285" y2="121" stroke="#c2410c" stroke-width="2.6"/><polygon points="285,121 281,113 289,113" fill="#c2410c"/><line x1="35" y1="31" x2="185" y2="31" stroke="#1d4ed8" stroke-width="2"/><polygon points="113.5,31 106.5,34.4 106.5,27.6" fill="#1d4ed8"/><line x1="185" y1="31" x2="323" y2="155.2" stroke="#1d4ed8" stroke-width="2"/><polygon points="268.0,105.7 260.5,103.5 265.1,98.5" fill="#1d4ed8"/><line x1="35" y1="31" x2="185" y2="85" stroke="#0f6e56" stroke-width="2"/><polygon points="113.3,59.2 105.6,60 107.8,53.7" fill="#0f6e56"/><line x1="185" y1="85" x2="323" y2="134.7" stroke="#0f6e56" stroke-width="2"/><polygon points="305.6,128.4 297.9,129.2 300.1,122.9" fill="#0f6e56"/><line x1="35" y1="31" x2="185" y2="121" stroke="#c2410c" stroke-width="2"/><polygon points="83,59.8 75.3,59.1 78.7,53.3" fill="#c2410c"/><line x1="185" y1="121" x2="323" y2="121" stroke="#c2410c" stroke-width="2"/><polygon points="305.8,121 298.8,124.4 298.8,117.6" fill="#c2410c"/><circle cx="245" cy="85" r="3" fill="#0f172a"/><circle cx="125" cy="85" r="3" fill="#0f172a"/><text x="249" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="125" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="176" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="35" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="35" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="287" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="271" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: figure Divergente : les rayons sortants s'écartent ; le prolongement en pointillés vers F' coupe le rayon par O en B' (échelle verticale agrandie)
<svg viewBox="0 0 340 210"><title>Construction de l'image par une lentille divergente : image virtuelle, droite et réduite</title><line x1="14" y1="110" x2="326" y2="110" stroke="#94a3b8" stroke-width="1.3"/><polygon points="324.8,110 317.8,113.4 317.8,106.6" fill="#94a3b8"/><line x1="190" y1="25" x2="190" y2="195" stroke="#0f6e56" stroke-width="2.6"/><polygon points="190,25 184,17 196,17" fill="#0f6e56"/><polygon points="190,195 184,203 196,203" fill="#0f6e56"/><line x1="46" y1="110" x2="46" y2="44" stroke="#0f172a" stroke-width="2.6"/><polygon points="46,44 50,52 42,52" fill="#0f172a"/><line x1="138.6" y1="110" x2="138.6" y2="86.4" stroke="#c2410c" stroke-width="2.6"/><polygon points="138.6,86.4 142.6,94.4 134.6,94.4" fill="#c2410c"/><line x1="46" y1="44" x2="190" y2="44" stroke="#1d4ed8" stroke-width="2"/><polygon points="121.5,44 114.5,47.4 114.5,40.6" fill="#1d4ed8"/><line x1="190" y1="44" x2="230" y2="11" stroke="#1d4ed8" stroke-width="2"/><polygon points="220.7,18.7 217.4,25.7 213.2,20.5" fill="#1d4ed8"/><line x1="110" y1="110" x2="190" y2="44" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="46" y1="44" x2="190" y2="110" stroke="#0f6e56" stroke-width="2"/><polygon points="99.6,68.6 91.8,68.7 94.6,62.6" fill="#0f6e56"/><line x1="190" y1="110" x2="270" y2="146.7" stroke="#0f6e56" stroke-width="2"/><polygon points="249.2,137.1 241.4,137.3 244.2,131.2" fill="#0f6e56"/><circle cx="110" cy="110" r="3" fill="#0f172a"/><circle cx="270" cy="110" r="3" fill="#0f172a"/><text x="110" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="270" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="199" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="46" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="46" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="138.6" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="134.6" y="78.4" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: exemple Suivre la construction sur les deux figures

1. Placer O, puis F et F' à la même distance f : F' à droite pour la convergente, à gauche pour la divergente.
2. Mener de B le rayon parallèle à l'axe jusqu'au plan de la lentille, car c'est là qu'on représente la déviation.
3. Le faire ressortir : vers F' (convergente), ou dans le prolongement de la droite venant de F' (divergente).
4. Tracer le rayon BO tout droit : son croisement avec le précédent donne B'.
5. Lire : les rayons se coupent vraiment sur la première figure (réelle), seulement par un prolongement sur la seconde (virtuelle).

:::

**Et un rayon quelconque ?** Il n'est pas parallèle à l'axe, ne passe ni par O ni par F. On utilise un axe secondaire et un plan focal.

::: figure Rayon incident quelconque (bleu), axe secondaire parallèle (vert pointillé) coupant le plan focal image en F'₁ ; l'émergent semble provenir de F'₁
<svg viewBox="0 0 340 200"><title>Rayon quelconque sur une lentille divergente, construit avec l'axe secondaire parallèle et le plan focal image</title><line x1="18" y1="100" x2="324" y2="100" stroke="#94a3b8" stroke-width="1.3"/><polygon points="322.9,100 315.9,103.4 315.9,96.6" fill="#94a3b8"/><line x1="180" y1="15" x2="180" y2="185" stroke="#0f6e56" stroke-width="2.6"/><polygon points="180,15 174,7 186,7" fill="#0f6e56"/><polygon points="180,185 174,193 186,193" fill="#0f6e56"/><line x1="108" y1="46" x2="108" y2="154" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="81" y1="124.8" x2="279" y2="75.2" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="54" y1="104.5" x2="180" y2="73" stroke="#1d4ed8" stroke-width="2"/><polygon points="95.2,94.2 89.2,99.2 87.6,92.6" fill="#1d4ed8"/><line x1="108" y1="118" x2="180" y2="73" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="180" y1="73" x2="261" y2="22.4" stroke="#1d4ed8" stroke-width="2"/><polygon points="235.6,38.2 231.5,44.8 227.9,39.1" fill="#1d4ed8"/><circle cx="108" cy="118" r="3" fill="#c2410c"/><circle cx="108" cy="100" r="3" fill="#0f172a"/><circle cx="180" cy="73" r="3" fill="#0f172a"/><text x="94" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₁</text><text x="97" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="189" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><text x="189" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="108" y="41" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P')</text></svg>
:::

::: exemple Poursuivre un rayon quelconque à travers une divergente

1. Le rayon frappe la lentille en J ; sa suite est inconnue.
2. Tracer l'axe secondaire parallèle à ce rayon : lui n'est pas dévié.
3. Deux rayons incidents parallèles ressortent en passant, ou en semblant provenir, du même foyer secondaire : marquer F'₁ sur le plan focal image, ici avant la lentille.
4. L'émergent est porté par la droite (F'₁J), tracé après J ; la partie avant J reste en pointillés.

:::

::: piege
**Erreur : arrêter le rayon central au foyer, ou le dévier « comme les autres ».** La lentille dévie les autres rayons, ce qui pousse à plier aussi celui-là. Mais par O la direction est conservée.
:::

::: verifie
Sur une lentille convergente, un rayon arrive parallèlement à un axe secondaire. Par quel point passe-t-il ensuite ?

---

Par le foyer image secondaire : l'intersection de cet axe et du plan focal image.
:::

::: retenir
Deux rayons particuliers donnent B' ; pour un rayon quelconque, axe secondaire parallèle et plan focal image.
:::

## 📐 La relation de conjugaison

Le dessin montre où se forme l'image, avec la précision du crayon.
Quelle relation exacte lie les positions de A et de A' à la distance focale ?

::: propriete
**Relation de conjugaison** — Dans les conditions de Gauss, pour une lentille de centre O et de foyer image F' :

$$ 1 / OA' − 1 / OA = 1 / OF' = C $$

:::

::: figure La démonstration se lit sur deux paires de triangles semblables : (F'OJ, F'A'B') puis (OAB, OA'B')
<svg viewBox="0 0 340 180"><title>Objet AB, image A prime B prime et point J de la lentille à la hauteur de B</title><line x1="12" y1="75" x2="312" y2="75" stroke="#94a3b8" stroke-width="1.3"/><polygon points="311,75 304,78.4 304,71.6" fill="#94a3b8"/><line x1="180" y1="10" x2="180" y2="140" stroke="#0f6e56" stroke-width="2.6"/><polygon points="180,4 174,12 186,12" fill="#0f6e56"/><polygon points="180,146 174,138 186,138" fill="#0f6e56"/><line x1="30" y1="75" x2="30" y2="30" stroke="#0f172a" stroke-width="2.6"/><polygon points="30,30 34,38 26,38" fill="#0f172a"/><line x1="280" y1="75" x2="280" y2="105" stroke="#c2410c" stroke-width="2.6"/><polygon points="280,105 276,97 284,97" fill="#c2410c"/><line x1="30" y1="30" x2="180" y2="30" stroke="#1d4ed8" stroke-width="2"/><polygon points="108.5,30 101.5,33.4 101.5,26.6" fill="#1d4ed8"/><line x1="180" y1="30" x2="300" y2="120" stroke="#1d4ed8" stroke-width="2"/><polygon points="272.8,99.6 265.2,98.1 269.2,92.7" fill="#1d4ed8"/><line x1="30" y1="30" x2="180" y2="75" stroke="#0f6e56" stroke-width="2"/><polygon points="108.4,53.5 100.7,54.7 102.6,48.3" fill="#0f6e56"/><line x1="180" y1="75" x2="300" y2="111" stroke="#0f6e56" stroke-width="2"/><polygon points="291.4,108.4 283.7,109.6 285.6,103.2" fill="#0f6e56"/><circle cx="240" cy="75" r="3" fill="#0f172a"/><circle cx="180" cy="30" r="3" fill="#0f172a"/><text x="244" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="190" y="25" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><text x="171" y="89" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="30" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="30" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="282" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="280" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: exemple La démontrer (objet réel, image réelle, lentille convergente)

1. Le rayon BJ est parallèle à l'axe, donc OJ = AB (mesures algébriques).
2. Triangles F'OJ et F'A'B' : A'B' / OJ = F'A' / F'O, soit A'B' / AB = (OA' − OF') / (−OF').
3. Triangles OAB et OA'B' : A'B' / AB = OA' / OA.
4. On égale : OA' / OA = 1 − OA' / OF'.
5. On divise par OA' : 1 / OA = 1 / OA' − 1 / OF', ce qui est la relation.

:::

La relation, établie sur ce cas, reste vraie avec les mesures algébriques pour les deux natures de lentille et pour les objets et images virtuels.

::: exemple La vérifier sur un banc d'optique

Valeurs d'illustration : on déplace une lentille convergente de distance focale 25 cm devant un objet et on cherche à chaque fois l'écran qui donne une image nette.

| OA (cm) | OA' (cm) | 1 / OA (cm⁻¹) | 1 / OA' (cm⁻¹) |
| --- | --- | --- | --- |
| −100 | 33,3 | −0,0100 | 0,0300 |
| −75 | 37,5 | −0,0133 | 0,0267 |
| −50 | 50 | −0,0200 | 0,0200 |
| −37,5 | 75 | −0,0267 | 0,0133 |

1. On porte 1 / OA en abscisse et 1 / OA' en ordonnée : les points sont alignés.
2. Pente : (0,0300 − 0,0133) / (−0,0100 + 0,0267) = 1.
3. L'ordonnée à l'origine vaut 0,0300 + 0,0100 = 0,0400 cm⁻¹, soit 1 / 25 : c'est 1 / OF'.
4. On retrouve 1 / OA' = 1 / OA + 1 / OF'.

:::

::: exemple Calculer une position dans les deux cas

Valeurs d'illustration : un objet réel à 45 cm d'une lentille convergente de distance focale 15 cm ; puis un objet réel à 30 cm d'une lentille de vergence −5,0 δ.

1. Écrire les mesures algébriques avant de calculer : OA = −45 cm, OF' = +15 cm.
2. 1 / OA' = 1 / OF' + 1 / OA = 1/15 − 1/45 = 2/45, donc OA' = +22,5 cm : image réelle, après la lentille.
3. Seconde lentille : OF' = 1 / C = −20 cm et OA = −30 cm, donc 1 / OA' = −1/20 − 1/30 = −1/12, soit OA' = −12 cm : image virtuelle.

:::

::: piege
**Erreur : entrer les distances sans signe.** Sur un dessin on mesure « 45 cm », et on écrit OA = +45. L'équation donne alors une autre situation : celle d'un objet virtuel. Un objet réel a toujours OA < 0.
:::

::: verifie
Que vaut OA' quand |OA| devient très grand ?

---

1 / OA tend vers 0, donc OA' = OF' : l'image est dans le plan focal image.
:::

::: retenir
1/OA' − 1/OA = 1/OF' = C ; les signes d'abord ; OA' > 0 : image réelle, OA' < 0 : image virtuelle.
:::

## 📏 Grandissement et nature des images

Sur le mur, un projecteur donne une image plus grande que la diapositive, et renversée : on la place donc à l'envers.
Comment prévoir le sens et la taille sans dessiner ?

::: definition
**Grandissement** — Rapport des hauteurs algébriques de l'image et de l'objet :

$$ γ = A'B' / AB = OA' / OA $$

γ > 0 : image droite ; γ < 0 : renversée. |γ| > 1 : agrandie ; |γ| < 1 : réduite.
:::

En reportant OA' = γ·OA dans la conjugaison, on obtient deux écritures utiles :

$$ OA' = OF' (1 − γ)    OA = OF' (1 − γ) / γ $$

::: exemple Une diapositive agrandie 4 fois

Valeurs d'illustration : lentille convergente de distance focale 10 cm ; on veut une image réelle 4 fois plus grande.

1. Image réelle d'un objet réel par une convergente : elle est renversée, donc γ = −4.
2. OA' = 10 × (1 − (−4)) = 50 cm : place de l'écran.
3. OA = OA' / γ = −12,5 cm : la diapositive est un peu au-delà de F.

:::

Voici les cas qui découlent de la relation, pour une distance focale f ; « objet à p » signifie OA = −p (réel) ou +p (virtuel).

| Lentille | Objet | Image |
| --- | --- | --- |
| convergente | réel, p > 2f | réelle, renversée, réduite |
| convergente | réel, p = 2f | réelle, renversée, même taille |
| convergente | réel, f < p < 2f | réelle, renversée, agrandie |
| convergente | réel, p = f | à l'infini |
| convergente | réel, p < f | virtuelle, droite, agrandie (effet de loupe) |
| convergente | virtuel | réelle, droite, réduite |
| divergente | réel | virtuelle, droite, réduite, entre F' et O |
| divergente | virtuel, p < f | réelle, droite, agrandie |
| divergente | virtuel, p = f | à l'infini |
| divergente | virtuel, f < p < 2f | virtuelle, renversée, agrandie |
| divergente | virtuel, p = 2f | virtuelle, renversée, même taille |
| divergente | virtuel, p > 2f | virtuelle, renversée, réduite |

::: piege
**Erreur : lier la nature de l'image à la seule lentille (« convergente, donc image réelle »).** Les premiers tracés montrent une image réelle avec une convergente, d'où l'habitude. Mais la position de l'objet compte : une convergente donne une image virtuelle d'un objet réel placé entre F et O. Une divergente donne toujours une image virtuelle d'un objet réel ; il lui faut un objet virtuel, entre O et F, pour une image réelle.
:::

::: exemple Mise au point d'un appareil photo

Valeurs d'illustration : objectif assimilé à une lentille convergente de 35 mm de distance focale.

1. Objet très loin : image dans le plan focal, le capteur est à 35 mm.
2. Objet à 700 mm : 1 / OA' = 1/35 − 1/700 = 19/700, donc OA' ≈ 36,8 mm.
3. Il faut éloigner l'objectif du capteur d'environ 1,8 mm : un objet plus proche donne une image plus lointaine.

:::

::: piege
**Erreur : écrire γ = OA / OA'.** On pense « objet puis image » dans l'ordre du trajet. Mais γ compare l'image à l'objet, dans A'B'/AB comme dans OA'/OA : l'image est au numérateur.
:::

::: verifie
γ = +3 pour un objet réel devant une lentille. Sens, taille, et signe de OA' ?

---

Droite, trois fois plus grande ; OA' = γ·OA = 3·OA < 0 : image virtuelle.
:::

::: retenir
γ = A'B'/AB = OA'/OA ; signe : sens ; valeur absolue : taille.
:::

## 🔗 Associer deux lentilles

Un objectif réel contient plusieurs lentilles à la suite.
Que devient l'image quand la lumière en traverse deux ?

::: methode
**De proche en proche** — La première lentille L₁ donne de AB une image A₁B₁, qui sert d'**objet** à la seconde L₂. On change d'origine avec O₂A₁ = O₁A₁ − O₁O₂, puis on applique la relation à L₂. Le grandissement total est γ = γ₁ γ₂.
:::

::: exemple Deux lentilles convergentes écartées

Valeurs d'illustration : f₁ = 10 cm, f₂ = 20 cm, O₁O₂ = 20 cm, objet à 15 cm avant L₁.

1. L₁ : 1 / O₁A₁ = 1/10 − 1/15 = 1/30, donc O₁A₁ = 30 cm.
2. Vu de L₂ : O₂A₁ = 30 − 20 = +10 cm. A₁ est après L₂ : objet virtuel.
3. L₂ : 1 / O₂A₂ = 1/20 + 1/10 = 3/20, donc O₂A₂ ≈ 6,7 cm.
4. γ = (30 / (−15)) × (6,7 / 10) ≈ −1,3.

:::

::: propriete
**Lentilles accolées** — Si les deux centres optiques sont pratiquement confondus en O, l'ensemble équivaut à une lentille mince de centre O et de vergence

$$ C = C₁ + C₂ $$

En effet, 1/OA₁ − 1/OA = C₁ et 1/OA' − 1/OA₁ = C₂ : en additionnant, OA₁ disparaît.
:::

::: exemple Un ensemble accolé

Valeurs d'illustration : C₁ = +8,0 δ, C₂ = −3,0 δ, objet réel à 40 cm.

1. C = 8,0 − 3,0 = +5,0 δ : l'ensemble est convergent.
2. 1 / OA' = 5,0 + 1 / (−0,40) = 2,5 m⁻¹, donc OA' = 0,40 m.
3. γ = 0,40 / (−0,40) = −1.

:::

::: piege
**Erreur : additionner les distances focales.** Les deux « f » sont les données visibles, d'où la tentation. Mais la démonstration additionne des inverses de distances : ce sont les vergences qui s'ajoutent.
:::

::: verifie
Deux lentilles accolées de vergences +4,0 δ et −4,0 δ : effet sur un faisceau parallèle ?

---

C = 0 : l'ensemble ne fait ni converger ni diverger ; le faisceau ressort parallèle.
:::

::: retenir
L'image de la première est l'objet de la seconde ; accolées : C = C₁ + C₂, γ = γ₁ γ₂.
:::

## 🧪 Mesurer une distance focale

Sur un banc d'optique, on dispose d'un objet lumineux, d'un écran et d'une lentille sans étiquette.
Comment obtenir f avec une règle ?

::: methode
**Par la relation de conjugaison** — On place l'objet, la lentille convergente et l'écran, on règle jusqu'à l'image nette, puis on mesure OA et OA'. On calcule 1 / f = 1 / OA' − 1 / OA, avec OA < 0. Plusieurs mesures permettent de prendre une moyenne.
:::

::: methode
**Objet à l'infini et accolement** — Un objet très éloigné a son image dans le plan focal image : on mesure la distance lentille-écran. Une divergente n'en donne pas d'image sur l'écran : on l'accole à une convergente connue, de vergence C₀ > |C|, on mesure la vergence C' de l'ensemble, puis C = C' − C₀. Ne regarde jamais le Soleil à travers une lentille : risque de cécité.
:::

::: exemple Vergence d'une divergente inconnue

Valeurs d'illustration : C₀ = +10 δ ; l'ensemble accolé donne d'un objet lointain une image à 25 cm.

1. C' = 1 / 0,25 = +4,0 δ.
2. C = C' − C₀ = 4,0 − 10 = −6,0 δ.

:::

::: propriete
**Méthode de Bessel** — Objet et écran fixes, distants de D. Si D > 4f, **deux** positions O₁ et O₂ de la lentille, distantes de d, donnent une image nette, et

$$ f = (D² − d²) / (4 D) $$

:::

::: figure Objet en A et écran en A' fixes ; la lentille donne une image nette en O₁ puis en O₂
<svg viewBox="0 0 340 170"><title>Objet et écran fixes distants de D, deux positions O1 et O2 de la lentille distantes de d</title><line x1="13.2" y1="75" x2="326.8" y2="75" stroke="#94a3b8" stroke-width="1.3"/><line x1="30" y1="75" x2="30" y2="45" stroke="#0f172a" stroke-width="2.6"/><polygon points="30,45 34,53 26,53" fill="#0f172a"/><line x1="310" y1="27" x2="310" y2="123" stroke="#0f172a" stroke-width="3"/><line x1="142" y1="27" x2="142" y2="123" stroke="#0f6e56" stroke-width="2.6"/><polygon points="142,21 136,29 148,29" fill="#0f6e56"/><polygon points="142,129 136,121 148,121" fill="#0f6e56"/><line x1="198" y1="27" x2="198" y2="123" stroke="#0f6e56" stroke-width="2.6"/><polygon points="198,21 192,29 204,29" fill="#0f6e56"/><polygon points="198,129 192,121 204,121" fill="#0f6e56"/><text x="30" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="129" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="211" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><text x="298" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><line x1="170" y1="133" x2="142" y2="133" stroke="#0f172a" stroke-width="1.3"/><polygon points="142,133 150,129 150,137" fill="#0f172a"/><line x1="170" y1="133" x2="198" y2="133" stroke="#0f172a" stroke-width="1.3"/><polygon points="198,133 190,137 190,129" fill="#0f172a"/><text x="170" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text><line x1="170" y1="151" x2="30" y2="151" stroke="#0f172a" stroke-width="1.3"/><polygon points="30,151 38,147 38,155" fill="#0f172a"/><line x1="170" y1="151" x2="310" y2="151" stroke="#0f172a" stroke-width="1.3"/><polygon points="310,151 302,155 302,147" fill="#0f172a"/><text x="170" y="147" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: exemple Établir puis utiliser la formule

1. Poser x = distance objet-lentille : OA = −x et OA' = D − x.
2. La relation s'écrit 1/(D − x) + 1/x = 1/f, soit x² − D x + D f = 0.
3. Si D² − 4 D f > 0, deux racines x₁ et x₂ : leur somme vaut D, leur écart d = √(D² − 4 D f).
4. En élevant au carré : f = (D² − d²) / (4 D).
5. Comme x₁ + x₂ = D, passer de O₁ à O₂ échange les distances lentille-objet et lentille-écran.
6. Valeurs d'illustration : D = 100 cm et d = 20 cm donnent f = (10 000 − 400) / 400 = 24 cm.

:::

::: propriete
**Méthode de Silbermann** — On rapproche l'écran de l'objet jusqu'à ne trouver qu'**une** position : la racine est double, d = 0, la lentille est au milieu, et

$$ f = D / 4 $$

En dessous de D = 4f, aucune position ne donne d'image sur l'écran.
:::

::: piege
**Erreur : écrire f = D / 4 avec n'importe quel montage.** La formule est courte, donc tentante. Elle ne vaut que si la position nette est unique ; sinon il faut mesurer aussi d.
:::

::: verifie
Dans la méthode de Silbermann, quelle est la valeur de γ ?

---

La lentille est au milieu : OA' = −OA, donc γ = −1 : image de même taille, renversée.
:::

::: retenir
Conjugaison : 1/f = 1/OA' − 1/OA ; infini : f = distance à l'écran ; divergente : C = C' − C₀ ; Bessel : (D² − d²)/(4D) ; Silbermann : D/4.
:::
