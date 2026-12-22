# ⚗️ Quantité de matière et grandeur physique — une mesure, puis un calcul

> 💡 «Aucun appareil du laboratoire n'affiche des moles : le technicien mesure une masse, un volume ou un courant, puis il calcule.»

Dans une usine comme dans une pharmacie, il faut savoir combien de matière contient une pièce, une cuve ou une ampoule. Huit notions relient ce que l'on sait mesurer à la quantité de matière n. On suppose acquis la mole, les masses molaires et la loi d'Ohm U = R · I.

## ⚖️ De la masse à la quantité de matière

Un atelier reçoit une pièce de laiton de 250 g, alliage contenant en masse 70 % de cuivre et 30 % de zinc.
Combien de moles de chaque métal la pièce renferme-t-elle ?

::: definition
**Masse molaire** — C'est ce que pèse une mole d'une espèce chimique ; on la note M, en g·mol⁻¹. Un échantillon de masse m contient alors la quantité de matière :
$$ n = m / M $$
:::

| Métal  | Part en masse | M (g·mol⁻¹) |
| ------ | ------------- | ----------- |
| cuivre | 70 %          | 63,5        |
| zinc   | 30 %          | 65,4        |

La colonne « part en masse » permet de tirer de la masse de la pièce la masse m de chaque métal, seule à diviser par sa masse molaire M.

::: exemple Les deux métaux de la pièce
1. m(Cu) = 0,70 × 250 = 175 g et m(Zn) = 0,30 × 250 = 75 g, car un pourcentage massique est une part de la masse totale.
2. n(Cu) = 175 / 63,5 ≈ 2,76 mol, car on divise par la masse d'une mole de cuivre.
3. n(Zn) = 75 / 65,4 ≈ 1,15 mol, avec la masse molaire du zinc.

:::

::: piege
**Erreur : diviser la masse de toute la pièce par la masse molaire d'un métal.** La balance n'affiche que 250 g, d'où la tentation d'écrire n(Cu) = 250 / 63,5 ≈ 3,94 mol. Ce serait le cas d'une pièce en cuivre pur ; ici seuls 175 g sont du cuivre, et n(Cu) ≈ 2,76 mol.
:::

::: propriete
**Pesée et quantité de matière.** La pesée convient aux solides et aux liquides. La relation s'emploie aussi à l'envers : m = n · M est la masse à peser. Dans un mélange, on raisonne constituant par constituant ; des grammes, des milligrammes ou des kilogrammes se convertissent d'abord en grammes.
:::

::: verifie À toi : préparer la pesée
Quelle masse de chlorure de potassium KCl (M = 74,6 g·mol⁻¹) faut-il peser pour disposer de 0,150 mol ?

---

La relation se renverse : m = n · M = 0,150 × 74,6 ≈ 11,2 g.
:::

::: retenir
La pesée donne n = m / M, avec la masse m du seul constituant étudié, en grammes.
:::

## 🎈 Le volume d'un gaz

Un gaz pèse peu et se manipule mal sur une balance, mais son volume se lit facilement. Un ballon contient 6,0 L d'hélium à 25 °C.
Combien de moles cela fait-il ?

::: definition
**Volume molaire** — Le volume molaire V_M est le volume occupé par une mole, en L·mol⁻¹. Il vaut 24 L·mol⁻¹ pour tout gaz à 25 °C sous 1,013·10⁵ Pa, et 22,4 L·mol⁻¹ à 0 °C sous la même pression. Pour un gaz de volume V :
$$ n = V / V_M $$
:::

::: figure Deux gaz différents, même volume, mêmes conditions : même quantité de matière
<svg viewBox="0 0 340 180"><title>Deux flacons de 6,0 L à 25 °C, l'un d'hélium, l'autre de dioxyde de carbone : 0,25 mol dans chacun</title>
<rect x="30" y="35" width="120" height="90" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.4"/>
<path d="M80 35 V20 H100 V35" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="90" y="75" text-anchor="middle" font-size="15" fill="#0f172a">He</text>
<text x="90" y="100" text-anchor="middle" font-size="12" fill="#0f172a">6,0 L ; 25 °C</text>
<text x="90" y="147" text-anchor="middle" font-size="12" fill="#0f172a">hélium</text>
<text x="90" y="166" text-anchor="middle" font-size="12" fill="#0f172a">0,25 mol</text>
<rect x="190" y="35" width="120" height="90" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.4"/>
<path d="M240 35 V20 H260 V35" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="250" y="75" text-anchor="middle" font-size="15" fill="#0f172a">CO₂</text>
<text x="250" y="100" text-anchor="middle" font-size="12" fill="#0f172a">6,0 L ; 25 °C</text>
<text x="250" y="147" text-anchor="middle" font-size="12" fill="#0f172a">dioxyde de carbone</text>
<text x="250" y="166" text-anchor="middle" font-size="12" fill="#0f172a">0,25 mol</text>
</svg>
:::

Les deux flacons ont le même V et le même V_M : le quotient V / V_M est identique, quel que soit le gaz.

::: exemple Le ballon d'hélium
1. Le gaz est à 25 °C sous la pression atmosphérique : on prend V_M = 24 L·mol⁻¹.
2. V = 6,0 L est déjà en litres, l'unité de V_M.
3. n = V / V_M = 6,0 / 24 = 0,25 mol, car chaque mole occupe 24 L.

:::

::: piege
**Erreur : utiliser le volume molaire des gaz pour un liquide.** Un briquet contient 5,0 mL de butane liquide (M = 58 g·mol⁻¹, ρ = 0,58 g·mL⁻¹). Comme le butane est « un gaz » dans la vie courante, on écrit n = 0,0050 / 24 ≈ 2,1·10⁻⁴ mol. Or sous cette forme il est liquide : il pèse 5,0 × 0,58 = 2,9 g, soit n = 2,9 / 58 = 0,050 mol, plus de deux cents fois plus.
:::

::: propriete
**Gaz et volume molaire.** V et V_M se rapportent aux mêmes température et pression. Le volume se convertit en litres : 1 L = 1 000 cm³ = 1 000 mL. La relation inverse V = n · V_M donne le volume qu'occupera un gaz formé.
:::

::: verifie À toi : des centimètres cubes
Une électrolyse fournit 360 cm³ de dihydrogène à 25 °C. Quelle quantité de gaz a-t-on obtenue ?

---

360 cm³ = 0,360 L et les conditions sont celles de V_M = 24 L·mol⁻¹ : n = 0,360 / 24 = 0,015 mol.
:::

::: retenir
Pour un gaz seulement : n = V / V_M, avec V_M = 24 L·mol⁻¹ à 25 °C.
:::

## 🧊 Le volume d'un solide ou d'un liquide

On plonge un morceau d'aluminium irrégulier dans une éprouvette : l'eau monte de 40,0 mL à 55,0 mL.
Comment en déduire la quantité d'aluminium sans balance ?

::: definition
**Masse volumique** — La masse volumique ρ d'une espèce est la masse de l'unité de volume, en g·cm⁻³ (ou g·mL⁻¹). Pour un échantillon de volume V :
$$ m = ρ · V $$
La quantité de matière suit par n = m / M.
:::

::: figure Mesure du volume d'un solide par déplacement d'eau
<svg viewBox="0 0 340 200"><title>Une éprouvette indique 40,0 mL d'eau, puis 55,0 mL une fois le morceau d'aluminium immergé</title>
<rect x="61" y="90" width="58" height="80" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M60 30 V170 H120 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M60 90 H120" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="126" y="94" text-anchor="start" font-size="12" fill="#0f172a">40,0 mL</text>
<rect x="211" y="60" width="58" height="110" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M210 30 V170 H270 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M210 60 H270" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="276" y="64" text-anchor="start" font-size="12" fill="#0f172a">55,0 mL</text>
<rect x="225" y="135" width="30" height="34" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<text x="240" y="156" text-anchor="middle" font-size="13" fill="#0f172a">Al</text>
<text x="90" y="192" text-anchor="middle" font-size="12" fill="#0f172a">avant</text>
<text x="240" y="192" text-anchor="middle" font-size="12" fill="#0f172a">après immersion</text>
</svg>
:::

La différence des deux niveaux est le volume V du métal qu'il faut introduire dans m = ρ · V.

::: exemple Le morceau d'aluminium
Données : ρ(Al) = 2,70 g·cm⁻³ ; M(Al) = 27 g·mol⁻¹.

1. V = 55,0 − 40,0 = 15,0 mL = 15,0 cm³, car le solide immergé déplace son propre volume.
2. m = ρ · V = 2,70 × 15,0 = 40,5 g, car chaque cm³ pèse 2,70 g.
3. n = m / M = 40,5 / 27 = 1,50 mol.

:::

::: piege
**Erreur : diviser le volume par la masse molaire.** On écrit n = 15,0 / 27 ≈ 0,56 mol parce que le volume est la seule grandeur mesurée. Des cm³ divisés par des g·mol⁻¹ ne donnent pas des moles : il faut d'abord la masse, grâce à ρ.
:::

::: methode
**Partir d'un volume de solide ou de liquide.**

1. Mesurer V : éprouvette graduée ou pipette pour un liquide, déplacement d'eau (ou dimensions) pour un solide.
2. Accorder les unités : ρ en g·cm⁻³ avec V en cm³.
3. Calculer m = ρ · V, puis n = m / M.

:::

::: verifie À toi : un cube d'acier doux
Un cube de fer d'arête 2,0 cm a pour masse volumique 7,87 g·cm⁻³ (M = 55,8 g·mol⁻¹). Combien de moles de fer contient-il ?

---

V = 2,0³ = 8,0 cm³, donc m = 7,87 × 8,0 ≈ 63 g et n = 63 / 55,8 ≈ 1,13 mol.
:::

::: retenir
Solide ou liquide : m = ρ · V, puis n = m / M.
:::

## 🍬 Le soluté d'une solution

À la sucrerie, les betteraves découpées livrent un jus contenant en masse 13 % de saccharose C₁₂H₂₂O₁₁, de masse volumique 1,2 g·cm⁻³.
Quelle quantité de sucre chaque litre de jus transporte-t-il ?

::: definition
**Concentrations** — La concentration molaire C d'un soluté est sa quantité de matière par litre de solution ; la concentration massique C_m est sa masse par litre de solution. Pour un volume V de solution :
$$ n = C · V $$
$$ C_m = C · M $$
:::

::: exemple Le litre de jus sucré
Donnée : M(saccharose) = 342 g·mol⁻¹.

1. Un litre de jus, soit 1 000 cm³, pèse 1,2 × 1 000 = 1 200 g.
2. Il contient 13 % de cette masse en sucre : 0,13 × 1 200 = 156 g, donc C_m = 156 g·L⁻¹.
3. C = C_m / M = 156 / 342 ≈ 0,456 mol·L⁻¹.
4. Dans 250 mL, n = C · V = 0,456 × 0,250 ≈ 0,114 mol.

:::

::: piege
**Erreur : prendre des grammes par litre pour des moles par litre.** 156 et 0,456 se lisent tous deux « par litre ». Annoncer C = 156 mol·L⁻¹ mettrait plus de 50 kg de sucre dans un litre : la valeur 156 est C_m, à diviser par M.
:::

::: propriete
**Quantité de soluté.** V est le volume de la solution, pas celui de l'eau versée, et s'exprime en litres. Un pourcentage massique ne devient une concentration qu'avec la masse volumique de la solution.
:::

::: verifie À toi : le sirop avant cristallisation
Après évaporation, le sirop contient 65 % de saccharose en masse et sa masse volumique est 1,5 g·cm⁻³. Quelle est sa concentration molaire ?

---

Un litre pèse 1 500 g et porte 0,65 × 1 500 = 975 g de sucre : C = 975 / 342 ≈ 2,85 mol·L⁻¹.
:::

::: retenir
Dans une solution : n = C · V, et C_m = C · M.
:::

## 🧪 Diluer une solution mère

Au laboratoire, il faut 250 mL de chlorure de sodium à 0,020 mol·L⁻¹. L'étagère porte trois flacons : A (20 mL à 0,10 mol·L⁻¹), B (500 mL à 0,010 mol·L⁻¹) et C (100 mL à 0,080 mol·L⁻¹).
Lequel permet de la préparer ?

::: definition
**Dilution** — Ajouter de l'eau à un volume V₀ d'une solution mère de concentration C₀ donne une solution de volume V et de concentration C, avec la même quantité de soluté :
$$ C₀ · V₀ = C · V $$
:::

| Flacon | n disponible (mol) | Concentration suffisante ? |
| ------ | ------------------ | -------------------------- |
| A      | 2,0·10⁻³           | oui                        |
| B      | 5,0·10⁻³           | non                        |
| C      | 8,0·10⁻³           | oui                        |

Le tableau lit la relation de deux façons : il faut assez de moles (C₀ · V₀) et une concentration C₀ au moins égale à C.

::: exemple Choisir puis prélever
1. Il faut n = C · V = 0,020 × 0,250 = 5,0·10⁻³ mol.
2. A n'en contient pas assez ; B est moins concentrée que la solution voulue, et l'eau ne peut que l'appauvrir.
3. Avec C : V₀ = n / C₀ = 5,0·10⁻³ / 0,080 = 0,0625 L, soit 62,5 mL.
4. On verse ces 62,5 mL (burette graduée de 50 mL, en deux fois) dans une fiole jaugée de 250 mL, on complète au trait et on agite.

:::

::: piege
**Erreur : prendre l'eau ajoutée pour le volume final.** On verse environ 187,5 mL d'eau, et l'on est tenté d'écrire C = 5,0·10⁻³ / 0,1875. Le soluté occupe toute la fiole : V = 250 mL.
:::

::: methode
**Choisir et diluer.**

1. Calculer la quantité n que la solution finale doit contenir.
2. Écarter les solutions moins concentrées que C ou contenant moins de n.
3. Prélever V₀ = n / C₀, compléter au volume V dans une fiole jaugée, agiter.

:::

::: verifie À toi : une gamme de KCl
Avec une solution étalon à 1,2·10⁻² mol·L⁻¹, quel volume faut-il verser dans une fiole de 50 mL pour obtenir 1,8·10⁻³ mol·L⁻¹ ?

---

V₀ = C · V / C₀ = 1,8·10⁻³ × 50 / 1,2·10⁻² = 7,5 mL : la quantité de soluté est la même avant et après.
:::

::: retenir
La dilution conserve le soluté : C₀ · V₀ = C · V.
:::

## 🔌 La conductance d'une portion de solution

Dans un atelier de traitement de surface, l'eau de rinçage se charge peu à peu d'ions. Un courant la traverse d'autant mieux qu'elle est chargée.
Quel nombre mesure cette aptitude ?

::: definition
**Conductance** — Une portion de solution électrolytique placée entre deux électrodes se comporte comme un conducteur ohmique. Sa conductance G est l'inverse de sa résistance R, en siemens (S) :
$$ G = 1 / R = I / U $$
:::

::: figure Montage conductimétrique : la cellule est formée de deux électrodes planes de platine, parallèles et à distance fixe
<svg viewBox="0 0 340 215"><title>Montage de mesure : le GBF alimente la cellule, l'ampèremètre A est en série, le voltmètre V est en dérivation entre les deux électrodes plongées dans la solution S</title>
<path d="M40 90 V30 H125" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="140" cy="30" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<text x="140" y="35" text-anchor="middle" font-size="12" fill="#0f172a">A</text>
<path d="M155 30 H230 V95" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="40" cy="105" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<text x="40" y="110" text-anchor="middle" font-size="16" fill="#0f172a">~</text>
<text x="48" y="138" text-anchor="start" font-size="12" fill="#0f172a">GBF</text>
<path d="M40 120 V165 H105 V70 H180 V95" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="151" y="126" width="108" height="59" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M150 110 V185 H260 V110" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="177" y="95" width="6" height="70" fill="#475569" stroke="none" stroke-width="1.4"/>
<rect x="227" y="95" width="6" height="70" fill="#475569" stroke="none" stroke-width="1.4"/>
<path d="M180 70 H190" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="205" cy="70" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<text x="205" y="75" text-anchor="middle" font-size="12" fill="#0f172a">V</text>
<path d="M220 70 H230" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="268" y="140" text-anchor="start" font-size="12" fill="#0f172a">cellule</text>
<text x="205" y="202" text-anchor="middle" font-size="12" fill="#0f172a">solution S</text>
</svg>
:::

Sur le schéma, A donne l'intensité I et V la tension U de la formule. Le générateur basse fréquence (GBF) délivre une tension sinusoïdale, d'environ 500 Hz : les appareils affichent des valeurs efficaces.

::: exemple L'eau d'un bac de rinçage
Lectures : U = 1,5 V et I = 4,2 mA.

1. I = 4,2·10⁻³ A, car les siemens viennent d'ampères divisés par des volts.
2. G = I / U = 4,2·10⁻³ / 1,5 = 2,8·10⁻³ S = 2,8 mS.
3. La résistance vaut R = 1 / G ≈ 357 Ω.

:::

::: piege
**Erreur : appeler conductance le quotient U / I.** Ce quotient, familier depuis la loi d'Ohm, vaut ici 357 : c'est R, en ohms. La conductance est son inverse, I / U, en siemens.
:::

::: propriete
**Ce dont dépend G.** La conductance dépend de la nature de l'électrolyte, de sa concentration, de la température et de la cellule utilisée. Deux valeurs de G ne renseignent sur les concentrations que si tout le reste est identique.
:::

::: verifie À toi : retrouver l'intensité
Une portion de solution a G = 5,0 mS et reçoit une tension de 2,0 V. Quelle intensité la traverse ?

---

I = G · U = 5,0·10⁻³ × 2,0 = 1,0·10⁻² A, soit 10 mA.
:::

::: retenir
Conductance : G = 1 / R = I / U, en siemens.
:::

## 📈 La courbe d'étalonnage

Une eau contient du nitrate de potassium, seul électrolyte dissous, en quantité inconnue. Sa conductance, 0,725 mS, ne dit rien tant qu'on ne la compare pas à des solutions connues.
Comment passer de ce nombre à une concentration ?

::: definition
**Courbe d'étalonnage** — On mesure G, avec la même cellule et à la même température, pour des solutions titrées (de concentrations connues) d'un même électrolyte. Aux faibles concentrations, les points de G = f(C) sont alignés avec l'origine :
$$ G = k · C $$
:::

::: figure Étalonnage et lecture d'une concentration inconnue (valeurs d'illustration)
<svg viewBox="0 0 340 220"><title>Courbe d'étalonnage du nitrate de potassium : cinq points alignés avec l'origine ; la conductance Gx = 0,725 mS est reportée jusqu'à la droite puis sur l'axe des concentrations, en Cx</title>
<path d="M45 20 V180 H325" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="52" y="18" text-anchor="start" font-size="12" fill="#0f172a">G (mS)</text>
<text x="325" y="212" text-anchor="end" font-size="12" fill="#0f172a">C (mmol·L⁻¹)</text>
<path d="M105 180 V185" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="105" y="197" text-anchor="middle" font-size="12" fill="#0f172a">2</text>
<path d="M165 180 V185" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="165" y="197" text-anchor="middle" font-size="12" fill="#0f172a">4</text>
<path d="M225 180 V185" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="225" y="197" text-anchor="middle" font-size="12" fill="#0f172a">6</text>
<path d="M285 180 V185" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="285" y="197" text-anchor="middle" font-size="12" fill="#0f172a">8</text>
<path d="M40 120.0 H45" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="36" y="124.0" text-anchor="end" font-size="12" fill="#0f172a">0,5</text>
<path d="M40 60.0 H45" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="36" y="64.0" text-anchor="end" font-size="12" fill="#0f172a">1,0</text>
<path d="M45 180 L285 40.80000000000001" stroke="#2563eb" stroke-width="1.8" fill="none"/>
<circle cx="75" cy="162.6" r="3.5" fill="#0f172a"/>
<circle cx="105" cy="145.2" r="3.5" fill="#0f172a"/>
<circle cx="165" cy="110.4" r="3.5" fill="#0f172a"/>
<circle cx="225" cy="75.6" r="3.5" fill="#0f172a"/>
<circle cx="285" cy="40.8" r="3.5" fill="#0f172a"/>
<path d="M45 93 H195 V180" stroke="#b91c1c" stroke-width="1.4" fill="none" stroke-dasharray="5 4"/>
<text x="50" y="87.0" text-anchor="start" font-size="12" fill="#0f172a">Gx = 0,725</text>
<text x="195" y="197" text-anchor="middle" font-size="12" fill="#0f172a">Cx</text>
</svg>
:::

Sur la courbe, k est la pente de la droite ; le pointillé part de Gx, rejoint la droite et descend jusqu'à Cx.

::: exemple L'eau au nitrate de potassium
Gamme (C en mmol·L⁻¹ ; G en mS) : (1 ; 0,145), (2 ; 0,290), (4 ; 0,580), (6 ; 0,870), (8 ; 1,160).

1. Le quotient G / C vaut 0,145 pour les cinq points : G est proportionnelle à C, avec k = 0,145 mS·L·mmol⁻¹.
2. Gx = 0,725 mS se situe entre deux points de la gamme : la lecture est permise.
3. Cx = Gx / k = 0,725 / 0,145 = 5,0 mmol·L⁻¹.
4. Dans 200 mL de cette eau, n = C · V = 5,0·10⁻³ × 0,200 = 1,0·10⁻³ mol.

:::

::: piege
**Erreur : prolonger la droite au-delà du dernier étalon.** Pour une solution de G = 3,0 mS, on serait tenté de calculer 3,0 / 0,145. Or rien n'a été vérifié au-delà de 8 mmol·L⁻¹, où la proportionnalité peut cesser : la droite ne vaut que dans le domaine de la gamme. De même, sous le premier étalon, on complète la gamme par des solutions plus diluées.
:::

::: methode
**Exploiter un étalonnage.**

1. Tracer G = f(C) et vérifier l'alignement avec l'origine.
2. Mesurer l'inconnue dans les mêmes conditions que la gamme.
3. Lire C sur la courbe (ou calculer G / k), puis n = C · V.

:::

::: verifie À toi : une seconde eau
Une autre eau, mesurée dans les mêmes conditions, donne G = 0,435 mS. Quelle quantité de KNO₃ contiennent 500 mL ?

---

C = 0,435 / 0,145 = 3,0 mmol·L⁻¹, dans la gamme ; n = 3,0·10⁻³ × 0,500 = 1,5·10⁻³ mol.
:::

::: retenir
Dans le domaine étalonné, G = k · C : la courbe convertit une conductance en concentration.
:::

## 💉 Solution trop concentrée : diluer avant de mesurer

Contre une carence en potassium (hypokaliémie), on administre du chlorure de potassium, dilué dans une perfusion. Une ampoule de 10,0 mL annonce 0,75 g de KCl ; la gamme étalon disponible va de 0,40 à 2,4 mmol·L⁻¹.
Comment vérifier l'étiquette ?

::: definition
**Facteur de dilution** — C'est le nombre F de fois que la concentration est divisée : F = C / C_d = V / V₀. Après lecture de la concentration C_d de la solution diluée :
$$ C = F · C_d $$
:::

| Grandeur           | Ampoule      | Solution diluée 500 fois |
| ------------------ | ------------ | ------------------------ |
| C attendue (KCl)   | ≈ 1,0 mol·L⁻¹ | ≈ 2,0 mmol·L⁻¹          |
| Dans la gamme ?    | non          | oui                      |

L'étiquette sert seulement à prévoir un F convenable ; c'est la mesure qui jugera.

::: exemple Contrôler l'ampoule
Droite de la gamme : G = 0,150 × C (G en mS, C en mmol·L⁻¹). M(KCl) = 74,6 g·mol⁻¹.

1. C attendue = 0,75 / (74,6 × 0,0100) ≈ 1,0 mol·L⁻¹, environ 400 fois le plus grand étalon : on choisit F = 500 (1,0 mL complété à 500 mL).
2. La solution diluée donne G_d = 0,297 mS, d'où C_d = 0,297 / 0,150 = 1,98 mmol·L⁻¹, dans la gamme.
3. C = F · C_d = 500 × 1,98 = 990 mmol·L⁻¹ = 0,990 mol·L⁻¹.
4. m = C · V · M = 0,990 × 0,0100 × 74,6 ≈ 0,74 g : à 2 % près, l'étiquette est confirmée.

:::

::: piege
**Erreur : s'arrêter à la concentration de la solution diluée.** La courbe donne 1,98 mmol·L⁻¹, soit seulement 1,5 mg de KCl dans 10 mL. Ce nombre décrit la solution mesurée : on multiplie par F pour revenir à l'ampoule.
:::

::: methode
**Quand G risque de dépasser la gamme.**

1. Estimer l'ordre de grandeur de C.
2. Choisir F pour que C / F tombe entre le plus petit et le plus grand étalon.
3. Mesurer la solution diluée, lire C_d, calculer C = F · C_d.

:::

::: verifie À toi : encore trop concentrée
Une solution déjà diluée 20 fois donne G = 3,9 mS, alors que le dernier étalon est à 1,2 mS. On la dilue encore 4 fois. La nouvelle mesure devrait-elle entrer dans la gamme, et par quel facteur total faudra-t-il multiplier la concentration lue ?

---

G devrait être divisée par 4 environ : 3,9 / 4 ≈ 1,0 mS, sous 1,2 mS, donc dans la gamme. Les facteurs se multiplient : F = 20 × 4 = 80.
:::

::: retenir
Hors gamme : diluer F fois, lire C_d, puis C = F · C_d.
:::

> 🏆 Balance, éprouvette ou conductimètre : tu sais désormais transformer chaque mesure en quantité de matière, et vérifier qu'elle a été faite dans de bonnes conditions.
