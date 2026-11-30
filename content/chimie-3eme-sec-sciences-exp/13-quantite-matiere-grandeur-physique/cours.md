# ⚗️ Quantité de matière et grandeur physique — peser, mesurer, conduire

> 💡 «On ne compte pas les moles une à une : on les lit sur une balance, sur une éprouvette ou sur un conductimètre.»

Un flacon de sérum physiologique annonce 9 g de chlorure de sodium par litre de solution. Combien cela fait-il de moles, et comment le vérifier sans dosage volumétrique ? Huit notions te donnent les outils : quatre relations qui font passer d'une masse, d'un volume ou d'une concentration à la quantité de matière n, la dilution, puis la conductance d'une solution, ce qui la fait varier et la courbe d'étalonnage qui la transforme en concentration. On suppose acquis : la mole, les masses molaires atomiques du tableau périodique et la loi d'Ohm U = R·I.

## ⚖️ Peser pour compter : n = m / M

Un comprimé de vitamine C annonce 500 mg d'acide ascorbique, de formule C₆H₈O₆. Personne ne peut compter les molécules qu'il contient, mais une balance donne sa masse en un instant.
Comment passer de cette masse à une quantité de matière en moles ?

::: definition
**Masse molaire** — La masse molaire M d'une espèce chimique est la masse d'une mole de cette espèce ; elle s'exprime en g·mol⁻¹. On l'obtient en additionnant les masses molaires atomiques de tous les atomes de la formule.
Pour un échantillon de masse m (en g), la quantité de matière n (en mol) est :
$$ n = m / M $$
:::

| Atome | Nombre dans C₆H₈O₆ | Masse molaire atomique | Contribution |
| ----- | ------------------ | ---------------------- | ------------ |
| C     | 6                  | 12 g·mol⁻¹             | 72 g·mol⁻¹   |
| H     | 8                  | 1 g·mol⁻¹              | 8 g·mol⁻¹    |
| O     | 6                  | 16 g·mol⁻¹             | 96 g·mol⁻¹   |

Dans le tableau, chaque indice de la formule multiplie la masse molaire de son atome ; la somme des trois contributions, 72 + 8 + 96, est la masse molaire M de la vitamine C.

::: exemple De la masse du comprimé à sa quantité de matière
Données : m = 500 mg ; M(H) = 1 ; M(C) = 12 ; M(O) = 16 g·mol⁻¹.

1. M(C₆H₈O₆) = 6 × 12 + 8 × 1 + 6 × 16 = 176 g·mol⁻¹, car chaque indice dit combien d'atomes de l'élément contient la molécule.
2. m = 500 mg = 0,500 g, car la relation demande des grammes.
3. n = m / M = 0,500 / 176 ≈ 2,84·10⁻³ mol, car n est la masse divisée par la masse d'une mole.
4. Ordre de grandeur : 0,5 g est environ 1/350 de 176 g, donc environ 1/350 de mole, soit 2,9·10⁻³ mol ✓.

:::

::: piege
**Erreur : lire la masse molaire comme la masse d'une molécule.** On le fait parce que M s'écrit en grammes et que le tableau périodique parle d'atomes. M(H₂O) = 18 g·mol⁻¹ est la masse d'une mole d'eau, soit 6,02·10²³ molécules ; une seule molécule pèse environ 3,0·10⁻²³ g. Avec 18 g par molécule, 100 g d'eau ne contiendraient que 5,6 molécules : on trouve en réalité 100 / 18 ≈ 5,6 mol.
:::

::: methode
**Déterminer n par pesée.**

1. Écrire la formule du constituant et calculer M avec les masses molaires atomiques.
2. Convertir la masse en grammes (mg ÷ 1 000, kg × 1 000).
3. Calculer n = m / M.

Cas limites : dans un mélange, on applique la relation à chaque constituant avec sa propre masse et sa propre masse molaire. La pesée convient bien aux solides et aux liquides ; elle est plus délicate pour un gaz, dont on mesure plutôt le volume (notion suivante).
:::

::: verifie À toi : un comprimé d'aspirine
Un comprimé contient 500 mg d'acide acétylsalicylique C₉H₈O₄. Quelle quantité de matière contient-il ? (H = 1 ; C = 12 ; O = 16 g·mol⁻¹)

---

M = 9 × 12 + 8 × 1 + 4 × 16 = 180 g·mol⁻¹. Avec m = 0,500 g, n = 0,500 / 180 ≈ 2,78·10⁻³ mol : on convertit les milligrammes en grammes avant de diviser par la masse d'une mole.
:::

::: retenir
La pesée donne la quantité de matière : n = m / M, avec m en g, M en g·mol⁻¹ (masse d'une mole, pas d'une molécule) et n en mol.
:::

## 🎈 Mesurer le volume d'un gaz : n = V / V_M

Un chimiste recueille 1 L de dioxygène à 25 °C sous 1,013·10⁵ Pa. Un gaz est si léger que le peser est délicat, alors qu'un volume se mesure facilement.
Quelle quantité de matière ce litre de gaz contient-il ?

::: definition
**Volume molaire** — Le volume molaire V_M d'une espèce chimique est le volume occupé par une mole de cette espèce ; il s'exprime en L·mol⁻¹. Pour un gaz, V_M dépend de la température et de la pression, pas de la nature du gaz.
Pour un échantillon gazeux de volume V (en L), mesuré dans les mêmes conditions que V_M :
$$ n = V / V_M $$
:::

| Conditions de température et de pression | V_M d'un gaz |
| ---------------------------------------- | ------------ |
| 25 °C, sous 1,013·10⁵ Pa                 | 24 L·mol⁻¹   |
| conditions normales (0 °C, 1,013·10⁵ Pa) | 22,4 L·mol⁻¹ |

Le tableau relie chaque jeu de conditions à sa valeur de V_M : on prend celle qui correspond aux conditions de mesure de V, jamais l'autre.

::: exemple Le litre de dioxygène
Données : V(O₂) = 1 L à 25 °C sous 1,013·10⁵ Pa ; V_M = 24 L·mol⁻¹ dans ces conditions.

1. Le volume et V_M sont mesurés dans les mêmes conditions, donc on peut les diviser ; V = 1 L est déjà en litres.
2. n = V / V_M = 1 / 24 ≈ 4,17·10⁻² mol, car une mole occupe 24 L.
3. Ordre de grandeur : 1 L est la vingt-quatrième partie de 24 L, donc environ 0,04 mol ✓.

:::

::: piege
**Erreur : appliquer le volume molaire d'un gaz à un liquide.** On le fait parce que la relation n = V / V_M est « la formule du volume ». Pour 18 mL d'eau liquide, 18 / 24 000 ≈ 7,5·10⁻⁴ mol est faux : 18 mL d'eau pèsent environ 18 g, soit 18 / 18 = 1,0 mol. Une mole d'eau liquide occupe 18 mL, plus de mille fois moins que les 24 L d'une mole de gaz : V_M = 24 L·mol⁻¹ ne vaut que pour un gaz.
:::

::: propriete
**Quantité de matière d'un gaz.** Dans des conditions données de température et de pression usuelles, une mole de n'importe quel gaz occupe le même volume V_M ; deux flacons de même volume, contenant deux gaz différents dans les mêmes conditions, renferment donc la même quantité de matière.
Cas limites : le volume se convertit en litres avant de diviser (448 cm³ = 0,448 L ; avec V_M = 22,4 L·mol⁻¹ aux conditions normales, n = 2,00·10⁻² mol). Et un gaz qui s'échappe d'un récipient ouvert emporte sa masse : la perte de masse est la masse du gaz dégagé, d'où n = m / M puis V = n · V_M (valeurs d'illustration : 1,10 g de CO₂, M = 44 g·mol⁻¹, donne n = 2,5·10⁻² mol et V = 0,60 L à 25 °C).
:::

::: verifie À toi : le dioxyde de carbone d'une boisson
On recueille 600 mL de dioxyde de carbone à 25 °C sous 1,013·10⁵ Pa (V_M = 24 L·mol⁻¹). Quelle quantité de matière de gaz cela représente-t-il ?

---

Le volume est en mL : 600 mL = 0,600 L. Les conditions sont celles de V_M = 24 L·mol⁻¹, donc n = 0,600 / 24 = 2,5·10⁻² mol.
:::

::: retenir
Pour un gaz, n = V / V_M, avec V et V_M mesurés dans les mêmes conditions, V en L et V_M en L·mol⁻¹ ; ce volume molaire ne vaut que pour les gaz.
:::

## 💧 Passer par la masse volumique : n = ρ · V / M

Un flacon d'un litre d'acétone CH₃COCH₃ porte la mention « densité 0,79 ». Pour un liquide ou un solide, c'est le volume que l'on lit le plus souvent, et la balance n'est pas toujours à portée.
Combien de moles d'acétone contient ce litre ?

::: definition
**Masse volumique et densité** — La masse volumique ρ d'une espèce est le quotient de la masse m d'un échantillon par le volume V qu'il occupe : ρ = m / V. La densité d par rapport à l'eau est le quotient ρ / ρ_eau : un nombre sans unité.
Pour un liquide ou un solide, on remonte de V à m, puis à n :
$$ n = ρ · V / M = ρ_eau · d · V / M $$
:::

| ρ_eau (calcul sans grande précision) | Unité            |
| ------------------------------------ | ---------------- |
| 1                                    | g·cm⁻³ ou g·mL⁻¹ |
| 1 000                                | g·L⁻¹            |

Les deux lignes disent la même chose en deux unités ; avec un volume en litres, on utilise la seconde ligne, ρ_eau = 1 000 g·L⁻¹, et la densité 0,79 devient une masse volumique de 790 g·L⁻¹.

::: exemple Le litre d'acétone
Données : d = 0,79 ; V = 1 L ; M(C) = 12 ; M(H) = 1 ; M(O) = 16 g·mol⁻¹.

1. M(CH₃COCH₃) = 3 × 12 + 6 × 1 + 16 = 58 g·mol⁻¹, car la molécule contient 3 C, 6 H et 1 O.
2. ρ = ρ_eau · d = 1 000 × 0,79 = 790 g·L⁻¹, car la densité compare la masse volumique à celle de l'eau.
3. m = ρ · V = 790 × 1 = 790 g, car la masse volumique est une masse par litre.
4. n = m / M = 790 / 58 ≈ 13,6 mol, car on revient à la relation de la pesée.
5. Vérification : 13,6 × 58 ≈ 790 g ✓.

:::

::: piege
**Erreur : oublier ρ_eau et prendre la densité pour une masse volumique.** Soit 1 L d'une solution contenant 95 % d'éthanol C₂H₆O en volume, soit V = 0,95 L = 950 mL d'éthanol, avec d = 0,79 et M = 46 g·mol⁻¹. Écrire n = 0,79 × 0,95 / 46 ≈ 0,016 mol revient à traiter 0,79 comme 0,79 g·L⁻¹ : l'éthanol serait quasiment sans masse. Le calcul juste est n = 1 000 × 0,79 × 0,95 / 46 ≈ 16,3 mol, car 950 mL d'éthanol pèsent environ 750 g.
:::

::: propriete
**Quantité de matière d'un liquide ou d'un solide.** n = ρ · V / M avec ρ en g·L⁻¹ et V en L (ou ρ en g·cm⁻³ et V en cm³), et ρ = ρ_eau · d. Pour retrouver un volume : V = n · M / ρ.
Cas limites : la masse volumique varie peu avec la température ; en général elle diminue quand la température augmente (dilatation), mais l'eau liquide fait exception entre 0 °C et 4 °C, où sa masse volumique augmente légèrement jusqu'à 1,000 g·cm⁻³ ; à 25 °C, ρ_eau = 0,997 g·cm⁻³, et prendre 1 g·cm⁻³ ne change le résultat que d'environ 0,3 %. Pour un solide, même relation : 100 cm³ de plomb (ρ = 11,4 g·cm⁻³ ; M = 207,2 g·mol⁻¹) donnent n = 11,4 × 100 / 207,2 ≈ 5,50 mol.
:::

::: verifie À toi : l'éthanol d'un volume donné
Quelle quantité de matière d'éthanol (d = 0,79 ; M = 46 g·mol⁻¹) contiennent 250 mL d'éthanol pur ?

---

ρ = 1 000 × 0,79 = 790 g·L⁻¹ et V = 0,250 L, donc m = 790 × 0,250 = 197,5 g. Alors n = 197,5 / 46 ≈ 4,29 mol : on passe par la masse volumique, puis par la masse molaire.
:::

::: retenir
Pour un liquide ou un solide, n = ρ · V / M = ρ_eau · d · V / M : la densité d est sans unité, et ρ_eau vaut 1 000 g·L⁻¹ ou 1 g·cm⁻³.
:::

## 🧪 Compter dans une solution : n = C · V

On dissout 25 g de glucose C₆H₁₂O₆ dans de l'eau pour obtenir 500 mL de solution. Pour un organisme comme pour une réaction, ce qui compte est la quantité de glucose par litre de solution, pas la masse du sachet.
Comment dire, en moles, quelle quantité de glucose chaque litre de solution contient ?

::: definition
**Concentration molaire** — La concentration molaire C d'un soluté A est le quotient de la quantité de matière n de A dissoute par le volume V de la solution (en litres) : C = n / V, en mol·L⁻¹.
La **concentration massique** C_m = m / V s'exprime, elle, en g·L⁻¹, et se relie à C par la masse molaire.
$$ n = C · V $$
$$ C_m = C · M $$
:::

::: exemple La solution de glucose
Données : m = 25 g ; V = 500 mL ; M(C) = 12 ; M(H) = 1 ; M(O) = 16 g·mol⁻¹.

1. M(C₆H₁₂O₆) = 6 × 12 + 12 × 1 + 6 × 16 = 180 g·mol⁻¹, car la molécule contient 6 C, 12 H et 6 O.
2. n = m / M = 25 / 180 ≈ 0,139 mol, car on repasse par la pesée.
3. V = 500 mL = 0,500 L, car la concentration se calcule avec un volume en litres.
4. C = n / V = 0,139 / 0,500 ≈ 0,278 mol·L⁻¹, car C est la quantité de soluté par litre de solution.
5. Vérification : C_m = m / V = 25 / 0,500 = 50 g·L⁻¹ et C · M = 0,278 × 180 ≈ 50 g·L⁻¹ ✓.

:::

::: piege
**Erreur : confondre concentration massique et concentration molaire.** On le fait parce que les deux s'écrivent « par litre ». Dans l'exemple, 50 est une concentration massique : C_m = 50 g·L⁻¹. Écrire C = 50 mol·L⁻¹ voudrait dire 50 × 180 = 9 000 g de glucose par litre, ce qui est impossible. La concentration molaire est 0,278 mol·L⁻¹, soit C_m divisée par M.
:::

::: propriete
**Quantité de soluté dans un volume de solution.** n = C · V, avec C en mol·L⁻¹, V en L et n en mol ; la masse dissoute est ensuite m = n · M. Le volume V est celui de la **solution** obtenue, pas celui du solvant seul.
Cas limites : un volume en mL se convertit d'abord (100 mL = 0,100 L). Pour une solution d'éthanol à 0,20 mol·L⁻¹, 100 mL contiennent n = 0,20 × 0,100 = 0,020 mol, soit m = 0,020 × 46 = 0,92 g.
:::

::: verifie À toi : une solution de chlorure de potassium
Quelle quantité de matière et quelle masse de chlorure de potassium KCl (M = 74,6 g·mol⁻¹) contiennent 250 mL de solution à 0,40 mol·L⁻¹ ?

---

V = 250 mL = 0,250 L, donc n = C · V = 0,40 × 0,250 = 0,10 mol. La masse vient de la masse molaire : m = n · M = 0,10 × 74,6 = 7,46 g.
:::

::: retenir
La concentration molaire C = n / V se donne en mol·L⁻¹ avec V en litres de solution ; n = C · V, et C_m = C · M passe de mol·L⁻¹ à g·L⁻¹.
:::

## 🥤 Diluer : le soluté se conserve, la concentration baisse

Le chapitre 12 a déjà posé le facteur de dilution et la conservation de la quantité de soluté : on les rappelle ici pour fabriquer une gamme étalon, ce qui demande de choisir les volumes à prélever et de maîtriser le geste (pipette jaugée, fiole jaugée, trait de jauge).
Un technicien doit préparer 50,0 mL d'une solution cinq fois moins concentrée qu'une solution mère S₀ à 0,100 mol·L⁻¹. Il ne peut pas ajouter n'importe quelle quantité d'eau.
Quel volume de S₀ doit-il prélever, et quelle concentration obtient-il ?

::: definition
**Dilution (rappel du chapitre 12)** — Diluer une solution mère S₀ de concentration C₀, c'est lui ajouter du solvant pour obtenir une solution fille S de concentration C et de volume V, en prélevant un volume V₀ de S₀. Le facteur de dilution est F = V / V₀ = C₀ / C : diluer F fois divise la concentration par F.
La quantité de soluté prélevée se retrouve entière dans la solution fille :
$$ C₀ · V₀ = C · V $$
:::

::: figure Dilution : le volume V₀ prélevé de S₀ est versé dans une fiole jaugée de volume V, complétée à l'eau distillée jusqu'au trait de jauge ; la solution S obtenue a la concentration C
<svg viewBox="0 0 450 225"><title>Dilution : prélèvement de solution mère, fiole jaugée complétée à l'eau distillée jusqu'au trait de jauge</title><rect x="30" y="135" width="80" height="60" fill="#0f6e56" opacity="0.25"/><path d="M30 105 L30 195 L110 195 L110 105" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="70" y="170" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S₀</text><text x="70" y="98" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C₀</text><path d="M122 150 L190 150" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M182 143 L192 150 L182 157" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><text x="157" y="138" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V₀</text><path d="M255 62 L255 105 C205 118 200 190 220 205 L310 205 C330 190 325 118 275 105 L275 62 Z" fill="#0f6e56" opacity="0.25"/><path d="M255 45 L255 105 C205 118 200 190 220 205 L310 205 C330 190 325 118 275 105 L275 45" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M247 62 L283 62" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><text x="330" y="66" text-anchor="start" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">trait de jauge</text><text x="265" y="175" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><text x="265" y="195" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="238" y="150" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><path d="M320 22 L282 40" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M286 30 L280 41 L292 41" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="330" y="20" text-anchor="start" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau distillée</text></svg>
:::

Sur la figure, le prélèvement V₀ porte la quantité de soluté C₀ · V₀, et la fiole de volume V la répartit : c'est ce qui donne C = C₀ · V₀ / V.

::: exemple Cinq fois moins concentrée
Données : C₀ = 0,100 mol·L⁻¹ ; V₀ = 10,0 mL prélevés ; fiole jaugée de V = 50,0 mL.

1. n = C₀ · V₀ = 0,100 × 0,0100 = 1,00·10⁻³ mol, car le prélèvement emporte cette quantité de soluté et l'eau ajoutée n'en apporte pas.
2. C = n / V = 1,00·10⁻³ / 0,0500 = 2,00·10⁻² mol·L⁻¹, car V est le volume de la solution fille.
3. F = V / V₀ = 50,0 / 10,0 = 5, et C₀ / F = 0,100 / 5 = 2,00·10⁻² mol·L⁻¹ ✓, car la concentration est divisée par le facteur.

:::

::: piege
**Erreur : prendre le volume d'eau ajouté pour le volume final.** Dans l'exemple, on ajoute environ 40 mL d'eau aux 10,0 mL prélevés. Calculer F = 40 / 10 = 4, donc C = 0,100 / 4 = 2,5·10⁻² mol·L⁻¹, est faux, parce que la solution fille occupe 50,0 mL entiers : F = 50,0 / 10,0 = 5 et C = 2,00·10⁻² mol·L⁻¹.
:::

::: propriete
**Préparer une gamme par dilution.** Pour chaque solution fille de volume V = 50,0 mL, on prélève un volume V_i de la solution mère et on complète au trait : C_i = C₀ · V_i / V. Avec C₀ = 1,0·10⁻² mol·L⁻¹ :

| V_i prélevé           | 37,5 mL          | 25,0 mL          | 12,5 mL          | 5,0 mL           |
| --------------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| Eau ajoutée (environ) | 12,5 mL          | 25,0 mL          | 37,5 mL          | 45,0 mL          |
| C_i                   | 7,5·10⁻³ mol·L⁻¹ | 5,0·10⁻³ mol·L⁻¹ | 2,5·10⁻³ mol·L⁻¹ | 1,0·10⁻³ mol·L⁻¹ |

Mode opératoire : prélever V₀ de solution mère avec une pipette jaugée, le verser dans la fiole jaugée de volume V, compléter à l'eau distillée jusqu'au trait de jauge, puis boucher et agiter pour que la concentration soit la même partout.
Cas limite : une dilution ne peut que diminuer la concentration, jamais l'augmenter ; F est toujours supérieur à 1.
:::

::: verifie À toi : de 5,0 mL à 100,0 mL
On prélève 5,0 mL d'une solution à 0,200 mol·L⁻¹ et on complète à 100,0 mL dans une fiole jaugée. Quel est le facteur de dilution, et quelle est la concentration obtenue ?

---

F = V / V₀ = 100,0 / 5,0 = 20 : on divise par le volume prélevé, pas par l'eau ajoutée. La concentration est divisée par 20 : C = 0,200 / 20 = 1,0·10⁻² mol·L⁻¹.
:::

::: retenir
Diluer F fois (F = V / V₀) conserve la quantité de soluté et divise la concentration par F : C = C₀ / F.
:::

## 🔌 La conductance d'une solution : G = I / U

L'eau salée fait passer le courant, l'eau distillée presque pas. On voudrait un nombre qui dise avec quelle facilité une portion de solution laisse passer le courant, en n'utilisant qu'un voltmètre et un ampèremètre.
Comment obtenir ce nombre à partir de U et de I ?

::: definition
**Conductance** — La conductance G d'une portion de solution électrolytique est l'inverse de sa résistance R : G = 1 / R. Elle s'exprime en siemens (S), la résistance en ohms (Ω).
On étudie des solutions qui se comportent comme des conducteurs ohmiques, U = R · I, donc, avec U en volts et I en ampères :
$$ G = 1 / R = I / U $$
:::

::: figure Montage de mesure : la tension alternative d'un GBF alimente la cellule (deux électrodes plongées dans la solution S) ; l'ampèremètre A est en série avec la cellule, le voltmètre V est branché en dérivation à ses bornes
<svg viewBox="0 0 390 270"><title>Montage de mesure de la conductance : GBF, ampèremètre en série, voltmètre en dérivation, cellule à deux électrodes</title><rect x="20" y="105" width="70" height="90" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="20" y="105" width="70" height="90" rx="6" fill="none" stroke="#0f172a" stroke-width="2"/><text x="55" y="148" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">GBF</text><text x="55" y="172" text-anchor="middle" font-size="20" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><path d="M90 115 L132 115" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="150" cy="115" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="150" y="121" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M168 115 L270 115 L270 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M90 185 L90 245 L370 245 L370 115 L330 115 L330 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M210 115 L210 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="210" cy="168" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="210" y="174" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><path d="M210 186 L210 245" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="210" cy="115" r="3.5" fill="#0f172a"/><circle cx="210" cy="245" r="3.5" fill="#0f172a"/><rect x="245" y="170" width="110" height="60" fill="#0f6e56" opacity="0.25"/><path d="M245 150 L245 230 L355 230 L355 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M270 150 L270 215" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M330 150 L330 215" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><text x="300" y="200" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text></svg>
:::

Sur le montage, A mesure l'intensité I qui traverse la solution et V la tension U entre les deux électrodes : le quotient I / U de ces deux lectures est la conductance G. On règle le GBF sur une tension sinusoïdale (500 Hz), les deux appareils sont sur le calibre alternatif, et les électrodes sont rincées à l'eau distillée avant la mesure.

::: exemple De deux lectures à la conductance
Valeurs d'illustration : le GBF impose U = 2,0 V (valeur efficace) et l'ampèremètre indique I = 8,0 mA.

1. I = 8,0 mA = 8,0·10⁻³ A, car la relation demande des ampères.
2. G = I / U = 8,0·10⁻³ / 2,0 = 4,0·10⁻³ S = 4,0 mS, car G est le courant obtenu par volt appliqué.
3. R = 1 / G = 1 / 4,0·10⁻³ = 250 Ω, qui retrouve R = U / I = 2,0 / 8,0·10⁻³ = 250 Ω ✓.

:::

::: piege
**Erreur : calculer U / I et l'appeler conductance, ou donner G en ohms.** On le fait parce que le quotient U / I est celui de la loi d'Ohm, plus familier. Avec les mêmes lectures, U / I = 250 est la résistance R, en Ω. La conductance est I / U = 4,0·10⁻³ S : plus la solution conduit, plus G est grande et plus R est petite.
:::

::: propriete
**Conductance et résistance.** G = 1 / R = I / U ; 1 S = 1 Ω⁻¹ et 1 mS = 10⁻³ S. À tension U fixée, plus l'intensité est grande, plus la solution est conductrice.
Cas limite : si U = 1,0 V, la valeur de G en mS est égale à celle de I en mA, ce qui simplifie les calculs.
:::

::: verifie À toi : une lecture sous 1,00 V
Sous U = 1,00 V, l'ampèremètre indique I = 0,63 mA. Quelle est la conductance de la portion de solution, puis sa résistance ?

---

G = I / U = 0,63·10⁻³ / 1,00 = 6,3·10⁻⁴ S = 0,63 mS, car on convertit d'abord les mA en A. Sa résistance est R = 1 / G = 1 / 6,3·10⁻⁴ ≈ 1,6·10³ Ω.
:::

::: retenir
La conductance G = 1 / R = I / U se mesure en siemens (S) : plus G est grande, plus la solution laisse passer le courant ; R se donne en ohms.
:::

## 🎛️ Ce qui fait varier la conductance

Deux élèves mesurent la conductance de « la même » solution de chlorure de sodium et ne trouvent pas la même valeur. L'un avait des électrodes écartées, l'autre non.
Quels paramètres faut-il maîtriser pour que deux mesures de G se comparent ?

::: definition
**Constante de cellule** — Dans une cellule conductimétrique, l est la distance entre les deux électrodes planes parallèles et S l'aire d'électrode immergée ; le quotient K = l / S est la constante de cellule.
La conductance d'une portion de solution électrolytique dépend de la constante de cellule, de la nature de l'électrolyte, de sa concentration et de la température.
:::

::: figure Cellule à deux plaques parallèles : l est la distance entre les plaques, S l'aire de plaque immergée dans la solution (zone colorée)
<svg viewBox="0 0 340 235"><title>Cellule conductimétrique : deux plaques parallèles plongées dans la solution, distance l et aire immergée S</title><rect x="60" y="100" width="220" height="100" fill="#0f6e56" opacity="0.12"/><path d="M60 55 L60 200 L280 200 L280 55" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 100 L280 100" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><path d="M110 40 L150 25 L150 155 L110 170 Z" fill="#94a3b8" opacity="0.35"/><path d="M110 100 L150 85 L150 155 L110 170 Z" fill="#0f6e56" opacity="0.40"/><path d="M110 40 L150 25 L150 155 L110 170 Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M220 40 L260 25 L260 155 L220 170 Z" fill="#94a3b8" opacity="0.35"/><path d="M220 100 L260 85 L260 155 L220 170 Z" fill="#0f6e56" opacity="0.40"/><path d="M220 40 L260 25 L260 155 L220 170 Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="130" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><path d="M110 170 L110 190" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 3"/><path d="M220 170 L220 190" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 3"/><path d="M114 186 L216 186" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M122 180 L113 186 L122 192" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 180 L217 186 L208 192" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><text x="165" y="178" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">l</text></svg>
:::

Sur la figure, l se mesure entre les deux plaques et S est la partie colorée de chacune ; K = l / S grandit quand les plaques s'écartent ou quand l'aire immergée diminue.

::: exemple Un seul facteur change à la fois
Valeurs d'illustration : même volume de solution, même montage ; seule la ligne indiquée diffère de l'essai A.

| Essai | Solution             | l (cm) | S (cm²) | Température | G (mS) |
| ----- | -------------------- | ------ | ------- | ----------- | ------ |
| A     | NaCl à 0,10 mol·L⁻¹  | 1,0    | 1,0     | 25 °C       | 10,2   |
| B     | NaCl à 0,10 mol·L⁻¹  | 1,0    | 2,0     | 25 °C       | 20,1   |
| C     | NaCl à 0,10 mol·L⁻¹  | 2,0    | 1,0     | 25 °C       | 5,1    |
| D     | NaOH à 0,10 mol·L⁻¹  | 1,0    | 1,0     | 25 °C       | 22,0   |
| E     | NaCl à 0,050 mol·L⁻¹ | 1,0    | 1,0     | 25 °C       | 5,2    |
| F     | NaCl à 0,10 mol·L⁻¹  | 1,0    | 1,0     | 35 °C       | 12,7   |

1. B diffère de A par l'aire immergée S seule : G augmente quand S augmente.
2. C diffère de A par la distance l seule : G diminue quand l augmente. Avec 1 : G diminue quand K = l / S augmente.
3. D diffère de A par la nature de l'électrolyte seule : à même concentration, même cellule et même température, G n'est pas la même.
4. E diffère de A par la concentration seule : G diminue quand la concentration diminue.
5. F diffère de A par la température seule : G change (ici elle augmente avec la température).

:::

::: piege
**Erreur : croire que la conductance ne dépend que de la concentration.** On le fait parce qu'on associe « plus d'ions » à « plus de courant ». Dans le tableau, A et D ont la même concentration, 0,10 mol·L⁻¹, et pourtant G vaut 10,2 mS puis 22,0 mS ; A et B ont la même concentration et la même solution, mais G double presque. Comparer des concentrations par leurs conductances n'a de sens que si la cellule, l'électrolyte et la température restent les mêmes.
:::

::: propriete
**Comparer des conductances.** G dépend de la constante de cellule K = l / S, de la nature de l'électrolyte, de sa concentration et de la température : pour comparer deux solutions, on garde la même cellule, la même température et un seul facteur qui change.
Cas limite : K = l / S plus grand veut dire G plus petite ; une aire immergée plus grande ou des électrodes plus proches augmentent G. Pour des solutions peu concentrées du même électrolyte, G augmente avec la concentration.
:::

::: verifie À toi : isoler la température
Dans le tableau de l'exemple, quels deux essais faut-il comparer pour étudier l'effet de la température seule ?

---

Il faut deux essais qui ne diffèrent que par la température : A (25 °C) et F (35 °C) ont la même solution, la même concentration, la même cellule. Comparer A et D, ou A et E, mêlerait deux facteurs.
:::

::: retenir
G dépend de la constante de cellule K = l / S, de la nature de l'électrolyte, de sa concentration et de la température : pour comparer, on ne change qu'un facteur.
:::

## 📈 La courbe d'étalonnage : de la conductance à la concentration

Le sérum physiologique annonce 9 g de NaCl par litre. Sans dosage volumétrique, on peut mesurer sa conductance, mais un nombre en mS ne dit rien tout seul.
Comment le relier à une concentration en mol·L⁻¹ ?

::: definition
**Courbe d'étalonnage** — Une gamme étalon est un ensemble de solutions d'un même électrolyte, de concentrations connues, dont on mesure la conductance avec la même cellule, à la même température. La courbe d'étalonnage est le graphique G = f(C) de cette gamme.
Pour les concentrations explorées, les points sont alignés sur une droite passant par l'origine : G est proportionnelle à C, G = k · C.
:::

::: figure Courbe d'étalonnage d'une gamme de chlorure de sodium : cinq points alignés sur une droite passant par l'origine ; on reporte la conductance G₁ sur la droite et on lit la concentration C₁ sur l'axe horizontal
<svg viewBox="0 0 370 305"><title>Courbe d'étalonnage G = f(C) : cinq points alignés sur une droite passant par l'origine, lecture de C₁ à partir de G₁</title><path d="M55 197.9 L335 197.9" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="47" y="202.9" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M55 140.7 L335 140.7" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="47" y="145.7" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><path d="M55 83.6 L335 83.6" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="47" y="88.6" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><path d="M142.5 255 L142.5 55" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="142.5" y="273" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,05</text><path d="M230.0 255 L230.0 55" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="230.0" y="273" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,10</text><path d="M317.5 255 L317.5 55" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="317.5" y="273" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,15</text><text x="47" y="260" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M55 255 L350 255" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M55 255 L55 40" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M351 250 L361 255 L351 260 Z M50 39 L55 29 L60 39 Z" fill="#0f172a"/><text x="343" y="291" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C (mol·L⁻¹)</text><text x="65" y="25" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G (mS)</text><path d="M55 255 L317.5 82.9" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M55 217.9 L111.7 217.9 L111.7 255" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><text x="69" y="211.9" text-anchor="start" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G₁</text><text x="111.7" y="247" text-anchor="start" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C₁</text><circle cx="72.5" cy="243.4" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="98.8" cy="226.1" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="142.5" cy="197.7" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="230.0" cy="140.3" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="317.5" cy="83.3" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/></svg>
:::

Sur la figure, la droite relie chaque concentration de la gamme à sa conductance : en partant de G₁ sur l'axe vertical, on rejoint la droite puis on descend sur l'axe des concentrations pour lire C₁.

::: exemple Le sérum physiologique
Données (gamme de NaCl) : C = 1,0·10⁻² ; 2,5·10⁻² ; 5,0·10⁻² ; 1,0·10⁻¹ ; 1,5·10⁻¹ mol·L⁻¹ ; G = 0,81 ; 2,02 ; 4,01 ; 8,03 ; 12,02 mS. On dilue le sérum 5 fois : la solution S₁ a G₁ = 2,6 mS. M(NaCl) = 58,5 g·mol⁻¹.

1. Les quotients G / C valent environ 81 ; 80,8 ; 80,2 ; 80,3 ; 80,1 mS·L·mol⁻¹ : ils sont constants aux erreurs près, donc la droite passe par l'origine et G = k · C avec k ≈ 80,2 mS·L·mol⁻¹.
2. G₁ = 2,6 mS est entre 2,02 mS et 4,01 mS : elle est dans la gamme, donc la lecture est permise : C₁ = 2,6 / 80,2 ≈ 3,24·10⁻² mol·L⁻¹.
3. S₁ est le sérum dilué 5 fois, donc C = 5 × C₁ ≈ 0,162 mol·L⁻¹.
4. C_m = C · M ≈ 0,162 × 58,5 ≈ 9,5 g·L⁻¹ ✓ : environ 5 % au-dessus de 9 g·L⁻¹, ce qui est compatible avec une lecture sur graphique.

:::

::: piege
**Erreur : donner la concentration de la solution diluée comme celle de la solution d'origine.** On le fait parce que la courbe donne directement un nombre en mol·L⁻¹. Ici, C₁ ≈ 3,24·10⁻² mol·L⁻¹ est celle de S₁, le sérum dilué 5 fois : la masse correspondante, 3,24·10⁻² × 58,5 ≈ 1,9 g·L⁻¹, est très loin des 9 g·L⁻¹ de l'étiquette. Il faut multiplier par F = 5 pour revenir au sérum.
:::

::: methode
**Doser par étalonnage conductimétrique.**

1. Préparer une gamme étalon par dilution et mesurer la conductance de chaque solution dans les mêmes conditions.
2. Tracer G = f(C) et vérifier que les points sont alignés sur une droite passant par l'origine.
3. Mesurer la conductance de la solution inconnue dans les mêmes conditions (cellule, température).
4. Si elle est dans le domaine de la gamme, lire la concentration ; si elle est au-dessus, diluer la solution F fois, mesurer la solution diluée, lire C_d puis calculer C = F · C_d.

Cas limite : on ne prolonge pas la droite au-delà du dernier point, car la proportionnalité n'est vérifiée que dans le domaine exploré ; on dilue.
:::

::: verifie À toi : retrouver une concentration par dilution
Une gamme donne la droite G = 60 · C (G en mS, C en mol·L⁻¹). Une solution S de concentration inconnue est diluée 10 fois : la solution diluée a G = 1,5 mS, dans le domaine de la gamme. Quelle est la concentration de S ?

---

La solution diluée a C_d = G / 60 = 1,5 / 60 = 2,5·10⁻² mol·L⁻¹ ; elle est dix fois moins concentrée que S, donc C = 10 × C_d = 0,25 mol·L⁻¹ : on revient à la solution d'origine en multipliant par le facteur de dilution.
:::

::: retenir
La courbe d'étalonnage G = f(C) est une droite passant par l'origine dans le domaine de la gamme : on y lit la concentration d'une solution de conductance mesurée dans les mêmes conditions, en la diluant d'abord si elle sort de la gamme.
:::

> 🏆 Tu sais maintenant peser, mesurer un volume, lire une concentration, diluer, mesurer une conductance et la convertir en concentration à l'aide d'une courbe d'étalonnage. Le thème suivant ouvre l'évolution d'un système chimique : combien de réactifs ont réagi, et combien reste-t-il ?
