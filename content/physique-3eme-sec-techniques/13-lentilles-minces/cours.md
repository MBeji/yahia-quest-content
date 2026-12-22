# 🔎 Les lentilles minces — prévoir où se forme une image

> 💡 «Un foyer, un centre optique et une seule relation : de quoi prévoir ce que verra un écran avant même de l'avoir posé.»

La loupe du philatéliste, le projecteur d'une salle de classe, l'objectif d'un appareil photo : chacun fabrique une image avec une lentille. Ce chapitre suit huit notions : le vocabulaire des objets et des images, la lentille mince et ses deux familles, ses foyers, sa vergence, la construction de l'image, les différents cas, la relation de conjugaison, puis les instruments. Les distances mesurées le long de l'axe sont des mesures algébriques : on oriente l'axe dans le sens de la lumière, ici de la gauche vers la droite, avec l'origine au centre de la lentille.

## 👁️ Points conjugués, objets et images

Tu vises la fenêtre de la classe avec une loupe : une petite fenêtre se dessine sur ton cahier. Ailleurs, la même loupe te montre des lettres grossies que ton cahier ne recevra jamais.
Qu'est-ce qu'une image, exactement, et quand peut-on la recueillir ?

::: definition
**Système optique, image, points conjugués** — Un système optique est un milieu transparent limité par des surfaces polies (loupe, prisme, jumelles). Si les rayons issus d'un point A ressortent du système en passant tous par un même point A', alors A' est l'**image** de A : A et A' sont **conjugués**. Par le retour inverse de la lumière, un point source placé en A' aurait son image en A.
:::

On distingue deux natures, pour l'objet comme pour l'image :

| | réel | virtuel |
|---|---|---|
| **point objet** (rayons qui arrivent) | les rayons partent de lui | les prolongements des rayons incidents s'y coupent |
| **point image** (rayons qui sortent) | les rayons s'y croisent | les prolongements des rayons émergents s'y coupent |

::: figure Objet virtuel : les rayons arrivaient vers P ; en pointillés, leurs prolongements. L'image P' est ici réelle
<svg viewBox="0 0 340 170"><title>Des rayons convergents, dont les prolongements se coupent en P derrière la lentille, se coupent réellement en P prime</title><line x1="7" y1="85" x2="319" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="150" y1="25.2" x2="150" y2="144.8" stroke="#0f172a" stroke-width="2.2"/><polygon points="150,23.2 144.5,33.2 155.5,33.2" fill="#0f172a"/><polygon points="150,146.8 144.5,136.8 155.5,136.8" fill="#0f172a"/><line x1="20" y1="2.7" x2="150" y2="46" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="88.3,25.4 80.6,26.5 82.8,19.9" fill="#1d4ed8"/><line x1="150" y1="46" x2="267" y2="85" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="150" y1="46" x2="312.5" y2="154.3" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="274.8,129.2 267,128.2 270.9,122.4" fill="#1d4ed8"/><line x1="20" y1="167.3" x2="150" y2="124" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="88.3,144.6 82.8,150.1 80.6,143.5" fill="#1d4ed8"/><line x1="150" y1="124" x2="267" y2="85" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="150" y1="124" x2="312.5" y2="15.7" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="274.8,40.8 270.9,47.6 267,41.8" fill="#1d4ed8"/><circle cx="267" cy="85" r="2.8" fill="#0f172a"/><text x="267" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><circle cx="208.5" cy="85" r="2.8" fill="#0f172a"/><text x="208.5" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P'</text><circle cx="150" cy="85" r="2.8" fill="#0f172a"/><text x="159" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: figure Image virtuelle : après la lentille, les rayons s'écartent ; seuls leurs prolongements se coupent en A'
<svg viewBox="0 0 340 170"><title>Des rayons issus de A sortent divergents ; leurs prolongements se coupent en A prime du côté de A</title><line x1="20" y1="85" x2="332" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="215" y1="25.2" x2="215" y2="144.8" stroke="#0f172a" stroke-width="2.2"/><polygon points="215,23.2 209.5,33.2 220.5,33.2" fill="#0f172a"/><polygon points="215,146.8 209.5,136.8 220.5,136.8" fill="#0f172a"/><line x1="156.5" y1="85" x2="215" y2="53.8" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.8,67.8 184.3,74.1 181,68" fill="#1d4ed8"/><line x1="215" y1="53.8" x2="329.4" y2="23.3" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="275.6,37.6 269.7,42.8 267.9,36.1" fill="#1d4ed8"/><line x1="215" y1="53.8" x2="98" y2="85" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="156.5" y1="85" x2="215" y2="116.2" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.8,102.2 181,102 184.3,95.9" fill="#1d4ed8"/><line x1="215" y1="116.2" x2="329.4" y2="146.7" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="275.6,132.4 267.9,133.9 269.7,127.2" fill="#1d4ed8"/><line x1="215" y1="116.2" x2="98" y2="85" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="156.5" cy="85" r="2.8" fill="#0f172a"/><text x="156.5" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="98" cy="85" r="2.8" fill="#0f6e56"/><text x="98" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><circle cx="215" cy="85" r="2.8" fill="#0f172a"/><text x="224" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: exemple Classer l'objet et l'image d'une lentille

Valeurs d'illustration : un faisceau arrive sur une lentille en se resserrant vers un point P situé 9 cm derrière elle. La lentille le resserre davantage, et les rayons se croisent en P', 4,5 cm derrière elle.

1. Regarder les rayons qui **arrivent** : ils n'ont pas encore atteint P quand la lentille les intercepte. Seuls leurs prolongements passeraient par P, donc P est un objet **virtuel**.
2. Regarder les rayons qui **sortent** : ils se croisent vraiment en P', donc P' est une image **réelle**.
3. En déduire : un écran placé en P' montre un point lumineux, parce que de la lumière y arrive réellement.

:::

::: piege
**Erreur : décider de la nature d'après le côté où le point est dessiné.** Le côté ne suffit pas à raisonner : regarde si ce sont les rayons eux-mêmes, ou seulement leurs prolongements, qui passent par le point.
:::

::: propriete
**Ce qu'il faut savoir** — Une image réelle s'observe sur un écran. Une image virtuelle s'observe en regardant dans le système optique. Un objet très éloigné envoie un faisceau pratiquement parallèle.
:::

::: verifie
Une image est visible à travers un instrument, mais aucune position d'un écran ne la montre. Quelle est sa nature ?

---

Elle est virtuelle : seuls les prolongements des rayons émergents s'y coupent, aucune lumière n'y converge.
:::

::: retenir
Les rayons se croisent : réel. Leurs prolongements se croisent : virtuel.
:::

## 🔍 La lentille mince et ses deux familles

Dans un tiroir, deux verres ronds se ressemblent. L'un grossit les lettres d'un journal, l'autre les rapetisse.
Comment les reconnaître à coup sûr, sans rien mesurer d'autre que ce que l'on voit ?

::: definition
**Lentille mince** — Une lentille est un milieu transparent limité par deux surfaces sphériques, ou par une surface sphérique et une surface plane. Elle est mince lorsque son épaisseur e au centre est petite devant son diamètre D (ou devant les rayons de courbure de ses faces).
:::

::: figure En haut : biconvexe, plan-convexe, ménisque convergent (bords minces) et le symbole de la lentille convergente. En bas : biconcave, plan-concave, ménisque divergent (bords épais) et le symbole de la lentille divergente
<svg viewBox="0 0 340 230"><title>En haut trois profils à bords minces et le symbole d'une lentille convergente ; en bas trois profils à bords épais et le symbole d'une lentille divergente</title><path d="M40,20 Q66,65 40,110 Q14,65 40,20 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><path d="M94,20 Q134,65 94,110 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><path d="M151,20 Q192,65 151,110 Q168,65 151,20 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><path d="M24,125 L56,125 Q36,170 56,215 L24,215 Q44,170 24,125 Z" fill="#b91c1c" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><path d="M86,125 L114,125 Q94,170 114,215 L86,215 Z" fill="#b91c1c" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><path d="M144,125 L168,125 Q178,170 168,215 L144,215 Q170,170 144,125 Z" fill="#b91c1c" fill-opacity="0.14" stroke="#0f172a" stroke-width="2"/><line x1="215" y1="12" x2="215" y2="228" stroke="#94a3b8" stroke-width="1"/><line x1="265" y1="25" x2="265" y2="105" stroke="#0f172a" stroke-width="2.2"/><polygon points="265,23 259.5,33 270.5,33" fill="#0f172a"/><polygon points="265,107 259.5,97 270.5,97" fill="#0f172a"/><line x1="265" y1="132" x2="265" y2="208" stroke="#0f172a" stroke-width="2.2"/><polygon points="259.5,126 270.5,126 265,135" fill="#0f172a"/><polygon points="259.5,214 270.5,214 265,205" fill="#0f172a"/></svg>
:::

| Test | Lentille convergente | Lentille divergente |
|---|---|---|
| forme | bords plus minces que le centre | bords plus épais que le centre |
| texte regardé de près | paraît plus grand | paraît plus petit |
| faisceau parallèle | ressort convergent | ressort divergent |

::: exemple Identifier un verre inconnu

Valeurs d'illustration : un verre a une épaisseur de 2 mm au centre et de 5 mm au bord, pour un diamètre de 40 mm.

1. Vérifier qu'il est mince : 5 mm restent petits devant 40 mm.
2. Comparer centre et bord : 2 mm < 5 mm, les bords sont plus épais, donc la lentille est **divergente**.
3. Prévoir les deux autres tests pour confirmer : un texte regardé à travers paraît plus petit, et un faisceau parallèle ressort en s'écartant.

:::

::: piege
**Erreur : juger à la courbure d'une seule face.** Un ménisque a une face bombée et une face creuse, et il peut être convergent ou divergent. Compare toujours l'épaisseur au centre à l'épaisseur au bord.
:::

::: propriete
**Ce qu'il faut savoir** — Les bords d'une lentille convergente ne sont pas toujours pointus : ils sont seulement plus minces que son centre.
:::

::: verifie
Un ménisque est plus épais au centre qu'au bord. Que fait-il d'un faisceau parallèle ?

---

Ses bords sont plus minces que son centre : il est convergent, donc le faisceau ressort convergent.
:::

::: retenir
Bords minces : convergente. Bords épais : divergente.
:::

## 🎯 Centre optique, axes, foyers et plans focaux

Des rayons de soleil traversent une loupe et se rassemblent en une tache minuscule. Penche un peu la loupe : la tache ne disparaît pas, mais elle n'est plus sur l'axe de la loupe.
Où vont les rayons d'un faisceau parallèle, selon sa direction ?

::: definition
**Centre optique et axes** — Le centre optique O est le point de la lentille qu'un rayon traverse sans être dévié. L'axe optique principal joint les centres de courbure des faces. Toute autre droite passant par O est un axe optique secondaire.
:::

::: definition
**Foyers principaux** — Un faisceau parallèle à l'axe principal ressort en passant (lentille convergente) ou en semblant provenir (lentille divergente) d'un point F' de l'axe : le **foyer principal image**. Le **foyer principal objet** F est le symétrique de F' par rapport à la lentille.
:::

::: figure Lentille convergente : F' est après la lentille
<svg viewBox="0 0 340 160"><title>Lentille convergente : les rayons parallèles à l'axe convergent au foyer image F prime, situé après la lentille</title><line x1="10" y1="80" x2="330" y2="80" stroke="#94a3b8" stroke-width="1.4"/><line x1="160" y1="18" x2="160" y2="142" stroke="#0f172a" stroke-width="2.2"/><polygon points="160,16 154.5,26 165.5,26" fill="#0f172a"/><polygon points="160,144 154.5,134 165.5,134" fill="#0f172a"/><line x1="20" y1="40" x2="160" y2="40" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,40 86.5,43.5 86.5,36.5" fill="#1d4ed8"/><line x1="160" y1="40" x2="310" y2="106.7" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="223.2,68.1 215.4,68.4 218.2,62" fill="#1d4ed8"/><line x1="20" y1="60" x2="160" y2="60" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,60 86.5,63.5 86.5,56.5" fill="#1d4ed8"/><line x1="160" y1="60" x2="310" y2="93.3" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="223.4,74.1 215.8,76 217.3,69.2" fill="#1d4ed8"/><line x1="20" y1="100" x2="160" y2="100" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,100 86.5,103.5 86.5,96.5" fill="#1d4ed8"/><line x1="160" y1="100" x2="310" y2="66.7" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="223.4,85.9 217.3,90.8 215.8,84" fill="#1d4ed8"/><line x1="20" y1="120" x2="160" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,120 86.5,123.5 86.5,116.5" fill="#1d4ed8"/><line x1="160" y1="120" x2="310" y2="53.3" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="223.2,91.9 218.2,98 215.4,91.6" fill="#1d4ed8"/><circle cx="250" cy="80" r="2.8" fill="#0f172a"/><text x="250" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="70" cy="80" r="2.8" fill="#0f172a"/><text x="70" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><circle cx="160" cy="80" r="2.8" fill="#0f172a"/><text x="169" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: figure Lentille divergente : F' est avant la lentille, sur les prolongements des rayons émergents ; F est après
<svg viewBox="0 0 340 160"><title>Lentille divergente : les rayons sortent en s'écartant ; leurs prolongements passent par F prime, situé avant la lentille</title><line x1="10" y1="80" x2="330" y2="80" stroke="#94a3b8" stroke-width="1.4"/><line x1="160" y1="18" x2="160" y2="142" stroke="#0f172a" stroke-width="2.2"/><polygon points="154.5,12 165.5,12 160,21" fill="#0f172a"/><polygon points="154.5,148 165.5,148 160,139" fill="#0f172a"/><line x1="20" y1="40" x2="160" y2="40" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,40 86.5,43.5 86.5,36.5" fill="#1d4ed8"/><line x1="160" y1="40" x2="232" y2="8" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="192,25.8 187,31.8 184.2,25.4" fill="#1d4ed8"/><line x1="70" y1="80" x2="160" y2="40" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="20" y1="60" x2="160" y2="60" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,60 86.5,63.5 86.5,56.5" fill="#1d4ed8"/><line x1="160" y1="60" x2="232" y2="44" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="192.2,52.8 186.1,57.8 184.6,50.9" fill="#1d4ed8"/><line x1="70" y1="80" x2="160" y2="60" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="20" y1="100" x2="160" y2="100" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,100 86.5,103.5 86.5,96.5" fill="#1d4ed8"/><line x1="160" y1="100" x2="232" y2="116" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="192.2,107.2 184.6,109.1 186.1,102.2" fill="#1d4ed8"/><line x1="70" y1="80" x2="160" y2="100" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="20" y1="120" x2="160" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="93.5,120 86.5,123.5 86.5,116.5" fill="#1d4ed8"/><line x1="160" y1="120" x2="232" y2="152" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="192,134.2 184.2,134.6 187,128.2" fill="#1d4ed8"/><line x1="70" y1="80" x2="160" y2="120" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><circle cx="70" cy="80" r="2.8" fill="#0f172a"/><text x="70" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="250" cy="80" r="2.8" fill="#0f172a"/><text x="250" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><circle cx="160" cy="80" r="2.8" fill="#0f172a"/><text x="169" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

Le plan perpendiculaire à l'axe et passant par F' est le **plan focal image** ; celui qui passe par F est le **plan focal objet**. Leurs points hors de l'axe sont les foyers secondaires.

::: figure Convergente : un faisceau parallèle à un axe secondaire (tirets) converge au foyer secondaire image F'₁, dans le plan focal image
<svg viewBox="0 0 340 200"><title>Faisceau parallèle à un axe secondaire sur une lentille convergente : il converge en F prime 1 dans le plan focal image</title><line x1="10" y1="90" x2="330" y2="90" stroke="#94a3b8" stroke-width="1.4"/><line x1="160" y1="24" x2="160" y2="156" stroke="#0f172a" stroke-width="2.2"/><polygon points="160,22 154.5,32 165.5,32" fill="#0f172a"/><polygon points="160,158 154.5,148 165.5,148" fill="#0f172a"/><line x1="260" y1="165" x2="260" y2="15" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="2 3"/><line x1="50" y1="62.5" x2="290" y2="122.5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><line x1="50" y1="17.5" x2="160" y2="45" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,32.1 100.8,33.8 102.5,27" fill="#1d4ed8"/><line x1="160" y1="45" x2="290" y2="136" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="221.4,88 213.6,86.8 217.6,81.1" fill="#1d4ed8"/><line x1="50" y1="42.5" x2="160" y2="70" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,57.1 100.8,58.8 102.5,52" fill="#1d4ed8"/><line x1="160" y1="70" x2="290" y2="128.5" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="221.7,97.8 213.9,98.1 216.7,91.7" fill="#1d4ed8"/><line x1="50" y1="97.5" x2="160" y2="125" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,112.1 100.8,113.8 102.5,107" fill="#1d4ed8"/><line x1="160" y1="125" x2="290" y2="112" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="222,118.8 215.4,123 214.7,116" fill="#1d4ed8"/><circle cx="260" cy="115" r="2.8" fill="#0f172a"/><text x="256" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'₁</text><circle cx="260" cy="90" r="2.8" fill="#0f172a"/><text x="270" y="83" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="160" cy="90" r="2.8" fill="#0f172a"/><text x="169" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: figure Divergente : les prolongements des rayons émergents passent par F'₁, dans le plan focal image, situé avant la lentille
<svg viewBox="0 0 340 200"><title>Faisceau parallèle à un axe secondaire sur une lentille divergente : les prolongements des rayons émergents passent par F prime 1</title><line x1="10" y1="90" x2="330" y2="90" stroke="#94a3b8" stroke-width="1.4"/><line x1="160" y1="24" x2="160" y2="156" stroke="#0f172a" stroke-width="2.2"/><polygon points="154.5,18 165.5,18 160,27" fill="#0f172a"/><polygon points="154.5,162 165.5,162 160,153" fill="#0f172a"/><line x1="60" y1="165" x2="60" y2="15" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="2 3"/><line x1="50" y1="62.5" x2="235" y2="108.8" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><line x1="50" y1="17.5" x2="160" y2="45" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,32.1 100.8,33.8 102.5,27" fill="#1d4ed8"/><line x1="160" y1="45" x2="235" y2="30" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="197.2,37.6 191,42.4 189.6,35.5" fill="#1d4ed8"/><line x1="60" y1="65" x2="160" y2="45" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="50" y1="42.5" x2="160" y2="70" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,57.1 100.8,58.8 102.5,52" fill="#1d4ed8"/><line x1="160" y1="70" x2="235" y2="73.8" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="197.2,71.9 190.1,75 190.4,68" fill="#1d4ed8"/><line x1="60" y1="65" x2="160" y2="70" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="50" y1="97.5" x2="160" y2="125" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="108.4,112.1 100.8,113.8 102.5,107" fill="#1d4ed8"/><line x1="160" y1="125" x2="235" y2="170" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="196.8,147.1 188.9,146.5 192.5,140.4" fill="#1d4ed8"/><line x1="60" y1="65" x2="160" y2="125" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="4 3"/><circle cx="60" cy="65" r="2.8" fill="#0f172a"/><text x="45" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'₁</text><circle cx="60" cy="90" r="2.8" fill="#0f172a"/><text x="49" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="160" cy="90" r="2.8" fill="#0f172a"/><text x="169" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: figure Plan focal objet : la lumière issue de F₁ ressort en un faisceau parallèle à l'axe secondaire (F₁O)
<svg viewBox="0 0 340 170"><title>Une source en F1, dans le plan focal objet, donne un faisceau émergent parallèle à l'axe secondaire F1 O</title><line x1="30" y1="80" x2="330" y2="80" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="18" x2="170" y2="142" stroke="#0f172a" stroke-width="2.2"/><polygon points="170,16 164.5,26 175.5,26" fill="#0f172a"/><polygon points="170,144 164.5,134 175.5,134" fill="#0f172a"/><line x1="70" y1="150" x2="70" y2="10" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="2 3"/><line x1="70" y1="50" x2="245" y2="102.5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><line x1="70" y1="50" x2="170" y2="30" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="123.4,39.3 117.3,44.1 115.9,37.3" fill="#1d4ed8"/><line x1="170" y1="30" x2="310" y2="72" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="257.4,56.2 249.6,57.5 251.7,50.8" fill="#1d4ed8"/><line x1="70" y1="50" x2="170" y2="55" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="123.5,52.7 116.3,55.8 116.7,48.8" fill="#1d4ed8"/><line x1="170" y1="55" x2="310" y2="97" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="257.4,81.2 249.6,82.5 251.7,75.8" fill="#1d4ed8"/><line x1="70" y1="50" x2="170" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="122.9,87 115.1,85.9 119.1,80.1" fill="#1d4ed8"/><line x1="170" y1="120" x2="310" y2="162" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="257.4,146.2 249.6,147.5 251.7,140.8" fill="#1d4ed8"/><circle cx="70" cy="50" r="2.8" fill="#0f172a"/><text x="58" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁</text><circle cx="70" cy="80" r="2.8" fill="#0f172a"/><text x="61" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><circle cx="170" cy="80" r="2.8" fill="#0f172a"/><text x="179" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: exemple Placer le foyer secondaire d'un faisceau incliné

Valeurs d'illustration : une lentille convergente a OF' = 20 cm. Un faisceau parallèle descendant fait 8° avec l'axe principal.

1. Tracer l'axe secondaire parallèle au faisceau : c'est le rayon qui passe par O, et il n'est pas dévié.
2. Le couper par le plan focal image : le point obtenu est F'₁, où se croisent tous les rayons émergents.
3. Calculer sa distance à l'axe dans le triangle OF'F'₁ : F'F'₁ = OF' tan 8° = 20 × 0,1405 ≈ 2,8 cm, sous l'axe puisque le faisceau descend.

:::

::: piege
**Erreur : faire converger tout faisceau parallèle en F'.** Seul le faisceau parallèle à l'axe principal va en F'. Incliné, il va en un foyer secondaire du même plan focal.
:::

::: propriete
**Ce qu'il faut savoir** — Par retour inverse, pour une lentille convergente, un rayon qui passe par F ressort parallèle à l'axe principal. Pour une lentille divergente, c'est un rayon qui **se dirige vers** F (situé après la lentille) qui ressort parallèle à l'axe.
:::

::: verifie
Un faisceau parallèle monte (vers la droite) en traversant une lentille convergente. F'₁ est-il au-dessus ou au-dessous de F' ?

---

Au-dessus : l'axe secondaire par O, parallèle au faisceau, monte lui aussi jusqu'au plan focal image.
:::

::: retenir
Un faisceau parallèle se rassemble (ou semble se rassembler) en un point du plan focal image.
:::

## 📐 Distance focale, vergence et conditions de Gauss

Deux loupes, deux taches de soleil : l'une se forme à 5 cm du verre, l'autre à 20 cm. La première dévie davantage la lumière.
Comment chiffrer cette puissance de déviation, et à quelles conditions l'image reste-t-elle nette ?

::: definition
**Distance focale et vergence** — La distance focale f est la valeur absolue de OF', toujours positive. La **vergence** C est algébrique : C = 1 / OF', avec OF' = +f pour une lentille convergente et OF' = −f pour une divergente. Elle s'exprime en **dioptries** (δ), avec f en mètres.
:::

$$ C = 1 / OF' $$

Plus la vergence est grande en valeur absolue, plus la lentille dévie la lumière, et plus ses foyers sont proches d'elle.

::: exemple Passer de la focale à la vergence, et l'inverse

1. Lentille convergente de f = 8,0 cm : convertir d'abord, f = 0,080 m. OF' = +0,080 m, donc C = 1 / 0,080 = +12,5 δ.
2. Lentille de vergence C = −4,0 δ : le signe dit qu'elle est divergente.
3. Sa distance focale vaut f = 1 / |C| = 1 / 4,0 = 0,25 m, soit 25 cm, et OF' = −25 cm.

:::

::: piege
**Erreur : calculer C = 1 / f avec f en centimètres.** Pour f = 8,0 cm, on trouverait 0,125 au lieu de 12,5 δ, cent fois trop peu. La dioptrie vaut 1 m⁻¹.
:::

Quand la lumière traverse toute la surface d'une lentille, les rayons passant près des bords ne se croisent pas au même point que les rayons du centre : l'image se borde d'un halo (lumière parasite) ou se déforme.

::: figure Sans diaphragme (schéma qualitatif) : les rayons des bords (rouges) coupent l'axe avant ceux du centre (bleus)
<svg viewBox="0 0 340 150"><title>Sans diaphragme : les rayons passant près des bords coupent l'axe avant ceux passant près du centre</title><line x1="15" y1="75" x2="320" y2="75" stroke="#94a3b8" stroke-width="1.4"/><line x1="120" y1="15" x2="120" y2="135" stroke="#0f172a" stroke-width="2.2"/><polygon points="120,13 114.5,23 125.5,23" fill="#0f172a"/><polygon points="120,137 114.5,127 125.5,127" fill="#0f172a"/><line x1="20" y1="63" x2="120" y2="63" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="73.5,63 66.5,66.5 66.5,59.5" fill="#1d4ed8"/><line x1="120" y1="63" x2="310" y2="80.5" stroke="#1d4ed8" stroke-width="1.6"/><line x1="20" y1="87" x2="120" y2="87" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="73.5,87 66.5,90.5 66.5,83.5" fill="#1d4ed8"/><line x1="120" y1="87" x2="310" y2="69.5" stroke="#1d4ed8" stroke-width="1.6"/><line x1="20" y1="25" x2="120" y2="25" stroke="#b91c1c" stroke-width="1.6"/><polygon points="73.5,25 66.5,28.5 66.5,21.5" fill="#b91c1c"/><line x1="120" y1="25" x2="270" y2="100" stroke="#b91c1c" stroke-width="1.6"/><line x1="20" y1="125" x2="120" y2="125" stroke="#b91c1c" stroke-width="1.6"/><polygon points="73.5,125 66.5,128.5 66.5,121.5" fill="#b91c1c"/><line x1="120" y1="125" x2="270" y2="50" stroke="#b91c1c" stroke-width="1.6"/></svg>
:::

::: figure Avec un diaphragme, surface opaque percée en son centre : seuls les rayons proches du centre passent
<svg viewBox="0 0 340 150"><title>Avec un diaphragme : seuls les rayons proches du centre traversent et se coupent au même point</title><line x1="15" y1="75" x2="320" y2="75" stroke="#94a3b8" stroke-width="1.4"/><line x1="120" y1="15" x2="120" y2="135" stroke="#0f172a" stroke-width="2.2"/><polygon points="120,13 114.5,23 125.5,23" fill="#0f172a"/><polygon points="120,137 114.5,127 125.5,127" fill="#0f172a"/><line x1="20" y1="63" x2="120" y2="63" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="73.5,63 66.5,66.5 66.5,59.5" fill="#1d4ed8"/><line x1="120" y1="63" x2="310" y2="80.5" stroke="#1d4ed8" stroke-width="1.6"/><line x1="20" y1="87" x2="120" y2="87" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="73.5,87 66.5,90.5 66.5,83.5" fill="#1d4ed8"/><line x1="120" y1="87" x2="310" y2="69.5" stroke="#1d4ed8" stroke-width="1.6"/><line x1="20" y1="25" x2="112" y2="25" stroke="#b91c1c" stroke-width="1.6"/><polygon points="69.5,25 62.5,28.5 62.5,21.5" fill="#b91c1c"/><line x1="20" y1="125" x2="112" y2="125" stroke="#b91c1c" stroke-width="1.6"/><polygon points="69.5,125 62.5,128.5 62.5,121.5" fill="#b91c1c"/><line x1="112" y1="13" x2="112" y2="53" stroke="#0f172a" stroke-width="5"/><line x1="112" y1="97" x2="112" y2="137" stroke="#0f172a" stroke-width="5"/></svg>
:::

::: propriete
**Conditions de Gauss** — Une lentille donne des images nettes si le faisceau la traverse près de son centre optique et si les rayons sont peu inclinés sur l'axe principal. Tout ce qui suit suppose ces conditions remplies. Le diaphragme y aide, au prix d'une image moins lumineuse.
:::

::: verifie
Quelle est la distance focale d'une lentille de vergence +20 δ ?

---

f = 1 / 20 = 0,050 m, soit 5,0 cm ; C est positive, la lentille est convergente.
:::

::: retenir
C = 1 / OF' en dioptries : positive pour une convergente, négative pour une divergente. Images nettes dans les conditions de Gauss.
:::

## ✏️ Construire l'image donnée par une lentille convergente

Un photographe veut savoir à l'avance où placer le capteur. Une feuille, une règle et un crayon suffisent.
Quels rayons tracer, parmi tous ceux qui partent d'un point ?

::: methode
**Les trois rayons particuliers** — Depuis le point B de l'objet :

1. le rayon passant par O n'est pas dévié ;
2. le rayon parallèle à l'axe principal émerge en passant par F' ;
3. le rayon passant par F émerge parallèlement à l'axe principal.

Deux d'entre eux suffisent : B' est leur point de concours (ou celui de leurs prolongements). Pour un objet AB perpendiculaire à l'axe, avec A sur l'axe, A' est le pied de la perpendiculaire à l'axe passant par B'.
:::

::: figure f = 3 cm, AB = 2 cm, OA = −7,5 cm (même échelle sur les deux axes) : les trois rayons se coupent en B'
<svg viewBox="0 0 340 190"><title>Construction de l'image d'un objet AB par une lentille convergente avec les trois rayons particuliers</title><line x1="8.5" y1="85" x2="333.4" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="16.6" x2="170" y2="153.4" stroke="#0f172a" stroke-width="2.2"/><polygon points="170,14.6 164.5,24.6 175.5,24.6" fill="#0f172a"/><polygon points="170,155.4 164.5,145.4 175.5,145.4" fill="#0f172a"/><line x1="27.5" y1="85" x2="27.5" y2="47" stroke="#0f172a" stroke-width="2.6"/><polygon points="27.5,47 23,55 32,55" fill="#0f172a"/><line x1="27.5" y1="47" x2="170" y2="47" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="102.2,47 95.2,50.5 95.2,43.5" fill="#1d4ed8"/><line x1="170" y1="47" x2="322" y2="148.3" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="226.1,84.4 218.3,83.4 222.2,77.6" fill="#1d4ed8"/><line x1="27.5" y1="47" x2="170" y2="85" stroke="#b91c1c" stroke-width="1.6"/><polygon points="102.1,66.9 94.5,68.5 96.3,61.7" fill="#b91c1c"/><line x1="170" y1="85" x2="322" y2="125.5" stroke="#b91c1c" stroke-width="1.6"/><polygon points="264.6,110.2 256.9,111.8 258.7,105" fill="#b91c1c"/><line x1="27.5" y1="47" x2="170" y2="110.3" stroke="#0f6e56" stroke-width="1.6"/><polygon points="101.9,80.1 94.1,80.4 97,74" fill="#0f6e56"/><line x1="170" y1="110.3" x2="322" y2="110.3" stroke="#0f6e56" stroke-width="1.6"/><polygon points="279.9,110.3 272.9,113.8 272.9,106.8" fill="#0f6e56"/><line x1="265" y1="85" x2="265" y2="110.3" stroke="#0f6e56" stroke-width="2.6"/><polygon points="265,110.3 260.5,102.3 269.5,102.3" fill="#0f6e56"/><circle cx="27.5" cy="85" r="2.8" fill="#0f172a"/><text x="25.5" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="17.5" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="265" cy="85" r="2.8" fill="#0f6e56"/><text x="267" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><text x="267" y="127.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B'</text><circle cx="227" cy="85" r="2.8" fill="#0f172a"/><text x="231" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="113" cy="85" r="2.8" fill="#0f172a"/><text x="113" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="161" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: exemple Lire la construction et la contrôler

1. Placer O, puis F' à 3 cm après la lentille et F à 3 cm avant, et dessiner AB à 7,5 cm avant O.
2. Tracer deux rayons depuis B ; leur point de concours est B'.
3. Mesurer : A' est à 5,0 cm après O, B' est sous l'axe et A'B' vaut environ 1,3 cm.
4. Contrôler avec le troisième rayon : il doit passer par le même point B'.

:::

Un rayon **quelconque**, qui n'est aucun des trois, se construit avec un foyer secondaire : on trace par O la parallèle à ce rayon, on repère F'₁ où elle coupe le plan focal image, et l'émergent part du point d'incidence I en passant par F'₁.

::: figure Le rayon bleu arrive en I ; l'axe secondaire parallèle (tirets verts) donne F'₁ dans le plan focal image
<svg viewBox="0 0 340 185"><title>Rayon incident quelconque arrivant en I : la parallèle tracée par O coupe le plan focal image en F prime 1, par où passe le rayon émergent</title><line x1="3" y1="100" x2="332" y2="100" stroke="#94a3b8" stroke-width="1.4"/><line x1="150" y1="25.2" x2="150" y2="174.8" stroke="#0f172a" stroke-width="2.2"/><polygon points="150,23.2 144.5,33.2 155.5,33.2" fill="#0f172a"/><polygon points="150,176.8 144.5,166.8 155.5,166.8" fill="#0f172a"/><line x1="206" y1="135.2" x2="206" y2="34" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="2 3"/><line x1="10" y1="100" x2="150" y2="56" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="83.3,77 77.7,82.4 75.6,75.7" fill="#1d4ed8"/><line x1="66" y1="126.4" x2="248" y2="69.2" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><line x1="150" y1="56" x2="332" y2="141.8" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="262.4,109 254.5,109.2 257.5,102.8" fill="#1d4ed8"/><circle cx="206" cy="82.4" r="2.8" fill="#0f172a"/><text x="212" y="74.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'₁</text><circle cx="206" cy="100" r="2.8" fill="#0f172a"/><text x="200" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="94" cy="100" r="2.8" fill="#0f172a"/><text x="94" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><circle cx="150" cy="100" r="2.8" fill="#0f172a"/><text x="141" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><circle cx="150" cy="56" r="2.8" fill="#0f172a"/><text x="142" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text></svg>
:::

::: piege
**Erreur : faire passer par F' le rayon issu de F.** Les deux règles sont symétriques et se confondent vite : parallèle à l'axe à l'entrée, il passe par F' à la sortie ; passant par F à l'entrée, il est parallèle à la sortie.
:::

::: verifie
Avec F et F' à 3 cm, un rayon issu de B passe par F avant d'atteindre la lentille. Comment ressort-il ?

---

Parallèlement à l'axe principal.
:::

::: retenir
Deux rayons particuliers suffisent ; le troisième sert de contrôle.
:::

## 🧭 Ce que devient l'image selon la position de l'objet

Sur un banc d'optique, tu fais glisser un objet lumineux vers une lentille convergente. L'image sur l'écran recule, grandit, puis disparaît.
Comment la nature de l'image change-t-elle avec la distance d = |OA| de l'objet réel ?

| Objet réel à la distance d | Image | Usage |
|---|---|---|
| d > 2f | réelle, renversée, plus petite | objectif photo, cristallin |
| d = 2f | réelle, renversée, même taille, à la distance 2f | |
| f < d < 2f | réelle, renversée, plus grande | projecteurs |
| d = f | à l'infini | phares (faisceau parallèle) |
| d < f | virtuelle, droite, plus grande | loupe |

::: figure Cas d < f : les rayons émergents divergent, leurs prolongements (pointillés) se coupent en B'
<svg viewBox="0 0 340 200"><title>Objet entre F et la lentille : les rayons sortent divergents et leurs prolongements forment l'image virtuelle A prime B prime</title><line x1="20" y1="105" x2="331.6" y2="105" stroke="#94a3b8" stroke-width="1.4"/><line x1="210" y1="21.4" x2="210" y2="188.6" stroke="#0f172a" stroke-width="2.2"/><polygon points="210,19.4 204.5,29.4 215.5,29.4" fill="#0f172a"/><polygon points="210,190.6 204.5,180.6 215.5,180.6" fill="#0f172a"/><line x1="164.4" y1="105" x2="164.4" y2="74.6" stroke="#0f172a" stroke-width="2.6"/><polygon points="164.4,74.6 159.9,82.6 168.9,82.6" fill="#0f172a"/><line x1="164.4" y1="74.6" x2="210" y2="74.6" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="190.7,74.6 183.7,78.1 183.7,71.1" fill="#1d4ed8"/><line x1="210" y1="74.6" x2="312.6" y2="115.6" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="249.2,90.3 241.4,90.9 244,84.4" fill="#1d4ed8"/><line x1="96" y1="29" x2="210" y2="74.6" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="164.4" y1="74.6" x2="210" y2="105" stroke="#b91c1c" stroke-width="1.6"/><polygon points="190.1,91.7 182.3,90.8 186.2,84.9" fill="#b91c1c"/><line x1="210" y1="105" x2="312.6" y2="173.4" stroke="#b91c1c" stroke-width="1.6"/><polygon points="274.5,148 266.7,147 270.6,141.2" fill="#b91c1c"/><line x1="96" y1="29" x2="210" y2="105" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="164.4" y1="74.6" x2="210" y2="29" stroke="#0f6e56" stroke-width="1.6"/><polygon points="189.7,49.3 187.2,56.7 182.3,51.8" fill="#0f6e56"/><line x1="134" y1="105" x2="164.4" y2="74.6" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="210" y1="29" x2="312.6" y2="29" stroke="#0f6e56" stroke-width="1.6"/><polygon points="285.3,29 278.3,32.5 278.3,25.5" fill="#0f6e56"/><line x1="96" y1="29" x2="210" y2="29" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="96" y1="105" x2="96" y2="29" stroke="#0f6e56" stroke-width="2.6" stroke-dasharray="5 3"/><polygon points="96,29 91.5,37 100.5,37" fill="#0f6e56"/><circle cx="164.4" cy="105" r="2.8" fill="#0f172a"/><text x="164.4" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="155.4" y="72.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="96" cy="105" r="2.8" fill="#0f6e56"/><text x="96" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><text x="84" y="33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B'</text><circle cx="286" cy="105" r="2.8" fill="#0f172a"/><text x="286" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="134" cy="105" r="2.8" fill="#0f172a"/><text x="132" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="219" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

Le dernier cas est celui de l'**objet virtuel** : une image réelle qu'on empêche de se former, en interposant une seconde lentille avant elle. D'un objet virtuel, une lentille convergente donne une image réelle, droite et plus petite.

::: figure Objet virtuel AB à 15 cm derrière une lentille de f = 10 cm (hauteurs agrandies) : A'B' est entre O et F'
<svg viewBox="0 0 340 160"><title>Objet virtuel AB derrière la lentille : l'image A prime B prime est réelle, droite et plus petite</title><line x1="10" y1="80" x2="335" y2="80" stroke="#94a3b8" stroke-width="1.4"/><line x1="140" y1="11.6" x2="140" y2="148.4" stroke="#0f172a" stroke-width="2.2"/><polygon points="140,9.6 134.5,19.6 145.5,19.6" fill="#0f172a"/><polygon points="140,150.4 134.5,140.4 145.5,140.4" fill="#0f172a"/><line x1="335" y1="80" x2="335" y2="42" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="5 3"/><polygon points="335,42 330.5,50 339.5,50" fill="#0f172a"/><line x1="10" y1="42" x2="140" y2="42" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="78.5,42 71.5,45.5 71.5,38.5" fill="#1d4ed8"/><line x1="140" y1="42" x2="328.5" y2="97.1" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="209.3,62.3 201.6,63.7 203.6,56.9" fill="#1d4ed8"/><line x1="140" y1="42" x2="335" y2="42" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="10" y1="105.3" x2="140" y2="80" stroke="#b91c1c" stroke-width="1.6"/><polygon points="78.4,92 72.2,96.8 70.9,89.9" fill="#b91c1c"/><line x1="140" y1="80" x2="328.5" y2="43.3" stroke="#b91c1c" stroke-width="1.6"/><polygon points="256.5,57.3 250.3,62.1 249,55.2" fill="#b91c1c"/><line x1="218" y1="80" x2="218" y2="64.8" stroke="#0f6e56" stroke-width="2.6"/><polygon points="218,64.8 213.5,72.8 222.5,72.8" fill="#0f6e56"/><circle cx="335" cy="80" r="2.8" fill="#0f172a"/><text x="335" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="331" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="218" cy="80" r="2.8" fill="#0f6e56"/><text x="218" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><text x="218" y="58.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B'</text><circle cx="270" cy="80" r="2.8" fill="#0f172a"/><text x="270" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="10" cy="80" r="2.8" fill="#0f172a"/><text x="10" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="131" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text></svg>
:::

::: exemple Traiter un objet virtuel

Données de la figure : OF' = 10 cm, OA = +15 cm (l'objet est **après** la lentille).

1. Tracer le rayon qui se dirige vers B en passant par O : il continue tout droit.
2. Tracer celui qui se dirige vers B parallèlement à l'axe : il ressort en passant par F'.
3. Leur point de concours B' est entre la lentille et le plan focal image, du même côté de l'axe que B : l'image est réelle, droite, plus petite.

:::

::: piege
**Erreur : « une lentille convergente donne toujours une image réelle et renversée ».** C'est vrai pour un objet réel placé au-delà de F seulement. Entre F et O, l'image d'un objet réel est virtuelle et droite.
:::

::: propriete
**Ce qu'il faut savoir** — D'un objet réel placé avant son plan focal objet, une lentille convergente donne une image réelle renversée. Plus l'objet s'éloigne, plus l'écran se rapproche de la lentille et plus l'image est petite.
:::

::: verifie
Un objet réel est à 25 cm d'une lentille convergente de f = 10 cm. Nature, sens et taille de l'image ?

---

25 cm > 2f = 20 cm : image réelle, renversée, plus petite que l'objet.
:::

::: retenir
La position de l'objet par rapport à f et à 2f fixe la nature et la taille de l'image.
:::

## 🧮 Relation de conjugaison et grandissement

La construction donne une réponse à la précision du crayon. Pour un capteur, il faut des dixièmes de millimètre.
Comment calculer la position et la taille de l'image ?

::: figure La figure de la démonstration : le rayon BJ, parallèle à l'axe, passe par F' ; le rayon BB' passe par O
<svg viewBox="0 0 340 150"><title>Objet AB, image A prime B prime, rayon BJ parallèle à l'axe puis passant par F prime, rayon BB prime passant par O</title><line x1="41.2" y1="80" x2="308" y2="80" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="16" x2="170" y2="144" stroke="#0f172a" stroke-width="2.2"/><polygon points="170,14 164.5,24 175.5,24" fill="#0f172a"/><polygon points="170,146 164.5,136 175.5,136" fill="#0f172a"/><line x1="55" y1="80" x2="55" y2="32" stroke="#0f172a" stroke-width="2.6"/><polygon points="55,32 50.5,40 59.5,40" fill="#0f172a"/><line x1="246.7" y1="80" x2="246.7" y2="112" stroke="#0f6e56" stroke-width="2.6"/><polygon points="246.7,112 242.2,104 251.2,104" fill="#0f6e56"/><line x1="55" y1="32" x2="170" y2="32" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="116,32 109,35.5 109,28.5" fill="#1d4ed8"/><line x1="170" y1="32" x2="246.7" y2="112" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="195.4,58.5 188.1,55.9 193.1,51.1" fill="#1d4ed8"/><line x1="55" y1="32" x2="246.7" y2="112" stroke="#b91c1c" stroke-width="1.6"/><polygon points="106.1,53.3 98.3,53.9 101,47.4" fill="#b91c1c"/><circle cx="55" cy="80" r="2.8" fill="#0f172a"/><text x="55" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="46" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="246.7" cy="80" r="2.8" fill="#0f6e56"/><text x="250.7" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><text x="256.7" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B'</text><circle cx="216" cy="80" r="2.8" fill="#0f172a"/><text x="212" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="170" cy="80" r="2.8" fill="#0f172a"/><text x="161" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><circle cx="170" cy="32" r="2.8" fill="#0f172a"/><text x="179" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text></svg>
:::

Les triangles F'A'B' et F'OJ sont semblables, et OJ = AB, donc A'B' / AB = F'A' / F'O. Les triangles OA'B' et OAB sont semblables, donc A'B' / AB = OA' / OA. En égalant les deux rapports et en écrivant F'A' = OA' − OF', puis en divisant par OA', on obtient la relation ci-dessous (toutes les mesures sont algébriques).

::: propriete
**Relation de conjugaison et grandissement** — Pour une lentille mince dans les conditions de Gauss :

$$ 1 / OA' − 1 / OA = 1 / OF' $$

$$ γ = A'B' / AB = OA' / OA $$

| Grandeur | positive | négative |
|---|---|---|
| OF' | lentille convergente | lentille divergente |
| OA | objet virtuel | objet réel |
| OA' | image réelle | image virtuelle |
| γ | image droite | image renversée (sens contraires) |

|γ| > 1 : image plus grande que l'objet ; |γ| < 1 : plus petite.
:::

::: exemple Calculer une image

Valeurs d'illustration : lentille convergente f = 15 cm, objet réel AB = 5,0 cm à 40 cm devant elle.

1. Écrire les mesures algébriques : OF' = +15 cm, OA = −40 cm.
2. Isoler l'inconnue : 1 / OA' = 1 / OF' + 1 / OA = 1/15 − 1/40 = 5/120 = 1/24.
3. Conclure sur la position : OA' = +24 cm, image réelle.
4. Calculer γ = OA' / OA = 24 / (−40) = −0,60, puis A'B' = γ × AB = −3,0 cm : image renversée de 3,0 cm.

:::

::: piege
**Erreur : écrire OA = +40 cm pour un objet placé devant la lentille.** On trouverait 1 / OA' = 1/15 + 1/40, soit 10,9 cm : une position fausse, entre O et F', que la construction dément.
:::

Le **travail pratique** vérifie la relation : on relève OA et OA' (image nette) pour plusieurs positions, puis on porte 1 / OA' en fonction de 1 / OA. La relation s'écrit 1 / OA' = 1 / OA + 1 / f : on attend une droite de pente 1, d'ordonnée à l'origine 1 / f.

::: figure Valeurs d'illustration, calculées pour f = 10 cm et non mesurées : la droite coupe l'axe des ordonnées en 0,10 cm⁻¹
<svg viewBox="0 0 340 215"><title>Points de mesure alignés : 1 sur OA prime en fonction de 1 sur OA</title><line x1="78" y1="180" x2="78" y2="40" stroke="#cbd5e1" stroke-width="1"/><text x="78" y="195" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,08</text><line x1="126" y1="180" x2="126" y2="40" stroke="#cbd5e1" stroke-width="1"/><text x="126" y="195" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,06</text><line x1="174" y1="180" x2="174" y2="40" stroke="#cbd5e1" stroke-width="1"/><text x="174" y="195" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,04</text><line x1="222" y1="180" x2="222" y2="40" stroke="#cbd5e1" stroke-width="1"/><text x="222" y="195" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,02</text><line x1="78" y1="152" x2="270" y2="152" stroke="#cbd5e1" stroke-width="1"/><text x="276" y="156" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,02</text><line x1="78" y1="124" x2="270" y2="124" stroke="#cbd5e1" stroke-width="1"/><text x="276" y="128" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,04</text><line x1="78" y1="96" x2="270" y2="96" stroke="#cbd5e1" stroke-width="1"/><text x="276" y="100" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,06</text><line x1="78" y1="68" x2="270" y2="68" stroke="#cbd5e1" stroke-width="1"/><text x="276" y="72" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,08</text><line x1="78" y1="40" x2="270" y2="40" stroke="#cbd5e1" stroke-width="1"/><text x="276" y="44" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,10</text><line x1="72" y1="180" x2="330" y2="180" stroke="#0f172a" stroke-width="1.4"/><line x1="270" y1="184" x2="270" y2="30" stroke="#0f172a" stroke-width="1.4"/><line x1="100.4" y1="138.9" x2="270" y2="40" stroke="#1d4ed8" stroke-width="1.8"/><circle cx="110" cy="133.3" r="3.4" fill="#b91c1c"/><circle cx="150" cy="110" r="3.4" fill="#b91c1c"/><circle cx="190" cy="86.7" r="3.4" fill="#b91c1c"/><circle cx="230" cy="63.3" r="3.4" fill="#b91c1c"/><text x="175" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1/OA (cm⁻¹)</text><text x="274" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1/OA' (cm⁻¹)</text></svg>
:::

::: verifie
Objet réel à 12 cm d'une lentille convergente de f = 10 cm : calcule OA'.

---

1 / OA' = 1/10 − 1/12 = 1/60, donc OA' = +60 cm : image réelle, éloignée, puisque l'objet est juste avant F.
:::

::: retenir
1 / OA' − 1 / OA = 1 / OF' et γ = OA' / OA, avec des signes écrits avant tout calcul.
:::

## 📽️ Loupe, projecteur, rétroprojecteur et appareil photo

Quatre objets familiers, une même lentille convergente : seule change la place de l'objet.
Comment chacun utilise-t-il la relation de conjugaison ?

- **La loupe** (quelques centimètres de focale) : l'objet est entre F et O, l'image virtuelle, droite et agrandie. L'œil est au voisinage de F'. Objet dans le plan focal objet : l'image est à l'infini et l'œil normal la voit sans se fatiguer. Objet plus près : l'œil accommode, jusqu'à la distance minimale de vision nette (punctum proximum). Plus la loupe est bombée, plus f est courte et plus l'objet doit être près.
- **Le projecteur de diapositives** : l'objectif est convergent, la diapositive est entre f et 2f, placée à l'envers, pour donner sur l'écran une image droite et agrandie. Source, réflecteur et condenseur l'éclairent.
- **Le rétroprojecteur** : une lentille de Fresnel (plaque gravée de cercles concentriques, convergente) rabat la lumière de la lampe vers la tête de projection ; la lentille de la tête et un miroir renvoient l'image sur l'écran. On met au point en déplaçant la tête.
- **L'appareil photo** : l'objectif forme une image réelle sur le capteur ou la pellicule. La mise au point consiste à changer la distance objectif-capteur.

::: figure Projecteur (valeurs d'illustration : f = 4 cm, diapositive à 5 cm, écran à 20 cm) : la diapositive renversée donne une image droite sur l'écran (trait épais)
<svg viewBox="0 0 340 170"><title>Projecteur : la diapositive AB, placée à l'envers entre 2F et F, donne sur l'écran une image droite et agrandie</title><line x1="18" y1="85" x2="318" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="88" y1="14.6" x2="88" y2="155.4" stroke="#0f172a" stroke-width="2.2"/><polygon points="88,12.6 82.5,22.6 93.5,22.6" fill="#0f172a"/><polygon points="88,157.4 82.5,147.4 93.5,147.4" fill="#0f172a"/><line x1="38" y1="85" x2="38" y2="101" stroke="#0f172a" stroke-width="2.6"/><polygon points="38,101 33.5,93 42.5,93" fill="#0f172a"/><line x1="288" y1="161.8" x2="288" y2="8.2" stroke="#0f172a" stroke-width="3"/><line x1="38" y1="101" x2="88" y2="101" stroke="#1d4ed8" stroke-width="1.6"/><line x1="88" y1="101" x2="294" y2="18.6" stroke="#1d4ed8" stroke-width="1.6"/><line x1="38" y1="101" x2="88" y2="85" stroke="#b91c1c" stroke-width="1.6"/><line x1="88" y1="85" x2="294" y2="19.1" stroke="#b91c1c" stroke-width="1.6"/><line x1="288" y1="85" x2="288" y2="21" stroke="#0f6e56" stroke-width="2.6"/><polygon points="288,21 283.5,29 292.5,29" fill="#0f6e56"/><circle cx="38" cy="85" r="2.8" fill="#0f172a"/><text x="38" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="29" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="288" cy="85" r="2.8" fill="#0f6e56"/><text x="301" y="89" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A'</text><text x="300" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B'</text><circle cx="128" cy="85" r="2.8" fill="#0f172a"/><text x="128" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><circle cx="48" cy="85" r="2.8" fill="#0f172a"/><text x="52" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="97" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><polygon points="66,101 59,104.5 59,97.5" fill="#1d4ed8"/><polygon points="208,53 202.8,58.8 200.2,52.4" fill="#1d4ed8"/></svg>
:::

Deux lentilles peuvent se suivre : l'image donnée par la première sert d'**objet** à la seconde. On applique la relation de conjugaison deux fois, en repérant l'objet de la seconde lentille depuis son centre : O₂A₁ = O₁A₁ − O₁O₂. Négatif, A₁ est un objet réel pour L₂ ; positif, c'est un objet virtuel. Les grandissements se multiplient : γ = γ₁ × γ₂. Sur la figure, O₁A₁ = 12 cm et O₁O₂ = 18 cm, donc O₂A₁ = −6 cm ; γ = (−2) × (−1) = +2, et l'image finale est droite, deux fois plus grande que AB.

::: figure Valeurs d'illustration : L₁ (f = 4 cm) donne A₁B₁ ; L₂ (f = 3 cm) reprend cet objet et donne A₂B₂ ; deux rayons issus de B sont suivis jusqu'au bout
<svg viewBox="0 0 340 180"><title>Deux lentilles convergentes : la première donne A1B1, qui sert d'objet à la seconde pour donner A2B2</title><line x1="17" y1="88" x2="323" y2="88" stroke="#94a3b8" stroke-width="1.4"/><line x1="80" y1="6.8" x2="80" y2="169.2" stroke="#0f172a" stroke-width="2.2"/><polygon points="80,4.8 74.5,14.8 85.5,14.8" fill="#0f172a"/><polygon points="80,171.2 74.5,161.2 85.5,161.2" fill="#0f172a"/><line x1="242" y1="6.8" x2="242" y2="169.2" stroke="#0f172a" stroke-width="2.2"/><polygon points="242,4.8 236.5,14.8 247.5,14.8" fill="#0f172a"/><polygon points="242,171.2 236.5,161.2 247.5,161.2" fill="#0f172a"/><line x1="26" y1="88" x2="26" y2="67" stroke="#0f172a" stroke-width="2.6"/><polygon points="26,67 21.5,75 30.5,75" fill="#0f172a"/><line x1="188" y1="88" x2="188" y2="130" stroke="#0f6e56" stroke-width="2.6"/><polygon points="188,130 183.5,122 192.5,122" fill="#0f6e56"/><line x1="296" y1="88" x2="296" y2="46" stroke="#b91c1c" stroke-width="2.6"/><polygon points="296,46 291.5,54 300.5,54" fill="#b91c1c"/><line x1="26" y1="67" x2="80" y2="88" stroke="#1d4ed8" stroke-width="1.5"/><polygon points="56.3,78.8 48.5,79.5 51,73" fill="#1d4ed8"/><line x1="80" y1="88" x2="242" y2="151" stroke="#1d4ed8" stroke-width="1.5"/><polygon points="164.3,120.8 156.5,121.5 159,115" fill="#1d4ed8"/><line x1="242" y1="151" x2="305" y2="28.5" stroke="#1d4ed8" stroke-width="1.5"/><polygon points="275.1,86.6 275,94.5 268.8,91.3" fill="#1d4ed8"/><line x1="26" y1="67" x2="80" y2="67" stroke="#b45309" stroke-width="1.5"/><polygon points="56.5,67 49.5,70.5 49.5,63.5" fill="#b45309"/><line x1="80" y1="67" x2="242" y2="161.5" stroke="#b45309" stroke-width="1.5"/><polygon points="131.6,97.1 123.8,96.6 127.3,90.6" fill="#b45309"/><line x1="242" y1="161.5" x2="305" y2="26.8" stroke="#b45309" stroke-width="1.5"/><circle cx="26" cy="88" r="2.8" fill="#0f172a"/><text x="26" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="17" y="67" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="188" cy="88" r="2.8" fill="#0f6e56"/><text x="188" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A₁</text><text x="201" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B₁</text><circle cx="296" cy="88" r="2.8" fill="#b91c1c"/><text x="298" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A₂</text><text x="307" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B₂</text><text x="69" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₁</text><text x="231" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₂</text></svg>
:::

::: exemple Faire la mise au point d'un appareil photo

Valeurs d'illustration : objectif de f = 35 mm ; un sujet passe de l'infini à 1,75 m de l'objectif.

1. Sujet à l'infini : l'image est dans le plan focal image, à OA' = 35 mm.
2. Sujet à 1,75 m : OA = −1750 mm, d'où 1 / OA' = 1/35 − 1/1750 = 49/1750.
3. OA' = 1750 / 49 ≈ 35,7 mm.
4. L'objectif doit donc s'écarter du capteur d'environ 0,7 mm.

:::

::: piege
**Ne regarde jamais le Soleil à travers une loupe, une lunette ou tout système optique.** La lumière concentrée brûle la rétine : la perte de la vue, partielle ou totale, est irréversible. C'est cette même concentration qui enflamme une feuille au foyer.
:::

::: propriete
**Ce qu'il faut savoir** — Image projetée ou enregistrée : elle est réelle (d > f). Image observée à travers la lentille sans écran : virtuelle (loupe, d < f). L'œil lui-même a une lentille convergente, le cristallin, de focale variable ; chez l'hypermétrope, l'image d'un objet proche tend à se former derrière la rétine, et un verre convergent le corrige.
:::

::: verifie
Une loupe a f = 6,0 cm ; l'objet est à 4,0 cm. Calcule OA' et γ.

---

1 / OA' = 1/6 − 1/4 = −1/12, donc OA' = −12 cm (virtuelle) et γ = (−12) / (−4) = +3,0 : droite, trois fois plus grande.
:::

::: retenir
Loupe : d < f. Projecteur : f < d < 2f. Appareil photo : d grande, image réelle près du plan focal.
:::
