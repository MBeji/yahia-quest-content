# 🪞 La réflexion de la lumière — miroirs plans et images

> 💡 «Un lac calme montre les montagnes à l'envers, comme s'il y en avait un second exemplaire au fond de l'eau. Qu'est-ce qu'on voit vraiment là, et où ?»

La lumière qui arrive sur une surface peut être renvoyée. Tu vas apprendre à **prévoir** où elle repart, puis à **construire** ce que l'on voit dans un miroir plan. Huit notions : les façons de renvoyer la lumière, le vocabulaire, les lois de Descartes, l'image d'un objet réel, la construction des rayons, l'objet virtuel, le retour inverse, les montages à deux miroirs.

On part d'un principe déjà connu : **dans un milieu transparent et homogène, la lumière se propage en ligne droite**. On la représente par des rayons fléchés. Un **faisceau** est un ensemble de rayons : **cylindrique** (rayons parallèles), **conique divergent** (les rayons s'écartent d'un sommet) ou **conique convergent** (ils se rapprochent d'un sommet).

## 💧 Ce que devient la lumière sur une surface

Tu envoies un laser sur l'eau d'un aquarium, puis sur une feuille d'aluminium bien lisse.
Où va la lumière dans chaque cas ?

Sur l'eau, la plus grande partie **entre** dans l'eau (elle se réfracte : c'est le chapitre suivant). Une partie est renvoyée dans l'air, dans **une direction précise**. Une autre est renvoyée **dans toutes les directions** et forme une tache visible de partout. Sur le métal poli, plus rien ne traverse : presque toute la lumière repart dans la direction précise.

::: definition
**Réflexion** — La surface de séparation de deux milieux transparents, ou la surface polie d'un métal, renvoie de la lumière dans une direction déterminée. **Diffusion** — Renvoi de la lumière dans toutes les directions.
:::

- **Réflexion vitreuse** (eau, verre) : elle est **partielle**, le reste de la lumière traverse.
- **Réflexion métallique** (métal poli) : **presque toute** la lumière reçue est renvoyée ; on peut la considérer comme une réflexion totale.
- **Surface non polie** entre deux milieux transparents : on n'observe que la diffusion.

::: figure La vitre partage la lumière, le métal la renvoie presque toute, le papier mat la disperse
<svg viewBox="0 0 360 190"><title>Un pinceau sur une vitre, un métal poli et une feuille de papier</title><rect x="10" y="120" width="100" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.2"/><path d="M22 54 L60 120" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M44.9 93.8 L37.8 88.6 L44 85 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M60 120 L98 54" fill="none" stroke="#b91c1c" stroke-width="1.1"/><path d="M82.9 80.2 L82 89 L75.8 85.4 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M64.9 134 L90.3 178" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M80.9 161.8 L73.8 156.7 L80.1 153.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M60 120 L64.9 134" fill="none" stroke="#b91c1c" stroke-width="1.6"/><rect x="130" y="120" width="100" height="14" fill="#94a3b8" stroke="#0f172a" stroke-width="1.2"/><path d="M142 54 L180 120" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M164.9 93.8 L157.8 88.6 L164 85 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M180 120 L218 54" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M202.9 80.2 L202 89 L195.8 85.4 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><rect x="250" y="120" width="100" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/><path d="M262 54 L300 120" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M284.9 93.8 L277.8 88.6 L284 85 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M300 120 L256.3 105.8" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M261.2 107.4 L269.9 106.4 L267.7 113.3 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M300 120 L270.4 84.8" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M273.8 88.7 L281.7 92.6 L276.2 97.2 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M300 120 L290.4 75" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M291.5 80.1 L296.7 87.2 L289.7 88.7 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M300 120 L314.2 76.3" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M312.6 81.2 L313.6 89.9 L306.7 87.7 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M300 120 L333.1 88" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M329.3 91.7 L326.1 99.8 L321.1 94.6 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M300 120 L343.7 105.8" fill="none" stroke="#d97706" stroke-width="1.2"/><path d="M338.8 107.4 L332.3 113.3 L330.1 106.4 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="60" y="24" text-anchor="middle" font-size="12" fill="#0f172a">vitre</text><text x="180" y="24" text-anchor="middle" font-size="12" fill="#0f172a">métal poli</text><text x="300" y="24" text-anchor="middle" font-size="12" fill="#0f172a">papier mat</text></g></svg>
:::

::: exemple Identifier une surface par ce qu'on observe
Un pinceau tombe sur une plaque inconnue. La tache est visible depuis toutes les places de la salle.
1. Être vue de partout veut dire que la lumière repart dans toutes les directions.
2. C'est une diffusion : la plaque n'est pas polie.
3. Un métal poli aurait envoyé la lumière dans une seule direction : hors de celle-ci, on n'aurait presque rien vu.
:::

::: piege
**Erreur : dire qu'un mur blanc « réfléchit comme un miroir ».** Les deux renvoient beaucoup de lumière, mais le mur la renvoie dans toutes les directions : c'est une diffusion. On n'y voit pas d'image de soi.
:::

::: verifie À toi : la vitrine
Une vitrine renvoie une partie de la lumière d'un lampadaire et laisse passer le reste. De quelle réflexion s'agit-il ?

---

D'une réflexion vitreuse : partielle, à la surface de séparation de deux milieux transparents.
:::

::: retenir
Surface polie : une direction. Surface rugueuse : toutes les directions. Verre : réflexion partielle ; métal poli : presque totale.
:::

## 🧭 Miroir, normale et angles

Pour décrire la réflexion, il faut des mots précis.
Par rapport à quoi mesure-t-on la direction d'un rayon ?

On appelle **miroir** toute surface polie réfléchissante ; un **miroir plan** est une surface plane réfléchissante. Le miroir courant, ou glace, est une plaque de verre dont la face arrière porte une mince pellicule d'argent ou d'aluminium. On le dessine par un trait droit, **hachuré du côté non réfléchissant**. Un **pinceau** de lumière est un faisceau assez fin pour être confondu avec un rayon.

- **Rayon incident SI** : il part de la source S et tombe sur le miroir (M).
- **Point d'incidence I** : le point où il touche le miroir.
- **Rayon réfléchi IR** : le rayon renvoyé.
- **Normale N′IN** : la perpendiculaire au miroir en I.
- **Plan d'incidence** : le plan qui contient la normale et le rayon incident.
- **Angle d'incidence i** : l'angle entre le rayon incident et la **normale**.
- **Angle de réflexion r** : l'angle entre le rayon réfléchi et la **normale**.

Dans la suite, « angle » désigne la mesure de l'angle.

::: figure Les angles i et r partent tous les deux de la normale, pas du miroir
<svg viewBox="0 0 340 230"><title>Vocabulaire de la réflexion sur un miroir plan</title><path d="M40 180 L300 180" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M44 180 L39 187 M52 180 L47 187 M60 180 L55 187 M68 180 L63 187 M76 180 L71 187 M84 180 L79 187 M92 180 L87 187 M100 180 L95 187 M108 180 L103 187 M116 180 L111 187 M124 180 L119 187 M132 180 L127 187 M140 180 L135 187 M148 180 L143 187 M156 180 L151 187 M164 180 L159 187 M172 180 L167 187 M180 180 L175 187 M188 180 L183 187 M196 180 L191 187 M204 180 L199 187 M212 180 L207 187 M220 180 L215 187 M228 180 L223 187 M236 180 L231 187 M244 180 L239 187 M252 180 L247 187 M260 180 L255 187 M268 180 L263 187 M276 180 L271 187 M284 180 L279 187 M292 180 L287 187" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M170 40 L170 205" fill="none" stroke="#64748b" stroke-width="1.4" stroke-dasharray="6 4"/><path d="M71 81 L170 180" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M128.3 138.3 L120.1 135.2 L125.2 130.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 180 L269 81" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M227.3 122.7 L224.2 130.9 L219.1 125.8 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M143.1 153.1 A38 38 0 0 1 170 142" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M170 134 A46 46 0 0 1 202.5 147.5" fill="none" stroke="#1d4ed8" stroke-width="1.4"/><circle cx="170" cy="180" r="3" fill="#0f172a"/><circle cx="71" cy="81" r="3.4" fill="#b91c1c"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="59" y="81" text-anchor="middle" font-size="13" fill="#b91c1c">S</text><text x="281" y="81" text-anchor="middle" font-size="13" fill="#b91c1c">R</text><text x="170" y="32" text-anchor="middle" font-size="12" fill="#0f172a">N</text><text x="170" y="220" text-anchor="middle" font-size="12" fill="#0f172a">N′</text><text x="156" y="202" text-anchor="middle" font-size="13" fill="#0f172a">I</text><text x="153" y="130" text-anchor="middle" font-size="14" fill="#0f6e56">i</text><text x="192" y="124" text-anchor="middle" font-size="14" fill="#1d4ed8">r</text><text x="318" y="184" text-anchor="middle" font-size="12" fill="#0f172a">(M)</text></g></svg>
:::

::: exemple Passer de l'angle avec le miroir à l'angle d'incidence
Un rayon fait 30° avec la surface d'un miroir (valeurs d'illustration).
1. La normale est perpendiculaire au miroir : elle fait 90° avec lui.
2. Le rayon est entre le miroir et la normale : i = 90° − 30° = 60°.
3. Vérification : un rayon presque couché sur le miroir a une incidence proche de 90°. 30° avec le miroir est assez couché : 60° est cohérent.
:::

::: piege
**Erreur : mesurer i à partir du miroir.** « L'angle que je vois entre le rayon et la surface, c'est i. » Non : i se mesure à partir de la normale. Les deux angles sont complémentaires.
:::

::: verifie À toi : le bon angle
Un rayon arrive perpendiculairement à un miroir. Que vaut i ?

---

i = 0° : le rayon est confondu avec la normale.
:::

::: retenir
Normale = perpendiculaire au miroir en I. i et r se mesurent **depuis la normale**.
:::

## 📐 Les lois de Descartes

Un pinceau tombe sur un petit miroir posé au centre d'un disque gradué.
Que remarques-tu quand tu inclines le faisceau ?

On lit, pour chaque angle d'incidence, l'angle de réflexion (tableau du manuel) :

| i (°) | 0 | 10 | 20 | 40 | 50 | 60 | 80 |
|---|---|---|---|---|---|---|---|
| r (°) | 0 | 10 | 20 | 40 | 50 | 60 | 80 |

De plus, le rayon réfléchi reste visible sur le disque, qui contient la normale et le rayon incident.

::: propriete
**Lois de Descartes relatives à la réflexion**
1ʳᵉ loi : le rayon réfléchi est situé dans le **plan d'incidence**.
2ᵉ loi : l'angle de réflexion est égal à l'angle d'incidence, **r = i**.
:::

Les rayons incident et réfléchi sont donc **symétriques par rapport à la normale**, de part et d'autre d'elle. Si l'incidence est normale (i = 0), ils sont confondus. L'angle entre le rayon incident et le rayon réfléchi vaut i + r = 2i.

::: figure Sur le disque gradué, le rayon réfléchi est à 50° de la normale, comme le rayon incident
<svg viewBox="0 0 340 200"><title>Disque gradué : rayons incident et réfléchi à 50 degrés de la normale</title><path d="M40 170 A130 130 0 0 1 300 170" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><path d="M40 170 L49 170" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M42 147.4 L46.9 148.3" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M47.8 125.5 L52.5 127.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M57.4 105 L65.2 109.5" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M70.4 86.4 L74.2 89.7" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M86.4 70.4 L89.7 74.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M105 57.4 L109.5 65.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M125.5 47.8 L127.2 52.5" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M147.4 42 L148.3 46.9" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M170 40 L170 49" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M192.6 42 L191.7 46.9" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M214.5 47.8 L212.8 52.5" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M235 57.4 L230.5 65.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M253.6 70.4 L250.3 74.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M269.6 86.4 L265.8 89.7" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M282.6 105 L274.8 109.5" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M292.2 125.5 L287.5 127.2" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M298 147.4 L293.1 148.3" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M300 170 L291 170" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M138 170 L202 170" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M142 170 L137 177 M150 170 L145 177 M158 170 L153 177 M166 170 L161 177 M174 170 L169 177 M182 170 L177 177 M190 170 L185 177 M198 170 L193 177" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M170 170 L170 41" fill="none" stroke="#64748b" stroke-width="1.4" stroke-dasharray="6 4"/><path d="M70.4 86.4 L170 170" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M128.3 135 L119.8 132.6 L124.4 127.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 170 L269.6 86.4" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M227.8 121.5 L224 129.4 L219.4 123.9 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M139.4 144.3 A40 40 0 0 1 170 130" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M170 122 A48 48 0 0 1 206.8 139.1" fill="none" stroke="#1d4ed8" stroke-width="1.4"/><circle cx="170" cy="170" r="3" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="27" y="174" text-anchor="middle" font-size="11" fill="#0f172a">90</text><text x="60.5" y="82.1" text-anchor="middle" font-size="11" fill="#0f172a">50</text><text x="170" y="31" text-anchor="middle" font-size="11" fill="#0f172a">0</text><text x="279.5" y="82.1" text-anchor="middle" font-size="11" fill="#0f172a">50</text><text x="313" y="174" text-anchor="middle" font-size="11" fill="#0f172a">90</text><text x="150" y="122" text-anchor="middle" font-size="11" fill="#0f6e56">50°</text><text x="193" y="116" text-anchor="middle" font-size="11" fill="#1d4ed8">50°</text></g></svg>
:::

::: exemple L'angle entre les deux rayons
Un rayon fait 30° avec un miroir (valeurs d'illustration).
1. i = 90° − 30° = 60°.
2. 2ᵉ loi : r = i = 60°.
3. Angle entre les deux rayons : i + r = 120°.
4. Contrôle : 30° + 120° + 30° = 180°, l'angle plat du miroir.
:::

::: piege
**Erreur : prendre l'angle entre les deux rayons pour i.** Si les rayons incident et réfléchi font 70° entre eux, chacun est à 35° de la normale : i = 35°, pas 70°.
:::

::: verifie À toi : incidence presque rasante
Un rayon arrive à i = 85° (valeurs d'illustration). Où repart le rayon réfléchi ?

---

Dans le plan d'incidence, de l'autre côté de la normale, à r = 85° : presque couché sur le miroir.
:::

::: retenir
Rayon réfléchi dans le plan d'incidence et r = i. Entre les deux rayons : 2i.
:::

## 👁️ L'image d'un objet réel

Tu te regardes dans le miroir de la salle de bain.
Celui que tu vois « derrière » le mur, y est-il vraiment ?

Sur un quadrillage, on place un petit miroir vertical et un point A. On repère A′, ce qu'on voit « dans » le miroir : il est sur la **normale** au miroir passant par A, à la **même distance** du plan du miroir que A, de l'autre côté.

L'expérience des deux bougies le montre : une vitre verticale sert de miroir, et deux bougies identiques sont placées à la même distance de part et d'autre. On n'allume que celle de devant. Du côté de cette bougie, la seconde **paraît allumée** ; vue de l'autre côté, elle est éteinte. La flamme « derrière » la vitre n'existe pas.

L'œil voit un point quand il reçoit un faisceau **divergent** qui en vient. Après le miroir, les rayons divergent comme s'ils sortaient de A′. L'œil les prolonge en ligne droite jusqu'à A′.

::: definition
**Objet réel et image virtuelle** — Un point objet **réel** est à l'intersection des rayons reçus (rayons divergents). Un point image **virtuel** est à l'intersection des **prolongements** des rayons reçus par l'œil (ou par un autre détecteur).
:::

::: propriete
D'un objet lumineux **réel**, un miroir plan donne une image **virtuelle**, **symétrique** de l'objet par rapport au plan du miroir.
:::

::: figure Les rayons réfléchis, en trait plein, semblent venir de A′ : derrière le miroir, seuls leurs prolongements en pointillés passent
<svg viewBox="0 0 360 240"><title>Le miroir donne du point A une image A prime située derrière lui</title><path d="M200 20 L200 220" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M200 24 L207 19 M200 32 L207 27 M200 40 L207 35 M200 48 L207 43 M200 56 L207 51 M200 64 L207 59 M200 72 L207 67 M200 80 L207 75 M200 88 L207 83 M200 96 L207 91 M200 104 L207 99 M200 112 L207 107 M200 120 L207 115 M200 128 L207 123 M200 136 L207 131 M200 144 L207 139 M200 152 L207 147 M200 160 L207 155 M200 168 L207 163 M200 176 L207 171 M200 184 L207 179 M200 192 L207 187 M200 200 L207 195 M200 208 L207 203 M200 216 L207 211" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M90 150 L200 106" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M154.2 124.3 L148.1 130.6 L145.4 123.9 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M200 106 L70 54" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M118.3 73.3 L127.1 72.9 L124.4 79.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M200 106 L310 150" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M90 150 L200 112.4" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M154.3 128 L147.9 134 L145.6 127.2 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M200 112.4 L70 68" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M118.2 84.5 L126.9 83.7 L124.6 90.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M200 112.4 L310 150" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M90 150 L310 150" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="2 4"/><path d="M200 145 L195 145" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M195 145 L195 150" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M143 145 L143 155" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M148 145 L148 155" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M253 145 L253 155" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M258 145 L258 155" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M62.5 66.3 L51 54.5" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M67.5 53.3 L51 54.5" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="61" cy="58.3" r="2.6" fill="#0f172a"/><circle cx="90" cy="150" r="4" fill="#b91c1c"/><circle cx="310" cy="150" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="77" y="155" text-anchor="middle" font-size="13" fill="#b91c1c">A</text><text x="325" y="155" text-anchor="middle" font-size="13" fill="#b91c1c">A′</text><text x="200" y="236" text-anchor="middle" font-size="12" fill="#0f172a">(M)</text></g></svg>
:::

Conséquences de la symétrie : l'image a la **même taille** que l'objet ; la distance de l'objet à son image vaut **deux fois** la distance de l'objet au miroir ; la droite et la gauche sont échangées (l'image d'une main droite est une main gauche). C'est pourquoi le mot AMBULANCE est peint inversé de gauche à droite à l'avant du véhicule : le conducteur de devant le lit à l'endroit dans son rétroviseur.

::: exemple S'éloigner du miroir
Akram est à 2,0 m d'un miroir plan vertical et recule de 1,0 m (valeurs d'illustration pour la position de départ).
1. Au départ, l'image est à 2,0 m derrière le miroir : Akram et son image sont à 4,0 m l'un de l'autre.
2. Après le recul, Akram est à 3,0 m, l'image à 3,0 m derrière.
3. Distance Akram–image : 6,0 m. Elle a augmenté de 2,0 m, soit deux fois le recul.
:::

::: piege
**Erreur : croire que l'image est « sur » le miroir ou qu'elle rapetisse quand on s'éloigne.** L'image est derrière le miroir, à la même distance que l'objet, et garde sa taille. Elle paraît plus petite à l'œil seulement parce qu'elle est plus loin de lui.
:::

::: verifie À toi : l'écran derrière le miroir
On place un écran à l'endroit où l'on voit l'image d'une bougie, derrière un miroir. Que recueille-t-il ?

---

Rien : l'image est virtuelle, aucun rayon ne passe réellement par ce point.
:::

::: retenir
Image d'un objet réel : virtuelle, symétrique par rapport au plan du miroir, même taille, droite et gauche échangées.
:::

## ✏️ Construire un rayon et un faisceau réfléchis

On connaît le point A et le miroir.
Comment tracer les rayons réfléchis sans mesurer d'angle ?

1. Tracer un rayon AI jusqu'au miroir.
2. Construire A′, symétrique de A par rapport au plan du miroir.
3. Tracer la droite A′I : en **pointillés** derrière le miroir, en **trait plein** devant, c'est le rayon réfléchi.
4. Recommencer avec un second rayon AI′ : le **faisceau réfléchi** est compris entre les deux rayons réfléchis.

Cette construction respecte bien la 2ᵉ loi : la droite (AA′) est parallèle à la normale en I, et le triangle IAA′ est isocèle ; les angles formés avec la normale sont égaux.

::: figure Les deux rayons réfléchis sont portés par les droites qui passent par A′
<svg viewBox="0 0 360 262"><title>Construction du faisceau réfléchi issu de A</title><path d="M30 160 L330 160" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M34 160 L29 167 M42 160 L37 167 M50 160 L45 167 M58 160 L53 167 M66 160 L61 167 M74 160 L69 167 M82 160 L77 167 M90 160 L85 167 M98 160 L93 167 M106 160 L101 167 M114 160 L109 167 M122 160 L117 167 M130 160 L125 167 M138 160 L133 167 M146 160 L141 167 M154 160 L149 167 M162 160 L157 167 M170 160 L165 167 M178 160 L173 167 M186 160 L181 167 M194 160 L189 167 M202 160 L197 167 M210 160 L205 167 M218 160 L213 167 M226 160 L221 167 M234 160 L229 167 M242 160 L237 167 M250 160 L245 167 M258 160 L253 167 M266 160 L261 167 M274 160 L269 167 M282 160 L277 167 M290 160 L285 167 M298 160 L293 167 M306 160 L301 167 M314 160 L309 167 M322 160 L317 167" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M80 90 L140 160" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M115.6 131.5 L107.7 127.8 L113.1 123.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M80 230 L140 160" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M140 160 L218.1 68.9" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M185.6 106.9 L183.1 115.3 L177.6 110.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M80 90 L190 160" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M143.9 130.6 L135.2 129.4 L139.1 123.3 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M80 230 L190 160" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M190 160 L299.7 90.2" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M253.7 119.5 L248.9 126.8 L245 120.7 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M80 90 L80 230" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="2 4"/><circle cx="80" cy="90" r="4" fill="#b91c1c"/><circle cx="80" cy="230" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><circle cx="140" cy="160" r="2.6" fill="#0f172a"/><circle cx="190" cy="160" r="2.6" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="68" y="86" text-anchor="middle" font-size="13" fill="#b91c1c">A</text><text x="66" y="236" text-anchor="middle" font-size="13" fill="#b91c1c">A′</text><text x="136" y="178" text-anchor="start" font-size="13" fill="#0f172a">I</text><text x="198" y="178" text-anchor="start" font-size="13" fill="#0f172a">I′</text><text x="344" y="164" text-anchor="middle" font-size="12" fill="#0f172a">(M)</text></g></svg>
:::

Pour **voir** un point dans un miroir, il faut que le point d'incidence tombe **sur le miroir**. Pour trouver le rayon qui part de S et arrive à l'œil O, on trace (S′O), où S′ est l'image de S : elle coupe le miroir en I, et le trajet est S → I → O. La longueur du trajet S I O est égale à la distance S′O.

::: exemple Se voir les pieds
Les yeux O sont à 1,50 m du sol, à la verticale des pieds P (valeurs d'illustration). Un miroir vertical est au mur.
1. L'image P′ des pieds est à la même hauteur que P, derrière le miroir, à la même distance.
2. La droite (P′O) coupe le plan du miroir à mi-chemin, donc à mi-hauteur : 1,50 / 2 = 0,75 m.
3. Le bas du miroir doit être à 0,75 m du sol au plus. Cette hauteur **ne dépend pas** de la distance entre le personnage et le miroir : le point d'incidence reste à mi-hauteur.
:::

Quand les deux points ne sont pas à la même distance du miroir, le point I n'est plus à mi-chemin : on utilise des triangles semblables (théorème de Thalès) sur la droite qui joint l'image à l'œil.

::: figure Le rayon des pieds atteint l'œil après réflexion en I, à mi-hauteur entre les yeux et le sol
<svg viewBox="0 0 400 240"><title>Un personnage, ses yeux, ses pieds et le miroir vertical</title><path d="M20 220 L310 220" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M220 33 L220 137.5" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M220 37 L227 32 M220 45 L227 40 M220 53 L227 48 M220 61 L227 56 M220 69 L227 64 M220 77 L227 72 M220 85 L227 80 M220 93 L227 88 M220 101 L227 96 M220 109 L227 104 M220 117 L227 112 M220 125 L227 120 M220 133 L227 128" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M60 220 L60 57.5" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="60" cy="49.5" r="8" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M60 121 L46 220" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M60 79.2 L44 115.5" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M60 220 L220 137.5" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M151.6 172.8 L146.1 179.7 L142.8 173.3 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M220 137.5 L60 55" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M128.4 90.3 L137.2 90.8 L133.9 97.2 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M220 137.5 L380 220" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M220 220 L220 137.5" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="2 3"/><circle cx="380" cy="220" r="3.6" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><circle cx="60" cy="55" r="3" fill="#b91c1c"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="50" y="51" text-anchor="end" font-size="13" fill="#b91c1c">O</text><text x="64" y="236" text-anchor="middle" font-size="13" fill="#b91c1c">P</text><text x="388" y="235" text-anchor="start" font-size="13" fill="#b91c1c">P′</text><text x="234" y="141.5" text-anchor="start" font-size="13" fill="#0f172a">I</text><text x="234" y="88" text-anchor="start" font-size="12" fill="#0f172a">(M)</text></g></svg>
:::

::: piege
**Erreur : reculer pour « voir davantage de soi ».** « Plus je suis loin, plus je me vois en entier. » Pour un miroir vertical et un personnage debout, reculer ne change pas la partie du corps visible.
:::

::: verifie À toi : le haut de la tête
Les yeux sont à 1,50 m et le sommet du crâne à 1,62 m (valeurs d'illustration). Jusqu'à quelle hauteur au moins doit monter le miroir pour voir le sommet du crâne ?

---

Le point d'incidence est à mi-hauteur entre les yeux et le crâne : (1,50 + 1,62) / 2 = 1,56 m.
:::

::: retenir
Le rayon réfléchi semble venir de l'image : on construit l'image, puis on trace la droite jusqu'à l'œil.
:::

## 🎯 Objet virtuel et image réelle

Un projecteur envoie un faisceau **convergent** vers un point B d'un écran.
Que se passe-t-il si un miroir coupe le faisceau avant B ?

Sans miroir, les rayons se croisent en B : on y voit un point net, c'est une **image réelle**. Avec un miroir placé avant B, les rayons ne l'atteignent plus : seuls leurs **prolongements** passent par B. Pour le miroir, B est un **point objet virtuel**. Les rayons réfléchis, eux, se croisent réellement en un point B′, symétrique de B par rapport au plan du miroir : un écran placé en B′ recueille un point net.

::: definition
**Image réelle** — Intersection des rayons d'un faisceau **convergent** : elle peut être reçue sur un écran diffusant. **Objet virtuel** — Sommet d'un faisceau convergent de rayons incidents, interceptés par le miroir **avant** d'avoir atteint ce point.
:::

::: propriete
D'un objet **virtuel**, un miroir plan donne une image **réelle**, symétrique de l'objet par rapport au plan du miroir.
:::

::: figure Les rayons incidents visent B, mais le miroir les renvoie : ils se croisent réellement en B′
<svg viewBox="0 0 360 210"><title>Un faisceau convergent intercepté par un miroir : objet virtuel B, image réelle B prime</title><path d="M230 20 L230 190" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M230 24 L237 19 M230 32 L237 27 M230 40 L237 35 M230 48 L237 43 M230 56 L237 51 M230 64 L237 59 M230 72 L237 67 M230 80 L237 75 M230 88 L237 83 M230 96 L237 91 M230 104 L237 99 M230 112 L237 107 M230 120 L237 115 M230 128 L237 123 M230 136 L237 131 M230 144 L237 139 M230 152 L237 147 M230 160 L237 155 M230 168 L237 163 M230 176 L237 171 M230 184 L237 179" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M30 43 L230 88.9" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M93.9 57.7 L85.3 59.4 L86.9 52.4 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M230 88.9 L300 105" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M230 88.9 L160 105" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M180.6 100.3 L187.6 95 L189.2 102 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M160 105 L121 114" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M128.8 112.2 L135.8 106.9 L137.4 113.9 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M30 167 L230 121.1" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M93.9 152.3 L86.9 157.6 L85.3 150.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M230 121.1 L300 105" fill="none" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M230 121.1 L160 105" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M180.6 109.7 L189.2 108 L187.6 115 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M160 105 L121 96" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M128.8 97.8 L137.4 96.1 L135.8 103.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M160 105 L300 105" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="2 4"/><circle cx="160" cy="105" r="4" fill="#b91c1c"/><circle cx="300" cy="105" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="313" y="110" text-anchor="middle" font-size="13" fill="#b91c1c">B</text><text x="160" y="95" text-anchor="middle" font-size="13" fill="#b91c1c">B′</text><text x="230" y="206" text-anchor="middle" font-size="12" fill="#0f172a">(M)</text></g></svg>
:::

| Objet (avant le miroir) | Faisceau incident | Image donnée par le miroir |
|---|---|---|
| réel, devant le miroir | divergent | virtuelle, derrière |
| virtuel, derrière le miroir | convergent | réelle, devant |

::: exemple Placer l'écran
Un faisceau convergent vise un point B situé à 8 cm derrière un miroir plan (valeurs d'illustration).
1. B n'est pas atteint : c'est un objet virtuel pour le miroir.
2. L'image B′ est réelle, symétrique : à 8 cm **devant** le miroir.
3. L'écran se place en B′ ; il reçoit un point net.
:::

::: piege
**Erreur : « tout ce qui est derrière un miroir est virtuel, tout ce qui est devant est réel ».** C'est la nature des rayons qui décide : s'ils se croisent réellement, c'est réel ; si seuls leurs prolongements se croisent, c'est virtuel.
:::

::: verifie À toi : réel ou virtuel
Un faisceau divergent issu d'une petite lampe tombe sur un miroir. La lampe est-elle un objet réel ou virtuel ? Et son image ?

---

La lampe est un objet réel ; son image est virtuelle.
:::

::: retenir
Rayons qui se croisent vraiment : réel (recueillable sur un écran). Prolongements seulement : virtuel. Le miroir plan transforme réel en virtuel, et inversement.
:::

## 🔁 Le retour inverse de la lumière

On envoie la lumière dans l'autre sens, sur le chemin d'un rayon réfléchi.
Retrouve-t-elle le rayon incident ?

Avec le disque gradué, on fait arriver la lumière par le chemin qu'empruntaient les rayons réfléchis : elle repart par le chemin des anciens rayons incidents, avec les mêmes angles.

::: propriete
**Principe du retour inverse** — Dans tout système optique, le chemin suivi par la lumière est indépendant du sens de propagation.
:::

Ainsi, si une source en S éclaire un point O après réflexion en I, une source placée en O éclaire S en passant par le même point I. Conséquence : « je vois l'œil de celui qui voit mon œil ».

::: exemple Deux miroirs de suite
Un pinceau suit le trajet S → miroir 1 → miroir 2 → T.
1. On place la source en T et on la dirige vers le dernier point d'incidence, sur le miroir 2.
2. La lumière refait le trajet à l'envers : miroir 2, puis miroir 1.
3. Elle atteint S.
:::

::: piege
**Erreur : croire que la lumière passe ailleurs quand on inverse le sens.** L'ancien rayon réfléchi devient le rayon incident, l'ancien incident devient le réfléchi. Le point d'incidence et les angles avec la normale, eux, ne changent pas.
:::

::: verifie À toi : le rétroviseur
Le conducteur voit dans le rétroviseur les yeux d'un passager. Le passager peut-il voir les yeux du conducteur ?

---

Oui : la lumière suit le même chemin dans les deux sens.
:::

::: retenir
Un trajet lumineux peut se parcourir dans les deux sens.
:::

## 🔺 Deux miroirs : réflexions successives

Que se passe-t-il quand la lumière rencontre deux miroirs, l'un après l'autre ?

On applique la 2ᵉ loi **à chaque miroir, avec sa propre normale**. L'image donnée par le premier sert d'objet pour le second.

**Deux miroirs à 90°.** Dans un plan perpendiculaire aux deux miroirs, un rayon qui frappe l'un puis l'autre repart **parallèle** à sa direction d'arrivée et en sens contraire. Une personne S placée entre eux voit **trois images** : S₁ et S₂, symétriques de S par rapport à chaque miroir, et S₃, symétrique de S par rapport à l'arête commune (deux réflexions). S, S₁, S₃ et S₂ forment un rectangle centré sur l'arête.

::: figure Les trois images de S et S lui-même dessinent un rectangle centré sur le coin des deux miroirs
<svg viewBox="0 0 340 300"><title>Deux miroirs à 90 degrés : les trois images de S</title><path d="M170 150 L170 285" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M170 154 L163 149 M170 162 L163 157 M170 170 L163 165 M170 178 L163 173 M170 186 L163 181 M170 194 L163 189 M170 202 L163 197 M170 210 L163 205 M170 218 L163 213 M170 226 L163 221 M170 234 L163 229 M170 242 L163 237 M170 250 L163 245 M170 258 L163 253 M170 266 L163 261 M170 274 L163 269 M170 282 L163 277" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M170 150 L310 150" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M174 150 L169 143 M182 150 L177 143 M190 150 L185 143 M198 150 L193 143 M206 150 L201 143 M214 150 L209 143 M222 150 L217 143 M230 150 L225 143 M238 150 L233 143 M246 150 L241 143 M254 150 L249 143 M262 150 L257 143 M270 150 L265 143 M278 150 L273 143 M286 150 L281 143 M294 150 L289 143 M302 150 L297 143" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M225 215 L115 215" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3 4"/><path d="M115 215 L115 85" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3 4"/><path d="M115 85 L225 85" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3 4"/><path d="M225 85 L225 215" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3 4"/><circle cx="225" cy="215" r="4" fill="#b91c1c"/><circle cx="115" cy="215" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><circle cx="225" cy="85" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><circle cx="115" cy="85" r="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/><circle cx="170" cy="150" r="3" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="239" y="220" text-anchor="middle" font-size="13" fill="#b91c1c">S</text><text x="100" y="220" text-anchor="middle" font-size="13" fill="#b91c1c">S₁</text><text x="240" y="90" text-anchor="middle" font-size="13" fill="#b91c1c">S₂</text><text x="100" y="90" text-anchor="middle" font-size="13" fill="#b91c1c">S₃</text><text x="192" y="281" text-anchor="middle" font-size="12" fill="#0f172a">(M₁)</text><text x="316" y="168" text-anchor="middle" font-size="12" fill="#0f172a">(M₂)</text></g></svg>
:::

**Périscope.** Deux miroirs plans parallèles, inclinés à 45°, renvoient la lumière vers le bas puis vers l'œil. La seconde réflexion annule l'inversion de la première : l'image est **droite** et **non inversée**, les numéros sur un maillot se lisent normalement.

::: figure Dans le périscope, les rayons gardent leur ordre : celui du haut reste en haut
<svg viewBox="0 0 320 260"><title>Périscope à deux miroirs parallèles inclinés à 45 degrés</title><path d="M137.4 77.6 L182.6 32.4" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M140.2 74.8 L131.7 73.4 M145.9 69.1 L137.4 67.7 M151.5 63.5 L143 62.1 M157.2 57.8 L148.7 56.4 M162.8 52.2 L154.3 50.8 M168.5 46.5 L160 45.1 M174.1 40.9 L165.7 39.4 M179.8 35.2 L171.3 33.8" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M137.4 227.6 L182.6 182.4" fill="none" stroke="#0f172a" stroke-width="2.6"/><path d="M140.2 224.8 L141.6 233.3 M145.9 219.1 L147.3 227.6 M151.5 213.5 L152.9 222 M157.2 207.8 L158.6 216.3 M162.8 202.2 L164.2 210.7 M168.5 196.5 L169.9 205 M174.1 190.9 L175.6 199.3 M179.8 185.2 L181.2 193.7" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M290 65 L150 65" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M209 65 L217 61.4 L217 68.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M150 65 L150 215" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M150 151.5 L146.4 143.5 L153.6 143.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M150 215 L40 215" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M85.5 215 L93.5 211.4 L93.5 218.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M290 45 L170 45" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M220 45 L228 41.4 L228 48.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 45 L170 195" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M170 131.5 L166.4 123.5 L173.6 123.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 195 L40 195" fill="none" stroke="#b91c1c" stroke-width="1.9"/><path d="M94.5 195 L102.5 191.4 L102.5 198.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M37 213 L23 205" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M37 197 L23 205" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="32" cy="205" r="2.6" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="206" y="28" text-anchor="middle" font-size="12" fill="#0f172a">(M₁)</text><text x="198" y="240" text-anchor="middle" font-size="12" fill="#0f172a">(M₂)</text></g></svg>
:::

::: exemple Un rayon dans un coin droit
Un rayon frappe le premier miroir avec i₁ = 30° (valeurs d'illustration).
1. r₁ = 30° : le rayon réfléchi fait 90° − 30° = 60° avec le premier miroir.
2. Les miroirs sont à 90° : dans le triangle formé, le rayon fait 180° − 90° − 60° = 30° avec le second, donc i₂ = 60°.
3. Déviation totale : (180° − 2 × 30°) + (180° − 2 × 60°) = 120° + 60° = 180°. Le rayon repart en sens contraire.
:::

::: piege
**Erreur : reporter l'angle du premier miroir sur le second.** « i était de 30°, donc il est encore de 30° sur le second. » Non : chaque miroir a sa propre normale ; il faut recalculer l'angle avec la géométrie du triangle.
:::

::: verifie À toi : deux miroirs perpendiculaires
Un rayon frappe le premier miroir avec i₁ = 50° (valeurs d'illustration). Que vaut i₂ sur le second ?

---

i₂ = 40° : sur deux miroirs perpendiculaires, i₁ + i₂ = 90°.
:::

::: retenir
À chaque miroir sa normale. Coin droit : retour en sens contraire, trois images. Périscope : image droite.
:::
