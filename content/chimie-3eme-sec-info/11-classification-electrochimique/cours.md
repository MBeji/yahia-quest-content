# ⚡ Classification électrochimique des métaux — qui donne ses électrons, et à qui ?

> 💡 « Entre deux métaux, un seul emporte le duel. Range-les une fois, et tu prédiras les combats suivants. »

Une lame de cuivre plongée dans du sulfate de fer (II) ne change pas. Une lame de fer plongée dans du sulfate de cuivre (II) se couvre d'un dépôt, et la solution change de couleur. Ce chapitre explique pourquoi, puis apprend à prévoir ces réactions et à les chiffrer. On suppose connus l'oxydant, le réducteur, le couple Ox/Red, les demi-équations et les relations n = m / M, n = C·V et n = V / V_M.

## 🥊 Comparer deux métaux

On plonge une lame de fer bien décapée dans une solution bleue de sulfate de cuivre (II). Un dépôt rouge de cuivre apparaît et la solution devient peu à peu vert pâle. On plonge ensuite une lame de cuivre dans du sulfate de fer (II) : même après une longue attente, rien.
Du fer ou du cuivre, lequel cède ses électrons le plus facilement ?

::: definition
**Pouvoir réducteur d'un métal** — Sa tendance à passer de l'état métallique à l'état d'ion positif (état cationique), donc à céder des électrons.
:::

::: figure Seul le fer provoque un dépôt : la réaction n'a lieu que dans un sens
<svg viewBox="0 0 340 206"><title>Lame de fer dans une solution d'ions Cu2+ et lame de cuivre dans une solution d'ions Fe2+</title>
<rect x="30" y="80" width="110" height="95" fill="#7dd3fc"/>
<path d="M29 50 V175 H141 V50" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="78" y="32" width="14" height="128" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<text x="85" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<rect x="200" y="80" width="110" height="95" fill="#dcfce7"/>
<path d="M199 50 V175 H311 V50" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="248" y="32" width="14" height="128" fill="#c2410c" stroke="#0f172a" stroke-width="1.4"/>
<text x="255" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<rect x="73" y="105" width="5" height="55" fill="#c2410c"/>
<rect x="92" y="105" width="5" height="55" fill="#c2410c"/>
<text x="55" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺</text>
<text x="286" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe²⁺</text>
<text x="85" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">dépôt rouge de cuivre</text>
<text x="255" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">lame intacte</text>
</svg>
:::

Sur la figure, le bécher de gauche montre le cuivre formé sur le fer ; celui de droite ne montre aucun fer formé sur le cuivre.

::: exemple Exploiter les deux essais
1. Le dépôt rouge est du cuivre : des ions Cu²⁺ ont capté des électrons, Cu²⁺ + 2 e⁻ → Cu (un ion qui devient métal est réduit).
2. La solution verdit : des ions Fe²⁺ apparaissent, Fe → Fe²⁺ + 2 e⁻ (le métal cède les électrons).
3. On additionne : Fe + Cu²⁺ → Fe²⁺ + Cu. Les charges valent +2 de chaque côté.
4. Le fer réduit Cu²⁺, alors que le cuivre ne réduit pas Fe²⁺ : le fer est **plus réducteur** que le cuivre.

:::

On dit aussi que le cuivre ne peut pas **déplacer** le fer de ses sels, c'est-à-dire réduire les ions Fe²⁺ en fer métallique.

::: piege
**Erreur : désigner l'ion Cu²⁺ comme le réducteur, parce que c'est lui qui forme le dépôt.** L'ion capte des électrons : c'est l'oxydant. Le réducteur est le métal qui les donne, ici le fer.
:::

::: propriete
Si un métal M₁ réduit les ions d'un métal M₂, alors M₁ est plus réducteur que M₂. La réaction inverse ne se produit pas dans les mêmes conditions.
:::

::: verifie À toi : plomb et cuivre
Une lame de plomb se couvre de cuivre dans une solution d'ions Cu²⁺. Un fil de cuivre reste intact dans une solution d'ions Pb²⁺. Comparer les deux métaux et écrire l'équation.

---

Le plomb réduit Cu²⁺ et le cuivre ne réduit pas Pb²⁺ : le plomb est plus réducteur que le cuivre. Deux électrons sont échangés : Pb + Cu²⁺ → Pb²⁺ + Cu.
:::

::: retenir
Le métal qui réduit les ions de l'autre est le plus réducteur.
:::

## 📏 Construire la classification

Trois essais sont réussis : le fer réduit Cu²⁺, le cuivre réduit Ag⁺, et le fer réduit aussi Ag⁺. Les trois essais inverses ne donnent rien.
Comment résumer ces six essais en une seule ligne ?

::: definition
**Classification électrochimique des métaux** — Rangement des métaux sur un axe selon leur pouvoir réducteur décroissant.
:::

::: figure Le fer en tête, l'argent en queue : la flèche indique que le pouvoir réducteur diminue
<svg viewBox="0 0 340 112"><title>Axe des métaux fer, cuivre, argent par pouvoir réducteur décroissant</title>
<path d="M14 62 H312" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="324,62 312,56 312,68" fill="#0f172a"/>
<circle cx="60" cy="62" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="60" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<circle cx="165" cy="62" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="165" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<circle cx="270" cy="62" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="270" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ag</text>
<text x="170" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pouvoir réducteur décroissant</text>
</svg>
:::

Sur cet axe, « M₁ réduit les ions de M₂ » se traduit par « M₁ est placé avant M₂ ».

::: exemple Ranger, puis ajouter le zinc
1. Le fer réduit Cu²⁺ : Fe avant Cu (le métal qui réduit est placé avant).
2. Le cuivre réduit Ag⁺, selon 2 Ag⁺ + Cu → 2 Ag + Cu²⁺ : Cu avant Ag.
3. On enchaîne : Fe, Cu, Ag. L'essai entre Fe et Ag confirme cet ordre.
4. Nouvel essai : une lame de zinc se couvre d'un dépôt noirâtre de fer dans du sulfate de fer (II). Le zinc va donc avant le fer : Zn, Fe, Cu, Ag.

:::

::: piege
**Erreur : lire l'axe à l'envers et croire que le dernier métal est le plus fort.** Le mot « décroissant » dit le contraire : le métal le plus à gauche est le plus réducteur.
:::

::: methode
Traduire chaque essai réussi par « … avant … », puis enchaîner les comparaisons qui ont un métal commun.
Cas limite : avec seulement « Al avant Fe » et « Zn avant Fe », on ne sait pas classer Al et Zn. Il faut un essai entre eux.
:::

::: verifie À toi : quatre métaux
L'aluminium réduit Zn²⁺, le zinc réduit Ni²⁺ et le nickel réduit Pb²⁺. Ranger les quatre métaux.

---

Les trois essais se traduisent par Al avant Zn, Zn avant Ni, Ni avant Pb. En les enchaînant : Al, Zn, Ni, Pb, du plus réducteur au moins réducteur.
:::

::: retenir
La classification se construit en enchaînant des comparaisons deux à deux.
:::

## 💨 Placer le dihydrogène

On verse de l'acide chlorhydrique dilué dans trois tubes contenant du fer, du plomb et du cuivre. Le fer dégage un gaz, le plomb aussi mais lentement, le cuivre rien, même en chauffant légèrement. Le gaz, approché d'une flamme, donne une petite détonation : c'est du dihydrogène.
Où placer H₂ parmi ces métaux ?

> ⚠️ Le dihydrogène est inflammable. On travaille avec de petites quantités, des lunettes et une propipette.

::: definition
**Acide à anion non oxydant** — Acide, comme HCl ou H₂SO₄ en solution diluée, dont seuls les ions H₃O⁺ captent les électrons du métal ; l'anion (Cl⁻, SO₄²⁻) n'en capte pas.
:::

::: figure Mêmes volumes d'acide, trois métaux : les bulles trahissent ceux qui réduisent H₃O⁺
<svg viewBox="0 0 340 196"><title>Fer, plomb et cuivre dans l'acide chlorhydrique dilué</title>
<rect x="46" y="62" width="48" height="96" fill="#e0f2fe"/>
<path d="M45 34 V150 Q45 162 70 162 Q95 162 95 150 V34" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="58" y="142" width="24" height="12" fill="#94a3b8" stroke="#0f172a" stroke-width="1.2"/>
<circle cx="62" cy="128" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<circle cx="77" cy="113" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<circle cx="67" cy="97" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<circle cx="81" cy="84" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<circle cx="58" cy="76" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<text x="70" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<text x="70" y="22" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bulles</text>
<rect x="146" y="62" width="48" height="96" fill="#e0f2fe"/>
<path d="M145 34 V150 Q145 162 170 162 Q195 162 195 150 V34" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="158" y="142" width="24" height="12" fill="#64748b" stroke="#0f172a" stroke-width="1.2"/>
<circle cx="162" cy="128" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<circle cx="177" cy="113" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.1"/>
<text x="170" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Pb</text>
<text x="170" y="22" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bulles lentes</text>
<rect x="246" y="62" width="48" height="96" fill="#e0f2fe"/>
<path d="M245 34 V150 Q245 162 270 162 Q295 162 295 150 V34" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="258" y="142" width="24" height="12" fill="#c2410c" stroke="#0f172a" stroke-width="1.2"/>
<text x="270" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<text x="270" y="22" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">aucune bulle</text>
</svg>
:::

Sur la figure, chaque bulle vient de la réaction 2 H₃O⁺ + 2 e⁻ → H₂ + 2 H₂O, qui utilise les électrons du métal.

::: exemple Situer H₂
1. Le fer réduit H₃O⁺ : Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O. Il est donc avant H₂.
2. Le plomb réduit aussi H₃O⁺ : Pb + 2 H₃O⁺ → Pb²⁺ + H₂ + 2 H₂O. Il est avant H₂.
3. Le cuivre ne réduit pas H₃O⁺ : il est après H₂.
4. On sait aussi que le fer réduit Pb²⁺ : il est avant le plomb. On obtient Fe, Pb, H₂, Cu.

:::

::: piege
**Erreur : croire qu'un acide dilué attaque n'importe quel métal.** Seul un métal plus réducteur que H₂ cède ses électrons aux ions H₃O⁺. Le cuivre reste intact dans l'acide chlorhydrique dilué.
:::

::: propriete
Un métal qui dégage du dihydrogène avec un acide dilué à anion non oxydant est plus réducteur que H₂. Un métal bien décapé qui reste intact dans l'acide chlorhydrique dilué, même après une longue attente, est moins réducteur que H₂.
Cas limite : le plomb, placé avant H₂, résiste à l'acide sulfurique dilué, car un dépôt de sulfate de plomb le protège.
:::

::: verifie À toi : deux métaux inconnus
Le métal X, décapé, donne des bulles avec l'acide chlorhydrique dilué. Le métal Y, décapé, n'en donne pas, même après une longue attente. Ranger X, Y et H₂.

---

X réduit H₃O⁺ : il est avant H₂. Y ne le réduit pas : il est après H₂. On obtient X, H₂, Y.
:::

::: retenir
H₂ sépare les métaux attaqués par les acides dilués de ceux qui ne le sont pas.
:::

## 🗺️ La classification des métaux usuels

D'autres expériences du même type placent les métaux les plus courants.
Que peut-on lire sur cette grande ligne, et que ne garantit-elle pas ?

::: definition
**Passivation** — Protection d'un métal par une couche d'oxyde sur sa surface, qui empêche une réaction pourtant prévue par la classification.
:::

::: figure De Ca à Pb, les métaux sont avant H₂ ; Cu, Ag et Hg sont après
<svg viewBox="0 0 340 118"><title>Classification électrochimique des métaux usuels par rapport au dihydrogène</title>
<path d="M14 74 H312" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="324,74 312,68 312,80" fill="#0f172a"/>
<circle cx="18.0" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="18.0" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ca</text>
<circle cx="41.6" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="41.6" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Na</text>
<circle cx="65.2" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="65.2" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Mg</text>
<circle cx="88.8" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="88.8" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al</text>
<circle cx="112.4" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="112.4" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Mn</text>
<circle cx="136.0" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="136.0" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<circle cx="159.6" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="159.6" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<circle cx="183.2" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="183.2" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ni</text>
<circle cx="206.8" cy="74" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.3"/>
<text x="206.8" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Pb</text>
<circle cx="230.4" cy="74" r="4.5" fill="#d97706" stroke="#0f172a" stroke-width="1.3"/>
<text x="230.4" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂</text>
<circle cx="254.0" cy="74" r="4.5" fill="#94a3b8" stroke="#0f172a" stroke-width="1.3"/>
<text x="254.0" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<circle cx="277.6" cy="74" r="4.5" fill="#94a3b8" stroke="#0f172a" stroke-width="1.3"/>
<text x="277.6" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ag</text>
<circle cx="301.2" cy="74" r="4.5" fill="#94a3b8" stroke="#0f172a" stroke-width="1.3"/>
<text x="301.2" y="61" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Hg</text>
<path d="M10 40 H214" stroke="#0f6e56" stroke-width="2" fill="none"/>
<text x="112" y="30" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">attaqués par HCl dilué</text>
<path d="M250 40 H310" stroke="#b91c1c" stroke-width="2" fill="none"/>
<text x="280" y="30" text-anchor="middle" font-size="10" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">non attaqués</text>
<text x="170" y="106" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pouvoir réducteur décroissant</text>
</svg>
:::

La position de H₂ sur la figure coupe l'axe en deux familles : les métaux que l'acide chlorhydrique dilué peut attaquer et ceux qu'il n'attaque pas.

::: exemple Trois métaux à situer
1. Magnésium : Mg est avant H₂, il est attaqué avec dégagement de dihydrogène.
2. Argent : Ag est après H₂, il n'est pas attaqué.
3. Aluminium : Al est avant H₂. Pourtant une lame non décapée peut rester un moment sans bulles : sa couche d'oxyde la protège.
4. On décape la lame au papier émeri (ou on attend que l'acide détruise la couche) : le dégagement apparaît.

:::

::: piege
**Erreur : lire « avant H₂ » comme « réagit à coup sûr ».** La classification dit qu'une réaction est possible. La passivation peut la bloquer.
:::

::: propriete
Le pouvoir réducteur décroît dans l'ordre : Ca, Na, Mg, Al, Mn, Zn, Fe, Ni, Pb, H₂, Cu, Ag, Hg.
Cas limite : Ca et Na réagissent déjà avec l'eau. On ne les utilise donc pas pour déplacer un métal d'une solution aqueuse.
:::

::: verifie À toi : manganèse et mercure
Lequel des deux métaux, manganèse ou mercure, donne du dihydrogène avec l'acide chlorhydrique dilué ?

---

Le manganèse : il est avant H₂. Le mercure est après H₂, il ne réduit pas les ions H₃O⁺.
:::

::: retenir
Avant H₂ : attaque possible ; après H₂ : pas d'attaque par un acide dilué à anion non oxydant.
:::

## 🔮 Prévoir : métal et cation métallique

On dispose d'une plaque de zinc, d'une solution de sulfate de cuivre (II) et d'une solution de sulfate d'aluminium.
Dans laquelle de ces solutions la plaque va-t-elle réagir ?

::: figure Le zinc peut réduire les ions d'un métal placé après lui, pas ceux d'un métal placé avant
<svg viewBox="0 0 340 132"><title>Le zinc réduit les ions cuivre mais pas les ions aluminium</title>
<path d="M14 88 H312" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="324,88 312,82 312,94" fill="#0f172a"/>
<circle cx="60" cy="88" r="4.5" fill="#94a3b8" stroke="#0f172a" stroke-width="1.3"/>
<text x="60" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al</text>
<circle cx="170" cy="88" r="4.5" fill="#d97706" stroke="#0f172a" stroke-width="1.3"/>
<text x="170" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<circle cx="280" cy="88" r="4.5" fill="#94a3b8" stroke="#0f172a" stroke-width="1.3"/>
<text x="280" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<path d="M180 66 Q225 32 264 60" stroke="#0f6e56" stroke-width="2.2" fill="none"/>
<polygon points="268,65 257,62 265,53" fill="#0f6e56"/>
<text x="226" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺ : oui</text>
<path d="M160 66 Q115 32 76 60" stroke="#b91c1c" stroke-width="2.2" stroke-dasharray="5 4" fill="none"/>
<polygon points="72,65 83,62 75,53" fill="#b91c1c"/>
<text x="115" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al³⁺ : non</text>
<text x="170" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pouvoir réducteur décroissant</text>
</svg>
:::

La flèche pleine va du zinc vers un métal placé après lui ; la flèche en pointillés, vers un métal placé avant, ne correspond à aucune réaction.

::: exemple La plaque de zinc
1. Le cuivre est après le zinc : Zn réduit Cu²⁺.
2. On écrit Zn → Zn²⁺ + 2 e⁻ puis Cu²⁺ + 2 e⁻ → Cu (autant d'électrons cédés que captés).
3. Bilan : Zn + Cu²⁺ → Zn²⁺ + Cu. On observe un dépôt de cuivre et la couleur bleue s'atténue.
4. L'aluminium est avant le zinc : Zn ne réduit pas Al³⁺, rien ne se passe.

:::

::: piege
**Erreur : écrire la réaction dans le mauvais sens, comme 3 Zn + 2 Al³⁺ → 3 Zn²⁺ + 2 Al.** L'équation est bien équilibrée, mais elle n'a pas lieu : un métal ne réduit pas les ions d'un métal plus réducteur que lui.
:::

::: methode
(1) Placer les deux métaux. (2) Vérifier que le métal solide est avant celui de l'ion. (3) Écrire les deux demi-équations. (4) Égaliser les électrons et additionner.
Cas limite : Zn dans une solution d'ions Zn²⁺ réunit un seul couple : aucune transformation à attendre.
:::

::: verifie À toi : magnésium et nitrate d'argent
Un ruban de magnésium plonge dans une solution de nitrate d'argent. Écrire l'équation.

---

Mg est avant Ag : il réduit Ag⁺. Mg → Mg²⁺ + 2 e⁻ et, doublée, Ag⁺ + e⁻ → Ag. D'où Mg + 2 Ag⁺ → Mg²⁺ + 2 Ag, avec +2 de chaque côté.
:::

::: retenir
Un métal réduit les ions des métaux situés après lui sur la classification.
:::

## 🧪 Prévoir : métal et acide

On met de la poudre d'aluminium, puis de la poudre d'argent, dans de l'acide chlorhydrique dilué.
Que se passe-t-il, et avec quels coefficients l'écrire ?

::: exemple L'aluminium
1. Al est avant H₂ : il peut réagir. Ag est après H₂ : aucune réaction, aucune équation.
2. Al → Al³⁺ + 3 e⁻ et 2 H₃O⁺ + 2 e⁻ → H₂ + 2 H₂O.
3. On échange 6 électrons : on multiplie la première par 2 et la seconde par 3.
4. 2 Al + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂ + 6 H₂O. Charges : +6 de chaque côté.
5. Les coefficients donnent n(H₂) = 3 n(Al) / 2.

:::

::: piege
**Erreur : additionner sans égaliser les électrons, et écrire Al + 2 H₃O⁺ → Al³⁺ + H₂ + 2 H₂O.** Les charges valent +2 à gauche et +3 à droite : l'équation est fausse.
:::

::: methode
Vérifier que le métal est avant H₂, écrire les deux demi-équations, égaliser les électrons, puis contrôler les atomes et les charges. Les ions Cl⁻ ou SO₄²⁻ ne figurent pas dans le bilan.
Cas limite : avec un métal qui donne M²⁺, les électrons sont déjà égaux et un métal donne un H₂.
:::

::: verifie À toi : le nickel
Écrire l'équation de l'action de l'acide sulfurique dilué sur le nickel, qui forme Ni²⁺.

---

Ni est avant H₂. Il cède 2 électrons, captés par deux ions H₃O⁺ : Ni + 2 H₃O⁺ → Ni²⁺ + H₂ + 2 H₂O. L'ion SO₄²⁻ ne réagit pas.
:::

::: retenir
Métal avant H₂ : il peut donner son cation et du dihydrogène.
:::

## ⚖️ Faire le bilan : qui reste, qui disparaît ?

Une lame d'aluminium de 2,70 g plonge dans 100 mL de nitrate d'argent à 0,30 mol·L⁻¹. Un dépôt d'argent se forme.
Que restera-t-il de la lame et des ions à la fin ? Données : M(Al) = 27 et M(Ag) = 108 g·mol⁻¹.

::: definition
**Réactif limitant** — Réactif qui s'épuise le premier et arrête la réaction ; les autres sont en excès.
:::

::: exemple Aluminium et ions argent
1. L'équation est Al + 3 Ag⁺ → Al³⁺ + 3 Ag.
2. Quantités : n(Al) = 2,70 / 27 = 0,100 mol ; n(Ag⁺) = 0,30 × 0,100 = 0,030 mol.
3. On divise par les coefficients : 0,100 / 1 pour Al, 0,030 / 3 = 0,010 pour Ag⁺. Le plus petit désigne Ag⁺ : il est limitant, Al est en excès.
4. Al disparu : 0,010 mol, soit 0,27 g. Il reste 2,70 − 0,27 = 2,43 g d'aluminium.
5. Argent déposé : 0,030 × 108 = 3,24 g. Et [Al³⁺] = 0,010 / 0,100 = 0,10 mol·L⁻¹.

:::

::: piege
**Erreur : calculer avec le réactif en excès.** Partir des 0,100 mol d'aluminium donnerait 0,300 mol d'argent, alors que la solution n'en contient que 0,030 mol sous forme d'ions.
:::

::: methode
Écrire l'équation, calculer les quantités, diviser chacune par son coefficient, puis tout calculer à partir du limitant.
Cas limite : si la lame reste avec son dépôt, la balance mesure le métal restant plus le métal déposé.
:::

::: verifie À toi : fer et ions cuivre
On agite 1,12 g de poudre de fer dans 50 mL de sulfate de cuivre (II) à 0,20 mol·L⁻¹. Quelle masse de fer reste-t-il ? M(Fe) = 56 g·mol⁻¹.

---

Fe + Cu²⁺ → Fe²⁺ + Cu. n(Fe) = 0,020 mol et n(Cu²⁺) = 0,010 mol : Cu²⁺ est limitant. Il disparaît 0,010 mol de fer, soit 0,56 g ; il reste 1,12 − 0,56 = 0,56 g.
:::

::: retenir
Le réactif limitant fixe toutes les quantités formées.
:::

## 🧮 Analyser un mélange de métaux

Une poudre de 10,0 g contient de l'aluminium, du fer et du cuivre. Un excès d'acide chlorhydrique laisse 4,5 g de solide et dégage 4,48 L de gaz. On donne V_M = 22,4 L·mol⁻¹, M(Al) = 27 et M(Fe) = 56 g·mol⁻¹.
Combien y a-t-il de chaque métal ?

::: definition
**Composition centésimale massique** — Masse de chaque constituant pour 100 g de mélange : % = (masse du constituant / masse totale) × 100.
:::

::: exemple Aluminium, fer, cuivre
1. Seul le cuivre est après H₂ : le résidu est du cuivre, 4,5 g. Donc m(Al) + m(Fe) = 5,5 g.
2. 2 Al donnent 3 H₂, et Fe donne 1 H₂ : n(H₂) = 3 m(Al) / 54 + m(Fe) / 56.
3. n(H₂) = 4,48 / 22,4 = 0,200 mol, d'où m(Al) / 18 + m(Fe) / 56 = 0,200.
4. On remplace m(Fe) par 5,5 − m(Al) et on multiplie par 504 : 28 m(Al) + 9 (5,5 − m(Al)) = 100,8. Donc 19 m(Al) = 51,3 et m(Al) = 2,7 g.
5. m(Fe) = 2,8 g. Composition : 27 % d'aluminium, 28 % de fer, 45 % de cuivre, total 100 %.

:::

::: piege
**Erreur : attribuer du dihydrogène au cuivre.** Le cuivre est après H₂ : il ne réagit pas et ne compte que dans la masse du résidu.
:::

::: methode
Identifier le résidu, écrire une équation par métal attaqué, puis résoudre deux équations : la masse totale et la quantité de H₂.
Cas limite : ce calcul exige un excès d'acide ; sinon, une partie des métaux attaquables reste dans le résidu.
:::

::: verifie À toi : magnésium et cuivre
Une poudre de magnésium et de cuivre pèse 4,0 g. Un excès d'acide en tire 2,24 L de H₂ (V_M = 22,4 L·mol⁻¹, M(Mg) = 24 g·mol⁻¹). Donner le pourcentage de magnésium.

---

Seul le magnésium réagit, et un Mg donne un H₂ : n(Mg) = 2,24 / 22,4 = 0,100 mol, soit 2,4 g. Le pourcentage vaut 2,4 / 4,0 × 100 = 60 %.
:::

::: retenir
Résidu, gaz et masse totale suffisent pour trouver la composition.
:::

> 🏆 Quête accomplie : tu sais classer les métaux, prévoir leurs duels et les chiffrer. Prochaine étape : voir ces duels ronger le métal, avec la corrosion.
