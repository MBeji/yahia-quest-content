# ⚗️ Quelques réactions d'oxydoréduction — du feu d'artifice au haut fourneau

> 💡 «Une poudre qui éclate dans le ciel et un minerai qui devient fer obéissent à la même règle : ce qu'un élément cède, un autre le prend.»

Titane des prothèses, fonte des hauts fourneaux, chrome des outils, couleurs des feux d'artifice : la section technique rencontre ces produits partout, et beaucoup naissent de réactions menées sans une goutte d'eau, où aucun ion ne se voit. Huit notions permettent de les lire et de les chiffrer. On suppose acquis, depuis les deux chapitres précédents, l'oxydant, le réducteur, le couple Ox/Red et la combinaison de deux équations formelles, ainsi que le schéma de Lewis, l'électronégativité et les relations n = m / M, n = C × V et n = V / V_M.

## 🔥 Voie sèche et voie humide

On chauffe fortement un mélange de deux poudres noires, l'oxyde de cuivre (II) et le charbon de bois. Un solide rouge apparaît et le gaz formé trouble l'eau de chaux.
Il n'y a ni solution ni ion libre : est-ce encore une oxydoréduction, et comment nommer ce mode opératoire ?

::: definition
**Voie sèche, voie humide** — Une oxydoréduction qui se fait **en l'absence d'eau** est une réaction par **voie sèche**. Une oxydoréduction qui se fait **en milieu aqueux** est une réaction par **voie humide**.
:::

::: figure Le mélange noir d'oxyde de cuivre (II) et de carbone est chauffé à sec ; le gaz formé barbote dans l'eau de chaux
<svg viewBox="0 0 340 220"><title>Chauffage d'un mélange d'oxyde de cuivre et de carbone, gaz recueilli dans l'eau de chaux</title>
<rect x="246" y="135" width="64" height="55" fill="#e2e8f0" stroke="none"/>
<path d="M245 110 V190 H311 V110" stroke="#0f172a" stroke-width="1.8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M40 60 L150 92 Q164 100 158 112 Q152 122 138 118 L32 86 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M98 93 L150 108 Q156 112 150 115 L96 100 Z" fill="#334155" stroke="none"/>
<path d="M36 61 L50 65 L42 90 L28 85 Z" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<path d="M42 76 L205 60 L278 70 V170" stroke="#0f172a" stroke-width="1.8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M122 140 Q112 160 122 170 Q132 160 122 140 Z" fill="#fb923c" stroke="#b45309" stroke-width="1.4"/>
<rect x="112" y="172" width="20" height="30" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<text x="120" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CuO + C</text>
<path d="M118 50 L124 96" stroke="#475569" stroke-width="1" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<text x="122" y="215" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">chauffage</text>
<text x="278" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau de chaux</text>
<text x="230" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">gaz formé</text>
</svg>
:::

Sur la figure, le tube chauffé ne contient que des solides ; l'eau de chaux du bécher ne sert qu'à identifier le gaz qui sort.

::: exemple L'oxyde de cuivre et le charbon

1. Le solide rouge est du cuivre Cu, car c'est sa couleur ; il vient de CuO.
2. Le trouble de l'eau de chaux révèle le dioxyde de carbone CO₂, formé à partir du carbone.
3. On écrit et on équilibre : C (sd) + 2 CuO (sd) → CO₂ (g) + 2 Cu (sd), car un CO₂ demande deux atomes O.
4. Les réactifs sont mélangés à sec : la réaction est par voie sèche. L'eau de chaux, placée hors du tube, ne compte pas.

:::

::: piege
**Erreur : classer en voie humide toute réaction où coule un liquide, comme le fer fondu d'un haut fourneau.** L'erreur tente parce qu'« humide » fait penser à « liquide ». Mais la voie humide désigne le milieu aqueux : un métal fondu ou un composé liquide sans eau relève de la voie sèche.
:::

::: propriete
**Critère.** On regarde le milieu, pas l'état des corps. Sans eau : voie sèche (réduction d'un minerai, soudure par aluminothermie). En solution aqueuse : voie humide (métal dans un acide dilué, métal dans une solution de sel).
Cas limite : un solide qui réagit avec une solution, comme Fe (sd) avec Cu²⁺, est traité par voie humide.
:::

::: verifie À toi : le titane
À 800 °C et sous vide, du magnésium réagit avec le tétrachlorure de titane TiCl₄, sans eau. Des gouttes liquides se forment. De quelle voie s'agit-il ?

---

De la voie sèche : il n'y a pas d'eau dans le milieu. La présence d'un corps liquide à cette température ne change rien.
:::

::: retenir
Le critère est l'eau : sans eau, voie sèche ; en milieu aqueux, voie humide.
:::

## 🧮 Le nombre d'oxydation par coupure fictive

Dans le tube précédent, le carbone devient CO₂, une molécule : elle ne contient ni ion C⁴⁺ ni ion O²⁻, et aucun électron n'a été transféré en entier.
Comment attribuer tout de même les électrons à chaque atome ?

::: definition
**Nombre d'oxydation (n.o.)** — Charge, comptée en charges élémentaires, que porte un atome d'une molécule ou d'un ion après une **coupure fictive** de toutes ses liaisons : les électrons de chaque liaison sont donnés à l'atome **le plus électronégatif**. Entre deux atomes identiques, la coupure est symétrique. On l'écrit en chiffres romains : +I, −II, 0.
:::

::: figure Coupure fictive des deux liaisons de HClO : les deux doublets liants vont à l'oxygène, le chlore garde 6 électrons
<svg viewBox="0 0 340 190"><title>Coupure fictive des liaisons de l'acide hypochloreux</title>
<path d="M78 80 H130" stroke="#0f172a" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M186 80 H238" stroke="#0f172a" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M147 52 H171 M147 108 H171" stroke="#0f172a" stroke-width="2.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M260 52 H284 M260 108 H284 M300 68 V92" stroke="#0f172a" stroke-width="2.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M92 56 L84 104" stroke="#0f6e56" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M224 56 L232 104" stroke="#0f6e56" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<text x="58" y="88" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H</text>
<text x="158" y="88" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text>
<text x="262" y="88" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl</text>
<text x="170" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">coupures fictives (traits verts)</text>
<text x="58" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0 électron</text>
<text x="158" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8 électrons</text>
<text x="268" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6 électrons</text>
<text x="58" y="172" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+I</text>
<text x="158" y="172" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−II</text>
<text x="268" y="172" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+I</text>
</svg>
:::

Sur la figure, on compare les électrons restants à ceux de l'atome isolé (H : 1, O : 6, Cl : 7) : l'écart donne le signe et la valeur du n.o.

::: exemple L'acide hypochloreux HClO
Échelle d'électronégativité croissante donnée : H, Cl, O. Schéma de Lewis : H–O–Cl, avec 2 doublets non liants sur O et 3 sur Cl.

1. Liaison H–O : le doublet va à O, plus électronégatif.
2. Liaison O–Cl : le doublet va encore à O, plus électronégatif que Cl.
3. H garde 0 électron au lieu de 1 : il manque une charge négative, n.o.(H) = +I.
4. O garde ses 4 électrons non liants et reçoit 4 électrons de liaison : 8 au lieu de 6, n.o.(O) = −II.
5. Cl garde ses 3 doublets non liants, soit 6 électrons au lieu de 7 : n.o.(Cl) = +I. La somme (+I) + (−II) + (+I) vaut 0 : la molécule est neutre.

:::

::: piege
**Erreur : donner le doublet à l'atome le moins électronégatif, par exemple à Cl dans la liaison O–Cl.** L'erreur tente parce que le chlore est souvent le « preneur » d'électrons, comme dans HCl. Mais on ne juge qu'entre les deux atomes liés : face à l'oxygène, c'est le chlore qui perd le doublet.
:::

::: propriete
**Trois cas.** Corps simple (O₂, N₂, Cl₂) : coupures symétriques, n.o. = 0. Ion monoatomique : rien à couper, n.o. = charge de l'ion (Al³⁺ : +III, Cl⁻ : −I). Édifice à atomes différents : le doublet va au plus électronégatif.
Cas limite : un même élément change de n.o. d'une molécule à l'autre, −I dans HCl mais +I dans HClO.
:::

::: verifie À toi : le difluorure d'oxygène
Le schéma de Lewis de F₂O est F–O–F, avec 3 doublets non liants sur chaque F et 2 sur O. Le fluor est plus électronégatif que l'oxygène. Trouver les n.o.

---

Les deux doublets liants vont aux F. Chaque F a 8 électrons au lieu de 7 : n.o.(F) = −I. O ne garde que 4 électrons au lieu de 6 : n.o.(O) = +II. Contrôle : 2 (−I) + (+II) = 0.
:::

::: retenir
Couper chaque liaison au profit du plus électronégatif, puis comparer avec l'atome isolé.
:::

## 📐 Calculer un nombre d'oxydation par la somme

Les oxydants d'un feu d'artifice s'appellent nitrate de potassium KNO₃ ou chlorate de potassium KClO₃. Dessiner puis couper toutes leurs liaisons serait long.
Peut-on trouver le n.o. de l'azote ou du chlore à partir de la seule formule ?

::: methode
**Règle de la somme.** (1) Poser x, le n.o. cherché. (2) Attribuer les valeurs connues : un métal alcalin dans ses composés +I, H généralement +I, O généralement −II. (3) Écrire que la somme des n.o., chacun multiplié par son nombre d'atomes, égale la charge de l'édifice (0 pour une molécule).

:::

::: exemple Deux oxydants des artificiers

1. KNO₃ : (+I) + x + 3 (−II) = 0, car le composé est neutre ; donc n.o.(N) = +V.
2. KClO₃ : (+I) + x + 3 (−II) = 0, donc n.o.(Cl) = +V.
3. Ba(ClO₃)₂ : le baryum est présent sous forme Ba²⁺, soit +II, et la parenthèse donne 2 Cl et 6 O.
4. (+II) + 2x + 6 (−II) = 0, donc 2x = +10 et n.o.(Cl) = +V : la valeur cherchée est celle d'un seul atome.

:::

::: piege
**Erreur : annoncer +X pour le chlore de Ba(ClO₃)₂.** L'erreur tente parce que la somme donne +10 en un seul calcul. Mais +10 est le total des deux atomes de chlore : il faut diviser par l'indice de l'élément.
:::

::: propriete
**Exceptions à connaître.** Dans les peroxydes (H₂O₂), O vaut −I. Dans les hydrures tels que LiH ou CaH₂, H vaut −I. Dans F₂O, O vaut +II.
Le n.o. d'un cation s'indique dans son nom quand plusieurs cations existent : CuCl est le chlorure de cuivre (I), CuSO₄ le sulfate de cuivre (II).
:::

::: verifie À toi : un ion
Calculer le n.o. du manganèse dans l'ion permanganate MnO₄⁻.

---

La somme vaut la charge de l'ion : x + 4 (−II) = −1, donc x = +VII. Écrire 0 à droite aurait donné +VIII, ce qui est faux pour un ion.
:::

::: retenir
Somme des n.o., indices compris, égale à la charge de l'édifice ; x désigne un seul atome.
:::

## ⬆️ Oxydation, réduction et couple redox lus sur le n.o.

L'industrie tire le titane de TiO₂ : à 800 °C, sous atmosphère inerte, cet oxyde réagit avec le dichlore en présence de carbone et donne TiCl₄ et CO.
Le titane quitte l'oxygène pour le chlore : est-ce lui qui est réduit ?

::: definition
**Oxydation, réduction, couple redox** — L'**oxydation** d'un élément est une **augmentation** de son n.o. ; sa **réduction** est une **diminution**. Un **couple redox** réunit deux entités où un même élément a deux n.o. différents : la **forme oxydée** est celle où il est le plus élevé.
:::

::: figure Chloration du dioxyde de titane : le carbone monte, le chlore descend, le titane et l'oxygène ne bougent pas
<svg viewBox="0 0 340 200"><title>Variation des nombres d'oxydation dans la chloration du dioxyde de titane</title>
<text x="170" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">TiO₂ + 2 C + 2 Cl₂ → TiCl₄ + 2 CO</text>
<path d="M126 82 Q194 36 262 82" stroke="#0f6e56" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="262,82 249.5,79.6 255.5,71" fill="#0f6e56"/>
<path d="M162 116 Q190 154 218 118" stroke="#9a3412" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="218,118 215.5,130.5 207,124" fill="#9a3412"/>
<text x="194" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C : 0 → +II (oxydation)</text>
<text x="190" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl : 0 → −I (réduction)</text>
<text x="170" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ti reste +IV ; O reste −II</text>
</svg>
:::

Sur la figure, les flèches ne partent que des deux éléments dont le n.o. change, comme le dit la définition.

::: exemple La chloration du minerai

1. n.o. à gauche : Ti +IV et O −II dans TiO₂ ; C 0 et Cl 0, car ce sont des corps simples.
2. n.o. à droite : dans TiCl₄, Cl vaut −I donc Ti vaut +IV ; dans CO, O vaut −II donc C vaut +II.
3. C passe de 0 à +II : il est oxydé, le carbone est le réducteur.
4. Cl passe de 0 à −I : il est réduit, le dichlore est l'oxydant.
5. Les couples sont CO/C et Cl₂/TiCl₄ ; Ti et O, inchangés, ne sont ni oxydés ni réduits.

:::

::: piege
**Erreur : déclarer le titane réduit parce qu'il a perdu son oxygène.** L'erreur tente parce que « perdre l'oxygène » évoque la réduction d'un minerai. Mais Ti vaut +IV avant et après : changer de partenaire n'est pas changer de n.o.
:::

::: propriete
**Reconnaître une oxydoréduction.** Elle l'est si le n.o. d'au moins un élément varie. Une réaction où tous les n.o. restent les mêmes n'en est pas une.
Cas limite : NH₄⁺ et NH₃ forment un couple acide/base mais pas un couple redox, l'azote restant à −III.
:::

::: verifie À toi : la seconde étape
TiCl₄ + 2 Mg → Ti + 2 MgCl₂. Montrer que le magnésium est le réducteur.

---

Mg passe de 0 à +II dans MgCl₂ : il est oxydé, donc réducteur. Ti passe cette fois de +IV à 0 : il est réduit. Cl reste à −I.
:::

::: retenir
Le n.o. monte : oxydation ; il descend : réduction ; il ne bouge pas : rien.
:::

## ⚙️ Équilibrer une réaction de voie sèche avec les n.o.

Chauffé avec de l'acide sulfurique concentré, le carbone donne du dioxyde de carbone, du dioxyde de soufre et de l'eau. L'équation C + H₂SO₄ → CO₂ + SO₂ + H₂O n'est pas équilibrée, et les espèces sont des molécules.
Comment trouver les coefficients sans demi-équations ?

::: definition
**Δn.o.** — Variation du nombre d'oxydation d'un atome : n.o. final moins n.o. initial. Dans une réaction redox, la hausse totale des uns compense exactement la baisse totale des autres.
:::

::: methode
**Équilibrage par les n.o.** (1) Repérer les deux éléments dont le n.o. varie. (2) Calculer Δn.o. par atome, puis par molécule du réactif. (3) Choisir les coefficients pour que la hausse totale égale la baisse totale. (4) Compléter les autres éléments, en général H puis O, et vérifier.

:::

::: figure Le carbone gagne 4 unités de n.o. ; il faut deux soufres perdant chacun 2 unités pour compenser
<svg viewBox="0 0 340 210"><title>Équilibrage de la réaction du carbone avec l'acide sulfurique</title>
<text x="170" y="108" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C + 2 H₂SO₄ → CO₂ + 2 SO₂ + 2 H₂O</text>
<path d="M66 90 Q112 34 160 90" stroke="#0f6e56" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="160,90 148.5,84.5 156.5,78" fill="#0f6e56"/>
<path d="M114 124 Q162 182 212 124" stroke="#9a3412" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="212,124 208,136.5 200,130" fill="#9a3412"/>
<text x="112" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C : 0 → +IV (+4)</text>
<text x="170" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S : +VI → +IV, deux fois (−2 × 2)</text>
<text x="170" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">total : +4 et −4</text>
</svg>
:::

Sur la figure, les deux arcs représentent les seuls changements ; les coefficients en découlent.

::: exemple Le carbone dans l'acide sulfurique

1. C : 0 dans C, +IV dans CO₂, soit +4 par atome.
2. S : +VI dans H₂SO₄, +IV dans SO₂, soit −2 par atome.
3. Il faut deux S pour un C : C + 2 H₂SO₄ → CO₂ + 2 SO₂ + …, car 2 × 2 = 4.
4. Les 4 H de gauche donnent 2 H₂O : C + 2 H₂SO₄ → CO₂ + 2 SO₂ + 2 H₂O.
5. Contrôle par l'oxygène, non utilisé : 8 à gauche, 2 + 4 + 2 = 8 à droite.

:::

::: piege
**Erreur : placer les coefficients sur les seuls atomes, avec un H₂SO₄ pour un C.** L'erreur tente parce que C + H₂SO₄ → CO₂ + SO₂ « a l'air » presque complet. Mais la hausse vaut alors +4 et la baisse −2 : il manque la moitié des électrons à capter.
:::

::: propriete
**Pas de demi-équations ici.** Entre molécules non ioniques, à sec, aucun électron n'est réellement transféré en entier : on raisonne sur les n.o.
Cas limite : quand l'élément figure par deux dans un réactif (O₂, Cl₂), Δn.o. se compte pour la molécule entière.
:::

::: verifie À toi : le chlorure d'hydrogène
Équilibrer HCl + O₂ → Cl₂ + H₂O (gaz), et nommer l'oxydant.

---

Cl passe de −I à 0 : +1 par HCl. O₂ passe de 0 à −II : −4 par molécule. Il faut 4 HCl pour un O₂ : 4 HCl + O₂ → 2 Cl₂ + 2 H₂O. L'oxydant est O₂.
:::

::: retenir
Hausse totale des n.o. égale baisse totale : les coefficients en découlent, puis on complète H et O.
:::

## ✍️ Écrire une équation de voie humide avec les n.o.

En milieu acide, une solution orange de bichromate de potassium oxyde l'acide oxalique H₂C₂O₄ : il se forme des ions chrome (III) et du dioxyde de carbone.
Comment construire l'équation à partir des seuls n.o. ?

::: methode
**Équation formelle par les n.o.** (1) Électrons = |Δn.o.| par atome × nombre d'atomes de l'élément, placés du côté de la forme oxydée. (2) Équilibrer O avec H₂O. (3) Équilibrer H avec H⁺. (4) Remplacer chaque H⁺ par H₃O⁺ et ajouter autant de H₂O de l'autre côté. Vérifier les charges.

:::

::: exemple Le bichromate et l'acide oxalique

1. Cr : dans Cr₂O₇²⁻, 2x + 7 (−II) = −2 donne +VI ; il devient +III. Deux Cr, donc 6 e⁻.
2. Cr₂O₇²⁻ + 6 e⁻ + 14 H₃O⁺ ⇆ 2 Cr³⁺ + 21 H₂O, après 7 H₂O puis 14 H⁺ convertis.
3. C : +III dans H₂C₂O₄, +IV dans CO₂. Deux C, donc 2 e⁻ : 2 CO₂ + 2 e⁻ + 2 H₃O⁺ ⇆ H₂C₂O₄ + 2 H₂O.
4. On triple la seconde, lue vers la gauche, pour céder 6 e⁻, et on additionne.
5. Cr₂O₇²⁻ + 3 H₂C₂O₄ + 8 H₃O⁺ → 2 Cr³⁺ + 6 CO₂ + 15 H₂O. Charges : +6 de chaque côté.

:::

::: piege
**Erreur : laisser H⁺ dans l'équation finale, ou le remplacer par H₃O⁺ sans ajouter d'eau.** L'erreur tente parce que H⁺ suffit à équilibrer les atomes. Mais en solution on écrit H₃O⁺, et chaque conversion apporte une molécule d'eau qu'il faut inscrire de l'autre côté.
:::

::: propriete
**Contrôle par les charges.** Si le nombre d'électrons est juste, la charge est conservée quand les atomes le sont ; une charge fausse signale souvent l'oubli de l'indice : Cr₂ ou C₂ compte deux atomes.
:::

::: verifie À toi : le couple HNO₃/NO
Établir son équation formelle en milieu acide.

---

N passe de +V dans HNO₃ à +II dans NO : 3 e⁻. O : deux H₂O à droite ; H : 3 H⁺ à gauche, puis H₃O⁺. On obtient HNO₃ + 3 e⁻ + 3 H₃O⁺ ⇆ NO + 5 H₂O.
:::

::: retenir
Électrons par Δn.o. et indices, puis O par H₂O, H par H⁺, enfin H₃O⁺.
:::

## ♻️ La dismutation : un même réactif oxydé et réduit

Pour fabriquer l'acide nitrique, on fait passer le dioxyde d'azote NO₂ dans l'eau : il sort de l'acide HNO₃ et un autre gaz, NO. Aucun autre réactif n'apporte ou ne prend d'électrons.
Qui oxyde qui ?

::: definition
**Dismutation** — Réaction redox dans laquelle un **même réactif** est à la fois oxydé et réduit : une partie de ses atomes voit son n.o. augmenter, l'autre partie le voit diminuer.
:::

::: figure Les trois molécules NO₂ partent du même n.o. : deux montent à +V, une descend à +II
<svg viewBox="0 0 340 200"><title>Dismutation du dioxyde d'azote dans l'eau</title>
<rect x="30" y="80" width="90" height="40" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/>
<text x="75" y="105" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3 NO₂</text>
<text x="75" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N : +IV</text>
<path d="M124 90 L214 48" stroke="#0f6e56" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="214,48 205,58 201,48" fill="#0f6e56"/>
<path d="M124 110 L214 152" stroke="#9a3412" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="214,152 201,152 206,142" fill="#9a3412"/>
<text x="268" y="50" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2 HNO₃</text>
<text x="268" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N : +V</text>
<text x="268" y="152" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NO</text>
<text x="268" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N : +II</text>
<text x="150" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">oxydation</text>
<text x="150" y="170" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">réduction</text>
</svg>
:::

Sur la figure, une seule boîte de départ alimente une flèche qui monte en n.o. et une flèche qui descend.

::: exemple Le dioxyde d'azote et l'eau
Équation : 3 NO₂ + H₂O → 2 HNO₃ + NO.

1. N vaut +IV dans NO₂, +V dans HNO₃ et +II dans NO ; O reste à −II et H à +I.
2. Deux atomes N passent de +IV à +V : hausse de 2, c'est une oxydation.
3. Un atome N passe de +IV à +II : baisse de 2, c'est une réduction.
4. Hausse et baisse se compensent, et les deux viennent de NO₂ : c'est une dismutation.

:::

::: piege
**Erreur : appeler dismutation toute réaction où un élément apparaît à plusieurs n.o.** L'erreur tente parce qu'on regarde les n.o. sans remonter aux réactifs. Dans C + 2 H₂SO₄, le carbone et le soufre viennent de deux réactifs différents : ce n'est pas une dismutation.
:::

::: propriete
**La place intermédiaire.** Un élément ne peut se dismuter que s'il est à un n.o. intermédiaire, capable de monter et de descendre.
Cas limite : le chemin inverse, deux n.o. d'un même élément qui se rejoignent (IO₃⁻ avec I⁻ qui donnent I₂), se nomme **médiamutation** ; certains énoncés l'appellent pourtant aussi dismutation.
:::

::: verifie À toi : l'eau oxygénée
2 H₂O₂ → 2 H₂O + O₂. Est-ce une dismutation ? Quels sont les couples ?

---

Oui : O vaut −I dans H₂O₂, −II dans H₂O (réduction) et 0 dans O₂ (oxydation), à partir du seul réactif H₂O₂. Les couples sont H₂O₂/H₂O et O₂/H₂O₂.
:::

::: retenir
Un seul réactif, un n.o. qui monte et descend à la fois : dismutation.
:::

## 🏭 Chiffrer une oxydoréduction industrielle

Un haut fourneau reçoit un minerai formé d'oxyde de fer (III) et d'une gangue, avec du coke. L'air chaud brûle le coke en monoxyde de carbone CO, qui réduit l'oxyde : 3 CO + Fe₂O₃ → 2 Fe + 3 CO₂.
Combien de métal tire-t-on de 2,0 t de minerai ?

::: figure Haut fourneau : minerai et coke entrent par le haut, l'air chaud par le bas ; la fonte se rassemble au fond sous le laitier
<svg viewBox="0 0 340 260"><title>Schéma d'un haut fourneau</title>
<path d="M138 40 H202 L226 170 L206 232 H134 L114 170 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>
<path d="M129 214 H211 L206 231 H134 Z" fill="#64748b" stroke="none"/>
<path d="M123 196 H217 L211 213 H129 Z" fill="#fde68a" stroke="none"/>
<path d="M170 14 V34" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="170,44 163,32 177,32" fill="#0f172a"/>
<path d="M70 180 H104" stroke="#0f6e56" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="116,180 104,173 104,187" fill="#0f6e56"/>
<path d="M270 180 H236" stroke="#0f6e56" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="224,180 236,173 236,187" fill="#0f6e56"/>
<path d="M208 40 L250 26" stroke="#475569" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<polygon points="258,23 248,22 251,31" fill="#475569"/>
<text x="80" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">minerai + coke</text>
<text x="297" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">gaz chauds</text>
<text x="60" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">air chaud</text>
<text x="280" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">air chaud</text>
<path d="M214 204 L250 208 M208 224 L250 236" stroke="#475569" stroke-width="1" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<text x="276" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">laitier</text>
<text x="274" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fonte</text>
<text x="170" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CO</text>
</svg>
:::

Sur la figure, le CO monte à travers la charge qui descend ; la fonte est du fer qui a dissous 3 à 4 % de carbone.

::: definition
**Titre massique** — Proportion en masse d'un constituant dans un mélange : % = (m du constituant / m du mélange) × 100. Pour une eau oxygénée, le **titre en volumes** N est le volume, en L, de O₂ libéré par la décomposition de H₂O₂ contenu dans 1 L de solution, là où V_M = 22,4 L·mol⁻¹.
:::

::: exemple Le minerai dans le haut fourneau
Données : le minerai contient 80 % de Fe₂O₃ en masse ; M(Fe) = 56 et M(O) = 16 g·mol⁻¹ ; la fonte contient 4 % de carbone.

1. Seul l'oxyde donne du fer : m(Fe₂O₃) = 0,80 × 2,0 = 1,6 t = 1,6×10⁶ g.
2. M(Fe₂O₃) = 160 g·mol⁻¹, donc n = 1,0×10⁴ mol.
3. L'équation donne 2 Fe pour un Fe₂O₃ : n(Fe) = 2,0×10⁴ mol.
4. m(Fe) = 2,0×10⁴ × 56 = 1,12×10⁶ g = 1,12 t.
5. Le fer forme 96 % de la fonte : m(fonte) = 1,12 / 0,96 ≈ 1,17 t.

:::

::: piege
**Erreur : calculer le produit à partir du réactif présent en plus grande masse.** L'erreur tente parce qu'on croit que la plus grosse charge commande. C'est le réactif de plus petit quotient n / coefficient qui s'épuise le premier : lui seul fixe la quantité formée, l'autre reste en excès.
:::

::: propriete
**Démarche.** Masse ou volume → quantité de matière → proportions de l'équation → grandeur demandée. Avec deux réactifs donnés, on cherche d'abord le réactif limitant.
En affinage, la fonte passe au convertisseur : on souffle du dioxygène qui oxyde le carbone et les impuretés, plus facilement oxydables que le fer, pour obtenir l'acier.
:::

::: verifie À toi : le flacon inconnu
Une eau oxygénée a une concentration de 1,34 mol·L⁻¹. Quel est son titre en volumes ? (2 H₂O₂ → 2 H₂O + O₂)

---

Pour 1 L : n(O₂) = 1,34 / 2 = 0,670 mol, car deux H₂O₂ donnent un O₂. Volume : 0,670 × 22,4 ≈ 15 L. C'est une eau oxygénée à 15 volumes.
:::

::: retenir
On passe par les moles et l'équation ; le titre massique se corrige avant, et le réactif limitant commande.
:::

> 🏆 Tu suis maintenant les électrons même là où aucun ion ne se montre, et tu sais les chiffrer en tonnes. Prochaine mission : empêcher un métal de les céder à son insu, avec la corrosion des métaux.
