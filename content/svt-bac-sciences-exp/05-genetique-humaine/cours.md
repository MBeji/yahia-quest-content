# 🧬 La génétique humaine — des arbres généalogiques au diagnostic prénatal

> 💡 «Chez l'Homme, on ne choisit pas les croisements : on lit les familles, et une seule personne bien choisie peut trancher.»

Deux parents bien portants attendent un deuxième enfant, et le premier est atteint d'une maladie héréditaire. Quel risque pour le second ? Huit notions répondent : lire un arbre généalogique, trouver la dominance puis la localisation du gène, mesurer le risque, et diagnostiquer avant la naissance. On suppose acquis : allèle, génotype, phénotype, méiose et lois de Mendel.

## 🌳 Étudier l'hérédité chez l'Homme : l'arbre généalogique

Un généticien veut comprendre comment se transmet une maladie dans une famille.
Comment faire, alors qu'il ne peut pas organiser de croisements comme avec des pois ou des drosophiles ?

::: definition
**Arbre généalogique** (pedigree) — représentation des membres d'une famille sur plusieurs générations, avec des symboles conventionnels, qui montre qui est atteint d'un caractère. Les générations sont numérotées en chiffres romains (I, II, III) et les individus en chiffres arabes, de gauche à droite : II3 est le troisième individu de la génération II.
:::

La génétique humaine se heurte à plusieurs difficultés : les croisements dirigés sont impossibles, un couple a peu d'enfants, les générations sont longues et le nombre de chromosomes est élevé. Les techniques modernes (caryotype, analyse de l'ADN) complètent l'arbre.

::: figure Les symboles : le carré est un homme, le rond une femme, le noir une personne atteinte, le double trait un mariage consanguin
<svg viewBox="0 0 340 196"><title>Symboles conventionnels d'un arbre généalogique</title><rect x="19" y="13" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45" y="26" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">homme sain</text><circle cx="188" cy="22" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="205" y="26" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">femme saine</text><rect x="19" y="43" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="52" cy="52" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="68" y="56" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">atteints</text><path d="M188 42 L198 52 L188 62 L178 52 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="205" y="56" text-anchor="start" font-size="10" font-weight="600" fill="#0f172a">sexe non précisé (fœtus)</text><rect x="19" y="79" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="88" cy="88" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="37" y1="88" x2="79" y2="88" stroke="#0f172a" stroke-width="1.5"/><text x="105" y="92" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">union</text><rect x="179" y="79" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="248" cy="88" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="197" y1="85.5" x2="239" y2="85.5" stroke="#0f172a" stroke-width="1.5"/><line x1="197" y1="90.5" x2="239" y2="90.5" stroke="#0f172a" stroke-width="1.5"/><text x="264" y="92" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">consanguine</text><line x1="58" y1="115" x2="58" y2="128" stroke="#0f172a" stroke-width="1.5"/><line x1="28" y1="128" x2="88" y2="128" stroke="#0f172a" stroke-width="1.5"/><line x1="28" y1="128" x2="28" y2="139" stroke="#0f172a" stroke-width="1.5"/><line x1="88" y1="128" x2="88" y2="139" stroke="#0f172a" stroke-width="1.5"/><rect x="19" y="139" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="88" cy="148" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="105" y="152" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">fratrie</text><text x="28" y="172" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><text x="88" y="172" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><text x="16" y="188" text-anchor="start" font-size="10" font-weight="600" fill="#0f172a">génération II, de gauche à droite</text><line x1="208" y1="115" x2="188" y2="139" stroke="#0f172a" stroke-width="1.5"/><line x1="208" y1="115" x2="228" y2="139" stroke="#0f172a" stroke-width="1.5"/><rect x="179" y="139" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="219" y="139" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="208" y="172" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">faux jumeaux</text><line x1="292" y1="115" x2="272" y2="139" stroke="#0f172a" stroke-width="1.5"/><line x1="292" y1="115" x2="312" y2="139" stroke="#0f172a" stroke-width="1.5"/><line x1="282" y1="127" x2="302" y2="127" stroke="#0f172a" stroke-width="1.5"/><circle cx="272" cy="148" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="312" cy="148" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="292" y="172" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">vrais jumeaux</text></svg>
:::

Ces symboles permettent de lire une famille entière d'un coup d'œil. Dans tout ce chapitre, on admet qu'aucune mutation nouvelle n'apparaît dans les familles étudiées.

::: figure La famille de l'albinisme : un mariage consanguin entre II1 et II2, et trois enfants atteints
<svg viewBox="0 0 340 200"><title>Arbre généalogique d'une famille où apparaît l'albinisme</title><line x1="54" y1="30" x2="96" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="75.0" y1="30" x2="75.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="75.0" y1="76" x2="100" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="100" y1="76" x2="100" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="214" y1="30" x2="256" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="235.0" y1="30" x2="235.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="76" x2="300" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="76" x2="170" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="240" y1="76" x2="240" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="300" y1="76" x2="300" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="109" y1="97.5" x2="161" y2="97.5" stroke="#0f172a" stroke-width="1.5"/><line x1="109" y1="102.5" x2="161" y2="102.5" stroke="#0f172a" stroke-width="1.5"/><line x1="135.0" y1="102.5" x2="135.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="55" y1="146" x2="215" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="55" y1="146" x2="55" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="95" y1="146" x2="95" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="135" y1="146" x2="135" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="175" y1="146" x2="175" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="215" y1="146" x2="215" y2="161" stroke="#0f172a" stroke-width="1.5"/><rect x="36" y="21" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I1</text><circle cx="105" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="105" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I2</text><rect x="196" y="21" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="205" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I3</text><circle cx="265" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="265" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I4</text><circle cx="100" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="100" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><rect x="161" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><circle cx="240" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="240" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II3</text><rect x="291" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II4</text><circle cx="55" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="55" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III1</text><rect x="86" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="95" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text><circle cx="135" cy="170" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="135" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III3</text><rect x="166" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="175" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III4</text><rect x="206" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="215" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III5</text></svg>
:::

::: exemple Lire la famille de l'albinisme

1. Les individus II1 et II2 sont reliés par un double trait : leur mariage est consanguin, parce qu'ils sont apparentés (l'arbre ne montre pas leur ancêtre commun).
2. Ils ont cinq enfants, III1 à III5, placés sous le même trait de fratrie.
3. Trois figurés sont pleins : III2, III3 et III5 sont atteints, leurs parents II1 et II2 ne le sont pas.

:::

::: piege
**Erreur : traiter une proportion mendélienne comme une certitude dans une petite famille.** Avec cinq enfants, les trois atteints donnent 3/5, loin de 1/4. C'est tentant de chercher dans la famille la proportion théorique, mais avec si peu d'enfants les fréquences observées s'en écartent. La proportion s'applique à chaque naissance, pas à la fratrie.
:::

::: verifie À toi : la numérotation
Dans un arbre, un homme est le quatrième individu de la deuxième génération. Comment le désigne-t-on, et quel est son symbole s'il est sain ?

---

La génération s'écrit en chiffres romains et le rang en chiffres arabes : c'est II4. Un homme sain est un carré non noirci.
:::

::: retenir
Faute de croisements, on étudie les familles : arbre généalogique, puis caryotype et ADN.
:::

## 🔍 Dominance ou récessivité

Un enfant albinos naît de deux parents à la peau normale. L'albinisme est dû à la mutation d'un seul gène, à deux allèles.
L'allèle muté est-il dominant ou récessif ?

::: definition
**Allèle récessif** : il ne s'exprime dans le phénotype qu'à l'état homozygote (sur les autosomes). **Allèle dominant** : il s'exprime dès qu'un seul exemplaire est présent. On note N l'allèle normal et m l'allèle récessif de la maladie.
:::

::: figure L'essentiel tient dans un trio : II1 et II2 sont sains, leur fils III2 est atteint
<svg viewBox="0 0 340 132"><title>Deux parents sains et leur fils atteint</title><line x1="139" y1="28" x2="201" y2="28" stroke="#0f172a" stroke-width="1.5"/><line x1="170.0" y1="28" x2="170.0" y2="74" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="74" x2="170" y2="74" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="74" x2="170" y2="89" stroke="#0f172a" stroke-width="1.5"/><circle cx="130" cy="28" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="130" y="50" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><rect x="201" y="19" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="210" y="50" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><rect x="161" y="89" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="120" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text></svg>
:::

Dans la famille complète, III2, III3 et III5 portent un allèle de la maladie reçu de parents qui ne l'expriment pas.

::: exemple Conclure à partir de l'arbre de l'albinisme

1. II1 et II2 sont sains et ont un enfant atteint : chacun lui a donc transmis un allèle de la maladie.
2. Chacun porte cet allèle sans l'exprimer : l'allèle est masqué par l'allèle normal.
3. Donc l'allèle de la maladie est récessif, et II1 et II2 sont hétérozygotes.

:::

Le signe inverse existe aussi : deux parents atteints qui ont un enfant sain montrent que l'allèle de la maladie est dominant, car les parents portent aussi l'allèle normal qu'ils lui ont transmis.

::: piege
**Erreur : juger la dominance d'après la fréquence des malades.** Une maladie rare paraît « récessive » et une maladie fréquente « dominante », mais la fréquence ne dit rien du mode de transmission. On raisonne sur un trio précis : deux parents et un enfant qui ne leur ressemble pas.
:::

::: propriete
Des parents de même phénotype qui ont un enfant de phénotype différent le prouvent : le phénotype de l'enfant est récessif, celui des parents dominant. Cas limite : si aucun trio de ce type n'existe dans la famille, l'arbre ne suffit pas, et il faut une autre donnée.
:::

::: verifie À toi : des parents différents
Un père atteint et une mère saine ont un fils sain. Ce trio dit-il si l'allèle de la maladie est dominant ?

---

Non : les deux parents n'ont pas le même phénotype, et le fils ressemble à sa mère. Les deux hypothèses restent possibles ; il faut chercher deux parents semblables avec un enfant différent.
:::

::: retenir
Un enfant qui diffère de ses deux parents semblables révèle que son phénotype est récessif.
:::

## 🧭 Le gène est-il sur un autosome ?

L'allèle de l'albinisme est récessif. Le gène peut se trouver sur le chromosome Y, sur le chromosome X ou sur un autosome.
Comment départager ces trois hypothèses ?

::: propriete
On formule une hypothèse de localisation, on écrit les génotypes qu'elle impose, puis on cherche **un individu** de l'arbre qui la contredit. Une hypothèse n'est rejetée que par une donnée précise ; elle est retenue tant qu'aucune donnée ne la contredit.
:::

::: figure La famille de la polydactylie (doigts surnuméraires) : III1 est sain, ses deux parents sont atteints
<svg viewBox="0 0 340 200"><title>Arbre généalogique d'une famille atteinte de polydactylie</title><line x1="139" y1="30" x2="191" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="165.0" y1="30" x2="165.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="80" y1="76" x2="300" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="80" y1="76" x2="80" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="76" x2="170" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="300" y1="76" x2="300" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="39" y1="100" x2="71" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="55.0" y1="100" x2="55.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="37" y1="146" x2="73" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="37" y1="146" x2="37" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="73" y1="146" x2="73" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="179" y1="100" x2="223" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="201.0" y1="100" x2="201.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="126" y1="146" x2="278" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="126" y1="146" x2="126" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="156" y1="146" x2="156" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="186" y1="146" x2="186" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="216" y1="146" x2="216" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="246" y1="146" x2="246" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="278" y1="146" x2="278" y2="161" stroke="#0f172a" stroke-width="1.5"/><rect x="121" y="21" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="130" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I1</text><circle cx="200" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I2</text><circle cx="30" cy="100" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="30" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><rect x="71" y="91" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="80" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><circle cx="170" cy="100" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II3</text><rect x="223" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="232" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II4</text><rect x="291" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II5</text><rect x="28" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="37" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III1</text><circle cx="73" cy="170" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="73" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text><rect x="117" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="126" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III3</text><circle cx="156" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="156" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III4</text><rect x="177" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="186" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III5</text><rect x="207" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="216" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III6</text><rect x="237" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="246" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III7</text><circle cx="278" cy="170" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="278" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III8</text></svg>
:::

Chaque hypothèse de localisation se teste sur un individu précis de cet arbre.

::: exemple Albinisme, puis polydactylie

1. Albinisme : III3 est une fille atteinte, donc le gène n'est pas sur Y (une femme n'en a pas).
2. III3 est m//m ou Xm//Xm. Si le gène était sur X, son père II2 devrait être Xm//Y, donc atteint ; or II2 est sain. L'hypothèse X est rejetée : le gène est autosomal. II1 et II2 sont N//m, les atteints m//m.
3. Polydactylie : III1 sain a deux parents atteints, l'allèle est dominant. Des femmes sont atteintes, le gène n'est pas sur Y.
4. II2 est un garçon atteint dont la mère I2 est saine. Sur X, avec un allèle dominant, un fils reçoit son X de sa mère et serait sain : hypothèse rejetée. Le gène est autosomal dominant.

:::

::: piege
**Erreur : conclure sur une donnée compatible avec les deux hypothèses.** La fille II3, atteinte et née d'un père atteint, s'explique aussi bien par un gène sur X que par un gène autosomal : elle ne tranche rien. Il faut chercher un individu qu'une seule hypothèse explique, ici II2.
:::

::: methode
Pour chaque hypothèse : (1) écrire les génotypes imposés à un enfant et à ses parents ; (2) vérifier qu'ils sont possibles d'après leurs phénotypes ; (3) rejeter l'hypothèse dès qu'un génotype est impossible. Cas limite : un arbre peut laisser deux hypothèses possibles ; on le dit, puis on cherche une donnée en plus.
:::

::: verifie À toi : la mère atteinte
Dans une maladie récessive, une mère atteinte a un fils sain. Que dit ce trio sur le chromosome X ?

---

Sur X, la mère serait Xm//Xm et son fils recevrait forcément un Xm : il serait atteint. Or il est sain, donc le gène n'est pas porté par X.
:::

::: retenir
On teste chaque localisation sur les individus de l'arbre, et on ne conclut que sur une donnée qui tranche.
:::

## ♂️ Les gènes portés par les chromosomes sexuels

La myopathie de Duchenne (dégénérescence progressive des muscles) touche, dans une famille tunisienne, des garçons nés de parents sains.
Pourquoi ces garçons, et comment le prouver ?

::: definition
**Gène lié au sexe** : gène porté par un chromosome sexuel. S'il est sur la partie de **X** sans équivalent sur Y, l'homme (XY) n'en a qu'un exemplaire (Xm//Y suffit à l'atteindre) et la femme (XX) en a deux. Un gène porté par **Y** ne se transmet que de père en fils.
:::

::: figure La famille de la myopathie de Duchenne : II3, III4 et III6 sont atteints, leurs parents sont sains
<svg viewBox="0 0 340 200"><title>Arbre généalogique d'une famille atteinte de myopathie de Duchenne</title><line x1="129" y1="30" x2="191" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="160.0" y1="30" x2="160.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="22" y1="76" x2="300" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="22" y1="76" x2="22" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="100" y1="76" x2="100" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="142" y1="76" x2="142" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="300" y1="76" x2="300" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="31" y1="100" x2="51" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="41.0" y1="100" x2="41.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="22" y1="146" x2="58" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="22" y1="146" x2="22" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="58" y1="146" x2="58" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="151" y1="100" x2="181" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="166.0" y1="100" x2="166.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="112" y1="146" x2="216" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="112" y1="146" x2="112" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="146" y1="146" x2="146" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="182" y1="146" x2="182" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="216" y1="146" x2="216" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="259" y1="100" x2="291" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="275.0" y1="100" x2="275.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="250" y1="146" x2="316" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="250" y1="146" x2="250" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="283" y1="146" x2="283" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="316" y1="146" x2="316" y2="161" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="120" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I1</text><rect x="191" y="21" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I2</text><circle cx="22" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="22" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><rect x="51" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="60" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><rect x="91" y="91" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="100" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II3</text><circle cx="142" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="142" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II4</text><rect x="181" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="190" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II5</text><circle cx="250" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="250" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II6</text><rect x="291" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II7</text><rect x="13" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="22" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III1</text><circle cx="58" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="58" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text><circle cx="112" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="112" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III3</text><rect x="137" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="146" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III4</text><circle cx="182" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="182" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III5</text><rect x="207" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="216" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III6</text><circle cx="250" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="250" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III7</text><circle cx="283" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="283" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III8</text><rect x="307" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="316" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III9</text></svg>
:::

Le mode de transmission se démontre par des hypothèses testées sur la famille, avec une donnée de plus : II5 ne porte pas l'allèle muté.

::: exemple Localiser le gène de la myopathie de Duchenne

1. III4 et III6 sont atteints et leurs parents sains : l'allèle m est récessif.
2. II5 est sain et père d'un garçon atteint : le gène n'est pas sur Y, sinon II5 serait atteint.
3. Sur un autosome, III4 serait m//m et aurait reçu m de II5 ; or II5 ne porte pas m. Hypothèse rejetée.
4. Le gène est donc sur X : II4 = XN//Xm, II5 = XN//Y, III4 = Xm//Y.

:::

Un allèle peut aussi être **dominant et lié à X**, comme dans l'hypophosphatémie (un rachitisme résistant à la vitamine D).

::: figure La famille de l'hypophosphatémie : III2 atteint a une fille atteinte, IV2, et des fils sains
<svg viewBox="0 0 340 270"><title>Arbre généalogique d'une famille atteinte d'hypophosphatémie</title><line x1="149" y1="30" x2="191" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="170.0" y1="30" x2="170.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="76" x2="170" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="170" y1="76" x2="170" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="119" y1="100" x2="161" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="140.0" y1="100" x2="140.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="105" y1="146" x2="285" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="105" y1="146" x2="105" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="165" y1="146" x2="165" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="225" y1="146" x2="225" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="285" y1="146" x2="285" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="54" y1="170" x2="96" y2="170" stroke="#0f172a" stroke-width="1.5"/><line x1="75.0" y1="170" x2="75.0" y2="216" stroke="#0f172a" stroke-width="1.5"/><line x1="25" y1="216" x2="185" y2="216" stroke="#0f172a" stroke-width="1.5"/><line x1="25" y1="216" x2="25" y2="231" stroke="#0f172a" stroke-width="1.5"/><line x1="65" y1="216" x2="65" y2="231" stroke="#0f172a" stroke-width="1.5"/><line x1="105" y1="216" x2="105" y2="231" stroke="#0f172a" stroke-width="1.5"/><line x1="145" y1="216" x2="145" y2="231" stroke="#0f172a" stroke-width="1.5"/><line x1="185" y1="216" x2="185" y2="231" stroke="#0f172a" stroke-width="1.5"/><rect x="131" y="21" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="140" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I1</text><circle cx="200" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I2</text><rect x="101" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="110" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><circle cx="170" cy="100" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><circle cx="45" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III1</text><rect x="96" y="161" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="105" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text><circle cx="165" cy="170" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="165" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III3</text><circle cx="225" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="225" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III4</text><rect x="276" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="285" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III5</text><rect x="16" y="231" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="25" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">IV1</text><circle cx="65" cy="240" r="9" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="65" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">IV2</text><rect x="96" y="231" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="105" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">IV3</text><rect x="136" y="231" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="145" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">IV4</text><rect x="176" y="231" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="185" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">IV5</text></svg>
:::

On sait de plus que III1, saine, est homozygote. Sa fille IV2 est atteinte tout en recevant d'elle l'allèle normal n : l'allèle M de la maladie est donc dominant. L'arbre seul ne sépare pas l'autosome de X ; une donnée statistique le fait : l'union d'un père atteint et d'une mère saine donne des filles toutes atteintes et des fils tous sains. C'est la signature de XM sur X.

::: piege
**Erreur : faire passer le chromosome X du père à son fils.** C'est tentant, car un père atteint et un fils atteint donnent l'impression d'une transmission directe. Or le père donne à ses fils son chromosome Y, et à ses filles son X.
:::

::: propriete
| Mode | Signes dans la famille |
|---|---|
| Récessif lié à X (hémophilie, daltonisme) | surtout des garçons ; une fille atteinte a un père atteint |
| Dominant lié à X | un père atteint : toutes ses filles atteintes, aucun fils du fait de ce père |
| Lié à Y | père atteint : tous ses fils, aucune fille |

Cas limite : ces signes permettent de rejeter une hypothèse, rarement de la prouver à eux seuls.
:::

::: verifie À toi : un homme conducteur ?
Le gène d'une maladie récessive est porté par X. Un homme peut-il porter l'allèle m sans être atteint ?

---

Non : il n'a qu'un X, et Y ne porte pas d'allèle de ce gène. S'il a reçu Xm, aucun allèle normal ne le masque : il est atteint.
:::

::: retenir
Le père transmet son X à ses filles et son Y à ses fils : c'est ce qui trahit l'hérédité liée au sexe.
:::

## 🔗 La consanguinité et le calcul du risque

La phénylcétonurie est une maladie autosomale récessive (A normal, a muté). Deux cousins germains, III2 et III3, ont un oncle atteint.
Pourquoi leur union augmente-t-elle le risque pour leur enfant ?

::: definition
**Mariage consanguin** — union de deux personnes apparentées, qui ont au moins un ancêtre commun.
:::

::: figure III2 et III3 sont cousins germains : II3, atteint, est leur oncle ; le losange est leur enfant à naître
<svg viewBox="0 0 340 270"><title>Arbre généalogique avec un mariage entre cousins</title><line x1="139" y1="30" x2="181" y2="30" stroke="#0f172a" stroke-width="1.5"/><line x1="160.0" y1="30" x2="160.0" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="90" y1="76" x2="230" y2="76" stroke="#0f172a" stroke-width="1.5"/><line x1="90" y1="76" x2="90" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="160" y1="76" x2="160" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="230" y1="76" x2="230" y2="91" stroke="#0f172a" stroke-width="1.5"/><line x1="39" y1="100" x2="81" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="60.0" y1="100" x2="60.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="35" y1="146" x2="95" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="35" y1="146" x2="35" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="95" y1="146" x2="95" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="239" y1="100" x2="291" y2="100" stroke="#0f172a" stroke-width="1.5"/><line x1="265.0" y1="100" x2="265.0" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="205" y1="146" x2="315" y2="146" stroke="#0f172a" stroke-width="1.5"/><line x1="205" y1="146" x2="205" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="265" y1="146" x2="265" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="315" y1="146" x2="315" y2="161" stroke="#0f172a" stroke-width="1.5"/><line x1="104" y1="167.5" x2="196" y2="167.5" stroke="#0f172a" stroke-width="1.5"/><line x1="104" y1="172.5" x2="196" y2="172.5" stroke="#0f172a" stroke-width="1.5"/><line x1="150.0" y1="172.5" x2="150.0" y2="216" stroke="#0f172a" stroke-width="1.5"/><line x1="150" y1="216" x2="150" y2="216" stroke="#0f172a" stroke-width="1.5"/><line x1="150" y1="216" x2="150" y2="231" stroke="#0f172a" stroke-width="1.5"/><circle cx="130" cy="30" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="130" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I1</text><rect x="181" y="21" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="190" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">I2</text><circle cx="30" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="30" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II1</text><rect x="81" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="90" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II2</text><rect x="151" y="91" width="18" height="18" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><text x="160" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II3</text><rect x="221" y="91" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="230" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II4</text><circle cx="300" cy="100" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">II5</text><circle cx="35" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III1</text><circle cx="95" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="95" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III2</text><rect x="196" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="205" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III3</text><circle cx="265" cy="170" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="265" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III4</text><rect x="306" y="161" width="18" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="315" y="192" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">III5</text><path d="M150 230 L160 240 L150 250 L140 240 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="150" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">?</text></svg>
:::

Les deux cousins peuvent avoir reçu l'allèle a des mêmes grands-parents, I1 et I2.

::: exemple Calculer le risque pour l'enfant de III2 et III3 (on admet que II1 et II5 sont A//A)

1. II3 est a//a : ses parents I1 et I2, sains, sont A//a.
2. II2 et II4, sains, sont des enfants de ce couple : parmi les enfants sains (AA, Aa, Aa), 2 sur 3 sont A//a. Leur probabilité d'être A//a est 2/3.
3. Chaque enfant d'un hétérozygote reçoit a avec la probabilité 1/2 : III2 et III3 ont chacun 2/3 × 1/2 = 1/3 d'être A//a.
4. Deux parents A//a donnent un enfant a//a avec la probabilité 1/4 : le risque est 1/3 × 1/3 × 1/4 = 1/36.

:::

Pour deux personnes non apparentées, avec une fréquence d'hétérozygotes de 1/50 (drépanocytose) : 1/50 × 1/50 × 1/4 = 1/10 000. La comparaison porte sur l'ordre de grandeur, pas sur la même maladie.

::: piege
**Erreur : attribuer 1/2 au lieu de 2/3 à un sujet sain né de deux hétérozygotes.** La naissance d'un a//a est déjà exclue par son phénotype sain : il ne reste que trois cas, A//A, A//a, A//a. La probabilité d'être A//a est 2/3.
:::

::: methode
Multiplier les probabilités indépendantes : (chance que le 1er parent soit hétérozygote) × (chance que le 2e le soit) × 1/4. À chaque génération, si le conjoint est A//A, la chance d'être porteur diminue de moitié. Cas limite : un porteur certain compte pour 1, pas pour 2/3.
:::

::: verifie À toi : deux inconnus
La fréquence des hétérozygotes pour une maladie autosomale récessive est 1/25. Quel risque pour deux personnes non apparentées, sans antécédent ?

---

Chacune est hétérozygote avec la probabilité 1/25, et deux hétérozygotes ont un enfant atteint une fois sur quatre : 1/25 × 1/25 × 1/4 = 1/2 500.
:::

::: retenir
La consanguinité augmente la probabilité de réunir deux allèles récessifs venus d'un même ancêtre.
:::

## 🩺 Le diagnostic prénatal : prélèvements et caryotype

Une femme enceinte de 40 ans veut savoir si son fœtus a le bon nombre de chromosomes.
Comment obtenir des cellules du fœtus sans attendre la naissance ?

::: definition
**Diagnostic prénatal** — recherche, sur des tissus du fœtus, d'une anomalie chromosomique ou d'un gène responsable d'une maladie, avant la naissance.
:::

| Prélèvement | Matériel obtenu | Moment de la grossesse |
|---|---|---|
| Villosités choriales | cellules fœtales, par le col de l'utérus | 8e à 10e semaine |
| Amniocentèse | liquide amniotique et ses cellules fœtales, par ponction | 17e semaine (résultats 3 semaines plus tard) |
| Sang fœtal | sang pris dans le cordon ombilical | 18 à 20 semaines |

Les cellules sont mises en culture à 37 °C. Pour le **caryotype**, on ajoute de la colchicine, qui bloque les divisions en métaphase, on fait gonfler les cellules pour écarter les chromosomes, puis on colore, photographie et classe les chromosomes par paires. Le caryotype normal est 44 autosomes + XX chez la femme, 44 + XY chez l'homme.

::: exemple Lire un caryotype fœtal

1. On compte les chromosomes : 47 au lieu de 46.
2. On les classe par paires : la paire 21 compte trois chromosomes, les autres paires sont normales, et les chromosomes sexuels sont XY.
3. On écrit la formule : 45 autosomes + XY. C'est un garçon porteur de trisomie 21.

:::

::: piege
**Erreur : attendre du caryotype qu'il révèle un gène muté.** C'est tentant, parce que le caryotype « montre les chromosomes ». Il ne montre que leur nombre, leur forme et leurs bandes : un allèle muté se cherche par l'analyse des protéines ou de l'ADN.
:::

::: propriete
Le caryotype détecte les anomalies de nombre et les grandes anomalies de structure. Cas limite : un caryotype normal n'exclut pas une maladie génique.
:::

::: verifie À toi : un résultat à lire
Un caryotype fœtal montre 46 chromosomes : deux chromosomes 21, et XX. Qu'apprend-on ?

---

Le fœtus est une fille (XX) et, avec deux chromosomes 21 seulement, elle n'a pas de trisomie 21.
:::

::: retenir
Villosités choriales, amniocentèse ou sang fœtal fournissent des cellules ; le caryotype compte les chromosomes.
:::

## 🔀 Les anomalies du nombre de chromosomes

La trisomie 21 se traduit par un chromosome 21 en trois exemplaires dans les cellules.
D'où vient ce chromosome en trop, si les parents ont un caryotype normal ?

::: definition
**Non-disjonction** — lors de la méiose, deux chromosomes (en 1re division) ou deux chromatides (en 2e division) ne se séparent pas et passent ensemble dans la même cellule.
:::

::: figure À gauche, la paire 21 ne se sépare pas en 1re division ; à droite, ce sont les chromatides en 2e division. Les chiffres comptent les chromosomes 21 de chaque gamète
<svg viewBox="0 0 340 230"><title>Non-disjonction de la paire 21 en première ou en deuxième division de méiose</title><text x="85" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Accident en 1re division</text><circle cx="85" cy="46" r="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="74" y1="37.0" x2="80" y2="55.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="80" y1="37.0" x2="74" y2="55.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="90" y1="37.0" x2="96" y2="55.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="96" y1="37.0" x2="90" y2="55.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="72" y1="66" x2="48" y2="88" stroke="#0f172a" stroke-width="1.5"/><line x1="98" y1="66" x2="122" y2="88" stroke="#0f172a" stroke-width="1.5"/><circle cx="45" cy="108" r="21" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><circle cx="125" cy="108" r="21" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="34" y1="99.0" x2="40" y2="117.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="40" y1="99.0" x2="34" y2="117.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="50" y1="99.0" x2="56" y2="117.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="56" y1="99.0" x2="50" y2="117.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="45" y1="130" x2="22" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="22" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="45" y1="130" x2="66" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="66" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="125" y1="130" x2="104" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="104" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="125" y1="130" x2="148" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="148" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="17" y1="165.0" x2="17" y2="183.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="27" y1="165.0" x2="27" y2="183.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="61" y1="165.0" x2="61" y2="183.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="71" y1="165.0" x2="71" y2="183.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><text x="22" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="66" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="104" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text><text x="148" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text><text x="85" y="222" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">chromosome(s) 21 par gamète</text><text x="255" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Accident en 2e division</text><circle cx="255" cy="46" r="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="244" y1="37.0" x2="250" y2="55.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="250" y1="37.0" x2="244" y2="55.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="260" y1="37.0" x2="266" y2="55.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="266" y1="37.0" x2="260" y2="55.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="242" y1="66" x2="218" y2="88" stroke="#0f172a" stroke-width="1.5"/><line x1="268" y1="66" x2="292" y2="88" stroke="#0f172a" stroke-width="1.5"/><circle cx="215" cy="108" r="21" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><circle cx="295" cy="108" r="21" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="212" y1="99.0" x2="218" y2="117.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="218" y1="99.0" x2="212" y2="117.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="292" y1="99.0" x2="298" y2="117.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="298" y1="99.0" x2="292" y2="117.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="215" y1="130" x2="192" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="192" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="215" y1="130" x2="236" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="236" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="295" y1="130" x2="274" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="274" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="295" y1="130" x2="318" y2="156" stroke="#0f172a" stroke-width="1.5"/><circle cx="318" cy="174" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="187" y1="165.0" x2="187" y2="183.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="197" y1="165.0" x2="197" y2="183.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><line x1="274" y1="165.0" x2="274" y2="183.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><line x1="318" y1="165.0" x2="318" y2="183.0" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><text x="192" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="236" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text><text x="274" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">1</text><text x="318" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">1</text><text x="255" y="222" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">chromosome(s) 21 par gamète</text><line x1="170" y1="24" x2="170" y2="210" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/></svg>
:::

Le schéma montre qu'un accident en 1re division rend anormaux les quatre gamètes issus de la cellule. Un accident en 2e division, dans une seule des deux cellules filles, n'en rend anormaux que deux.

::: exemple Suivre la non-disjonction jusqu'à l'enfant

1. Un ovule reçoit deux chromosomes 21 : il contient 24 chromosomes au lieu de 23.
2. La fécondation par un spermatozoïde normal (un seul 21) donne un œuf à 47 chromosomes, dont trois 21.
3. L'enfant est porteur de trisomie 21. L'accident se produit surtout chez la mère, et le risque augmente avec l'âge maternel.

:::

::: piege
**Erreur : confondre les deux divisions.** Sans crossing-over, l'accident de 1re division donne des gamètes portant les deux **homologues** (les deux couleurs). En 2e division, le gamète à deux exemplaires porte deux copies du **même** chromosome.
:::

::: propriete
La non-disjonction concerne aussi les chromosomes sexuels : le **syndrome de Turner** (femme, 44 + X0, petite taille, stérile) et le **syndrome de Klinefelter** (homme, 44 + XXY, stérile). Cas limite : un gamète sans chromosome sexuel peut naître d'un accident chez la mère ou chez le père.
:::

::: verifie À toi : des parents normaux
Un enfant porte une trisomie 21 alors que ses deux parents ont un caryotype normal. Est-ce compatible avec la non-disjonction ?

---

Oui : l'accident se produit pendant la méiose qui forme un gamète, pas dans les cellules du corps du parent, dont le caryotype reste normal.
:::

::: retenir
La trisomie 21 vient d'une non-disjonction en méiose, en 1re ou en 2e division.
:::

## 🧪 Diagnostiquer une maladie génique : protéines et ADN

La drépanocytose est autosomale récessive : les malades ont une hémoglobine anormale, HbS, à la place de HbA. Une mère dont le frère est atteint craint pour son fœtus.
Comment connaître le génotype du fœtus ?

::: definition
**Électrophorèse** — séparation de molécules chargées dans un champ électrique : sur un gel, les protéines ou les fragments d'ADN forment des bandes. HbA, plus chargée négativement que HbS, migre plus vite vers le pôle positif.
:::

::: figure L'hémoglobine du père, de la mère et de II1 donne deux bandes ; celle du fœtus n'en donne qu'une, HbS
<svg viewBox="0 0 340 122"><title>Électrophorèse de l'hémoglobine d'une famille</title><rect x="78" y="20" width="238.0" height="96" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/><text x="107.75" y="14" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">père</text><rect x="93.75" y="25" width="28" height="5" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="91.75" y="53" width="32" height="7" fill="#0f172a"/><rect x="91.75" y="89" width="32" height="7" fill="#0f172a"/><text x="167.25" y="14" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">mère</text><rect x="153.25" y="25" width="28" height="5" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="151.25" y="53" width="32" height="7" fill="#0f172a"/><rect x="151.25" y="89" width="32" height="7" fill="#0f172a"/><text x="226.75" y="14" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">enfant II1</text><rect x="212.75" y="25" width="28" height="5" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="210.75" y="53" width="32" height="7" fill="#0f172a"/><rect x="210.75" y="89" width="32" height="7" fill="#0f172a"/><text x="286.25" y="14" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">fœtus</text><rect x="272.25" y="25" width="28" height="5" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="270.25" y="53" width="32" height="7" fill="#0f172a"/><text x="70" y="60" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">HbS</text><text x="70" y="96" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">HbA</text><text x="328.0" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−</text><text x="328.0" y="114" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><text x="70" y="31" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a">dépôt</text></svg>
:::

Chaque bande correspond à un allèle : deux bandes désignent un hétérozygote N//m, une seule un homozygote.

::: exemple Conclure sur le fœtus

1. La mère est saine et sœur d'un malade, leurs parents étant sains : ceux-ci sont N//m, donc elle a 2 chances sur 3 d'être N//m.
2. L'électrophorèse tranche : père et mère ont HbA et HbS, ils sont N//m, avec certitude.
3. Le fœtus n'a que HbS : il est m//m, donc atteint. II1, à deux bandes, est N//m et sain.

:::

Ce document est simplifié : l'hémoglobine propre au fœtus n'y figure pas.

Pour l'**ADN**, des enzymes de restriction coupent l'ADN en fragments ; on les sépare par électrophorèse, on les transfère sur un papier, puis on les incube avec une **sonde moléculaire** radioactive, qui s'hybride avec la séquence complémentaire. L'autoradiographie révèle la bande qui porte le gène recherché. La sonde se prépare à partir d'un gène connu ou d'une copie d'ARNm obtenue par la transcriptase inverse.

::: piege
**Erreur : lire une seule bande comme « hétérozygote ».** Deux allèles différents donnent deux bandes, même si l'un est masqué dans le phénotype. Une seule bande veut dire deux allèles identiques, ou un seul allèle chez un homme pour un gène lié à X.
:::

::: methode
Lire un gel : (1) repérer les bandes de chaque individu ; (2) les relier aux allèles ; (3) comparer avec le phénotype de l'arbre ; (4) écrire le génotype. Cas limite : sur un gène lié à X, un homme au caryotype normal n'a jamais deux bandes.
:::

::: verifie À toi : sans la sonde
Après transfert sur papier, on oublie d'ajouter la sonde radioactive. Que montre l'autoradiographie ?

---

Rien : les fragments sont bien présents sur le papier, mais seule la sonde, en s'hybridant avec la séquence complémentaire, apporte la radioactivité qui repère le gène.
:::

::: retenir
L'électrophorèse (protéines ou ADN) et la sonde permettent de lire le génotype, y compris chez le fœtus.
:::

> 🏆 Arbre, risque, caryotype, électrophorèse : tu sais lire une famille et interroger un fœtus. La prochaine porte mène à l'évolution des espèces.
