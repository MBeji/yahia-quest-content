# 🔭 Lentilles minces — de l'image d'un point à la mesure d'une distance focale

> 💡 «Une lentille ne fait pas de magie : trois rayons, deux foyers et une relation suffisent pour prévoir où se forme une image, et comment elle est faite.»

Un appareil photo, une loupe, les verres de lunettes : tous reposent sur des lentilles qui fabriquent des images. Huit notions te mènent de la simple idée d'image jusqu'au calcul de la position et de la taille d'une image, puis à la mesure de la distance focale d'une lentille : les objets et les images réels ou virtuels, la lentille mince avec son centre optique et ses axes, les foyers et la vergence, la construction de l'image par une lentille convergente, la lentille divergente et l'objet virtuel, la relation de conjugaison et le grandissement, les lentilles accolées, puis les méthodes de Bessel et de Silbermann. Tu auras besoin du rayon lumineux et de la propagation rectiligne de la lumière. Les distances le long de l'axe sont des mesures algébriques, comptées dans un repère orienté dans le sens de propagation de la lumière : le signe compte autant que la valeur.

## 👁️ Objets et images, réels ou virtuels

Place une lentille entre une fenêtre et une feuille de papier : en la déplaçant un peu, la fenêtre apparaît nette sur la feuille. Pose maintenant une loupe sur un texte : les lettres paraissent agrandies, mais aucune feuille ne peut les recueillir.
Qu'est-ce qui distingue ces deux « images », et comment en parler avec précision ?

::: definition
**Point objet, point image, réel ou virtuel** — Un système optique est un assemblage de milieux transparents délimités par des surfaces polies (loupe, prisme, jumelles). Un point lumineux A envoie des rayons sur le système. Si les rayons qui en sortent passent tous par un même point A', ce point est l'**image** de A, et A et A' sont dits **conjugués**. Selon le principe du retour inverse de la lumière, si A' devient l'objet, A devient son image.

|           | réel                                                      | virtuel                                                       |
| --------- | --------------------------------------------------------- | ------------------------------------------------------------- |
| **objet** | point d'où partent les rayons qui arrivent sur le système | point où se coupent les prolongements des rayons qui arrivent |
| **image** | point où se coupent les rayons qui sortent                | point où se coupent les prolongements des rayons qui sortent  |

:::

::: figure Image réelle : les rayons qui sortent de la lentille se coupent réellement en A' ; image virtuelle : seuls les prolongements en pointillés des rayons émergents se coupent en A'
<svg viewBox="0 0 340 170"><title>Image réelle : les rayons issus de A traversent la lentille et se croisent réellement en A'</title><line x1="10" y1="85" x2="330" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="140" y1="23" x2="140" y2="147" stroke="#0f172a" stroke-width="2.4"/><polygon points="140,21 134.5,31 145.5,31" fill="#0f172a"/><polygon points="140,149 134.5,139 145.5,139" fill="#0f172a"/><line x1="40" y1="85" x2="140" y2="45" stroke="#1d4ed8" stroke-width="1.8"/><line x1="140" y1="45" x2="290" y2="85" stroke="#1d4ed8" stroke-width="1.8"/><line x1="40" y1="85" x2="140" y2="125" stroke="#1d4ed8" stroke-width="1.8"/><line x1="140" y1="125" x2="290" y2="85" stroke="#1d4ed8" stroke-width="1.8"/><circle cx="40" cy="85" r="3.6" fill="#0f172a"/><circle cx="290" cy="85" r="3.6" fill="#0f6e56"/><circle cx="140" cy="85" r="3" fill="#0f172a"/><text x="40" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="290" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="149" y="101" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
<svg viewBox="0 0 340 170"><title>Image virtuelle : les rayons issus de A divergent après la lentille, seuls leurs prolongements en pointillés se croisent en A'</title><line x1="10" y1="85" x2="330" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="235" y1="23" x2="235" y2="147" stroke="#0f172a" stroke-width="2.4"/><polygon points="235,21 229.5,31 240.5,31" fill="#0f172a"/><polygon points="235,149 229.5,139 240.5,139" fill="#0f172a"/><line x1="190" y1="85" x2="235" y2="51" stroke="#1d4ed8" stroke-width="1.8"/><line x1="235" y1="51" x2="325" y2="34" stroke="#1d4ed8" stroke-width="1.8"/><line x1="55" y1="85" x2="235" y2="51" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="190" y1="85" x2="235" y2="119" stroke="#1d4ed8" stroke-width="1.8"/><line x1="235" y1="119" x2="325" y2="136" stroke="#1d4ed8" stroke-width="1.8"/><line x1="55" y1="85" x2="235" y2="119" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><circle cx="190" cy="85" r="3.6" fill="#0f172a"/><circle cx="55" cy="85" r="3.6" fill="#0f6e56"/><circle cx="235" cy="85" r="3" fill="#0f172a"/><text x="192" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="55" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="244" y="101" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur la première figure, A' est à l'intersection des rayons eux-mêmes ; sur la seconde, les rayons s'écartent après la lentille et ce sont leurs prolongements, tracés en pointillés, qui se coupent en A'.

::: exemple Classer deux images à l'aide d'un écran

On dispose d'une lentille convergente et d'un objet lumineux (valeurs d'illustration : deux positions de l'objet, l'une loin de la lentille, l'autre tout près).

1. Placer l'objet loin de la lentille et déplacer un écran derrière elle, car on cherche l'endroit où les rayons émergents se coupent.
2. Observer une image nette sur l'écran : les rayons s'y croisent réellement, donc cette image est **réelle**.
3. Placer maintenant l'objet très près de la lentille : aucune position de l'écran ne donne d'image, mais l'œil, en regardant à travers la lentille, voit l'objet agrandi.
4. Conclure : les rayons sortent en divergeant, et seuls leurs prolongements se coupent, donc cette image est **virtuelle**.
5. Vérifier : une image réelle se recueille sur un écran, une image virtuelle se voit à l'œil mais ne se recueille pas.

:::

::: piege
**Erreur : croire qu'une image que l'on voit peut toujours être projetée sur un écran.** L'erreur tente, parce que voir une image donne l'impression qu'elle est « quelque part ». Mais on voit aussi les images virtuelles, où aucun rayon n'arrive réellement : un écran placé au point A' de la deuxième figure resterait vide. Seule l'image réelle se recueille.
:::

::: propriete
**Ce qu'il faut savoir** — Une image réelle est recueillie sur un écran placé à son emplacement ; une image virtuelle est visible à l'œil nu mais ne peut pas être recueillie. Un objet virtuel existe aussi : il se forme quand des rayons convergent déjà vers un point au moment où ils rencontrent le système, par exemple après une première lentille. Cas limite : un objet très éloigné envoie sur le système un faisceau pratiquement parallèle.
:::

::: verifie
Après une lentille, des rayons divergent, et leurs prolongements se coupent en un point A'. L'image est-elle réelle ou virtuelle, et peut-on la recueillir sur un écran ?

---

Les rayons eux-mêmes ne se coupent pas : seuls leurs prolongements le font. L'image est donc virtuelle, et un écran placé en A' ne recevrait aucune lumière concentrée : on ne peut pas la recueillir.
:::

::: retenir
Image réelle : les rayons émergents se coupent, on la recueille sur un écran ; image virtuelle : leurs prolongements se coupent, on la voit mais on ne la recueille pas ; un objet virtuel est un point de concours des prolongements des rayons incidents.
:::

## 🔍 La lentille mince, son centre optique et ses axes

Observe une loupe et un verre de lunettes pour myope : l'une est épaisse au milieu, l'autre épaisse sur le bord. Tout se joue dans cette différence de profil.
Comment reconnaître la nature d'une lentille à sa forme, et que devient un rayon qui passe par son milieu ?

::: definition
**Lentille sphérique mince et classification** — Une lentille sphérique est un milieu transparent dont les deux faces sont sphériques, ou dont une face est sphérique et l'autre plane. Elle est **mince** lorsque son épaisseur e au centre reste petite devant son diamètre D (ou devant les rayons de courbure de ses faces). On les classe par la comparaison de l'épaisseur au centre et de celle au bord :

| lentille                                           | profil                                       | symbole                            | nature          |
| -------------------------------------------------- | -------------------------------------------- | ---------------------------------- | --------------- |
| à **bords minces** (centre plus épais que le bord) | biconvexe, plan convexe, ménisque convergent | segment à pointes vers l'extérieur | **convergente** |
| à **bords épais** (centre plus mince que le bord)  | biconcave, plan concave, ménisque divergent  | segment à pointes vers l'intérieur | **divergente**  |

:::

::: figure Une lentille à bords minces est plus épaisse au centre (e) qu'au bord (b proche de 0) ; une lentille à bords épais est plus mince au centre qu'au bord ; sous chaque profil, son symbole
<svg viewBox="0 0 340 200"><title>Une lentille à bords minces est plus épaisse au centre qu'au bord ; une lentille à bords épais est plus mince au centre</title><path d="M95,24 C119,55.2 119,96.8 95,128 C71,96.8 71,55.2 95,24 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M215,24 L275,24 C258,55.2 258,96.8 275,128 L215,128 C232,96.8 232,55.2 215,24 Z" fill="#b91c1c" fill-opacity="0.10" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><line x1="77" y1="76" x2="113" y2="76" stroke="#0f6e56" stroke-width="1.8"/><polygon points="77,76 84,73 84,79" fill="#0f6e56"/><polygon points="113,76 106,79 106,73" fill="#0f6e56"/><text x="95" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><line x1="227.8" y1="76" x2="262.2" y2="76" stroke="#b91c1c" stroke-width="1.8"/><polygon points="227.8,76 234.8,73 234.8,79" fill="#b91c1c"/><polygon points="262.2,76 255.2,79 255.2,73" fill="#b91c1c"/><text x="245" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><line x1="215" y1="16" x2="275" y2="16" stroke="#b91c1c" stroke-width="1.4"/><text x="245" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">b</text><text x="95" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">b ≈ 0</text><line x1="40" y1="170" x2="150" y2="170" stroke="#94a3b8" stroke-width="1.4"/><line x1="95" y1="146" x2="95" y2="194" stroke="#0f172a" stroke-width="2.4"/><polygon points="95,144 89.5,154 100.5,154" fill="#0f172a"/><polygon points="95,196 89.5,186 100.5,186" fill="#0f172a"/><line x1="190" y1="170" x2="300" y2="170" stroke="#94a3b8" stroke-width="1.4"/><line x1="245" y1="146" x2="245" y2="194" stroke="#0f172a" stroke-width="2.4"/><polygon points="239.5,144 250.5,144 245,154" fill="#0f172a"/><polygon points="239.5,196 250.5,196 245,186" fill="#0f172a"/></svg>
:::

Chaque profil est relié à son symbole : la double pointe qui s'écarte du segment représente la lentille convergente, celle qui s'en rapproche la lentille divergente.

::: exemple Classer trois verres à partir de mesures d'épaisseur

Valeurs d'illustration : trois verres de diamètre 50 mm. Verre 1 : e = 6 mm au centre, b = 1 mm au bord. Verre 2 : e = 2 mm, b = 7 mm. Verre 3 : e = 4 mm, b = 2 mm.

1. Vérifier d'abord que les verres sont minces : 6 mm, 2 mm et 4 mm sont faibles devant 50 mm, donc le modèle de la lentille mince convient.
2. Comparer e et b pour le verre 1 : 6 mm > 1 mm, le centre est plus épais, donc c'est une lentille à bords minces, convergente.
3. Pour le verre 2 : 2 mm < 7 mm, le centre est plus mince, donc c'est une lentille à bords épais, divergente.
4. Pour le verre 3 : 4 mm > 2 mm, donc convergente comme le verre 1.
5. Vérifier : le critère ne dépend que de la comparaison centre-bord, jamais de la valeur absolue de l'épaisseur.

:::

::: piege
**Erreur : juger la nature d'une lentille à la quantité de verre ou au mot « épais ».** L'erreur tente, parce qu'un centre très épais paraît « disperser » la lumière. Mais c'est le contraire : une lentille épaisse au centre est à bords minces, donc convergente. Dans l'exemple, le verre 1, le plus épais au centre (6 mm), est convergent, et le verre 2, plus mince au centre, est divergent.
:::

::: figure Un rayon qui passe par le centre optique O n'est pas dévié, que ce soit le long de l'axe principal ou le long d'un axe secondaire tracé en pointillés
<svg viewBox="0 0 340 190"><title>Un rayon qui passe par le centre optique O n'est pas dévié, que ce soit sur l'axe principal ou sur un axe secondaire</title><line x1="15" y1="95" x2="325" y2="95" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="25" x2="170" y2="165" stroke="#0f172a" stroke-width="2.4"/><polygon points="170,23 164.5,33 175.5,33" fill="#0f172a"/><polygon points="170,167 164.5,157 175.5,157" fill="#0f172a"/><line x1="42.1" y1="151.9" x2="297.9" y2="38.1" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="69.5" y1="139.7" x2="159" y2="99.9" stroke="#0f6e56" stroke-width="2.4"/><polygon points="166.3,96.6 159.5,103.4 156.7,97.2" fill="#0f6e56"/><line x1="173.7" y1="93.4" x2="272.3" y2="49.4" stroke="#0f6e56" stroke-width="2.4"/><polygon points="279.6,46.2 272.8,53 270,46.7" fill="#0f6e56"/><line x1="35" y1="95" x2="156" y2="95" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="164,95 155,98.4 155,91.6" fill="#1d4ed8"/><line x1="176" y1="95" x2="292" y2="95" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="300,95 291,98.4 291,91.6" fill="#1d4ed8"/><circle cx="170" cy="95" r="3.8" fill="#0f172a"/><text x="180" y="112" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="300" y="112" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe principal</text><text x="275.6" y="38.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe secondaire</text></svg>
:::

::: propriete
**Centre optique et axes** — Un rayon qui traverse la lentille en son centre O garde sa direction : O est le **centre optique**. L'**axe optique principal** est la droite qui passe par les centres de courbure des deux faces. Un **axe optique secondaire** est toute autre droite qui passe par O. Un rayon porté par l'axe principal ou par un axe secondaire traverse donc la lentille sans changer de direction. Cas limite : le rayon porté par l'axe principal est lui aussi non dévié, car l'axe principal passe par O.
:::

::: verifie
Un verre mesure e = 3 mm au centre et b = 8 mm au bord. Est-il convergent ou divergent, et quel symbole le représente ?

---

Le centre (3 mm) est plus mince que le bord (8 mm) : c'est une lentille à bords épais, donc divergente, représentée par un segment dont les pointes se dirigent vers l'intérieur.
:::

::: retenir
Bords minces (centre plus épais) : convergente ; bords épais (centre plus mince) : divergente ; un rayon qui passe par le centre optique O n'est pas dévié.
:::

## 🎯 Foyers, plans focaux, distance focale et vergence

Envoie, avec une lanterne, un faisceau de lumière parallèle à l'axe d'une lentille convergente : il ressort en se resserrant en un petit point de l'axe. Avec une lentille divergente, il ressort au contraire en s'écartant, comme s'il partait d'un point de l'axe situé du côté de la lumière incidente.
Où se trouve ce point, et comment chiffrer le « pouvoir » d'une lentille pour comparer deux lentilles ?

::: definition
**Foyers, plans focaux, distance focale et vergence** — Un faisceau parallèle à l'axe principal ressort en passant (lentille convergente) ou comme s'il passait (lentille divergente) par le **foyer principal image F'**, sur l'axe. Le **foyer principal objet F** est le symétrique de F' par rapport à la lentille : un faisceau issu de F (lentille convergente), ou dont les prolongements des rayons convergent en F (lentille divergente), ressort parallèle à l'axe. Un faisceau parallèle à un axe secondaire converge en un **foyer image secondaire** F'1, situé dans le **plan focal image** (P'), plan perpendiculaire à l'axe principal passant par F'. Le plan focal objet (P) est son symétrique par rapport à la lentille.

La **distance focale** f est la distance OF', toujours positive. La **vergence** est :

$$ C = 1 / OF' $$

Elle s'exprime en dioptries (δ), avec OF' en mètres : 1 δ = 1 m⁻¹. Dans le repère orienté dans le sens de la lumière, OF' = +f et C > 0 pour une lentille convergente ; OF' = −f et C < 0 pour une lentille divergente.
:::

::: figure Lentille convergente : le faisceau parallèle à l'axe (en bleu) converge en F' ; le faisceau oblique (en vert), parallèle à l'axe secondaire tracé par O, converge en F'1 dans le plan focal image (P') en pointillés
<svg viewBox="0 0 340 190"><title>Lentille convergente : un faisceau parallèle à l'axe converge en F', un faisceau oblique converge en F'1 dans le plan focal image</title><line x1="10" y1="95" x2="330" y2="95" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="25" x2="170" y2="165" stroke="#0f172a" stroke-width="2.4"/><polygon points="170,23 164.5,33 175.5,33" fill="#0f172a"/><polygon points="170,167 164.5,157 175.5,157" fill="#0f172a"/><line x1="240" y1="18" x2="240" y2="172" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="254" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P')</text><line x1="30" y1="53" x2="170" y2="53" stroke="#1d4ed8" stroke-width="1.8"/><line x1="170" y1="53" x2="315" y2="140" stroke="#1d4ed8" stroke-width="1.8"/><line x1="30" y1="137" x2="170" y2="137" stroke="#1d4ed8" stroke-width="1.8"/><line x1="170" y1="137" x2="315" y2="50" stroke="#1d4ed8" stroke-width="1.8"/><line x1="60" y1="40" x2="240" y2="130" stroke="#0f6e56" stroke-width="1.8"/><line x1="60" y1="14" x2="170" y2="69" stroke="#0f6e56" stroke-width="1.8"/><line x1="170" y1="69" x2="315" y2="195.4" stroke="#0f6e56" stroke-width="1.8"/><line x1="240" y1="130" x2="315" y2="167.5" stroke="#0f6e56" stroke-width="1.8"/><circle cx="240" cy="95" r="3.6" fill="#0f172a"/><circle cx="100" cy="95" r="3.6" fill="#0f172a"/><circle cx="240" cy="130" r="3.6" fill="#0f6e56"/><circle cx="170" cy="95" r="3" fill="#0f172a"/><text x="249" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="100" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="179" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="253" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'1</text></svg>
:::

::: figure Lentille divergente : les rayons parallèles à l'axe (en bleu) divergent après la lentille et leurs prolongements, en pointillés, se coupent en F' du côté de la lumière incidente
<svg viewBox="0 0 340 170"><title>Lentille divergente : le faisceau parallèle à l'axe diverge après la lentille, et les prolongements en pointillés se croisent en F' du côté de la lumière incidente</title><line x1="10" y1="85" x2="330" y2="85" stroke="#94a3b8" stroke-width="1.4"/><line x1="200" y1="23" x2="200" y2="147" stroke="#0f172a" stroke-width="2.4"/><polygon points="194.5,21 205.5,21 200,31" fill="#0f172a"/><polygon points="194.5,149 205.5,149 200,139" fill="#0f172a"/><line x1="35" y1="47" x2="200" y2="47" stroke="#1d4ed8" stroke-width="1.8"/><line x1="200" y1="47" x2="262" y2="13.3" stroke="#1d4ed8" stroke-width="1.8"/><line x1="130" y1="85" x2="200" y2="47" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="35" y1="123" x2="200" y2="123" stroke="#1d4ed8" stroke-width="1.8"/><line x1="200" y1="123" x2="262" y2="156.7" stroke="#1d4ed8" stroke-width="1.8"/><line x1="130" y1="85" x2="200" y2="123" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><circle cx="130" cy="85" r="3.6" fill="#0f172a"/><circle cx="200" cy="85" r="3" fill="#0f172a"/><text x="130" y="103" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="209" y="101" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur ces figures, F' est l'endroit où les rayons (convergente) ou leurs prolongements (divergente) se coupent, et c'est la distance OF' qui donne la vergence.

::: exemple Calculer une vergence à partir de la distance focale

Valeurs d'illustration : une lentille convergente de distance focale 40 cm et une lentille divergente de distance focale 20 cm.

1. Convertir en mètres, car la dioptrie est un m⁻¹ : 40 cm = 0,40 m et 20 cm = 0,20 m.
2. Donner le signe de OF' d'après la nature : convergente, OF' = +0,40 m ; divergente, OF' = −0,20 m.
3. Appliquer C = 1 / OF' : C₁ = 1 / 0,40 = 2,5 δ ; C₂ = 1 / (−0,20) = −5,0 δ.
4. Vérifier : la lentille la plus « forte » (focale la plus courte) a la plus grande valeur absolue de vergence, 5,0 δ contre 2,5 δ, et les signes suivent la nature.

:::

::: piege
**Erreur : donner une vergence positive à une lentille divergente, ou oublier de convertir la focale en mètres.** L'erreur tente, parce que la distance focale est une distance, donc positive. Mais OF' est une mesure algébrique : pour la lentille divergente de 20 cm, 1 / 20 = 0,05 est faux deux fois, par le signe et par l'unité ; la bonne valeur est C = −5,0 δ.
:::

::: propriete
**Ce qu'il faut savoir** — Plus f est petite, plus la valeur absolue de la vergence est grande. L'image d'un objet très éloigné se forme dans le plan focal image de la lentille. Cas limite : un objet placé en F envoie sur la lentille un faisceau qui ressort parallèle à l'axe, donc son image est rejetée à l'infini.
:::

::: verifie
Une lentille a pour vergence −4 δ. Quelle est sa nature et sa distance focale ?

---

La vergence est négative : lentille divergente. OF' = 1 / C = 1 / (−4) = −0,25 m, donc f = |OF'| = 0,25 m = 25 cm, avec un signe qui indique la nature, jamais la distance.
:::

::: retenir
C = 1 / OF' en dioptries (OF' en mètres) : positive pour une lentille convergente, négative pour une divergente ; F' est le point où converge un faisceau parallèle à l'axe, et l'image d'un objet très éloigné est dans le plan focal image.
:::

## ✏️ Construire l'image d'un objet réel par une lentille convergente

Un objet AB de 1 cm de haut, perpendiculaire à l'axe, est placé à 15 cm d'une lentille convergente de distance focale 5 cm (valeurs d'illustration).
Où se forme l'image, de quelle taille, et dans quel sens, sans faire un seul calcul ?

::: definition
**Les trois rayons particuliers** — Pour construire l'image A'B' d'un objet plan AB perpendiculaire à l'axe, A étant sur l'axe, il suffit de construire B' : A' est son projeté orthogonal sur l'axe. On trace deux des trois rayons issus de B :

- le rayon **parallèle à l'axe**, qui ressort en passant par F' ;
- le rayon **qui passe par O**, qui n'est pas dévié ;
- le rayon **qui passe par F**, qui ressort parallèle à l'axe.

:::

::: figure Construction de l'image par une lentille convergente : les trois rayons issus de B (parallèle à l'axe en bleu, par O en vert, par F en rouge) se coupent en B', et A'B' est réelle, renversée et plus petite ; les hauteurs sont dessinées à une échelle plus grande que les distances
<svg viewBox="0 0 340 176"><title>Lentille convergente, objet réel au-delà du double de la distance focale : trois rayons issus de B se coupent en B', l'image A'B' est réelle, renversée et plus petite</title><line x1="8" y1="88" x2="332" y2="88" stroke="#94a3b8" stroke-width="1.4"/><line x1="190" y1="32" x2="190" y2="144" stroke="#0f172a" stroke-width="2.4"/><polygon points="190,30 184.5,40 195.5,40" fill="#0f172a"/><polygon points="190,146 184.5,136 195.5,136" fill="#0f172a"/><circle cx="245" cy="88" r="3.2" fill="#0f172a"/><circle cx="135" cy="88" r="3.2" fill="#0f172a"/><text x="249" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="135" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="190" cy="88" r="2.8" fill="#0f172a"/><text x="198" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="25" y1="50" x2="190" y2="50" stroke="#1d4ed8" stroke-width="1.7"/><line x1="190" y1="50" x2="272.5" y2="107" stroke="#1d4ed8" stroke-width="1.7"/><line x1="25" y1="50" x2="272.5" y2="107" stroke="#0f6e56" stroke-width="1.7"/><line x1="25" y1="50" x2="190" y2="107" stroke="#b91c1c" stroke-width="1.7"/><line x1="190" y1="107" x2="272.5" y2="107" stroke="#b91c1c" stroke-width="1.7"/><line x1="25" y1="88" x2="25" y2="57" stroke="#0f172a" stroke-width="2.6"/><polygon points="25,50 28.4,58 21.6,58" fill="#0f172a"/><line x1="272.5" y1="88" x2="272.5" y2="100" stroke="#0f6e56" stroke-width="2.6"/><polygon points="272.5,107 269.1,99 275.9,99" fill="#0f6e56"/><text x="25" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="24" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="273.5" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="281.5" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

Sur la figure, B' est l'intersection des rayons émergents, et A' est le pied de la perpendiculaire à l'axe menée de B'.

::: exemple Construire A'B' pour f = 5 cm et un objet à 15 cm

Valeurs d'illustration : OF' = +5 cm, objet réel AB = 1 cm à 15 cm devant la lentille.

1. Placer F et F' à 5 cm de O de chaque côté, car ils fixent la marche des rayons.
2. Tracer le rayon issu de B parallèle à l'axe jusqu'à la lentille, puis le faire ressortir en passant par F', car c'est la règle du foyer image.
3. Tracer le rayon issu de B qui passe par O, sans le dévier, car O est le centre optique.
4. Repérer B' à l'intersection des rayons émergents : elle se trouve à 7,5 cm après la lentille et à 0,5 cm sous l'axe ; le rayon par F, tracé en rouge, y passe aussi, ce qui confirme le tracé.
5. Conclure : A'B' est réelle (les rayons se coupent), renversée (sous l'axe) et plus petite (0,5 cm contre 1 cm) ; le calcul de la notion suivante confirmera ces valeurs.

:::

::: piege
**Erreur : croire qu'une lentille convergente donne toujours une image réelle et renversée.** L'erreur tente, parce que le cas d'une image projetée sur un écran est le plus fréquent. Mais si l'objet est entre le foyer F et la lentille, les rayons émergents ne se coupent plus : ils divergent, et l'image est virtuelle, droite et plus grande.
:::

::: figure Objet réel entre F et la lentille : les rayons émergents divergent, les prolongements en pointillés se coupent en B', et l'image A'B' est virtuelle, droite et plus grande que l'objet
<svg viewBox="0 0 340 176"><title>Lentille convergente, objet réel entre le foyer objet et la lentille : les rayons émergents divergent, leurs prolongements en pointillés se coupent en B', l'image A'B' est virtuelle, droite et plus grande</title><line x1="8" y1="104" x2="332" y2="104" stroke="#94a3b8" stroke-width="1.4"/><line x1="205" y1="54" x2="205" y2="154" stroke="#0f172a" stroke-width="2.4"/><polygon points="205,52 199.5,62 210.5,62" fill="#0f172a"/><polygon points="205,156 199.5,146 210.5,146" fill="#0f172a"/><circle cx="260" cy="104" r="3.2" fill="#0f172a"/><circle cx="150" cy="104" r="3.2" fill="#0f172a"/><text x="264" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="150" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="205" cy="104" r="2.8" fill="#0f172a"/><text x="213" y="95" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="172" y1="78" x2="205" y2="78" stroke="#1d4ed8" stroke-width="1.7"/><line x1="205" y1="78" x2="330" y2="137.1" stroke="#1d4ed8" stroke-width="1.7"/><line x1="205" y1="78" x2="122.5" y2="39" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="172" y1="78" x2="270" y2="155.2" stroke="#0f6e56" stroke-width="1.7"/><line x1="205" y1="104" x2="122.5" y2="39" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="172" y1="104" x2="172" y2="85" stroke="#0f172a" stroke-width="2.6"/><polygon points="172,78 175.4,86 168.6,86" fill="#0f172a"/><line x1="122.5" y1="104" x2="122.5" y2="46" stroke="#0f6e56" stroke-width="2.6" stroke-dasharray="4 3"/><polygon points="122.5,39 125.9,47 119.1,47" fill="#0f6e56"/><text x="182" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="181" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="122.5" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="113.5" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: propriete
**Position de l'objet et image d'une lentille convergente** — On note d la distance de l'objet réel à la lentille et f la distance focale.

| position de l'objet                    | image                                                                              |
| -------------------------------------- | ---------------------------------------------------------------------------------- |
| d > 2f                                 | réelle, renversée, plus petite                                                     |
| d = 2f                                 | réelle, renversée, de même taille, symétrique de l'objet par rapport à la lentille |
| f < d < 2f                             | réelle, renversée, plus grande                                                     |
| d = f (objet dans le plan focal objet) | rejetée à l'infini                                                                 |
| d < f                                  | virtuelle, droite, plus grande (effet de loupe)                                    |

Ces constructions supposent les **conditions de Gauss** : le faisceau traverse la lentille près de son centre optique, et les rayons sont peu inclinés sur l'axe principal. Sinon l'image est déformée et entourée de lumière parasite ; un diaphragme (une surface opaque percée d'un trou centré sur la lentille) rend l'image plus nette. Cas limite : à d = f, on observe l'image « à l'infini » en regardant à travers la lentille.
:::

::: verifie
Avec la même lentille (f = 5 cm), un objet réel est placé à 10 cm. Que peut-on dire de l'image ?

---

La distance vaut d = 10 cm = 2f. L'image est donc réelle, renversée, de même taille que l'objet et symétrique de lui par rapport à la lentille, à 10 cm de l'autre côté. C'est le cas où l'objet est exactement au double de la distance focale.
:::

::: retenir
Deux rayons parmi les trois (parallèle à l'axe, par O, par F) donnent B' à leur intersection ; avec une lentille convergente, un objet réel à d > f donne une image réelle renversée, à d < f une image virtuelle droite et plus grande.
:::

## 🌫️ La lentille divergente et l'objet virtuel

Regarde un texte à travers une lentille divergente : il apparaît toujours plus petit, dans le bon sens, et aucun écran ne l'attrape. Imagine maintenant que les rayons qui arrivent sur la lentille convergent déjà vers un point situé après elle.
Quelle image obtient-on dans chacun de ces deux cas, et comment la construire ?

::: definition
**Lentille divergente et objet virtuel** — Pour une lentille divergente, on construit B' avec deux rayons : le rayon parallèle à l'axe, dont le prolongement du rayon émergent passe par F', et le rayon qui passe par O, non dévié. Un **objet virtuel** est le point de concours des prolongements de rayons incidents : une lentille L₁ donne d'un objet une image réelle (AB), et (AB) est un objet virtuel pour une lentille L₂ placée entre L₁ et (AB). Dans le repère orienté dans le sens de la lumière, un objet réel est avant la lentille (OA < 0) et un objet virtuel après elle (OA > 0).
:::

::: figure Lentille divergente, objet réel : le rayon parallèle à l'axe (en bleu) et le rayon par O (en vert) divergent à la sortie, leurs prolongements en pointillés se coupent en B', et l'image A'B' est virtuelle, droite et plus petite
<svg viewBox="0 0 340 176"><title>Lentille divergente, objet réel : le rayon parallèle à l'axe et le rayon par O émergent en divergeant, les prolongements en pointillés se coupent en B', l'image A'B' est virtuelle, droite et plus petite</title><line x1="8" y1="92" x2="332" y2="92" stroke="#94a3b8" stroke-width="1.4"/><line x1="215" y1="32" x2="215" y2="152" stroke="#0f172a" stroke-width="2.4"/><polygon points="209.5,30 220.5,30 215,40" fill="#0f172a"/><polygon points="209.5,154 220.5,154 215,144" fill="#0f172a"/><circle cx="123" cy="92" r="3.2" fill="#0f172a"/><circle cx="307" cy="92" r="3.2" fill="#0f172a"/><text x="123" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="307" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="215" cy="92" r="2.8" fill="#0f172a"/><text x="223" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="54" y1="56" x2="215" y2="56" stroke="#1d4ed8" stroke-width="1.7"/><line x1="215" y1="56" x2="330" y2="11" stroke="#1d4ed8" stroke-width="1.7"/><line x1="123" y1="92" x2="215" y2="56" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="54" y1="56" x2="330" y2="117.7" stroke="#0f6e56" stroke-width="1.7"/><line x1="215" y1="92" x2="156.5" y2="78.9" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="54" y1="92" x2="54" y2="63" stroke="#0f172a" stroke-width="2.6"/><polygon points="54,56 57.4,64 50.6,64" fill="#0f172a"/><line x1="156.5" y1="92" x2="156.5" y2="85.9" stroke="#0f6e56" stroke-width="2.6" stroke-dasharray="4 3"/><polygon points="156.5,78.9 159.9,86.9 153.1,86.9" fill="#0f6e56"/><text x="54" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="63" y="51" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="161.5" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="147.5" y="74.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: exemple Construire l'image d'un objet réel par une lentille divergente

Valeurs d'illustration : lentille divergente de distance focale 20 cm, objet réel AB = 2 cm à 35 cm de la lentille.

1. Placer F' à 20 cm avant la lentille (OF' = −20 cm) et F à 20 cm après, car la lentille est divergente.
2. Tracer le rayon issu de B parallèle à l'axe ; à la sortie il diverge, et son prolongement, en pointillés, passe par F'.
3. Tracer le rayon issu de B qui passe par O sans le dévier.
4. B' est à l'intersection des deux prolongements : elle est avant la lentille, donc l'image est virtuelle, et au-dessus de l'axe, donc droite.
5. Vérifier : A'B' est nettement plus petite que AB (environ 13 cm de la lentille et moins de 1 cm de haut sur le tracé à l'échelle, contre 2 cm), et la notion suivante en donne les valeurs exactes.

:::

::: piege
**Erreur : croire qu'une lentille divergente peut donner une image réelle d'un objet réel.** L'erreur tente, parce qu'une lentille convergente en donne. Mais les rayons issus d'un objet réel ressortent d'une lentille divergente en s'écartant : seuls leurs prolongements se coupent. L'image est toujours virtuelle, droite et plus petite.
:::

::: figure Lentille divergente, objet virtuel A1B1 (en pointillés) : les rayons qui se dirigent vers B1 émergent en se coupant en B2 ; l'image A2B2 est réelle et plus grande que A1B1
<svg viewBox="0 0 340 176"><title>Lentille divergente, objet virtuel A1B1 : les rayons arrivant sur la lentille se dirigent vers B1 (pointillés) ; ils émergent en se coupant en B2, l'image A2B2 est réelle, droite par rapport à l'objet et plus grande</title><line x1="8" y1="64" x2="332" y2="64" stroke="#94a3b8" stroke-width="1.4"/><line x1="105" y1="18" x2="105" y2="110" stroke="#0f172a" stroke-width="2.4"/><polygon points="99.5,16 110.5,16 105,26" fill="#0f172a"/><polygon points="99.5,112 110.5,112 105,102" fill="#0f172a"/><circle cx="30" cy="64" r="3.2" fill="#0f172a"/><circle cx="180" cy="64" r="3.2" fill="#0f172a"/><text x="30" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="180" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="105" cy="64" r="2.8" fill="#0f172a"/><text x="113" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="12" y1="94" x2="105" y2="94" stroke="#1d4ed8" stroke-width="1.7"/><line x1="105" y1="94" x2="155" y2="94" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="105" y1="94" x2="255" y2="154" stroke="#1d4ed8" stroke-width="1.7"/><line x1="5" y1="4" x2="255" y2="154" stroke="#0f6e56" stroke-width="1.7"/><line x1="155" y1="64" x2="155" y2="87" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="4 3"/><polygon points="155,94 151.6,86 158.4,86" fill="#0f172a"/><line x1="255" y1="64" x2="255" y2="147" stroke="#0f6e56" stroke-width="2.6"/><polygon points="255,154 251.6,146 258.4,146" fill="#0f6e56"/><text x="156" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A1</text><text x="168" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B1</text><text x="256" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A2</text><text x="268" y="157" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B2</text></svg>
:::

::: propriete
**Images d'un objet virtuel** — Soit d la distance de l'objet virtuel à la lentille.

| lentille    | position           | image                                                  |
| ----------- | ------------------ | ------------------------------------------------------ |
| convergente | tout objet virtuel | réelle, droite, plus petite                            |
| divergente  | d < f              | réelle, droite, plus grande                            |
| divergente  | d = f              | rejetée à l'infini                                     |
| divergente  | d > f              | virtuelle, renversée (plus grande seulement si d < 2f) |

Cas limite pour une lentille divergente : un objet réel donne toujours une image virtuelle, droite et plus petite, et c'est seulement avec un objet virtuel que l'image devient réelle.
:::

::: exemple Construire l'image d'un objet virtuel (deux lentilles non accolées)

Valeurs d'illustration : une lentille L₁ donne d'un objet une image réelle A₁B₁ de 1 cm de haut, renversée, située 6 cm après O₁. On place entre L₁ et A₁B₁ une lentille divergente L₂ de distance focale 3 cm, à 4 cm après O₁.

1. Situer A₁B₁ par rapport à L₂ : elle est à 6 − 4 = 2 cm après O₂, car les distances se retranchent le long de l'axe.
2. Conclure que A₁B₁ est un objet virtuel pour L₂, puisque les rayons se dirigent vers elle alors qu'elle est après la lentille.
3. Comparer la distance d = 2 cm à f = 3 cm : d < f, donc, d'après le tableau, l'image est réelle, droite par rapport à A₁B₁ et plus grande. Le calcul le confirme, avec O₂A₁ = +2 cm (objet virtuel) et O₂F' = −3 cm (divergente) : 1 / O₂A₂ = 1 / O₂A₁ + 1 / O₂F' = 1/2 − 1/3 = 1/6, donc O₂A₂ = +6 cm, image réelle après L₂. Le grandissement de L₂ vaut γ₂ = O₂A₂ / O₂A₁ = 6 / 2 = 3, puis γ = γ₁ × γ₂ = 3 γ₁ : le grandissement total est trois fois celui de L₁, de même signe (A₂B₂ de 3 cm, renversée comme A₁B₁ par rapport à l'objet de départ).
4. Vérifier avec la figure, tracée à ces valeurs : les deux rayons qui visent B₁ se coupent bien après la lentille en B₂, et A₂B₂ est plus grande que A₁B₁.

:::

::: verifie
Une lentille divergente de distance focale 30 cm reçoit des rayons qui convergeraient en un point situé à 40 cm derrière elle. Quelle est la nature de l'image ?

---

Le point visé est derrière la lentille : c'est un objet virtuel, à d = 40 cm. Comme d > f = 30 cm, l'image est virtuelle et renversée, d'après le tableau, et plus grande seulement si d < 2f = 60 cm, ce qui est le cas ici.
:::

::: retenir
Un objet réel donne d'une lentille divergente une image virtuelle, droite et plus petite ; seul un objet virtuel peut donner une image réelle, selon qu'il est à d < f ou d > f.
:::

## 🧮 La relation de conjugaison et le grandissement

Un photographe vise une carte postale posée à 55 cm de l'objectif, de distance focale 50 mm (valeurs d'illustration).
À quelle distance de la lentille faut-il placer la pellicule pour que l'image soit nette, et quelle taille aura-t-elle sur la pellicule ?

::: definition
**Relation de conjugaison et grandissement** — Pour une lentille de centre O, un objet AB perpendiculaire à l'axe et son image A'B', avec les mesures algébriques :

$$ 1 / OA' − 1 / OA = 1 / OF' $$

$$ γ = A'B' / AB = OA' / OA $$

Dans le repère orienté dans le sens de la lumière, OA est négatif pour un objet réel et positif pour un objet virtuel ; OA' est positif pour une image réelle (après la lentille) et négatif pour une image virtuelle (avant elle). Si γ > 0, l'image est droite ; si γ < 0, elle est renversée ; si |γ| > 1, elle est plus grande que l'objet, si |γ| < 1, plus petite.
:::

::: figure Repère orienté dans le sens de la lumière : OA est négatif (objet réel avant la lentille), OF' et OA' sont positifs (après la lentille)
<svg viewBox="0 0 340 190"><title>Repère orienté dans le sens de la lumière : OA est négatif pour un objet réel avant la lentille, OF' et OA' sont positifs après elle</title><line x1="8" y1="72" x2="300" y2="72" stroke="#94a3b8" stroke-width="1.4"/><line x1="205" y1="16" x2="205" y2="128" stroke="#0f172a" stroke-width="2.4"/><polygon points="205,14 199.5,24 210.5,24" fill="#0f172a"/><polygon points="205,130 199.5,120 210.5,120" fill="#0f172a"/><line x1="302" y1="72" x2="326" y2="72" stroke="#0f172a" stroke-width="2.2"/><polygon points="334,72 325,75.4 325,68.6" fill="#0f172a"/><text x="322" y="63" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><circle cx="40" cy="72" r="3.6" fill="#0f172a"/><circle cx="260" cy="72" r="3.6" fill="#0f172a"/><circle cx="287.5" cy="72" r="3.6" fill="#0f6e56"/><circle cx="205" cy="72" r="3" fill="#0f172a"/><text x="40" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="260" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><text x="287.5" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="214" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="205" y1="112" x2="46" y2="112" stroke="#0f172a" stroke-width="1.6"/><polygon points="40,112 47,108.6 47,115.4" fill="#0f172a"/><text x="122.5" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OA &lt; 0</text><line x1="205" y1="140" x2="254" y2="140" stroke="#0f172a" stroke-width="1.6"/><polygon points="260,140 253,143.4 253,136.6" fill="#0f172a"/><text x="232.5" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OF' &gt; 0</text><line x1="205" y1="168" x2="281.5" y2="168" stroke="#0f6e56" stroke-width="1.6"/><polygon points="287.5,168 280.5,171.4 280.5,164.6" fill="#0f6e56"/><text x="246.2" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OA' &gt; 0</text><line x1="205" y1="132" x2="205" y2="168" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="40" y1="78" x2="40" y2="112" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="260" y1="78" x2="260" y2="140" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="287.5" y1="78" x2="287.5" y2="168" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/></svg>
:::

La figure rappelle le sens à donner aux signes : on part toujours de O, et un trajet vers la gauche est négatif.

::: exemple Placer la pellicule d'un appareil photo

Valeurs d'illustration : OF' = +50 mm, carte postale réelle à 55 cm = 550 mm de l'objectif.

1. Écrire OA = −550 mm, car l'objet réel est avant la lentille, et utiliser la même unité pour toutes les longueurs.
2. Appliquer la relation de conjugaison : 1 / OA' = 1 / OA + 1 / OF' = −1 / 550 + 1 / 50 = (−1 + 11) / 550 = 10 / 550.
3. Inverser : OA' = 55 mm. Il est positif, donc l'image est réelle et se forme sur la pellicule à 55 mm de la lentille.
4. Calculer le grandissement : γ = OA' / OA = 55 / (−550) = −0,10, donc l'image est renversée et dix fois plus petite : 10 cm × 15 cm donnent 1,0 cm × 1,5 cm.
5. Vérifier l'ordre de grandeur : pour un objet éloigné, l'image est proche du foyer image (50 mm), et 55 mm est un peu plus loin : cohérent.

:::

::: piege
**Erreur : prendre la distance de l'objet comme valeur positive.** L'erreur tente, parce que 550 mm est bien une distance. Mais OA est une mesure algébrique : avec +550 mm, on trouverait 1 / OA' = 1 / 550 + 1 / 50 = 12 / 550, soit OA' = 45,8 mm, une valeur fausse. Autre erreur voisine : écrire γ = OA / OA' au lieu de OA' / OA donnerait −10, une image dix fois plus grande.
:::

::: propriete
**Ce qu'il faut savoir** — On en tire OA' = OA × OF' / (OA + OF'). Si OA = −2f, alors OA' = +2f et γ = −1. Si OA = −f, le dénominateur est nul : l'image est rejetée à l'infini. Si l'on trace 1 / OA' en fonction de 1 / OA pour une lentille donnée, on obtient une droite de pente 1 et d'ordonnée à l'origine 1 / OF'. Cas limite : OA et OF' doivent être dans la même unité, sinon la relation n'a pas de sens.
:::

::: verifie
Un objet réel AB = 2 cm est à 35 cm d'une lentille convergente de distance focale 20 cm. Où est l'image, et quelle est sa taille ?

---

On pose OA = −35 cm et OF' = +20 cm : 1 / OA' = −1 / 35 + 1 / 20 = (−4 + 7) / 140 = 3 / 140, donc OA' ≈ +46,7 cm : l'image est réelle. γ = OA' / OA = 46,7 / (−35) ≈ −1,33, donc A'B' = γ × AB ≈ −2,67 cm : renversée et plus grande, comme l'annonçait f < d < 2f.
:::

::: retenir
1 / OA' − 1 / OA = 1 / OF' et γ = OA' / OA, avec OA < 0 pour un objet réel et OA' > 0 pour une image réelle ; le signe de γ donne le sens, sa valeur absolue la taille.
:::

## 🔗 Les lentilles accolées

Deux lentilles collées l'une à l'autre, comme dans certains objectifs, forment un seul bloc : leurs centres optiques coïncident presque et leurs axes principaux se confondent.
Peut-on remplacer ces deux lentilles par une seule, et quelle serait sa vergence ?

::: definition
**Vergence de deux lentilles accolées** — Deux lentilles minces accolées, de vergences C₁ et C₂, équivalent à une lentille mince de vergence :

$$ C = C₁ + C₂ $$

La relation de conjugaison de l'ensemble s'écrit donc 1 / OA' − 1 / OA = C₁ + C₂.
:::

::: figure Deux lentilles accolées, L1 convergente et L2 divergente, équivalent à une seule lentille de vergence C = C1 + C2
<svg viewBox="0 0 340 150"><title>Deux lentilles minces accolées, L1 de vergence C1 et L2 de vergence C2, équivalent à une seule lentille de vergence C1 + C2</title><line x1="15" y1="70" x2="150" y2="70" stroke="#94a3b8" stroke-width="1.4"/><line x1="190" y1="70" x2="325" y2="70" stroke="#94a3b8" stroke-width="1.4"/><line x1="70" y1="22" x2="70" y2="118" stroke="#0f6e56" stroke-width="2.4"/><polygon points="70,20 64.5,30 75.5,30" fill="#0f6e56"/><polygon points="70,120 64.5,110 75.5,110" fill="#0f6e56"/><line x1="82" y1="22" x2="82" y2="118" stroke="#b91c1c" stroke-width="2.4"/><polygon points="76.5,20 87.5,20 82,30" fill="#b91c1c"/><polygon points="76.5,120 87.5,120 82,110" fill="#b91c1c"/><text x="60" y="10" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L1</text><text x="92" y="10" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L2</text><text x="76" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C1 C2</text><text x="170" y="74" text-anchor="middle" font-size="26" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">=</text><line x1="258" y1="22" x2="258" y2="118" stroke="#0f172a" stroke-width="2.4"/><polygon points="252.5,20 263.5,20 258,30" fill="#0f172a"/><polygon points="252.5,120 263.5,120 258,110" fill="#0f172a"/><text x="258" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C = C1 + C2</text></svg>
:::

Sur la figure, les vergences C1 et C2 s'ajoutent en valeur algébrique, avec leur signe.

::: exemple Un objet virtuel à travers deux lentilles accolées

Valeurs d'illustration : L₁ de vergence C₁ = 2,5 δ et L₂ de vergence C₂ = −5 δ, accolées ; objet virtuel à 1,2 m de O (OA = +1,2 m).

1. Calculer la vergence équivalente : C = C₁ + C₂ = 2,5 − 5 = −2,5 δ, car les vergences s'ajoutent.
2. Appliquer la relation : 1 / OA' = 1 / OA + C = 1 / 1,2 − 2,5 ≈ 0,833 − 2,5 = −1,667 m⁻¹.
3. Inverser : OA' ≈ −0,60 m, négatif, donc l'image est virtuelle.
4. Calculer le grandissement : γ = OA' / OA = −0,60 / 1,2 = −0,50, donc l'image est renversée et deux fois plus petite.
5. Vérifier en passant par L₁ seule : 1 / OA₁ = 1 / 1,2 + 2,5, soit OA₁ = 0,30 m et γ₁ = 0,25, puis γ₂ = −2 pour L₂, et γ₁ × γ₂ = −0,50 : le résultat concorde.

:::

::: piege
**Erreur : additionner les distances focales au lieu des vergences.** L'erreur tente, parce que les focales se mesurent aussi en unité de longueur. Mais ce sont les vergences qui s'ajoutent : avec f₁ = +40 cm et f₂ = −20 cm, « 40 − 20 = +20 cm » annoncerait une lentille convergente, alors que C = 2,5 − 5 = −2,5 δ donne OF' = −0,40 m, une lentille divergente de focale 40 cm.
:::

::: propriete
**Grandissement de l'ensemble** — Le grandissement de deux lentilles accolées est le produit des grandissements : γ = γ₁ × γ₂, puisque l'image donnée par L₁ est l'objet de L₂. Cas limite : si C₁ + C₂ = 0, l'ensemble ne dévie pas la lumière.
:::

::: methode
**Mesurer la vergence d'une lentille divergente par accolement** — Une lentille divergente seule ne forme pas d'image réelle d'un objet réel : on lui accole une lentille convergente de vergence connue C₀, avec C₀ > |C|. 1. Mesurer la distance focale f' de l'ensemble, qui est convergent, avec un objet éloigné et un écran. 2. En déduire C' = 1 / f' . 3. Calculer C = C' − C₀ et f = 1 / |C|. Cas limite : si C₀ était plus petite que |C|, l'ensemble serait divergent et la méthode échouerait.
:::

::: verifie
Une lentille convergente de 4 δ est accolée à une lentille divergente inconnue. L'ensemble a pour vergence 1,5 δ. Quelle est la vergence et la distance focale de la divergente ?

---

Les vergences s'ajoutent : C' = C₀ + C, donc C = C' − C₀ = 1,5 − 4 = −2,5 δ. La lentille est divergente et f = 1 / |C| = 1 / 2,5 = 0,40 m, soit 40 cm.
:::

::: retenir
Deux lentilles accolées équivalent à une lentille de vergence C = C₁ + C₂ (jamais la somme des focales) et γ = γ₁ × γ₂ ; accoler une convergente C₀ > |C| permet de mesurer une divergente : C = C' − C₀.
:::

## 📏 Mesurer une distance focale : les méthodes de Bessel et de Silbermann

Pour une lentille convergente, la méthode directe consiste à viser un objet éloigné et à mesurer la distance entre la lentille et l'écran où l'image est nette. Mais sur un banc d'optique de laboratoire, on dispose seulement d'un objet et d'un écran à distance fixe.
Comment trouver f en déplaçant uniquement la lentille entre eux ?

::: definition
**Méthode de Bessel** — On fixe un objet AB et un écran à la distance D l'un de l'autre. Si D > 4f, il existe deux positions O₁ et O₂ de la lentille, distantes de d, qui donnent chacune une image nette de AB sur l'écran. La distance focale est :

$$ f = (D² − d²) / (4D) $$

:::

::: figure Montage de Bessel : l'objet AB et l'écran E sont fixes, à la distance D ; la lentille donne une image nette sur l'écran aux deux positions O1 et O2, distantes de d
<svg viewBox="0 0 340 176"><title>Montage de Bessel : l'objet AB et l'écran E sont fixes, à la distance D ; deux positions O1 et O2 de la lentille, distantes de d, donnent chacune une image nette</title><line x1="10" y1="82" x2="330" y2="82" stroke="#94a3b8" stroke-width="1.4"/><line x1="24" y1="82" x2="24" y2="59" stroke="#0f172a" stroke-width="2.6"/><polygon points="24,52 27.4,60 20.6,60" fill="#0f172a"/><circle cx="24" cy="82" r="3" fill="#0f172a"/><text x="15" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="15" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="314" y1="34" x2="314" y2="130" stroke="#0f172a" stroke-width="5"/><text x="316" y="26" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="111" y1="46" x2="111" y2="118" stroke="#94a3b8" stroke-width="2.4"/><polygon points="111,44 105.5,54 116.5,54" fill="#94a3b8"/><polygon points="111,120 105.5,110 116.5,110" fill="#94a3b8"/><line x1="227" y1="46" x2="227" y2="118" stroke="#0f6e56" stroke-width="2.4"/><polygon points="227,44 221.5,54 232.5,54" fill="#0f6e56"/><polygon points="227,120 221.5,110 232.5,110" fill="#0f6e56"/><text x="111" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O1</text><text x="227" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O2</text><line x1="24" y1="158" x2="308" y2="158" stroke="#0f172a" stroke-width="1.5"/><polygon points="314,158 307,161.4 307,154.6" fill="#0f172a"/><line x1="314" y1="158" x2="30" y2="158" stroke="#0f172a" stroke-width="1.5"/><polygon points="24,158 31,154.6 31,161.4" fill="#0f172a"/><text x="169" y="153" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="24" y1="90" x2="24" y2="162" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="314" y1="134" x2="314" y2="162" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="111" y1="14" x2="221" y2="14" stroke="#0f6e56" stroke-width="1.5"/><polygon points="227,14 220,17.4 220,10.6" fill="#0f6e56"/><line x1="227" y1="14" x2="117" y2="14" stroke="#0f6e56" stroke-width="1.5"/><polygon points="111,14 118,10.6 118,17.4" fill="#0f6e56"/><text x="183" y="28" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text><line x1="111" y1="18" x2="111" y2="42" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="227" y1="18" x2="227" y2="42" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/></svg>
:::

Sur la figure, D est la distance fixe entre l'objet et l'écran, et d est le déplacement de la lentille entre ses deux positions.

::: exemple Calculer f par la méthode de Bessel

Valeurs d'illustration : D = 1,00 m et d = 0,40 m.

1. Exprimer D et d dans la même unité, ici le mètre, car la formule mélange D² et d².
2. Calculer D² − d² = 1,00 − 0,16 = 0,84 m², car la formule demande les carrés.
3. Diviser par 4D : f = 0,84 / (4 × 1,00) = 0,21 m = 21 cm.
4. Vérifier : 4f = 0,84 m est bien inférieur à D = 1,00 m ; et avec O₁ à (D − d) / 2 = 0,30 m de l'objet, 1 / 0,70 + 1 / 0,30 ≈ 4,76 m⁻¹ donne bien f = 0,21 m.

:::

::: piege
**Erreur : appliquer f = D / 4 alors que l'on observe deux positions de la lentille.** L'erreur tente, parce que la formule est courte et porte sur la même distance D. Mais D / 4 ne vaut que dans le cas limite d'une seule position. Avec D = 1,00 m et d = 0,40 m, D / 4 = 0,25 m, alors que f = 0,21 m : l'écart est de presque 20 %.
:::

::: propriete
**Méthode de Silbermann** — C'est le cas limite de celle de Bessel : on diminue D jusqu'à ce que les deux positions O₁ et O₂ se confondent, c'est-à-dire d = 0. La lentille est alors à D / 2 de l'objet et de l'écran, et :

$$ f = D / 4 $$

Dans ce cas, OA = −2f, OA' = 2f et γ = −1. Cas limite de la méthode de Bessel : si D < 4f, aucune position de la lentille ne donne d'image nette sur l'écran.
:::

::: verifie
Avec un objet et un écran distants de D = 90 cm, une lentille convergente donne une image nette en deux positions distantes de d = 30 cm. Quelle est sa distance focale ?

---

La formule de Bessel donne f = (D² − d²) / (4D) = (8 100 − 900) / 360 = 20 cm. On vérifie D > 4f : 4 × 20 = 80 cm, inférieur à 90 cm, donc deux positions existent bien. Avec D = 80 cm exactement, il n'y en aurait qu'une (Silbermann) et f = D / 4 = 20 cm.
:::

::: retenir
Bessel : avec D > 4f, deux positions distantes de d et f = (D² − d²) / (4D) ; Silbermann : une seule position, f = D / 4, l'objet et l'image à 2f de la lentille.
:::

> 🏆 Tu sais maintenant prévoir une image avec une lentille : sa nature et sa position par un tracé, sa taille par le grandissement, sa distance focale par une expérience. Il te reste à voir comment ces lentilles s'associent dans les instruments d'optique.
