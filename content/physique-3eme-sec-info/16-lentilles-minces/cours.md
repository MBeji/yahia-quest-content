# 🔎 Lentilles minces — comment se forme une image

> 💡 «Une caméra, un lecteur de disque, une paire de lunettes : chacun dirige la lumière avec une lentille.»

Comment se forme l'image d'un objet à travers une lentille, et comment prévoir sa place et sa taille ? Huit notions y répondent : objet et image, les deux familles de lentilles, les foyers, la vergence, la construction, la relation de conjugaison, les lentilles accolées et le lecteur optique. Prérequis : la propagation rectiligne de la lumière et la réfraction.

**Notation de tout le chapitre.** L'axe de la lentille est orienté **dans le sens de propagation de la lumière** (de gauche à droite sur les figures), avec l'origine en O. Les hauteurs sont comptées positivement vers le haut. Les écritures OA, OA', OF', OF, AB, A'B' désignent des **mesures algébriques** : elles ont un signe (le manuel les surligne d'une barre). Une **distance**, toujours positive, s'écrit avec des barres verticales, comme |OA|, ou avec la lettre f pour la distance focale.

## 👁️ Objet et image à travers un système optique

Une webcam forme sur son capteur une petite image de ton visage, alors que ton reflet dans une vitrine semble se trouver derrière le verre.
Que faut-il regarder pour dire si une image est « vraiment là » ?

::: definition
**Système optique, objet, image** — Un **système optique** est une association d'éléments transparents ou réfléchissants (lentilles, prismes, miroirs). Un point **objet** A est le point de concours des rayons **incidents** (ou de leurs prolongements). Un point **image** A' est le point de concours des rayons **émergents** (ou de leurs prolongements).
:::

::: figure De haut en bas : objet réel et image réelle ; objet virtuel et image réelle ; objet réel et image virtuelle. Les prolongements sont en pointillés
<svg viewBox="0 0 340 240"><title>Trois situations d'un système optique S : objet réel, objet virtuel, image virtuelle</title><line x1="10" y1="40" x2="330" y2="40" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><rect x="150" y="14" width="40" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="50" y1="40" x2="150" y2="24" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="108.95,30.57 101.62,35.39 100.48,28.28" fill="#1d4ed8"/><line x1="190" y1="24" x2="290" y2="40" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="248.95,33.43 240.48,35.72 241.62,28.61" fill="#1d4ed8"/><line x1="150" y1="24" x2="190" y2="24" stroke="#1d4ed8" stroke-width="1.4"/><line x1="50" y1="40" x2="150" y2="56" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="108.95,49.43 100.48,51.72 101.62,44.61" fill="#1d4ed8"/><line x1="190" y1="56" x2="290" y2="40" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="248.95,46.57 241.62,51.39 240.48,44.28" fill="#1d4ed8"/><line x1="150" y1="56" x2="190" y2="56" stroke="#1d4ed8" stroke-width="1.4"/><circle cx="50" cy="40" r="2.8" fill="#0f172a"/><circle cx="290" cy="40" r="2.8" fill="#0f172a"/><text x="46" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="294" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><line x1="10" y1="115" x2="330" y2="115" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><rect x="150" y="89" width="40" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="20" y1="73.6" x2="150" y2="97" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="95.44,87.18 86.93,89.3 88.2,82.22" fill="#1d4ed8"/><line x1="190" y1="104.2" x2="150" y2="97" stroke="#1d4ed8" stroke-width="1.4"/><line x1="190" y1="104.2" x2="225" y2="115" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="213.07,111.32 204.37,112.4 206.49,105.52" fill="#1d4ed8"/><line x1="225" y1="115" x2="248" y2="122.1" stroke="#1d4ed8" stroke-width="1.8"/><line x1="150" y1="97" x2="250" y2="115" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="20" y1="156.4" x2="150" y2="133" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="95.44,142.82 88.2,147.78 86.93,140.7" fill="#1d4ed8"/><line x1="190" y1="125.8" x2="150" y2="133" stroke="#1d4ed8" stroke-width="1.4"/><line x1="190" y1="125.8" x2="225" y2="115" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="213.07,118.68 206.49,124.48 204.37,117.6" fill="#1d4ed8"/><line x1="225" y1="115" x2="248" y2="107.9" stroke="#1d4ed8" stroke-width="1.8"/><line x1="150" y1="133" x2="250" y2="115" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="250" cy="115" r="3" fill="#0f172a"/><circle cx="225" cy="115" r="3" fill="#0f172a"/><text x="256" y="107" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="220" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><line x1="10" y1="195" x2="330" y2="195" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><rect x="150" y="169" width="40" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="60" y1="195" x2="150" y2="181" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="113.45,186.69 106.1,191.47 104.99,184.36" fill="#1d4ed8"/><line x1="150" y1="181" x2="190" y2="176.8" stroke="#1d4ed8" stroke-width="1.4"/><line x1="190" y1="176.8" x2="300" y2="155.73" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="254.43,164.46 247.25,169.5 245.89,162.43" fill="#1d4ed8"/><line x1="190" y1="176.8" x2="95" y2="195" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="60" y1="195" x2="150" y2="209" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="113.45,203.31 104.99,205.64 106.1,198.53" fill="#1d4ed8"/><line x1="150" y1="209" x2="190" y2="213.2" stroke="#1d4ed8" stroke-width="1.4"/><line x1="190" y1="213.2" x2="300" y2="234.27" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="254.43,225.54 245.89,227.57 247.25,220.5" fill="#1d4ed8"/><line x1="190" y1="213.2" x2="95" y2="195" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="60" cy="195" r="2.8" fill="#0f172a"/><circle cx="95" cy="195" r="2.8" fill="#0f172a"/><text x="56" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="95" y="187" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text></svg>
:::

Les rayons eux-mêmes se coupent : le point est **réel**. Seuls leurs prolongements se coupent : le point est **virtuel**. Pour un objet, on regarde les rayons qui arrivent ; pour une image, ceux qui sortent.

::: exemple Lire les trois situations de la figure

1. En haut, les rayons partent de A et se recoupent en A' : ce sont des rayons réels, donc A est un objet réel et A' une image réelle.
2. Au milieu, les rayons arrivent en se dirigeant vers A, mais S les dévie avant : seuls leurs prolongements passent par A, donc A est un objet virtuel.
3. En bas, les rayons sortent en s'écartant : seuls leurs prolongements vers l'arrière passent par A', donc A' est une image virtuelle.

:::

::: piege
**Erreur : croire qu'on peut projeter toute image que l'œil voit.** L'œil voit aussi les images virtuelles, mais aucun rayon n'arrive réellement à l'endroit où elles semblent être : un écran placé là ne montre rien. Seule une image réelle se recueille sur un écran.
:::

::: verifie
Des rayons sortent d'un système et se croisent en un point A', où l'on place un papier calque. Que voit-on, et comment qualifier A' ?

---

On voit un point lumineux sur le calque : les rayons s'y croisent réellement, donc A' est une image réelle.
:::

::: retenir
Réel : les rayons eux-mêmes se coupent. Virtuel : seuls leurs prolongements se coupent. Seule l'image réelle se recueille sur un écran.
:::

## 🔍 Les deux familles de lentilles minces

Dans une boîte de lentilles, certaines sont bombées au milieu, d'autres creusées.
Comment les classer d'un coup d'œil, et que fait chaque famille à la lumière ?

::: definition
**Lentille mince** — Milieu transparent (verre ou plastique) limité par deux surfaces sphériques, ou par une surface sphérique et un plan, dont l'épaisseur est très petite devant les rayons de courbure.
:::

::: figure En haut, trois profils à bords minces (biconvexe, plan convexe, ménisque convergent) et le symbole de la lentille convergente ; en bas, trois profils à bords épais (biconcave, plan concave, ménisque divergent) et le symbole de la lentille divergente
<svg viewBox="0 0 340 226"><title>Profils des lentilles à bords minces et à bords épais, avec leurs symboles</title><path d="M40,14 Q62,50 40,86 Q18,50 40,14 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M94,14 Q126,50 94,86 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M152,14 Q192,50 152,86 Q170,50 152,14 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><line x1="280" y1="20" x2="280" y2="80" stroke="#0f172a" stroke-width="2.4"/><polygon points="280,16 274.5,26 285.5,26" fill="#0f172a"/><polygon points="280,84 274.5,74 285.5,74" fill="#0f172a"/><text x="100" y="103" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bords minces</text><text x="280" y="103" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">symbole</text><line x1="10" y1="113" x2="330" y2="113" stroke="#94a3b8" stroke-width="1"/><path d="M28,129 L52,129 Q36,165 52,201 L28,201 Q44,165 28,129 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M92,129 L112,129 Q92,165 112,201 L92,201 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M148,129 L162,129 Q178,165 162,201 L148,201 Q180,165 148,129 Z" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><line x1="280" y1="135" x2="280" y2="195" stroke="#0f172a" stroke-width="2.4"/><line x1="280" y1="135" x2="273" y2="127" stroke="#0f172a" stroke-width="2.4"/><line x1="280" y1="135" x2="287" y2="127" stroke="#0f172a" stroke-width="2.4"/><line x1="280" y1="195" x2="273" y2="203" stroke="#0f172a" stroke-width="2.4"/><line x1="280" y1="195" x2="287" y2="203" stroke="#0f172a" stroke-width="2.4"/><text x="100" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bords épais</text><text x="280" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">symbole</text></svg>
:::

::: propriete
**Classement** — Une lentille à **bords minces** (plus épaisse au centre qu'au bord) est **convergente** : elle resserre un faisceau. Une lentille à **bords épais** (plus mince au centre) est **divergente** : elle l'écarte.
:::

::: exemple Identifier une lentille avec le doigt

Une lentille a une face plane ; en passant le doigt sur l'autre face, on sent un creux.

1. Une face creusée en regard d'une face plane : le centre est moins épais que le bord.
2. C'est donc une lentille à bords épais, de forme plan concave.
3. Elle est divergente, et on la schématise par un segment terminé par deux « Y ».

:::

::: piege
**Erreur : appeler divergente la lentille au centre le plus épais.** On imagine qu'un gros centre « repousse » la lumière. C'est l'inverse : épaisse au centre signifie bords minces, donc convergente.
:::

::: verifie
Un ménisque est plus épais en son centre qu'à son bord. À quelle famille appartient-il ?

---

C'est une lentille à bords minces : un ménisque convergent, malgré sa face creuse.
:::

::: retenir
Bords minces : convergente (pointes vers l'extérieur). Bords épais : divergente (pointes en Y).
:::

## 🎯 Centre optique, axes, foyers et plans focaux

Un faisceau laser parallèle qui frappe une lentille en ressort dévié, sauf un rayon : celui qui passe par son milieu.
Vers quels points de l'espace les autres rayons sont-ils envoyés ?

::: definition
**Centre optique et axes** — L'**axe optique principal** est l'axe de symétrie de la lentille. Le **centre optique** O est le point où il traverse la lentille. Toute autre droite passant par O est un **axe optique secondaire**. Un rayon passant par O n'est pas dévié.
:::

::: definition
**Foyers principaux** — Un rayon incident parallèle à l'axe principal émerge en passant par le **foyer image F'** (convergente), ou comme s'il provenait de F' (divergente). Un rayon incident qui passe par le **foyer objet F** (convergente), ou dont le prolongement passe par F (divergente), émerge parallèlement à l'axe principal. F et F' sont symétriques par rapport à O.
:::

Avec la lumière venant de la gauche, F' est à droite et F à gauche pour une lentille convergente. Pour une lentille divergente, l'ordre est inverse : F', O, F.

::: definition
**Plans focaux et foyers secondaires** — Le **plan focal image** passe par F', le **plan focal objet** par F, perpendiculairement à l'axe principal. Un faisceau parallèle à un axe secondaire converge (ou semble diverger) en un **foyer secondaire image** F'₁ du plan focal image. Des rayons issus d'un **foyer secondaire objet** F₁ du plan focal objet d'une lentille convergente émergent parallèles à l'axe secondaire (F₁O).
:::

::: figure Un faisceau parallèle incliné converge en F'₁, dans le plan focal image (P'). Le rayon par O (en vert) porte l'axe secondaire et n'est pas dévié
<svg viewBox="0 0 340 185"><title>Lentille convergente : faisceau parallèle incliné convergeant en un foyer secondaire du plan focal image</title><line x1="8" y1="95" x2="332" y2="95" stroke="#94a3b8" stroke-width="1.3"/><line x1="160" y1="20" x2="160" y2="170" stroke="#0f172a" stroke-width="2.4"/><polygon points="160,16 154.5,26 165.5,26" fill="#0f172a"/><polygon points="160,174 154.5,164 165.5,164" fill="#0f172a"/><line x1="270" y1="20" x2="270" y2="170" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="286" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P')</text><line x1="20" y1="15" x2="160" y2="43" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="93.92,29.78 85.37,31.75 86.78,24.69" fill="#1d4ed8"/><line x1="160" y1="43" x2="296" y2="134.49" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="224.52,86.4 215.87,84.93 219.89,78.95" fill="#1d4ed8"/><line x1="20" y1="67" x2="160" y2="95" stroke="#0f6e56" stroke-width="1.8"/><polygon points="93.92,81.78 85.37,83.75 86.78,76.69" fill="#0f6e56"/><line x1="160" y1="95" x2="296" y2="122.2" stroke="#0f6e56" stroke-width="1.8"/><polygon points="225.12,108.02 216.57,109.99 217.98,102.93" fill="#0f6e56"/><line x1="20" y1="107" x2="160" y2="135" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="93.92,121.78 85.37,123.75 86.78,116.69" fill="#1d4ed8"/><line x1="160" y1="135" x2="296" y2="112.75" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="225.15,124.34 217.83,129.18 216.67,122.08" fill="#1d4ed8"/><circle cx="270" cy="95" r="2.8" fill="#0f172a"/><text x="262" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="50" cy="95" r="2.8" fill="#0f172a"/><text x="42" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="270" cy="117" r="3.4" fill="#0f172a"/><text x="284" y="131" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₁</text><text x="150" y="89" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: figure Lentille divergente : le faisceau parallèle à l'axe s'écarte, et ce sont les prolongements (en pointillés) qui passent par F', du côté de la lumière incidente
<svg viewBox="0 0 340 180"><title>Lentille divergente : faisceau parallèle à l'axe et foyer image virtuel F'</title><line x1="8" y1="90" x2="332" y2="90" stroke="#94a3b8" stroke-width="1.3"/><line x1="165" y1="20" x2="165" y2="160" stroke="#0f172a" stroke-width="2.4"/><line x1="165" y1="20" x2="158" y2="12" stroke="#0f172a" stroke-width="2.4"/><line x1="165" y1="20" x2="172" y2="12" stroke="#0f172a" stroke-width="2.4"/><line x1="165" y1="160" x2="158" y2="168" stroke="#0f172a" stroke-width="2.4"/><line x1="165" y1="160" x2="172" y2="168" stroke="#0f172a" stroke-width="2.4"/><line x1="15" y1="42" x2="165" y2="42" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="101.5,42 93.5,45.6 93.5,38.4" fill="#1d4ed8"/><line x1="165" y1="42" x2="237" y2="-1.2" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="208.03,16.18 203.02,23.38 199.32,17.21" fill="#1d4ed8"/><line x1="165" y1="42" x2="85" y2="90" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="15" y1="138" x2="165" y2="138" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="101.5,138 93.5,141.6 93.5,134.4" fill="#1d4ed8"/><line x1="165" y1="138" x2="237" y2="181.2" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="208.03,163.82 199.32,162.79 203.02,156.62" fill="#1d4ed8"/><line x1="165" y1="138" x2="85" y2="90" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="85" cy="90" r="2.8" fill="#0f172a"/><text x="85" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="245" cy="90" r="2.8" fill="#0f172a"/><text x="245" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="175" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur ces figures, le point de concours est donné par les rayons eux-mêmes (convergente) ou par leurs prolongements (divergente).

::: exemple Trouver un foyer secondaire image

Un faisceau parallèle, incliné sur l'axe, arrive sur une lentille convergente.

1. Tracer le rayon du faisceau qui passe par O : il n'est pas dévié, c'est l'axe secondaire.
2. Tracer le plan focal image, perpendiculaire à l'axe principal en F'.
3. Leur intersection est F'₁ : tous les rayons du faisceau y passent après la lentille.

:::

::: piege
**Erreur : envoyer en F' un faisceau incliné.** F' ne reçoit que les rayons parallèles à l'axe **principal**. Un faisceau incliné converge ailleurs dans le plan focal image.
:::

::: verifie
Une source ponctuelle est placée dans le plan focal objet d'une lentille convergente, hors de l'axe. Comment sortent les rayons ?

---

Elle est en un foyer secondaire objet F₁ : les rayons émergent parallèles entre eux, dans la direction de l'axe secondaire (F₁O).
:::

::: retenir
Par O : pas de déviation. Parallèle à l'axe : sort par F'. Par F : sort parallèle. Faisceau incliné : foyer secondaire du plan focal image.
:::

## 📐 Distance focale et vergence

La notice d'un lot de lentilles indique « focales : 50, 100, 200 mm ».
Comment chiffrer la force d'une lentille, en distinguant les convergentes des divergentes ?

::: definition
**Distance focale et vergence** — La **distance focale** f = |OF| = |OF'| est positive. La **vergence** C est l'inverse de la mesure algébrique OF' :

$$ C = 1 / OF' $$

OF' s'exprime en mètres et C en **dioptries** (δ), avec 1 δ = 1 m⁻¹.
:::

::: propriete
**Signes** — Convergente : OF' = + f et C > 0. Divergente : OF' = − f et C < 0. Dans les deux cas, OF = − OF'. Plus f est petite, plus |C| est grande : la lentille dévie davantage la lumière.
:::

::: exemple Deux lentilles d'usage courant

1. Objectif de webcam, convergent, f = 4,0 mm = 0,0040 m : C = 1 / 0,0040 = + 250 δ.
2. Verre de lunettes divergent, f = 40 cm = 0,40 m : OF' = − 0,40 m.
3. Sa vergence vaut C = 1 / (− 0,40) = − 2,5 δ.

:::

::: piege
**Erreur : calculer 1 / f avec f en centimètres ou en millimètres.** Pour f = 40 cm, « 1 / 40 = 0,025 δ » est faux d'un facteur 100 : on convertit d'abord en mètres.
:::

::: verifie
Une lentille a pour vergence C = + 20 δ. Donne sa nature et OF'.

---

C > 0 : elle est convergente. OF' = 1 / C = 1 / 20 = + 0,050 m, soit + 5,0 cm.
:::

::: retenir
C = 1 / OF', OF' en mètres, C en dioptries. Positive : convergente. Négative : divergente.
:::

## ✏️ Construire l'image d'un objet

Une lettre éclairée, placée devant une lentille, apparaît renversée sur un écran.
Comment prévoir, à la règle, la place et la taille de cette image ?

::: propriete
**Conditions de Gauss** — Pour une image nette, les rayons doivent traverser la lentille près de O et être peu inclinés sur l'axe principal. En pratique : un objet plan de petite taille, perpendiculaire à l'axe et centré sur lui, et un **diaphragme** (ouverture étroite) contre la lentille. Sinon l'image est déformée, floue ou irisée.
:::

::: methode
**Construire A'B'** (A sur l'axe, AB perpendiculaire) — 1. Depuis B, tracer au moins deux rayons parmi : celui qui passe par O (non dévié), le parallèle à l'axe (sort par F'), celui qui passe par F (sort parallèle). 2. B' est le point de concours des rayons émergents ou de leurs prolongements. 3. Abaisser de B' la perpendiculaire à l'axe : on obtient A'.
:::

::: figure Objet avant F : les rayons émergents (parallèle à l'axe en bleu, par O en vert, par F en brun) se coupent réellement en B'
<svg viewBox="0 0 340 190"><title>Construction de l'image réelle par une lentille convergente (OF' = +4 cm, OA = −10 cm)</title><line x1="8" y1="85" x2="332" y2="85" stroke="#94a3b8" stroke-width="1.3"/><line x1="190" y1="15" x2="190" y2="155" stroke="#0f172a" stroke-width="2.4"/><polygon points="190,11 184.5,21 195.5,21" fill="#0f172a"/><polygon points="190,159 184.5,149 195.5,149" fill="#0f172a"/><line x1="20" y1="45" x2="190" y2="45" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="109,45 101,48.6 101,41.4" fill="#1d4ed8"/><line x1="190" y1="45" x2="331.1" y2="128" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="278.11,96.83 269.39,95.87 273.04,89.67" fill="#1d4ed8"/><line x1="20" y1="45" x2="190" y2="85" stroke="#0f6e56" stroke-width="1.8"/><polygon points="108.89,65.92 100.28,67.59 101.93,60.58" fill="#0f6e56"/><line x1="190" y1="85" x2="331.1" y2="118.2" stroke="#0f6e56" stroke-width="1.8"/><polygon points="278.55,105.84 269.94,107.51 271.59,100.5" fill="#0f6e56"/><line x1="20" y1="45" x2="190" y2="111.67" stroke="#b45309" stroke-width="1.8"/><polygon points="108.72,79.79 99.96,80.22 102.59,73.52" fill="#b45309"/><line x1="190" y1="111.67" x2="331.1" y2="111.67" stroke="#b45309" stroke-width="1.8"/><polygon points="299.83,111.67 291.83,115.27 291.83,108.07" fill="#b45309"/><line x1="20" y1="85" x2="20" y2="49" stroke="#0f172a" stroke-width="2.6"/><polygon points="20,45 24.05,54 15.95,54" fill="#0f172a"/><line x1="303.33" y1="85" x2="303.33" y2="107.67" stroke="#0f172a" stroke-width="2.6"/><polygon points="303.33,111.67 299.28,102.67 307.38,102.67" fill="#0f172a"/><circle cx="258" cy="85" r="2.8" fill="#0f172a"/><text x="258" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="122" cy="85" r="2.8" fill="#0f172a"/><text x="122" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="199" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="202" y="13" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="20" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="11" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="303.33" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="303.33" y="127.67" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: figure Objet entre F et O : les rayons émergents divergent, leurs prolongements en pointillés se coupent en B'
<svg viewBox="0 0 340 210"><title>Construction de l'image virtuelle par une lentille convergente (OF' = +6 cm, OA = −4 cm)</title><line x1="8" y1="140" x2="332" y2="140" stroke="#94a3b8" stroke-width="1.3"/><line x1="190" y1="78" x2="190" y2="202" stroke="#0f172a" stroke-width="2.4"/><polygon points="190,74 184.5,84 195.5,84" fill="#0f172a"/><polygon points="190,206 184.5,196 195.5,196" fill="#0f172a"/><line x1="134" y1="105.5" x2="190" y2="105.5" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="166,105.5 158,109.1 158,101.9" fill="#1d4ed8"/><line x1="190" y1="105.5" x2="323" y2="160.12" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="273.5,139.79 264.73,140.09 267.47,133.43" fill="#1d4ed8"/><line x1="190" y1="105.5" x2="22" y2="36.5" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="134" y1="105.5" x2="190" y2="140" stroke="#0f6e56" stroke-width="1.8"/><polygon points="165.41,124.85 156.71,123.72 160.48,117.59" fill="#0f6e56"/><line x1="190" y1="140" x2="323" y2="221.94" stroke="#0f6e56" stroke-width="1.8"/><polygon points="273.21,191.26 264.51,190.13 268.28,184" fill="#0f6e56"/><line x1="190" y1="140" x2="22" y2="36.5" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="134" y1="140" x2="134" y2="109.5" stroke="#0f172a" stroke-width="2.6"/><polygon points="134,105.5 138.05,114.5 129.95,114.5" fill="#0f172a"/><line x1="22" y1="140" x2="22" y2="40.5" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="5 4"/><polygon points="22,36.5 26.05,45.5 17.95,45.5" fill="#0f172a"/><circle cx="274" cy="140" r="2.8" fill="#0f172a"/><text x="274" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="106" cy="140" r="2.8" fill="#0f172a"/><text x="106" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="199" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="202" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="134" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="125" y="109.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="22" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="12" y="40.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: figure Lentille divergente : l'image A'B' est virtuelle, droite et plus petite, entre F' et O
<svg viewBox="0 0 340 180"><title>Construction de l'image par une lentille divergente (OF' = −6 cm, OA = −12 cm)</title><line x1="8" y1="100" x2="332" y2="100" stroke="#94a3b8" stroke-width="1.3"/><line x1="210" y1="30" x2="210" y2="170" stroke="#0f172a" stroke-width="2.4"/><line x1="210" y1="30" x2="203" y2="22" stroke="#0f172a" stroke-width="2.4"/><line x1="210" y1="30" x2="217" y2="22" stroke="#0f172a" stroke-width="2.4"/><line x1="210" y1="170" x2="203" y2="178" stroke="#0f172a" stroke-width="2.4"/><line x1="210" y1="170" x2="217" y2="178" stroke="#0f172a" stroke-width="2.4"/><line x1="30" y1="40" x2="210" y2="40" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="124,40 116,43.6 116,36.4" fill="#1d4ed8"/><line x1="210" y1="40" x2="265.5" y2="3" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="246.63,15.58 241.97,23.01 237.97,17.02" fill="#1d4ed8"/><line x1="210" y1="40" x2="120" y2="100" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="30" y1="40" x2="210" y2="100" stroke="#0f6e56" stroke-width="1.8"/><polygon points="123.79,71.26 115.07,72.15 117.34,65.32" fill="#0f6e56"/><line x1="210" y1="100" x2="307.5" y2="132.5" stroke="#0f6e56" stroke-width="1.8"/><polygon points="272.29,120.76 263.57,121.65 265.84,114.82" fill="#0f6e56"/><line x1="210" y1="100" x2="150" y2="80" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="30" y1="100" x2="30" y2="44" stroke="#0f172a" stroke-width="2.6"/><polygon points="30,40 34.05,49 25.95,49" fill="#0f172a"/><line x1="150" y1="100" x2="150" y2="84" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="5 4"/><polygon points="150,80 154.05,89 145.95,89" fill="#0f172a"/><circle cx="120" cy="100" r="2.8" fill="#0f172a"/><text x="120" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="300" cy="100" r="2.8" fill="#0f172a"/><text x="300" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="219" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="222" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="30" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="21" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="150" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="140" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

Les lettres A, B, A', B' gardent le même rôle sur les trois figures ; les pointillés signalent ce qui est virtuel.

::: exemple Lire les trois constructions

1. Objet plus loin que F (OF' = + 4 cm, OA = − 10 cm) : B' est sous l'axe et après la lentille. L'image est réelle, renversée, et ici réduite.
2. Objet entre F et O (OF' = + 6 cm, OA = − 4 cm) : B' est au croisement des prolongements. L'image est virtuelle, droite et agrandie.
3. Lentille divergente (OF' = − 6 cm, OA = − 12 cm) : l'image est virtuelle, droite et réduite, entre F' et O.

:::

::: propriete
**Objet réel** — Lentille convergente : à l'infini, image dans le plan focal image ; plus loin que F, image réelle et renversée ; en F, image rejetée à l'infini ; entre F et O, image virtuelle, droite, agrandie. Lentille divergente : image toujours virtuelle, droite, réduite.
:::

Un **objet virtuel** se construit avec les mêmes rayons : on les fait arriver en les dirigeant vers B, situé après la lentille.

::: figure Objet virtuel AB (en pointillés) : les rayons qui visaient B sont déviés et se coupent en B'. L'image est réelle, droite et plus petite
<svg viewBox="0 0 340 185"><title>Lentille convergente recevant des rayons qui convergeraient derrière elle : objet virtuel et image réelle</title><line x1="8" y1="100" x2="332" y2="100" stroke="#94a3b8" stroke-width="1.3"/><line x1="150" y1="28" x2="150" y2="150" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,24 144.5,34 155.5,34" fill="#0f172a"/><polygon points="150,154 144.5,144 155.5,144" fill="#0f172a"/><line x1="52.5" y1="40" x2="150" y2="40" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="105.25,40 97.25,43.6 97.25,36.4" fill="#1d4ed8"/><line x1="150" y1="40" x2="285" y2="107.5" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="248.08,89.04 239.31,88.68 242.53,82.24" fill="#1d4ed8"/><line x1="150" y1="40" x2="210" y2="40" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="52.5" y1="197.5" x2="150" y2="100" stroke="#0f6e56" stroke-width="1.8"/><polygon points="104.08,145.92 100.97,154.12 95.88,149.03" fill="#0f6e56"/><line x1="150" y1="100" x2="285" y2="-35" stroke="#0f6e56" stroke-width="1.8"/><polygon points="247.33,2.67 244.22,10.87 239.13,5.78" fill="#0f6e56"/><line x1="150" y1="100" x2="210" y2="40" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="210" y1="100" x2="210" y2="44" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="5 4"/><polygon points="210,40 214.05,49 205.95,49" fill="#0f172a"/><line x1="190" y1="100" x2="190" y2="64" stroke="#0f172a" stroke-width="2.6"/><polygon points="190,60 194.05,69 185.95,69" fill="#0f172a"/><circle cx="270" cy="100" r="2.8" fill="#0f172a"/><text x="270" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="30" cy="100" r="2.8" fill="#0f172a"/><text x="30" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="141" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="210" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="219" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="190" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="182" y="56" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B'</text></svg>
:::

::: piege
**Erreur : croire que les rayons de construction sont les seuls à former l'image.** Ce sont des outils de tracé. Tous les rayons issus de B qui traversent la lentille passent ensuite par B'. Si un cache masque une moitié de la lentille, l'image reste entière, seulement moins lumineuse.
:::

::: verifie
Un objet réel est placé exactement en F d'une lentille convergente. Où est l'image ?

---

Les rayons issus de B sortent parallèles entre eux : ils ne se coupent pas à distance finie, l'image est rejetée à l'infini.
:::

::: retenir
Deux rayons suffisent pour B'. Trois questions séparées : réelle ou virtuelle ? droite ou renversée ? agrandie ou réduite ?
:::

## 🧮 Grandissement et relation de conjugaison

La construction donne l'image à la précision de la règle.
Comment calculer exactement OA' et la taille de l'image ?

::: figure Axe orienté dans le sens de la lumière, origine O : une mesure comptée de O vers la gauche est négative, vers la droite positive
<svg viewBox="0 0 340 164"><title>Mesures algébriques sur l'axe orienté : OA négatif, OA' et OF' positifs</title><line x1="10" y1="60" x2="322" y2="60" stroke="#0f172a" stroke-width="1.4"/><polygon points="330,60 321,64.05 321,55.95" fill="#0f172a"/><line x1="170" y1="22" x2="170" y2="98" stroke="#0f172a" stroke-width="2.4"/><polygon points="170,18 164.5,28 175.5,28" fill="#0f172a"/><polygon points="170,102 164.5,92 175.5,92" fill="#0f172a"/><text x="180" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="318" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="50" cy="60" r="2.8" fill="#0f172a"/><text x="50" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="290" cy="60" r="2.8" fill="#0f172a"/><text x="290" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><circle cx="230" cy="60" r="2.8" fill="#0f172a"/><text x="230" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'</text><circle cx="110" cy="60" r="2.8" fill="#0f172a"/><text x="110" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="170" y1="108" x2="50" y2="108" stroke="#b45309" stroke-width="2"/><polygon points="50,108 58,104.4 58,111.6" fill="#b45309"/><line x1="170" y1="104" x2="170" y2="112" stroke="#b45309" stroke-width="2"/><text x="110" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OA &lt; 0</text><line x1="170" y1="108" x2="290" y2="108" stroke="#0f6e56" stroke-width="2"/><polygon points="290,108 282,111.6 282,104.4" fill="#0f6e56"/><line x1="170" y1="104" x2="170" y2="112" stroke="#0f6e56" stroke-width="2"/><text x="230" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OA' &gt; 0</text><line x1="170" y1="140" x2="230" y2="140" stroke="#1d4ed8" stroke-width="2"/><polygon points="230,140 222,143.6 222,136.4" fill="#1d4ed8"/><line x1="170" y1="136" x2="170" y2="144" stroke="#1d4ed8" stroke-width="2"/><text x="200" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OF' &gt; 0</text></svg>
:::

::: definition
**Grandissement** — γ = A'B' / AB, sans unité. Les triangles OAB et OA'B' semblables donnent aussi γ = OA' / OA. γ > 0 : image droite ; γ < 0 : renversée ; |γ| > 1 : agrandie ; |γ| < 1 : réduite.
:::

::: propriete
**Relation de conjugaison** — Pour une lentille mince, convergente ou divergente :

$$ − 1 / OA + 1 / OA' = 1 / OF' $$

OA < 0 pour un objet réel, OA > 0 pour un objet virtuel. OA' > 0 pour une image réelle, OA' < 0 pour une image virtuelle. La distance entre l'objet et son image vaut |OA' − OA|.
:::

::: exemple Un objet sur un banc d'optique

OF' = + 25 cm, AB = 3,0 cm, objet réel à 100 cm de la lentille.

1. Objet réel : OA = − 100 cm.
2. 1 / OA' = 1 / OF' + 1 / OA = 1 / 25 − 1 / 100 = 3 / 100, donc OA' ≈ + 33,3 cm : image réelle.
3. γ = OA' / OA = 33,3 / (− 100) ≈ − 0,33 : renversée et réduite.
4. A'B' = γ × AB ≈ − 1,0 cm.

:::

**Vérifier par l'expérience.** Au banc d'optique, avec une lentille de f = 10 cm, on relèverait, dans un cas idéal, ces valeurs de OA et OA' pour trois images nettes :

| OA (m) | OA' (m) | − 1 / OA + 1 / OA' (m⁻¹) |
| --- | --- | --- |
| − 0,15 | 0,30 | 10 |
| − 0,20 | 0,20 | 10 |
| − 0,30 | 0,15 | 10 |

La somme reste égale à 1 / f = 10 m⁻¹ (aux erreurs de mesure près, sur un vrai banc).

::: piege
**Erreur : entrer OA positif pour un objet réel.** La distance est positive, mais la mesure algébrique est négative : dans l'exemple, + 100 cm donnerait OA' = 20 cm, une position fausse.
:::

::: verifie
Une image a un grandissement γ = − 1. Que peut-on en dire ?

---

Elle est renversée et de même taille que l'objet. Comme OA' = − OA, l'objet et l'image sont à la même distance de la lentille, de part et d'autre.
:::

::: retenir
− 1 / OA + 1 / OA' = 1 / OF' et γ = OA' / OA = A'B' / AB. Toutes les longueurs dans la même unité, chacune avec son signe.
:::

## 🔗 Les lentilles minces accolées

Un objectif réunit souvent plusieurs lentilles collées l'une contre l'autre.
Par quelle lentille unique peut-on les remplacer ?

::: propriete
**Vergence** — Des lentilles minces accolées, de même axe, équivalent à une seule lentille de vergence égale à la somme algébrique :

$$ C = C₁ + C₂ $$

:::

::: figure Deux lentilles accolées (ici L₁ convergente et L₂ divergente, avec C₁ + C₂ positive) se remplacent par une seule lentille L
<svg viewBox="0 0 340 130"><title>Deux lentilles accolées équivalentes à une seule lentille</title><line x1="10" y1="60" x2="330" y2="60" stroke="#94a3b8" stroke-width="1.3"/><line x1="80" y1="18" x2="80" y2="102" stroke="#0f172a" stroke-width="2.4"/><polygon points="80,14 74.5,24 85.5,24" fill="#0f172a"/><polygon points="80,106 74.5,96 85.5,96" fill="#0f172a"/><line x1="96" y1="18" x2="96" y2="102" stroke="#0f172a" stroke-width="2.4"/><line x1="96" y1="18" x2="89" y2="10" stroke="#0f172a" stroke-width="2.4"/><line x1="96" y1="18" x2="103" y2="10" stroke="#0f172a" stroke-width="2.4"/><line x1="96" y1="102" x2="89" y2="110" stroke="#0f172a" stroke-width="2.4"/><line x1="96" y1="102" x2="103" y2="110" stroke="#0f172a" stroke-width="2.4"/><text x="62" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₁</text><text x="114" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><text x="170" y="65" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">≡</text><line x1="260" y1="18" x2="260" y2="102" stroke="#0f172a" stroke-width="2.4"/><polygon points="260,14 254.5,24 265.5,24" fill="#0f172a"/><polygon points="260,106 254.5,96 265.5,96" fill="#0f172a"/><text x="276" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="88" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C₁ et C₂</text><text x="260" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C = C₁ + C₂</text></svg>
:::

L'ensemble obéit ensuite à la même relation de conjugaison qu'une lentille simple.

::: exemple Associer une convergente et une divergente

1. L₁ de vergence + 8,0 δ et L₂ de vergence − 3,0 δ : C = 8,0 − 3,0 = + 5,0 δ.
2. C > 0 : l'ensemble est convergent.
3. OF' = 1 / 5,0 = 0,20 m, soit + 20 cm.

:::

::: methode
**Trouver la vergence d'une lentille divergente L₁** — 1. Lui accoler une convergente L₂ telle que C₂ > |C₁|, pour obtenir un ensemble convergent. 2. Mesurer la vergence C de l'ensemble comme pour une lentille convergente. 3. Calculer C₁ = C − C₂. Par exemple, avec C₂ = + 6,0 δ et un ensemble de focale 50 cm (C = + 2,0 δ) : C₁ = − 4,0 δ.
:::

::: piege
**Erreur : additionner les distances focales.** Ce sont les vergences qui s'ajoutent, avec leur signe. Additionner 12,5 cm et − 33 cm n'a aucun rapport avec les 20 cm trouvés ci-dessus.
:::

::: verifie
On accole deux lentilles convergentes identiques, chacune de distance focale 50 cm. Quelle est la vergence de l'ensemble ?

---

Chacune vaut 1 / 0,50 = + 2,0 δ, donc C = 2,0 + 2,0 = + 4,0 δ : la focale de l'ensemble, 25 cm, est la moitié de celle d'une seule.
:::

::: retenir
Accolées : C = C₁ + C₂. Une divergente se mesure en lui accolant une convergente plus forte.
:::

## 💿 Application : le lecteur optique

Sur un CD, l'information est gravée en creux minuscules le long d'une piste.
Comment la lumière peut-elle les lire sans les toucher ?

::: definition
**Lecteur optique** — Appareil dans lequel un faisceau laser, focalisé par une lentille sur la piste du disque, est renvoyé avec plus ou moins de lumière vers un capteur.
:::

::: figure Le faisceau laser est dirigé par le prisme, focalisé par la lentille sur la piste, puis la lumière renvoyée revient vers le capteur (schéma de principe)
<svg viewBox="0 0 340 222"><title>Schéma de principe d'un lecteur optique : diode laser, prisme, lentille, disque, capteur, convertisseur</title><rect x="70" y="12" width="200" height="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="27" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">disque (piste)</text><ellipse cx="170" cy="72" rx="36" ry="9" fill="#0f6e56" fill-opacity="0.14" stroke="#0f172a" stroke-width="1.6"/><text x="248" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">lentille</text><rect x="145" y="108" width="50" height="44" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text><line x1="145" y1="152" x2="195" y2="108" stroke="#0f172a" stroke-width="1.6"/><text x="238" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">prisme</text><rect x="14" y="118" width="76" height="24" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="52" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">diode laser</text><rect x="130" y="190" width="80" height="24" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">capteur</text><rect x="236" y="190" width="92" height="24" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><text x="282" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">convertisseur</text><line x1="90" y1="130" x2="170" y2="130" stroke="#b91c1c" stroke-width="1.8"/><polygon points="138,130 130,133.6 130,126.4" fill="#b91c1c"/><line x1="170" y1="130" x2="170" y2="81" stroke="#b91c1c" stroke-width="1.8"/><polygon points="170,101.5 173.6,109.5 166.4,109.5" fill="#b91c1c"/><line x1="170" y1="81" x2="170" y2="72" stroke="#b91c1c" stroke-width="1.8"/><line x1="170" y1="72" x2="170" y2="34" stroke="#b91c1c" stroke-width="1.8"/><polygon points="170,49 173.6,57 166.4,57" fill="#b91c1c"/><line x1="179" y1="34" x2="179" y2="190" stroke="#b91c1c" stroke-width="1.4"/><polygon points="179,170.6 175.4,162.6 182.6,162.6" fill="#b91c1c"/><line x1="210" y1="202" x2="236" y2="202" stroke="#0f172a" stroke-width="1.8"/><polygon points="224.4,202 216.4,205.6 216.4,198.4" fill="#0f172a"/></svg>
:::

Sur le schéma, le trait rouge suit la lumière à l'aller puis au retour.

::: exemple Suivre le signal

1. La diode émet le faisceau laser et le prisme le dirige vers le disque, qu'un moteur fait tourner.
2. La lentille le focalise en un très petit point sur la piste.
3. La piste renvoie plus ou moins de lumière selon les creux ; le capteur la convertit en tension.
4. Le convertisseur et les circuits en tirent le signal numérique, puis le son.

:::

::: piege
**Erreur : croire que la lentille sert seulement à concentrer le laser à l'aller.** Elle capte aussi la lumière renvoyée par le disque : une lentille plus large en recueille davantage, ce qui augmente la sensibilité du lecteur.
:::

::: verifie
Quel élément transforme la lumière renvoyée en signal électrique ?

---

Le capteur. La lentille, elle, ne fait que dévier la lumière.
:::

::: retenir
Diode laser, prisme, lentille, piste, capteur : la lentille focalise à l'aller et recueille au retour. Le même principe sert aux CD-ROM et aux DVD.
:::
