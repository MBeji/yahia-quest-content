# ⚗️ Quantité de matière et grandeur physique — de la balance au conductimètre

> 💡 «On ne voit pas les moles : on les calcule à partir de ce qu'un appareil sait mesurer.»

La poche de perfusion d'un hôpital porte « chlorure de sodium 9 ‰ ». Comment retrouver la concentration d'une telle solution sans dosage à la burette ? Huit notions y mènent : la masse, le volume d'un gaz, la masse volumique, la concentration, la dilution, la conductance, ce qui la fait varier et la droite d'étalonnage. On suppose acquis : la mole, les masses molaires atomiques et la loi d'Ohm.

## ⚖️ La balance : n = m / M

Au laboratoire, une coupelle vide pèse 32,40 g ; chargée de cristaux de carbonate de sodium Na₂CO₃, elle pèse 35,05 g.
Combien d'ions sodium, comptés en moles, a-t-on posés sur le plateau ?

::: definition
**Masse molaire** — La masse molaire M d'une espèce chimique est la masse d'une mole de cette espèce, en g·mol⁻¹. Pour un échantillon de masse m (en g), la quantité de matière (en mol) vaut :
$$ n = m / M $$
:::

::: exemple Les cristaux de la coupelle
Données : M(Na) = 23 ; M(C) = 12 ; M(O) = 16 g·mol⁻¹.

1. m = 35,05 − 32,40 = 2,65 g, car la coupelle ne fait pas partie de l'échantillon.
2. M = 2 × 23 + 12 + 3 × 16 = 106 g·mol⁻¹, car chaque indice compte ses atomes.
3. n = m / M = 2,65 / 106 = 2,50 × 10⁻² mol de Na₂CO₃.
4. n(Na) = 2 × 2,50 × 10⁻² = 5,00 × 10⁻² mol, car chaque entité Na₂CO₃ contient deux Na.

:::

::: methode
**De la pesée à la quantité voulue.**

1. Isoler la masse de l'échantillon (différence de deux pesées) et l'exprimer en grammes.
2. Calculer M à partir de la formule.
3. Diviser : n = m / M.
4. Si la question porte sur un atome ou un ion, multiplier par son indice dans la formule.

Cas limite : un gaz se pèse mal ; on mesure plutôt son volume.
:::

::: piege
**Erreur : donner la quantité de l'espèce quand on demande celle d'un de ses atomes.** On le fait parce que n = m / M « termine » le calcul. Une mole d'ammoniac NH₃ contient une mole d'atomes N, mais trois moles d'atomes H.
:::

::: verifie À toi : que doit afficher la balance ?
Une coupelle vide pèse 12,50 g. On veut y déposer 0,020 mol de carbonate de calcium CaCO₃ (M = 100 g·mol⁻¹). Quelle masse doit afficher la balance ?

---

La masse à déposer est m = n × M = 0,020 × 100 = 2,0 g. La balance doit afficher 12,50 + 2,00 = 14,50 g.
:::

::: retenir
La pesée donne n = m / M ; l'indice de la formule donne ensuite la quantité de chaque atome.
:::

## 🎈 L'éprouvette à gaz : n = V / V_M

Une éprouvette retournée recueille 480 mL d'un gaz à 25 °C sous 1,013 × 10⁵ Pa. La balance indique que ce gaz pèse 0,88 g.
Que peut-on apprendre sur ses molécules ?

::: definition
**Volume molaire** — V_M est le volume occupé par une mole, en L·mol⁻¹. Pour un gaz, il dépend de la température et de la pression :
$$ n = V / V_M $$
V et V_M sont pris dans les mêmes conditions.
:::

| Conditions | V_M d'un gaz |
| --- | --- |
| 25 °C, 1,013 × 10⁵ Pa | 24 L·mol⁻¹ |
| conditions normales (CNTP, 0 °C) | 22,4 L·mol⁻¹ |

Chaque ligne du tableau associe une valeur à ses conditions : on lit d'abord la température, ensuite le volume molaire.

::: exemple La masse molaire d'un gaz recueilli
1. Le corps est un gaz à 25 °C : V_M = 24 L·mol⁻¹.
2. V = 480 mL = 0,480 L.
3. n = V / V_M = 0,480 / 24 = 2,0 × 10⁻² mol.
4. M = m / n = 0,88 / 2,0 × 10⁻² = 44 g·mol⁻¹.

:::

::: methode
**Exploiter un volume de gaz.**

1. Vérifier que le corps est gazeux et choisir V_M d'après les conditions.
2. Convertir V en litres.
3. Calculer n = V / V_M.
4. Relier à la masse : m = n × M, ou M = m / n.

Cas limite : M = 44 g·mol⁻¹ convient au dioxyde de carbone comme au propane C₃H₈ ; la masse molaire seule ne nomme pas le gaz.
:::

::: piege
**Erreur : prendre 22,4 L·mol⁻¹ à la température de la salle.** Ici, 0,480 / 22,4 donnerait M ≈ 41 g·mol⁻¹. La valeur 22,4 appartient aux conditions normales ; à 25 °C on prend 24.
:::

::: verifie À toi : deux ampoules jumelles
Deux ampoules de 1,2 L contiennent l'une du dihydrogène, l'autre du dichlore, à 25 °C sous 1,013 × 10⁵ Pa. Quelles masses de gaz renferment-elles ? (H = 1 ; Cl = 35,5 g·mol⁻¹)

---

Même volume, mêmes conditions : n = 1,2 / 24 = 5,0 × 10⁻² mol dans chacune. m(H₂) = 0,10 g et m(Cl₂) = 3,55 g : même quantité, masses très différentes.
:::

::: retenir
Pour un gaz seulement, n = V / V_M, avec la valeur de V_M des conditions de mesure.
:::

## 🧊 La masse volumique : n = ρ × V / M

Un cube d'aluminium de 2,0 cm d'arête sert de cale dans un tiroir. Aucune balance à portée, mais une règle.
Combien de moles d'atomes renferme-t-il ?

::: definition
**Masse volumique et densité** — ρ = m / V. La densité par rapport à l'eau, d = ρ / ρ_eau, n'a pas d'unité. Pour un solide ou un liquide :
$$ n = ρ × V / M = ρ_eau × d × V / M $$
:::

| Température de l'eau | 4 °C | 15 °C | 25 °C |
| --- | --- | --- | --- |
| ρ_eau (g·cm⁻³) | 1,00000 | 0,99913 | 0,99707 |

L'eau a sa masse volumique maximale à 4 °C ; pour un calcul courant, on garde ρ_eau = 1,0 g·cm⁻³, soit 1 000 g·L⁻¹.

::: exemple Le cube d'aluminium
Données : ρ = 2,70 g·cm⁻³ ; M(Al) = 27 g·mol⁻¹.

1. V = 2,0³ = 8,0 cm³, dans l'unité de volume de ρ.
2. m = ρ × V = 2,70 × 8,0 = 21,6 g.
3. n = m / M = 21,6 / 27 = 0,80 mol.

:::

::: methode
**Du volume d'un solide ou d'un liquide à n.**

1. Obtenir V dans l'unité qui accompagne ρ.
2. Calculer m = ρ × V, avec ρ = ρ_eau × d si l'on connaît la densité.
3. Diviser par M.

Cas limite : la masse volumique dépend un peu de la température ; en général elle diminue quand on chauffe.
:::

::: piege
**Erreur : employer la densité comme une masse volumique en g·L⁻¹.** Pour 100 mL d'acide éthanoïque pur (d = 1,05 ; M = 60 g·mol⁻¹), 1,05 × 0,100 / 60 ≈ 1,8 × 10⁻³ mol est mille fois trop faible. Le bon calcul est 1 000 × 1,05 × 0,100 / 60 ≈ 1,75 mol.
:::

::: verifie À toi : un cube deux fois plus grand
On remplace la cale par un cube d'aluminium d'arête 4,0 cm. Par combien la quantité d'aluminium est-elle multipliée ?

---

Le volume est multiplié par 2³ = 8, donc la masse et n aussi : n = 8 × 0,80 = 6,4 mol.
:::

::: retenir
Solide ou liquide : n = ρ × V / M ; la densité devient une masse volumique après multiplication par ρ_eau.
:::

## 🧂 En solution : n = C × V

On dissout 5,55 g de chlorure de calcium CaCl₂ et l'on obtient 500 mL de solution.
Combien de moles d'ions chlorure nagent dans ce flacon ?

::: definition
**Concentrations** — La concentration molaire d'un soluté est C = n / V (mol·L⁻¹), V étant le volume de la solution ; donc n = C × V. La concentration massique est C_m = m / V = C × M (g·L⁻¹).
:::

::: exemple Le flacon de chlorure de calcium
Données : M(CaCl₂) = 111 g·mol⁻¹ ; dissolution : CaCl₂ → Ca²⁺ + 2 Cl⁻.

1. n = m / M = 5,55 / 111 = 5,00 × 10⁻² mol.
2. C = n / V = 5,00 × 10⁻² / 0,500 = 0,100 mol·L⁻¹.
3. C_m = C × M = 0,100 × 111 = 11,1 g·L⁻¹.
4. n(Cl⁻) = 2 × 5,00 × 10⁻² = 0,100 mol.

:::

::: methode
**Du soluté pesé à l'ion demandé.**

1. Passer de la masse à la quantité de soluté.
2. Diviser par le volume de la solution, en litres.
3. Au besoin, donner la concentration massique C × M.
4. Appliquer le coefficient de l'ion dans l'équation de dissolution.

Cas limite : V est le volume de la solution obtenue, pas celui de l'eau versée.
:::

::: piege
**Erreur : attribuer à chaque ion la quantité du composé.** Ici, chaque entité CaCl₂ libère deux ions Cl⁻ : [Cl⁻] = 2 C = 0,200 mol·L⁻¹, tandis que [Ca²⁺] = C.
:::

::: verifie À toi : un sulfate de sodium
On prélève 50 mL d'une solution de Na₂SO₄ à 0,20 mol·L⁻¹ (Na₂SO₄ → 2 Na⁺ + SO₄²⁻). Quelles quantités d'ions contient le prélèvement ?

---

n(Na₂SO₄) = 0,20 × 0,050 = 1,0 × 10⁻² mol, d'où 2,0 × 10⁻² mol de Na⁺ et 1,0 × 10⁻² mol de SO₄²⁻.
:::

::: retenir
n = C × V pour le soluté ; chaque ion suit son coefficient.
:::

## 🥤 Diluer pour préparer des solutions

Il faut 250 mL d'une solution à 2,0 × 10⁻³ mol·L⁻¹ et l'armoire ne contient qu'une solution à 0,10 mol·L⁻¹.
Quelle pipette choisir ?

::: definition
**Dilution** — Ajouter de l'eau à un prélèvement V₀ d'une solution mère (C₀) donne une solution fille (C, volume V) qui contient la même quantité de soluté :
$$ C₀ × V₀ = C × V $$
Le facteur de dilution est F = C₀ / C = V / V₀.
:::

::: exemple Cinquante fois moins concentrée
1. F = C₀ / C = 0,10 / 2,0 × 10⁻³ = 50.
2. V₀ = V / F = 250 / 50 = 5,0 mL.
3. On prélève 5,0 mL à la pipette jaugée, on les verse dans la fiole de 250 mL, puis on complète au trait avec de l'eau distillée.
4. Contrôle : 0,10 × 5,0 × 10⁻³ = 5,0 × 10⁻⁴ mol et 2,0 × 10⁻³ × 0,250 = 5,0 × 10⁻⁴ mol ✓.

:::

::: methode
**Préparer une solution fille.**

1. Calculer F à partir des deux concentrations.
2. En déduire le prélèvement V₀ = V / F.
3. Pipeter, verser dans la fiole jaugée, compléter au trait.
4. Vérifier que la quantité de soluté est la même.

Cas limite : une dilution ne permet jamais d'obtenir une solution plus concentrée que la mère.
:::

::: piege
**Erreur : multiplier la concentration par F.** 0,10 × 50 = 5,0 mol·L⁻¹ serait une solution cinquante fois plus concentrée que la mère. Diluer divise : C = C₀ / F.
:::

::: verifie À toi : remonter à la mère
Une solution fille obtenue avec F = 8 a une concentration de 1,5 × 10⁻² mol·L⁻¹. Quelle était la concentration de la solution mère ?

---

C₀ = F × C = 8 × 1,5 × 10⁻² = 0,12 mol·L⁻¹ : en remontant vers la mère, on multiplie.
:::

::: retenir
Diluer conserve la quantité de soluté et divise la concentration par F.
:::

## 🔌 La conductance : G = I / U

Une même portion de solution est soumise à 1,0 V, 2,0 V puis 3,0 V. L'intensité change à chaque fois.
Qu'est-ce qui, dans ces mesures, caractérise la solution ?

::: definition
**Conductance** — La conductance G d'une portion de solution électrolytique est l'inverse de sa résistance. Pour une solution qui obéit à la loi d'Ohm :
$$ G = 1 / R = I / U $$
G en siemens (S), R en ohms, I en ampères, U en volts. 1 mS = 10⁻³ S ; 1 µS = 10⁻⁶ S.
:::

::: figure La cellule est alimentée par un GBF en tension sinusoïdale : suis le courant, il traverse l'ampèremètre A puis la solution, tandis que le voltmètre V est branché aux bornes des deux plaques
<svg viewBox="0 0 420 265"><title>Montage : GBF, voltmètre en dérivation aux bornes de la cellule, ampèremètre en série</title><rect x="175" y="165" width="130" height="50" fill="#0f6e56" opacity="0.2"/><path d="M175 130 L175 215 L305 215 L305 130" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M205 115 L205 200" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M275 115 L275 200" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M205 115 L205 100 L75 100 L75 130" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M275 115 L275 100 L385 100 L385 240 L268 240" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M232 240 L75 240 L75 190" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M160 100 L160 45 L222 45" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M258 45 L330 45 L330 100" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="160" cy="100" r="3.5" fill="#0f172a"/><circle cx="330" cy="100" r="3.5" fill="#0f172a"/><circle cx="240" cy="45" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="240" y="51" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><circle cx="250" cy="240" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="250" y="246" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="75" cy="160" r="30" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="75" y="158" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">GBF</text><text x="75" y="178" text-anchor="middle" font-size="18" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><text x="240" y="195" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">solution</text></svg>
:::

Sur le montage, A donne la valeur efficace de I et V celle de U : les deux lectures suffisent pour calculer G.

::: exemple Trois tensions, une conductance
Lectures d'illustration : I = 3,1 mA, 6,2 mA et 9,3 mA sous U = 1,0 V, 2,0 V et 3,0 V.

1. En ampères : 3,1 × 10⁻³ ; 6,2 × 10⁻³ ; 9,3 × 10⁻³ A.
2. G = I / U donne chaque fois 3,1 × 10⁻³ S.
3. I est proportionnelle à U : la tension choisie ne change pas G.
4. R = 1 / G = 1 / 3,1 × 10⁻³ ≈ 3,2 × 10² Ω.

:::

::: methode
**Obtenir G à partir des appareils.**

1. Convertir I en ampères.
2. Calculer G = I / U.
3. Avec plusieurs tensions, vérifier que ce quotient reste le même.
4. Si l'on demande la résistance, prendre R = 1 / G.

Cas limite : une intensité seule ne dit rien si l'on ignore la tension.
:::

::: piege
**Erreur : écrire G = U / I.** Avec la première lecture, U / I ≈ 3,2 × 10² : c'est la résistance, en ohms. La conductance est le quotient inverse, I / U, en siemens.
:::

::: verifie À toi : laquelle conduit le mieux ?
Dans la même cellule, la solution A laisse passer 6,0 mA sous 1,5 V et la solution B 9,0 mA sous 3,0 V. Laquelle a la plus grande conductance ?

---

G(A) = 6,0 / 1,5 = 4,0 mS et G(B) = 9,0 / 3,0 = 3,0 mS : A, malgré une intensité plus faible.
:::

::: retenir
G = I / U en siemens : c'est le quotient, et non l'intensité seule, qui décrit la portion de solution.
:::

## 🎛️ Ce qui fait varier G

Un élève refait une mesure avec les plaques moins enfoncées dans le bécher : la conductance chute, sans qu'on ait touché à la solution.
Qu'a-t-il changé ?

::: definition
**Cellule conductimétrique** — Deux plaques parallèles, distantes de ℓ, dont l'aire immergée est S. La conductance dépend de cette géométrie, de la nature de l'électrolyte, de sa concentration et de la température. On appelle constante de cellule le quotient ℓ / S.
:::

::: figure Même solution, même écartement ℓ : seule la partie noire des plaques, celle qui plonge, diffère d'une cellule à l'autre
<svg viewBox="0 0 360 245"><title>Deux cellules de même écartement : les plaques de la première plongent davantage que celles de la seconde</title><rect x="20" y="90" width="130" height="90" fill="#0f6e56" opacity="0.16"/><path d="M20 55 L20 180 L150 180 L150 55" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 90 L150 90" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><path d="M58 30 L58 170" fill="none" stroke="#94a3b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M58 90 L58 170" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M112 30 L112 170" fill="none" stroke="#94a3b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M112 90 L112 170" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M64 195 L106 195" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M71 190 L63 195 L71 200" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M99 190 L107 195 L99 200" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="85" y="213" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ℓ</text><text x="85" y="235" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cellule 1</text><rect x="210" y="90" width="130" height="90" fill="#0f6e56" opacity="0.16"/><path d="M210 55 L210 180 L340 180 L340 55" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M210 90 L340 90" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><path d="M248 30 L248 125" fill="none" stroke="#94a3b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M248 90 L248 125" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M302 30 L302 125" fill="none" stroke="#94a3b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M302 90 L302 125" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M254 195 L296 195" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M261 190 L253 195 L261 200" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M289 190 L297 195 L289 200" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="275" y="213" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ℓ</text><text x="275" y="235" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cellule 2</text></svg>
:::

Sur le dessin, la partie noire sous la surface représente S ; la partie grise, hors du liquide, ne sert pas à la mesure.

::: exemple Un relevé à température fixe
Même solution ; valeurs d'illustration.

| ℓ (cm) | 0,50 | 1,0 | 2,0 | 1,0 |
| --- | --- | --- | --- | --- |
| S (cm²) | 1,0 | 1,0 | 1,0 | 2,0 |
| G (mS) | 12,0 | 6,0 | 3,0 | 12,0 |

1. À S fixée, les trois premières colonnes montrent que G est divisée par 2 quand ℓ double.
2. À ℓ = 1,0 cm, doubler S double G (deuxième et dernière colonnes).
3. G suit donc le quotient S / ℓ : ici G = 6,0 × S / ℓ, avec G en mS, S en cm² et ℓ en cm.
4. Pour S = 1,5 cm² et ℓ = 0,75 cm : G = 6,0 × 2,0 = 12,0 mS.

:::

::: methode
**Étudier la géométrie.**

1. Faire varier ℓ seule.
2. Faire varier S seule.
3. Regrouper les deux effets dans un quotient.
4. L'appliquer à la cellule demandée.

Cas limites : avec la même géométrie, changer d'électrolyte change G ; la concentrer (domaine dilué) l'augmente ; la température aussi agit, d'où des mesures à température fixe.
:::

::: piege
**Erreur : faire grandir G avec le quotient ℓ / S.** Une constante de cellule plus grande signifie des plaques plus écartées ou moins immergées : la conductance est alors plus petite. G augmente quand ℓ / S diminue.
:::

::: verifie À toi : deux changements à la fois
Avec la solution du relevé, que vaut G pour ℓ = 2,0 cm et S = 2,0 cm² ?

---

S / ℓ = 1,0, donc G = 6,0 mS : les deux doublements se compensent.
:::

::: retenir
G dépend de la géométrie (elle croît avec S / ℓ), de l'électrolyte, de la concentration et de la température.
:::

## 📈 La droite d'étalonnage

Un conductimètre annonce 0,67 mS pour une solution de chlorure de calcium diluée. Ce nombre seul ne donne aucune concentration.
À quoi le comparer ?

::: definition
**Étalonnage** — On mesure G pour des solutions titrées d'un même électrolyte, avec la même cellule, à la même température. Pour des solutions diluées, les points de G = f(C) s'alignent avec l'origine : G = k × C, dans le domaine exploré.
:::

::: figure Cinq solutions étalons de chlorure de calcium (valeurs d'illustration) : pars de la conductance mesurée, rejoins la droite, descends vers l'axe des concentrations
<svg viewBox="0 0 370 290"><title>Droite d'étalonnage G = f(C) du chlorure de calcium : cinq points mesurés et report de la conductance 0,67 mS</title><path d="M60 175.0 L330 175.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="179.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><path d="M60 110.0 L330 110.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="114.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M60 45.0 L330 45.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="49.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5</text><path d="M112.0 240 L112.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="112.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M164.0 240 L164.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="164.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M216.0 240 L216.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="216.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M268.0 240 L268.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="268.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M320.0 240 L320.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="320.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="52" y="245" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M60 240 L340 240" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 240 L60 32" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 240 L330.4 59.0" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 152.9 L190.1 152.9 L190.1 240" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><text x="100" y="145.9" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G mesurée</text><text x="196.1" y="232" text-anchor="start" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C lue</text><circle cx="112.0" cy="204.9" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="164.0" cy="169.8" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="216.0" cy="136.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="268.0" cy="100.9" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="320.0" cy="65.8" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><text x="340" y="280" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C (mmol·L⁻¹)</text><text x="68" y="26" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G (mS)</text></svg>
:::

Sur la figure, les cinq points suivent une droite de coefficient k ≈ 0,268 mS·L·mmol⁻¹ : le trait pointillé traduit 0,67 mS en concentration.

::: exemple Une solution diluée vingt fois
Gamme : 1,0 à 5,0 mmol·L⁻¹ ; G de 0,27 à 1,34 mS.

1. La solution inconnue a été diluée 20 fois pour entrer dans la gamme.
2. G = 0,67 mS est entre 0,27 et 1,34 mS : la droite est utilisable.
3. C_d = G / k = 0,67 / 0,268 = 2,5 mmol·L⁻¹.
4. C = 20 × 2,5 = 50 mmol·L⁻¹ = 5,0 × 10⁻² mol·L⁻¹.

:::

::: methode
**Lire une concentration inconnue.**

1. Diluer si la solution est trop concentrée et noter F.
2. Vérifier que G tombe dans la gamme, avec la même cellule et la même température.
3. Calculer C_d = G / k (ou la lire sur la droite).
4. Remonter : C = F × C_d.

Cas limite : hors des points mesurés, rien ne garantit l'alignement.
:::

::: piege
**Erreur : garder la droite après avoir changé de cellule ou de température.** La conductance change alors sans que la concentration ait bougé : la lecture est fausse. Il faut retrouver les conditions de la gamme ou refaire celle-ci.
:::

::: verifie À toi : dans l'autre sens
Avec cette gamme, quelle conductance attend-on pour une solution de chlorure de calcium à 3,5 mmol·L⁻¹, mesurée dans les mêmes conditions ?

---

G = k × C = 0,268 × 3,5 ≈ 0,94 mS ; 3,5 mmol·L⁻¹ est bien dans le domaine exploré.
:::

::: retenir
Même électrolyte, même cellule, même température, domaine exploré : G = k × C convertit une conductance en concentration.
:::

> 🏆 Balance, éprouvette, règle, pipette ou conductimètre : chaque mesure a sa relation vers n. La suite s'intéresse aux gaz quand la pression et la température changent.
