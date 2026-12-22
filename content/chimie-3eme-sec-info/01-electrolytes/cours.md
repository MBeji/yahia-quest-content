# ⚡ Les électrolytes — des ions qui portent le courant

> 💡 «Une eau minérale n'est pas une eau pure : son étiquette donne la liste des ions qu'elle transporte.»

Tu connais déjà les mots solvant, soluté et solution, la formule n = m / M et la notion d'ion. Sept notions vont t'expliquer pourquoi certaines solutions conduisent bien le courant, puis comment compter ce qu'elles contiennent.

## 🔌 Électrolyte et solution électrolytique

L'eau salée, l'eau sucrée et l'eau distillée se ressemblent : ce sont des liquides incolores.
Laissent-elles toutes passer le courant électrique de la même façon ?

::: definition
**Électrolyte** — Un électrolyte est un corps composé dont la solution aqueuse conduit mieux le courant électrique que l'eau pure.
Sa solution est une **solution électrolytique**.
:::

::: figure Le montage : générateur G, interrupteur K, milliampèremètre (mA) et électrolyseur en série
<svg viewBox="0 0 340 256"><title>Électrolyseur monté en série avec un générateur, un interrupteur et un milliampèremètre</title>
<path d="M140 140 V100 H40 V40 H300 V100 H200 V140" stroke="#0f172a" stroke-width="2" fill="none"/>
<rect x="111" y="170" width="118" height="61" fill="#e0f2fe"/>
<path d="M110 145 V232 H230 V145" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="135" y="135" width="10" height="80" fill="#475569"/>
<rect x="195" y="135" width="10" height="80" fill="#475569"/>
<rect x="26" y="55" width="28" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<rect x="152" y="32" width="36" height="16" fill="#ffffff"/>
<path d="M155 40 L184 27" stroke="#0f172a" stroke-width="2" fill="none"/>
<circle cx="155" cy="40" r="3" fill="#0f172a"/><circle cx="187" cy="40" r="3" fill="#0f172a"/>
<circle cx="300" cy="70" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">
<text x="40" y="75">G</text><text x="170" y="20">K</text><text x="300" y="75">mA</text><text x="170" y="248">électrolyseur</text>
</g>
</svg>
:::

Sur la figure, le courant doit traverser le liquide pour aller d'une électrode à l'autre. C'est donc le liquide qui fixe l'intensité affichée.

::: exemple Classer le chlorure de potassium et le saccharose
Dans le même montage, on teste l'eau distillée, une solution de chlorure de potassium KCl, puis une solution de saccharose (sucre).

1. Eau distillée : l'intensité est très faible. C'est la référence, car la définition compare à l'eau pure.
2. Solution de KCl : l'intensité est beaucoup plus grande. Donc KCl est un électrolyte.
3. Solution de saccharose : l'intensité reste du même ordre que pour l'eau. Donc le saccharose n'est pas un électrolyte.
4. On garde les mêmes électrodes, au même écartement, sinon la comparaison n'a pas de sens.

:::

::: piege
**Erreur : dire que « l'eau salée est un électrolyte ».** La confusion tente, car c'est bien l'eau salée qui conduit. Mais l'électrolyte est le corps composé dissous, ici le chlorure de sodium. L'eau salée est la solution électrolytique.
:::

::: propriete
**Ce qu'il faut comparer.** Un corps est un électrolyte si sa solution conduit mieux que l'eau pure, dans le même montage. Exemples : KCl, CuCl₂, FeSO₄, FeCl₃, AlCl₃, ZnSO₄ et l'ammoniac NH₃. Le saccharose et l'éthanol n'en sont pas.
Cas limite : l'eau distillée conduit très faiblement, elle n'est pas un isolant parfait. Un courant non nul ne prouve donc rien à lui seul.
:::

::: verifie À toi : sulfate de fer et éthanol
Dans un même montage, une solution de sulfate de fer (II) FeSO₄ donne une intensité bien plus grande que l'eau distillée. Une solution d'éthanol donne presque la même que l'eau. Nomme l'électrolyte et la solution électrolytique.

---

FeSO₄ rend la solution nettement plus conductrice que l'eau pure : c'est l'électrolyte, et sa solution est la solution électrolytique. L'éthanol est bien dissous, mais il n'améliore pas la conduction : ce n'est pas un électrolyte.
:::

::: retenir
Un électrolyte est un corps composé dont la solution aqueuse conduit mieux le courant que l'eau pure.
:::

## 🧭 Cations et anions en mouvement

Dans un tube en U contenant de l'acide sulfurique dilué, on introduit par le bas un mélange de sulfate de cuivre (II) CuSO₄ et de permanganate de potassium KMnO₄. On fait passer un courant continu.
Au bout de quelques minutes, une teinte bleue monte d'un côté et une teinte violette de l'autre. Pourquoi ?

::: definition
**Cation et anion** — Les ions positifs, les **cations**, migrent vers la **cathode**, reliée au pôle négatif du générateur. Les ions négatifs, les **anions**, migrent vers l'**anode**, reliée au pôle positif.
:::

::: figure Tube en U sous tension : le bleu monte du côté du pôle −, le violet du côté du pôle +
<svg viewBox="0 0 340 250"><title>Migration des ions cuivre et permanganate dans un tube en U</title>
<path d="M101 150 V170 Q101 229 170 229 Q239 229 239 170 V150 H211 V170 Q211 199 170 199 Q129 199 129 170 V150 Z" fill="#6d28d9" opacity="0.6"/>
<rect x="101" y="95" width="28" height="55" fill="#60a5fa"/>
<rect x="211" y="95" width="28" height="55" fill="#a855f7"/>
<rect x="101" y="65" width="28" height="30" fill="#f1f5f9"/>
<rect x="211" y="65" width="28" height="30" fill="#f1f5f9"/>
<path d="M101 50 V170 Q101 229 170 229 Q239 229 239 170 V50" fill="none" stroke="#0f172a" stroke-width="2"/>
<path d="M129 50 V170 Q129 199 170 199 Q211 199 211 170 V50" fill="none" stroke="#0f172a" stroke-width="2"/>
<rect x="112" y="40" width="6" height="52" fill="#1f2937"/>
<rect x="222" y="40" width="6" height="52" fill="#1f2937"/>
<g font-size="20" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="115" y="30">−</text><text x="225" y="30">+</text></g>
<g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="62" y="128">Cu²⁺</text><text x="284" y="128">MnO₄⁻</text></g>
</svg>
:::

Sur la figure, la couleur repère l'ion : le bleu signale les ions Cu²⁺ et le violet les ions MnO₄⁻.

::: exemple Lire les couleurs du tube en U
1. Le bleu apparaît du côté du pôle négatif. L'ion coloré en bleu est Cu²⁺ : il est positif, donc c'est un cation.
2. Le violet apparaît du côté du pôle positif. L'ion coloré en violet est MnO₄⁻ : il est négatif, donc c'est un anion.
3. Les deux sortes d'ions se déplacent en même temps, en sens opposés : ce sont eux qui transportent le courant dans la solution.
4. Les ions K⁺ et SO₄²⁻ migrent aussi, mais ils sont incolores : on ne les voit pas.

:::

::: piege
**Erreur : « une électrode attire les ions de son signe ».** On associe à tort le « − » de la cathode aux ions négatifs. Des charges de signes opposés s'attirent : la cathode (−) attire les cations, l'anode (+) attire les anions.
:::

::: propriete
**Porteurs de charges.** Dans une solution électrolytique, le courant est assuré par la migration simultanée des cations et des anions : on parle de **solution ionique**.
Cas limite : un ion incolore migre comme les autres, même si aucune teinte ne le montre.
:::

::: verifie À toi : le chlorure de cuivre
On électrise une solution de chlorure de cuivre (II) CuCl₂. Vers quelle électrode va chaque ion ?

---

Les ions Cu²⁺ sont des cations : ils vont vers la cathode, reliée au pôle négatif. Les ions Cl⁻ sont des anions : ils vont vers l'anode, reliée au pôle positif.
:::

::: retenir
Les cations (+) migrent vers la cathode (pôle −), les anions (−) vers l'anode (pôle +).
:::

## 💧 De la dissolution aux ions

Le sel de cuisine est un solide fait d'ions rangés dans un cristal. Dans l'eau, il disparaît à la vue.
Que devient-il exactement à l'échelle des particules ?

::: definition
**Trois étapes** — La **dissolution** fait passer le corps à l'état de soluté. La **dissociation ionique** le sépare en ions. La **solvatation** (hydratation) entoure chaque ion de molécules d'eau.
:::

::: exemple Écrire la dissociation du sulfate de sodium Na₂SO₄
1. Na₂SO₄ est un solide ionique : il contient des ions sodium Na⁺ et des ions sulfate SO₄²⁻, car l'ion polyatomique reste entier.
2. Il faut deux Na⁺ (charge +2) pour compenser un SO₄²⁻ (charge −2) : l'indice 2 devient un coefficient.
3. On écrit : Na₂SO₄(sd) → 2 Na⁺ + SO₄²⁻.
4. On contrôle : 2 Na, 1 S et 4 O de chaque côté ; charge totale nulle de chaque côté.

:::

::: piege
**Erreur : écrire Na₂SO₄ → Na₂⁺ + SO₄²⁻.** On garde par habitude l'indice collé au symbole. Or les deux sodium se séparent : chacun est un ion Na⁺, et l'indice 2 passe devant, en coefficient.
:::

::: propriete
**Ce que l'équation doit respecter.** Les atomes et les charges sont conservés. Exemple : AgNO₃(sd) → Ag⁺ + NO₃⁻. Un ion polyatomique comme NO₃⁻ ne se casse pas.
Cas limite : le saccharose et l'éthanol se dissolvent aussi, mais restent sous forme de molécules : pas de dissociation ionique, donc pas d'ions.
:::

::: verifie À toi : le dichromate de potassium
Le dichromate de potassium K₂Cr₂O₇ contient l'ion dichromate Cr₂O₇²⁻. Écris sa dissociation dans l'eau.

---

L'ion polyatomique Cr₂O₇²⁻ reste entier, et l'indice 2 du potassium devient un coefficient : K₂Cr₂O₇(sd) → 2 K⁺ + Cr₂O₇²⁻. La charge est nulle des deux côtés.
:::

::: retenir
Dissolution, dissociation ionique, puis solvatation : les ions se séparent, atomes et charges étant conservés.
:::

## ⚖️ Électrolytes forts et électrolytes faibles

On prépare deux solutions à 0,01 mol·L⁻¹ : l'une d'acide éthanoïque CH₃CO₂H, l'autre de chlorure de sodium NaCl. Dans le même montage, la première donne 2 mA et la seconde 12 mA.
Elles ont pourtant la même concentration. D'où vient l'écart ?

::: definition
**Fort ou faible** — Un électrolyte **fort** s'ionise pratiquement totalement dans l'eau. Un électrolyte **faible** ne s'ionise que partiellement.
:::

::: figure Même nombre d'entités au départ : à gauche, tout est devenu ions ; à droite, la plupart restent des molécules
<svg viewBox="0 0 340 190"><title>Solution d'électrolyte fort et solution d'électrolyte faible</title>
<rect x="10" y="10" width="150" height="140" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>
<rect x="180" y="10" width="150" height="140" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>
<g fill="#fb923c" stroke="#0f172a"><circle cx="40" cy="40" r="11"/><circle cx="105" cy="35" r="11"/><circle cx="70" cy="80" r="11"/><circle cx="130" cy="95" r="11"/><circle cx="45" cy="125" r="11"/></g>
<g fill="#4ade80" stroke="#0f172a"><circle cx="75" cy="40" r="11"/><circle cx="135" cy="55" r="11"/><circle cx="35" cy="85" r="11"/><circle cx="100" cy="120" r="11"/><circle cx="140" cy="130" r="11"/></g>
<g fill="#c4b5fd" stroke="#0f172a"><rect x="195" y="28" width="32" height="18" rx="9"/><rect x="265" y="30" width="32" height="18" rx="9"/><rect x="225" y="70" width="32" height="18" rx="9"/><rect x="285" y="80" width="32" height="18" rx="9"/></g>
<circle cx="212" cy="115" r="11" fill="#fb923c" stroke="#0f172a"/><circle cx="265" cy="125" r="11" fill="#4ade80" stroke="#0f172a"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="85" y="175">fort</text><text x="255" y="175">faible</text></g>
</svg>
:::

Sur la figure, les ronds sont les ions et les formes allongées les molécules non ionisées. Plus il y a d'ions, mieux la solution conduit.

::: exemple Expliquer les 2 mA et 12 mA
1. Les deux solutions ont la même concentration et le même montage : la comparaison est juste.
2. L'intensité dépend des ions réellement présents. NaCl en donne beaucoup plus que CH₃CO₂H.
3. NaCl est totalement dissocié : NaCl(sd) → Na⁺ + Cl⁻. C'est un électrolyte fort.
4. CH₃CO₂H est partiellement ionisé : CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻. C'est un électrolyte faible.

:::

::: piege
**Erreur : croire que CH₃CO₂H est totalement transformé en ions.** Sa solution conduit, on pense donc que tout s'est ionisé. En réalité la flèche ⇆ rappelle qu'il reste des molécules CH₃CO₂H à côté des ions H₃O⁺ et CH₃CO₂⁻.
:::

::: propriete
**Deux écritures.** Électrolyte fort : AB → A⁺ + B⁻, et il ne reste pas d'entité AB en solution. Électrolyte faible : AB ⇆ A⁺ + B⁻, et l'entité AB subsiste. S'il s'est formé x mol·L⁻¹ de A⁺, il reste C − x mol·L⁻¹ de AB.
Exemples forts : HCl, NaOH, KNO₃, AgNO₃, Na₂SO₄. La plupart des sels sont forts. Exemples faibles : CH₃CO₂H, l'acide méthanoïque HCOOH, NH₃ et H₃PO₄. Ainsi NH₃ + H₂O ⇆ NH₄⁺ + OH⁻.
Cas limite : on ne compare la force de deux électrolytes qu'à concentration égale.
:::

::: verifie À toi : potasse et ammoniac
Deux solutions de même concentration, l'une d'hydroxyde de potassium KOH, l'autre d'ammoniac NH₃, sont testées. La première donne une intensité bien plus grande. Que conclus-tu ?

---

À concentration égale, la solution de KOH contient plus d'ions : KOH est un électrolyte fort (KOH(sd) → K⁺ + OH⁻) et NH₃ un électrolyte faible (NH₃ + H₂O ⇆ NH₄⁺ + OH⁻).
:::

::: retenir
Fort : ionisation totale, flèche →. Faible : ionisation partielle, double flèche ⇆, des molécules subsistent.
:::

## 🧪 Concentrations massique et molaire

Une poche de sérum physiologique indique « 0,9 g de chlorure de sodium pour 100 mL ». Une analyse de sang, elle, donne souvent ses résultats en millimoles par litre.
Comment exprimer la même richesse en sel de deux façons ?

::: definition
**Deux concentrations** — La concentration **massique** est la masse de soluté dissoute par litre de solution : C = m / V, en g·L⁻¹.
La concentration **molaire** (molarité) est la quantité de matière de soluté dissoute par litre de solution : C = n / V, en mol·L⁻¹.
:::

::: exemple Le sérum physiologique
1. On convertit le volume : 100 mL = 0,1 L, car les formules demandent des litres. On prend le volume de la solution égal à 0,1 L.
2. Concentration massique : C = 0,9 / 0,1 = 9 g·L⁻¹.
3. Masse molaire : M(NaCl) = 23 + 35,5 = 58,5 g·mol⁻¹, pour passer des grammes aux moles.
4. Concentration molaire : C = 9 / 58,5 ≈ 0,154 mol·L⁻¹. On la note aussi 0,154 M.

:::

::: piege
**Erreur : donner 9 mol·L⁻¹ pour le sérum.** On confond les deux concentrations car elles s'écrivent avec la même lettre C. L'unité tranche : 9 g·L⁻¹ est une masse par litre. Il faut diviser par M pour obtenir des moles par litre.
:::

::: propriete
**Solution commerciale.** Sur un flacon, on lit la densité d et le pourcentage massique P. Un litre de solution a une masse de 1000 × d grammes, dont P % de soluté. Exemple : soude avec d = 1,43 et P = 40 % : 1 L pèse 1430 g et contient 572 g de NaOH (M = 40 g·mol⁻¹), soit 14,3 mol·L⁻¹.
Cas limite : pour un **hydrate**, la masse molaire compte aussi l'eau. Pour CuSO₄,5H₂O : 160 + 5 × 18 = 250 g·mol⁻¹.
:::

::: verifie À toi : une solution de glucose
On dissout 36 g de glucose (M = 180 g·mol⁻¹) pour obtenir 400 mL de solution. Calcule les deux concentrations.

---

V = 0,4 L. Massique : 36 / 0,4 = 90 g·L⁻¹. Molaire : on divise par la masse molaire, 90 / 180 = 0,5 mol·L⁻¹.
:::

::: retenir
C = m / V en g·L⁻¹ ; C = n / V en mol·L⁻¹ ; on passe de l'une à l'autre avec la masse molaire M.
:::

## ⚗️ Préparer une solution

Au laboratoire, on dispose d'une solution de chlorure de sodium à 0,60 mol·L⁻¹ mais on a besoin de 100 mL à 0,15 mol·L⁻¹.
Quel volume faut-il prélever ?

::: definition
**Dissolution et dilution** — On prépare une solution soit en **dissolvant** une masse m = C × V × M de solide, soit en **diluant** une solution mère avec de l'eau. La dilution conserve la quantité de soluté : C₁ × V₁ = C₂ × V₂.
:::

::: figure Préparer par dissolution : peser, introduire dans la fiole avec un peu d'eau, compléter au trait de jauge
<svg viewBox="0 0 340 190"><title>Trois étapes de préparation d'une solution dans une fiole jaugée</title>
<rect x="20" y="115" width="80" height="30" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
<path d="M40 115 Q60 90 80 115 Z" fill="#fde68a" stroke="#0f172a"/>
<path d="M162 40 V85 Q135 100 135 125 Q135 150 170 150 Q205 150 205 125 Q205 100 178 85 V40" fill="none" stroke="#0f172a" stroke-width="2"/>
<path d="M137 132 Q140 149 170 149 Q200 149 203 132 Z" fill="#93c5fd"/>
<path d="M272 40 V85 Q245 100 245 125 Q245 150 280 150 Q315 150 315 125 Q315 100 288 85 V40" fill="none" stroke="#0f172a" stroke-width="2"/>
<path d="M273 62 H287 V86 Q313 102 313 125 Q313 148 280 148 Q247 148 247 125 Q247 102 273 86 Z" fill="#93c5fd"/>
<path d="M258 62 H302" stroke="#dc2626" stroke-width="2"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle"><text x="60" y="176">peser</text><text x="170" y="176">introduire</text><text x="280" y="176">compléter</text></g>
</svg>
:::

Sur la figure, le trait rouge est le trait de jauge : le volume final est celui de toute la solution, pas celui de l'eau ajoutée.

::: exemple Diluer le chlorure de sodium
1. La quantité de NaCl prélevée se retrouve dans la fiole : C₁ × V₁ = C₂ × V₂.
2. V₁ = C₂ × V₂ / C₁ = 0,15 × 100 / 0,60 = 25 mL, car V₁ et V₂ ont la même unité.
3. On prélève 25 mL de solution mère, on les verse dans une fiole jaugée de 100 mL.
4. On complète avec de l'eau distillée jusqu'au trait, puis on homogénéise.

:::

::: piege
**Erreur : verser 100 mL d'eau sur les 25 mL prélevés.** Le nombre « 100 » tente. Mais 100 mL est le volume **final** : on obtiendrait 125 mL, donc une solution trop diluée. On complète jusqu'au trait de jauge.
:::

::: methode
**Choisir la bonne voie.** Solide disponible : peser m = C × V × M, introduire le solide dans la fiole contenant un peu d'eau, compléter au trait, agiter jusqu'à dissolution complète, puis réajuster au trait. Solution mère disponible : V₁ = C₂ × V₂ / C₁, puis fiole de volume V₂.
Sécurité : avec un acide concentré, porter lunettes et gants, et verser l'acide dans l'eau, jamais l'inverse.
:::

::: verifie À toi : une dilution par vingt
On prélève 10 mL d'une solution à 1 mol·L⁻¹ et on complète à 200 mL. Quelle est la nouvelle concentration ?

---

La quantité de soluté est conservée : C₂ = C₁ × V₁ / V₂ = 1 × 10 / 200 = 0,05 mol·L⁻¹. On divise par le volume final, 200 mL, et non par les 190 mL d'eau ajoutée.
:::

::: retenir
Dissoudre : m = C × V × M. Diluer : C₁ × V₁ = C₂ × V₂, avec V₂ le volume final.
:::

## 🧮 La molarité des ions

Une solution de chlorure de fer (III) FeCl₃ a pour concentration C = 0,1 mol·L⁻¹. C'est un électrolyte fort.
Les ions Fe³⁺ et Cl⁻ ont-ils aussi la concentration 0,1 mol·L⁻¹ ?

::: definition
**Concentration d'un ion** — La concentration molaire d'un soluté X est notée C. Celle d'un ion réellement présent en solution est notée [ion] : c'est sa quantité de matière divisée par le volume.
:::

::: exemple Les ions du chlorure de fer (III)
L'équation est FeCl₃(sd) → Fe³⁺ + 3 Cl⁻. Pour 1 L de solution :

1. Au départ, on introduit 0,1 mol de FeCl₃, car C = 0,1 mol·L⁻¹.
2. FeCl₃ est fort : il n'en reste pas, il donne 0,1 mol de Fe³⁺ et 3 × 0,1 = 0,3 mol de Cl⁻.
3. Donc [Fe³⁺] = 0,1 mol·L⁻¹ et [Cl⁻] = 0,3 mol·L⁻¹.
4. On contrôle les charges : 3 × 0,1 = 0,3 mol de charges positives et 0,3 mol de charges négatives.

:::

::: piege
**Erreur : donner à chaque ion la concentration C.** C'est vrai pour NaCl, on généralise donc trop vite. C'est le coefficient dans l'équation qui compte : ici [Cl⁻] = 3 × C.
:::

::: propriete
**Coefficients et neutralité.** Pour un électrolyte fort qui donne a ions A et b ions B : [A] = a × C et [B] = b × C. La solution est électriquement neutre : autant de charges positives que de charges négatives, et non autant d'ions.
Si l'on mélange des solutions sans réaction entre les ions : on additionne les quantités d'un même ion, puis on divise par le volume total. Exemple : 100 mL de CaCl₂ à 0,10 mol·L⁻¹ et 300 mL de NaCl à 0,20 mol·L⁻¹ apportent 0,020 + 0,060 = 0,080 mol de Cl⁻ dans 0,400 L, soit 0,20 mol·L⁻¹.
Cas limite : pour un électrolyte faible, ces relations ne s'appliquent pas, et [ion] est inférieure à a × C.
:::

::: verifie À toi : le sulfate d'aluminium
Al₂(SO₄)₃ est un électrolyte fort, avec C = 0,02 mol·L⁻¹. Calcule les deux concentrations et vérifie la neutralité.

---

Al₂(SO₄)₃(sd) → 2 Al³⁺ + 3 SO₄²⁻ : [Al³⁺] = 2 × 0,02 = 0,04 mol·L⁻¹ et [SO₄²⁻] = 3 × 0,02 = 0,06 mol·L⁻¹. Charges : 3 × 0,04 = 0,12 et 2 × 0,06 = 0,12.
:::

::: retenir
Pour un électrolyte fort, [ion] = coefficient × C, et les charges positives égalent les charges négatives.
:::

> 🏆 Tu sais désormais reconnaître un électrolyte, suivre ses ions, écrire leur formation et calculer leur concentration. Au chapitre suivant, tu découvriras que tous les électrolytes ne se dissolvent pas sans limite.
