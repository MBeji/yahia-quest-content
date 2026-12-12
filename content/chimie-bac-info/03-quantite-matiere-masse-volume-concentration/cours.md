# ⚖️ Quantité de matière — peser, mesurer un volume, lire une concentration

> 💡 «Une balance, une éprouvette, une étiquette : trois lectures, une seule grandeur à trouver, la quantité de matière.»

L'étiquette d'un flacon de sérum physiologique annonce 0,9 % de chlorure de sodium en masse. Avant de vérifier une telle indication, il faut savoir la traduire en moles. Ce chapitre donne sept outils pour passer d'une mesure à la quantité de matière n : la pesée, le volume d'un gaz, la masse volumique et la densité, le pourcentage massique, la concentration molaire, la dilution, puis l'enchaînement de ces relations autour d'une réaction totale. La mesure de la conductance, qui permet de vérifier l'étiquette sans dosage, viendra au chapitre suivant. On suppose acquis : la mole (6,02·10²³ entités), les masses molaires atomiques du tableau périodique et l'écriture d'une équation chimique.

## 🧂 La pesée : n = m / M

Un sachet de bicarbonate de sodium, de formule NaHCO₃, sert de levure en cuisine. On en pèse 4,20 g sur une balance électronique. Personne ne compte les entités une à une, mais la masse est lue en un instant.
Combien de moles de bicarbonate cet échantillon contient-il ?

::: definition
**Masse molaire** — La masse molaire M d'une espèce chimique est la masse d'une mole de cette espèce ; elle s'exprime en g·mol⁻¹. Pour une molécule ou un composé ionique, c'est la somme des masses molaires atomiques de tous les atomes de la formule.
Pour un échantillon de masse m (en g), la quantité de matière n (en mol) vérifie m = n · M, soit :
$$ n = m / M $$
:::

| Élément | Nombre d'atomes dans NaHCO₃ | Masse molaire atomique | Contribution |
| ------- | --------------------------- | ---------------------- | ------------ |
| Na      | 1                           | 23 g·mol⁻¹             | 23 g·mol⁻¹   |
| H       | 1                           | 1 g·mol⁻¹              | 1 g·mol⁻¹    |
| C       | 1                           | 12 g·mol⁻¹             | 12 g·mol⁻¹   |
| O       | 3                           | 16 g·mol⁻¹             | 48 g·mol⁻¹   |

Chaque ligne du tableau multiplie la masse molaire d'un élément par son indice dans la formule ; la somme de la dernière colonne, 23 + 1 + 12 + 48, est la masse molaire M du bicarbonate.

::: exemple Le sachet de bicarbonate
Données : m = 4,20 g ; Na = 23 ; H = 1 ; C = 12 ; O = 16 g·mol⁻¹.

1. M(NaHCO₃) = 23 + 1 + 12 + 3 × 16 = 84 g·mol⁻¹, car l'indice 3 compte trois atomes d'oxygène.
2. La masse est déjà en grammes, l'unité qu'impose la relation.
3. n = m / M = 4,20 / 84 = 5,00·10⁻² mol, car n est la masse divisée par la masse d'une mole.
4. Contrôle : 5,00·10⁻² × 84 = 4,20 g ✓.

:::

::: piege
**Erreur : lire la masse molaire comme la masse d'une seule entité.** On le fait parce que M s'écrit avec des grammes et que la formule décrit une seule entité NaHCO₃. Or 84 g est la masse de 6,02·10²³ entités : une seule pèse 84 / 6,02·10²³ ≈ 1,40·10⁻²² g. Avec la mauvaise lecture, les 4,20 g du sachet contiendraient « 0,05 entité », ce qui n'a aucun sens : ils contiennent 5,00·10⁻² mol d'entités.
:::

::: methode
**Déterminer n par pesée.**

1. Écrire la formule et calculer M en additionnant les masses molaires atomiques, chacune multipliée par son indice.
2. Exprimer la masse en grammes (mg ÷ 1 000 ; kg × 1 000).
3. Calculer n = m / M.

Cas limite : la masse molaire d'un sel hydraté compte son eau de cristallisation, M(CaCl₂,6H₂O) = 111 + 6 × 18 = 219 g·mol⁻¹. On trouve l'entier x d'un hydrate CaCl₂,xH₂O en divisant la quantité d'eau par la quantité de sel : 2,19 g de cristaux qui laissent 1,11 g de sel anhydre après chauffage contenaient 1,08 g d'eau, soit n(eau) = 1,08 / 18 = 6,00·10⁻² mol pour n(CaCl₂) = 1,11 / 111 = 1,00·10⁻² mol, d'où x = 6 (valeurs d'illustration).
:::

::: verifie À toi : un engrais azoté
L'urée CO(NH₂)₂ est un engrais. Quelle quantité de matière contient un échantillon de 1,50 g ? (H = 1 ; C = 12 ; N = 14 ; O = 16 g·mol⁻¹)

---

La parenthèse est comptée deux fois : M = 12 + 16 + 2 × (14 + 2 × 1) = 60 g·mol⁻¹. Alors n = m / M = 1,50 / 60 = 2,50·10⁻² mol.
:::

::: retenir
La pesée donne la quantité de matière : n = m / M, avec m en g, M en g·mol⁻¹ (masse d'une mole d'entités) et n en mol.
:::

## 🎈 Le volume d'un gaz : n = V / V_M

Dans un tube à essais retourné sur une cuve à eau, un élève recueille 180 mL de dihydrogène à 20 °C sous 1,013·10⁵ Pa. Peser un gaz aussi léger est délicat ; mesurer son volume, sur les graduations du tube, est facile.
Quelle quantité de dihydrogène a-t-il recueillie ?

::: definition
**Volume molaire** — Le volume molaire V_M d'une espèce chimique est le volume occupé par une mole de cette espèce ; il s'exprime en L·mol⁻¹. Pour un gaz, il dépend de la température et de la pression, mais pas de la nature du gaz.
Pour un échantillon gazeux de volume V (en L), mesuré à la même température et sous la même pression que V_M :
$$ n = V / V_M $$
:::

| Conditions de la mesure                       | V_M d'un gaz |
| --------------------------------------------- | ------------ |
| 20 °C, sous 1,013·10⁵ Pa                      | 24,0 L·mol⁻¹ |
| conditions normales : 0 °C, sous 1,013·10⁵ Pa | 22,4 L·mol⁻¹ |

Le tableau associe à chaque jeu de conditions sa valeur de V_M : on choisit la ligne qui correspond aux conditions où V a été mesuré.

::: exemple Le dihydrogène du tube
Données : V = 180 mL à 20 °C sous 1,013·10⁵ Pa ; V_M = 24,0 L·mol⁻¹ dans ces conditions.

1. V = 180 mL = 0,180 L, car V_M est donné en litres par mole.
2. Le gaz et V_M sont pris à la même température et sous la même pression, donc la division est permise.
3. n = V / V_M = 0,180 / 24,0 = 7,50·10⁻³ mol, car chaque mole occupe 24,0 L.

:::

::: piege
**Erreur : prendre 22,4 L·mol⁻¹ quelles que soient les conditions.** On le fait parce que cette valeur est la plus citée. Ici, 0,180 / 22,4 ≈ 8,04·10⁻³ mol est faux de 7 % : 22,4 L·mol⁻¹ ne vaut qu'à 0 °C sous 1,013·10⁵ Pa. La mesure a été faite à 20 °C, où V_M = 24,0 L·mol⁻¹, d'où n = 7,50·10⁻³ mol.
:::

::: propriete
**Quantité de matière d'un gaz.** Dans les mêmes conditions de température et de pression, une mole de n'importe quel gaz occupe le même volume V_M : deux flacons de même volume, remplis de deux gaz différents pris dans les mêmes conditions, renferment la même quantité de matière (mais pas la même masse).
Cas limites : pour trouver un volume, on écrit V = n · V_M ; 8,8 g de dioxyde de carbone (M = 44 g·mol⁻¹) font 0,200 mol, qui occupent 0,200 × 24,0 = 4,80 L à 20 °C, mais 0,200 × 22,4 = 4,48 L à 0 °C. Un volume en cm³ se convertit en litres avant de diviser (1 L = 1 000 cm³).
:::

::: verifie À toi : le méthane d'une seringue
Une seringue contient 360 cm³ de méthane à 20 °C sous 1,013·10⁵ Pa (V_M = 24,0 L·mol⁻¹). Quelle quantité de méthane contient-elle ?

---

On convertit d'abord : 360 cm³ = 0,360 L. Les conditions sont celles où V_M = 24,0 L·mol⁻¹, donc n = 0,360 / 24,0 = 1,50·10⁻² mol.
:::

::: retenir
Pour un gaz, n = V / V_M, avec V et V_M mesurés à la même température et sous la même pression : 24,0 L·mol⁻¹ à 20 °C, 22,4 L·mol⁻¹ à 0 °C, sous 1,013·10⁵ Pa.
:::

## 💧 La masse volumique et la densité : n = ρ · V / M

Un flacon d'acétate d'éthyle, le solvant des dissolvants à ongles, porte la mention « d = 0,90 ». On en prélève 100 mL à l'éprouvette graduée. Pour un liquide, on lit plus volontiers un volume qu'une masse.
Quelle quantité d'acétate d'éthyle, de formule C₄H₈O₂, ces 100 mL contiennent-ils ?

::: definition
**Masse volumique et densité** — La masse volumique ρ d'une espèce est le quotient de la masse m d'un échantillon par le volume V qu'il occupe : ρ = m / V. La densité d d'une espèce par rapport à l'eau est le quotient de sa masse volumique par celle de l'eau : d = ρ / ρ_eau. C'est un nombre sans unité.
Pour un liquide ou un solide, on passe du volume à la masse, puis à n :
$$ n = ρ · V / M = ρ_eau · d · V / M $$
:::

| Volume V exprimé en  | ρ_eau à prendre (calcul courant) |
| -------------------- | -------------------------------- |
| litres (L)           | 1 000 g·L⁻¹                      |
| cm³, c'est-à-dire mL | 1 g·cm⁻³                         |

Le tableau associe une unité de volume à une valeur de ρ_eau : avec V en litres, la densité 0,90 devient ρ = 1 000 × 0,90 = 900 g·L⁻¹, une masse par litre.

::: exemple Les 100 mL d'acétate d'éthyle
Données : d = 0,90 ; V = 100 mL ; H = 1 ; C = 12 ; O = 16 g·mol⁻¹.

1. M(C₄H₈O₂) = 4 × 12 + 8 × 1 + 2 × 16 = 88 g·mol⁻¹, d'après les indices de la formule.
2. V = 100 mL = 0,100 L, donc on prend ρ_eau = 1 000 g·L⁻¹ et ρ = ρ_eau · d = 900 g·L⁻¹.
3. m = ρ · V = 900 × 0,100 = 90,0 g, car ρ est la masse d'un litre.
4. n = m / M = 90,0 / 88 ≈ 1,02 mol, car on revient à la relation de la pesée.

:::

::: piege
**Erreur : multiplier directement la densité par le volume.** On le fait parce que d ressemble à une masse volumique. Écrire n = 0,90 × 0,100 / 88 ≈ 1,02·10⁻³ mol revient à attribuer 0,09 g à 100 mL de liquide. Il manque ρ_eau : la densité n'a pas d'unité, c'est ρ = ρ_eau · d = 900 g·L⁻¹ qui donne la masse, et n ≈ 1,02 mol.
:::

> ⚠️ Le volume molaire ne sert pas ici : diviser 0,100 L par 24,0 L·mol⁻¹ donnerait 4,17·10⁻³ mol, alors qu'une mole de liquide occupe quelques dizaines de millilitres, pas 24 L. La relation n = V / V_M est réservée aux gaz.

::: propriete
**Quantité de matière d'un liquide ou d'un solide.** n = ρ · V / M, avec ρ en g·L⁻¹ et V en L, ou ρ en g·cm⁻³ et V en cm³ ; et ρ = ρ_eau · d.
Cas limites : un solide se traite de la même façon : 10,0 cm³ d'aluminium (ρ = 2,70 g·cm⁻³ ; M = 27 g·mol⁻¹) pèsent 27,0 g, soit 1,00 mol. La masse volumique varie peu avec la température ; elle diminue en général quand la température augmente, mais l'eau liquide fait exception entre 0 °C et 4 °C : ρ_eau vaut 0,99987 g·cm⁻³ à 0 °C, 1,00000 g·cm⁻³ à 4 °C et 0,99823 g·cm⁻³ à 20 °C. Prendre 1 g·cm⁻³ suffit pour un calcul sans grande précision.
:::

::: verifie À toi : quelques millilitres de mercure
Quelle quantité de matière contiennent 5,0 mL de mercure liquide (d = 13,6 ; M = 200,6 g·mol⁻¹) ?

---

Avec V en mL, on prend ρ_eau = 1 g·cm⁻³ : ρ = 13,6 g·cm⁻³, donc m = 13,6 × 5,0 = 68,0 g. Alors n = m / M = 68,0 / 200,6 ≈ 0,339 mol.
:::

::: retenir
Pour un liquide ou un solide, n = ρ · V / M = ρ_eau · d · V / M ; la densité est sans unité, et ρ_eau vaut 1 000 g·L⁻¹ ou 1 g·cm⁻³ selon l'unité de V.
:::

## 🏷️ Le pourcentage massique : de l'étiquette à la concentration

L'étiquette d'un flacon d'acide chlorhydrique commercial indique : « HCl 37 % ; d = 1,19 ». Le 37 % est un pourcentage en masse : il parle de grammes de chlorure d'hydrogène dans 100 g de solution, pas dans un litre.
Quelle est la concentration molaire du chlorure d'hydrogène dans ce flacon ?

::: definition
**Pourcentage massique** — Le pourcentage massique %X d'un constituant X dans un mélange est le quotient de la masse m_X de ce constituant par la masse m du mélange : %X = m_X / m (37 % s'écrit 0,37 dans les calculs). C'est le pourcentage massique déjà calculé aux chapitres 1 et 2 à partir d'une masse dosée, avec la même écriture %X = m_X / m.
Pour une solution de masse volumique ρ_sln (en g·L⁻¹), la concentration molaire de X (de masse molaire M_X) est :
$$ C_X = %X · ρ_sln / M_X $$
:::

| Pour 1 L de solution | Calcul       | Résultat |
| -------------------- | ------------ | -------- |
| masse de la solution | 1 000 × 1,19 | 1 190 g  |
| masse de HCl (37 %)  | 0,37 × 1 190 | 440 g    |
| masse d'eau (63 %)   | 0,63 × 1 190 | 750 g    |

Le tableau découpe un litre de solution : sa masse vient de ρ_sln, la part de HCl vient du pourcentage, et la masse de HCl par litre, divisée par M_X, est la concentration C_X.

::: exemple La concentration de l'acide commercial
Données : %HCl = 37 % ; d = 1,19 ; M(HCl) = 36,5 g·mol⁻¹.

1. ρ_sln = ρ_eau · d = 1 000 × 1,19 = 1 190 g·L⁻¹, donc un litre de solution pèse 1 190 g.
2. m(HCl) = 0,37 × 1 190 ≈ 440 g, car le pourcentage s'applique à la masse de la solution.
3. n(HCl) = 440 / 36,5 ≈ 12,1 mol dans ce litre, par la relation de la pesée.
4. C = 12,1 mol·L⁻¹, ce que donne aussi directement C_X = 0,37 × 1 190 / 36,5 ✓.

:::

::: piege
**Erreur : compter 1 000 g pour un litre de solution.** On le fait parce qu'un litre d'eau pèse 1 000 g. Le calcul 0,37 × 1 000 / 36,5 ≈ 10,1 mol·L⁻¹ oublie que la solution est plus dense que l'eau. Un litre de cet acide pèse 1 190 g, et la concentration est 12,1 mol·L⁻¹.
:::

::: propriete
**Concentration d'un constituant à partir de son pourcentage massique.** C_X = %X · ρ_sln / M_X, avec %X sous forme décimale, ρ_sln en g·L⁻¹ et M_X en g·mol⁻¹. La même relation sert pour chaque constituant du mélange, le solvant compris.
Cas limites : dans l'acide précédent, l'eau (63 %) a pour concentration 0,63 × 1 190 / 18 ≈ 41,7 mol·L⁻¹ ; l'eau pure en a 1 000 / 18 ≈ 55,6 mol·L⁻¹. Un pourcentage **en volume** se lit autrement : un alcool à 70 % en volume contient 70 mL d'éthanol dans 100 mL de solution ; avec d(éthanol) = 0,79, ces 70 mL pèsent 0,79 × 70 = 55,3 g, soit 55,3 / 46 ≈ 1,20 mol.
:::

::: verifie À toi : l'acide nitrique du laboratoire
Une étiquette indique : « HNO₃ 52,5 % ; d = 1,33 ; M = 63,0 g·mol⁻¹ ». Quelle est la concentration molaire de l'acide nitrique ?

---

Un litre de solution pèse 1 000 × 1,33 = 1 330 g, dont 0,525 × 1 330 ≈ 698 g d'acide nitrique. Donc C = 698 / 63,0 ≈ 11,1 mol·L⁻¹ : le pourcentage s'applique à la masse de la solution, calculée avec sa densité.
:::

::: retenir
Le pourcentage massique s'applique à la masse de la solution : C_X = %X · ρ_sln / M_X, avec ρ_sln = 1 000 · d en g·L⁻¹.
:::

## 🧪 La concentration molaire : n = C · V

Un professeur veut préparer 200 mL d'une solution de sulfate de cuivre CuSO₄ à 0,050 mol·L⁻¹ pour une séance de travaux pratiques. Il dispose de sulfate de cuivre anhydre et d'une balance.
Quelle masse de sulfate de cuivre doit-il peser ?

::: definition
**Concentration molaire** — La concentration molaire C d'un soluté A est le quotient de la quantité de matière de A dissoute par le volume V de la solution : C = n / V, en mol·L⁻¹.
La **concentration massique** C_m = m / V, en g·L⁻¹, se relie à C par la masse molaire : C_m = C · M.
$$ n = C · V $$
:::

::: exemple La solution de sulfate de cuivre
Données : C = 0,050 mol·L⁻¹ ; V = 200 mL ; M(CuSO₄) = 159,6 g·mol⁻¹.

1. V = 200 mL = 0,200 L, car C est donnée par litre.
2. n = C · V = 0,050 × 0,200 = 1,00·10⁻² mol, car la solution doit contenir autant de soluté.
3. m = n · M = 1,00·10⁻² × 159,6 ≈ 1,60 g, la masse à peser, puis à dissoudre dans une fiole jaugée de 200 mL complétée à l'eau distillée.
4. Contrôle : C_m = 1,596 / 0,200 ≈ 7,98 g·L⁻¹ et C · M = 0,050 × 159,6 = 7,98 g·L⁻¹ ✓.

:::

::: piege
**Erreur : lire une concentration massique comme une concentration molaire.** On le fait parce que les deux s'écrivent « par litre ». Un flacon marqué « 8,0 g·L⁻¹ » lu comme 8,0 mol·L⁻¹ donnerait, dans 200 mL, n = 1,6 mol de sulfate de cuivre, soit plus de 250 g : impossible. La concentration molaire est 8,0 / 159,6 ≈ 0,050 mol·L⁻¹, et n = 1,00·10⁻² mol.
:::

::: propriete
**Quantité de soluté dans une solution.** n = C · V, avec C en mol·L⁻¹, V en L et n en mol ; la masse dissoute est m = n · M. Le volume V est celui de la **solution**, pas celui de l'eau versée.
Cas limites : on retrouve un volume par V = n / C ; pour apporter 2,0·10⁻³ mol de soluté avec une solution à 0,040 mol·L⁻¹, il faut V = 2,0·10⁻³ / 0,040 = 5,0·10⁻² L, soit 50 mL. Un volume en mL se convertit toujours en litres.
:::

::: verifie À toi : une solution de chlorure de sodium
Quelle masse de chlorure de sodium NaCl (M = 58,5 g·mol⁻¹) faut-il peser pour préparer 250 mL de solution à 0,20 mol·L⁻¹ ?

---

V = 0,250 L, donc n = C · V = 0,20 × 0,250 = 5,0·10⁻² mol de soluté. La masse vient de la masse molaire : m = n · M = 5,0·10⁻² × 58,5 ≈ 2,93 g.
:::

::: retenir
n = C · V, avec C en mol·L⁻¹ et V le volume de la solution en litres ; C_m = C · M relie la concentration molaire à la concentration massique en g·L⁻¹.
:::

## 🥤 La dilution : le soluté se conserve

Une solution mère de permanganate de potassium a une concentration C₀ = 2,0·10⁻² mol·L⁻¹, trop forte pour un dosage. Un technicien doit en tirer 250,0 mL d'une solution à 8,0·10⁻⁴ mol·L⁻¹, avec une pipette jaugée et une fiole jaugée.
Quel volume de solution mère doit-il prélever ?

::: definition
**Dilution** — Diluer une solution mère S₀ (concentration C₀), c'est en prélever un volume V₀ et lui ajouter du solvant pour obtenir une solution fille S de volume V et de concentration C. Le soluté prélevé se retrouve entier dans la solution fille : la quantité de soluté prélevée est égale à celle de la solution fille.
Le **facteur de dilution** est F = V / V₀ = C₀ / C : diluer F fois divise la concentration par F. (Au chapitre 1, la solution fille était notée S₁, de concentration C₁ et de volume V₁ : c'est la même relation C₀·V₀ = C·V, avec le même facteur F.)
$$ C₀ · V₀ = C · V $$
:::

| Grandeur           | Prélèvement V₀ de S₀   | Solution fille S |
| ------------------ | ---------------------- | ---------------- |
| volume             | V₀ = ?                 | V = 250,0 mL     |
| quantité de soluté | la même : 2,0·10⁻⁴ mol | 2,0·10⁻⁴ mol     |
| concentration      | 2,0·10⁻² mol·L⁻¹       | 8,0·10⁻⁴ mol·L⁻¹ |

Dans le tableau, la ligne du milieu ne change pas : c'est la conservation du soluté. La concentration est divisée par 25, donc le volume doit être multiplié par 25.

::: exemple Le prélèvement de permanganate
Données : C₀ = 2,0·10⁻² mol·L⁻¹ ; C = 8,0·10⁻⁴ mol·L⁻¹ ; V = 250,0 mL.

1. F = C₀ / C = 2,0·10⁻² / 8,0·10⁻⁴ = 25, car la concentration doit être divisée par 25.
2. V₀ = V / F = 250,0 / 25 = 10,0 mL, car le volume final est 25 fois le volume prélevé.
3. Contrôle : C₀ · V₀ = 2,0·10⁻² × 0,0100 = 2,0·10⁻⁴ mol et C · V = 8,0·10⁻⁴ × 0,2500 = 2,0·10⁻⁴ mol ✓.
4. On verse les 10,0 mL dans la fiole jaugée de 250,0 mL et l'on complète à l'eau distillée jusqu'au trait de jauge (environ 240 mL d'eau).

:::

::: piege
**Erreur : ajouter le volume de la fiole au lieu de compléter jusqu'au trait.** On le fait parce que l'énoncé parle de « 250,0 mL ». Verser 250 mL d'eau sur les 10,0 mL prélevés donne 260 mL de solution, de concentration 2,0·10⁻⁴ / 0,260 ≈ 7,7·10⁻⁴ mol·L⁻¹. Le volume V de la relation est celui de la solution fille, prélèvement compris : on complète jusqu'à 250,0 mL.
:::

> ⚠️ Une dilution ne peut que diminuer la concentration : écrire C = 25 × 2,0·10⁻² = 0,50 mol·L⁻¹, c'est multiplier par le facteur au lieu de diviser.

::: propriete
**Calculer une dilution.** C₀ · V₀ = C · V, F = V / V₀ = C₀ / C, toujours supérieur à 1 ; le volume d'eau à ajouter est V − V₀.
Cas limites : la même relation vaut à grande échelle. Des eaux usées à 1,5 g·L⁻¹ d'un polluant, qui ne doivent pas dépasser 50 mg·L⁻¹, doivent être diluées 1 500 / 50 = 30 fois : 2,0 m³ d'effluent deviennent 60 m³, il faut donc ajouter 58 m³ d'eau (valeurs d'illustration).
:::

::: verifie À toi : diviser par 40
On veut préparer 200,0 mL d'une solution 40 fois moins concentrée qu'une solution mère. Quel volume de solution mère faut-il prélever, et environ quel volume d'eau ajouter ?

---

Le facteur est F = 40, donc V₀ = V / F = 200,0 / 40 = 5,0 mL. On complète jusqu'au trait de jauge, ce qui revient à ajouter environ 200,0 − 5,0 = 195 mL d'eau : le volume final inclut le prélèvement.
:::

::: retenir
Diluer F fois conserve la quantité de soluté (C₀ · V₀ = C · V) et divise la concentration par F, avec F = V / V₀ et V le volume final de la solution fille.
:::

## 🔗 Enchaîner les relations autour d'une réaction totale

On plonge 0,654 g de zinc dans de l'acide chlorhydrique à 0,50 mol·L⁻¹. La réaction totale s'écrit : Zn + 2 H₃O⁺ → Zn²⁺ + H₂(g) + 2 H₂O. Le zinc doit disparaître entièrement et le dihydrogène est recueilli à 20 °C.
Quel volume d'acide faut-il au minimum, et quel volume de gaz obtient-on ?

::: exemple Le zinc et l'acide
Données : m(Zn) = 0,654 g ; M(Zn) = 65,4 g·mol⁻¹ ; C = 0,50 mol·L⁻¹ ; V_M = 24,0 L·mol⁻¹ à 20 °C.

1. n(Zn) = 0,654 / 65,4 = 1,00·10⁻² mol, par la pesée.
2. n(H₃O⁺) = 2 × n(Zn) = 2,00·10⁻² mol, car le coefficient 2 de H₃O⁺ face au coefficient 1 de Zn double la quantité.
3. V(acide) = n / C = 2,00·10⁻² / 0,50 = 4,0·10⁻² L = 40 mL, par n = C · V.
4. n(H₂) = n(Zn) = 1,00·10⁻² mol (coefficients 1 et 1), donc V(H₂) = 1,00·10⁻² × 24,0 = 0,240 L.

:::

::: piege
**Erreur : ignorer un coefficient de l'équation.** On le fait parce qu'on pense « une mole de zinc réagit avec une mole d'acide ». Prendre n(H₃O⁺) = 1,00·10⁻² mol donne V = 20 mL : avec ce volume, la moitié du zinc resterait au fond du bécher. Le coefficient 2 impose 2,00·10⁻² mol d'ions H₃O⁺, soit 40 mL.
:::

::: methode
**Relier des quantités par une équation.**

1. Convertir chaque donnée mesurée en quantité de matière, avec la relation qui lui correspond (m / M, V / V_M, C · V).
2. Pour une réaction totale où l'espèce A est entièrement consommée, les quantités consommées ou formées sont proportionnelles aux coefficients : n(A) / a = n(B) / b.
3. Reconvertir la quantité trouvée en masse, en volume de gaz ou en volume de solution.

Cas limite : on raisonne toujours à partir de l'espèce entièrement consommée ; l'autre réactif, en excès, n'est pas épuisé et ne fixe pas la quantité de produit.
:::

::: verifie À toi : la synthèse de l'ammoniac
Dans la réaction totale N₂(g) + 3 H₂(g) → 2 NH₃(g), le diazote est en excès et 3,6 L de dihydrogène sont entièrement consommés à 20 °C (V_M = 24,0 L·mol⁻¹). Quelle masse d'ammoniac (M = 17 g·mol⁻¹) obtient-on ?

---

n(H₂) = 3,6 / 24,0 = 0,150 mol. Les coefficients 3 et 2 donnent n(NH₃) = 2 × 0,150 / 3 = 0,100 mol, d'où m = 0,100 × 17 = 1,70 g.
:::

::: retenir
Pour une réaction totale, on convertit les mesures en moles, on applique les coefficients à partir de l'espèce entièrement consommée, puis on reconvertit.
:::

> 🏆 Tu sais maintenant transformer une pesée, un volume, une étiquette ou une dilution en moles. Au prochain chapitre, la conductance d'une solution te donnera une autre façon de lire une concentration, sans dosage.
