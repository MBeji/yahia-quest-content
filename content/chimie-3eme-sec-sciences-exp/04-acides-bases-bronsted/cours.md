# ⚗️ Les acides et les bases de Brønsted — qui donne, qui reçoit l'ion hydrogène ?

> 💡 «Un acide donne, une base reçoit : derrière toutes les réactions acide base, il n'y a qu'un seul échange, celui d'un ion hydrogène.»

Un détartrant fait disparaître le calcaire, un déboucheur dissout les graisses : l'un contient un acide, l'autre une base. Huit notions te disent ce qu'ils ont en commun : les définitions d'Arrhenius puis de Brønsted, la réaction acide base, le rôle de l'eau, la façon de reconnaître une réaction acide base, les acides usuels, les bases usuelles et la préparation d'une solution. On suppose acquis la définition usuelle d'un acide et d'une base, le bleu de bromothymol (BBT, vert en milieu neutre, jaune en milieu acide, bleu en milieu basique), le test des ions chlorure au nitrate d'argent, la réaction d'oxydoréduction et la relation n = m / M.

## 🏛️ Arrhenius : une première définition, et ses limites

Un gaz d'ammoniac NH₃ approché d'un papier pH humide le fait bleuir : l'ammoniac se comporte comme une base. Pourtant sa formule ne contient aucun groupement hydroxyle OH, alors que celle de la soude NaOH en contient un.
Une définition qui exige OH peut-elle rendre compte de l'ammoniac ?

::: definition
**Acide et base selon Arrhenius** — Un acide est un corps composé qui s'ionise dans l'eau en libérant des ions hydrogène H⁺. Une base est un corps composé qui s'ionise dans l'eau en libérant des ions hydroxyde OH⁻.
Ces définitions ne valent que pour les solutions aqueuses.
:::

| Corps composé | Équation d'ionisation dans l'eau | Rôle selon Arrhenius |
| ------------- | -------------------------------- | -------------------- |
| HCl           | HCl → H⁺ + Cl⁻                   | acide                |
| HNO₃          | HNO₃ → H⁺ + NO₃⁻                 | acide                |
| NaOH          | NaOH → Na⁺ + OH⁻                 | base                 |
| Ca(OH)₂       | Ca(OH)₂ → Ca²⁺ + 2 OH⁻           | base                 |

Dans chaque ligne, le rôle se lit sur l'ion libéré : H⁺ pour un acide, OH⁻ pour une base.

::: exemple Ce que la définition d'Arrhenius ne sait pas classer
Observation : le gaz NH₃ bleuit un papier pH humide, et les ions NH₄⁺ et CO₃²⁻ peuvent jouer le rôle d'un acide ou d'une base.

1. Le papier pH bleuit en milieu basique : NH₃ a un comportement de base.
2. La formule NH₃ ne contient pas de groupement OH, or la définition d'Arrhenius réserve le rôle de base aux corps qui libèrent OH⁻ : NH₃ lui échappe.
3. NH₄⁺ et CO₃²⁻ sont des ions, alors que la définition ne parle que de corps composés, donc d'entités neutres : ils lui échappent aussi.
4. Enfin la définition est limitée aux solutions aqueuses. Brønsted a proposé en 1923 une définition indépendante du solvant : c'est l'objet des notions suivantes.

:::

::: piege
**Erreur : conclure que NH₃ n'est pas une base parce que sa formule ne contient pas OH.** L'idée tente, car NaOH et KOH, les bases qu'on rencontre d'abord, contiennent tous deux OH. Mais NH₃ bleuit bel et bien le papier pH humide : c'est une base, et c'est la définition d'Arrhenius qui est trop étroite.
:::

::: propriete
**Les limites de la définition d'Arrhenius.** Elle réserve les rôles d'acide et de base à des corps composés neutres, elle exige qu'une base libère OH⁻ et elle se limite aux solutions aqueuses.
Cas limite : elle reste exacte pour HCl ou NaOH. Elle n'est pas fausse, elle est incomplète.
:::

::: verifie À toi : l'ion carbonate
L'ion carbonate CO₃²⁻ se comporte comme une base. Donne deux raisons pour lesquelles la définition d'Arrhenius ne le classe pas parmi les bases.

---

CO₃²⁻ est un ion, alors que la définition ne parle que de corps composés neutres ; et sa formule ne contient pas de groupement OH, alors que la définition réserve le rôle de base à ce qui libère OH⁻.
:::

::: retenir
Selon Arrhenius, un acide libère H⁺ et une base libère OH⁻ dans l'eau ; cette définition est trop étroite (corps neutres, présence de OH, solutions aqueuses), d'où la définition de Brønsted.
:::

## 🔬 Brønsted : celui qui donne H⁺, celui qui le reçoit

Sous une hotte, on plonge un agitateur en verre dans de l'acide chlorhydrique concentré et un autre dans de l'ammoniac concentré. Quand on les rapproche, une fumée blanche épaisse apparaît, formée de chlorure d'ammonium NH₄Cl solide.
Cette réaction se produit entre gaz, sans solution ni ion OH⁻ à libérer : qu'est-ce qui passe de l'un à l'autre ?

::: definition
**Acide et base selon Brønsted** — Un acide est une entité chimique, chargée ou non, capable de libérer un ion hydrogène H⁺ au cours d'une réaction chimique.
Une base est une entité chimique, chargée ou non, capable de capter un ion hydrogène H⁺ au cours d'une réaction chimique.
:::

::: figure Deux agitateurs, l'un trempé dans le flacon HCl, l'autre dans le flacon NH₃ : rapprochés, ils produisent une fumée blanche
<svg viewBox="0 0 340 235"><title>Deux flacons, HCl et NH₃, et deux agitateurs en verre rapprochés au-dessus d'eux</title>
<rect x="36" y="150" width="68" height="60" fill="#e0f2fe" stroke="none"/>
<path d="M35 110 V203 Q35 211 43 211 H97 Q105 211 105 203 V110" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="236" y="150" width="68" height="60" fill="#e0f2fe" stroke="none"/>
<path d="M235 110 V203 Q235 211 243 211 H297 Q305 211 305 203 V110" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<path d="M50 190 L140 45" stroke="#475569" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M290 190 L200 45" stroke="#475569" stroke-width="4" stroke-linecap="round" fill="none"/>
<g fill="#ffffff" stroke="#94a3b8" stroke-width="1.5">
<circle cx="158" cy="44" r="9"/><circle cx="170" cy="33" r="11"/><circle cx="183" cy="45" r="9"/><circle cx="168" cy="55" r="8"/><circle cx="178" cy="26" r="7"/><circle cx="160" cy="28" r="6"/>
</g>
<text x="70" y="228" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl</text>
<text x="270" y="228" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NH₃</text>
<text x="170" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fumée blanche</text>
</svg>
:::

Sur la figure, la fumée blanche est le produit NH₄Cl : HCl et NH₃ ont donc réagi l'un avec l'autre. On l'exprime par deux demi-équations, qui décrivent le geste de chaque entité.

| Entité | Charge | Demi-équation | Rôle |
| ------ | ------ | ------------- | ---- |
| HCl | neutre | HCl → H⁺ + Cl⁻ | acide |
| NH₄⁺ | chargée | NH₄⁺ → H⁺ + NH₃ | acide |
| CH₃CO₂H | neutre | CH₃CO₂H → H⁺ + CH₃CO₂⁻ | acide |
| NH₃ | neutre | NH₃ + H⁺ → NH₄⁺ | base |
| OH⁻ | chargée | OH⁻ + H⁺ → H₂O | base |
| CH₃NH₂ | neutre | CH₃NH₂ + H⁺ → CH₃NH₃⁺ | base |

Dans le tableau, le rôle se lit sur le geste de la demi-équation : H⁺ à droite pour un acide, H⁺ à gauche pour une base.

::: exemple HCl et NH₃, puis NH₄⁺ et OH⁻
Observation : HCl et NH₃ forment NH₄Cl ; plus loin, NH₄⁺ et OH⁻ formeront NH₃ et H₂O.

1. HCl perd un ion H⁺ et devient Cl⁻ : HCl → H⁺ + Cl⁻. Il libère H⁺ : c'est un acide.
2. NH₃ fixe cet ion H⁺ sur le doublet libre de son atome d'azote et devient NH₄⁺ : NH₃ + H⁺ → NH₄⁺. Il capte H⁺ : c'est une base.
3. Avec des ions, le raisonnement est le même : NH₄⁺ → H⁺ + NH₃ libère H⁺ (acide, malgré sa charge) et OH⁻ + H⁺ → H₂O capte H⁺ (base, malgré sa charge).

:::

::: piege
**Erreur : croire qu'un acide est forcément une molécule neutre, et que NH₄⁺ ne peut pas être un acide.** On le croit parce que HCl et CH₃CO₂H, les premiers acides rencontrés, sont neutres. Mais la définition parle d'entités « chargées ou non » : NH₄⁺ libère H⁺, c'est donc un acide, et OH⁻ capte H⁺, c'est une base.
:::

::: propriete
**Reconnaître le rôle d'une entité.** Une entité est un acide si elle peut libérer H⁺ (AH → H⁺ + A⁻ pour un acide neutre), une base si elle peut capter H⁺ (B + H⁺ → BH⁺ pour une base neutre).
Cas limite : la charge ne décide de rien. NH₄⁺ (chargé) est un acide, HCl (neutre) est un acide ; OH⁻ (chargé) est une base, NH₃ (neutre) est une base.
:::

::: verifie À toi : HI et NO₂⁻
L'iodure d'hydrogène HI est un acide et l'ion nitrite NO₂⁻ capte H⁺ pour donner l'acide nitreux HNO₂. Écris la demi-équation de chacun.

---

HI libère H⁺ : HI → H⁺ + I⁻. NO₂⁻ capte H⁺ : NO₂⁻ + H⁺ → HNO₂. Le H⁺ est à droite de la flèche pour l'acide, à gauche pour la base.
:::

::: retenir
Un acide est une entité, chargée ou non, qui libère H⁺ ; une base est une entité, chargée ou non, qui capte H⁺ ; chaque geste s'écrit par une demi-équation.
:::

## 🔄 La réaction acide base : un transfert d'ion hydrogène

Dans la fumée blanche, HCl cède H⁺ et NH₃ le capte. Mais H⁺ ne voyage pas seul : une demi-équation, prise isolément, ne décrit aucune réaction.
Comment obtenir l'équation de la réaction elle-même, sans y laisser un ion H⁺ qui n'existe pas à l'état libre ?

::: definition
**Réaction acide base** — Réaction de transfert d'un ion hydrogène H⁺ d'un acide vers une base.
Un acide ne peut libérer H⁺ qu'en présence d'une base qui le capte, et une base ne peut le capter qu'en présence d'un acide qui le cède.
:::

::: figure L'ion H⁺ passe de HCl vers NH₃ : HCl, qui le cède, est l'acide, et NH₃, qui le capte, est la base
<svg viewBox="0 0 340 215"><title>Transfert d'un ion H⁺ de HCl vers NH₃</title>
<rect x="25" y="75" width="90" height="50" rx="8" fill="#fee2e2" stroke="#0f172a" stroke-width="1.6"/>
<rect x="225" y="75" width="90" height="50" rx="8" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/>
<text x="70" y="98" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl</text>
<text x="70" y="115" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">acide</text>
<text x="270" y="98" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NH₃</text>
<text x="270" y="115" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">base</text>
<path d="M70 75 Q170 5 262 70" stroke="#0f6e56" stroke-width="2.5" fill="none"/>
<polygon points="270,76 256,70 266,62" fill="#0f6e56"/>
<circle cx="170" cy="38" r="13" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/>
<text x="170" y="43" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H⁺</text>
<path d="M70 125 V158" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="70,168 63,156 77,156" fill="#0f172a"/>
<path d="M270 125 V158" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="270,168 263,156 277,156" fill="#0f172a"/>
<rect x="35" y="172" width="70" height="34" rx="8" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/>
<rect x="235" y="172" width="70" height="34" rx="8" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/>
<text x="70" y="195" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl⁻</text>
<text x="270" y="195" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">NH₄⁺</text>
</svg>
:::

La flèche portant H⁺ va du donneur vers le receveur : c'est le transfert que les deux demi-équations décrivent séparément.

::: exemple Deux réactions où le transfert est écrit pas à pas
Premier cas, HCl et NH₃, gaz qui forment la fumée blanche. Second cas, NH₄Cl et NaOH solides chauffés dans un tube : le gaz qui se dégage bleuit un papier pH humide, c'est le test de l'ion ammonium NH₄⁺.

1. HCl → H⁺ + Cl⁻ et NH₃ + H⁺ → NH₄⁺ : on additionne les deux, H⁺ apparaît des deux côtés et se simplifie. On obtient HCl + NH₃ → NH₄⁺ + Cl⁻.
2. Pour le tube chauffé, l'acide est NH₄⁺ et la base est OH⁻ : NH₄⁺ → H⁺ + NH₃ et OH⁻ + H⁺ → H₂O.
3. On additionne : NH₄⁺ + OH⁻ → NH₃ + H₂O. Le gaz NH₃ est celui qui bleuit le papier pH humide.
4. Vérification : 5 atomes d'hydrogène de chaque côté (4 + 1 contre 3 + 2) et une charge totale nulle de chaque côté (+1 − 1 = 0).

:::

::: piege
**Erreur : laisser un ion H⁺ dans l'équation, ou écrire une demi-équation seule comme si c'était la réaction.** On veut montrer l'ion H⁺ qui voyage, alors on le laisse dans l'équation. Mais H⁺ n'existe pas seul : l'ion cédé par l'acide est exactement celui que la base capte, il disparaît dans la somme et l'équation de la réaction n'en contient aucun.
:::

::: methode
**Écrire l'équation d'une réaction acide base.**

1. Repérer l'acide, qui cède H⁺, et la base, qui le capte.
2. Écrire la demi-équation de l'acide et celle de la base.
3. Les additionner membre à membre : les ions H⁺ transférés disparaissent.
4. Vérifier la conservation de chaque élément et des charges.

Cas limite : la vérification porte aussi sur les charges. HF + PO₄³⁻ → F⁻ + HPO₄²⁻ a une charge totale de −3 de chaque côté ; HF + PO₄³⁻ → F⁻ + HPO₄ ne serait pas équilibrée.
:::

::: verifie À toi : HBr et la méthylamine
Le bromure d'hydrogène HBr est un acide et la méthylamine CH₃NH₂ est une base. Écris l'équation de leur réaction en passant par les demi-équations.

---

HBr → H⁺ + Br⁻ et CH₃NH₂ + H⁺ → CH₃NH₃⁺. On additionne, H⁺ disparaît : HBr + CH₃NH₂ → Br⁻ + CH₃NH₃⁺. Vérification : 6 atomes d'hydrogène de chaque côté et une charge nulle de chaque côté.
:::

::: retenir
Une réaction acide base est un transfert de H⁺ de l'acide vers la base ; on l'écrit en additionnant les deux demi-équations, de sorte que H⁺ n'y figure pas.
:::

## 💧 Dans l'eau : l'ion hydronium, et l'eau qui change de rôle

Sous une hotte, on fait barboter du chlorure d'hydrogène gazeux dans de l'eau distillée. Une partie de la solution donne un précipité blanc qui noircit à la lumière avec le nitrate d'argent ; une autre fait virer le BBT du vert au jaune.
Le jaune du BBT annonce des ions hydrogène, mais H⁺ n'existe pas seul : où est-il, et quel rôle joue l'eau ?

::: definition
**Ion hydronium H₃O⁺** — Ion hydrogène solvaté : H⁺ fixé sur un doublet libre de l'atome d'oxygène d'une molécule d'eau.
Dans l'équation d'une réaction en solution aqueuse, H⁺ cédé à l'eau s'écrit H₃O⁺ ; dans une demi-équation, on garde H⁺.
:::

::: figure H⁺ se fixe sur le doublet libre de l'oxygène de la molécule d'eau (les points) et donne l'ion H₃O⁺
<svg viewBox="0 0 340 200"><title>Un ion H⁺ se fixe sur le doublet libre de l'oxygène d'une molécule d'eau</title>
<g stroke="#0f172a" stroke-width="2"><path d="M75 112 L42 148"/><path d="M75 112 L108 148"/><path d="M265 112 L232 148"/><path d="M265 112 L298 148"/><path d="M265 112 V158"/></g>
<circle cx="75" cy="112" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="42" cy="148" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="108" cy="148" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="265" cy="112" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="232" cy="148" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="298" cy="148" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="265" cy="165" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<g fill="#0f172a"><circle cx="60" cy="88" r="2.6"/><circle cx="68" cy="84" r="2.6"/><circle cx="82" cy="84" r="2.6"/><circle cx="90" cy="88" r="2.6"/><circle cx="255" cy="88" r="2.6"/><circle cx="263" cy="84" r="2.6"/></g>
<circle cx="150" cy="48" r="13" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/>
<text x="150" y="53" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H⁺</text>
<path d="M141 58 Q115 62 94 80" stroke="#0f6e56" stroke-width="2.5" fill="none"/>
<polygon points="88,86 94,73 101,82" fill="#0f6e56"/>
<path d="M150 118 H200" stroke="#0f172a" stroke-width="2.5" fill="none"/>
<polygon points="210,118 198,111 198,125" fill="#0f172a"/>
<text x="75" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂O</text>
<text x="265" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺</text>
</svg>
:::

Sur la figure, la capture de H⁺ par l'eau s'écrit H₂O + H⁺ → H₃O⁺ : l'eau y joue le rôle de base.

::: exemple HCl dans l'eau, puis NH₃ dans l'eau
Observation : la solution d'acide chlorhydrique donne le précipité de chlorure d'argent et fait jaunir le BBT.

1. Le précipité blanc qui noircit à la lumière est AgCl : la solution contient des ions Cl⁻, venus de HCl.
2. HCl cède H⁺ : HCl → H⁺ + Cl⁻ (acide). L'eau le capte : H₂O + H⁺ → H₃O⁺ (base). La somme est HCl + H₂O → H₃O⁺ + Cl⁻, et les ions H₃O⁺ expliquent le virage du BBT au jaune.
3. Avec l'ammoniac, le partenaire change : NH₃ capte H⁺ (NH₃ + H⁺ → NH₄⁺, base) et c'est l'eau qui le cède (H₂O → H⁺ + OH⁻, acide). La somme est NH₃ + H₂O ⇆ NH₄⁺ + OH⁻ ; la double flèche dit que la réaction est limitée, on y revient plus loin.

:::

::: piege
**Erreur : fixer à l'eau un rôle unique, simple solvant ou toujours base.** Avec HCl, l'eau capte H⁺ et l'on retient « l'eau est la base ». Mais avec NH₃ elle le cède : c'est son partenaire qui décide de son rôle.
:::

::: propriete
**L'eau, acide ou base selon le partenaire.** Face à un acide qui lui cède H⁺ (HCl, HNO₃, CH₃CO₂H), l'eau est une base et donne H₃O⁺. Face à une base qui lui prend H⁺ (NH₃), l'eau est un acide.
Cas limite : quand l'eau réagit avec un acide ou une base pour donner H₃O⁺ ou OH⁻, elle n'est pas un simple spectateur : elle participe au transfert.
:::

::: verifie À toi : l'acide nitrique dans l'eau
L'acide nitrique HNO₃ réagit avec l'eau. Écris les demi-équations, l'équation de la réaction, et dis quel est le rôle de l'eau.

---

HNO₃ → H⁺ + NO₃⁻ (acide) et H₂O + H⁺ → H₃O⁺ (l'eau capte H⁺ : elle est la base). En additionnant, H⁺ disparaît : HNO₃ + H₂O → H₃O⁺ + NO₃⁻.
:::

::: retenir
Dans l'eau, H⁺ se fixe sur une molécule d'eau et forme l'ion hydronium H₃O⁺ ; l'eau est une base face à un acide et un acide face à une base.
:::

## 🕵️ Reconnaître une réaction acide base

On met côte à côte quatre équations du laboratoire. Toutes sont équilibrées, toutes semblent « faire de la chimie » avec des acides, des ions ou des gaz. Mais une seule est une réaction acide base.
Comment la reconnaître sans la deviner ?

::: definition
**Trois grands types de réactions** — Une réaction acide base échange un ion hydrogène H⁺. Une réaction d'oxydoréduction échange des électrons. Une réaction de précipitation assemble des ions en un solide.
:::

| Type | Ce qui s'échange | Indice dans l'équation |
| ---- | ---------------- | ---------------------- |
| Acide base | un ion H⁺ | une entité retrouve à droite un H et une charge de moins (l'acide), une autre un H et une charge de plus (la base) |
| Oxydoréduction | des électrons | un corps simple (Mg, H₂, O₂, Cl₂) apparaît ou disparaît ; la combustion en fait partie |
| Précipitation | rien : des ions s'assemblent | un solide apparaît à partir d'ions (AgCl) |

Dans le tableau, les corps simples et les solides sont donc des indices, pas des preuves : c'est le test de l'ion H⁺ transféré qui tranche.

::: exemple Quatre réactions, trois types
Observation : Mg + 2 H₃O⁺ → Mg²⁺ + H₂ + 2 H₂O ; H₂S + OH⁻ → HS⁻ + H₂O ; Ag⁺ + Cl⁻ → AgCl ; CH₄ + 2 O₂ → CO₂ + 2 H₂O.

1. Dans H₂S + OH⁻ → HS⁻ + H₂O, H₂S devient HS⁻ (un H et une charge de moins) et OH⁻ devient H₂O (un H et une charge de plus) : H⁺ passe de H₂S à OH⁻, c'est une réaction acide base.
2. Dans Mg + 2 H₃O⁺ → Mg²⁺ + H₂ + 2 H₂O, H₃O⁺ devient bien H₂O, mais aucune entité ne gagne le H⁺ perdu : il finit dans H₂, par capture d'électrons. Le magnésium, corps simple, disparaît : c'est une oxydoréduction.
3. Dans Ag⁺ + Cl⁻ → AgCl, aucun H n'intervient et un solide apparaît à partir d'ions : c'est une précipitation.
4. Dans CH₄ + 2 O₂ → CO₂ + 2 H₂O, le dioxygène, corps simple, disparaît : c'est une combustion, donc une oxydoréduction.

:::

::: piege
**Erreur : conclure à une réaction acide base dès que H₃O⁺ figure parmi les réactifs.** On y est poussé parce que H₃O⁺ est un acide. Mais en présence d'un métal comme Mg, ce sont des électrons qui passent : H₃O⁺ les capte et devient H₂, sans qu'aucune base ne reçoive de H⁺. C'est le partenaire qui décide du type de réaction.
:::

::: methode
**Savoir si une équation est acide base.**

1. Chercher une entité qui retrouve à droite un H et une charge de moins : un acide possible.
2. Chercher une entité qui retrouve à droite un H et une charge de plus : la base qui reçoit ce H⁺.
3. Si les deux existent, c'est une réaction acide base. Sinon, regarder si un corps simple apparaît ou disparaît (oxydoréduction), ou si un solide se forme à partir d'ions (précipitation).

Cas limite : H₃O⁺ est un acide face à une base (NH₃ + H₃O⁺ → NH₄⁺ + H₂O) et un oxydant face à un métal (Mg + 2 H₃O⁺ → …).
:::

::: verifie À toi : deux réactions à classer
Classer NH₃ + H₃O⁺ → NH₄⁺ + H₂O et Zn + Cu²⁺ → Zn²⁺ + Cu.

---

Dans la première, H₃O⁺ perd un H et une charge pour donner H₂O, et NH₃ gagne un H et une charge pour donner NH₄⁺ : transfert de H⁺, réaction acide base. Dans la seconde, aucun H n'intervient, le zinc disparaît et le cuivre apparaît : ce sont des électrons qui passent, oxydoréduction.
:::

::: retenir
Une réaction acide base se reconnaît à un H⁺ qui passe d'une entité à une autre ; un corps simple ou un solide qui apparaît ou disparaît oriente vers l'oxydoréduction ou la précipitation.
:::

## 🧪 Les acides usuels en solution : HCl, HNO₃ et CH₃CO₂H

Un détartrant contient de l'acide chlorhydrique, de l'acide phosphorique H₃PO₄ ou de l'acide sulfamique NH₂SO₃H ; le vinaigre contient de l'acide éthanoïque, dit aussi acétique. Dans une solution d'acide chlorhydrique, on ne retrouve plus aucune molécule HCl.
Toutes les molécules d'un acide cèdent-elles leur H⁺ à l'eau ?

::: definition
**Électrolyte fort, électrolyte faible** — Un électrolyte fort est totalement ionisé dans l'eau : sa réaction avec l'eau est totale (flèche simple →). Un électrolyte faible est seulement partiellement ionisé : sa réaction est limitée (double flèche ⇆).
:::

| Acide | Réaction avec l'eau | Ionisation | Entités issues de l'acide |
| ----- | ------------------- | ---------- | ------------------------- |
| HCl | HCl + H₂O → H₃O⁺ + Cl⁻ | totale, électrolyte fort | H₃O⁺, Cl⁻ |
| HNO₃ | HNO₃ + H₂O → H₃O⁺ + NO₃⁻ | totale, électrolyte fort | H₃O⁺, NO₃⁻ |
| CH₃CO₂H | CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻ | partielle, électrolyte faible | H₃O⁺, CH₃CO₂⁻, CH₃CO₂H |

À ces entités s'ajoutent toujours les molécules d'eau et les ions OH⁻ de l'ionisation de l'eau ; on ne les écrit plus ci-dessous.

::: figure Schéma d'illustration, dont le nombre de particules est choisi pour l'image et où les molécules d'eau ne sont pas dessinées : dans HCl, seulement des ions ; dans CH₃CO₂H, des molécules côtoient quelques ions
<svg viewBox="0 0 340 250"><title>Particules dissoutes dans une solution d'acide chlorhydrique et dans une solution d'acide éthanoïque</title>
<text x="85" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">HCl</text>
<text x="255" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CH₃CO₂H</text>
<rect x="21" y="60" width="128" height="110" fill="#e0f2fe" stroke="none"/>
<path d="M20 30 V160 Q20 172 32 172 H138 Q150 172 150 160 V30" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="191" y="60" width="128" height="110" fill="#e0f2fe" stroke="none"/>
<path d="M190 30 V160 Q190 172 202 172 H308 Q320 172 320 160 V30" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<g stroke="#0f172a" stroke-width="1.2">
<circle cx="45" cy="90" r="9" fill="#fca5a5"/><circle cx="95" cy="75" r="9" fill="#fca5a5"/><circle cx="70" cy="140" r="9" fill="#fca5a5"/>
<circle cx="110" cy="115" r="9" fill="#86efac"/><circle cx="55" cy="120" r="9" fill="#86efac"/><circle cx="125" cy="150" r="9" fill="#86efac"/>
<circle cx="300" cy="135" r="9" fill="#fca5a5"/><circle cx="232" cy="95" r="9" fill="#fca5a5"/>
<circle cx="270" cy="90" r="9" fill="#c4b5fd"/><circle cx="213" cy="140" r="9" fill="#c4b5fd"/>
</g>
<g fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle"><text x="45" y="94">+</text><text x="95" y="79">+</text><text x="70" y="144">+</text><text x="110" y="119">−</text><text x="55" y="124">−</text><text x="125" y="154">−</text><text x="300" y="139">+</text><text x="232" y="99">+</text><text x="270" y="94">−</text><text x="213" y="144">−</text></g>
<g fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"><rect x="240" y="115" width="22" height="12" rx="4"/><rect x="200" y="70" width="22" height="12" rx="4"/><rect x="290" y="105" width="22" height="12" rx="4"/><rect x="255" y="145" width="22" height="12" rx="4"/><rect x="285" y="75" width="22" height="12" rx="4"/><rect x="215" y="112" width="22" height="12" rx="4"/></g>
<circle cx="24" cy="204" r="7" fill="#fca5a5" stroke="#0f172a" stroke-width="1.2"/><text x="36" y="208" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺</text>
<circle cx="100" cy="204" r="7" fill="#86efac" stroke="#0f172a" stroke-width="1.2"/><text x="112" y="208" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cl⁻</text>
<circle cx="170" cy="204" r="7" fill="#c4b5fd" stroke="#0f172a" stroke-width="1.2"/><text x="182" y="208" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CH₃CO₂⁻</text>
<rect x="14" y="224" width="20" height="11" rx="4" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="233" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">molécule CH₃CO₂H</text>
</svg>
:::

Sur la figure, les molécules grises du second bécher sont celles qui n'ont pas cédé leur H⁺ ; le premier bécher n'en contient aucune.

::: exemple La solution d'acide éthanoïque, puis celle d'acide chlorhydrique
Observation : le vinaigre fait jaunir le BBT, comme l'acide chlorhydrique.

1. CH₃CO₂H cède H⁺ à l'eau : CH₃CO₂H → H⁺ + CH₃CO₂⁻ et H₂O + H⁺ → H₃O⁺. L'acide est CH₃CO₂H, la base est l'eau.
2. La somme s'écrit CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻ : la réaction n'est pas totale, donc l'acide éthanoïque est un électrolyte faible.
3. La solution contient H₃O⁺, CH₃CO₂⁻ et aussi des molécules CH₃CO₂H qui n'ont pas réagi.
4. Pour HCl, la réaction est totale : HCl + H₂O → H₃O⁺ + Cl⁻. La solution contient H₃O⁺ et Cl⁻ en quantités égales, et plus aucune molécule HCl.

:::

::: piege
**Erreur : croire que, dans le vinaigre, toutes les molécules CH₃CO₂H sont ionisées.** On le croit parce que HCl, l'acide de référence, ne laisse aucune molécule. Mais la double flèche de l'équation dit l'inverse : l'ionisation est partielle, et la solution garde des molécules CH₃CO₂H à côté des ions.
:::

::: propriete
**Acides usuels.** HCl et HNO₃ sont des électrolytes forts : réaction totale, aucune molécule d'acide ne subsiste. CH₃CO₂H est un électrolyte faible : réaction limitée, molécules et ions coexistent.
Cas limite : dans les deux cas, la solution contient des ions H₃O⁺ ; la différence porte sur les molécules d'acide qui restent ou non.
:::

::: verifie À toi : lire une liste d'entités
Une solution aqueuse contient des ions H₃O⁺, des ions CH₃CO₂⁻ et des molécules CH₃CO₂H. L'acide dissous est-il un électrolyte fort ou faible ? Quelle équation traduit sa réaction avec l'eau ?

---

Des molécules CH₃CO₂H subsistent à côté des ions : la réaction n'est pas totale, c'est un électrolyte faible. L'équation s'écrit avec la double flèche : CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻.
:::

::: retenir
HCl et HNO₃ sont des acides forts totalement ionisés dans l'eau ; CH₃CO₂H est faible, sa solution garde des molécules à côté des ions H₃O⁺ et CH₃CO₂⁻.
:::

## 🧴 Les bases usuelles en solution : NaOH, KOH et NH₃

Les pastilles de soude d'un déboucheur de canalisations deviennent humides à l'air libre : on dit qu'elles sont déliquescentes, car elles fixent l'humidité de l'air. L'ammoniac, lui, est un gaz très soluble dans l'eau.
Qu'est-ce qui rend basiques ces deux solutions, alors que NH₃ ne contient pas OH ?

::: definition
**Bases usuelles** — L'hydroxyde de sodium NaOH (la soude) et l'hydroxyde de potassium KOH (la potasse) sont des solides blancs ioniques, électrolytes forts. L'ammoniac NH₃ est une base de Brønsted, électrolyte faible.
:::

| Base | Réaction avec l'eau | Ionisation | Entités issues de la base |
| ---- | ------------------- | ---------- | ------------------------- |
| NaOH (solide) | NaOH → Na⁺ + OH⁻ | totale, électrolyte fort | Na⁺, OH⁻ |
| KOH (solide) | KOH → K⁺ + OH⁻ | totale, électrolyte fort | K⁺, OH⁻ |
| NH₃ (gaz) | NH₃ + H₂O ⇆ NH₄⁺ + OH⁻ | partielle, électrolyte faible | NH₄⁺, OH⁻, NH₃ |

À ces entités s'ajoutent les molécules d'eau et les ions H₃O⁺ de l'ionisation de l'eau.

Dans NaOH et KOH, la base de Brønsted est l'ion OH⁻ déjà présent dans le solide ionique ; Na⁺ et K⁺ ne jouent aucun rôle acide base.

::: exemple Les entités d'une solution d'ammoniac, puis d'une solution de potasse
Observation : le gaz NH₃ se dissout très bien dans l'eau, et la solution est basique.

1. NH₃ capte un ion H⁺ de l'eau : NH₃ + H⁺ → NH₄⁺ (base). L'eau le cède : H₂O → H⁺ + OH⁻ (acide).
2. La somme s'écrit NH₃ + H₂O ⇆ NH₄⁺ + OH⁻. NH₃ est un électrolyte faible : la réaction n'est pas totale, donc des molécules NH₃ subsistent.
3. La solution d'ammoniac contient NH₄⁺, OH⁻ et NH₃.
4. Pour la potasse, le solide est déjà fait d'ions : KOH → K⁺ + OH⁻, sans réaction limitée. La solution contient K⁺ et OH⁻, et aucune entité KOH non dissociée.

:::

::: piege
**Erreur : écrire NaOH ⇆ Na⁺ + OH⁻ ou croire qu'il reste des « molécules NaOH » dans la solution de soude.** On l'imagine parce que NH₃, la base voisine, laisse des molécules. Mais NaOH est un solide ionique, électrolyte fort : tout ce qui est dissous est sous forme d'ions Na⁺ et OH⁻.
:::

::: propriete
**Bases usuelles.** NaOH et KOH sont des électrolytes forts : leur solution ne contient, en plus de l'eau, que le cation et OH⁻ (et aucune entité NaOH ou KOH). NH₃ est un électrolyte faible : sa solution contient NH₃, NH₄⁺ et OH⁻.
Cas limite : NH₃ est une base sans groupement OH. Ce qui fait la base, c'est la capture de H⁺, pas la présence de OH.
:::

> 🗡️ On dit souvent « soude », « ammoniac » ou « acide nitrique » pour la solution. Ce sont en toute rigueur les noms des solutés NaOH, NH₃ et HNO₃ : la solution se nomme « solution d'hydroxyde de sodium », « solution d'ammoniac », « solution d'acide nitrique ».

::: verifie À toi : soude et ammoniac
Une solution de soude et une solution d'ammoniac ont toutes deux été préparées à partir de leur soluté. Contiennent-elles encore des entités NaOH ? des molécules NH₃ ?

---

Aucune entité NaOH : le solide ionique est totalement dissocié, NaOH → Na⁺ + OH⁻, et il ne reste que Na⁺ et OH⁻. Des molécules NH₃ subsistent, car NH₃ + H₂O ⇆ NH₄⁺ + OH⁻ est une réaction limitée.
:::

::: retenir
NaOH et KOH sont des bases fortes qui libèrent OH⁻ ; NH₃ est une base faible de Brønsted, sans groupement OH, dont la solution contient NH₃, NH₄⁺ et OH⁻.
:::

## 🧮 Préparer une solution d'acide chlorhydrique : étiquette, quantité de matière, dilution

L'étiquette d'un flacon d'acide chlorhydrique commercial porte : d = 1,12 ; 25 % de HCl en masse ; M(HCl) = 36,5 g·mol⁻¹. Cette solution est obtenue en dissolvant du chlorure d'hydrogène gazeux dans l'eau.
Que valent ces nombres, quelle quantité de HCl contient un litre, et comment obtenir une solution moins concentrée ?

::: definition
**Étiquette d'une solution commerciale** — La densité d est le rapport de la masse volumique de la solution à celle de l'eau, 1,00 g·mL⁻¹ : elle n'a pas d'unité. Le pourcentage en masse est la masse de soluté contenue dans 100 g de solution.
Pour un vinaigre, le degré est la masse d'acide éthanoïque, en grammes, contenue dans 100 g de vinaigre.
:::

::: figure On verse le volume V₀ prélevé à la pipette dans la fiole jaugée de 1,00 L, puis on complète jusqu'au trait de jauge
<svg viewBox="0 0 340 250"><title>Pipette au-dessus d'une fiole jaugée de 1,00 L remplie jusqu'au trait de jauge</title>
<path d="M156 70 H184 V112 C240 124 246 205 212 226 H128 C94 205 100 124 156 112 Z" fill="#e0f2fe" stroke="none"/>
<path d="M156 30 V112 C100 124 94 205 128 226 H212 C246 205 240 124 184 112 V30" stroke="#0f172a" stroke-width="2" fill="none"/>
<path d="M150 70 H190" stroke="#0f6e56" stroke-width="2.5" fill="none"/>
<rect x="165" y="2" width="10" height="42" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/>
<path d="M165 44 L170 54 L175 44" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/>
<g stroke="#0f172a" stroke-width="1"><path d="M165 12 H170"/><path d="M165 22 H170"/><path d="M165 32 H170"/></g>
<text x="152" y="22" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V₀</text>
<text x="196" y="66" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">trait de jauge</text>
<text x="170" y="175" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,00 L</text>
</svg>
:::

Sur la figure, le volume V₀ est celui de solution commerciale ; la fiole fixe le volume final de 1,00 L. Pour que la dilution se passe sans projection, on met d'abord un peu d'eau distillée dans la fiole, puis l'acide, et on complète ensuite.

$$ n = C₀ × V₀ = C × V $$

La quantité de HCl prélevée est celle qui se retrouve dans la fiole : c'est ce que la formule traduit.

::: exemple De l'étiquette au gaz et à la dilution
Données de l'étiquette : d = 1,12 ; 25 % ; M(HCl) = 36,5 g·mol⁻¹ ; V_M = 24 L·mol⁻¹.

1. Masse de 1 L de solution : 1,12 g·mL⁻¹ × 1000 mL = 1120 g, car la densité multipliée par 1,00 g·mL⁻¹ donne la masse volumique.
2. Masse de HCl : 1120 × 25 / 100 = 280 g, car le pourcentage porte sur la masse de solution et non sur celle de HCl.
3. Quantité de HCl : n = 280 / 36,5 = 7,67 mol ; c'est la concentration C₀ = 7,67 mol·L⁻¹ de la solution, pour 1 L.
4. Volume de gaz nécessaire : V = 7,67 × 24 = 184 L ; ordre de grandeur : 7,7 × 24 ≈ 185 L ✓.
5. Pour 1,00 L à C = 0,10 mol·L⁻¹ : V₀ = 0,10 × 1,00 / 7,67 = 0,0130 L, soit 13,0 mL, car la quantité de HCl prélevée est celle de la fiole.

:::

::: piege
**Erreur : prendre la masse de la solution pour la masse de HCl.** Le premier résultat de l'étape 1, 1120 g, est le seul chiffre qu'on a en main, et on poursuit avec lui. Mais la solution n'est constituée de HCl qu'à 25 % : il faut passer par 1120 × 25 / 100 = 280 g avant de diviser par M.
:::

::: methode
**De l'étiquette à la quantité de matière.**

1. Masse de solution = d × 1,00 g·mL⁻¹ × volume.
2. Masse de soluté = masse de solution × pourcentage en masse.
3. Quantité de soluté n = masse / M, puis volume de gaz V = n × V_M pour un gaz.
4. Dilution : V₀ = C × V / C₀.

Cas limite : le volume final V est celui de la fiole jaugée. On ne mesure pas un volume d'eau à ajouter : on complète jusqu'au trait de jauge.
:::

> 🗡️ Un acide concentré se manipule avec blouse et lunettes de protection ; on ajoute des gants dès que la concentration dépasse 1 mol·L⁻¹.

::: verifie À toi : l'acide nitrique commercial
Une solution commerciale d'acide nitrique porte : d = 1,39 ; 65 % de HNO₃ en masse ; M(HNO₃) = 63 g·mol⁻¹. Quelle est sa concentration en mol·L⁻¹ ?

---

Un litre pèse 1,39 × 1000 = 1390 g, dont 1390 × 65 / 100 = 903,5 g de HNO₃ : le pourcentage porte sur la masse de solution. Alors n = 903,5 / 63 = 14,3 mol pour 1 L, donc C = 14,3 mol·L⁻¹.
:::

::: retenir
De l'étiquette à la quantité : masse de solution (d × 1,00 g·mL⁻¹ × V), masse de soluté (× pourcentage), n = m / M, V = n × V_M pour un gaz ; une dilution conserve la quantité : C₀ × V₀ = C × V.
:::

> 🏆 Tu sais désormais ce qu'est un acide et une base selon Brønsted, écrire une réaction acide base par ses demi-équations, reconnaître cette réaction parmi d'autres, dire ce que contiennent les solutions usuelles et préparer une solution à partir d'une étiquette. Au chapitre suivant, ces entités qui se donnent H⁺ se rangeront par deux.
