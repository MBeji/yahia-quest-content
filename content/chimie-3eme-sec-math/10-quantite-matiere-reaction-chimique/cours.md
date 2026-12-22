# ⚗️ Déterminer une quantité de matière à l'aide d'une réaction chimique

> 💡 «Ce qu'on ne peut pas compter, on le fait réagir avec ce qu'on a mesuré.»

Un flacon de détartrant, un déboucheur, une huile d'olive : l'étiquette donne un ordre de grandeur, le laboratoire veut une valeur précise. Huit notions te donnent la méthode : la réaction de dosage, l'évolution du pH, l'équivalence, le geste à la burette, la dilution, le permanganate, le diiode et le dosage en retour. On suppose acquis : les ions H₃O⁺ et OH⁻, les demi-équations redox et la mole (n = C × V, n = m / M).

## 🧪 La réaction de dosage

Un technicien verse 25,0 mL de soude à 2,0 × 10⁻² mol·L⁻¹ sur 25,0 mL d'acide chlorhydrique de même concentration. Le pH-mètre indique 7 (données d'illustration).
Quelle part des ions H₃O⁺ de départ a disparu ?

::: definition
**Doser** une entité en solution, c'est déterminer sa quantité de matière ou sa concentration au moyen d'une **réaction de dosage**, qui doit être **rapide** et **totale**.
La **prise d'essai** est le volume connu de la solution à doser. Le **réactif titrant** est apporté par une solution de concentration connue.
:::

::: exemple Compter les ions H₃O⁺ avant et après
1. Au départ : n(H₃O⁺) = 2,0 × 10⁻² × 25,0 × 10⁻³ = 5,0 × 10⁻⁴ mol, et la soude apporte autant d'ions OH⁻.
2. Après le mélange, pH = 7 : [H₃O⁺] = 1,0 × 10⁻⁷ mol·L⁻¹, car c'est la valeur dans l'eau pure à 25 °C.
3. Dans 50,0 mL, il reste n = 1,0 × 10⁻⁷ × 50,0 × 10⁻³ = 5,0 × 10⁻⁹ mol.
4. Il reste une part de 5,0 × 10⁻⁹ / 5,0 × 10⁻⁴, soit un ion sur 100 000 : la réaction est totale.
:::

::: piege
**Erreur : écrire que les ions Cl⁻ de l'acide réagissent avec les ions Na⁺ de la soude.** On le pense parce que « acide + base donne un sel ». Mais en solution, Na⁺ et Cl⁻ restent séparés et en même quantité : ce sont des **ions spectateurs**. Le sel n'apparaît que si l'on évapore l'eau.
:::

::: propriete
**Équation d'un dosage acide fort, base forte** : H₃O⁺ + OH⁻ → 2 H₂O. Elle ne contient que les entités qui réagissent.
Cas limite : la même équation vaut pour l'acide nitrique et la potasse ; seuls les spectateurs changent (NO₃⁻ et K⁺).
:::

::: verifie À toi : des solutions dix fois moins concentrées
On refait l'exemple avec les deux solutions à 2,0 × 10⁻³ mol·L⁻¹ ; le pH vaut encore 7. Quelle part des ions H₃O⁺ reste-t-il ?

---

Au départ : 2,0 × 10⁻³ × 25,0 × 10⁻³ = 5,0 × 10⁻⁵ mol. Il reste toujours 5,0 × 10⁻⁹ mol dans les 50,0 mL, soit un ion sur 10 000 : la réaction est encore totale.
:::

::: retenir
Une réaction de dosage est rapide et totale ; son équation oublie les ions spectateurs.
:::

## 📈 Le pH pendant l'ajout de la base

Dans 10 mL d'acide chlorhydrique à 0,010 mol·L⁻¹, on verse millilitre par millilitre une soude à 0,010 mol·L⁻¹. Le BBT reste longtemps jaune, puis vire d'un coup.
Pourquoi le pH change-t-il si peu, puis si vite ?

::: figure Autour de 10 mL, un millilitre suffit à faire changer le pH de plusieurs unités
<svg viewBox="0 0 340 275"><title>Valeurs du pH relevées pour 0, 9, 10 et 11 mL de soude</title><rect x="92" y="130" width="18" height="110.0" fill="#fde047"/><rect x="92" y="30" width="18" height="100" fill="#93c5fd"/><rect x="92" y="30" width="18" height="210.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="101" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pH</text><path d="M86 230 L92 230" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="234" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M86 190 L92 190" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="194" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M86 150 L92 150" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="154" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><path d="M86 110 L92 110" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="114" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><path d="M86 70 L92 70" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="74" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><path d="M86 30 L92 30" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="34" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><circle cx="101" cy="230.0" r="6" fill="#fde047" stroke="#0f172a" stroke-width="2"/><path d="M109 230.0 L134 230.0" stroke="#0f172a" stroke-width="1.2"/><text x="138" y="234.0" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0 mL : pH 2,0 (jaune)</text><circle cx="101" cy="204.0" r="6" fill="#fde047" stroke="#0f172a" stroke-width="2"/><path d="M109 204.0 L134 204.0" stroke="#0f172a" stroke-width="1.2"/><text x="138" y="208.0" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">9 mL : pH 3,3 (jaune)</text><circle cx="101" cy="130" r="6" fill="#86efac" stroke="#0f172a" stroke-width="2"/><path d="M109 130 L134 130" stroke="#0f172a" stroke-width="1.2"/><text x="138" y="134" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10 mL : pH 7 (vert)</text><circle cx="101" cy="56.0" r="6" fill="#60a5fa" stroke="#0f172a" stroke-width="2"/><path d="M109 56.0 L134 56.0" stroke="#0f172a" stroke-width="1.2"/><text x="138" y="60.0" text-anchor="start" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">11 mL : pH 10,7 (bleu)</text></svg>
:::

Sur la figure, les points à 9, 10 et 11 mL sont très écartés, alors que les neuf premiers millilitres n'ont fait monter le pH que de 2,0 à 3,3.

::: exemple Ce qui reste à 9 mL et à 11 mL
1. Au départ : n(H₃O⁺) = 0,010 × 10 × 10⁻³ = 1,0 × 10⁻⁴ mol.
2. À 9 mL : on a versé 9,0 × 10⁻⁵ mol d'OH⁻, tous consommés. Il reste 1,0 × 10⁻⁵ mol de H₃O⁺.
3. Dans 19 mL, cela fait [H₃O⁺] = 5,3 × 10⁻⁴ mol·L⁻¹ : le milieu reste acide.
4. À 11 mL : 1,1 × 10⁻⁴ mol d'OH⁻ versés, dont 1,0 × 10⁻⁵ mol en excès. Dans 21 mL, [OH⁻] = 4,8 × 10⁻⁴ mol·L⁻¹.
5. En 2 mL, on est passé d'un excès d'acide à un excès de base : c'est le **saut de pH**, de 3,3 à 10,7.
:::

::: piege
**Erreur : croire que le pH monte de la même quantité à chaque millilitre versé.** On le croit parce que les quantités d'OH⁻ ajoutées sont égales. Mais le pH traduit ce qui reste en solution : il évolue lentement, saute autour de l'équivalence, puis évolue de nouveau lentement.
:::

::: propriete
**Acide fort dans le bécher, base forte à la burette** : le pH croît ; avant le saut, l'acide est en excès ; après, la base.
Cas limite : si l'on verse l'acide dans la base, le pH décroît, avec le même type de saut.
:::

::: verifie À toi : à 12 mL
Dans la même expérience, on en est à 12 mL de soude. Quelle est la concentration en ions OH⁻ du mélange ?

---

OH⁻ versés : 1,2 × 10⁻⁴ mol, dont 2,0 × 10⁻⁵ mol en excès. Dans 22 mL : [OH⁻] = 9,1 × 10⁻⁴ mol·L⁻¹. Le BBT est bleu.
:::

::: retenir
Le pH évolue peu loin de l'équivalence et saute autour d'elle : à chaque instant, c'est le réactif en excès qui le fixe.
:::

## 🎯 L'équivalence et sa relation

Une solution d'acide nitrique sans étiquette attend. On a une potasse de concentration connue, une pipette, une burette et du BBT.
Comment tirer la concentration de l'acide d'un seul volume lu ?

::: definition
**Équivalence** : état où les réactifs ont été mis dans les proportions de l'équation. Le volume de base versé alors se note V_BE. Le **bleu de bromothymol** (jaune en milieu acide, vert au voisinage de pH 7, bleu en milieu basique) permet de la repérer pour un acide fort et une base forte.
:::

::: exemple La concentration de l'acide nitrique
Données d'illustration : V_A = 20,0 mL d'acide nitrique ; potasse à C_B = 0,080 mol·L⁻¹ ; virage pour V_BE = 13,5 mL.

1. À l'équivalence, n(H₃O⁺) apporté par l'acide = n(OH⁻) versé, car l'équation est de 1 pour 1.
2. Donc C_A × V_A = C_B × V_BE : chaque concentration va avec le volume de sa solution.
3. C_A = 0,080 × 13,5 / 20,0 = 0,054 mol·L⁻¹ (le rapport de deux volumes en mL n'a pas d'unité).
:::

::: piege
**Erreur : échanger les volumes et écrire C_A = C_B × V_A / V_BE.** On le fait en retenant la formule sans son sens. Ici on trouverait 0,12 mol·L⁻¹, un acide plus concentré que la base, alors qu'il a fallu moins de base que d'acide.
:::

::: propriete
**Monoacide fort, monobase forte** : C_A × V_A = C_B × V_BE.
Cas limite : la relation ne s'emploie pas telle quelle pour un acide qui libère plusieurs ions H⁺ par molécule.
:::

::: verifie À toi : contrôler un résultat
Un élève a versé moins de base que sa prise d'essai d'acide et annonce C_A = 0,40 mol·L⁻¹ avec C_B = 0,10 mol·L⁻¹. Est-ce possible ?

---

Non. Si V_BE < V_A, alors C_A = C_B × V_BE / V_A est inférieure à C_B, donc à 0,10 mol·L⁻¹. Il a sans doute échangé les volumes.
:::

::: retenir
À l'équivalence, les quantités sont égales : C_A × V_A = C_B × V_BE.
:::

## 🔬 Conduire le dosage à la burette

Deux élèves dosent la même solution et ne lisent pas le même volume.
Quels gestes rendent la lecture fiable ?

::: definition
La **pipette** mesure la prise d'essai ; la **burette graduée** contient le réactif titrant et donne le volume versé. Le **virage** est le changement de teinte de l'indicateur.
:::

::: figure Une bulle restée dans le bec fausse le volume lu sur la burette
<svg viewBox="0 0 340 220"><title>Bec de burette avec une bulle d’air, puis bec entièrement rempli</title><rect x="72" y="20" width="36" height="90" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><rect x="64" y="110" width="52" height="14" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><rect x="83" y="124" width="14" height="52" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><ellipse cx="90" cy="150" rx="6" ry="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="232" y="20" width="36" height="90" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><rect x="224" y="110" width="52" height="14" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><rect x="243" y="124" width="14" height="52" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><text x="90" y="196" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bulle d’air : à chasser</text><text x="250" y="196" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">bec rempli : prêt</text></svg>
:::

Sur la figure, la bulle de gauche occupe une place dans le bec : on la chasse avant de régler le zéro, pour que tout ce qui est lu soit du liquide versé.

::: exemple Un dosage d'acide chlorhydrique, geste par geste
Données d'illustration : 10,0 mL d'acide, soude à 0,100 mol·L⁻¹.

1. On prélève 10,0 mL d'acide à la pipette avec une propipette, dans un erlenmeyer, puis on ajoute 2 gouttes de BBT.
2. On rince la burette avec la soude, on la remplit, on chasse la bulle du bec et l'on ajuste au zéro.
3. Essai rapide : le virage se situe entre 14 et 15 mL.
4. Essais précis : on verse 14,0 mL d'un coup, puis goutte à goutte : 14,3 ; 14,2 ; 14,4 mL.
5. La moyenne des essais précis, 14,3 mL, donne C_A = 0,100 × 14,3 / 10,0 = 0,143 mol·L⁻¹.
:::

::: methode
**Doser avec une burette.**
1. Mesurer la prise d'essai à la pipette et ajouter l'indicateur.
2. Rincer la burette avec le réactif titrant, la remplir, chasser la bulle, régler le zéro.
3. Faire un essai rapide pour encadrer le virage.
4. Refaire deux ou trois essais précis, goutte à goutte près du virage.
5. Calculer avec la moyenne des essais précis.
:::

::: verifie À toi : pourquoi 14 mL d'un coup ?
Dans l'exemple, pourquoi ne pas verser 15 mL d'un coup lors des essais précis ?

---

L'essai rapide montre que le virage a lieu avant 15 mL : on aurait déjà dépassé l'équivalence. On s'arrête à 14 mL, juste avant, puis on avance goutte à goutte.
:::

::: retenir
Pipette pour la prise d'essai, burette rincée et sans bulle pour le titrant, puis un essai rapide et des essais précis.
:::

## 💧 Diluer avant de doser

Un déboucheur contient environ 20 % de soude en masse. Le doser tel quel avec un acide à 0,10 mol·L⁻¹ demanderait plusieurs centaines de millilitres par prise d'essai.
Comment ramener le volume à la taille d'une burette ?

::: definition
**Diluer** : prélever un volume V₀ de solution mère et le compléter à V₁ avec de l'eau. La quantité de soluté se conserve : C₀ × V₀ = C₁ × V₁. Le **facteur de dilution** est F = V₁ / V₀.
:::

::: figure La fiole reçoit les 5,0 mL de solution mère, puis de l'eau jusqu'au trait
<svg viewBox="0 0 340 210"><title>Dilution : 5,0 mL prélevés, complétés à 250 mL</title><rect x="30" y="90" width="80" height="80" fill="#fca5a5"/><path d="M30 60 L30 170 L110 170 L110 60" fill="none" stroke="#0f172a" stroke-width="2"/><rect x="267" y="42" width="16" height="70" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="275" cy="145" r="36" fill="#fee2e2" stroke="#0f172a" stroke-width="2"/><path d="M262 64 L288 64" stroke="#0f6e56" stroke-width="2.5"/><path d="M122 110 L222 110" stroke="#0f172a" stroke-width="2"/><polygon points="230,110 219,104 219,116" fill="#0f172a"/><text x="172" y="96" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pipette : 5,0 mL</text><text x="172" y="130" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">puis eau</text><text x="70" y="196" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">solution mère</text><text x="275" y="196" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fiole de 250 mL</text><text x="318" y="68" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">trait</text></svg>
:::

Sur la figure, les 5,0 mL prélevés gardent tous leurs ions : ils sont seulement répartis dans 250 mL.

::: exemple La soude contenue dans un litre de déboucheur
Données d'illustration : 5,0 mL de déboucheur complétés à 250 mL ; 10,0 mL de la solution diluée dosés par HCl à 0,10 mol·L⁻¹ ; V_AE = 12,4 mL ; M(NaOH) = 40 g·mol⁻¹.

1. Solution diluée : C₁ = 0,10 × 12,4 / 10,0 = 0,124 mol·L⁻¹.
2. F = 250 / 5,0 = 50.
3. Déboucheur : C₀ = 50 × 0,124 = 6,2 mol·L⁻¹.
4. Masse par litre : 6,2 × 40 = 248 g.
:::

::: piege
**Erreur : diviser par F au lieu de multiplier.** On le fait parce que « diluer, c'est diviser ». C'est vrai à l'aller. Au retour, la solution mère est la plus concentrée : on multiplie. Ici, diviser donnerait 0,0025 mol·L⁻¹ pour un déboucheur, plus faible que sa propre dilution.
:::

::: propriete
**Revenir à la solution mère** : C₀ = F × C₁.
Cas limite : le volume d'eau ajouté dans l'erlenmeyer ne change pas la quantité d'ions de la prise d'essai ; il n'entre pas dans F.
:::

::: verifie À toi : une dilution deux fois plus forte
On complète les 5,0 mL à 500 mL au lieu de 250 mL. Avec la même prise d'essai et le même acide, quel volume V_AE attendre ?

---

F double : C₁ est divisée par 2, soit 0,062 mol·L⁻¹. Il faut 6,2 mL d'acide au lieu de 12,4 mL. La concentration C₀ calculée reste la même.
:::

::: retenir
Le dosage donne C₁ ; la solution mère vaut F fois plus.
:::

## 🟣 Doser avec le permanganate

Dans un erlenmeyer : 10 mL de sulfate de fer (II) à 0,1 mol·L⁻¹, acidifiés par de l'acide sulfurique. À la burette : du permanganate de potassium violet à 0,02 mol·L⁻¹.
À quel volume la teinte violette cessera-t-elle de disparaître ?

::: definition
Le dosage **manganimétrique** utilise les ions MnO₄⁻ (couple MnO₄⁻/Mn²⁺) en milieu acide. MnO₄⁻ est violet, Mn²⁺ presque incolore : la première teinte rose qui persiste signale qu'on vient de dépasser l'équivalence. Aucun indicateur n'est ajouté.
:::

::: exemple L'équation et le volume attendu
1. Demi-équation de l'oxydant : MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O.
2. Demi-équation du réducteur : Fe²⁺ → Fe³⁺ + e⁻, multipliée par 5 pour les électrons.
3. Somme : MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O ; charges +17 de chaque côté.
4. Équivalence : n(Fe²⁺) / 5 = n(MnO₄⁻). Or n(Fe²⁺) = 1,0 × 10⁻³ mol, donc n(MnO₄⁻) = 2,0 × 10⁻⁴ mol.
5. V_E = 2,0 × 10⁻⁴ / 0,02 = 1,0 × 10⁻² L, soit 10 mL.
:::

::: piege
**Erreur : écrire n(Fe²⁺) = n(MnO₄⁻), comme pour un acide et une base.** On le fait par habitude du rapport 1 pour 1. Ici, un ion MnO₄⁻ oxyde cinq ions Fe²⁺ : on trouverait une concentration cinq fois trop faible.
:::

::: methode
**Écrire la relation d'un dosage redox.**
1. Écrire la demi-équation de l'oxydant.
2. Écrire celle du réducteur et la multiplier pour égaliser les électrons.
3. Additionner et contrôler atomes et charges.
4. Lire les coefficients : pour a Ox + b Red, n(Ox) / a = n(Red) / b.
5. Remplacer n par C × V.
:::

::: verifie À toi : à mi-chemin
Dans l'exemple, on a versé 5 mL de permanganate. Quelle quantité d'ions Fe²⁺ reste-t-il ?

---

n(MnO₄⁻) = 0,02 × 5 × 10⁻³ = 1,0 × 10⁻⁴ mol, qui oxydent 5,0 × 10⁻⁴ mol de Fe²⁺. Il en reste 1,0 × 10⁻³ − 5,0 × 10⁻⁴ = 5,0 × 10⁻⁴ mol.
:::

::: retenir
Permanganate et fer (II) : n(Fe²⁺) = 5 × n(MnO₄⁻), repéré par la teinte rose persistante.
:::

## 🟤 Doser le diiode : l'iodométrie

Une solution brune de diiode, et un flacon de thiosulfate de sodium Na₂S₂O₃ à 0,050 mol·L⁻¹.
Comment voir le moment où le dernier diiode disparaît ?

::: definition
Les dosages **iodométriques** mettent en jeu le couple I₂/I⁻, avec pour réactif titrant l'ion thiosulfate S₂O₃²⁻ (couple S₄O₆²⁻/S₂O₃²⁻). L'**empois d'amidon**, bleu en présence de diiode, est ajouté quand la solution est devenue jaune pâle ; on s'arrête à la décoloration.
:::

::: exemple La concentration d'une solution de diiode
Données d'illustration : 20,0 mL de diiode ; décoloration pour V_E = 16,4 mL de thiosulfate à 0,050 mol·L⁻¹.

1. Équation : 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.
2. Relation : n(S₂O₃²⁻) = 2 × n(I₂), car deux ions thiosulfate réagissent avec un I₂.
3. n(S₂O₃²⁻) = 0,050 × 16,4 × 10⁻³ = 8,2 × 10⁻⁴ mol, donc n(I₂) = 4,1 × 10⁻⁴ mol.
4. C = 4,1 × 10⁻⁴ / 20,0 × 10⁻³ = 2,05 × 10⁻² mol·L⁻¹.
:::

::: piege
**Erreur : prendre n(I₂) = 2 × n(S₂O₃²⁻).** On le fait en recopiant le 2 du côté du « 2 » de l'équation. Le 2 est devant le thiosulfate : il en faut deux fois plus que de diiode. Le diiode vaut donc la moitié.
:::

::: propriete
**À l'équivalence** : n(I₂) = n(S₂O₃²⁻) / 2.
Cas limite : on peut aussi doser du diiode formé dans le bécher par une autre réaction ; la relation reste la même.
:::

::: verifie À toi : avant la décoloration
Dans l'exemple, on n'a versé que 10,0 mL de thiosulfate. Quelle quantité de diiode reste-t-il ?

---

n(S₂O₃²⁻) = 5,0 × 10⁻⁴ mol, qui consomment 2,5 × 10⁻⁴ mol de I₂. Il reste 4,1 × 10⁻⁴ − 2,5 × 10⁻⁴ = 1,6 × 10⁻⁴ mol : la solution est encore colorée.
:::

::: retenir
2 S₂O₃²⁻ pour 1 I₂ ; l'amidon bleu se décolore à l'équivalence.
:::

## 🫒 Le dosage en retour

L'huile d'olive porte des doubles liaisons C=C qui fixent le diiode. Le protocole impose plusieurs minutes de repos : l'addition n'est pas immédiate.
Comment mesurer ce qui s'est fixé ?

::: definition
**Dosage en retour** : on introduit un **excès** connu de réactif, puis on dose ce qui reste. L'**indice d'iode** I_i est la masse de diiode (en g) fixée par 100 g d'huile. L'**essai à blanc**, sans huile, mesure la quantité de diiode introduite.
En pratique, on emploie le **réactif de Hanus**, IBr : un IBr par double liaison (–CH=CH– + IBr → –CHI–CHBr–), qui compte comme un I₂. L'iodure de potassium transforme ensuite l'excès en diiode : IBr + I⁻ → I₂ + Br⁻.
:::

::: figure La part fixée est la différence entre le diiode introduit et celui qui reste libre
<svg viewBox="0 0 340 190"><title>Le diiode introduit se partage entre la part fixée et la part restante</title><text x="170" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I₂ introduit : n₀ (essai à blanc)</text><rect x="20" y="36" width="300" height="30" fill="#d6a46c" stroke="#0f172a" stroke-width="2"/><rect x="20" y="100" width="150" height="30" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><rect x="170" y="100" width="150" height="30" fill="#d6a46c" stroke="#0f172a" stroke-width="2"/><text x="95" y="120" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fixé sur l’huile</text><text x="245" y="120" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">resté libre</text><text x="245" y="150" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">dosé par le thiosulfate</text><text x="95" y="150" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">calculé par différence</text></svg>
:::

Sur la figure, le thiosulfate ne voit que la barre de droite ; la barre de gauche s'obtient par soustraction.

::: exemple Indice d'iode d'une huile
Données d'illustration : thiosulfate à 0,100 mol·L⁻¹ ; blanc V₀ = 48,0 mL ; avec m = 0,255 g d'huile, V₁ = 30,4 mL ; M(I₂) = 254 g·mol⁻¹.

1. Introduit : n₀ = C × V₀ / 2 ; restant : n₁ = C × V₁ / 2.
2. Fixé : n = C × (V₀ − V₁) / 2 = 0,100 × 17,6 × 10⁻³ / 2 = 8,8 × 10⁻⁴ mol.
3. Masse fixée : 8,8 × 10⁻⁴ × 254 = 0,224 g.
4. Pour 100 g d'huile : I_i = 0,224 × 100 / 0,255 = 88 environ.
:::

::: piege
**Erreur : prendre le diiode dosé pour le diiode fixé.** On le fait parce que c'est la première quantité calculée. Mais le thiosulfate titre le diiode resté libre dans la solution, non celui que l'huile a pris.
:::

::: propriete
**Indice d'iode** : I_i = 100 × m(I₂ fixé) / m(huile). Le **taux d'insaturation** est la quantité de I₂ fixée par 100 g : I_i / 254.
Cas limite : un acide gras saturé ne fixe rien, V₁ = V₀ et I_i = 0.
:::

::: verifie À toi : une différence de volumes
Avec un thiosulfate à 0,100 mol·L⁻¹, V₀ = 40,0 mL et V₁ = 24,0 mL. Quelle quantité de diiode s'est fixée ?

---

n = 0,100 × (40,0 − 24,0) × 10⁻³ / 2 = 8,0 × 10⁻⁴ mol. On divise par 2 car il faut deux S₂O₃²⁻ par I₂.
:::

::: retenir
Fixé = introduit − restant ; le blanc donne l'introduit.
:::
