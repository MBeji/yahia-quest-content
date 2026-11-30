# ⚗️ Avancement d'une réaction chimique — transformation totale ou limitée ?

> 💡 «Une réaction se raconte avec un seul nombre : combien de fois elle a marché.»

Quand on mélange deux réactifs, la quantité de chacun change à chaque instant, et l'on voudrait savoir où en est la transformation, jusqu'où elle ira et si elle ira jusqu'au bout. Sept notions te donnent les outils : le système et la transformation, l'avancement x, le tableau d'avancement, l'avancement maximal et le réactif limitant, le suivi de x au cours du temps, l'avancement final mesuré, puis le taux d'avancement final qui sépare les transformations totales des transformations limitées. On suppose acquis : les équations d'oxydoréduction, n = m / M, n = C · V, et le dosage du diiode par les ions thiosulfate.

## 🌋 Système et transformation chimique

On verse une solution de nitrate d'argent sur une solution de chlorure de sodium : un précipité blanc apparaît aussitôt. Dans un autre récipient, du soufre et du fer en poudre, simplement mélangés à froid, ne changent pas du tout.
Comment délimiter ce qu'on étudie, et comment savoir si de la matière a réellement été transformée ?

::: definition
**Système chimique** — Un système est la portion de l'Univers que l'on étudie, séparée du **milieu extérieur** (l'environnement) par une frontière réelle ou fictive. Ses **constituants** sont les entités chimiques que l'on cite pour décrire son contenu.
**Transformation chimique** — Processus qui modifie les quantités de matière de certains constituants, ou de tous, et fait apparaître de nouveaux constituants. On la modélise par une **réaction chimique**, que l'on écrit sous la forme d'une **équation chimique**.
:::

::: figure Le pointillé vert délimite le système, c'est-à-dire le contenu du bécher ; tout ce qui est hors du pointillé, sur le fond gris, forme le milieu extérieur
<svg viewBox="0 0 340 230"><title>Un bécher contenant une solution, entouré d'une frontière en pointillé : le contenu est le système, le reste est le milieu extérieur</title><rect x="8" y="8" width="324" height="214" rx="8" fill="#94a3b8" opacity="0.14"/><rect x="8" y="8" width="324" height="214" rx="8" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="22" y="34" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">milieu extérieur</text><rect x="112" y="102" width="116" height="96" fill="#0f6e56" opacity="0.18"/><path d="M110 62 L110 192 Q110 202 120 202 L220 202 Q230 202 230 192 L230 62" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="114" y="100" width="112" height="98" rx="4" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-dasharray="7 5"/><text x="170" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ag⁺ + NO₃⁻</text><text x="170" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Na⁺ + Cl⁻</text><path d="M262 128 L222 128" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M230 123 L222 128 L230 133" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="266" y="133" text-anchor="start" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">système</text></svg>
:::

Sur la figure, les ions écrits dans le liquide sont les constituants du système : le pointillé est la frontière, le bécher, avec ses parois, et l'air autour appartiennent au milieu extérieur.

::: exemple Le nitrate d'argent versé sur le chlorure de sodium
Données : un précipité blanc se forme quand Ag⁺ + NO₃⁻ (nitrate d'argent) rencontre Na⁺ + Cl⁻ (chlorure de sodium).

1. Les constituants avant mélange sont Ag⁺, NO₃⁻, Na⁺, Cl⁻ et l'eau, car ce sont les entités qui décrivent le contenu du système.
2. Un solide blanc apparaît : c'est un constituant nouveau, le chlorure d'argent AgCl, car seul un solide formé à partir des ions explique un précipité.
3. Les quantités de Ag⁺ et de Cl⁻ diminuent, celles de NO₃⁻ et de Na⁺ ne varient pas : il y a bien transformation chimique, car des quantités changent et un constituant apparaît.
4. Équation : Ag⁺ + Cl⁻ → AgCl(sd), car le précipité ne se forme qu'à partir de ces deux ions.
5. Vérification : la charge de gauche, (+1) + (−1) = 0, est celle de AgCl, et les atomes Ag et Cl sont conservés ✓.

:::

::: piege
**Erreur : appeler transformation chimique tout changement visible.** On le fait parce que l'aspect de la matière change. Quand l'eau liquide gèle, la glace est faite des mêmes molécules H₂O : aucun constituant nouveau, la quantité de H₂O ne varie pas, c'est une transformation physique. À l'inverse, le mélange de soufre et de fer à froid ne montre aucun changement : aucune transformation n'a lieu. Seule l'apparition d'un nouveau constituant signe une transformation chimique.
:::

::: propriete
**Reconnaître une transformation chimique.** Il faut qu'un constituant nouveau apparaisse et que des quantités de matière varient. Les changements d'état, les compressions et les dilatations conservent les entités chimiques : ce sont des transformations physiques.
Cas limite : un phénomène très visible, comme l'ébullition de l'eau, ne crée aucune espèce nouvelle ; à l'inverse, une teinte qui apparaît peu à peu, comme le jaunissement d'une solution d'iodure, révèle un constituant nouveau.
:::

| Phénomène                    | Constituant nouveau ?           | Nature   |
| ---------------------------- | ------------------------------- | -------- |
| Combustion du butane         | oui : dioxyde de carbone et eau | chimique |
| Formation du précipité AgCl  | oui : le chlorure d'argent      | chimique |
| Fusion de la glace           | non : même H₂O                  | physique |
| Évaporation de l'eau         | non : même H₂O                  | physique |
| Étirement d'un fil de cuivre | non : même cuivre               | physique |

La dernière colonne applique le critère de la propriété : seules les lignes où un constituant nouveau apparaît sont des transformations chimiques.

::: verifie À toi : la glace qui se forme
L'eau liquide d'un bac se solidifie en glace dans un congélateur. Est-ce une transformation chimique ?

---

Non : la glace est faite des mêmes molécules H₂O que l'eau liquide, aucun constituant nouveau n'apparaît et la quantité de H₂O ne varie pas. C'est une transformation physique, car le critère d'une transformation chimique est l'apparition d'un nouveau constituant.
:::

::: retenir
Une transformation chimique modifie les quantités de matière des constituants d'un système et fait apparaître de nouveaux constituants ; un changement d'état, qui n'en crée aucun, est une transformation physique.
:::

## 🔢 L'avancement x : un seul nombre pour toute la réaction

Dans un ballon de 2,0 L, on mélange 0,50 mol de monoxyde d'azote NO et 0,50 mol de dioxygène O₂ : un gaz roux, le dioxyde d'azote NO₂, apparaît, selon 2 NO + O₂ → 2 NO₂. Un peu plus tard, il ne reste que 0,40 mol de dioxygène.
Combien de NO a disparu, combien de NO₂ s'est formé, et peut-on résumer tout cela par un seul nombre ?

::: definition
**Avancement** — Pour la réaction a A + b B → c C + d D, on dit qu'elle a « marché une fois » quand a mol de A et b mol de B ont disparu et que c mol de C et d mol de D sont apparues. L'**avancement** x est le nombre de fois que la réaction a marché depuis l'état initial ; il s'exprime en mol.
$$ x = (nᵢ(A) − n(A)) / a = (nᵢ(B) − n(B)) / b = n(C) / c = n(D) / d $$
Si le volume V est constant et le système formé d'une seule phase, l'**avancement volumique** est y = x / V, en mol·L⁻¹.
:::

| Date | x (mol) | n(NO) en mol | n(O₂) en mol | n(NO₂) en mol |
| ---- | ------- | ------------ | ------------ | ------------- |
| 0    | 0       | 0,50         | 0,50         | 0             |
| t    | 0,10    | 0,30         | 0,40         | 0,20          |

Dans la ligne de la date t, O₂ a perdu 0,10 mol, soit 1 × x, NO a perdu 0,20 mol, soit 2 × x, et NO₂ a gagné 0,20 mol, soit 2 × x : un même nombre x, multiplié par le coefficient de chaque espèce de l'équation.

::: exemple Du dioxygène restant à toutes les quantités
Valeurs d'illustration : nᵢ(NO) = nᵢ(O₂) = 0,50 mol ; à la date t, n(O₂) = 0,40 mol ; volume du ballon V = 2,0 L.

1. x = (nᵢ(O₂) − n(O₂)) / 1 = (0,50 − 0,40) / 1 = 0,10 mol, car le coefficient de O₂ est 1 et c'est l'espèce dont on connaît la quantité.
2. n(NO) = nᵢ(NO) − 2x = 0,50 − 0,20 = 0,30 mol, car à chaque fois que la réaction marche, 2 NO disparaissent.
3. n(NO₂) = 2x = 0,20 mol, car 2 NO₂ apparaissent à chaque fois.
4. y = x / V = 0,10 / 2,0 = 5,0·10⁻² mol·L⁻¹, car le gaz du ballon forme une seule phase de volume constant.
5. Vérification : n(NO) + n(NO₂) = 0,30 + 0,20 = 0,50 mol, soit la quantité initiale de NO, donc l'azote est conservé ✓.

:::

::: piege
**Erreur : prendre x pour la quantité de matière disparue ou apparue d'une espèce.** On le fait parce que O₂ a perdu exactement 0,10 mol, soit la valeur de x, et que l'on croit la perte égale pour NO et la formation égale pour NO₂. C'est vrai seulement pour une espèce de coefficient 1. Ici NO a perdu 0,20 mol et NO₂ s'est formé à raison de 0,20 mol : la quantité disparue ou apparue vaut a · x, jamais x seul.
:::

::: propriete
**Quantités et avancement.** Pour un réactif A de coefficient a : n(A) = nᵢ(A) − a · x. Pour un produit C de coefficient c : n(C) = c · x. À l'état initial, x = 0.
Cas limite : x dépend de la façon d'écrire l'équation. Avec NO + ½ O₂ → NO₂, le même état donne x = (0,50 − 0,40) / ½ = 0,20 mol : on ne compare des avancements que pour une même équation.
:::

::: verifie À toi : la synthèse de l'ammoniac
Pour N₂ + 3 H₂ → 2 NH₃, on part de nᵢ(N₂) = 2,0 mol et l'on trouve n(N₂) = 1,7 mol à la date t. Quel est l'avancement, quelle quantité de H₂ a disparu et quelle quantité de NH₃ s'est formée ?

---

x = (2,0 − 1,7) / 1 = 0,3 mol, car le coefficient de N₂ est 1. Alors H₂ a perdu 3 × 0,3 = 0,9 mol, car son coefficient est 3, et NH₃ s'est formé à raison de 2 × 0,3 = 0,6 mol, car son coefficient est 2 : on multiplie toujours x par le coefficient de l'espèce.
:::

::: retenir
L'avancement x, en mol, est le nombre de fois que la réaction a marché : n(A) = nᵢ(A) − a · x pour un réactif de coefficient a, n(C) = c · x pour un produit de coefficient c, et y = x / V pour un système monophasé de volume constant.
:::

## 📋 Le tableau d'avancement

On verse 100 mL d'acide chlorhydrique à 0,20 mol·L⁻¹ sur 1,3 g de grenaille de zinc : des bulles de dihydrogène se dégagent. Les quantités de zinc, d'ions hydronium, de dihydrogène et d'ions zinc varient en même temps.
Comment suivre d'un seul coup d'œil toutes ces quantités, à n'importe quel moment ?

::: definition
**Tableau d'avancement** (ou tableau descriptif) — Tableau qui compte une colonne par réactif et par produit, plus deux colonnes de présentation (l'état du système et l'avancement). Ses lignes décrivent l'**état initial** (x = 0), un **état intermédiaire** (x) et l'**état final** (x_f), celui où le système n'évolue plus à l'échelle macroscopique. Le solvant, l'eau, présent en grande quantité, ne s'y écrit pas.
:::

| État          | x (mol) | a A             | b B             | c C     | d D     |
| ------------- | ------- | --------------- | --------------- | ------- | ------- |
| Initial       | 0       | nᵢ(A)           | nᵢ(B)           | 0       | 0       |
| Intermédiaire | x       | nᵢ(A) − a · x   | nᵢ(B) − b · x   | c · x   | d · x   |
| Final         | x_f     | nᵢ(A) − a · x_f | nᵢ(B) − b · x_f | c · x_f | d · x_f |

Dans chaque case, le coefficient de la colonne est celui que l'équation donne à l'espèce : c'est lui qui multiplie x, avec le signe moins pour un réactif et le signe plus pour un produit.

::: exemple Le zinc et l'acide chlorhydrique
Données : V = 100 mL d'acide chlorhydrique (H₃O⁺ + Cl⁻) à C = 0,20 mol·L⁻¹ ; m = 1,3 g de zinc ; M(Zn) = 65 g·mol⁻¹.

1. Les couples sont H₃O⁺ / H₂ et Zn²⁺ / Zn, donc Zn + 2 H₃O⁺ → H₂ + Zn²⁺ + 2 H₂O, car chaque atome de zinc cède 2 électrons que captent 2 ions H₃O⁺.
2. nᵢ(H₃O⁺) = C · V = 0,20 × 0,100 = 2,0·10⁻² mol, car le volume doit être en litres.
3. nᵢ(Zn) = m / M = 1,3 / 65 = 2,0·10⁻² mol, car on passe par la pesée.
4. Tableau, sans la colonne de l'eau, solvant :

| État          | x (mol) | Zn             | 2 H₃O⁺          | H₂  | Zn²⁺ |
| ------------- | ------- | -------------- | --------------- | --- | ---- |
| Initial       | 0       | 2,0·10⁻²       | 2,0·10⁻²        | 0   | 0    |
| Intermédiaire | x       | 2,0·10⁻² − x   | 2,0·10⁻² − 2x   | x   | x    |
| Final         | x_f     | 2,0·10⁻² − x_f | 2,0·10⁻² − 2x_f | x_f | x_f  |

5. Vérification pour x = 5,0·10⁻³ mol : n(Zn) = 1,5·10⁻² mol et n(Zn²⁺) = 5,0·10⁻³ mol, dont la somme redonne les 2,0·10⁻² mol de zinc de départ ✓.

:::

::: piege
**Erreur : oublier de convertir le volume en litres.** On le fait parce que l'énoncé donne 100 mL et que C · V semble se calculer directement. Avec V = 100, nᵢ(H₃O⁺) = 0,20 × 100 = 20 mol : cela ferait 20 mol d'acide dans un petit bécher, un nombre mille fois trop grand. Il faut V = 0,100 L, d'où 2,0·10⁻² mol.
:::

::: methode
**Construire un tableau d'avancement.**

1. Écrire l'équation équilibrée de la réaction.
2. Calculer les quantités initiales nᵢ des réactifs (n = m / M, n = C · V, n = V / V_M), sans oublier les conversions d'unités.
3. Remplir la ligne initiale, puis la ligne intermédiaire avec nᵢ − (coefficient) · x pour un réactif et (coefficient) · x pour un produit.

Cas limite : une espèce absente au départ vaut 0 dans la ligne initiale, et l'eau, solvant en grande quantité, ne figure pas dans le tableau.
:::

::: verifie À toi : le fer et l'acide
Pour Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O, on part de nᵢ(Fe) = 1,0·10⁻² mol et nᵢ(H₃O⁺) = 2,0·10⁻² mol. Écris la ligne intermédiaire du tableau.

---

n(Fe) = 1,0·10⁻² − x, car le coefficient de Fe est 1 ; n(H₃O⁺) = 2,0·10⁻² − 2x, car le coefficient de H₃O⁺ est 2 ; n(Fe²⁺) = x et n(H₂) = x, car leurs coefficients valent 1. Le coefficient de chaque colonne multiplie x.
:::

::: retenir
Le tableau d'avancement donne, pour l'état initial, un état intermédiaire et l'état final, la quantité de chaque réactif (nᵢ − coefficient · x) et de chaque produit (coefficient · x), le solvant n'y figurant pas.
:::

## 🛑 Avancement maximal et réactif limitant

Dans le tableau précédent, x grandit tant que le zinc et les ions hydronium sont consommés. Mais il y a 2,0·10⁻² mol de chacun, et il faut 2 H₃O⁺ pour un Zn.
Jusqu'où x peut-il monter, et quel réactif s'épuise le premier ?

::: definition
**Avancement maximal** — L'avancement maximal x_M est la valeur de l'avancement si le système évolue jusqu'à la disparition du **réactif limitant**, celui qui s'épuise le premier. Les autres réactifs sont dits **en excès** : il en reste à la fin.
Pour chaque réactif, nᵢ − a · x ≥ 0, donc x ≤ nᵢ / a. L'avancement maximal est la plus petite de ces valeurs :
$$ x_M = min(nᵢ(A) / a ; nᵢ(B) / b) $$
:::

::: figure Quantités du système zinc et acide en fonction de x : la droite des ions H₃O⁺ atteint zéro à x = 1,0·10⁻² mol, alors qu'il reste 1,0·10⁻² mol de zinc
<svg viewBox="0 0 340 250"><title>Quantités de matière de Zn, H₃O⁺, H₂ et Zn²⁺ en fonction de l'avancement x</title><path d="M55 162.5 L315 162.5" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.5"/><path d="M55 120 L315 120" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.5"/><path d="M55 77.5 L315 77.5" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.5"/><path d="M55 35 L315 35" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.5"/><path d="M55 205 L323 205 M55 205 L55 25" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M317 200 L325 205 L317 210 Z" fill="#0f172a"/><path d="M50 31 L55 23 L60 31 Z" fill="#0f172a"/><path d="M55 205 L55 210" stroke="#0f172a" stroke-width="1.5"/><text x="55" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M163.3 205 L163.3 210" stroke="#0f172a" stroke-width="1.5"/><text x="163.333" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><path d="M271.7 205 L271.7 210" stroke="#0f172a" stroke-width="1.5"/><text x="271.667" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M50 162.5 L55 162.5" stroke="#0f172a" stroke-width="1.5"/><text x="46" y="166.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><path d="M50 120 L55 120" stroke="#0f172a" stroke-width="1.5"/><text x="46" y="124" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M50 77.5 L55 77.5" stroke="#0f172a" stroke-width="1.5"/><text x="46" y="81.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5</text><path d="M50 35 L55 35" stroke="#0f172a" stroke-width="1.5"/><text x="46" y="39" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,0</text><text x="46" y="209" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M271.7 205 L271.7 35" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M55 35 L271.7 120" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/><path d="M55 35 L271.7 205" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><path d="M55 205 L271.7 120" fill="none" stroke="#b45309" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="7 4"/><g fill="#0f6e56"><circle cx="271.7" cy="205" r="4.5"/></g><g fill="#0f172a"><circle cx="271.7" cy="120" r="4"/></g><text x="89.3333" y="37.9" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text><text x="170.583" y="137.75" text-anchor="end" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺</text><text x="143.667" y="193" text-anchor="start" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂ et Zn²⁺</text><text x="279.667" y="197" text-anchor="start" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x_M</text><text x="325" y="243" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x (10⁻² mol)</text><text x="59" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n (10⁻² mol)</text></svg>
:::

La droite verte descend deux fois plus vite que celle du zinc, car le coefficient de H₃O⁺ est 2 : elle touche l'axe à x_M, la droite du zinc s'arrête plus haut, et les deux produits montent ensemble.

::: exemple Qui s'épuise le premier ?
Données : nᵢ(Zn) = nᵢ(H₃O⁺) = 2,0·10⁻² mol, avec Zn + 2 H₃O⁺ → H₂ + Zn²⁺ + 2 H₂O.

1. Pour Zn : 2,0·10⁻² − x ≥ 0, donc x ≤ 2,0·10⁻² mol, car le coefficient de Zn est 1.
2. Pour H₃O⁺ : 2,0·10⁻² − 2x ≥ 0, donc x ≤ 1,0·10⁻² mol, car le coefficient de H₃O⁺ est 2.
3. x_M = 1,0·10⁻² mol, la plus petite des deux valeurs, car x doit respecter les deux conditions à la fois ; le réactif limitant est H₃O⁺.
4. Composition si la transformation va jusqu'à x_M : n(H₃O⁺) = 0, n(Zn) = 2,0·10⁻² − 1,0·10⁻² = 1,0·10⁻² mol, n(H₂) = n(Zn²⁺) = 1,0·10⁻² mol, car on remplace x par x_M dans le tableau.
5. Vérification : 1,0·10⁻² mol de zinc restant pèsent 0,65 g, soit la moitié de 1,3 g ✓.

:::

::: piege
**Erreur : désigner comme limitant le réactif dont la quantité initiale est la plus petite.** On le fait parce que « le moins abondant s'épuise en premier » semble évident. Soit 4 Fe + 3 O₂ → 2 Fe₂O₃ avec nᵢ(Fe) = 0,20 mol et nᵢ(O₂) = 0,18 mol. Le dioxygène est le moins abondant, mais Fe donne x ≤ 0,20 / 4 = 0,050 mol et O₂ donne x ≤ 0,18 / 3 = 0,060 mol : x_M = 0,050 mol et le fer est le réactif limitant. On compare nᵢ / coefficient, pas nᵢ.
:::

::: propriete
**Avancement maximal.** x_M = plus petite valeur de nᵢ / coefficient ; le réactif qui la donne est le réactif limitant, et les autres restent en quantité nᵢ − a · x_M > 0.
Cas limite : si deux réactifs donnent la même valeur, ils sont en proportions stœchiométriques et s'épuisent ensemble. Avec 2 NO + O₂ → 2 NO₂, nᵢ(NO) = 0,40 mol et nᵢ(O₂) = 0,20 mol donnent x ≤ 0,20 mol dans les deux cas : aucun excès.
:::

::: verifie À toi : le fer dans le dichlore
Un système contient 0,3 mol de fer en poudre et 1,2 L de dichlore (V_M = 24 L·mol⁻¹), selon 2 Fe + 3 Cl₂ → 2 FeCl₃. Quel est l'avancement maximal et quel est le réactif limitant ?

---

n(Cl₂) = 1,2 / 24 = 0,050 mol. Fe donne x ≤ 0,3 / 2 = 0,15 mol et Cl₂ donne x ≤ 0,050 / 3 = 0,0167 mol, car on divise chaque quantité par son coefficient. Donc x_M = 0,0167 mol et le dichlore est le réactif limitant : le fer reste en excès, car 0,3 mol de fer en demanderaient 0,45 mol.
:::

::: retenir
L'avancement maximal x_M est la plus petite des valeurs nᵢ / coefficient ; le réactif qui la fournit est le réactif limitant, et les réactifs en excès subsistent à la fin.
:::

## ⏱️ Suivre l'avancement au cours du temps

Dans un bécher, des ions iodure I⁻ rencontrent des ions peroxodisulfate S₂O₈²⁻ : la solution jaunit peu à peu, car du diiode I₂ se forme, mais lentement.
Comment mesurer l'avancement date après date, alors que le diiode se forme sous nos yeux ?

::: definition
**Suivi de l'avancement et temps de demi-réaction** — Suivre une réaction, c'est mesurer x à plusieurs dates. Pour 2 I⁻ + S₂O₈²⁻ → 2 SO₄²⁻ + I₂, on dose le diiode formé par les ions thiosulfate, selon I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻ ; l'**empois d'amidon** bleuit en présence de diiode et signale que le thiosulfate versé est épuisé.
Le **temps de demi-réaction** t₁/₂ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale.
:::

::: figure Avancement en fonction du temps (valeurs d'illustration) : x croît puis atteint le palier x_f = 5,0·10⁻⁴ mol ; le point vert, à x_f/2, donne t₁/₂
<svg viewBox="0 0 340 250"><title>Avancement x en fonction du temps t, avec palier x_f et temps de demi-réaction</title><path d="M50 205 L328 205 M50 205 L50 35" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M322 200 L330 205 L322 210 Z" fill="#0f172a"/><path d="M45 37 L50 29 L55 37 Z" fill="#0f172a"/><path d="M50 205 L50 210" stroke="#0f172a" stroke-width="1.5"/><path d="M117.5 205 L117.5 210" stroke="#0f172a" stroke-width="1.5"/><text x="117.5" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><path d="M185 205 L185 210" stroke="#0f172a" stroke-width="1.5"/><text x="185" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><path d="M252.5 205 L252.5 210" stroke="#0f172a" stroke-width="1.5"/><text x="252.5" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">30</text><path d="M320 205 L320 210" stroke="#0f172a" stroke-width="1.5"/><text x="320" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">40</text><text x="51" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M45 174.1 L50 174.1" stroke="#0f172a" stroke-width="1.5"/><text x="41" y="178.091" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M45 143.2 L50 143.2" stroke="#0f172a" stroke-width="1.5"/><text x="41" y="147.182" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,0</text><path d="M45 112.3 L50 112.3" stroke="#0f172a" stroke-width="1.5"/><text x="41" y="116.273" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3,0</text><path d="M45 81.4 L50 81.4" stroke="#0f172a" stroke-width="1.5"/><text x="41" y="85.3636" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,0</text><path d="M45 50.5 L50 50.5" stroke="#0f172a" stroke-width="1.5"/><text x="41" y="54.4545" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5,0</text><path d="M50 50.5 L320 50.5" fill="none" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="318" y="44.4545" text-anchor="end" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x_f</text><path d="M50 127.7 L90.5 127.7 L90.5 205" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="5 4"/><text x="56" y="121.727" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x_f/2</text><path d="M50 205 L53.4 196.3 L56.8 188.1 L60.1 180.4 L63.5 173.1 L66.9 166.2 L70.2 159.7 L73.6 153.6 L77 147.8 L80.4 142.3 L83.8 137.2 L87.1 132.3 L90.5 127.7 L93.9 123.4 L97.2 119.3 L100.6 115.4 L104 111.8 L107.4 108.3 L110.8 105.1 L114.1 102 L117.5 99.1 L120.9 96.4 L124.2 93.8 L127.6 91.4 L131 89.1 L134.4 86.9 L137.8 84.9 L141.1 82.9 L144.5 81.1 L147.9 79.4 L151.2 77.8 L154.6 76.2 L158 74.8 L161.4 73.4 L164.8 72.1 L168.1 70.9 L171.5 69.8 L174.9 68.7 L178.2 67.7 L181.6 66.7 L185 65.8 L188.4 64.9 L191.8 64.1 L195.1 63.3 L198.5 62.6 L201.9 61.9 L205.2 61.3 L208.6 60.7 L212 60.1 L215.4 59.6 L218.8 59.1 L222.1 58.6 L225.5 58.1 L228.9 57.7 L232.2 57.3 L235.6 56.9 L239 56.5 L242.4 56.2 L245.8 55.9 L249.1 55.6 L252.5 55.3 L255.9 55 L259.2 54.8 L262.6 54.5 L266 54.3 L269.4 54.1 L272.8 53.9 L276.1 53.7 L279.5 53.5 L282.9 53.3 L286.2 53.2 L289.6 53 L293 52.9 L296.4 52.7 L299.8 52.6 L303.1 52.5 L306.5 52.4 L309.9 52.3 L313.2 52.2 L316.6 52.1 L320 52" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><g fill="#0f172a"><circle cx="56.1" cy="189.5" r="3.5"/><circle cx="62.8" cy="174.1" r="3.5"/><circle cx="70.9" cy="158.6" r="3.5"/><circle cx="79.7" cy="143.2" r="3.5"/><circle cx="90.5" cy="127.7" r="3.5"/><circle cx="103.3" cy="112.3" r="3.5"/><circle cx="120.2" cy="96.8" r="3.5"/><circle cx="143.8" cy="81.4" r="3.5"/></g><g fill="#0f6e56"><circle cx="90.5" cy="127.7" r="5"/></g><text x="96.5" y="195" text-anchor="start" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t₁/₂</text><text x="330" y="241" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t (min)</text><text x="54" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x (10⁻⁴ mol)</text></svg>
:::

La courbe montre que x croît de plus en plus lentement jusqu'au palier x_f ; le point vert, à la hauteur x_f/2, projeté sur l'axe du temps, donne t₁/₂.

::: exemple Du dosage du diiode à la courbe x = f(t)
Données : 40,0 mL de KI à 5,0·10⁻¹ mol·L⁻¹ et 10,0 mL de K₂S₂O₈ à 5,0·10⁻² mol·L⁻¹ ; on place d'abord dans le bécher le KI, de l'empois d'amidon et un premier volume V₀ = 0,50 mL de thiosulfate à C₀ = 0,20 mol·L⁻¹ ; l'ajout de K₂S₂O₈ déclenche la réaction et le chronomètre (t = 0) ; à chaque coloration bleue noire, on note la date et l'on ajoute aussitôt un nouveau volume V₀. Les dates du tableau sont des valeurs d'illustration.

1. nᵢ(I⁻) = 0,500 × 0,0400 = 2,0·10⁻² mol et nᵢ(S₂O₈²⁻) = 5,0·10⁻² × 0,0100 = 5,0·10⁻⁴ mol ; x ≤ 1,0·10⁻² pour I⁻ et x ≤ 5,0·10⁻⁴ pour S₂O₈²⁻, donc x_M = 5,0·10⁻⁴ mol, car on prend la plus petite valeur.
2. Chaque volume V₀ apporte C₀ · V₀ = 0,20 × 0,50·10⁻³ = 1,0·10⁻⁴ mol de S₂O₃²⁻ ; il consomme 5,0·10⁻⁵ mol de I₂, car I₂ réagit avec 2 S₂O₃²⁻.
3. À la p-ième coloration bleue, p volumes V₀ sont consommés et n(I₂) = p · C₀V₀ / 2 ; or n(I₂) = x, car le coefficient de I₂ est 1 : x = p · 5,0·10⁻⁵ mol.
4. Les p colorations apparaissent aux dates ci-dessous :

| p            | 1   | 2   | 3   | 4   | 5   | 6   | 7    | 8    |
| ------------ | --- | --- | --- | --- | --- | --- | ---- | ---- |
| t (min)      | 0,9 | 1,9 | 3,1 | 4,4 | 6,0 | 7,9 | 10,4 | 13,9 |
| x (10⁻⁴ mol) | 0,5 | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 | 3,5  | 4,0  |

5. Le palier de la courbe est x_f = 5,0·10⁻⁴ mol, égal à x_M ; la moitié, 2,5·10⁻⁴ mol, correspond à p = 5, donc t₁/₂ = 6,0 min.

:::

::: piege
**Erreur : croire que la transformation se termine à 2 × t₁/₂.** On le fait parce qu'on imagine deux moitiés successives. Ici 2 × 6,0 = 12 min, et à cette date x vaut environ 3,75·10⁻⁴ mol, soit les trois quarts de x_f : la courbe monte encore. Le temps de demi-réaction renseigne sur la rapidité de la transformation, jamais sur la date où elle s'arrête.
:::

::: propriete
**Avancement et temps de demi-réaction.** Au p-ième changement de couleur, x = p · C₀V₀ / 2 ; la courbe x = f(t) croît jusqu'à un palier x_f, et t₁/₂ se lit sur elle à la hauteur x_f / 2.
Cas limite : le facteur ½ vient de l'équation de dosage (2 S₂O₃²⁻ pour 1 I₂), pas de la réaction étudiée ; avec un dosage dans la proportion 1 pour 1, il disparaîtrait.
:::

::: verifie À toi : la septième coloration
Avec les mêmes solutions, la septième coloration bleue apparaît à t = 10,4 min. Quel est l'avancement à cette date, et quelle fraction de x_f représente-t-il ?

---

x = 7 × C₀V₀ / 2 = 7 × 5,0·10⁻⁵ = 3,5·10⁻⁴ mol, car chaque coloration correspond à 5,0·10⁻⁵ mol de diiode. Avec x_f = 5,0·10⁻⁴ mol, la fraction est 3,5 / 5,0 = 0,70 : au-delà de la moitié, ce qui est cohérent avec t₁/₂ = 6,0 min, plus petit que 10,4 min.
:::

::: retenir
On suit x(t) en dosant une espèce formée : x = p · C₀V₀ / 2 ici ; t₁/₂ est la durée pour atteindre x_f / 2, et il ne donne pas la date de fin de la transformation.
:::

## 🧪 L'avancement final : le mesurer

Dans la notion précédente, le système s'arrête sur un palier x_f. Mais le tableau d'avancement ne dit pas, à lui seul, quelle valeur l'avancement atteindra : seule une mesure l'apprend.
Comment déduire x_f d'une mesure faite à l'état final, par exemple le pH, et que vaut-il par rapport à x_M ?

::: definition
**Avancement final** — L'avancement final x_f est la valeur de x à l'état final, quand le système ne change plus à l'échelle macroscopique. On le détermine en mesurant, à l'état final, la quantité d'une espèce formée : x_f = n_f(espèce) / coefficient.
Dans ce chapitre, on passe du pH à la concentration en ions hydronium par :
$$ [H₃O⁺] = 10⁻ᵖᴴ mol·L⁻¹ $$
:::

| Mesure à l'état final                            | Quantité de matière déduite | Avancement final            |
| ------------------------------------------------ | --------------------------- | --------------------------- |
| pH d'une solution de volume V                    | n(H₃O⁺) = 10⁻ᵖᴴ · V         | x_f = n(H₃O⁺) / coefficient |
| masse m d'un précipité de masse molaire M        | n = m / M                   | x_f = n / coefficient       |
| volume V d'un gaz recueilli (volume molaire V_M) | n = V / V_M                 | x_f = n / coefficient       |

Chaque ligne suit le même chemin : de la mesure à une quantité de matière, puis de cette quantité à x_f en divisant par le coefficient de l'espèce mesurée.

::: exemple L'acide éthanoïque dans l'eau
Données : 1,0 mL d'acide éthanoïque pur (d = 1,05 ; M = 60,05 g·mol⁻¹) complété à V = 500 mL avec de l'eau ; le pH mesuré à l'état final est 3,1 ; ρ_eau = 1,0 g·mL⁻¹.

1. nᵢ = ρ · V / M = 1,05 × 1,0 / 60,05 = 1,75·10⁻² mol, car 1,0 mL de ce liquide pèse 1,05 g.
2. L'équation est CH₃CO₂H + H₂O ⇄ CH₃CO₂⁻ + H₃O⁺ ; l'eau, solvant, est en grand excès, donc seul l'acide peut s'épuiser et x_M = nᵢ = 1,75·10⁻² mol.
3. [H₃O⁺]_f = 10⁻³·¹ = 7,9·10⁻⁴ mol·L⁻¹, car le pH donne la concentration des ions hydronium.
4. n(H₃O⁺)_f = 7,9·10⁻⁴ × 0,500 = 4,0·10⁻⁴ mol, car on multiplie la concentration par le volume de la solution. Dans le tableau, H₃O⁺ vaut 0 au départ (on néglige les ions de l'eau) puis x : x_f = 4,0·10⁻⁴ mol.
5. x_f = 4,0·10⁻⁴ mol est bien plus petit que x_M = 1,75·10⁻² mol : il reste 1,75·10⁻² − 4,0·10⁻⁴ = 1,71·10⁻² mol d'acide, car le réactif limitant n'a été que très partiellement consommé.

:::

::: piege
**Erreur : prendre la concentration en ions hydronium pour une quantité de matière.** On le fait parce que le pH donne un nombre « tout fait » en mol·L⁻¹. Ici 7,9·10⁻⁴ est une concentration : écrire x_f = 7,9·10⁻⁴ mol ignorerait le volume et doublerait le résultat. Il faut multiplier par V = 0,500 L pour obtenir 4,0·10⁻⁴ mol.
:::

::: propriete
**Déterminer x_f.** x_f n'est pas fourni par le tableau d'avancement, c'est le résultat d'une mesure, que l'on convertit comme dans le tableau ci-dessus. On a toujours x_f ≤ x_M.
Cas limite : si l'espèce mesurée était déjà présente au départ, on utilise sa variation, x_f = (n_f − nᵢ) / coefficient pour un produit.
:::

::: verifie À toi : l'acide méthanoïque
On dissout 5,0·10⁻³ mol d'acide méthanoïque HCO₂H dans de l'eau pour obtenir V = 1,0 L de solution ; le pH final est 3,06. Quel est x_f, et le réactif limitant a-t-il disparu ? (10⁻³·⁰⁶ = 8,7·10⁻⁴)

---

[H₃O⁺]_f = 10⁻³·⁰⁶ = 8,7·10⁻⁴ mol·L⁻¹ et V = 1,0 L, donc x_f = 8,7·10⁻⁴ × 1,0 = 8,7·10⁻⁴ mol, car H₃O⁺ a le coefficient 1. L'acide est le réactif limitant, avec x_M = 5,0·10⁻³ mol ; comme x_f < x_M, il en reste 5,0·10⁻³ − 8,7·10⁻⁴ ≈ 4,1·10⁻³ mol : il n'a pas disparu.
:::

::: retenir
L'avancement final se détermine par une mesure à l'état final (pH, masse de précipité, volume de gaz) : x_f = n_f(espèce formée) / coefficient, avec [H₃O⁺] = 10⁻ᵖᴴ mol·L⁻¹, et il vérifie toujours x_f ≤ x_M.
:::

## ⚖️ Taux d'avancement final : transformation totale ou limitée

Dans le suivi du diiode, x_f est égal à x_M, et le réactif limitant a disparu. Pour l'acide éthanoïque, x_f est une petite fraction de x_M, et le réactif limitant reste presque entier.
Comment comparer ces deux comportements avec un seul nombre, et comment les nommer ?

::: definition
**Taux d'avancement final** — Le taux d'avancement final τ_f est le quotient de l'avancement final par l'avancement maximal ; c'est une grandeur sans unité, souvent donnée en pourcentage.
$$ τ_f = x_f / x_M $$
Une transformation est **totale** si τ_f = 1, et **limitée** si τ_f < 1 : dans une transformation limitée, aucun réactif n'a disparu et réactifs et produits coexistent à l'état final.
:::

::: figure Taux d'avancement final de deux transformations : la première atteint 100 %, la seconde seulement 2,3 %
<svg viewBox="0 0 340 170"><title>Taux d'avancement final de deux transformations, de 0 à 100 %</title><path d="M125 30 L125 118 L323 118" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M125 118 L125 124" stroke="#0f172a" stroke-width="1.5"/><text x="125" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0 %</text><path d="M220 118 L220 124" stroke="#0f172a" stroke-width="1.5"/><text x="220" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">50 %</text><path d="M315 118 L315 124" stroke="#0f172a" stroke-width="1.5"/><text x="315" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">100 %</text><path d="M315 22 L315 118" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="5 4"/><text x="315" y="16" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">τ_f = 1</text><rect x="125" y="36" width="190" height="26" fill="#0f6e56" opacity="0.35"/><rect x="125" y="36" width="190" height="26" fill="none" stroke="#0f172a" stroke-width="2"/><text x="220" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">100 %</text><rect x="125" y="76" width="4.4" height="26" fill="#b45309" opacity="0.5"/><rect x="125" y="76" width="4.4" height="26" fill="none" stroke="#0f172a" stroke-width="2"/><text x="137.37" y="94" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,3 %</text><text x="117" y="54" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I⁻ + S₂O₈²⁻</text><text x="117" y="94" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CH₃CO₂H + H₂O</text></svg>
:::

Les deux barres se lisent avec le pointillé vert, qui marque τ_f = 1 : la première touche la ligne, la seconde est loin d'elle.

::: exemple Deux transformations comparées
Données : l'oxydation de I⁻ par S₂O₈²⁻, avec x_f = x_M = 5,0·10⁻⁴ mol ; l'acide éthanoïque dans l'eau, avec x_f = 4,0·10⁻⁴ mol et x_M = 1,75·10⁻² mol.

1. Pour I⁻ et S₂O₈²⁻ : τ_f = 5,0·10⁻⁴ / 5,0·10⁻⁴ = 1, car x_f = x_M. La transformation est totale et le réactif limitant S₂O₈²⁻ a disparu.
2. Pour l'acide : τ_f = 4,0·10⁻⁴ / 1,75·10⁻² ≈ 0,023, soit 2,3 %, car on divise x_f par x_M.
3. Comme τ_f < 1, la transformation est limitée, car il reste de l'acide et que les produits sont déjà présents.
4. Vérification : x_f ne dépasse jamais x_M, donc τ_f est toujours compris entre 0 et 1 ✓.

:::

::: piege
**Erreur : conclure qu'une transformation est totale dès que l'on a repéré son réactif limitant.** On le fait parce que « limitant » semble dire « qui disparaît ». Pour l'acide éthanoïque, le réactif limitant est bien l'acide, avec x_M = 1,75·10⁻² mol, mais plus de 97 % de cette quantité restent présents : x_f est loin de x_M. Le réactif limitant ne disparaît entièrement que si la transformation est totale, c'est-à-dire si τ_f = 1.
:::

::: propriete
**Totale ou limitée.** τ_f = 1 : transformation totale, le réactif limitant disparaît ; τ_f < 1 : transformation limitée, tous les constituants coexistent. Une réaction limitée s'écrit souvent avec une double flèche ⇄.
Cas limite : pour une solution d'acide HA de concentration C et de pH mesuré, τ_f = 10⁻ᵖᴴ / C. L'acide éthanoïque à 5,0·10⁻² mol·L⁻¹ (pH 3,02) donne 1,9 % et à 1,0·10⁻³ mol·L⁻¹ (pH 3,87) donne 13,5 % : τ_f dépend de la concentration, et l'acide reste limité dans les deux cas.
:::

::: verifie À toi : le chlorure de plomb
On mélange V₁ = 50 mL de nitrate de plomb à 0,12 mol·L⁻¹ et V₂ = 50 mL de chlorure de potassium à 0,20 mol·L⁻¹ : Pb²⁺ + 2 Cl⁻ → PbCl₂(sd). On recueille 0,62 g de PbCl₂ (M = 278,2 g·mol⁻¹). Calcule x_M, x_f et τ_f, puis conclus.

---

nᵢ(Pb²⁺) = 0,12 × 0,050 = 6,0·10⁻³ mol et nᵢ(Cl⁻) = 0,20 × 0,050 = 1,0·10⁻² mol. Pb²⁺ donne x ≤ 6,0·10⁻³ et Cl⁻ donne x ≤ 1,0·10⁻² / 2 = 5,0·10⁻³, donc x_M = 5,0·10⁻³ mol et Cl⁻ est limitant. La masse donne x_f = n(PbCl₂) = 0,62 / 278,2 = 2,23·10⁻³ mol, car le coefficient de PbCl₂ est 1. Alors τ_f = 2,23·10⁻³ / 5,0·10⁻³ ≈ 0,45 < 1 : la transformation est limitée.
:::

::: retenir
Le taux d'avancement final τ_f = x_f / x_M est sans unité, compris entre 0 et 1 : τ_f = 1 pour une transformation totale, τ_f < 1 pour une transformation limitée où réactifs et produits coexistent.
:::

> 🏆 Tu sais maintenant suivre une réaction avec un seul nombre : écrire son tableau d'avancement, trouver l'avancement maximal et le réactif limitant, mesurer l'avancement final et décider, grâce à τ_f, si la transformation est totale ou limitée. Le thème suivant ouvre une question voisine, celle du temps : à quelle vitesse une transformation avance-t-elle ?
