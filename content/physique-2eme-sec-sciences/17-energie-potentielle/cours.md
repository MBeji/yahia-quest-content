# 🏔️ Énergie potentielle — l'énergie en réserve

> 💡 « L'eau retenue derrière un barrage ne bouge presque pas. D'où vient donc l'électricité qu'on en tire ? »

Une énergie peut **attendre**. Un arc tendu reste immobile, et pourtant il peut propulser une flèche à tout moment. Ce chapitre suit cette énergie en réserve, **sans aucune formule d'énergie** : on compare, on lit des mesures et on fait des bilans. Huit notions : l'énergie élastique, ses deux facteurs, l'énergie de pesanteur, ses facteurs, le niveau de référence, la conservation et les transformations.

## 🏹 L'énergie potentielle élastique

Un archer tend son arc et attend sans bouger.
La flèche n'est pas encore partie : où est l'énergie qui va la lancer ?

::: definition
**Énergie potentielle élastique** — un **corps élastique déformé** est un système matériel qui possède de l'énergie potentielle élastique, notée **E_pe**. Son unité dans le Système International est le **joule (J)**.
:::

::: figure Pour déformer un corps élastique, il faut au moins deux forces opposées
<svg viewBox="0 0 390 146"><title>Trois corps élastiques déformés : ressort, arc, gaz sous un piston</title><path d="M52.0 58.0 L56.0 49.0 L64.0 67.0 L72.0 49.0 L80.0 67.0 L88.0 49.0 L96.0 67.0 L104.0 49.0 L108.0 58.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M14 58 L45 58" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M50 58 L42.0 61.6 L42.0 54.4 Z" fill="#b91c1c"/><path d="M146 58 L115 58" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M110 58 L118.0 54.4 L118.0 61.6 Z" fill="#b91c1c"/><text x="30" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M24 36 L35 36" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M37 36 L33 33.5 L33 38.5 Z" fill="#b91c1c"/><text x="130" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F'</text><path d="M124 36 L135 36" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M137 36 L133 33.5 L133 38.5 Z" fill="#b91c1c"/><text x="80" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ressort comprimé</text><path d="M224 24 Q272 60 224 96" fill="none" stroke="#0f6e56" stroke-width="3"/><path d="M224 24 L198 60" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M198 60 L224 96" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M198 60 L179 60" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M174 60 L182.0 56.4 L182.0 63.6 Z" fill="#b91c1c"/><path d="M248 60 L277 60" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M282 60 L274.0 63.6 L274.0 56.4 Z" fill="#b91c1c"/><text x="222" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">arc tendu</text><rect x="322" y="48" width="48" height="48" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><rect x="322" y="40" width="48" height="9" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><path d="M346 10 L346 34" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M346 39 L342.4 31.0 L349.6 31.0 Z" fill="#b91c1c"/><text x="346" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">gaz</text><path d="M346 126 L346 103" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M346 98 L349.6 106.0 L342.4 106.0 Z" fill="#b91c1c"/><text x="346" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">gaz comprimé</text></svg>
:::

Une seule force ne suffit pas à déformer un ressort : il en faut au moins **deux, opposées**. Une **torsion** (un linge qu'on essore) ou une **flexion** (un plongeoir) demande des **couples** de forces. Tant que la cause de la déformation reste, l'énergie reste **en réserve** ; quand le corps se détend contre un solide libre, il la lui **transfère** sous forme d'énergie cinétique.

| Corps élastique déformé (valeurs du manuel) | E_pe |
|---|---|
| ressort du balancier d'un réveil, axe tourné d'un demi-tour | 80 μJ |
| dynamomètre indiquant 15 N, allongé de 10 cm | 0,75 J |
| ressort de raideur 500 N·m⁻¹ comprimé de 10 cm | 2,5 J |

::: exemple Comparer deux réserves
1. Dynamomètre : 0,75 J. Réveil : 80 μJ.
2. On met les deux dans la même unité : 80 μJ = 80 × 10⁻⁶ J = 0,000 08 J.
3. Le dynamomètre stocke donc beaucoup plus : 0,75 ÷ 0,000 08 = 9 375 fois plus.
:::

::: piege
**Erreur : comparer les nombres sans regarder l'unité.** « 80 est plus grand que 2,5, donc le réveil stocke plus. » Le préfixe micro vaut 10⁻⁶ : 80 μJ est bien plus petit que 2,5 J.
:::

::: verifie À toi : la corde sans flèche
Un archer lâche la corde tendue de son arc sans avoir posé de flèche. Que devient l'énergie de l'arc ?

---

Elle est tout de même transférée, sous d'autres formes, comme des vibrations sonores : on entend un son. Elle ne disparaît pas.
:::

::: retenir
Corps élastique déformé : il possède E_pe, en joules, tant que la déformation dure.
:::

## 📏 Premier facteur : la déformation d

Un pistolet à fléchettes dont on enfonce à peine le ressort tire mollement.
Comment le montrer par des mesures ?

::: propriete
**Déformation** — l'énergie potentielle élastique emmagasinée par un ressort est une **fonction croissante de sa déformation d**.
:::

::: figure Le ressort comprimé de d lance le solide, qui monte d'une distance D avant de rebrousser chemin
<svg viewBox="0 0 390 200"><title>Lanceur à ressort sur un banc incliné : distance D parcourue avant le rebroussement</title><path d="M30 170 L380 170" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M30 170 L368.3 46.9" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M30 170 L19.1 139.9" fill="none" stroke="#0f172a" stroke-width="4"/><path d="M27.1 156.2 L33.5 161.3 L36.7 145.2 L49.5 155.5 L52.7 139.4 L65.4 149.7 L68.6 133.6 L81.4 143.8 L84.6 127.8 L91.0 132.9" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M95.4 145.1 L119.9 136.2 L111.0 111.8 L86.5 120.7 Z" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M311.6 66.5 L336.0 57.6 L327.1 33.1 L302.7 42.0 Z" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/><text x="80" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">départ (S)</text><text x="356" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">arrêt</text><path d="M96 88 L307.5 11" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M312.2 9.3 L305.9 15.4 L303.5 8.7 Z" fill="#b91c1c"/><text x="190" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><path d="M85 170 A55 55 0 0 0 81.7 151.2" fill="none" stroke="#0f172a" stroke-width="1"/><text x="104" y="163" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><text x="130" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ressort comprimé de d au départ</text></svg>
:::

Sur un banc à coussin d'air incliné, les frottements sont éliminés. Plus le solide part vite, plus il monte loin : **D renseigne sur l'énergie reçue du ressort**. L'expérience du manuel utilise un solide de 50 g, un ressort de raideur 50 N·m⁻¹ et un angle α = 20°.

| d (cm) | 3 | 4,5 | 5,5 | 6,5 | 7,5 | 8,5 |
|---|---|---|---|---|---|---|
| D (m) | 0,135 | 0,300 | 0,450 | 0,625 | 0,830 | 1,070 |

::: figure D augmente quand la déformation d augmente
<svg viewBox="0 0 360 230"><title>Distance D parcourue en fonction de la déformation d du ressort</title><path d="M77 195 L77 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M109 195 L109 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M141 195 L141 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M173 195 L173 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M205 195 L205 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M237 195 L237 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M269 195 L269 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M301 195 L301 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M333 195 L333 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 169 L333 169" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 143 L333 143" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 117 L333 117" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 91 L333 91" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 65 L333 65" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 39 L333 39" fill="none" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="3 3"/><path d="M45 195 L346 195" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M351 195 L343.0 198.6 L343.0 191.4 Z" fill="#0f172a"/><path d="M45 195 L45 28" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M45 23 L48.6 31.0 L41.4 31.0 Z" fill="#0f172a"/><text x="45" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="77" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="109" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="141" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="173" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="205" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="237" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="269" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><text x="301" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><text x="333" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">9</text><text x="38" y="173" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,2</text><text x="38" y="147" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,4</text><text x="38" y="121" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,6</text><text x="38" y="95" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,8</text><text x="38" y="69" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><text x="38" y="43" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,2</text><text x="351" y="224" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d (cm)</text><text x="53" y="23" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D (m)</text><path d="M141 177.45 L189 156 L221 136.5 L253 113.75 L285 87.1 L317 55.9" fill="none" stroke="#b91c1c" stroke-width="2.2"/><circle cx="141" cy="177.45" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="189" cy="156" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="221" cy="136.5" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="253" cy="113.75" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="285" cy="87.1" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="317" cy="55.9" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/></svg>
:::

::: exemple Que dit le tableau ?
1. Le solide, le ressort et l'angle sont les mêmes à chaque essai : seule la déformation d change.
2. Quand d passe de 3 cm à 8,5 cm, D passe de 0,135 m à 1,070 m.
3. Le solide reçoit donc plus d'énergie : E_pe **croît avec d**.
:::

Les résultats sont les mêmes pour un ressort **allongé** ou **comprimé**. On admet qu'un ressort **non déformé** ne possède pas d'énergie potentielle élastique. L'énergie potentielle élastique n'est jamais négative.

::: piege
**Erreur : donner une énergie négative au ressort comprimé.** « Il est raccourci, donc son énergie est en dessous de zéro. » Non : comprimé ou allongé, un ressort déformé possède une énergie **positive**.
:::

::: verifie À toi : tirer ou pousser
Un ressort est allongé de 5 cm, puis, dans un autre essai, comprimé de 5 cm. Compare les deux énergies.

---

Elles sont égales et positives : seule la valeur de la déformation compte, pas son sens.
:::

::: retenir
Ressort : plus la déformation d est grande, plus E_pe est grande ; E_pe = 0 sans déformation.
:::

## 🔩 Second facteur : la raideur K

Un ressort de stylo et un ressort de voiture, enfoncés de la même longueur.
Stockent-ils la même énergie ?

::: propriete
**Raideur** — l'énergie potentielle élastique emmagasinée dans un ressort est une **fonction croissante de sa raideur K** et de sa déformation d.
:::

La **raideur K**, en N·m⁻¹, caractérise le ressort. Pour un ressort à spires non jointives, la **loi de Hooke** donne la tension : ‖T⃗‖ = K·d. Il faut donc une force plus grande pour déformer un ressort plus raide.

::: figure La tension T⃗ du ressort comprimé de d est dirigée vers l'extrémité libre
<svg viewBox="0 0 280 170"><title>Ressort à vide puis comprimé : la tension T est dirigée vers l'extrémité libre</title><path d="M30 21 L30 69" fill="none" stroke="#0f172a" stroke-width="4"/><path d="M30 101 L30 149" fill="none" stroke="#0f172a" stroke-width="4"/><path d="M32.0 45.0 L42.0 36.0 L62.0 54.0 L82.0 36.0 L102.0 54.0 L122.0 36.0 L142.0 54.0 L162.0 36.0 L182.0 54.0 L202.0 36.0 L222.0 54.0 L232.0 45.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M32.0 125.0 L38.5 116.0 L51.5 134.0 L64.5 116.0 L77.5 134.0 L90.5 116.0 L103.5 134.0 L116.5 116.0 L129.5 134.0 L142.5 116.0 L155.5 134.0 L162.0 125.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M232 60 L232 150" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M162 100 L162 162" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M162 155 L227 155" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M232 155 L224.0 158.6 L224.0 151.4 Z" fill="#0f6e56"/><path d="M232 155 L167 155" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M162 155 L170.0 151.4 L170.0 158.6 Z" fill="#0f6e56"/><text x="197" y="148" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d</text><path d="M162 125 L217 125" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M222 125 L214.0 128.6 L214.0 121.4 Z" fill="#b91c1c"/><text x="210" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">T</text><path d="M204 104 L215 104" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M217 104 L213 101.5 L213 106.5 Z" fill="#b91c1c"/><text x="135" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">longueur naturelle</text><text x="97" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">comprimé de d</text></svg>
:::

Voici l'essai du manuel : même solide de 50 g, même déformation d = 6 cm, même angle de 20°.

| K (N·m⁻¹) | 25 | 50 | 75 | 100 |
|---|---|---|---|---|
| D (m) | 0,265 | 0,530 | 0,80 | 1,065 |

::: exemple Changer seulement de ressort
1. La déformation reste 6 cm : seule la raideur change.
2. De 25 à 100 N·m⁻¹, D passe de 0,265 m à 1,065 m.
3. Le ressort le plus raide a cédé le plus d'énergie : E_pe **croît avec K**.
:::

La règle s'étend à tout corps élastique : E_pe croît avec la déformation et avec les coefficients qui caractérisent ce corps. Certains ressorts (ceux d'un matelas, coniques) ne suivent pas la loi de Hooke. Pour un **gaz comprimé**, loin des conditions de sa liquéfaction, E_pe dépend très peu de la nature du gaz : elle dépend essentiellement de sa **pression** et de son **volume**.

::: piege
**Erreur : oublier un des deux facteurs.** « Le ressort raide stocke toujours plus. » Seulement **à déformation égale** : un ressort souple très comprimé peut stocker plus qu'un ressort raide à peine touché.
:::

::: verifie À toi : deux ressorts
Valeurs d'illustration. Deux ressorts, de raideurs 40 N·m⁻¹ et 200 N·m⁻¹, sont comprimés chacun de 3 cm. Lequel stocke le plus ?

---

Celui de 200 N·m⁻¹ : à déformation égale, E_pe croît avec la raideur.
:::

::: retenir
E_pe d'un ressort croît avec K et avec d ; ‖T⃗‖ = K·d.
:::

## 🌍 L'énergie potentielle de pesanteur

Tu poses ton cartable sur la plus haute étagère, puis il tombe.
Il arrive vite au sol : qui lui a fourni cette énergie ?

::: definition
**Énergie potentielle de pesanteur** — le système **{corps (C), Terre}** possède de l'énergie potentielle de pesanteur, notée **E_pp**, en joules. Elle est due à l'interaction gravitationnelle entre le corps et la Terre.
:::

::: figure Le système (S) = {corps (C), Terre} : deux parties qui s'attirent à distance
<svg viewBox="0 0 330 280"><title>Système corps et Terre : deux forces d'interaction à distance</title><circle cx="150" cy="205" r="55" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><text x="150" y="236" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Terre</text><rect x="134" y="42" width="32" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="184" y="52" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">corps (C)</text><rect x="80" y="18" width="220" height="252" rx="14" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="6 4"/><circle cx="150" cy="55" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><path d="M150 55 L150 100" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M150 105 L146.4 97.0 L153.6 97.0 Z" fill="#b91c1c"/><text x="168" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M162 88 L173 88" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M175 88 L171 85.5 L171 90.5 Z" fill="#b91c1c"/><circle cx="150" cy="205" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><path d="M150 205 L150 160" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M150 155 L153.6 163.0 L146.4 163.0 Z" fill="#b91c1c"/><text x="168" y="170" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P'</text><path d="M162 158 L173 158" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M175 158 L171 155.5 L171 160.5 Z" fill="#b91c1c"/><text x="262" y="260" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(S)</text><path d="M222 82 L222 117" fill="none" stroke="#1d4ed8" stroke-width="1.8"/><path d="M222 122 L218.4 114.0 L225.6 114.0 Z" fill="#1d4ed8"/><text x="240" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">g</text><path d="M234 96 L245 96" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M247 96 L243 93.5 L243 98.5 Z" fill="#1d4ed8"/></svg>
:::

Ce système est **déformable** : la distance entre ses deux parties peut changer. Un corps lancé vers le haut perd de l'énergie cinétique pendant que le système la met en réserve ; retenu en haut, il reste immobile ; relâché, il la restitue en retombant. L'énergie de pesanteur n'appartient donc pas au corps seul et ne peut pas être définie dans un système indéformable.

| Situation (valeurs du manuel) | Ordre de grandeur |
|---|---|
| 1 kg élevé de 1 m | 10 J |
| adulte qui passe de la position étendue à la position debout | environ 560 J |
| 100 m³ d'eau d'un château d'eau, à 15 m du sol | 15 × 10⁶ J |

::: exemple Le château d'eau
1. Système : {eau, Terre}. L'eau est à 15 m au-dessus du sol.
2. Réserve : 15 × 10⁶ J = 15 MJ, soit 15 000 kJ.
3. Comparaison : 15 000 000 J ÷ 10 J = 1 500 000 fois l'énergie d'1 kg élevé de 1 m.
:::

::: piege
**Erreur : confondre ce qui est en réserve et ce qui est en mouvement.** Un pot immobile sur un balcon n'a pas d'énergie cinétique, mais le système {pot, Terre} possède de l'énergie potentielle de pesanteur.
:::

::: verifie À toi : l'oiseau sur le fil
Un oiseau est posé, immobile, sur un fil haut. Quel système possède de l'énergie potentielle de pesanteur ? Le sol est pris pour référence.

---

Le système {oiseau, Terre} : l'oiseau est en altitude. Il n'a pas d'énergie cinétique, puisqu'il est immobile.
:::

::: retenir
E_pp appartient au système {corps, Terre}, déformable ; elle se mesure en joules.
:::

## ⛰️ Les facteurs de l'énergie de pesanteur

Un caillou et un rocher tombent de la même falaise.
Lequel fera le plus de dégâts, et pourquoi ?

::: propriete
**Facteurs** — l'énergie potentielle de pesanteur du système {corps, Terre} est une **fonction croissante de la masse m** du corps, de son **altitude h** par rapport au plan de référence et de l'**intensité de la pesanteur ‖g⃗‖**.
:::

**L'altitude.** Une chute libre sans vitesse initiale, dont on mesure la vitesse V à l'altitude zéro :

| h (m) | 0,8 | 1,0 | 1,2 | 1,4 | 1,6 | 1,8 |
|---|---|---|---|---|---|---|
| V (m·s⁻¹) | 4 | 4,4 | 4,9 | 5,2 | 5,6 | 5,9 |

Plus le corps part de haut, plus il arrive vite : la réserve de départ était plus grande.

**La masse.** Trois corps portant la même pointe d'acier sont lâchés de 1 m sur une planche.

::: figure Même vitesse d'arrivée, mais une empreinte plus profonde pour une masse plus grande
<svg viewBox="0 0 380 208"><title>Trois masses lâchées de la même hauteur : empreintes de plus en plus profondes</title><rect x="20" y="120" width="90" height="46" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="63" y="98" width="4" height="30" fill="#475569" stroke="#0f172a" stroke-width="1"/><rect x="53" y="76" width="24" height="22" fill="#94a3b8" stroke="#0f172a" stroke-width="1.5"/><path d="M86 120 L86 128" fill="none" stroke="#b91c1c" stroke-width="2"/><text x="65" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5 kg</text><rect x="140" y="120" width="90" height="46" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="183" y="106" width="4" height="30" fill="#475569" stroke="#0f172a" stroke-width="1"/><rect x="170" y="84" width="30" height="22" fill="#94a3b8" stroke="#0f172a" stroke-width="1.5"/><path d="M206 120 L206 136" fill="none" stroke="#b91c1c" stroke-width="2"/><text x="185" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1 kg</text><rect x="260" y="120" width="90" height="46" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="303" y="118" width="4" height="30" fill="#475569" stroke="#0f172a" stroke-width="1"/><rect x="287" y="96" width="36" height="22" fill="#94a3b8" stroke="#0f172a" stroke-width="1.5"/><path d="M326 120 L326 148" fill="none" stroke="#b91c1c" stroke-width="2"/><text x="305" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2 kg</text><path d="M8 30 L372 30" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="190" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">même hauteur de lâcher : 1 m</text><text x="190" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">trait rouge : profondeur de l'empreinte</text></svg>
:::

**La pesanteur.** ‖g⃗‖ dépend du lieu : E_pp en dépend aussi.

::: exemple Lire les deux expériences
1. Chute : quand h passe de 0,8 m à 1,8 m, V passe de 4 à 5,9 m·s⁻¹. Donc E_pp croît avec h.
2. Pointes : la hauteur est la même, l'empreinte la plus profonde est celle des 2 kg. Donc E_pp croît avec m.
3. Dans chaque expérience, un seul facteur change.
:::

C'est le principe du **mouton** des chantiers : une masse frappante tombe le long d'une glissière et enfonce un pieu.

::: piege
**Erreur : croire que la masse change la vitesse d'arrivée.** En chute libre, le mouvement ne dépend pas de la masse. C'est l'**énergie** qui est plus grande pour la masse la plus grande.
:::

::: verifie À toi : sur la Lune
Le même sac est posé à 2 m au-dessus du sol, sur la Terre puis sur la Lune, où la pesanteur est plus faible. Compare les deux énergies potentielles de pesanteur, le sol étant la référence.

---

Elle est plus petite sur la Lune : E_pp croît avec ‖g⃗‖, à masse et altitude égales.
:::

::: retenir
E_pp croît avec m, avec h et avec ‖g⃗‖.
:::

## 🧭 Choisir le niveau de référence

« Ce vase est à 2,5 m. » « Non, à 4,5 m. »
Deux élèves regardent le même vase : qui a raison ?

::: definition
**Plan de référence** — plan horizontal, choisi librement, où l'on prend **E_pp = 0**. L'altitude h se compte à partir de lui.
:::

::: figure Deux références, deux altitudes, mais la même différence d'altitude (valeurs d'illustration)
<svg viewBox="0 0 390 226"><title>Deux observateurs mesurent les altitudes d'un même corps depuis deux niveaux de référence</title><path d="M10 200 L380 200" fill="none" stroke="#0f172a" stroke-width="2"/><rect x="10" y="140" width="90" height="60" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/><path d="M100 140 L380 140" fill="none" stroke="#0f6e56" stroke-width="1" stroke-dasharray="6 4"/><rect x="190" y="57" width="16" height="16" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><rect x="190" y="102" width="16" height="16" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><text x="214" y="69.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">position 1</text><text x="214" y="114" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">position 2</text><path d="M182 65 L190 65" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M182 110 L190 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M130 140 L130 70" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M130 65 L133.6 73.0 L126.4 73.0 Z" fill="#0f6e56"/><path d="M165 140 L165 115" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M165 110 L168.6 118.0 L161.4 118.0 Z" fill="#0f6e56"/><text x="124" y="92.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h₁ = 2,5 m</text><text x="171" y="129.5" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h'₁ = 1 m</text><path d="M300 200 L300 70" fill="none" stroke="#1d4ed8" stroke-width="1.4"/><path d="M300 65 L303.6 73.0 L296.4 73.0 Z" fill="#1d4ed8"/><path d="M345 200 L345 115" fill="none" stroke="#1d4ed8" stroke-width="1.4"/><path d="M345 110 L348.6 118.0 L341.4 118.0 Z" fill="#1d4ed8"/><text x="294" y="164.0" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h₂ = 4,5 m</text><text x="345" y="102" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h'₂ = 3 m</text><text x="52" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">terrasse : obs. 1</text><text x="60" y="218" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sol : obs. 2</text></svg>
:::

Le choix est arbitraire : E_pp n'est pas connue « dans l'absolu », seules ses **variations** comptent. Elles dépendent de la **différence d'altitude** entre le départ et l'arrivée : E_pp **augmente** à la montée et **diminue** à la descente. Sous le plan de référence, l'altitude est négative et E_pp est plus petite qu'au niveau de référence : elle est donc inférieure à zéro. C'est possible pour E_pp, jamais pour E_pe.

::: exemple Deux observateurs (valeurs d'illustration)
1. Observateur 1 (terrasse) : le corps descend de h₁ = 2,5 m à h'₁ = 1 m.
2. Observateur 2 (sol, 2 m plus bas) : le même corps descend de h₂ = 4,5 m à h'₂ = 3 m.
3. Différences : 2,5 − 1 = 1,5 m et 4,5 − 3 = 1,5 m. La diminution de E_pp est la même pour les deux.
:::

::: piege
**Erreur : croire que E_pp = 0 signifie « plus d'énergie possible ».** Le zéro est un choix : un corps au niveau de référence peut encore tomber plus bas, et E_pp diminue alors.
:::

::: verifie À toi : l'ascenseur
Un ascenseur descend du 5ᵉ au 2ᵉ étage. La référence est le 2ᵉ étage. Comment évolue E_pp, et que vaut-elle à l'arrivée ?

---

Elle diminue pendant la descente et vaut zéro à l'arrivée, au niveau de référence.
:::

::: retenir
La référence se choisit ; la variation de E_pp ne dépend que de la différence d'altitude.
:::

## ♻️ L'énergie mécanique et sa conservation

La boule d'un pendule descend, remonte, redescend.
Qu'est-ce qui reste constant dans ce va-et-vient ?

::: propriete
**Conservation** — l'énergie mécanique totale est **E_M = E_c + E_pe + E_pp**, avec E_c l'énergie cinétique (écrite Ec au chapitre précédent). Dans un système **sans frottement** et **mécaniquement isolé** (aucune action extérieure motrice ou résistante), E_M est **conservée**.
:::

::: figure L'énergie change de forme, la somme reste la même (valeurs d'illustration)
<svg viewBox="0 0 390 200"><title>Énergie du pendule en trois positions : la somme reste 0,80 J</title><path d="M30 150 L370 150" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="60" y="54" width="30" height="96" fill="#93c5fd" stroke="#0f172a" stroke-width="1.5"/><text x="92" y="168" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A : extrémité</text><rect x="170" y="114" width="30" height="36" fill="#93c5fd" stroke="#0f172a" stroke-width="1.5"/><rect x="204" y="90" width="30" height="60" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><text x="202" y="168" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I : entre les deux</text><rect x="314" y="54" width="30" height="96" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><text x="312" y="168" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B : point bas</text><path d="M30 54 L370 54" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="6 4"/><text x="370" y="46" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E_M = 0,80 J</text><rect x="70" y="182" width="12" height="12" fill="#93c5fd" stroke="#0f172a" stroke-width="1.5"/><text x="88" y="192" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E_pp</text><rect x="230" y="182" width="12" height="12" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><text x="248" y="192" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E_c</text></svg>
:::

Les formes se transforment les unes dans les autres, mais la somme ne change pas. Avec des **frottements**, E_M **diminue** : la partie qui manque n'a pas disparu, elle a été transférée ailleurs, par chaleur.

::: exemple Le pendule sans frottement (valeurs d'illustration, référence au point bas)
1. Lâchée en A, sans vitesse : E_c = 0 et E_pp = 0,80 J, donc E_M = 0,80 J.
2. En I : E_pp = 0,30 J, donc E_c = 0,80 − 0,30 = 0,50 J.
3. En B, point le plus bas : E_pp = 0, donc E_c = 0,80 J. La vitesse y est maximale.
:::

::: methode Faire un bilan d'énergie
1. Choisir le système et le plan de référence.
2. Écrire les formes présentes à chaque instant (les autres valent zéro).
3. Sans frottement ni action extérieure : la somme est la même aux deux instants.
4. Avec frottement : E_M est plus petite à la fin ; ce qui manque a été transféré par chaleur.
:::

::: piege
**Erreur : conserver E_M alors qu'il y a des frottements.** Une luge sur la neige qui freine n'arrive pas avec toute son énergie de départ.
:::

::: verifie À toi : le toboggan
Valeurs d'illustration. Au sommet d'un toboggan, un enfant immobile : E_pp = 300 J (référence en bas). En bas : E_c = 210 J. Y a-t-il eu des frottements ?

---

Oui. Au sommet, E_M = 300 J ; en bas, E_M = 210 J. Elle a diminué : une partie a été transférée par chaleur.
:::

::: retenir
Sans frottement, système isolé : E_M = E_c + E_pe + E_pp reste constante.
:::

## 🎢 Suivre les transformations, utiliser la réserve

Au Grand Huit, les bosses ne sont pas toutes à la même hauteur.
Pourquoi ne peut-on pas les construire n'importe comment ?

::: methode Suivre l'énergie d'un mouvement
1. La **vitesse** signale E_c.
2. La **déformation** d'un corps élastique signale E_pe.
3. L'**altitude** signale E_pp.
4. Quand une forme diminue, une autre augmente.
:::

::: figure Sans frottement, le chariot lâché en A ne peut pas dépasser le niveau de A
<svg viewBox="0 0 400 196"><title>Profil d'un Grand Huit : départ en A, bosses plus basses que A</title><path d="M15 170 L385 170" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M30 50 C70 50 70 140 110 140 C155 140 155 80 200 80 C240 80 240 155 280 155 C320 155 320 110 360 110" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M30 50 L385 50" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 4"/><circle cx="30" cy="50" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/><text x="30" y="28" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="110" cy="140" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/><text x="110" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="200" cy="80" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/><text x="200" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><circle cx="280" cy="155" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/><text x="280" y="145.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><circle cx="360" cy="110" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.5"/><text x="360" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="385" y="42" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">niveau du départ</text><text x="200" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sol</text></svg>
:::

Sans frottement, le chariot lâché en A atteint au plus le niveau de A. Avec frottements, E_M diminue : les bosses suivantes doivent être **de plus en plus basses**.

::: exemple Le saut à la perche
1. Course d'élan : l'athlète a surtout de l'énergie cinétique.
2. La perche fléchit : une part devient élastique.
3. La perche se redresse et soulève l'athlète : énergie de pesanteur, maximale au sommet.
4. Chute : elle redevient cinétique.
:::

**Des réserves utiles.** Les barrages retiennent l'eau en altitude : son énergie de pesanteur devient cinétique dans la descente, puis sert à produire de l'électricité. Les châteaux d'eau, sur les collines, alimentent les derniers étages **sans motopompe**.

::: figure L'eau d'un réservoir haut arrive sans pompe dans un immeuble situé plus bas
<svg viewBox="0 0 400 200"><title>Château d'eau sur une colline alimentant un immeuble plus bas</title><path d="M10 190 L390 190" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M10 190 L70 110 L120 110 L170 190" fill="none" stroke="#0f6e56" stroke-width="2"/><rect x="72" y="50" width="46" height="40" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M82 90 L82 110" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M108 90 L108 110" fill="none" stroke="#0f172a" stroke-width="2"/><text x="95" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">réservoir</text><rect x="270" y="100" width="80" height="90" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/><rect x="282" y="118" width="16" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><rect x="320" y="118" width="16" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><rect x="282" y="148" width="16" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><rect x="320" y="148" width="16" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><path d="M118 80 L140 80 L140 184 L250 184 L250 164 L270 164" fill="none" stroke="#1d4ed8" stroke-width="3"/><path d="M118 50 L385 50" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M375 190 L375 56" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M375 51 L378.6 59.0 L371.4 59.0 Z" fill="#b91c1c"/><text x="368" y="70" text-anchor="end" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">altitude</text><text x="205" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">canalisation</text><text x="310" y="93" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">immeuble</text></svg>
:::

**Des réserves dangereuses.** Glissements de terrain et météorites libèrent une énergie de pesanteur qui devient cinétique.

::: piege
**Erreur : croire qu'une machine ou une piste « fabrique » de l'énergie.** Elle transforme ou transmet ; elle ne crée rien. Pour monter plus haut qu'au départ, il faut un apport d'énergie.
:::

::: verifie À toi : la balle qui rebondit
Une balle lâchée remonte un peu moins haut à chaque rebond. Que peux-tu dire de E_M ?

---

Elle diminue à chaque rebond : une partie est transférée par chaleur et par le son, lors des chocs et par le frottement de l'air.
:::

::: retenir
Vitesse, déformation, altitude : trois formes qui se transforment ; rien ne se crée.
:::
