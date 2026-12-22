# ⚗️ Notion d'équilibre chimique — la réaction qui s'arrête avant la fin

> 💡 «Des quantités qui ne bougent plus ne disent pas que tout est terminé.»

L'essence de jasmin contient de l'éthanoate de benzyle, un ester que l'on fabrique au laboratoire à partir d'un acide et d'un alcool. Or, dans un ballon fermé, on a beau attendre : il reste de l'acide et de l'alcool. Huit notions expliquent pourquoi : l'avancement, le réactif limitant, la mesure de l'avancement, le taux d'avancement final, l'estérification et son inverse, l'état d'équilibre, le rôle de la composition initiale et ce qui se passe entre les molécules. On suppose acquis les couples oxydant/réducteur, l'équilibrage d'une équation et le calcul d'une quantité de matière.

## 🧮 L'avancement et le tableau descriptif

Dans un bécher, on réunit 20 mL de diiode à 3,0·10⁻² mol·L⁻¹ et 20 mL de thiosulfate de sodium à 4,0·10⁻² mol·L⁻¹ : I₂ + 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 I⁻. La couleur brune pâlit peu à peu.
Comment suivre, avec un seul nombre, les quatre quantités de matière pendant que la réaction se déroule ?

::: definition
**Avancement** — L'avancement d'une réaction, noté x, est le nombre de fois que la réaction a marché depuis l'état initial ; il s'exprime en mol. Les coefficients a, b, c, d de l'équation a A + b B → c C + d D sont les coefficients stœchiométriques. Dans une seule phase à volume V constant, on définit aussi l'avancement volumique y = x / V, en mol·L⁻¹.
:::

Le tableau descriptif relie chaque quantité à x. Ici n(I₂) = 3,0·10⁻² × 0,020 = 6,0·10⁻⁴ mol et n(S₂O₃²⁻) = 4,0·10⁻² × 0,020 = 8,0·10⁻⁴ mol.

|                        | I₂           | 2 S₂O₃²⁻      | S₄O₆²⁻ | 2 I⁻ |
| ---------------------- | ------------ | ------------- | ------ | ---- |
| état initial (mol)     | 6,0·10⁻⁴     | 8,0·10⁻⁴      | 0      | 0    |
| état intermédiaire     | 6,0·10⁻⁴ − x | 8,0·10⁻⁴ − 2x | x      | 2x   |

::: exemple Lire le système quand x = 1,5·10⁻⁴ mol

1. n(I₂) = 6,0·10⁻⁴ − 1,5·10⁻⁴ = 4,5·10⁻⁴ mol, car le coefficient de I₂ vaut 1.
2. n(S₂O₃²⁻) = 8,0·10⁻⁴ − 2 × 1,5·10⁻⁴ = 5,0·10⁻⁴ mol, car chaque avancement consomme deux ions thiosulfate.
3. n(S₄O₆²⁻) = 1,5·10⁻⁴ mol et n(I⁻) = 3,0·10⁻⁴ mol : un produit vaut son coefficient multiplié par x.
4. Le volume total est 40 mL, donc y = 1,5·10⁻⁴ / 0,040 ≈ 3,8·10⁻³ mol·L⁻¹.

:::

::: piege
**Erreur : retrancher x à chaque réactif.** On écrit n(S₂O₃²⁻) = 8,0·10⁻⁴ − x. C'est tentant, car I₂ suit bien cette forme. Mais le coefficient 2 signifie que deux ions disparaissent à chaque avancement : la bonne ligne est 8,0·10⁻⁴ − 2x.
:::

::: propriete
**Un seul x pour tout le système** — Réactif : n = nᵢ − coefficient × x. Produit absent au départ : n = coefficient × x. Ainsi x = (nᵢ(A) − n(A))/a = n(C)/c.
Cas limite : un produit déjà présent au départ garde sa quantité initiale, n = nᵢ(C) + c·x. Le solvant, ou un réactif en large excès, n'a pas besoin d'être chiffré dans le tableau.
:::

::: verifie À toi : l'eau oxygénée
Pour H₂O₂ + 2 I⁻ + 2 H₃O⁺ → I₂ + 4 H₂O, on part de 4,0·10⁻⁴ mol de H₂O₂ et 2,0·10⁻³ mol de I⁻, en milieu acide en large excès. Quelles sont les quantités de H₂O₂, I⁻ et I₂ quand x = 1,0·10⁻⁴ mol ?

---

n(H₂O₂) = 4,0·10⁻⁴ − 1,0·10⁻⁴ = 3,0·10⁻⁴ mol ; n(I⁻) = 2,0·10⁻³ − 2 × 1,0·10⁻⁴ = 1,8·10⁻³ mol, car son coefficient est 2 ; n(I₂) = 1,0·10⁻⁴ mol, coefficient 1.
:::

::: retenir
x compte les « marches » de la réaction (en mol) : chaque quantité s'écrit nᵢ ∓ coefficient × x, et y = x/V à volume constant.
:::

## 🚦 Réactif limitant et avancement maximal

Reprenons le bécher de diiode et de thiosulfate. Il contient plus d'ions thiosulfate (8,0·10⁻⁴ mol) que de molécules de diiode (6,0·10⁻⁴ mol).
Lequel des deux manquera pourtant le premier, et jusqu'où x peut-il aller ?

::: definition
**Avancement maximal** — Le réactif limitant est celui dont la quantité devient nulle quand la réaction va jusqu'au bout. L'avancement maximal x_max est la valeur de l'avancement final si le système évolue jusqu'à la disparition de ce réactif.
:::

::: exemple Trouver le réactif limitant

1. I₂ serait épuisé pour 6,0·10⁻⁴ − x = 0, soit x = 6,0·10⁻⁴ mol : on annule sa quantité.
2. S₂O₃²⁻ serait épuisé pour 8,0·10⁻⁴ − 2x = 0, soit x = 4,0·10⁻⁴ mol : on divise par son coefficient.
3. La plus petite valeur est atteinte en premier : x_max = 4,0·10⁻⁴ mol, et S₂O₃²⁻ est limitant.
4. Il reste 6,0·10⁻⁴ − 4,0·10⁻⁴ = 2,0·10⁻⁴ mol de I₂ : la solution garde une teinte brune.

:::

::: piege
**Erreur : désigner la plus petite quantité initiale.** On déclare I₂ limitant parce que 6,0·10⁻⁴ est inférieur à 8,0·10⁻⁴. C'est tentant, mais chaque avancement consomme deux fois plus de thiosulfate que de diiode : on compare les quotients nᵢ/coefficient, ici 6,0·10⁻⁴ contre 4,0·10⁻⁴.
:::

::: propriete
**Méthode** — Calculer nᵢ/coefficient pour chaque réactif : le plus petit quotient donne x_max et désigne le réactif limitant ; les autres sont en excès et il en reste.
Cas limite : si les quotients sont égaux, le mélange est stœchiométrique et les réactifs s'épuisent ensemble.
:::

::: verifie À toi : rouille sèche
On place 2,8 g de fer (M = 56 g·mol⁻¹) avec 0,060 mol de dioxygène : 4 Fe + 3 O₂ → 2 Fe₂O₃. Quel est x_max ?

---

n(Fe) = 2,8/56 = 0,050 mol. Quotients : 0,050/4 = 0,0125 mol et 0,060/3 = 0,020 mol. Le fer est limitant, x_max = 0,0125 mol.
:::

::: retenir
x_max = plus petit quotient nᵢ/coefficient des réactifs : ce réactif limitant disparaît si la réaction va jusqu'au bout, l'excès subsiste.
:::

## ⏱️ Mesurer l'avancement : de la trempe à la courbe x(t)

Pour étudier la réaction entre l'acide éthanoïque et l'éthanol, on répartit un mélange équimolaire (17,3 mmol de chacun par tube) dans des tubes avec quelques gouttes d'acide sulfurique, puis on les chauffe au bain-marie. On ne voit rien changer.
Comment mesurer x à une date donnée, alors que le mélange continue de réagir ?

::: definition
**Trempe et dosage** — À la date t, on sort un tube et on le refroidit dans l'eau glacée : la trempe ralentit fortement la réaction. On dose alors les acides présents par la soude de concentration C_B, avec un indicateur coloré (la phénolphtaléine) : son changement de couleur signale l'équivalence, atteinte pour le volume V_B. Le tube témoin, non chauffé, demande V_B0. L'acide disparu, donc x, vaut (V_B0 − V_B)·C_B.
:::

| élément du montage  | rôle                                                  |
| ------------------- | ----------------------------------------------------- |
| bain-marie chauffé  | accélère une réaction lente à température ambiante    |
| acide sulfurique    | catalyseur : accélère la réaction                     |
| réfrigérant à air   | condense les vapeurs, rien ne s'échappe du tube       |
| eau glacée          | trempe : fige la composition pendant le dosage        |

::: exemple Calculer x à 20 min

1. Valeurs d'illustration : C_B = 1,0 mol·L⁻¹, V_B0 = 18,1 mL et, à 20 min, V_B = 10,7 mL.
2. Le témoin dose l'acide de départ et le catalyseur, identique dans tous les tubes : la différence des volumes l'élimine.
3. x = (18,1 − 10,7)·10⁻³ × 1,0 = 7,4·10⁻³ mol, car une mole d'acide disparu économise une mole de soude.
4. En répétant le calcul tube après tube, on obtient les points de la courbe ci-dessous.

:::

::: figure L'avancement monte puis reste à 11,5 mmol à partir de 60 min, sous la ligne x_max
<svg viewBox="0 0 340 236"><title>Avancement de l'estérification au cours du temps</title><line x1="87.0" y1="30.0" x2="87.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="120.0" y1="30.0" x2="120.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="153.0" y1="30.0" x2="153.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="186.0" y1="30.0" x2="186.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="219.0" y1="30.0" x2="219.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="252.0" y1="30.0" x2="252.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="285.0" y1="30.0" x2="285.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="318.0" y1="30.0" x2="318.0" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="150.0" x2="318" y2="150.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="110.0" x2="318" y2="110.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="70.0" x2="318" y2="70.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="30.0" x2="318" y2="30.0" stroke="#e2e8f0" stroke-width="1"/><path d="M54 190 H326 M54 190 V20" fill="none" stroke="#0f172a" stroke-width="1.6"/><polygon points="332,190 324,186 324,194" fill="#0f172a"/><polygon points="54,16 50,24 58,24" fill="#0f172a"/><text x="54.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="87.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="120.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="153.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="186.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="219.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><text x="252.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="285.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text><text x="318.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><text x="48.0" y="154.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="48.0" y="114.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="48.0" y="74.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="48.0" y="34.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="334.0" y="220.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (min)</text><text x="62.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (mmol)</text><line x1="54" y1="51.6" x2="318" y2="51.6" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 3"/><text x="258.6" y="45.6" text-anchor="middle" font-size="12" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x<tspan baseline-shift="sub" font-size="9">max</tspan> = 17,3</text><line x1="54" y1="98.0" x2="318" y2="98.0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 3"/><text x="136.5" y="92.0" text-anchor="middle" font-size="12" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x<tspan baseline-shift="sub" font-size="9">f</tspan> = 11,5</text><polyline points="54.0,190.0 56.2,187.3 58.4,184.6 60.6,181.8 62.8,179.1 65.0,176.4 67.2,173.8 69.4,171.2 71.6,168.8 73.8,166.3 76.0,163.9 78.2,161.6 80.4,159.3 82.6,157.1 84.8,155.1 87.0,153.2 89.2,151.5 91.4,149.9 93.6,148.4 95.8,147.0 98.0,145.6 100.2,144.2 102.4,142.7 104.6,141.2 106.8,139.7 109.0,138.0 111.2,136.4 113.4,134.8 115.6,133.3 117.8,132.0 120.0,130.8 122.2,129.8 124.4,128.9 126.6,128.0 128.8,127.2 131.0,126.5 133.2,125.7 135.4,124.8 137.6,123.9 139.8,123.0 142.0,121.9 144.2,120.9 146.4,119.9 148.6,118.9 150.8,118.0 153.0,117.2 155.2,116.5 157.4,115.8 159.6,115.1 161.8,114.4 164.0,113.8 166.2,113.2 168.4,112.6 170.6,112.0 172.8,111.4 175.0,110.9 177.2,110.4 179.4,109.8 181.6,109.3 183.8,108.9 186.0,108.4 188.2,108.0 190.4,107.5 192.6,107.1 194.8,106.7 197.0,106.3 199.2,105.9 201.4,105.6 203.6,105.2 205.8,104.9 208.0,104.5 210.2,104.2 212.4,103.8 214.6,103.5 216.8,103.1 219.0,102.8 221.2,102.4 223.4,102.0 225.6,101.6 227.8,101.2 230.0,100.8 232.2,100.4 234.4,100.0 236.6,99.6 238.8,99.2 241.0,98.9 243.2,98.6 245.4,98.3 247.6,98.2 249.8,98.0 252.0,98.0 254.2,98.0 256.4,98.0 258.6,98.0 260.8,98.0 263.0,98.0 265.2,98.0 267.4,98.0 269.6,98.0 271.8,98.0 274.0,98.0 276.2,98.0 278.4,98.0 280.6,98.0 282.8,98.0 285.0,98.0 287.2,98.0 289.4,98.0 291.6,98.0 293.8,98.0 296.0,98.0 298.2,98.0 300.4,98.0 302.6,98.0 304.8,98.0 307.0,98.0 309.2,98.0 311.4,98.0 313.6,98.0 315.8,98.0 318.0,98.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="54.0" cy="190.0" r="3.2" fill="#0f172a"/><circle cx="70.5" cy="170.0" r="3.2" fill="#0f172a"/><circle cx="87.0" cy="153.2" r="3.2" fill="#0f172a"/><circle cx="103.5" cy="142.0" r="3.2" fill="#0f172a"/><circle cx="120.0" cy="130.8" r="3.2" fill="#0f172a"/><circle cx="136.5" cy="124.4" r="3.2" fill="#0f172a"/><circle cx="153.0" cy="117.2" r="3.2" fill="#0f172a"/><circle cx="186.0" cy="108.4" r="3.2" fill="#0f172a"/><circle cx="219.0" cy="102.8" r="3.2" fill="#0f172a"/><circle cx="252.0" cy="98.0" r="3.2" fill="#0f172a"/><circle cx="285.0" cy="98.0" r="3.2" fill="#0f172a"/><circle cx="318.0" cy="98.0" r="3.2" fill="#0f172a"/></svg>
:::

Les points sont les avancements relevés par le manuel pour ces tubes ; le palier de la courbe est l'avancement final x_f, la ligne du haut est x_max.

::: piege
**Erreur : prendre la quantité d'acide restante pour x.** À 20 min, V_B·C_B = 10,7 mmol, et l'on annonce x = 10,7 mmol. C'est tentant parce que la burette donne directement ce nombre. Mais la soude dose ce qui n'a pas réagi (et le catalyseur) : x est ce qui a disparu, (V_B0 − V_B)·C_B.
:::

::: propriete
**Avancement final** — x_f se lit sur le palier de x(t), quand l'avancement ne varie plus.
Cas limite : une courbe qui monte encore à la dernière mesure ne donne pas x_f.
:::

::: verifie À toi : un autre prélèvement
Avec C_B = 1,0 mol·L⁻¹, un témoin demande V_B0 = 16,4 mL et un tube trempé demande V_B = 10,1 mL. Que vaut x ?

---

x = (16,4 − 10,1)·10⁻³ × 1,0 = 6,3·10⁻³ mol : on compte l'acide disparu, par différence avec le témoin.
:::

::: retenir
Trempe puis dosage : x = (V_B0 − V_B)·C_B ; le palier de la courbe x(t) donne l'avancement final x_f.
:::

## 📏 Réaction totale ou limitée : le taux d'avancement final

Dans chaque tube, le mélange pouvait former au plus 17,3 mmol d'ester ; la courbe s'est arrêtée à 11,5 mmol.
Comment chiffrer la fraction du chemin parcourue ?

::: definition
**Taux d'avancement final** — τ_f = x_f / x_max, grandeur sans unité. Une réaction est totale (ou pratiquement totale) si τ_f est égal ou proche de 1, et limitée si τ_f est inférieur à 1.
:::

::: exemple Comparer trois réactions

1. Estérification : x_max = 17,3 mmol (mélange équimolaire) et x_f = 11,5 mmol, donc τ_f = 11,5/17,3 ≈ 0,66 : limitée.
2. Hydrolyse de 17,3 mmol d'ester par 17,3 mmol d'eau : l'expérience donne x_f = 5,8 mmol, donc τ_f ≈ 0,34 : limitée.
3. H₂O₂ avec I⁻ en excès : H₂O₂ limitant disparaît, x_f = x_max = 4,0·10⁻⁴ mol, donc τ_f = 1 : totale.

:::

::: piege
**Erreur : écrire x_f = x_max sans vérifier.** Pour l'estérification, cela donnerait 17,3 mmol d'ester, alors qu'on en obtient 11,5 mmol. C'est tentant parce que les exercices de 3ᵉ année portaient souvent sur des réactions totales. x_max se calcule, x_f se mesure.
:::

::: propriete
**Deux écritures de la même idée** — Réaction totale : x_f = x_max ; réaction limitée : x_f < x_max, et il reste de chaque réactif à la fin. τ_f est toujours compris entre 0 et 1.
Cas limite : τ_f ne dit rien de la durée ; une réaction peut être totale et lente.
:::

::: verifie À toi : l'essence de Wintergreen
On chauffe 0,20 mol d'acide salicylique avec 1,48 mol de méthanol (coefficients 1 et 1) et on obtient 21,0 g d'ester (M = 152 g·mol⁻¹). Que vaut τ_f ?

---

L'acide est limitant : x_max = 0,20 mol. x_f = n(ester) = 21,0/152 ≈ 0,138 mol, donc τ_f = 0,138/0,20 ≈ 0,69 : réaction limitée.
:::

::: retenir
τ_f = x_f/x_max : égal à 1 pour une réaction totale, inférieur à 1 pour une réaction limitée.
:::

## 🔁 Estérification et hydrolyse : deux réactions inverses

Un flacon contient de l'éthanoate d'éthyle et de l'eau, avec un peu d'acide sulfurique. Après chauffage, on y dose de l'acide éthanoïque qui n'y était pas au départ.
D'où vient cet acide, alors que la fabrication de l'ester semblait aller dans l'autre sens ?

::: definition
**Estérification et hydrolyse** — L'estérification est la réaction d'un acide carboxylique avec un alcool, qui donne un ester et de l'eau. L'hydrolyse d'un ester est la réaction inverse. On résume les deux par une équation à double flèche : CH₃CO₂H + CH₃CH₂OH ⇄ CH₃CO₂CH₂CH₃ + H₂O. La réaction lue de gauche à droite est la réaction directe (1), l'autre la réaction inverse (−1).
:::

::: exemple Écrire l'hydrolyse de l'éthanoate d'éthyle

1. Les réactifs sont l'ester et l'eau : ce sont les produits de l'estérification.
2. CH₃CO₂CH₂CH₃ + H₂O → CH₃CO₂H + CH₃CH₂OH, car l'eau rend l'acide et l'alcool.
3. L'acide dosé dans le flacon est donc formé par cette réaction, lente et limitée elle aussi.

:::

::: piege
**Erreur : appeler l'hydrolyse « réaction indirecte ».** C'est tentant, car les deux mots se ressemblent. Mais la réaction inverse parcourt le même chemin à l'envers ; une voie indirecte passerait par un autre chemin.
:::

::: propriete
**Lecture d'une équation** — Sans indication contraire, on lit une équation de gauche à droite. Selon les réactifs de départ, c'est l'une ou l'autre des deux réactions que l'on observe.
Cas limite : ces deux réactions sont lentes et limitées ; chacune limite l'autre.
:::

::: verifie À toi : la phéromone des abeilles
La phéromone d'alarme est l'éthanoate de 3-méthylbutyle, CH₃CO₂CH₂CH₂CH(CH₃)₂. Écrire l'estérification qui la prépare.

---

L'ester vient de l'acide éthanoïque et du 3-méthylbutan-1-ol : CH₃CO₂H + (CH₃)₂CHCH₂CH₂OH ⇄ CH₃CO₂CH₂CH₂CH(CH₃)₂ + H₂O.
:::

::: retenir
Estérification (acide + alcool) et hydrolyse (ester + eau) sont inverses l'une de l'autre, lentes et limitées : on les écrit avec ⇄.
:::

## ⚖️ L'état d'équilibre chimique

À la fin de l'estérification comme à la fin de l'hydrolyse, les quantités ne changent plus, et les quatre espèces sont encore là.
Comment nommer cet état où rien ne bouge sans qu'aucun réactif ait disparu ?

::: definition
**État d'équilibre chimique** — En dehors de toute intervention du milieu extérieur, les réactifs et les produits sont tous présents dans le système et leurs quantités de matière ne changent pas : l'avancement garde une valeur constante. Quand τ_f = 1, le réactif limitant a disparu : le manuel parle alors d'un équilibre d'un autre type, l'équilibre statique.
:::

::: exemple Vérifier les deux critères sur les tubes

1. Estérification après 60 min : acide 5,8 mmol, alcool 5,8 mmol, ester 11,5 mmol, eau 11,5 mmol — les quatre espèces sont présentes.
2. À 70 et 80 min, les mêmes valeurs : les quantités sont constantes, sans que l'on ait touché au tube.
3. C'est un état d'équilibre chimique.
4. Les mêmes quantités finales sont obtenues en partant de 17,3 mmol d'ester et 17,3 mmol d'eau : ici, deux chemins, un même état.

:::

::: piege
**Erreur : croire qu'un équilibre exige des quantités égales.** Ici il y a deux fois plus d'ester que d'acide, et le système est bien à l'équilibre. C'est tentant à cause du mot « équilibre », qui évoque une balance ; il signifie que les quantités restent constantes, pas qu'elles sont égales.
:::

::: propriete
**Deux conditions, toutes deux nécessaires** — Présence de tous les constituants et quantités constantes sans intervention.
Cas limite : un mélange froid, sans catalyseur, peut sembler constant sur quelques minutes parce que la réaction est très lente ; il n'est pas pour autant à l'équilibre.
:::

::: verifie À toi : juger deux relevés
Un mélange contient, à 30 min, des quantités d'ester et d'eau de 3,0 mmol, et à 50 min de 4,1 mmol, avec de l'acide et de l'alcool restants. Est-il à l'équilibre à 30 min ?

---

Non : les quatre espèces sont présentes, mais les quantités changent encore entre 30 et 50 min.
:::

::: retenir
Équilibre chimique : tous les constituants présents et quantités constantes, sans intervention extérieure.
:::

## 🧪 La composition initiale change l'état d'équilibre

On refait l'estérification avec 8,3 mmol d'acide et 16,6 mmol d'éthanol. Les tubes finissent par ne plus évoluer.
Retrouve-t-on le même état final qu'avec le mélange équimolaire ?

::: propriete
**Influence de la composition initiale** — La composition à l'équilibre dépend de la composition initiale : si l'on change les quantités de départ, l'état final change.
:::

| mélange (mmol au départ) | ester à l'équilibre | x_max | τ_f  |
| ------------------------ | ------------------- | ----- | ---- |
| 17,3 acide + 17,3 alcool | 11,5                | 17,3  | 0,66 |
| 8,3 acide + 16,6 alcool  | 7,0                 | 8,3   | 0,84 |

::: exemple Bilan du mélange avec excès d'alcool

1. L'acide est limitant (coefficients 1) : x_max = 8,3 mmol.
2. L'expérience donne 7,0 mmol d'ester, donc x_f = 7,0 mmol et n(eau) = 7,0 mmol.
3. Restent n(acide) = 8,3 − 7,0 = 1,3 mmol et n(alcool) = 16,6 − 7,0 = 9,6 mmol.
4. τ_f = 7,0/8,3 ≈ 0,84, plus grand que 0,66 : l'excès d'alcool fait réagir une plus grande part de l'acide.

:::

::: piege
**Erreur : faire disparaître l'acide parce que l'alcool est en excès.** On écrit n(acide) = 0 à la fin. C'est tentant, car dans une réaction totale le réactif limitant s'épuise. Ici la réaction est limitée : il reste 1,3 mmol d'acide, et aussi 9,6 mmol d'alcool.
:::

::: propriete
**Conséquence** — Un x_f plus petit ne signifie pas un τ_f plus petit : ici x_f baisse (7,0 au lieu de 11,5) alors que τ_f monte, car x_max a changé.
Cas limite : même avec beaucoup d'alcool, la réaction reste limitée.
:::

::: verifie À toi : excès d'alcool encore
On mélange 10 mmol d'acide et 20 mmol d'alcool ; à l'équilibre, 8,5 mmol d'ester. Que valent τ_f et la quantité d'alcool restante ?

---

x_max = 10 mmol (acide limitant), τ_f = 8,5/10 = 0,85 ; n(alcool) = 20 − 8,5 = 11,5 mmol.
:::

::: retenir
La composition à l'équilibre dépend des quantités initiales : τ_f se recalcule pour chaque mélange.
:::

## 🔬 À l'échelle des molécules : un équilibre dynamique

À notre échelle, plus rien ne change. Pourtant les molécules s'agitent sans cesse et se heurtent au hasard.
Que deviennent l'estérification et l'hydrolyse à l'intérieur d'un tube à l'équilibre ?

::: definition
**Équilibre dynamique** — Un équilibre chimique est un équilibre dynamique (ou statistique) : à l'échelle moléculaire, la réaction directe et la réaction inverse continuent à se produire, mais leurs effets s'annulent mutuellement.
:::

::: figure Les deux transformations se font en même temps, en sens opposés
<svg viewBox="0 0 340 170"><title>Deux transformations simultanées à l'échelle des molécules</title><rect x="8" y="45" width="108" height="70" rx="8" fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="1.6"/><text x="62.0" y="77.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">acide</text><text x="62.0" y="95.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ alcool</text><rect x="224" y="45" width="108" height="70" rx="8" fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="1.6"/><text x="278.0" y="77.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ester</text><text x="278.0" y="95.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ eau</text><path d="M124 64 H206" stroke="#0f6e56" stroke-width="3" fill="none"/><polygon points="216,64 204,58 204,70" fill="#0f6e56"/><path d="M216 98 H134" stroke="#c2410c" stroke-width="3" fill="none"/><polygon points="124,98 136,92 136,104" fill="#c2410c"/><text x="170.0" y="50.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N₁ par Δt</text><text x="170.0" y="121.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N₂ par Δt</text><text x="170.0" y="155.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">à l'équilibre : N₁ = N₂, différent de 0</text></svg>
:::

Sur la figure, N₁ compte les molécules d'ester formées et N₂ celles qui sont hydrolysées pendant la même durée Δt.

::: exemple Comparer les deux décomptes
Valeurs choisies pour illustrer, elles ne sont pas mesurées.

1. Au départ (acide et alcool seuls) : N₁ = 900 et N₂ = 0, donc on observe une estérification.
2. Plus tard : N₁ = 700 et N₂ = 400 ; l'ester augmente encore de 300, car N₁ > N₂.
3. À l'équilibre : N₁ = 500 et N₂ = 500 ; le nombre de molécules d'ester ne varie plus, bien que les deux réactions aient lieu.

:::

::: piege
**Erreur : croire que les réactions s'arrêtent à l'équilibre.** La courbe x(t) est plate, on en conclut que plus rien ne réagit. C'est tentant parce qu'on ne voit que le bilan. Une variation nulle peut venir de deux décomptes égaux et non nuls.
:::

::: propriete
**Trois cas** — Si N₁ > N₂, on observe une estérification ; si N₁ < N₂, une hydrolyse ; si N₁ = N₂, le système n'évolue pas à notre échelle.
Cas limite : un mélange préparé par l'expérimentateur avec N₁ = N₂ dès le début n'évolue pas : il est déjà à l'équilibre.
:::

::: verifie À toi : quel sens observe-t-on ?
Pendant Δt, on compte 200 estérifications et 350 hydrolyses. Que voit-on à notre échelle ?

---

N₂ > N₁ : on observe une hydrolyse, les quantités d'acide et d'alcool augmentent et celles d'ester et d'eau diminuent de 150 molécules.
:::

::: retenir
À l'équilibre, les réactions directe et inverse continuent et se compensent : l'équilibre est dynamique.
:::

> 🏆 Tu sais maintenant reconnaître une réaction qui s'arrête en route, la chiffrer et expliquer pourquoi le système ne bouge plus. Le chapitre suivant mettra un nombre sur cet équilibre.
