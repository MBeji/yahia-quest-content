# ⚗️ Les acides et les bases de Bronsted — à l'atelier comme à la maison

> 💡 «Détartrer, déboucher, adoucir une eau, fabriquer un engrais : derrière ces gestes de technicien, un ion très léger change de propriétaire.»

Un détartrant ronge le calcaire d'une chaudière, des cristaux de soude dégraissent des pièces, une résine prive une eau de ses ions. Huit notions permettent d'expliquer ces usages. On suppose acquis la définition usuelle d'un acide et d'une base, le bleu de bromothymol (BBT : jaune en milieu acide, vert en milieu neutre, bleu en milieu basique), le test des ions Cl⁻ au nitrate d'argent, les couples d'oxydoréduction et les relations n = m / M et n = V / V_M.

## 🏛️ La théorie d'Arrhenius et ce qu'elle laisse de côté

Pour dégraisser des pièces, un atelier emploie des cristaux de soude, du carbonate de sodium Na₂CO₃. Leur solution est nettement basique.
Or cette formule ne contient aucun groupement hydroxyle OH : une base doit-elle vraiment en porter un ?

::: definition
**Acide et base selon Arrhenius** — Un acide est un corps composé qui s'ionise dans l'eau avec formation d'ions hydrogène H⁺. Une base est un corps composé qui s'ionise dans l'eau avec formation d'ions hydroxyde OH⁻.
:::

| Ce que la théorie suppose           | Un cas qui lui échappe      |
| ----------------------------------- | --------------------------- |
| des corps composés, neutres         | l'ion ammonium NH₄⁺, acide  |
| une base qui porte le groupement OH | l'ammoniac NH₃, base        |
| des solutions dans l'eau            | une réaction entre deux gaz |

Chaque ligne du tableau désigne une limite différente : il faut savoir dire laquelle est en cause.

::: exemple Trois substances passées au crible
La chaux éteinte Ca(OH)₂, les cristaux de soude Na₂CO₃ et l'ion ammonium NH₄⁺ d'un engrais.

1. Ca(OH)₂ → Ca²⁺ + 2 OH⁻ : un corps composé qui libère OH⁻ dans l'eau, Arrhenius le classe bien parmi les bases.
2. Na₂CO₃ → 2 Na⁺ + CO₃²⁻ : aucun OH⁻ dans cette ionisation, alors que la solution est basique. C'est la limite du groupement OH.
3. NH₄⁺ est un ion et non un corps composé neutre : la définition ne permet même pas de l'examiner.

:::

::: piege
**Erreur : répondre que Na₂CO₃ ne peut pas être une base puisqu'il n'a pas de groupement OH.** L'idée tente, car la soude NaOH et la potasse KOH en portent un. Mais l'expérience commande : la solution bleuit le BBT. C'est la théorie qui est trop étroite.
:::

::: propriete
La théorie d'Arrhenius reste juste pour HCl ou NaOH dans l'eau, mais elle ne couvre ni les ions, ni les bases sans groupement OH, ni les réactions hors de l'eau. Elle est incomplète, pas fausse.
:::

::: verifie À toi : la méthylamine
La méthylamine CH₃NH₂ donne une solution basique. Quelle limite de la théorie d'Arrhenius cet exemple montre-t-il ?

---

La molécule CH₃NH₂ ne contient pas de groupement OH, alors que la théorie réserve le rôle de base aux corps qui en portent un. C'est pourtant bien une base.
:::

::: retenir
Arrhenius : acide → H⁺, base → OH⁻, pour des corps composés neutres dans l'eau ; NH₄⁺, NH₃ ou Na₂CO₃ montrent que c'est trop étroit.
:::

## 🔬 Bronsted : céder ou capter un ion H⁺

Un verre se grave au fluorure d'hydrogène HF, un engrais apporte des ions NH₄⁺, un dégraissant des ions CO₃²⁻. Molécules et ions réunis, sans OH obligatoire.
Quel critère unique permet de dire qui est acide et qui est base ?

En 1923, le chimiste danois Johannes Nicolaus Bronsted, né en 1879, propose ce critère, en même temps que Lowry.

::: definition
**Acide et base selon Bronsted** — On appelle acide toute entité chimique, molécule ou ion, qui peut libérer un ion hydrogène H⁺, et base toute entité, molécule ou ion, qui peut en capter un.
:::

$$ Acide : AH → H⁺ + A⁻ $$

$$ Base : B + H⁺ → BH⁺ $$

Ces écritures sont des **demi-équations** : elles montrent le geste d'une entité, mais ne sont pas des réactions, car H⁺ n'existe pas à l'état libre.

::: figure En cédant H⁺, une entité perd un atome H et une charge positive ; en le captant, elle gagne les deux
<svg viewBox="0 0 340 170"><title>Effet du départ ou de l'arrivée d'un ion H⁺ sur la formule et la charge</title>
<g fill="#e0f2fe" stroke="#0f172a" stroke-width="1.5"><rect x="20" y="62" width="110" height="46" rx="8"/><rect x="210" y="62" width="110" height="46" rx="8"/></g>
<g font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="75" y="91">NH₄⁺</text><text x="265" y="91">NH₃</text></g>
<g stroke="#0f6e56" stroke-width="2.5" fill="none"><path d="M90 58 Q170 10 242 52"/><path d="M250 112 Q170 160 98 118"/></g>
<g fill="#0f6e56"><polygon points="250,58 237,55 244,45"/><polygon points="90,112 103,115 96,125"/></g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="170" y="20">cède H⁺ (acide)</text><text x="170" y="163">capte H⁺ (base)</text></g>
</svg>
:::

Sur la figure, la flèche du haut correspond à NH₄⁺ → H⁺ + NH₃, celle du bas à NH₃ + H⁺ → NH₄⁺.

::: exemple Trouver ce que devient l'entité
On demande la demi-équation de H₃PO₄ (acide), de CO₃²⁻ (base) et de l'ion anilinium C₆H₅NH₃⁺ (acide).

1. H₃PO₄ cède un seul H⁺ : on retire un H et une charge +1, donc H₃PO₄ → H⁺ + H₂PO₄⁻.
2. CO₃²⁻ capte H⁺ : on ajoute un H et une charge +1, donc CO₃²⁻ + H⁺ → HCO₃⁻.
3. C₆H₅NH₃⁺ cède H⁺ : la charge passe de +1 à 0, donc C₆H₅NH₃⁺ → H⁺ + C₆H₅NH₂.

:::

::: piege
**Erreur : réserver le mot acide aux molécules neutres.** Les premiers acides rencontrés, HCl ou HNO₃, le sont. Mais la définition dit « molécule ou ion » : NH₄⁺ et C₆H₅NH₃⁺ cèdent H⁺, ce sont des acides.
:::

::: verifie À toi : l'ion sulfure
L'ion sulfure S²⁻ est une base. Écris sa demi-équation.

---

Une base capte H⁺ : on ajoute un H et une charge +1, ce qui donne S²⁻ + H⁺ → HS⁻.
:::

::: retenir
Acide : AH → H⁺ + A⁻ ; base : B + H⁺ → BH⁺ ; la charge de départ ne décide pas du rôle.
:::

## 🔄 La réaction acide base et son équation

Une usine d'engrais fait réagir de l'ammoniac NH₃ avec de l'acide sulfurique H₂SO₄ pour obtenir du sulfate d'ammonium.
Comment écrire l'équation alors que H₂SO₄ peut céder deux ions H⁺ et NH₃ en capter un seul ?

::: definition
**Réaction acide base** — Transfert d'ions hydrogène H⁺ d'un acide vers une base. Un acide ne cède H⁺ qu'en présence d'une base capable de le capter.
:::

**La fumée blanche.** Sous la hotte, deux tiges de verre mouillées, l'une d'acide chlorhydrique concentré, l'autre d'ammoniac concentré, sont mises côte à côte : une fumée blanche naît entre elles. Ce sont des grains de chlorure d'ammonium NH₄Cl, un solide ionique formé à partir des deux gaz. HCl → H⁺ + Cl⁻ et NH₃ + H⁺ → NH₄⁺ (H⁺ se fixe sur le doublet libre de l'azote), d'où NH₃ + HCl → NH₄Cl.

::: figure Les deux ions H⁺ cédés par une molécule H₂SO₄ sont captés par deux molécules NH₃
<svg viewBox="0 0 340 180"><title>Une molécule H₂SO₄ cède deux ions H⁺ à deux molécules NH₃</title>
<rect x="18" y="66" width="96" height="46" rx="8" fill="#fee2e2" stroke="#0f172a" stroke-width="1.5"/>
<g fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"><rect x="232" y="16" width="86" height="42" rx="8"/><rect x="232" y="120" width="86" height="42" rx="8"/></g>
<g font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="66" y="95">H₂SO₄</text><text x="275" y="43">NH₃</text><text x="275" y="147">NH₃</text></g>
<g stroke="#0f6e56" stroke-width="2.5" fill="none"><path d="M114 76 L220 40"/><path d="M114 102 L220 138"/></g>
<g fill="#0f6e56"><polygon points="230,37 218,35 222,47"/><polygon points="230,141 218,143 222,131"/></g>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="165" y="46">H⁺</text><text x="165" y="140">H⁺</text></g>
</svg>
:::

La figure compte le transfert : deux ions H⁺ partent, il faut donc deux receveurs.

::: exemple Le sulfate d'ammonium, demi-équation par demi-équation

1. L'acide cède en deux temps : H₂SO₄ → H⁺ + HSO₄⁻ puis HSO₄⁻ → H⁺ + SO₄²⁻, soit H₂SO₄ → 2 H⁺ + SO₄²⁻.
2. La base capte un seul ion : NH₃ + H⁺ → NH₄⁺. On la multiplie par 2 pour recevoir les deux ions.
3. On additionne, les 2 H⁺ se simplifient : H₂SO₄ + 2 NH₃ → 2 NH₄⁺ + SO₄²⁻.
4. Contrôle : 8 atomes H de chaque côté et une charge totale nulle (2 × (+1) − 2 = 0).

:::

::: piege
**Erreur : laisser un ion H⁺ dans l'équation finale, comme dans H₂SO₄ + NH₃ → NH₄⁺ + SO₄²⁻ + H⁺.** On veut garder la trace du second ion. Mais H⁺ n'existe pas seul : tout ion cédé doit être capté.
:::

::: methode
**Écrire l'équation d'une réaction acide base.**

1. Identifier l'acide et la base.
2. Écrire leurs demi-équations.
3. Multiplier pour que le nombre d'ions H⁺ cédés égale le nombre d'ions captés.
4. Additionner, simplifier H⁺, vérifier atomes et charges.

:::

::: verifie À toi : phénolate et acide éthanoïque
L'ion phénolate C₆H₅O⁻ (base) réagit avec l'acide éthanoïque CH₃CO₂H. Écris l'équation.

---

CH₃CO₂H → H⁺ + CH₃CO₂⁻ et C₆H₅O⁻ + H⁺ → C₆H₅OH. La somme, sans H⁺, est C₆H₅O⁻ + CH₃CO₂H → C₆H₅OH + CH₃CO₂⁻.
:::

::: retenir
Réaction acide base : H⁺ passe de l'acide à la base ; on égalise les H⁺ puis on additionne, comme dans H₂SO₄ + 2 NH₃ → 2 NH₄⁺ + SO₄²⁻.
:::

## 🕵️ Reconnaître une réaction acide base

La synthèse industrielle de l'ammoniac s'écrit N₂ + 3 H₂ → 2 NH₃. Elle produit une base, et l'hydrogène change de partenaire.
Est-ce pour autant une réaction acide base ?

::: definition
**Critère de reconnaissance** — Une équation traduit une réaction acide base si un réactif cède un ion H⁺ et qu'un autre réactif le capte.
:::

::: figure Trois questions à poser à une équation, dans cet ordre
<svg viewBox="0 0 340 200"><title>Tri d'une réaction : transfert de H⁺, sinon transfert d'électrons, sinon solide formé à partir d'ions</title>
<g fill="#e0f2fe" stroke="#0f172a" stroke-width="1.5"><rect x="14" y="12" width="150" height="34" rx="8"/><rect x="14" y="82" width="150" height="34" rx="8"/><rect x="14" y="152" width="150" height="34" rx="8"/></g>
<g fill="#dcfce7" stroke="#0f172a" stroke-width="1.5"><rect x="206" y="12" width="124" height="34" rx="8"/><rect x="206" y="82" width="124" height="34" rx="8"/><rect x="206" y="152" width="124" height="34" rx="8"/></g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="89" y="34">H⁺ transféré ?</text><text x="89" y="104">électrons échangés ?</text><text x="89" y="174">ions → solide ?</text><text x="268" y="34">acide base</text><text x="268" y="104">redox</text><text x="268" y="174">précipitation</text></g>
<g stroke="#0f172a" stroke-width="2" fill="none"><path d="M164 29 H198"/><path d="M164 99 H198"/><path d="M164 169 H198"/><path d="M89 46 V74"/><path d="M89 116 V144"/></g>
<g fill="#0f172a"><polygon points="206,29 196,23 196,35"/><polygon points="206,99 196,93 196,105"/><polygon points="206,169 196,163 196,175"/><polygon points="89,82 83,72 95,72"/><polygon points="89,152 83,142 95,142"/></g>
<g font-size="11" fill="#0f172a"><text x="172" y="22">oui</text><text x="172" y="92">oui</text><text x="172" y="162">oui</text><text x="96" y="66">non</text><text x="96" y="136">non</text></g>
</svg>
:::

La figure place le test de l'ion H⁺ en premier : la présence d'atomes H dans l'équation ne suffit pas.

::: exemple Trois équations d'un laboratoire industriel

1. NH₄⁺ + OH⁻ → NH₃ + H₂O (NH₄Cl chauffé avec de la soude) : NH₄⁺ perd H⁺, OH⁻ le gagne. Acide base ; le gaz NH₃ bleuit un papier pH humide.
2. N₂ + 3 H₂ → 2 NH₃ : deux corps simples disparaissent, aucun réactif ne cède d'ion H⁺. C'est une oxydoréduction.
3. Ag⁺ + Cl⁻ → AgCl : aucun H, des ions forment un solide. C'est une précipitation.

:::

::: piege
**Erreur : conclure à une réaction acide base parce que des atomes H passent d'une espèce à une autre.** Dans 4 HCl + O₂ → 2 H₂O + 2 Cl₂, HCl perd bien son hydrogène, mais le dioxygène disparaît et le dichlore apparaît : ce sont des électrons qui sont échangés.
:::

::: verifie À toi : la combustion du propane
C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O est-elle une réaction acide base ?

---

Non : O₂ est consommé et aucun ion H⁺ ne passe d'un réactif à l'autre. Brûler un gaz est une oxydoréduction.
:::

::: retenir
Le seul critère est le transfert d'un ion H⁺ : NH₄⁺ + OH⁻ → NH₃ + H₂O le montre, N₂ + 3 H₂ → 2 NH₃ non.
:::

## 💧 L'eau et l'ion hydronium

On fait barboter du chlorure d'hydrogène gazeux dans de l'eau distillée : la solution fait jaunir le BBT et précipite avec le nitrate d'argent.
La molécule HCl a cédé H⁺, mais à qui ?

::: definition
**Ion hydronium H₃O⁺** — C'est la forme que prend H⁺ dans l'eau : une molécule H₂O le retient par une liaison covalente, grâce à un doublet libre de son oxygène. On dit que l'ion hydrogène est solvaté.
:::

::: figure La même molécule d'eau peut gagner un ion H⁺ ou en perdre un
<svg viewBox="0 0 340 140"><title>L'eau donne H₃O⁺ en captant H⁺ et OH⁻ en le cédant</title>
<g stroke="#0f172a" stroke-width="1.5"><rect x="132" y="48" width="76" height="44" rx="8" fill="#e0f2fe"/><rect x="12" y="48" width="70" height="44" rx="8" fill="#fee2e2"/><rect x="258" y="48" width="70" height="44" rx="8" fill="#dbeafe"/></g>
<g font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="170" y="76">H₂O</text><text x="47" y="76">H₃O⁺</text><text x="293" y="76">OH⁻</text></g>
<g stroke="#0f6e56" stroke-width="2.5" fill="none"><path d="M132 70 H92"/><path d="M208 70 H248"/></g>
<g fill="#0f6e56"><polygon points="84,70 96,63 96,77"/><polygon points="256,70 244,63 244,77"/></g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="108" y="38">capte H⁺</text><text x="232" y="38">cède H⁺</text><text x="108" y="115">rôle : base</text><text x="232" y="115">rôle : acide</text></g>
</svg>
:::

Vers la gauche de la figure, H₂O + H⁺ → H₃O⁺ ; vers la droite, H₂O → H⁺ + OH⁻.

::: exemple Acide nitrique, puis ion éthanoate, dans l'eau

1. HNO₃ cède H⁺ à l'eau : HNO₃ + H₂O → H₃O⁺ + NO₃⁻. L'eau capte H⁺ : elle est la base.
2. L'ion éthanoate CH₃CO₂⁻ capte H⁺ : il est la base, l'eau doit donc le céder.
3. CH₃CO₂⁻ + H₂O ⇆ CH₃CO₂H + OH⁻ : ici l'eau est l'acide ; la double flèche signale une réaction non totale.

:::

::: piege
**Erreur : attribuer à l'eau un rôle fixe, « elle est toujours la base ».** Avec HCl ou HNO₃ c'est vrai, et on généralise. Face à NH₃ ou à CH₃CO₂⁻, elle cède H⁺ : le partenaire décide.
:::

::: verifie À toi : l'ammoniac dans l'eau
Écris l'équation entre NH₃ et l'eau, et donne le rôle de l'eau.

---

NH₃ capte H⁺, donc l'eau le cède : NH₃ + H₂O ⇆ NH₄⁺ + OH⁻. L'eau est l'acide ; la double flèche indique une réaction non totale.
:::

::: retenir
H₂O + H⁺ → H₃O⁺ (eau base) et H₂O → H⁺ + OH⁻ (eau acide) : le partenaire fixe le rôle.
:::

## 🧪 Solutions usuelles : électrolytes forts et faibles

Sur les étagères : acide chlorhydrique, acide nitrique, vinaigre, soude, potasse, ammoniac.
Le soluté qu'on a dissous est-il encore présent dans la solution ?

::: definition
**Électrolyte fort, électrolyte faible** — Le soluté est un électrolyte fort si toutes ses molécules ou entités se changent en ions dans l'eau (on écrit →), faible si une partie seulement le fait (on écrit ⇆).
:::

| Soluté           | Équation dans l'eau            | Entités venues du soluté |
| ---------------- | ------------------------------ | ------------------------ |
| HCl (fort)       | HCl + H₂O → H₃O⁺ + Cl⁻         | H₃O⁺, Cl⁻                |
| HNO₃ (fort)      | HNO₃ + H₂O → H₃O⁺ + NO₃⁻       | H₃O⁺, NO₃⁻               |
| CH₃CO₂H (faible) | CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻ | H₃O⁺, CH₃CO₂⁻, CH₃CO₂H   |
| NaOH (fort)      | NaOH → Na⁺ + OH⁻               | Na⁺, OH⁻                 |
| KOH (fort)       | KOH → K⁺ + OH⁻                 | K⁺, OH⁻                  |
| NH₃ (faible)     | NH₃ + H₂O ⇆ NH₄⁺ + OH⁻         | NH₄⁺, OH⁻, NH₃           |

S'ajoutent toujours les molécules d'eau et les ions de l'eau : une solution acide contient aussi un peu d'ions OH⁻, une solution basique un peu d'ions H₃O⁺.

::: exemple Deux dissolutions de 0,020 mol, pour 1,0 L de solution
La quantité de NH₄⁺ de l'étape 2 est une valeur d'illustration.

1. HNO₃, fort : tout réagit, n(NO₃⁻) = 0,020 mol et il reste 0 molécule HNO₃.
2. NH₃, faible : on trouve n(NH₄⁺) = 6 × 10⁻⁴ mol seulement.
3. L'azote se conserve : n(NH₃ restant) = 0,020 − 0,0006 = 0,0194 mol, l'essentiel du soluté.

:::

::: piege
**Erreur : imaginer des entités NaOH encore entières dans la solution de soude.** NH₃, autre base, laisse bien des molécules. Mais NaOH est un solide ionique et un électrolyte fort : il est totalement dissocié.
:::

::: verifie À toi : la potasse
Que reste-t-il de KOH dans une solution de potasse ?

---

Rien sous cette forme : KOH est un électrolyte fort, KOH → K⁺ + OH⁻. La solution contient K⁺, OH⁻, de l'eau et très peu de H₃O⁺.
:::

> 🗡️ En toute rigueur, « ammoniac », « soude » ou « acide nitrique » nomment le soluté ; on dit « solution d'ammoniac », « solution d'hydroxyde de sodium ».

::: retenir
Fort : ionisation totale (→), comme HCl, HNO₃, NaOH, KOH ; faible : partielle (⇆), comme CH₃CO₂H et NH₃.
:::

## 🏷️ Produits du commerce et de l'industrie

Un flacon d'ammoniaque de laboratoire porte « 25 % ; d = 0,903 ».
Quelle quantité d'ammoniac se cache dans un litre ?

| Produit ou aliment            | Substance acide ou basique                                    |
| ----------------------------- | ------------------------------------------------------------- |
| détartrant                    | acide chlorhydrique, phosphorique H₃PO₄ ou sulfamique NH₂SO₃H |
| déboucheur, nettoyant de four | hydroxyde de sodium NaOH                                      |
| lessive                       | ions carbonate CO₃²⁻, tripolyphosphate                        |
| levure chimique               | hydrogénocarbonate de sodium NaHCO₃                           |
| vinaigre                      | acide éthanoïque CH₃CO₂H                                      |
| agrumes                       | acides citrique et ascorbique                                 |
| pommes                        | acide malique                                                 |
| boisson au cola               | acide phosphorique                                            |

::: definition
**Lire une étiquette** — La densité d donne la masse volumique : d × 1,00 kg·L⁻¹. Le pourcentage en masse est la masse de soluté pour 100 g de solution. Le degré d'un vinaigre est la masse d'acide éthanoïque, en g, pour 100 g de vinaigre.
:::

::: exemple Le flacon d'ammoniaque (M(NH₃) = 17 g·mol⁻¹, V_M = 24 L·mol⁻¹)

1. 1 L de solution pèse 0,903 × 1000 = 903 g, d'après la densité.
2. Il contient 903 × 25 / 100 = 226 g de NH₃ : le pourcentage porte sur la solution.
3. n = 226 / 17 = 13,3 mol.
4. Ce gaz occupait 13,3 × 24 ≈ 319 L avant d'être dissous.

:::

::: piege
**Erreur : diviser la masse de la solution par la masse molaire du soluté.** 903 / 17 donnerait 53 mol. Seuls 25 % de ces 903 g sont de l'ammoniac.
:::

> 🗡️ Acides et bases concentrés attaquent la peau et les yeux : blouse et lunettes, et des gants au-delà de 1 mol·L⁻¹.

::: verifie À toi : une lessive de soude
Étiquette : 30 % de NaOH, d = 1,33, M = 40 g·mol⁻¹. Calculer la quantité de NaOH dans 1 L.

---

1 L pèse 1330 g, dont 30 %, soit 399 g de NaOH : n = 399 / 40 ≈ 10,0 mol.
:::

::: retenir
m(soluté) = d × 1000 g × pourcentage / 100 pour 1 L, puis n = m / M.
:::

## 🚰 Adoucir et déminéraliser une eau avec des résines

Une eau riche en ions Ca²⁺ et Mg²⁺ est dite **dure** : elle fait mal mousser le savon et entartre les canalisations.
Comment retirer ces ions sans distiller l'eau ?

::: definition
**Résine échangeuse d'ions** — Matière formée de très grosses molécules portant des groupements ionisables, en petits grains. Une résine cationique (R-SO₃⁻) échange des cations, une résine anionique (R-N(CH₃)₃⁺) échange des anions.
:::

**Adoucir** : sur une résine chargée d'ions sodium, 2 (R-SO₃⁻ Na⁺) + Ca²⁺ → (R-SO₃⁻)₂Ca²⁺ + 2 Na⁺. Une solution concentrée de NaCl produit la réaction inverse et régénère la résine.

**Déminéraliser** : l'eau, notée avec ses ions M⁺ et X⁻, traverse deux résines.

$$ R-SO₃H + M⁺ + H₂O → R-SO₃⁻ M⁺ + H₃O⁺ $$

$$ R-N(CH₃)₃⁺ OH⁻ + X⁻ → R-N(CH₃)₃⁺ X⁻ + OH⁻ $$

::: figure La première colonne remplace les cations M⁺ par H₃O⁺, la seconde remplace les anions X⁻ par OH⁻
<svg viewBox="0 0 360 190"><title>Deux colonnes de résine en série pour déminéraliser une eau</title>
<g stroke="#0f172a" stroke-width="1.5"><rect x="75" y="30" width="58" height="110" rx="10" fill="#fde68a"/><rect x="197" y="30" width="86" height="110" rx="10" fill="#dbeafe"/></g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="104" y="80">R-SO₃H</text><text x="240" y="76">R-N(CH₃)₃⁺</text><text x="240" y="94">OH⁻</text><text x="36" y="76">M⁺, X⁻</text><text x="165" y="76">H₃O⁺, X⁻</text><text x="321" y="76">eau pure</text><text x="104" y="163">cationique</text><text x="240" y="163">anionique</text></g>
<g stroke="#0f6e56" stroke-width="2.5" fill="none"><path d="M8 90 H66"/><path d="M135 90 H188"/><path d="M285 90 H344"/></g>
<g fill="#0f6e56"><polygon points="74,90 63,84 63,96"/><polygon points="196,90 185,84 185,96"/><polygon points="352,90 341,84 341,96"/></g>
</svg>
:::

Sur la figure, la deuxième colonne libère OH⁻, qui réagit avec H₃O⁺ : H₃O⁺ + OH⁻ → 2 H₂O, une réaction acide base.

::: exemple Les ions libérés par un adoucisseur
5,0 L d'une eau à 3,0 × 10⁻³ mol·L⁻¹ d'ions Ca²⁺ traversent la résine sodique.

1. n(Ca²⁺) = 3,0 × 10⁻³ × 5,0 = 0,015 mol.
2. La résine reste neutre : un Ca²⁺ fixé fait partir deux Na⁺.
3. n(Na⁺) libérés = 2 × 0,015 = 0,030 mol : l'eau est adoucie, pas déminéralisée.

:::

::: piege
**Erreur : échanger un ion Ca²⁺ contre un seul ion Na⁺.** On raisonne « un pour un ». Mais les charges se conservent : une charge +2 fixée libère deux charges +1.
:::

::: verifie À toi : le magnésium
Écris l'échange entre la résine sodique et les ions Mg²⁺.

---

Comme Ca²⁺, Mg²⁺ porte deux charges : 2 (R-SO₃⁻ Na⁺) + Mg²⁺ → (R-SO₃⁻)₂Mg²⁺ + 2 Na⁺.
:::

::: retenir
Adoucir : Ca²⁺ contre 2 Na⁺ ; déminéraliser : cations contre H₃O⁺, anions contre OH⁻, puis H₃O⁺ + OH⁻ → 2 H₂O.
:::

> 🏆 Tu sais nommer l'acide et la base d'une réaction, lire une étiquette et suivre un ion à travers une résine. Au chapitre suivant, acides et bases se rangeront en couples.
