# ⚡ Électrolyse — le courant qui force les réactions

> 💡 «Ce qu'une réaction refuse de faire seule, un générateur peut l'imposer, électron par électron.»

Au chapitre précédent, la pile Daniell produisait un courant grâce à une réaction spontanée. L'électrolyse fait l'inverse : un générateur fournit l'énergie électrique qui force une réaction à se produire contre son sens naturel. Huit notions te mènent de la réaction imposée jusqu'aux usines d'affinage, en passant par les calculs de masse, de volume, de durée et de concentration. On suppose acquis : les demi-équations d'un couple redox et, pour la quantité de matière n_S d'une espèce S, n_S = m / M, n_S = V / V_M (V_M = 24 L·mol⁻¹) et n_S = C × V ; la lettre n seule désignera le nombre d'électrons d'une demi-équation.

## 🔄 Réaction spontanée, réaction imposée : l'électrolyse

Dans un bécher, on verse de la poudre de cuivre et une dizaine de millilitres d'eau de brome, solution jaune de dibrome Br₂. Peu à peu, le jaune disparaît, une teinte bleue apparaît et le cuivre diminue : il s'est formé des ions Cu²⁺ et Br⁻.
Peut-on faire le chemin inverse : partir d'une solution bleue de bromure de cuivre (II) et récupérer du cuivre métallique et du dibrome ?

::: definition
Une réaction est **spontanée** si elle se produit d'elle-même dès que les réactifs sont mis en présence, sans intervention extérieure : Cu + Br₂ → Cu²⁺ + 2 Br⁻ en est une.
Une réaction est **imposée** si elle ne se produit que grâce à un apport continu d'énergie.
L'**électrolyse** est une transformation réalisée par passage du courant : c'est une réaction imposée. Le récipient où elle a lieu est l'**électrolyseur**.
:::

::: exemple Électrolyse d'une solution de bromure de cuivre (II)
Données : tube en U rempli de CuBr₂ à 1,0 mol·L⁻¹ ; deux électrodes de graphite reliées à un générateur de tension continue réglable ; manipulation sous la hotte, car le dibrome est toxique.

1. On augmente lentement la tension U appliquée aux électrodes : au-dessous d'environ 0,8 V, l'ampèremètre indique un courant nul et rien ne change, car l'énergie fournie ne suffit pas.
2. Un peu au-dessus de cette **tension minimale**, un courant passe : un dépôt rouge de cuivre couvre l'électrode reliée au pôle −, et la solution jaunit près de l'électrode reliée au pôle +, où du dibrome se forme.
3. Le bilan observé est Cu²⁺ + 2 Br⁻ → Cu + Br₂ : c'est la réaction inverse de la réaction spontanée du bécher.
4. On ouvre l'interrupteur : le dépôt cesse aussitôt de grossir. La réaction n'avance que pendant que le générateur fournit de l'énergie : elle est imposée.

:::

::: piege
**Erreur : croire que le générateur se contente d'« amorcer » l'électrolyse, qui continuerait ensuite seule.** On le pense parce qu'une allumette suffit à lancer une combustion. Mais dès qu'on ouvre l'interrupteur, le dépôt de cuivre s'arrête : l'énergie électrique doit être fournie en continu, pendant toute la durée de l'électrolyse.
:::

::: propriete
**Électrolyse et réaction spontanée.** L'électrolyse d'une solution comme CuBr₂ impose, grâce à l'énergie électrique d'un générateur de tension continue, la réaction inverse d'une réaction spontanée. Dans une pile, c'est le contraire : la réaction spontanée fournit l'énergie électrique.
Cas limite : tant que la tension appliquée reste inférieure à la tension minimale (environ 0,8 V pour CuBr₂ à 1,0 mol·L⁻¹), aucun courant ne passe et aucune transformation n'a lieu.
:::

::: verifie À toi : le zinc et les ions cuivre (II)
Une lame de zinc plongée dans une solution de sulfate de cuivre (II) se recouvre spontanément de cuivre : Zn + Cu²⁺ → Zn²⁺ + Cu. Quelle réaction une électrolyse peut-elle imposer à partir des produits, et que se passe-t-il si l'on coupe le courant ?

---

L'électrolyse peut imposer la réaction inverse de la réaction spontanée : Zn²⁺ + Cu → Zn + Cu²⁺. Elle n'avance que grâce à l'apport continu d'énergie électrique : si l'on coupe le courant, elle s'arrête aussitôt.
:::

::: retenir
Une électrolyse est une réaction imposée : elle n'avance que grâce à l'énergie électrique fournie en continu par un générateur, et elle peut forcer la réaction inverse d'une réaction spontanée.
:::

## 🧭 Anode et cathode : où se font l'oxydation et la réduction

Dans le tube en U, le cuivre apparaît toujours du côté du pôle − et le dibrome du côté du pôle +. Pourtant, aucun électron ne traverse la solution.
Comment le courant passe-t-il dans l'électrolyseur, et que se passe-t-il exactement à chaque électrode ?

::: definition
Au cours d'une électrolyse, l'électrode reliée au **pôle positif** du générateur est l'**anode** : elle est le siège d'une **oxydation**. L'électrode reliée au **pôle négatif** est la **cathode** : elle est le siège d'une **réduction**.
Dans les fils, le courant est dû à un déplacement d'électrons ; dans la solution, il est dû à la migration des ions. Les **cations** (ions positifs) migrent vers la cathode, les **anions** (ions négatifs) vers l'anode.
:::

::: figure Électrolyse d'une solution de bromure de cuivre (II) : les électrons quittent l'anode par les fils, tandis que les ions Cu²⁺ et Br⁻ migrent en sens opposés dans la solution
<svg viewBox="0 0 360 280"><title>Électrolyseur relié à un générateur : sens des électrons, du courant et des ions</title>
<rect x="150" y="12" width="60" height="34" rx="3" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="160" y="35" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text>
<text x="180" y="35" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">G</text>
<text x="200" y="35" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−</text>
<path d="M150 29 L80 29 L80 82" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M210 29 L280 29 L280 82" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<polygon points="41,122 319,122 319,229 41,229" fill="#dbeafe" stroke="none" stroke-width="1"/>
<path d="M40 92 L40 230 L320 230 L320 92" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="72" y="82" width="16" height="118" rx="0" fill="#475569" stroke="#0f172a" stroke-width="1.4"/>
<rect x="272" y="82" width="16" height="118" rx="0" fill="#475569" stroke="#0f172a" stroke-width="1.4"/>
<path d="M66 74 L66 49" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="66,41 61,50 71,50" fill="#0f6e56" stroke="none" stroke-width="1"/>
<text x="58" y="66" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<path d="M294 44 L294 69" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="294,77 289,68 299,68" fill="#0f6e56" stroke="none" stroke-width="1"/>
<text x="302" y="66" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<path d="M135 19 L106 19" stroke="#0f172a" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="98,19 107,14 107,24" fill="#0f172a" stroke="none" stroke-width="1"/>
<text x="120" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text>
<path d="M255 19 L226 19" stroke="#0f172a" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="218,19 227,14 227,24" fill="#0f172a" stroke="none" stroke-width="1"/>
<text x="240" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text>
<path d="M140 160 L241 160" stroke="#0f172a" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="250,160 241,155 241,165" fill="#0f172a" stroke="none" stroke-width="1"/>
<text x="190" y="152" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺</text>
<path d="M220 200 L119 200" stroke="#0f172a" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="110,200 119,195 119,205" fill="#0f172a" stroke="none" stroke-width="1"/>
<text x="170" y="192" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Br⁻</text>
<text x="180" y="222" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">solution de CuBr₂</text>
<text x="80" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">anode (+)</text>
<text x="80" y="267" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">oxydation</text>
<text x="280" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cathode (−)</text>
<text x="280" y="267" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">réduction</text>
</svg>
:::

Sur la figure, les électrons e⁻ sortent de l'anode, traversent le générateur G et arrivent à la cathode ; le courant I circule en sens opposé : il entre dans l'électrolyseur par l'anode et en sort par la cathode. Dans la solution, les ions Cu²⁺ se déplacent dans le sens du courant, vers la cathode, et les ions Br⁻ en sens inverse, vers l'anode.

::: exemple Écrire ce qui se passe à chaque électrode
Données : solution de bromure de cuivre (II), électrodes de graphite ; du cuivre se dépose et du dibrome se forme.

1. La solution contient les ions Cu²⁺ et Br⁻, issus de la dissociation CuBr₂ → Cu²⁺ + 2 Br⁻.
2. À la cathode, reliée au pôle −, les électrons apportés par le générateur sont captés par les ions Cu²⁺ : Cu²⁺ + 2 e⁻ → Cu. Un gain d'électrons est une réduction.
3. À l'anode, reliée au pôle +, les ions Br⁻ cèdent des électrons, qui partent dans les fils : 2 Br⁻ → Br₂ + 2 e⁻. Une perte d'électrons est une oxydation.
4. Les 2 électrons libérés à l'anode égalent les 2 électrons captés à la cathode ; on additionne : Cu²⁺ + 2 Br⁻ → Cu + Br₂. Les couples mis en jeu sont Cu²⁺/Cu et Br₂/Br⁻.

:::

::: piege
**Erreur : croire que chaque électrode attire les ions de son signe, et envoyer les ions Cu²⁺ vers l'anode.** On le fait en associant « positif » à « positif ». Mais des charges de signes contraires s'attirent : la cathode (−) attire les cations, l'anode (+) attire les anions. Le nom le rappelle : les **cat**ions vont à la **cat**hode.
:::

::: methode
**Écrire les réactions aux électrodes d'une électrolyse.**

1. Repérer les pôles : l'anode est reliée au +, la cathode au −.
2. À la cathode, écrire la réduction de l'espèce qui y réagit, électrons parmi les réactifs ; dans ce chapitre, c'est un cation métallique : Mⁿ⁺ + n e⁻ → M.
3. À l'anode, écrire l'oxydation de l'espèce que l'observation désigne, électrons parmi les produits : un anion, le métal de l'anode ou l'eau.
4. Égaliser les électrons, additionner, puis vérifier la conservation des atomes et des charges.

Cas limite : les électrons ne traversent jamais la solution ; dans les fils, ils vont de l'anode vers la cathode en passant par le générateur. Attention au changement par rapport à la pile : la cathode y était la borne +, ici elle est reliée au pôle − du générateur. Ce qui ne change jamais : cathode = réduction, anode = oxydation.

:::

::: verifie À toi : le bromure de zinc
On électrolyse une solution de bromure de zinc ZnBr₂ entre deux électrodes de graphite : du zinc se dépose sur une électrode, du dibrome se forme sur l'autre. Nomme chaque électrode, écris sa demi-équation et l'équation bilan.

---

Le zinc se forme par réduction, donc à la cathode, reliée au pôle − : Zn²⁺ + 2 e⁻ → Zn. Le dibrome se forme par oxydation, donc à l'anode, reliée au pôle + : 2 Br⁻ → Br₂ + 2 e⁻. Les électrons s'égalisent (2 de chaque côté) : Zn²⁺ + 2 Br⁻ → Zn + Br₂. Les ions Zn²⁺ migrent vers la cathode, les ions Br⁻ vers l'anode.
:::

::: retenir
Anode : reliée au pôle +, siège d'une oxydation, les anions y migrent. Cathode : reliée au pôle −, siège d'une réduction, les cations y migrent.
:::

## 🪙 Électrolyse à anode soluble : le métal change d'électrode

Dans une cuve, on verse une solution de sulfate de cuivre (II) à 0,1 mol·L⁻¹ acidifiée par de l'acide sulfurique. On relie une plaque de graphite au pôle − et un fil de cuivre très fin au pôle +, sous 6 V environ. Quelques minutes plus tard, le fil s'est aminci, la plaque s'est couverte de cuivre, et le bleu de la solution n'a pas changé.
Pourquoi l'anode s'use-t-elle, et pourquoi la couleur reste-t-elle la même ?

::: definition
Une électrolyse est dite **à anode soluble** lorsque l'anode, faite du même métal M que les cations Mⁿ⁺ de la solution, s'oxyde et passe en solution : l'anode est **attaquable**, elle est rongée au cours de l'électrolyse.
:::

| moment                 | anode (fil de cuivre) | cathode (graphite)   | solution     |
| ---------------------- | --------------------- | -------------------- | ------------ |
| au début               | fil intact            | plaque grise         | bleue        |
| après quelques minutes | amincie               | recouverte de cuivre | du même bleu |

Le tableau rassemble les trois observations ; l'exemple les traduit en demi-équations.

::: exemple Du fil aminci au bleu inchangé

1. L'anode s'amincit : ses atomes de cuivre passent en solution, Cu → Cu²⁺ + 2 e⁻. C'est une oxydation, à l'électrode reliée au pôle +.
2. La cathode s'épaissit : les ions Cu²⁺ y sont réduits, Cu²⁺ + 2 e⁻ → Cu.
3. Le bilan s'écrit Cu²⁺ + Cu (anode) → Cu (cathode) + Cu²⁺ : les mêmes espèces figurent des deux côtés.
4. Chaque demi-équation échange 2 électrons : pour chaque ion Cu²⁺ réduit à la cathode, un ion Cu²⁺ est produit à l'anode. La concentration en ions Cu²⁺ reste constante, donc le bleu ne change pas. Tout se passe comme si le cuivre était transporté de l'anode vers la cathode.

:::

::: piege
**Erreur : affirmer que la solution s'appauvrit en ions Cu²⁺, puisque la cathode en consomme.** On le pense en ne regardant que la cathode. Mais l'anode en fournit exactement autant, car les deux demi-équations échangent le même nombre d'électrons : avec une anode soluble, la concentration en ions métalliques ne change pas.
:::

::: propriete
**Électrolyse à anode soluble d'un métal M.** À l'anode : M → Mⁿ⁺ + n e⁻ ; à la cathode : Mⁿ⁺ + n e⁻ → M ; bilan : Mⁿ⁺ + M (anode) → M (cathode) + Mⁿ⁺. La concentration en ions Mⁿ⁺ reste constante et le métal est transporté de l'anode vers la cathode.
Cas limite : si l'électrolyse dure assez longtemps, l'anode peut disparaître complètement.
:::

::: verifie À toi : une anode en fer
Une anode en fer et une cathode en graphite plongent dans une solution de sulfate de fer (II) FeSO₄. Écris les demi-équations et l'équation bilan. Que deviennent la masse de l'anode et la concentration en ions Fe²⁺ ?

---

L'anode est faite du métal des cations : c'est une anode soluble. À l'anode : Fe → Fe²⁺ + 2 e⁻ ; à la cathode : Fe²⁺ + 2 e⁻ → Fe ; bilan : Fe²⁺ + Fe (anode) → Fe (cathode) + Fe²⁺. La masse de l'anode diminue, car son fer passe en solution, et la concentration en ions Fe²⁺ reste constante, car chaque ion réduit à la cathode est remplacé par un ion formé à l'anode.
:::

::: retenir
Avec une anode soluble du métal M, ce métal passe de l'anode à la cathode et la concentration en ions Mⁿ⁺ reste constante.
:::

## 🧱 Électrolyse à électrodes inattaquables

Deux électrodes de graphite plongent dans une solution de chlorure d'étain (II) SnCl₂ à 0,1 mol·L⁻¹, sous une tension d'environ 1,7 V. Un solide gris se forme sur une électrode, un gaz se dégage sur l'autre, et quelques gouttes d'encre versées près de celle-ci se décolorent.
Quelles espèces réagissent, puisque ni l'une ni l'autre électrode ne s'use ?

::: definition
Une électrolyse est dite **à électrodes inattaquables** lorsque les électrodes (en graphite par exemple) ne subissent aucune transformation chimique : seules les espèces présentes dans la solution réagissent.
:::

::: exemple Électrolyse d'une solution de chlorure d'étain (II)

1. Le solide gris est de l'étain, formé à la cathode par réduction : Sn²⁺ + 2 e⁻ → Sn.
2. Le gaz qui décolore l'encre est du dichlore, formé à l'anode par oxydation : 2 Cl⁻ → Cl₂ + 2 e⁻.
3. Les électrons s'égalisent, 2 de chaque côté ; on additionne : Sn²⁺ + 2 Cl⁻ → Sn + Cl₂.
4. Les ions Sn²⁺ et Cl⁻ sont consommés sans être régénérés : la concentration de la solution diminue au cours de l'électrolyse.

:::

::: exemple Quand c'est l'eau qui s'oxyde à l'anode
Données : solution de sulfate de nickel (II) NiSO₄, électrodes de graphite ; du nickel se dépose à la cathode et l'énoncé signale un dégagement de dioxygène à l'anode.

1. À la cathode : Ni²⁺ + 2 e⁻ → Ni.
2. Le dioxygène provient de l'oxydation de l'eau : 6 H₂O → O₂ + 4 H₃O⁺ + 4 e⁻. Contrôle : 6 atomes O et 12 atomes H de chaque côté, charge nulle à gauche et 4 − 4 = 0 à droite ✓.
3. L'anode libère 4 électrons quand la cathode en capte 2 : on multiplie la demi-équation du nickel par 2, puis on additionne : 2 Ni²⁺ + 6 H₂O → 2 Ni + O₂ + 4 H₃O⁺.
4. La solution s'appauvrit en ions Ni²⁺ et s'acidifie, car des ions H₃O⁺ se forment.

:::

::: piege
**Erreur : écrire à l'anode 2 Cl⁻ + 2 e⁻ → Cl₂.** On le fait en recopiant la forme de la demi-équation de la cathode, où les électrons sont parmi les réactifs. Mais les charges ne seraient pas conservées (−4 à gauche, 0 à droite) : pour devenir une molécule neutre, deux ions Cl⁻ doivent perdre deux électrons. À l'anode, l'oxydation place les électrons parmi les produits : 2 Cl⁻ → Cl₂ + 2 e⁻.
:::

::: propriete
**Électrolyse à électrodes inattaquables.** Les électrodes ne réagissent pas : une espèce de la solution est réduite à la cathode, une autre est oxydée à l'anode, et la solution s'appauvrit en ions qui réagissent.
Cas limite : quand l'énoncé indique un dégagement de dioxygène à l'anode, c'est l'eau qui s'oxyde, 6 H₂O → O₂ + 4 H₃O⁺ + 4 e⁻. Et si l'on augmente beaucoup la tension, on obtient aussi du dioxygène à l'anode et du dihydrogène à la cathode, issus de l'électrolyse de l'eau.
:::

::: verifie À toi : le sulfate de cuivre (II) sur graphite
On électrolyse une solution de sulfate de cuivre (II) entre deux électrodes de graphite : du cuivre se dépose à la cathode et du dioxygène se dégage à l'anode. Écris l'équation bilan. Le bleu de la solution change-t-il ?

---

Cathode : Cu²⁺ + 2 e⁻ → Cu ; anode : 6 H₂O → O₂ + 4 H₃O⁺ + 4 e⁻. On multiplie la demi-équation du cuivre par 2 pour égaliser les 4 électrons : 2 Cu²⁺ + 6 H₂O → 2 Cu + O₂ + 4 H₃O⁺. Les électrodes étant inattaquables, aucun ion Cu²⁺ n'est régénéré : la solution s'appauvrit et son bleu pâlit, contrairement à l'électrolyse à anode de cuivre.
:::

::: retenir
Avec des électrodes inattaquables, seules les espèces de la solution réagissent (des ions, ou l'eau qui donne du dioxygène à l'anode), et la solution s'appauvrit.
:::

## 🔢 Quantité d'électricité et constante de Faraday

Une électrolyse à anode soluble de sulfate de cuivre (II) fonctionne sous un courant constant de 0,50 A pendant 20 min. Le cuivre déposé est trop peu abondant pour être pesé facilement.
Peut-on prévoir sa masse avec un simple ampèremètre et un chronomètre ?

::: definition
La **quantité d'électricité** Q qui traverse l'électrolyseur, sous un courant constant d'intensité I pendant une durée t, est Q = I × t, avec Q en coulombs (C), I en ampères (A) et t en secondes (s).
La charge d'une mole d'électrons, en valeur absolue, est la **constante de Faraday** : F = N_A × e = 6,023 × 10²³ × 1,602 × 10⁻¹⁹ ≈ 96 500 C·mol⁻¹, où N_A est le nombre d'Avogadro et e la charge élémentaire.
:::

::: exemple La masse de cuivre déposée

1. t = 20 min = 1 200 s, car Q = I × t demande des secondes ; Q = 0,50 × 1 200 = 600 C.
2. Quantité d'électrons : n(e⁻) = Q / F = 600 / 96 500 = 6,22 × 10⁻³ mol, car chaque mole d'électrons porte 96 500 C.
3. La demi-équation Cu²⁺ + 2 e⁻ → Cu demande 2 mol d'électrons par mole de cuivre : n(Cu) = n(e⁻) / 2 = 3,11 × 10⁻³ mol.
4. m(Cu) = n(Cu) × M(Cu) = 3,11 × 10⁻³ × 63,5 = 0,197 g.

:::

::: piege
**Erreur : calculer Q avec la durée en minutes.** On le fait parce que l'énoncé donne « 20 min ». On trouverait Q = 0,50 × 20 = 10 C et m = 0,00329 g, soixante fois trop peu. Le coulomb est un ampère multiplié par une seconde : on convertit d'abord t en secondes.
:::

::: propriete
**Quantité de matière formée ou consommée à une électrode.**

$$ n_S = Q / (n × F) = I × t / (n × F) $$

n_S est la quantité de matière de l'espèce S formée ou consommée, n le nombre d'électrons échangés par entité S dans sa demi-équation ; la masse correspondante est m = n_S × M_S.
Cas limite : pour l'argent, Ag⁺ + e⁻ → Ag, n = 1 et n_Ag = Q / F. On ne divise par 2F que si la demi-équation échange 2 électrons.
:::

::: verifie À toi : un dépôt de nickel
Une électrolyse à anode de nickel dépose du nickel (Ni²⁺ + 2 e⁻ → Ni) sous 2,0 A pendant 25 min. Quelle masse de nickel se dépose ? M(Ni) = 58,7 g·mol⁻¹.

---

On convertit d'abord la durée : t = 25 × 60 = 1 500 s, d'où Q = 2,0 × 1 500 = 3 000 C. La demi-équation échange 2 électrons, donc n(Ni) = Q / (2F) = 3 000 / (2 × 96 500) = 1,554 × 10⁻² mol, et m = 1,554 × 10⁻² × 58,7 = 0,912 g.
:::

::: retenir
Q = I × t, avec t en secondes, et une électrode forme ou consomme n_S = Q / (n × F) moles, n étant le nombre d'électrons de sa demi-équation.
:::

## 🧪 Exploiter la relation : gaz, durée, intensité, épaisseur

On électrolyse une solution de chlorure d'étain (II) entre deux électrodes de graphite, sous 1,50 A pendant 40 min. Le chimiste veut connaître à la fois la masse d'étain déposée et le volume de dichlore recueilli (V_M = 24 L·mol⁻¹).
Les deux électrodes sont parcourues par le même courant : comment passer d'une électrode à l'autre ?

::: exemple Masse d'étain et volume de dichlore
Données : I = 1,50 A ; t = 40 min ; M(Sn) = 118,7 g·mol⁻¹ ; V_M = 24 L·mol⁻¹.

1. t = 2 400 s, donc Q = 1,50 × 2 400 = 3 600 C.
2. n(e⁻) = 3 600 / 96 500 = 3,73 × 10⁻² mol : ces électrons sont captés à la cathode, et autant sont libérés à l'anode, car le circuit ne crée ni ne détruit d'électrons.
3. Cathode, Sn²⁺ + 2 e⁻ → Sn : n(Sn) = Q / (2F) = 1,865 × 10⁻² mol, d'où m(Sn) = 1,865 × 10⁻² × 118,7 = 2,21 g.
4. Anode, 2 Cl⁻ → Cl₂ + 2 e⁻ : n(Cl₂) = Q / (2F) = 1,865 × 10⁻² mol, d'où V(Cl₂) = 1,865 × 10⁻² × 24 = 0,448 L.

:::

::: piege
**Erreur : diviser par 2F pour le dioxygène, comme pour le dichlore.** On le fait par habitude des ions métalliques 2+. Mais la demi-équation 6 H₂O → O₂ + 4 H₃O⁺ + 4 e⁻ libère 4 électrons par molécule de O₂ : n(O₂) = Q / (4F). Diviser par 2F donnerait un volume deux fois trop grand.
:::

::: methode
**Exploiter n_S = Q / (n × F).**

1. Écrire la demi-équation de chaque électrode et y lire n.
2. Calculer Q = I × t, le même pour les deux électrodes, puis n_S = Q / (n × F) pour chaque espèce.
3. Convertir : m = n_S × M pour un solide, V = n_S × V_M pour un gaz.
4. Sens inverse : à partir d'une masse voulue m (donnée, ou calculée par m = ρ × S × e pour une couche d'épaisseur e sur une surface S), on calcule Q = n × F × m / M, puis t = Q / I ou I = Q / t.

Cas limite : pour le dioxygène, n = 4. À quantité d'électricité égale, on obtient deux fois moins de moles de O₂ que de moles de nickel, pour lequel n = 2.

:::

::: verifie À toi : nickel et dioxygène
Une électrolyse de sulfate de nickel (II) entre électrodes de graphite dépose du nickel à la cathode et dégage du dioxygène à l'anode, sous 1,93 A pendant 50 min. Calcule la masse de nickel et le volume de dioxygène. M(Ni) = 58,7 g·mol⁻¹ ; V_M = 24 L·mol⁻¹.

---

t = 3 000 s, Q = 1,93 × 3 000 = 5 790 C, n(e⁻) = 5 790 / 96 500 = 0,0600 mol. Le nickel capte 2 électrons par atome : n(Ni) = 0,0300 mol, m = 0,0300 × 58,7 = 1,76 g. Le dioxygène en libère 4 par molécule : n(O₂) = 0,0600 / 4 = 0,0150 mol, V = 0,0150 × 24 = 0,360 L.
:::

::: retenir
Le même Q traverse les deux électrodes : n_S = Q / (n × F) pour chacune, avec n = 2 pour Cu, Ni, Sn ou Cl₂, n = 1 pour Ag, n = 4 pour O₂.
:::

## 📉 La concentration de la solution au cours de l'électrolyse

On électrolyse 200 mL de sulfate de cuivre (II) à 0,100 mol·L⁻¹ entre deux électrodes de graphite (cuivre à la cathode, dioxygène à l'anode), sous 0,80 A pendant 30 min. Le bleu a pâli.
De combien la concentration en ions Cu²⁺ a-t-elle diminué, et que se serait-il passé avec une anode en cuivre ?

::: exemple La nouvelle concentration en ions Cu²⁺
Données : V = 200 mL ; C = 0,100 mol·L⁻¹ ; I = 0,80 A ; t = 30 min ; on suppose le volume de la solution constant.

1. Quantité initiale : n_i(Cu²⁺) = 0,100 × 0,200 = 2,00 × 10⁻² mol, car n_S = C × V avec V en litres.
2. Q = 0,80 × 1 800 = 1 440 C ; ions réduits : n(Cu²⁺) = Q / (2F) = 1 440 / 193 000 = 7,46 × 10⁻³ mol.
3. Les électrodes sont inattaquables : ces ions ne sont pas remplacés. Il en reste 2,00 × 10⁻² − 7,46 × 10⁻³ = 1,254 × 10⁻² mol.
4. [Cu²⁺] = 1,254 × 10⁻² / 0,200 = 6,27 × 10⁻² mol·L⁻¹. Avec une anode en cuivre, elle serait restée égale à 0,100 mol·L⁻¹.

:::

::: piege
**Erreur : donner comme concentration finale celle des ions consommés, 7,46 × 10⁻³ / 0,200 = 3,73 × 10⁻² mol·L⁻¹.** On le fait parce que n(Cu²⁺) = Q / (2F) est la seule quantité que donne la relation. Mais la question porte sur les ions qui restent : on soustrait d'abord la quantité réduite à la quantité initiale, puis on divise par le volume.
:::

::: propriete
**Concentration finale en ions Mⁿ⁺.** Avec des électrodes inattaquables, à volume constant :

$$ [Mⁿ⁺]_f = (C_i × V − Q / (n × F)) / V $$

Avec une anode soluble du métal M, la concentration en ions Mⁿ⁺ ne change pas.
Cas limite : la quantité de métal déposée ne peut pas dépasser la quantité d'ions présente au départ ; avec 2,00 × 10⁻² mol d'ions Cu²⁺, on ne déposera jamais plus de 2,00 × 10⁻² × 63,5 = 1,27 g de cuivre, quelle que soit la durée.
:::

::: verifie À toi : les deux ions du chlorure d'étain (II)
On électrolyse 100 mL de SnCl₂ à 0,10 mol·L⁻¹ entre électrodes de graphite (étain et dichlore), sous 1,0 A pendant 965 s. Quelles sont les concentrations finales en ions Sn²⁺ et Cl⁻ ?

---

Q = 1,0 × 965 = 965 C, d'où n(Sn²⁺) réduits = 965 / (2 × 96 500) = 5,0 × 10⁻³ mol ; il en restait 1,0 × 10⁻² mol, il en reste 5,0 × 10⁻³ mol, soit [Sn²⁺] = 0,050 mol·L⁻¹. À l'anode, 2 Cl⁻ → Cl₂ + 2 e⁻ consomme 2 ions par paire d'électrons : n(Cl⁻) consommés = Q / F = 1,0 × 10⁻² mol sur 2,0 × 10⁻² mol, soit [Cl⁻] = 0,10 mol·L⁻¹.
:::

::: retenir
Avec des électrodes inattaquables, on soustrait Q / (n × F) à la quantité initiale d'ions avant de diviser par le volume ; avec une anode soluble, la concentration ne change pas.
:::

## 🏭 Les applications industrielles de l'électrolyse

Un câble électrique doit être en cuivre pur à 99,9 % : le cuivre brut, qui contient quelques pour cent de zinc, de fer, de plomb, d'argent ou d'or, conduit moins bien. Des cuillères argentées, des statuettes reproduites en cuivre et plus de la moitié du zinc mondial sortent aussi de cuves d'électrolyse.
Comment une même technique peut-elle purifier, protéger, reproduire et produire des métaux ?

::: definition
L'**affinage** (ou purification) d'un métal est l'élimination de ses impuretés par voie électrolytique.
La **galvanostégie** consiste à déposer par électrolyse une couche métallique mince et adhérente sur un objet conducteur, pour le protéger de la corrosion ou l'embellir : **nickelage**, **argenture**.
La **galvanoplastie** consiste à déposer par électrolyse un métal faiblement adhérent sur un moule, afin de l'en détacher ensuite pour reproduire un objet.
:::

| application         | anode                    | cathode                   | bain électrolytique      |
| ------------------- | ------------------------ | ------------------------- | ------------------------ |
| affinage du cuivre  | cuivre impur (97 à 98 %) | cuivre raffiné (99,9 %)   | CuSO₄ + acide sulfurique |
| nickelage           | nickel pur               | pièce à nickeler          | NiCl₂ + NH₄Cl            |
| argenture           | argent pur               | objet à argenter          | sel d'argent             |
| galvanoplastie      | métal M à déposer        | moule tapissé de graphite | ions Mⁿ⁺                 |
| préparation du zinc | plomb                    | aluminium                 | ZnSO₄ acidifié           |

Dans les quatre premières lignes du tableau, l'anode est faite du métal déposé : ce sont des électrolyses à anode soluble. Dans la dernière, l'anode de plomb ne fournit pas le zinc, qui vient des ions Zn²⁺ du bain, obtenus à partir du minerai ZnS. Le cuivre se prépare de la même façon : le minerai Cu₂S est transformé en sulfate de cuivre (II), dont les ions Cu²⁺ sont ensuite réduits à la cathode.

::: exemple L'affinage du cuivre pas à pas

1. À l'anode de cuivre impur, le cuivre s'oxyde, Cu → Cu²⁺ + 2 e⁻ ; le zinc, le fer et le plomb, plus facilement oxydables que le cuivre, s'oxydent aussi et passent en solution (par exemple Zn → Zn²⁺ + 2 e⁻).
2. L'argent et l'or ne s'oxydent pas : libérés quand l'anode se ronge, ils tombent au fond de la cuve et forment la **boue anodique**, d'où on les récupère.
3. À la cathode, les ions Cu²⁺ sont réduits, Cu²⁺ + 2 e⁻ → Cu : le cuivre déposé est quasiment pur.
4. Bilan : le cuivre passe de l'anode impure à la cathode pure ; les impuretés restent en solution ou au fond de la cuve.

:::

::: piege
**Erreur : relier l'objet à argenter au pôle + du générateur.** On le fait en pensant que l'objet doit « attirer » le métal. Mais le dépôt d'argent provient de la réduction Ag⁺ + e⁻ → Ag, qui se produit à la cathode, reliée au pôle − : l'objet est la cathode. Relié au pôle +, il serait l'anode et c'est lui qui s'oxyderait.
:::

::: propriete
**Choisir les électrodes d'une application.** L'objet qui doit recevoir le métal est la cathode, car un dépôt métallique provient d'une réduction. L'anode est le plus souvent faite du métal à déposer (anode soluble) ; elle peut aussi être inattaquable (plomb, graphite) : le métal vient alors des ions du bain, comme dans la préparation du zinc ou dans un nickelage sur anode de graphite, où c'est l'eau qui s'oxyde. L'électrolyse fournit des métaux et des gaz très purs, mais elle consomme beaucoup d'énergie électrique.
Cas limite : en galvanoplastie, le moule en plâtre est isolant ; on tapisse sa surface intérieure de graphite pour qu'il conduise et serve de cathode, et le dépôt doit rester peu adhérent pour être détaché.
:::

::: verifie À toi : protéger une clé en fer
On veut recouvrir une clé en fer d'une couche adhérente de nickel pour la protéger de la corrosion. Galvanostégie ou galvanoplastie ? Choisis l'anode, la cathode et le bain, et écris la demi-équation à la cathode.

---

Une couche mince, adhérente et protectrice relève de la galvanostégie (nickelage). La clé reçoit le métal, elle est donc la cathode, reliée au pôle − ; l'anode est en nickel pur, reliée au pôle + ; le bain contient des ions Ni²⁺ (chlorure de nickel et chlorure d'ammonium). À la cathode : Ni²⁺ + 2 e⁻ → Ni.
:::

::: retenir
Affinage, galvanostégie, galvanoplastie, préparation des métaux : l'objet qui reçoit le métal est la cathode, et l'anode est le plus souvent faite du métal à déposer.
:::

> 🏆 Tu sais maintenant reconnaître une réaction imposée, écrire les réactions aux électrodes, calculer masses, volumes, durées et concentrations avec n_S = Q / (n × F), et choisir les électrodes d'une application industrielle. Le chapitre suivant réunit pile et électrolyse dans un même objet : l'accumulateur, une pile que l'on recharge par électrolyse.
