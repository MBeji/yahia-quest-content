# 🔋 Pile électrochimique : la pile Daniell — du transfert d'électrons au signe de E

> 💡 «Séparer le zinc des ions cuivre ne supprime pas la réaction : cela oblige les électrons à passer par le fil.»

Un citron, une tige de cuivre, une tige de zinc et un multimètre : l'afficheur indique quelques dixièmes de volt. Qu'est-ce qu'une pile électrochimique, et comment prévoir le sens de son courant ? Ce chapitre répond en huit notions : le transfert direct d'électrons, la pile Daniell et la demi-pile, ce qui se passe à chaque électrode, le pont salin, la représentation d'une pile avec son équation associée, la force électromotrice et le sens de la réaction spontanée, le bilan de matière d'une pile qui débite, puis les piles du commerce. On suppose acquis le couple redox Ox/Red et ses demi-équations (chapitre 02), ainsi que les relations n = m / M et n = C · V (chapitre 03).

## ⚡ Le transfert direct d'électrons

On verse dans un bécher 10 mL de sulfate de zinc à 0,1 mol·L⁻¹ et 10 mL de sulfate de cuivre (II) à 0,1 mol·L⁻¹, puis on y plonge une lame de zinc et une lame de cuivre. Quelques minutes plus tard, la lame de zinc est couverte d'un dépôt rouge ; la lame de cuivre n'a pas changé.
Qui a cédé des électrons, qui les a captés, et pourquoi la lame de cuivre reste-t-elle intacte ?

::: definition
**Transfert direct d'électrons** — Lorsque le réducteur d'un couple et l'oxydant d'un autre couple sont en contact, des électrons passent directement de l'un à l'autre : le transfert est dit **direct**.
Rappel : un réducteur cède des électrons et subit une oxydation ; un oxydant capte des électrons et subit une réduction. Un couple s'écrit forme oxydée d'abord : Cu²⁺/Cu, Zn²⁺/Zn.
:::

::: exemple La lame de zinc dans le mélange des deux sulfates

1. Le dépôt rouge est du cuivre métallique : Cu²⁺ + 2 e⁻ → Cu. Les ions Cu²⁺ captent des électrons, donc ils sont l'oxydant et ils sont réduits.
2. Ces électrons viennent du zinc : Zn → Zn²⁺ + 2 e⁻. Le zinc cède des électrons, donc il est le réducteur et il est oxydé ; les ions Zn²⁺ formés passent en solution.
3. Deux électrons cédés, deux électrons captés : ils disparaissent du bilan, Zn + Cu²⁺ → Zn²⁺ + Cu.
4. La lame de cuivre est au contact des ions Zn²⁺ mais ne réagit pas : dans ces conditions, seule la réaction du zinc avec les ions Cu²⁺ se produit d'elle-même. Elle est **spontanée**.

:::

::: piege
**Erreur : dire que le zinc est réduit parce qu'il est le réducteur.** Les deux mots se ressemblent, d'où la confusion. Mais le réducteur est celui qui cède des électrons : il subit une oxydation, Zn → Zn²⁺ + 2 e⁻. Ce sont les ions Cu²⁺, l'oxydant, qui sont réduits.
:::

::: propriete
**Réaction spontanée** — Dans des conditions données de température et de concentration, une réaction d'oxydoréduction qui se produit d'elle-même dès que les réactifs sont en contact est spontanée ; sa réaction inverse ne se produit pas d'elle-même.
Cas : une lame de fer plongée dans une solution de sulfate de cuivre (II) se couvre de cuivre, Fe + Cu²⁺ → Fe²⁺ + Cu est spontanée.
Cas limite : une lame de cuivre plongée dans une solution de sulfate de zinc reste intacte, car Cu + Zn²⁺ → Cu²⁺ + Zn est l'inverse de la réaction spontanée observée plus haut.
Cas : classer des réducteurs à partir d'observations : un fil de plomb plongé dans l'acide chlorhydrique dégage du dihydrogène, Pb + 2 H₃O⁺ → Pb²⁺ + H₂ + 2 H₂O, alors qu'un fil de cuivre ne réagit pas. Le plomb cède ses électrons aux ions H₃O⁺, le cuivre non : par pouvoir réducteur croissant, Cu < H₂ < Pb. Le plomb, plus réducteur que le cuivre, réduit donc les ions Cu²⁺ : Pb + Cu²⁺ → Pb²⁺ + Cu est spontanée.
:::

::: verifie À toi : le nickel dans le sulfate de cuivre (II)
Une lame de nickel plongée dans une solution de sulfate de cuivre (II) se couvre de cuivre. Quelle espèce est oxydée ? Écrire les deux demi-équations et la réaction spontanée.

---

Le cuivre se dépose : Cu²⁺ + 2 e⁻ → Cu, les ions Cu²⁺ captent des électrons et sont réduits. Ils ne peuvent les recevoir que du nickel : Ni → Ni²⁺ + 2 e⁻, le nickel est le réducteur, c'est lui qui est oxydé. Bilan spontané : Ni + Cu²⁺ → Ni²⁺ + Cu.
:::

::: retenir
Au contact, le réducteur cède directement ses électrons à l'oxydant : c'est le transfert direct, et la réaction qui se produit d'elle-même est spontanée.
:::

## 🔋 La pile Daniell : séparer les couples pour faire passer les électrons par le fil

On sépare les acteurs : une lame de cuivre bien décapée plonge dans du sulfate de cuivre (II) à 0,1 mol·L⁻¹, une lame de zinc bien décapée dans du sulfate de zinc à 0,1 mol·L⁻¹, et un pont salin relie les deux solutions. On branche entre les lames un milliampèremètre, un résistor et un interrupteur, que l'on ferme.
Le zinc ne touche plus les ions Cu²⁺ : la réaction a-t-elle encore lieu, et un courant passe-t-il ?

::: definition
**Pile électrochimique, demi-pile, pile Daniell** — Une **pile électrochimique** est un dispositif qui fournit un courant électrique grâce à une réaction chimique spontanée.
Une **demi-pile** est un conducteur électronique (métal, alliage métallique ou graphite) au contact d'un conducteur ionique (électrolyte) ; chaque demi-pile correspond à un couple redox.
La **pile Daniell** a deux compartiments, le cuivre au contact d'un sel de cuivre (II) et le zinc au contact d'un sel de zinc (II), reliés par un pont salin ou une paroi poreuse.
:::

| Ce que l'on observe                                         | Ce que cela signifie                      |
| ----------------------------------------------------------- | ----------------------------------------- |
| l'ampèremètre dévie dès la fermeture                        | le montage débite : c'est un générateur   |
| le courant va de la borne cuivre vers la borne zinc         | la borne cuivre est la borne positive     |
| un dépôt de cuivre apparaît sur la lame de cuivre           | des ions Cu²⁺ captent des électrons       |
| la masse de la lame de zinc diminue                         | des atomes de zinc cèdent des électrons   |
| [Cu²⁺] diminue dans un bécher, [Zn²⁺] augmente dans l'autre | la réaction consomme Cu²⁺ et produit Zn²⁺ |

Chaque ligne relie une observation de la pile à l'un des deux couples : la colonne de gauche se lit sur le montage, celle de droite se traduit en demi-équations.

::: exemple Interpréter la pile Daniell qui débite

1. On décape les lames (zinc quelques secondes dans l'acide chlorhydrique à 0,1 mol·L⁻¹, cuivre dans l'acide nitrique à 0,1 mol·L⁻¹, ou papier abrasif), puis on les rince à l'eau distillée, afin que le métal lui-même soit au contact de la solution.
2. Le cuivre qui se dépose sur la lame de cuivre provient des ions Cu²⁺ de ce bécher, qui captent des électrons : Cu²⁺ + 2 e⁻ → Cu.
3. Ces électrons ne peuvent venir que du zinc de l'autre bécher, qui s'oxyde et s'amincit : Zn → Zn²⁺ + 2 e⁻.
4. Le zinc et les ions Cu²⁺ ne se touchent pas : les électrons passent par le fil. Le transfert est **indirect**, mais la réaction est la même qu'au contact : Zn + Cu²⁺ → Zn²⁺ + Cu.

:::

::: piege
**Erreur : croire que, dans la pile, le cuivre se dépose sur la lame de zinc.** C'est ce qu'on a vu au contact direct, d'où la tentation. Mais dans la pile la lame de zinc baigne dans une solution d'ions Zn²⁺, sans ions Cu²⁺ : le cuivre se dépose sur la lame de cuivre, où arrivent les électrons venus du zinc par le fil.
:::

::: propriete
**L'origine du courant** — Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction d'oxydoréduction spontanée dont les électrons passent par le circuit extérieur.
Cas : dans la pile Daniell, la réaction Zn + Cu²⁺ → Zn²⁺ + Cu, celle du contact direct, fait circuler le courant.
Cas limite : si l'on ouvre l'interrupteur, le courant ne passe plus et la réaction s'arrête aussi.
:::

::: verifie À toi : une demi-pile de fer
Une lame de fer plonge dans une solution de sulfate de fer (II). Est-ce une demi-pile ? Quel couple lui correspond, et quels sont ses deux conducteurs ?

---

Oui : un métal au contact d'une solution de ses propres ions forme une demi-pile, qui correspond au couple Fe²⁺/Fe. La lame de fer est le conducteur électronique ; la solution de sulfate de fer (II), qui contient les ions Fe²⁺, est le conducteur ionique.
:::

::: retenir
Dans une pile, chaque couple occupe sa demi-pile : la réaction spontanée a lieu par transfert indirect, ses électrons passent par le fil et créent le courant.
:::

## 🔌 Bornes, anode et cathode : ce qui se passe à chaque électrode

Dans la pile Daniell qui débite, l'ampèremètre indique un courant qui sort de la pile par la lame de cuivre.
Laquelle des deux lames est la borne positive, et quelle transformation se produit à chacune ?

::: definition
**Anode, cathode, bornes** — L'électrode siège d'une **oxydation** est l'**anode** ; l'électrode siège d'une **réduction** est la **cathode**.
Les deux bornes d'une pile ne sont pas électriquement identiques : l'une est positive, l'autre négative. La pile est un **dipôle dissymétrique**.
:::

::: figure Pile Daniell qui débite : dans le fil, les électrons e⁻ vont de la lame de zinc (anode, borne −) à la lame de cuivre (cathode, borne +) en traversant l'ampèremètre A et le résistor R ; le courant I circule en sens inverse
<svg viewBox="0 0 340 280"><title>Pile Daniell qui débite : électrons, courant et électrodes</title>
<rect x="25" y="150" width="110" height="78" fill="#e2e8f0"/>
<rect x="205" y="150" width="110" height="78" fill="#7dd3fc"/>
<path d="M24 120 V228 H136 V120" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M204 120 V228 H316 V120" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="58" y="90" width="12" height="122" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="270" y="90" width="12" height="122" fill="#c2410c" stroke="#0f172a" stroke-width="1.4"/>
<path d="M116 196 V110 H224 V196" stroke="#475569" stroke-width="11" fill="none"/>
<path d="M116 196 V110 H224 V196" stroke="#fde68a" stroke-width="7" fill="none"/>
<path d="M64 90 V44 H108" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="120" cy="44" r="12" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="120" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">A</text>
<path d="M132 44 H196" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="196" y="36" width="48" height="16" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="220" y="48" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">R</text>
<path d="M244 44 H276 V90" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="64" cy="68" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="64" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">−</text>
<circle cx="276" cy="68" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="276" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">+</text>
<line x1="146" y1="26" x2="180" y2="26" stroke="#0f172a" stroke-width="1.6"/>
<polygon points="186,26 178,22 178,30" fill="#0f172a"/>
<text x="163" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<line x1="180" y1="62" x2="146" y2="62" stroke="#0f6e56" stroke-width="1.6"/>
<polygon points="140,62 148,58 148,66" fill="#0f6e56"/>
<text x="163" y="78" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text>
<text x="170" y="100" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pont salin</text>
<text x="42" y="182" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<text x="298" y="182" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<text x="92" y="216" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn²⁺</text>
<text x="248" y="216" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺</text>
<text x="80" y="248" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">anode (oxydation)</text>
<text x="260" y="248" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">cathode (réduction)</text>
<text x="80" y="266" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">Zn → Zn²⁺ + 2 e⁻</text>
<text x="260" y="266" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">Cu²⁺ + 2 e⁻ → Cu</text>
</svg>
:::

Sur la figure, la lame de zinc porte le signe − et la demi-équation d'oxydation : c'est l'anode. La lame de cuivre porte le signe + et la demi-équation de réduction : c'est la cathode. Les flèches e⁻ et I sont de sens opposés.

::: exemple Les deux électrodes de la pile Daniell

1. Le courant sort d'un générateur par sa borne positive : la lame de cuivre est la borne +, la lame de zinc la borne −.
2. À la lame de zinc, Zn → Zn²⁺ + 2 e⁻ : c'est une oxydation, donc la lame de zinc est l'anode.
3. À la lame de cuivre, Cu²⁺ + 2 e⁻ → Cu : c'est une réduction, donc la lame de cuivre est la cathode.
4. Les électrons, produits à l'anode et consommés à la cathode, parcourent le fil du zinc vers le cuivre ; le courant va en sens inverse, du cuivre vers le zinc.

:::

::: piege
**Erreur : écrire Zn + 2 e⁻ → Zn²⁺ à l'anode.** On « ajoute » des électrons pour fabriquer l'ion, d'où la tentation. Mais la charge n'est pas conservée (−2 à gauche, +2 à droite) : pour devenir Zn²⁺, l'atome perd deux électrons, qui s'écrivent du côté des produits, Zn → Zn²⁺ + 2 e⁻.
:::

::: propriete
**Polarité d'une pile qui débite** — L'anode est la borne −, la cathode la borne +. Dans le circuit extérieur, les électrons vont de l'anode vers la cathode et le courant de la cathode vers l'anode ; il sort de la pile par la borne +.
Cas : dans une pile formée des couples Pb²⁺/Pb et Cu²⁺/Cu, le cuivre se dépose et la lame de plomb s'amincit, comme le prévoit le classement Cu < H₂ < Pb ; le plomb est l'anode, borne −, et le cuivre la cathode, borne +.
Cas limite : en circuit ouvert, aucun courant ne circule et aucune transformation n'a lieu, mais les bornes gardent leur polarité.
:::

::: verifie À toi : une pile zinc-nickel
Dans une pile formée d'une lame de zinc dans une solution d'ions Zn²⁺ et d'une lame de nickel dans une solution d'ions Ni²⁺, du nickel se dépose sur la lame de nickel. Quelle électrode est la cathode, quelle est la borne +, et dans quel sens vont les électrons dans le fil ?

---

Le nickel se dépose : Ni²⁺ + 2 e⁻ → Ni est une réduction, donc la lame de nickel est la cathode et la borne +. La lame de zinc s'oxyde, Zn → Zn²⁺ + 2 e⁻ : c'est l'anode, borne −. Dans le fil, les électrons vont de l'anode vers la cathode, du zinc vers le nickel.
:::

::: retenir
Pile qui débite : anode = oxydation = borne − ; cathode = réduction = borne + ; dans le fil, électrons de l'anode vers la cathode, courant en sens inverse.
:::

## 🌉 Le pont salin : garder chaque solution neutre

Pendant que la pile Daniell débite, des ions Zn²⁺ apparaissent dans le bécher du zinc et des ions Cu²⁺ disparaissent de celui du cuivre. Livrée à elle-même, la première solution porterait un excès de charges positives, la seconde un excès de charges négatives.
Qu'est-ce qui empêche ce déséquilibre et permet à la réaction de continuer ?

::: definition
**Pont salin** — Tube de verre en U rempli d'une solution de nitrate de potassium KNO₃ gélifiée par de la gélose (agar-agar), ou papier filtre replié en éventail imbibé de cette solution. Ses deux extrémités plongent dans les deux compartiments. Une **paroi poreuse** appropriée peut remplir la même fonction.
Préparation : on dissout 5 g de nitrate de potassium dans 50 mL d'eau, on ajoute environ 1 g de gélose, on chauffe quelques minutes, on remplit le tube à chaud à la seringue et on le laisse refroidir.
:::

::: figure Pile Daniell qui débite, pont au nitrate de potassium : les ions NO₃⁻ migrent vers le compartiment du zinc, où des ions Zn²⁺ apparaissent ; les ions K⁺ vers celui du cuivre, où des ions Cu²⁺ disparaissent
<svg viewBox="0 0 340 270"><title>Migration des ions du pont salin dans une pile Daniell qui débite</title>
<rect x="25" y="150" width="110" height="78" fill="#e2e8f0"/>
<rect x="205" y="150" width="110" height="78" fill="#7dd3fc"/>
<path d="M24 120 V228 H136 V120" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M204 120 V228 H316 V120" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="58" y="90" width="12" height="122" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="270" y="90" width="12" height="122" fill="#c2410c" stroke="#0f172a" stroke-width="1.4"/>
<path d="M116 196 V104 H224 V196" stroke="#475569" stroke-width="30" fill="none"/>
<path d="M116 196 V104 H224 V196" stroke="#fde68a" stroke-width="26" fill="none"/>
<path d="M64 90 V44 H146" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="146" y="36" width="48" height="16" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="170" y="48" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">R</text>
<path d="M194 44 H276 V90" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="64" cy="68" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="64" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">−</text>
<circle cx="276" cy="68" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="276" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">+</text>
<line x1="198" y1="97" x2="132" y2="97" stroke="#0f172a" stroke-width="1.6"/>
<polygon points="122,97 132,93 132,101" fill="#0f172a"/>
<text x="216" y="101" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">NO₃⁻</text>
<line x1="142" y1="111" x2="208" y2="111" stroke="#0f6e56" stroke-width="1.6"/>
<polygon points="218,111 208,107 208,115" fill="#0f6e56"/>
<text x="128" y="115" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56">K⁺</text>
<text x="42" y="182" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<text x="298" y="182" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<text x="80" y="248" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Zn²⁺ apparaissent</text>
<text x="260" y="248" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Cu²⁺ disparaissent</text>
</svg>
:::

Sur la figure, chaque ion du pont va vers le compartiment dont il compense la charge : jamais un électron ne le traverse.

::: exemple Suivre les ions d'un pont au chlorure de potassium

Pile Zn | Zn²⁺ || Cu²⁺ | Cu, zinc à gauche, pont salin contenant du chlorure de potassium KCl gélifié.

1. À gauche, le zinc s'oxyde et des ions Zn²⁺ s'ajoutent à la solution : les ions négatifs Cl⁻ du pont migrent vers la gauche pour compenser.
2. À droite, les ions Cu²⁺ se réduisent et quittent la solution : les ions positifs K⁺ du pont migrent vers la droite pour les remplacer.
3. Chaque compartiment reste électriquement neutre : la réaction peut se poursuivre.
4. Dans le pont, ce sont des ions qui se déplacent ; aucun électron ne le traverse, les électrons ne circulent que dans les lames et les fils.

:::

::: piege
**Erreur : envoyer les ions K⁺ vers le compartiment du zinc.** On raisonne « le zinc est la borne −, il attire les ions positifs ». Mais c'est la solution de ce compartiment qui s'enrichit en ions Zn²⁺, donc en charges positives : elle reçoit des anions, Cl⁻. Les cations K⁺ partent vers le compartiment de la cathode, où les ions Cu²⁺ disparaissent.
:::

::: propriete
**Le rôle du pont salin** — Le pont salin assure la neutralité électrique des deux solutions par le déplacement de ses ions : ses anions migrent vers le compartiment de l'anode, ses cations vers celui de la cathode. Il relie les deux solutions sans qu'elles se mélangent.
Cas : avec un pont au nitrate de potassium, les ions NO₃⁻ migrent vers le compartiment du zinc et les ions K⁺ vers celui du cuivre.
Cas limite : sans pont salin ni paroi poreuse, les deux solutions ne sont plus reliées et la pile ne débite pas.
:::

::: verifie À toi : le pont d'une pile étain-fer
Dans la pile Sn | Sn²⁺ || Fe²⁺ | Fe, c'est le fer, à droite, qui s'oxyde. Vers quel compartiment migrent les ions NO₃⁻ et K⁺ d'un pont au nitrate de potassium ?

---

Le fer s'oxyde à droite : des ions Fe²⁺ y apparaissent, donc les anions NO₃⁻ migrent vers la droite. À gauche, les ions Sn²⁺ se réduisent et disparaissent, donc les cations K⁺ migrent vers la gauche. Le compartiment de l'anode n'est pas forcément à gauche : il faut chercher où a lieu l'oxydation.
:::

::: retenir
Le pont salin garde les solutions neutres : ses anions vont vers le compartiment de l'anode, ses cations vers celui de la cathode, et aucun électron ne le traverse.
:::

## ✍️ Représenter une pile : schéma, symbole et équation associée

Deux élèves schématisent la même pile Daniell : l'un place le zinc à gauche, l'autre le cuivre à gauche, avec [Cu²⁺] = 0,05 mol·L⁻¹ et [Zn²⁺] = 0,20 mol·L⁻¹.
Comment écrire chaque pile en une ligne, et quelle équation chimique associer à chaque écriture ?

::: definition
**Schéma, symbole et équation associée** — Le schéma indique la nature des électrodes, les ions mis en jeu (avec leurs concentrations si elles sont connues) et le pont salin.
Le symbole s'écrit Red₁ | Ox₁ || Ox₂ | Red₂ : le trait vertical sépare deux phases (métal et solution), le double trait représente le pont salin ou la paroi poreuse. Ces traits ne remplacent pas le trait incliné d'un couple, qui s'écrit toujours Ox/Red : Cu²⁺/Cu.
L'équation associée s'écrit Red₁ + Ox₂ ⇄ Ox₁ + Red₂ : chaque réducteur est placé du même côté dans la représentation et dans l'équation.
:::

| Schéma choisi   | Symbole                                                  | Équation associée     |
| --------------- | -------------------------------------------------------- | --------------------- |
| zinc à gauche   | Zn \| Zn²⁺ (0,20 mol·L⁻¹) \|\| Cu²⁺ (0,05 mol·L⁻¹) \| Cu | Zn + Cu²⁺ ⇄ Zn²⁺ + Cu |
| cuivre à gauche | Cu \| Cu²⁺ (0,05 mol·L⁻¹) \|\| Zn²⁺ (0,20 mol·L⁻¹) \| Zn | Cu + Zn²⁺ ⇄ Cu²⁺ + Zn |

Dans chaque ligne, le métal écrit en tête du symbole est aussi le premier réactif de l'équation : la position du réducteur fixe tout le reste.

::: exemple Écrire la pile Daniell avec le cuivre à gauche

1. Les deux réducteurs sont Cu et Zn ; le cuivre est à gauche, donc la demi-pile de gauche est la lame de cuivre dans la solution d'ions Cu²⁺ à 0,05 mol·L⁻¹, car chaque métal plonge dans la solution de ses propres ions.
2. À droite, la lame de zinc plonge dans la solution d'ions Zn²⁺ à 0,20 mol·L⁻¹ ; le pont salin relie les deux solutions.
3. On lit le schéma de gauche à droite : Cu | Cu²⁺ (0,05 mol·L⁻¹) || Zn²⁺ (0,20 mol·L⁻¹) | Zn.
4. Le réducteur de gauche, Cu, est aussi à gauche dans l'équation : Cu + Zn²⁺ ⇄ Cu²⁺ + Zn, avec une double flèche, car cette équation est une convention d'écriture.

:::

::: piege
**Erreur : associer à Cu | Cu²⁺ || Zn²⁺ | Zn l'équation Zn + Cu²⁺ ⇄ Zn²⁺ + Cu.** Elle tente parce que c'est l'équation « habituelle » de la pile Daniell. Mais elle correspond au schéma où le zinc est à gauche. Ici le cuivre est à gauche : l'équation associée est Cu + Zn²⁺ ⇄ Cu²⁺ + Zn, même si ce n'est pas la réaction qui se produira.
:::

::: propriete
**De l'équation à la pile, et retour** — La convention marche dans les deux sens : si l'on part de l'équation, on dessine la pile en plaçant à gauche le réducteur écrit à gauche dans l'équation.
Cas : à l'équation Sn + Pb²⁺ ⇄ Sn²⁺ + Pb correspond la pile Sn | Sn²⁺ || Pb²⁺ | Pb.
Cas limite : l'équation associée ne dit pas quelle réaction a lieu ; elle fixe seulement l'écriture de référence. Le sens réel se lit sur la force électromotrice, notion suivante.
:::

::: verifie À toi : du symbole à l'équation
On donne la pile Ni | Ni²⁺ (0,10 mol·L⁻¹) || Fe²⁺ (0,01 mol·L⁻¹) | Fe. Décrire la demi-pile de droite et écrire l'équation associée.

---

À droite du double trait se lit Fe²⁺ (0,01 mol·L⁻¹) | Fe : une lame de fer plonge dans une solution d'ions Fe²⁺ à 0,01 mol·L⁻¹. Le réducteur de gauche, Ni, reste à gauche dans l'équation : Ni + Fe²⁺ ⇄ Ni²⁺ + Fe.
:::

::: retenir
Symbole Red₁ | Ox₁ || Ox₂ | Red₂ et équation associée Red₁ + Ox₂ ⇄ Ox₁ + Red₂ : chaque réducteur du même côté dans les deux écritures.
:::

## 📏 La force électromotrice : du signe de E au sens de la réaction

On mesure au voltmètre la pile Cu | Cu²⁺ || Zn²⁺ | Zn, à concentrations égales, sans la faire débiter, la borne COM reliée à la borne de gauche : l'afficheur indique −1,1 V.
La pile serait-elle « à l'envers » ? Quelle est sa borne positive, et quelle réaction se produit quand elle débite ?

::: definition
**Force électromotrice (f.é.m.)** — La f.é.m. E d'une pile est la différence entre le potentiel de sa borne de droite et celui de sa borne de gauche, en circuit ouvert (le manuel note V_b.D et V_b.G) :
$$ E = V_D − V_G $$
C'est une grandeur **algébrique** : elle peut être positive ou négative. On la mesure avec un voltmètre, la pile ne débitant aucun courant, la borne COM reliée à la borne de gauche.
:::

::: figure Mesure de la f.é.m. de la pile Cu | Cu²⁺ || Zn²⁺ | Zn à concentrations égales : la borne COM est reliée à la borne de gauche (cuivre), donc l'afficheur donne directement E = V_D − V_G = −1,1 V
<svg viewBox="0 0 340 240"><title>Mesure de la f.é.m. d'une pile Daniell écrite avec le cuivre à gauche</title>
<rect x="25" y="146" width="110" height="40" fill="#7dd3fc"/>
<rect x="205" y="146" width="110" height="40" fill="#e2e8f0"/>
<path d="M24 126 V186 H136 V126" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M204 126 V186 H316 V126" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="58" y="106" width="12" height="62" fill="#c2410c" stroke="#0f172a" stroke-width="1.4"/>
<rect x="270" y="106" width="12" height="62" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<path d="M116 166 V116 H224 V166" stroke="#475569" stroke-width="11" fill="none"/>
<path d="M116 166 V116 H224 V166" stroke="#fde68a" stroke-width="7" fill="none"/>
<rect x="124" y="14" width="92" height="46" rx="5" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/>
<text x="170" y="42" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−1,1 V</text>
<circle cx="140" cy="60" r="4" fill="#0f172a"/>
<circle cx="200" cy="60" r="4" fill="#0f172a"/>
<path d="M140 60 V84 H64 V106" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M200 60 V84 H276 V106" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="132" y="78" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">COM</text>
<text x="208" y="78" text-anchor="start" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text>
<text x="42" y="140" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<text x="298" y="140" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<text x="92" y="176" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺</text>
<text x="248" y="176" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn²⁺</text>
<text x="80" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">V_G (cuivre)</text>
<text x="260" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">V_D (zinc)</text>
<text x="170" y="228" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">E = V_D − V_G = −1,1 V</text>
</svg>
:::

Sur la figure, V_G est le potentiel de la borne de cuivre, reliée à COM, et V_D celui de la borne de zinc : l'afficheur lit V_D − V_G, c'est-à-dire E.

::: exemple Interpréter E = −1,1 V pour Cu | Cu²⁺ || Zn²⁺ | Zn

1. La borne COM est à gauche, donc la lecture est E = V_D − V_G = V_Zn − V_Cu = −1,1 V.
2. E < 0, donc V_Cu > V_Zn : la borne positive est le cuivre, à gauche du schéma.
3. Le courant sort par la borne + : dans le circuit extérieur, il va du cuivre vers le zinc, et les électrons vont du zinc vers le cuivre, de la droite vers la gauche.
4. À droite, Zn → Zn²⁺ + 2 e⁻ ; à gauche, Cu²⁺ + 2 e⁻ → Cu. La réaction qui a lieu est donc l'inverse de l'équation associée Cu + Zn²⁺ ⇄ Cu²⁺ + Zn, soit Zn + Cu²⁺ → Zn²⁺ + Cu.
5. Écrite avec le zinc à gauche, la même pile donne E = +1,1 V : la borne + et la réaction n'ont pas changé, seul le signe de E a changé.

:::

::: piege
**Erreur : croire que la borne de droite est toujours la borne positive.** C'est vrai pour la pile Daniell écrite zinc à gauche, que l'on voit le plus souvent, d'où l'habitude. Mais pour Cu | Cu²⁺ || Zn²⁺ | Zn, E = −1,1 V < 0 : la borne de droite, le zinc, est la borne −. La polarité se déduit du signe de E, jamais de la place dans le schéma.
:::

::: propriete
**Ce que dit le signe de E** — Pour une pile représentée par un schéma donné :

- E > 0 : la borne + est à droite, la réaction directe de l'équation associée se produit spontanément, et les électrons vont de gauche à droite dans le circuit extérieur ;
- E < 0 : la borne + est à gauche, c'est la réaction inverse qui se produit spontanément, et les électrons vont de droite à gauche ;
- le signe de E dépend de la représentation choisie ; la polarité des bornes et la réaction qui a lieu n'en dépendent pas.

Cas : pour Pb | Pb²⁺ || Cu²⁺ | Cu, on mesure E = +0,47 V (valeur donnée) ; la borne + est le cuivre, à droite, et la réaction directe Pb + Cu²⁺ → Pb²⁺ + Cu se produit.
Cas limite : si la borne COM est reliée à la borne de droite, l'afficheur indique −E ; on rétablit le signe avant de conclure.
:::

::: verifie À toi : une pile fer-zinc
Pour la pile Fe | Fe²⁺ (0,10 mol·L⁻¹) || Zn²⁺ (0,10 mol·L⁻¹) | Zn, la mesure donne E = −0,32 V. Quelle est la borne positive, dans quel sens vont les électrons, et quelle réaction se produit ?

---

E < 0, donc la borne + est à gauche : le fer. Les électrons vont de droite à gauche, du zinc vers le fer. La réaction spontanée est l'inverse de l'équation associée Fe + Zn²⁺ ⇄ Fe²⁺ + Zn, soit Zn + Fe²⁺ → Zn²⁺ + Fe : le zinc s'oxyde, le fer se dépose.
:::

::: retenir
E = V_D − V_G en circuit ouvert : E > 0, borne + à droite et réaction directe ; E < 0, borne + à gauche et réaction inverse. Changer le schéma ne change que le signe de E.
:::

## 🧮 Le bilan de matière d'une pile qui débite

La pile Cu | Cu²⁺ || Zn²⁺ | Zn de la notion précédente, de f.é.m. E = −1,1 V, contient 100 mL de solution dans chaque compartiment, avec au départ [Cu²⁺] = [Zn²⁺] = 0,10 mol·L⁻¹. Après une heure de fonctionnement, la lame de cuivre a gagné 0,254 g.
Que valent maintenant les deux concentrations, et quelle masse de zinc a disparu ?

::: exemple Du dépôt de cuivre aux nouvelles concentrations
Données : M(Cu) = 63,5 g·mol⁻¹ ; M(Zn) = 65,4 g·mol⁻¹.

1. E < 0 : la borne + est le cuivre, la réaction qui a lieu est Zn + Cu²⁺ → Zn²⁺ + Cu. Le gain de masse de la lame de cuivre le confirme.
2. Quantité de cuivre déposé : n = m / M = 0,254 / 63,5 = 4,00·10⁻³ mol.
3. Les coefficients de la réaction valent tous 1 : il a disparu 4,00·10⁻³ mol d'ions Cu²⁺ et de zinc, et il s'est formé 4,00·10⁻³ mol d'ions Zn²⁺.
4. Chaque compartiment a un volume V = 100 mL = 0,100 L, donc chaque concentration varie de n / V = 4,00·10⁻² mol·L⁻¹ : [Cu²⁺] = 0,10 − 0,040 = 0,060 mol·L⁻¹ et [Zn²⁺] = 0,10 + 0,040 = 0,14 mol·L⁻¹.
5. Masse de zinc disparue : m = n · M = 4,00·10⁻³ × 65,4 ≈ 0,262 g.

:::

::: piege
**Erreur : diviser par 100 au lieu de 0,100.** Le volume est donné en mL et la relation n = C · V passe inaperçue. On trouve alors une variation de 4,00·10⁻³ / 100 = 4,00·10⁻⁵ mol·L⁻¹, et des concentrations presque inchangées. La concentration s'exprime en mol·L⁻¹ : le volume doit être en litres, V = 0,100 L, d'où une variation de 4,00·10⁻² mol·L⁻¹.
:::

::: methode
**Faire le bilan de matière d'une pile du type pile Daniell.**

1. Trouver la réaction qui a lieu (signe de E, ou observation : lame qui s'amincit, dépôt).
2. Convertir la masse déposée ou perdue en quantité de matière : n = m / M.
3. Reporter cette quantité sur chaque espèce grâce aux coefficients de la réaction (tous égaux à 1 quand les deux ions ont la même charge).
4. Dans chaque compartiment, avec V en litres : l'ion consommé passe de C₀ à C₀ − n / V, l'ion formé de C₀ à C₀ + n / V.

Cas : si les deux compartiments n'ont pas le même volume, chaque concentration se calcule avec le volume de son propre compartiment.
Cas limite : la pile s'arrête quand un réactif est épuisé ; ici, la lame de zinc étant assez épaisse, au plus n = 0,10 × 0,100 = 1,0·10⁻² mol d'ions Cu²⁺ réagissent, soit au plus 0,635 g de cuivre déposé.
:::

::: verifie À toi : la lame de zinc a maigri
Une pile Daniell contient 50,0 mL de solution dans chaque compartiment, avec au départ [Cu²⁺] = 0,20 mol·L⁻¹ et [Zn²⁺] = 0,10 mol·L⁻¹. Après fonctionnement, la lame de zinc a perdu 0,327 g. Que valent les deux concentrations, et quelle masse de cuivre s'est déposée ?

---

Le zinc s'oxyde : n = 0,327 / 65,4 = 5,00·10⁻³ mol, autant d'ions Cu²⁺ consommés et d'ions Zn²⁺ formés. Avec V = 0,0500 L, la variation vaut 5,00·10⁻³ / 0,0500 = 0,100 mol·L⁻¹ : [Cu²⁺] = 0,20 − 0,10 = 0,10 mol·L⁻¹ et [Zn²⁺] = 0,10 + 0,10 = 0,20 mol·L⁻¹. Cuivre déposé : 5,00·10⁻³ × 63,5 ≈ 0,318 g.
:::

::: retenir
Masse → n = m / M → même quantité pour chaque espèce (coefficients 1) → variation n / V dans chaque compartiment, V en litres : l'ion réduit diminue, l'ion formé augmente.
:::

## 🔦 Les piles du commerce : la pile Leclanché et les piles alcalines

La pile cylindrique de 1,5 V d'une télécommande n'a ni bécher ni pont salin, et elle finit par s'user.
Quels couples y travaillent, où sont ses pôles, et qu'est-ce qui l'épuise ?

::: definition
**Pile saline et piles alcalines** — La **pile Leclanché** (pile saline) met en jeu les couples Zn²⁺/Zn et MnO₂/MnO₂H. Le zinc est le pôle − ; une tige de graphite au contact de dioxyde de manganèse MnO₂ et de graphite en poudre est le pôle +. L'électrolyte, une solution gélifiée de chlorure d'ammonium NH₄Cl et de chlorure de zinc ZnCl₂, joue le rôle de pont entre les deux compartiments.
Les **piles alcalines** ont pour électrolyte une solution de base forte gélifiée, l'hydroxyde de potassium KOH à 40 % en masse.
:::

| Pile                    | Couples                    | Électrolyte gélifié | Pôle +   | f.é.m. nominale |
| ----------------------- | -------------------------- | ------------------- | -------- | --------------- |
| Leclanché (saline)      | Zn²⁺/Zn et MnO₂/MnO₂H      | NH₄Cl et ZnCl₂      | graphite | 1,5 V           |
| Mallory (alcaline)      | Zn(OH)₄²⁻/Zn et MnO₂/MnO₂H | KOH                 | acier    | 1,5 V           |
| oxyde d'argent (bouton) | Zn(OH)₄²⁻/Zn et Ag₂O/Ag    | KOH                 | argent   | 1,55 V          |

Dans les trois lignes, le zinc est le réducteur, oxydé à l'anode : c'est le pôle − ; seuls l'oxydant, l'électrolyte et le pôle + changent d'une pile à l'autre.

::: exemple Les réactions dans la pile Leclanché

1. Un ampèremètre montre que les électrons vont, dans le circuit extérieur, de l'enveloppe de zinc vers le graphite : le zinc est la borne −, l'anode, Zn → Zn²⁺ + 2 e⁻.
2. À la cathode, le manganèse passe du degré d'oxydation IV au degré III : MnO₂ + e⁻ + H₃O⁺ → MnO₂H + H₂O.
3. Le zinc cède 2 électrons, MnO₂ n'en capte qu'un : on double la demi-équation de la cathode, Zn + 2 MnO₂ + 2 H₃O⁺ → Zn²⁺ + 2 MnO₂H + 2 H₂O.
4. Les ions H₃O⁺ proviennent des ions ammonium : NH₄⁺ + H₂O ⇄ H₃O⁺ + NH₃. La pile est déchargée quand l'un au moins des réactifs, zinc ou dioxyde de manganèse, a entièrement disparu ; une enveloppe de zinc trop mince peut être percée, et l'électrolyte acide endommager l'appareil.

:::

::: piege
**Erreur : désigner comme limitant le réactif dont la quantité est la plus petite.** Une pile Leclanché contient 3,0·10⁻⁴ mol de zinc et son électrolyte 5,0·10⁻⁴ mol d'ions H₃O⁺, MnO₂ étant en excès (valeurs d'illustration). On conclut « le zinc s'épuise », car 3,0·10⁻⁴ < 5,0·10⁻⁴. Mais un atome de zinc consomme 2 ions H₃O⁺ : on compare 3,0·10⁻⁴ / 1 et 5,0·10⁻⁴ / 2 = 2,5·10⁻⁴. Les ions H₃O⁺ sont limitants, et il reste du zinc.
:::

::: propriete
**Les piles alcalines** — En milieu basique, le zinc s'oxyde en ion complexe : Zn + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻. Les piles alcalines ont une résistance interne beaucoup plus faible que les piles salines et sont souvent vendues sous forme de pile bouton.
Cas : dans la pile Mallory, MnO₂ + e⁻ + H₂O → MnO₂H + OH⁻ ; pour égaliser les électrons on double cette demi-équation, d'où Zn + 2 MnO₂ + 2 OH⁻ + 2 H₂O → Zn(OH)₄²⁻ + 2 MnO₂H.
Cas limite : dans la pile à oxyde d'argent, la cathode est Ag₂O + 2 e⁻ + H₂O → 2 Ag + 2 OH⁻ ; un Ag₂O capte autant d'électrons qu'un atome de zinc en cède, et aucune demi-équation n'est à multiplier.
:::

::: verifie À toi : le bilan de la pile bouton
À partir des demi-équations du zinc en milieu basique et de l'oxyde d'argent, écrire la réaction qui se produit quand la pile à oxyde d'argent débite.

---

Les deux demi-équations échangent 2 électrons : on les additionne telles quelles, Zn + 4 OH⁻ + Ag₂O + H₂O → Zn(OH)₄²⁻ + 2 Ag + 2 OH⁻. On simplifie les 2 OH⁻ présents des deux côtés : Zn + Ag₂O + 2 OH⁻ + H₂O → Zn(OH)₄²⁻ + 2 Ag. Contrôle : 4 O et 4 H de chaque côté, charge −2 de chaque côté.
:::

::: retenir
Pile Leclanché (saline) et piles alcalines (Mallory, oxyde d'argent) : le zinc est l'anode et le pôle −, l'oxydant (MnO₂ ou Ag₂O) est réduit au pôle + ; f.é.m. nominale de 1,5 V à 1,55 V.
:::

> 🏆 Tu sais maintenant lire une pile comme le correcteur : un symbole, une équation associée, un signe de E, et tout le reste s'en déduit — la borne +, le sens des électrons, la réaction et les nouvelles concentrations.
