# ⚗️ Doser par une réaction — le laboratoire de contrôle

> 💡 «Une étiquette annonce une teneur ; le laboratoire la vérifie, goutte après goutte.»

Une usine reçoit des cuves de déboucheur, de détartrant et de fioul. Avant de les accepter, son laboratoire doit répondre : la teneur annoncée est-elle la bonne ? Sept notions donnent la méthode : la réaction de dosage, l'équivalence acide base, la relation entre volumes et concentrations, le protocole, le retour au produit vendu, le dosage au permanganate et la lecture des proportions d'une équation. On suppose acquis les ions H₃O⁺ et OH⁻, les couples Ox/Red et leurs demi-équations, et les relations n = C × V, n = m / M et n = V / V_M.

## 🧪 La réaction de dosage

Un bidon de déboucheur arrive à l'atelier. On connaît la nature du produit, de la soude, mais sa concentration reste à vérifier.
Comment faire « compter » les ions OH⁻ d'un échantillon par une réaction ?

::: definition
**Doser** — Trouver la quantité de matière (ou la concentration) d'une entité dissoute en la faisant réagir avec une autre, de quantité connue. La transformation utilisée est la **réaction de dosage**.
Le volume mesuré d'échantillon que l'on analyse est la **prise d'essai** ; on lui ajoute un **réactif titrant**, solution dont la concentration est déjà connue.
:::

::: figure Les deux solutions d'un dosage : l'une a une concentration connue, l'autre une concentration à trouver
<svg viewBox="0 0 360 170"><title>Prise d'essai et réactif titrant réunis par la réaction de dosage</title>
<rect x="10" y="20" width="150" height="72" rx="6" fill="#fef9c3" stroke="#0f172a" stroke-width="1.4"/>
<text x="85" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Prise d'essai</text>
<text x="85" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">volume V_A connu</text>
<text x="85" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412">concentration C_A = ?</text>
<rect x="200" y="20" width="150" height="72" rx="6" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.4"/>
<text x="275" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Réactif titrant</text>
<text x="275" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">concentration C_B connue</text>
<text x="275" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">volume versé : lu</text>
<path d="M85 94 V115" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="85,122 80,113 90,113" fill="#0f172a"/>
<path d="M275 94 V115" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="275,122 270,113 280,113" fill="#0f172a"/>
<rect x="30" y="124" width="300" height="34" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="180" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">réaction de dosage : rapide et totale</text>
</svg>
:::

Sur le schéma, C_A est la seule grandeur inconnue : le volume de réactif titrant consommé va permettre de la calculer.

::: exemple Contrôler la soude avec de l'acide chlorhydrique
Données : prise d'essai de soude, réactif titrant : acide chlorhydrique de concentration connue.

1. La prise contient Na⁺ et OH⁻ ; le réactif titrant apporte H₃O⁺ et Cl⁻, car l'acide et la base sont forts, donc totalement ionisés.
2. On mesure une hausse de température : une réaction exothermique a lieu, H₃O⁺ + OH⁻ → 2 H₂O. Elle est instantanée et totale.
3. Na⁺ et Cl⁻ ne sont pas transformés : ce sont des **ions spectateurs**, absents de l'équation de dosage.

:::

::: piege
**Erreur : accepter une réaction lente, « puisqu'elle va jusqu'au bout ».** La totalité rassure, alors on oublie la vitesse. Or on juge la fin du dosage à l'œil, juste après chaque goutte : si la transformation traîne, la teinte change en retard et l'on a déjà versé trop de réactif.
:::

::: propriete
**Ce qu'on exige d'une réaction de dosage** : elle est **rapide** et **totale**, et c'est la seule que subisse le réactif titrant.
Cas limite : l'oxydation du fer à l'air humide est bien trop lente ; elle ne peut pas servir au dosage.
:::

::: verifie À toi : détartrant et potasse
Un détartrant à base d'acide sulfamique, un monoacide fort, est dosé par de la potasse (K⁺, OH⁻). Quelle est l'équation de dosage ? Quel est le rôle de K⁺ ?

---

L'acide fort fournit H₃O⁺, la base fournit OH⁻ : H₃O⁺ + OH⁻ → 2 H₂O. L'ion K⁺ ne réagit pas, c'est un ion spectateur.
:::

::: retenir
Doser, c'est exploiter une réaction rapide et totale entre la prise d'essai et un réactif titrant connu.
:::

## 🎯 L'équivalence acide base et ses signes

Dans un bac de rejets, un opérateur veut rendre neutre une potasse usée en lui ajoutant de l'acide chlorhydrique, avant de la rejeter.
Quand les ions H₃O⁺ et OH⁻ se sont-ils exactement compensés, et comment le voir ?

::: definition
**Équivalence acide base** — État du mélange où la quantité de OH⁻ apportée par la base est égale à la quantité de H₃O⁺ apportée par l'acide : les réactifs sont en proportions stœchiométriques.
Le **bleu de bromothymol** (BBT), un indicateur coloré, est jaune en milieu acide, vert au voisinage de pH = 7 et bleu en milieu basique.
:::

::: figure Ce que montrent le BBT et le pH-mètre quand on verse la soude dans 10 mL d'acide, toutes deux à 0,010 mol·L⁻¹
<svg viewBox="0 0 360 150"><title>Teinte du BBT selon le volume de soude versé</title>
<rect x="20" y="50" width="158" height="34" rx="0" fill="#fde047" stroke="#0f172a" stroke-width="1.4"/>
<rect x="178" y="50" width="4" height="34" rx="0" fill="#86efac" stroke="#0f172a" stroke-width="1.4"/>
<rect x="182" y="50" width="158" height="34" rx="0" fill="#93c5fd" stroke="#0f172a" stroke-width="1.4"/>
<text x="94" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">jaune : H₃O⁺ en excès</text>
<text x="266" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">bleu : OH⁻ en excès</text>
<path d="M180 26 V41" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="180,48 175,39 185,39" fill="#0f172a"/>
<text x="180" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#166534">équivalence : vert</text>
<path d="M164 84 V96" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M180 84 V96" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M196 84 V96" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="154" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">9 mL</text>
<text x="180" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">10 mL</text>
<text x="208" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">11 mL</text>
<text x="92" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pH = 3,3 à 9 mL</text>
<text x="272" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pH = 10,7 à 11 mL</text>
<text x="180" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pH = 7 à 10 mL</text>
</svg>
:::

La figure montre un **saut de pH** : entre 9 et 11 mL de soude versés, le pH passe brusquement de 3,3 à 10,7, et la teinte vire. Un pH = 7 signifie [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ à 25 °C.

::: exemple L'échantillon est-il neutre ?
Données : essai sur un échantillon, 30,0 mL de potasse à 0,040 mol·L⁻¹ et 8,0 mL d'acide chlorhydrique à 0,20 mol·L⁻¹, avec du BBT.

1. n(OH⁻) = 0,040 × 30,0 × 10⁻³ = 1,2 × 10⁻³ mol, car n = C × V avec V en litres.
2. n(H₃O⁺) = 0,20 × 8,0 × 10⁻³ = 1,6 × 10⁻³ mol.
3. La réaction consomme une mole de chaque : il reste 4,0 × 10⁻⁴ mol de H₃O⁺. Le mélange est acide, le BBT est jaune.
4. Pour atteindre l'équivalence, il faut encore 4,0 × 10⁻⁴ mol de OH⁻, soit 4,0 × 10⁻⁴ / 0,040 = 1,0 × 10⁻² L = 10 mL de potasse.

:::

::: piege
**Erreur : juger le mélange sur les volumes.** « On a mis bien plus de potasse que d'acide, donc c'est basique » : le volume saute aux yeux. Seules les quantités de matière comptent ; ici les 30,0 mL de potasse apportent moins d'ions OH⁻ que les 8,0 mL d'acide n'apportent d'ions H₃O⁺.
:::

::: propriete
**Trois situations.** Acide en excès : BBT jaune. Équivalence : BBT vert, pH = 7 à 25 °C pour un acide fort et une base forte. Base en excès : BBT bleu.
À l'équivalence, il ne reste dans l'eau que les ions spectateurs : avec la potasse et l'acide chlorhydrique, c'est une solution de chlorure de potassium. Si l'on évapore l'eau, on recueille ce sel, KCl.
Cas limite : quand la base est dans le récipient et l'acide est versé, les teintes se succèdent dans l'autre sens, bleu, vert, puis jaune.
:::

::: verifie À toi : acide nitrique et soude
On mélange 15,0 mL d'acide nitrique à 0,020 mol·L⁻¹ et 12,0 mL de soude à 0,030 mol·L⁻¹. Teinte du BBT ?

---

n(H₃O⁺) = 0,020 × 15,0 = 0,30 mmol ; n(OH⁻) = 0,030 × 12,0 = 0,36 mmol. Il reste 0,06 mmol de OH⁻ : milieu basique, BBT bleu.
:::

::: retenir
À l'équivalence, n(H₃O⁺) apporté = n(OH⁻) apporté ; on compare des quantités, pas des volumes.
:::

## 🧮 Des deux volumes à la concentration

Un bain de décapage à l'acide nitrique doit être contrôlé. On en prélève 20,0 mL ; le BBT vire quand on a versé 13,6 mL de soude à 0,250 mol·L⁻¹.
Comment tirer de ces trois nombres la concentration du bain ?

::: definition
**Volume à l'équivalence** — Volume de réactif titrant versé quand l'équivalence est atteinte, noté V_BE pour une base et V_AE pour un acide.
Pour un monoacide fort (C_A, V_A) dosé par une monobase forte (C_B), la relation s'écrit :
C_A × V_A = C_B × V_BE
:::

| | Prise d'essai (acide) | Versé à l'équivalence (base) |
| --- | --- | --- |
| Concentration | C_A (cherchée) | C_B (connue) |
| Volume | V_A = 20,0 mL | V_BE = 13,6 mL |
| Quantité d'ions | n(H₃O⁺) = C_A × V_A | n(OH⁻) = C_B × V_BE |

À l'équivalence, la dernière ligne du tableau donne deux quantités égales.

::: exemple La concentration du bain
1. Équation H₃O⁺ + OH⁻ → 2 H₂O : un ion pour un ion, donc n(H₃O⁺) = n(OH⁻).
2. On remplace par les produits : C_A × 20,0 = 0,250 × 13,6, les volumes restant tous deux en mL.
3. On isole : C_A = 0,250 × 13,6 / 20,0 = 0,170 mol·L⁻¹.
4. Contrôle : on a versé moins de base que la prise d'essai, l'acide est donc moins concentré que la soude ✓.

:::

::: piege
**Erreur : échanger les volumes, C_A = C_B × V_A / V_BE.** Les deux volumes se ressemblent sur le brouillon. La règle : chaque concentration se multiplie par le volume de **sa** solution. L'erreur donnerait ici 0,368 mol·L⁻¹, plus que la soude, alors qu'on a versé moins de soude que la prise d'essai. Autre erreur : écrire C_A = C_B ; ce sont les quantités qui sont égales.
:::

::: propriete
**Dans les deux sens.** Acide dosé : C_A = C_B × V_BE / V_A. Base dosée : C_B = C_A × V_AE / V_B.
Cas limite : si la prise d'essai contient deux acides forts, la soude les neutralise tous les deux, et n(OH⁻) = n(H₃O⁺) total, somme des deux apports.
:::

::: verifie À toi : prévoir un volume
On dosera 20,0 mL de potasse à environ 0,120 mol·L⁻¹ par de l'acide nitrique à 0,150 mol·L⁻¹. Quel volume d'acide attendre ?

---

n(OH⁻) = 0,120 × 20,0 = 2,40 mmol. Il faut autant de H₃O⁺ : V_AE = 2,40 / 0,150 = 16,0 mL.
:::

::: retenir
C_A × V_A = C_B × V_BE : chaque concentration avec son volume.
:::

## 🔬 Le protocole au poste de dosage

Deux techniciens dosent le même échantillon et trouvent des volumes différents : l'un a versé la soude d'un seul jet, l'autre goutte à goutte.
Quels gestes rendent le volume à l'équivalence fiable ?

::: definition
**Verrerie de dosage** — La **pipette**, munie d'une propipette, prélève un volume précis d'échantillon ; l'**erlenmeyer** le contient avec quelques gouttes d'indicateur ; la **burette graduée** délivre le réactif goutte à goutte et indique le volume écoulé.
:::

::: figure Le montage d'un dosage
<svg viewBox="0 0 300 250"><title>Burette au-dessus d'un erlenmeyer posé sur un agitateur magnétique</title>
<rect x="92" y="14" width="22" height="110" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<rect x="94" y="44" width="18" height="78" rx="0" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M95 30 H104 M95 44 H108 M95 58 H104 M95 72 H104 M95 86 H104 M95 100 H104" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M98 124 L101 146 H105 L108 124" stroke="#0f172a" stroke-width="1.6" fill="#e0f2fe"/>
<rect x="84" y="128" width="38" height="7" rx="2" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.4"/>
<path d="M92 160 V178 L62 214 H144 L114 178 V160" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<path d="M76 197 L64 212 H142 L130 197 Z" stroke="none" stroke-width="1.6" fill="#fef9c3"/>
<path d="M92 208 H114" stroke="#0f172a" stroke-width="4" fill="none"/>
<rect x="50" y="216" width="106" height="24" rx="6" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.4"/>
<text x="103" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">agitateur</text>
<text x="200" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">burette graduée :</text>
<text x="200" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">réactif titrant</text>
<path d="M150 50 H116" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="218" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">robinet</text>
<path d="M194 124 L124 131" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<text x="222" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">erlenmeyer : prise</text>
<text x="222" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">d'essai et indicateur</text>
<path d="M165 190 H128" stroke="#0f172a" stroke-width="1.6" fill="none"/>
</svg>
:::

Sur la figure, la burette fournit V_BE, lu à la base du ménisque ; l'agitation mélange chaque goutte aussitôt.

::: exemple Exploiter une série d'essais
Données : 20,0 mL d'acide chlorhydrique, soude à 0,0400 mol·L⁻¹ ; essai rapide : virage vers 23 mL ; essais précis : 21,6 mL, 21,8 mL et 21,7 mL.

1. L'essai rapide, par grosses portions, situe seulement le virage : on ne l'utilise pas dans le calcul.
2. Aux essais précis, on verse d'un coup environ 21 mL, puis goutte à goutte, car le virage ne peut plus être dépassé que d'une goutte.
3. On prend la moyenne des essais précis : V_BE = (21,6 + 21,8 + 21,7) / 3 = 21,7 mL.
4. C_A = 0,0400 × 21,7 / 20,0 = 0,0434 mol·L⁻¹.

:::

::: piege
**Erreur : faire la moyenne de tous les volumes, essai rapide compris.** Plus il y a de mesures, plus la moyenne paraît sûre. Mais l'essai rapide dépasse presque toujours le virage : ici on trouverait (23 + 21,6 + 21,8 + 21,7) / 4 = 22,0 mL au lieu de 21,7 mL.
:::

::: methode
**Préparer et mener le dosage.**
1. Rincer la burette à l'eau distillée, puis avec un peu de réactif titrant.
2. La remplir au-dessus du zéro, puis ajuster le zéro en ouvrant le robinet.
3. Rincer la pipette avec la solution à doser, prélever la prise d'essai, ajouter l'indicateur, agiter. L'erlenmeyer, lui, se rince à l'eau distillée seulement : rincé avec la solution à doser, il garderait des ions en trop.
4. Faire un essai rapide, puis des essais précis dont on fait la moyenne.
Cas limite : de l'eau distillée ajoutée dans l'erlenmeyer ne change rien, la quantité d'ions de la prise d'essai reste la même.
:::

::: verifie À toi : la burette mal rincée
Un élève remplit la burette de soude sans l'avoir rincée avec la soude : elle contenait de l'eau. Sa concentration d'acide sera-t-elle trop grande ou trop petite ?

---

La soude est diluée : il en faut un plus grand volume pour apporter la même quantité de OH⁻. Calculé avec la concentration annoncée, C_A sort trop grande.
:::

::: retenir
La prise d'essai à la pipette, le titrant à la burette, un essai rapide puis des essais précis : V_BE = moyenne des essais précis, sans l'essai rapide.
:::

## 🏭 Remonter au produit vendu

Le déboucheur annonce « 20 % en masse de soude ». Trop concentré pour être dosé tel quel, il est d'abord dilué.
Comment passer du volume lu à la burette à un pourcentage en masse ?

::: definition
**Facteur de dilution** — F = V_fiole / V_prélevé ; la solution vendue a une concentration C = F × C₁, C₁ étant celle de la solution diluée.
**Pourcentage en masse** — Masse de soluté contenue dans 100 g de solution : % = 100 × C × M / ρ, avec ρ la masse d'un litre de solution, en g·L⁻¹.
:::

::: figure Du flacon vendu à la prise d'essai : deux volumes prélevés, une seule dilution
<svg viewBox="0 0 360 150"><title>Chaîne : solution commerciale, fiole jaugée, prise d'essai</title>
<rect x="8" y="30" width="96" height="70" rx="6" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/>
<text x="56" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">flacon vendu</text>
<text x="56" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">C = ?</text>
<text x="56" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">soude ≈ 20 %</text>
<rect x="132" y="30" width="96" height="70" rx="6" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.4"/>
<text x="180" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">fiole de 250 mL</text>
<text x="180" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">C₁ = C / 50</text>
<text x="180" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">eau ajoutée</text>
<rect x="256" y="30" width="96" height="70" rx="6" fill="#fef9c3" stroke="#0f172a" stroke-width="1.4"/>
<text x="304" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">erlenmeyer</text>
<text x="304" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">20,0 mL à C₁</text>
<text x="304" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">+ BBT</text>
<path d="M104 64 H125" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="132,64 123,59 123,69" fill="#0f172a"/>
<path d="M228 64 H249" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="256,64 247,59 247,69" fill="#0f172a"/>
<text x="118" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">5,0 mL</text>
<text x="242" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">20,0 mL</text>
<text x="180" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412">on multiplie C₁ par 50 pour remonter au flacon</text>
</svg>
:::

Sur la chaîne, seul le premier volume, 5,0 mL, et la fiole fixent F ; les 20,0 mL de la prise d'essai servent au calcul de C₁.

::: exemple Le déboucheur est-il conforme ?
Données : 5,0 mL complétés à 250 mL ; 20,0 mL dosés par de l'acide chlorhydrique à 0,100 mol·L⁻¹ ; V_AE = 24,4 mL ; M(NaOH) = 40 g·mol⁻¹ ; ρ = 1220 g·L⁻¹.

1. C₁ = 0,100 × 24,4 / 20,0 = 0,122 mol·L⁻¹ : c'est la solution diluée, celle qu'on a prélevée.
2. F = 250 / 5,0 = 50, donc C = 50 × 0,122 = 6,10 mol·L⁻¹.
3. Un litre de produit contient 6,10 × 40 = 244 g de soude, car m = n × M.
4. % = 100 × 244 / 1220 = 20,0 % : l'étiquette est confirmée ✓.

:::

::: piege
**Erreur : annoncer C₁ comme concentration du produit.** C₁ est le premier résultat du calcul, on s'arrête trop tôt. Pourtant 0,122 mol·L⁻¹ décrit la fiole : le flacon est cinquante fois plus concentré. Comparer deux produits exige de multiplier chacun par son facteur F.
:::

::: propriete
**Diluer conserve la quantité de soluté** : C × V_prélevé = C₁ × V_fiole.
Cas limite : ajouter de l'eau dans l'erlenmeyer après le prélèvement n'introduit aucun facteur F, car on calcule avec la quantité d'ions de la prise d'essai.
:::

::: verifie À toi : un détartrant
10,0 mL sont complétés à 100 mL, puis 10,0 mL de cette solution sont dosés par de la soude à 0,100 mol·L⁻¹ : V_BE = 14,0 mL. Le produit annonce 5 % de HCl (M = 36,5 g·mol⁻¹ ; ρ = 1020 g·L⁻¹). Vérifier.

---

C₁ = 0,100 × 14,0 / 10,0 = 0,140 mol·L⁻¹ ; F = 10, donc C = 1,40 mol·L⁻¹, soit 51,1 g par litre. % = 100 × 51,1 / 1020 = 5,0 % : conforme.
:::

::: retenir
C = F × C₁, puis % en masse = 100 × C × M / ρ.
:::

## 🟣 Le dosage manganimétrique du fer (II)

Un atelier décape des tôles d'acier à l'acide sulfurique. Le bain se charge en ions Fe²⁺, et au-delà d'une certaine teneur il devient inefficace.
Quelle réaction permet de mesurer la quantité de ces ions ?

::: definition
**Dosage manganimétrique** — Dosage qui exploite le pouvoir oxydant de l'ion permanganate MnO₄⁻, violet, en milieu acide ; il se réduit en Mn²⁺, pratiquement incolore.
Les couples MnO₄⁻/Mn²⁺ et Fe³⁺/Fe²⁺ donnent, après égalisation des 5 électrons :
MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O
:::

::: figure 10,0 mL d'ions Fe²⁺ à 0,100 mol·L⁻¹ recevant des ions MnO₄⁻ à 0,0200 mol·L⁻¹
<svg viewBox="0 0 360 170"><title>Couleur du mélange avant, à et après l'équivalence</title>
<path d="M48 30 V52 L20 100 H100 L72 52 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/><path d="M33 78 L21 99 H99 L87 78 Z" fill="#d9f99d" stroke="none"/>
<path d="M168 30 V52 L140 100 H220 L192 52 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/><path d="M153 78 L141 99 H219 L207 78 Z" fill="#f9a8d4" stroke="none"/>
<path d="M288 30 V52 L260 100 H340 L312 52 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/><path d="M273 78 L261 99 H339 L327 78 Z" fill="#c026d3" stroke="none"/>
<text x="60" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">6 mL versés</text>
<text x="180" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">10 mL + 1 goutte</text>
<text x="300" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">14 mL versés</text>
<text x="60" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pas de rose</text>
<text x="180" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">rose persistant</text>
<text x="300" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">violet net</text>
<text x="60" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#3f6212">Fe²⁺ en excès</text>
<text x="180" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#9d174d">équivalence</text>
<text x="300" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#86198f">MnO₄⁻ en excès</text>
</svg>
:::

Sur la figure, tant que Fe²⁺ est en excès, chaque goutte violette se décolore ; la première goutte en trop laisse le rose : le permanganate est son propre indicateur.

::: exemple Le fer (II) d'un bain de décapage
Données : 10,0 mL du bain, acidifiés par de l'acide sulfurique ; KMnO₄ à 0,0200 mol·L⁻¹ ; V_E = 17,2 mL ; M(Fe) = 56 g·mol⁻¹.

1. n(MnO₄⁻) = 0,0200 × 17,2 × 10⁻³ = 3,44 × 10⁻⁴ mol.
2. L'équation impose 5 Fe²⁺ pour 1 MnO₄⁻ : n(Fe²⁺) = 5 × 3,44 × 10⁻⁴ = 1,72 × 10⁻³ mol.
3. C(Fe²⁺) = 1,72 × 10⁻³ / (10,0 × 10⁻³) = 0,172 mol·L⁻¹.
4. Concentration massique : 0,172 × 56 = 9,63 g·L⁻¹ de fer.

:::

::: piege
**Erreur : écrire n(Fe²⁺) = n(MnO₄⁻).** Le dosage acide base a habitué au rapport 1 pour 1. Ici un ion MnO₄⁻ consomme cinq ions Fe²⁺ : sans le facteur 5, le bain n'aurait que 0,0344 mol·L⁻¹ au lieu de 0,172.
:::

::: propriete
**À l'équivalence** : n(Fe²⁺) = 5 × n(MnO₄⁻). On repère le volume V_E à la première teinte rose qui persiste. On acidifie la prise d'essai par un excès d'acide sulfurique, car la réaction consomme 8 H₃O⁺ par MnO₄⁻.
Cas limite : un sel tel que le sel de Mohr, Fe(NH₄)₂(SO₄)₂,6 H₂O, libère un seul Fe²⁺ par formule ; NH₄⁺ et SO₄²⁻ ne sont pas dosés ici.
:::

::: verifie À toi : avant de verser
On dose 20,0 mL d'une solution d'ions Fe²⁺ à 0,0500 mol·L⁻¹ par du permanganate à 0,0100 mol·L⁻¹. Où attendre V_E ?

---

n(Fe²⁺) = 1,00 × 10⁻³ mol, donc n(MnO₄⁻) = n(Fe²⁺) / 5 = 2,00 × 10⁻⁴ mol, et V_E = 2,00 × 10⁻⁴ / 0,0100 = 20,0 × 10⁻³ L = 20,0 mL.
:::

::: retenir
MnO₄⁻ en milieu acide dose Fe²⁺ : n(Fe²⁺) = 5 n(MnO₄⁻), à la première teinte rose persistante.
:::

## ⚖️ Lire les proportions de toute équation : le soufre d'un fioul

Le manuel retient comme teneur maximale en soufre d'un fioul 0,3 % en masse ; la limite réglementaire peut changer selon l'époque et le pays. Le soufre brûle en dioxyde de soufre SO₂, qui se dissout dans l'eau et qu'on peut doser au permanganate.
Quelle relation écrire quand les coefficients ne sont plus 1 et 5 ?

::: definition
**Proportions à l'équivalence** — Pour a A + b B → produits, le mélange est stœchiométrique quand
n(A) / a = n(B) / b
:::

::: figure L'élément soufre suivi du fioul jusqu'au dosage
<svg viewBox="0 0 360 190"><title>Combustion, barbotage puis dosage : la quantité de soufre se conserve</title>
<rect x="8" y="20" width="96" height="56" rx="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/>
<text x="56" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">fioul</text>
<text x="56" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">soufre S</text>
<rect x="132" y="20" width="96" height="56" rx="6" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.4"/>
<text x="180" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">fumées</text>
<text x="180" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">SO₂ (et CO₂)</text>
<rect x="246" y="20" width="110" height="56" rx="6" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.4"/>
<text x="301" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">eau : solution (S)</text>
<text x="301" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">SO₂ dissous</text>
<path d="M104 48 H125" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="132,48 123,43 123,53" fill="#0f172a"/>
<path d="M228 48 H239" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="246,48 237,43 237,53" fill="#0f172a"/>
<text x="118" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">on brûle</text>
<text x="242" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">on barbote</text>
<path d="M304 78 V115" stroke="#0f172a" stroke-width="1.6" fill="none"/><polygon points="304,122 299,113 309,113" fill="#0f172a"/>
<rect x="206" y="124" width="146" height="46" rx="6" fill="#fae8ff" stroke="#0f172a" stroke-width="1.4"/>
<text x="279" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">prélèvement V₁</text>
<text x="279" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">dosé par MnO₄⁻</text>
<rect x="8" y="120" width="184" height="62" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="100" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">tout le soufre passe en SO₂ :</text>
<text x="100" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">n(S) = n(SO₂) dans</text>
<text x="100" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">toute la solution</text>
</svg>
:::

Sur le schéma, la conservation de l'élément soufre relie la masse de fioul brûlée à la quantité de SO₂ dosée.

::: exemple La teneur en soufre
Données : 80,0 g de fioul brûlés, fumées barbotées dans 400 mL d'eau ; 20,0 mL de la solution dosés par KMnO₄ à 4,00 × 10⁻³ mol·L⁻¹ ; V_E = 12,0 mL ; M(S) = 32 g·mol⁻¹. On admet que SO₂ est seul dosé.

1. 2 × (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) et 5 × (SO₂ + 6 H₂O → SO₄²⁻ + 4 H₃O⁺ + 2 e⁻), car les 10 électrons cédés doivent être captés. Somme simplifiée : 2 MnO₄⁻ + 5 SO₂ + 6 H₂O → 2 Mn²⁺ + 5 SO₄²⁻ + 4 H₃O⁺. SO₂ cède des électrons : c'est le réducteur.
2. n(MnO₄⁻) = 4,00 × 10⁻³ × 12,0 × 10⁻³ = 4,80 × 10⁻⁵ mol.
3. n(SO₂) / 5 = n(MnO₄⁻) / 2, donc n(SO₂) = 1,20 × 10⁻⁴ mol dans 20,0 mL.
4. Dans les 400 mL, vingt fois plus : 2,40 × 10⁻³ mol, égale à n(S) du fioul.
5. m(S) = 2,40 × 10⁻³ × 32 = 7,68 × 10⁻² g, soit 100 × 7,68 × 10⁻² / 80,0 = 0,096 % : sous la limite de 0,3 % ✓.

:::

::: piege
**Erreur : renverser le rapport, n(SO₂) = (2/5) × n(MnO₄⁻).** On recopie les coefficients dans l'ordre de l'équation. Mais 5 SO₂ réagissent avec 2 MnO₄⁻ : SO₂ est le plus abondant, n(SO₂) = (5/2) × n(MnO₄⁻).
:::

::: propriete
**La relation suit l'équation.** MnO₄⁻/Fe²⁺ : n(Fe²⁺) = 5 n(MnO₄⁻). MnO₄⁻/SO₂ : 2 n(SO₂) = 5 n(MnO₄⁻). Eau oxygénée : 2 MnO₄⁻ + 5 H₂O₂ + 6 H₃O⁺ → 2 Mn²⁺ + 5 O₂ + 14 H₂O, même rapport 2 pour 5.
Cas limite : H₃O⁺ + OH⁻ → 2 H₂O donne le rapport 1 pour 1.
:::

::: verifie À toi : une eau de lavage
25,0 mL d'une eau de lavage de fumées contenant SO₂ sont dosés par KMnO₄ à 0,0100 mol·L⁻¹ : V_E = 8,0 mL. Concentration en SO₂ ?

---

n(MnO₄⁻) = 8,0 × 10⁻⁵ mol ; n(SO₂) = 5 / 2 × 8,0 × 10⁻⁵ = 2,0 × 10⁻⁴ mol ; C = 2,0 × 10⁻⁴ / (25,0 × 10⁻³) = 8,0 × 10⁻³ mol·L⁻¹.
:::

::: retenir
À l'équivalence, n(A) / a = n(B) / b : lire a et b dans l'équation équilibrée.
:::

> 🏆 Tu sais vérifier une étiquette et une norme par un dosage. Place ensuite aux méthodes qui mesurent une grandeur physique, sans réaction de dosage.
