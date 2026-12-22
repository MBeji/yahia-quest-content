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
Une coupelle vide pèse 12,50 g. On veut y déposer 0,0200 mol de carbonate de calcium CaCO₃ (M = 100 g·mol⁻¹). Quelle masse doit afficher la balance ?

---

La masse à déposer est m = n × M = 0,0200 × 100 = 2,00 g. La balance doit afficher 12,50 + 2,00 = 14,50 g.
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
| 25 °C, 1,013 × 10⁵ Pa | 24 L·mol⁻¹ (valeur approchée) |
| conditions normales (CNTP) : 0 °C, 1,013 × 10⁵ Pa | 22,4 L·mol⁻¹ |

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

::: verifie À toi : le plus lourd est-il le plus volumineux ?
À 25 °C sous 1,013 × 10⁵ Pa, on compare 0,70 g de diazote N₂ et 0,10 g de dihydrogène H₂. Lequel occupe le plus grand volume ? (N = 14 ; H = 1 g·mol⁻¹)

---

n(N₂) = 0,70 / 28 = 0,025 mol, soit 0,025 × 24 = 0,60 L ; n(H₂) = 0,10 / 2 = 0,050 mol, soit 1,2 L. Le dihydrogène, sept fois moins lourd, occupe deux fois plus de place : c'est n qui fixe le volume.
:::

::: retenir
Pour un gaz seulement, n = V / V_M, avec la valeur de V_M des conditions de mesure.
:::

## 🧊 La masse volumique : n = ρ × V / M

Un glaçon cubique de 3,0 cm d'arête attend dans un verre vide. Aucune balance à portée, mais une règle.
Combien de moles d'eau renferme-t-il, et quel volume occupera l'eau une fois le glaçon fondu ?

::: definition
**Masse volumique et densité** — ρ = m / V. La densité par rapport à l'eau, d = ρ / ρ_eau, n'a pas d'unité. Pour un solide ou un liquide :
$$ n = ρ × V / M = ρ_eau × d × V / M $$
:::

| Température de l'eau | 4 °C | 15 °C | 25 °C |
| --- | --- | --- | --- |
| ρ_eau (g·cm⁻³) | 1,00000 | 0,99913 | 0,99707 |

L'eau a sa masse volumique maximale à 4 °C ; pour un calcul courant, on garde ρ_eau = 1,0 g·cm⁻³, soit 1 000 g·L⁻¹.

::: exemple Le glaçon qui fond
Données : ρ(glace) = 0,92 g·cm⁻³ ; M(H₂O) = 18 g·mol⁻¹ ; ρ_eau = 1,0 g·cm⁻³.

1. V = 3,0³ = 27 cm³, dans l'unité de volume de ρ.
2. m = ρ × V = 0,92 × 27 ≈ 24,8 g.
3. n = m / M = 24,8 / 18 ≈ 1,38 mol.
4. En fondant, le glaçon garde sa masse, donc n. L'eau liquide occupe V = m / ρ_eau = 24,8 / 1,0 = 24,8 cm³, un peu moins que les 27 cm³ de glace.

:::

::: methode
**Du volume d'un solide ou d'un liquide à n.**

1. Obtenir V dans l'unité qui accompagne ρ.
2. Calculer m = ρ × V, avec ρ = ρ_eau × d si l'on connaît la densité.
3. Diviser par M.
4. Si le corps change d'état, garder la même masse et calculer son nouveau volume, V = m / ρ.

Cas limite : la masse volumique dépend un peu de la température ; en général elle diminue quand on chauffe.
:::

::: piege
**Erreur : écrire d à la place de ρ sans regarder l'unité de volume.** On le fait parce qu'en g·cm⁻³ les deux nombres se ressemblent : pour la glace, d = 0,92 et ρ = 0,92 g·cm⁻³. En litres, l'égalité tombe. Le glaçon occupe 0,027 L, et 0,92 × 0,027 lui donnerait 0,025 g au lieu de 24,8 g. Il faut ρ = 1 000 × 0,92 = 920 g·L⁻¹.
:::

::: verifie À toi : une arête deux fois plus grande
Un second glaçon cubique a une arête de 6,0 cm. Par combien la quantité d'eau est-elle multipliée, et que vaut-elle ?

---

Le volume est multiplié par 2³ = 8, donc la masse et n aussi : n = 8 × 1,38 ≈ 11 mol.
:::

::: retenir
Solide ou liquide : n = ρ × V / M ; la densité devient une masse volumique après multiplication par ρ_eau.
:::

## 🧂 En solution : n = C × V

Deux flacons de 500 mL portent la même étiquette, 11,1 g·L⁻¹ : l'un contient du chlorure de calcium CaCl₂, l'autre du chlorure de potassium KCl.
Lequel renferme le plus d'ions chlorure ?

::: definition
**Concentrations** — La concentration molaire d'un soluté est C = n / V (mol·L⁻¹), V étant le volume de la solution ; donc n = C × V. La concentration massique est C_m = m / V = C × M (g·L⁻¹).
:::

::: exemple Deux flacons, une même étiquette
Données : M(CaCl₂) = 111 g·mol⁻¹ ; M(KCl) = 74,5 g·mol⁻¹.

1. C = C_m / M : 11,1 / 111 = 0,100 mol·L⁻¹ pour CaCl₂ et 11,1 / 74,5 ≈ 0,149 mol·L⁻¹ pour KCl.
2. n = C × V : 0,100 × 0,500 = 5,00 × 10⁻² mol de CaCl₂ et 0,149 × 0,500 = 7,45 × 10⁻² mol de KCl.
3. Dissolutions : CaCl₂ → Ca²⁺ + 2 Cl⁻ et KCl → K⁺ + Cl⁻.
4. n(Cl⁻) = 2 × 5,00 × 10⁻² = 0,100 mol dans le premier flacon, 7,45 × 10⁻² mol dans le second : le chlorure de calcium l'emporte.

:::

::: methode
**De l'étiquette ou de la pesée à l'ion demandé.**

1. Trouver C : C = C_m / M d'après une étiquette, ou C = n / V après une pesée (V en litres).
2. Calculer la quantité de soluté n = C × V.
3. Écrire l'équation de dissolution.
4. Multiplier n par le coefficient de l'ion.

Cas limite : V est le volume de la solution obtenue, pas celui de l'eau versée.
:::

::: piege
**Erreur : comparer les solutés quand la question porte sur un ion.** Le flacon de KCl contient plus de soluté (7,45 × 10⁻² mol contre 5,00 × 10⁻² mol), et l'on s'arrête là. Mais chaque entité CaCl₂ libère deux ions Cl⁻ : dans ce flacon, [Cl⁻] = 2 C = 0,200 mol·L⁻¹, tandis que [Ca²⁺] = C.
:::

::: verifie À toi : après évaporation
Un prélèvement de 50 mL d'une solution de carbonate de potassium (K₂CO₃ → 2 K⁺ + CO₃²⁻ ; M = 138 g·mol⁻¹) contient 2,0 × 10⁻² mol d'ions K⁺. On en évapore toute l'eau. Quelle masse de K₂CO₃ reste-t-il ?

---

Il faut deux ions K⁺ par K₂CO₃ : n = 2,0 × 10⁻² / 2 = 1,0 × 10⁻² mol, soit m = 1,0 × 10⁻² × 138 = 1,38 g, environ 1,4 g. Le volume de 50 mL ne sert pas ici.
:::

::: retenir
n = C × V pour le soluté ; chaque ion suit son coefficient.
:::

## 🥤 Diluer pour préparer des solutions

Il faut 250 mL d'une solution à 1,0 × 10⁻³ mol·L⁻¹. L'armoire contient une solution à 0,50 mol·L⁻¹, des fioles jaugées, et deux pipettes de 5,0 mL et de 10,0 mL.
Comment s'y prendre ?

::: definition
**Dilution** — Ajouter de l'eau à un prélèvement V₀ d'une solution mère (C₀) donne une solution fille (C, volume V) qui contient la même quantité de soluté :
$$ C₀ × V₀ = C × V $$
Le facteur de dilution est F = C₀ / C = V / V₀.
:::

::: exemple Une dilution en deux temps
1. F = C₀ / C = 0,50 / 1,0 × 10⁻³ = 500.
2. En une seule fois, il faudrait V₀ = V / F = 250 / 500 = 0,50 mL : aucune des deux pipettes ne convient.
3. On partage le facteur : 500 = 10 × 50. D'abord 10,0 mL complétés à 100 mL : C₁ = 0,50 / 10 = 5,0 × 10⁻² mol·L⁻¹.
4. Ensuite 5,0 mL de cette solution complétés à 250 mL : C = 5,0 × 10⁻² / 50 = 1,0 × 10⁻³ mol·L⁻¹.
5. Contrôle de la seconde dilution : 5,0 × 10⁻² × 5,0 × 10⁻³ = 2,5 × 10⁻⁴ mol et 1,0 × 10⁻³ × 0,250 = 2,5 × 10⁻⁴ mol ✓.

:::

::: methode
**Préparer une solution fille.**

1. Calculer F à partir des deux concentrations.
2. En déduire le prélèvement V₀ = V / F.
3. Si V₀ est trop petit pour une pipette, diluer en deux fois : F = F₁ × F₂.
4. Pour chaque dilution : pipeter, verser dans la fiole jaugée, compléter au trait.
5. Vérifier que la quantité de soluté est la même.

Cas limite : une dilution ne permet jamais d'obtenir une solution plus concentrée que la mère.
:::

::: piege
**Erreur : multiplier la concentration par F.** 0,50 × 500 = 250 mol·L⁻¹ serait une solution cinq cents fois plus concentrée que la mère. Diluer divise : C = C₀ / F.
:::

::: verifie À toi : cinq fois, puis quatre fois
Une solution mère est diluée 5 fois ; la solution obtenue est diluée à son tour 4 fois. Un élève annonce un facteur total de 9. Quel est le bon facteur, et combien de solution mère a-t-il fallu pour 100 mL de la dernière solution ?

---

La concentration est divisée par 5, puis encore par 4 : F = 5 × 4 = 20, et non 5 + 4. Pour 100 mL, V₀ = 100 / 20 = 5,0 mL de solution mère.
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

::: figure La cellule est alimentée en tension sinusoïdale par un générateur basse fréquence (GBF) : suis le courant, il traverse l'ampèremètre A puis la solution, tandis que le voltmètre V est branché aux bornes des deux plaques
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

::: verifie À toi : changer de tension
Sous 2,0 V, une portion de solution est traversée par 4,4 mA. Sans toucher à la cellule ni à la solution, on passe à 5,0 V. Quelle intensité doit afficher l'ampèremètre ?

---

G = 4,4 / 2,0 = 2,2 mS ne change pas avec la tension, donc I = G × U = 2,2 × 5,0 = 11 mA.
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

::: exemple Enfoncer les plaques, centimètre par centimètre
Même solution, même écartement ℓ, même température ; valeurs d'illustration.

| Profondeur immergée (cm) | 1,0 | 2,0 | 3,0 | 4,0 |
| --- | --- | --- | --- | --- |
| G (mS) | 1,5 | 3,0 | 4,5 | 6,0 |

1. Une seule grandeur change : l'aire immergée S, qui double quand la profondeur double.
2. De 1,0 à 2,0 cm, puis de 2,0 à 4,0 cm, G double aussi : elle augmente avec S.
3. Quand S grandit à ℓ fixe, le quotient ℓ / S diminue : G varie en sens inverse de la constante de cellule.
4. L'élève de départ avait relevé ses plaques : S a diminué, donc G a chuté, avec la même solution.

:::

::: methode
**Prévoir l'effet d'un changement de cellule.**

1. Repérer la grandeur qui change : ℓ ou S.
2. Donner le sens : écarter les plaques diminue G, les enfoncer davantage l'augmente.
3. Résumer par le quotient ℓ / S : s'il augmente, G diminue.
4. Vérifier que l'électrolyte, la concentration et la température n'ont pas changé.

Cas limites : avec la même géométrie, changer d'électrolyte change G ; le concentrer (domaine dilué) l'augmente ; la température agit aussi, d'où des mesures à température fixe.
:::

::: piege
**Erreur : faire grandir G avec le quotient ℓ / S.** Une constante de cellule plus grande signifie des plaques plus écartées ou moins immergées : la conductance est alors plus petite. G augmente quand ℓ / S diminue.
:::

::: verifie À toi : deux gestes contraires
Entre deux mesures sur la même solution, un élève a rapproché les plaques, mais les a moins enfoncées. Peut-on prévoir si la conductance augmente ?

---

Non, pas sans mesurer ℓ et S. Rapprocher les plaques augmente G, les relever la diminue. Il faut comparer ℓ / S avant et après : si ce quotient a diminué, G a augmenté.
:::

::: retenir
G dépend de la géométrie (elle croît avec S / ℓ), de l'électrolyte, de la concentration et de la température.
:::

## 📈 La droite d'étalonnage

Un litre de chlorure de calcium à 2,0 mmol·L⁻¹ est resté ouvert sur la paillasse. Le conductimètre annonce maintenant 0,67 mS. Ce nombre seul ne donne aucune concentration.
À quoi le comparer ?

::: definition
**Étalonnage** — On mesure G pour des solutions titrées d'un même électrolyte, avec la même cellule, à la même température. Pour des solutions diluées, les points de G = f(C) s'alignent avec l'origine : G = k × C, dans le domaine exploré.
:::

::: figure Cinq solutions étalons de chlorure de calcium (valeurs d'illustration) : pars de la conductance mesurée, rejoins la droite, descends vers l'axe des concentrations
<svg viewBox="0 0 370 290"><title>Droite d'étalonnage G = f(C) du chlorure de calcium : cinq points mesurés et report de la conductance 0,67 mS</title><path d="M60 175.0 L330 175.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="179.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><path d="M60 110.0 L330 110.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="114.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M60 45.0 L330 45.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="49.0" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5</text><path d="M112.0 240 L112.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="112.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M164.0 240 L164.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="164.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M216.0 240 L216.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="216.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M268.0 240 L268.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="268.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M320.0 240 L320.0 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="320.0" y="258" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="52" y="245" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M60 240 L340 240" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 240 L60 32" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 240 L330.4 59.0" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 152.9 L190.1 152.9 L190.1 240" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><text x="100" y="145.9" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G mesurée</text><text x="196.1" y="232" text-anchor="start" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C lue</text><circle cx="112.0" cy="204.9" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="164.0" cy="169.8" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="216.0" cy="136.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="268.0" cy="100.9" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="320.0" cy="65.8" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><text x="340" y="280" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C (mmol·L⁻¹)</text><text x="68" y="26" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G (mS)</text></svg>
:::

Sur la figure, les cinq points suivent une droite de coefficient k ≈ 0,268 mS·L·mmol⁻¹ : le trait pointillé traduit 0,67 mS en concentration.

::: exemple La solution oubliée
Gamme : 1,0 à 5,0 mmol·L⁻¹ ; G de 0,27 à 1,34 mS. Mesure faite avec la cellule et à la température de la gamme.

1. La solution est assez diluée : on la mesure telle quelle, sans dilution.
2. G = 0,67 mS est entre 0,27 et 1,34 mS : la droite est utilisable.
3. C = G / k = 0,67 / 0,268 = 2,5 mmol·L⁻¹ : la solution s'est concentrée.
4. Sans dilution, C est celle du flacon. Seule l'eau est partie, la quantité de soluté est la même : 2,0 × 1,00 = 2,5 × V, donc V = 0,80 L ; il s'est évaporé 1,00 − 0,80 = 0,20 L d'eau.

:::

::: methode
**Lire une concentration inconnue.**

1. Diluer si la solution est trop concentrée et noter F.
2. Vérifier que G tombe dans la gamme, avec la même cellule et la même température.
3. Calculer la concentration de la solution mesurée, C_d = G / k (ou la lire sur la droite).
4. Si l'on a dilué, remonter à la solution de départ : C = F × C_d.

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
