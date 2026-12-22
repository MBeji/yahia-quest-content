# ⚖️ Loi d'action de masse — conditions d'évolution spontanée

> 💡 «Un seul nombre suffit à dire de quel côté un système va pencher.»

Un tube contient à la fois un acide, un alcool, un ester et de l'eau, avec un catalyseur, à 80 °C. Qui est réactif, qui est produit ? Le mélange évolue-t-il, et dans quel sens, sans que l'on fasse l'expérience ? Huit notions répondent : la fonction des concentrations Π, l'eau solvant, le calcul de Π, la loi d'action de masse, les constantes de réactions liées, la taille de K, le sens d'évolution et la composition à l'équilibre. On suppose acquis l'avancement, le taux d'avancement final et l'équilibre dynamique (chapitre 1).

## 🧮 La fonction des concentrations Π

Dans un erlenmeyer, on réunit de l'acide éthanoïque, de l'éthanol, de l'éthanoate d'éthyle et de l'eau, avec un peu d'acide sulfurique. Les quatre entités sont là dès le départ : aucune n'est seulement « réactif » ou seulement « produit ».
Comment résumer cette composition par un seul nombre ?

::: definition
**Fonction des concentrations Π** — Pour l'équation a A + b B ⇄ c C + d D, les entités étant dissoutes dans une seule phase liquide : Π = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ). Les entités écrites à droite sont au numérateur, celles écrites à gauche au dénominateur, et chaque coefficient devient un exposant. Π est sans dimension : [X] désigne la valeur numérique de la concentration en mol·L⁻¹.
:::

| équation                          | numérateur         | dénominateur      |
| --------------------------------- | ------------------ | ----------------- |
| CH₃CO₂H + C₂H₅OH ⇄ ester + H₂O    | [ester][H₂O]       | [CH₃CO₂H][C₂H₅OH] |
| S₂O₈²⁻ + 2 I⁻ ⇄ 2 SO₄²⁻ + I₂     | [SO₄²⁻]²[I₂]       | [S₂O₈²⁻][I⁻]²     |

Chaque ligne du tableau range les entités selon leur côté dans l'équation.

::: exemple Écrire Π pour l'oxydation des ions iodure

1. On lit l'équation S₂O₈²⁻ + 2 I⁻ ⇄ 2 SO₄²⁻ + I₂ : à droite, SO₄²⁻ (coefficient 2) et I₂ (coefficient 1), qui vont au numérateur.
2. À gauche, S₂O₈²⁻ (coefficient 1) et I⁻ (coefficient 2), qui vont au dénominateur.
3. Chaque coefficient devient un exposant, car deux ions apportent deux facteurs : Π = [SO₄²⁻]²[I₂] / ([S₂O₈²⁻][I⁻]²).

:::

::: piege
**Erreur : écrire le coefficient en facteur.** On écrit 2[I⁻] au lieu de [I⁻]². C'est tentant, car le 2 est devant le symbole dans l'équation. Mais il compte des entités, et chacune apporte un facteur : pour [I⁻] = 0,10 mol·L⁻¹, [I⁻]² vaut 0,010, pas 0,20.
:::

::: propriete
**Π dépend de l'écriture** — Changer le sens d'écriture de l'équation échange numérateur et dénominateur.
Cas limite : pour l'hydrolyse de l'ester, la fonction est l'inverse de celle de l'estérification, pour la même composition.
:::

::: verifie À toi : un complexe de l'argent
Écrire Π pour Ag⁺ + 2 CN⁻ ⇄ Ag(CN)₂⁻.

---

Π = [Ag(CN)₂⁻] / ([Ag⁺][CN⁻]²) : le produit au numérateur, les deux réactifs au dénominateur, avec l'exposant 2 pour CN⁻.
:::

::: retenir
Π : entités de droite au numérateur, de gauche au dénominateur, coefficients en exposants, pas d'unité.
:::

## 💧 L'eau solvant : la fonction usuelle

L'eau s'ionise très peu : 2 H₂O ⇄ H₃O⁺ + OH⁻. La règle précédente donne Π = [H₃O⁺][OH⁻] / [H₂O]².
La concentration de l'eau mérite-t-elle d'être écrite ?

::: definition
**Fonction usuelle des concentrations** — Dans une solution aqueuse diluée, l'eau est le solvant : sa concentration est constante à température constante et on ne l'écrit pas. La fonction obtenue reste notée Π. Pour l'ionisation de l'eau, Π = [H₃O⁺][OH⁻].
:::

::: exemple Calculer [H₂O] dans l'eau pure à 25 °C

1. Par définition [H₂O] = n/V, et n = m/M : on obtient [H₂O] = ρ/M, où ρ est la masse volumique.
2. ρ = 997,1 g·L⁻¹ et M = 18,015 g·mol⁻¹, d'où [H₂O] = 997,1/18,015 = 55,35 mol·L⁻¹.
3. Dans une solution diluée, l'eau consommée ou formée est négligeable devant cette valeur : [H₂O] reste voisine de 55,35, car le solvant est en très grand excès.

:::

| équation en solution aqueuse diluée | fonction usuelle Π         |
| ----------------------------------- | -------------------------- |
| CH₃CO₂H + H₂O ⇄ H₃O⁺ + CH₃CO₂⁻      | [H₃O⁺][CH₃CO₂⁻] / [CH₃CO₂H] |
| NH₃ + H₂O ⇄ NH₄⁺ + OH⁻              | [NH₄⁺][OH⁻] / [NH₃]        |

Dans le tableau, H₂O a disparu des deux expressions, car elle est le solvant.

::: piege
**Erreur : supprimer l'eau de l'estérification.** C'est tentant, puisqu'on vient de l'enlever. Mais dans un mélange d'acide, d'alcool, d'ester et d'eau, l'eau n'est pas le solvant : sa quantité varie avec x, donc [H₂O] figure dans Π.
:::

::: propriete
**Quand l'eau sort de Π** — Elle n'est omise que lorsqu'elle est le solvant d'une solution aqueuse diluée.
Cas limite : dans 2 H₂O ⇄ H₃O⁺ + OH⁻, l'eau est à la fois réactif et solvant ; la convention la retire.
:::

::: verifie À toi : les ions carbonate
Écrire la fonction usuelle de CO₃²⁻ + H₂O ⇄ HCO₃⁻ + OH⁻ en solution aqueuse diluée.

---

Π = [HCO₃⁻][OH⁻] / [CO₃²⁻] : l'eau, solvant, n'apparaît pas.
:::

::: retenir
Solution aqueuse diluée : [H₂O] ≈ 55 mol·L⁻¹ constante, absente de Π ; en milieu non solvant (estérification), [H₂O] reste.
:::

## 🔢 Calculer Π à partir de la composition

Dans le laboratoire, on connaît surtout des quantités de matière et des volumes, rarement des concentrations toutes prêtes.
Peut-on obtenir Π à partir de là, à n'importe quelle date ?

::: definition
**Concentration dans un système homogène** — [X] = n(X)/V, où V est le volume de tout le système. Après un mélange de solutions, V est la somme des volumes versés, et n(X) = c·V_versé avant toute réaction.
:::

| (mol)              | acide          | alcool          | ester | eau |
| ------------------ | -------------- | --------------- | ----- | --- |
| état initial       | n(acide)₀      | n(alcool)₀      | 0     | 0   |
| état intermédiaire | n(acide)₀ − x  | n(alcool)₀ − x  | x     | x   |

::: exemple Π de l'estérification en fonction de x

1. Π = (n(ester)/V × n(eau)/V) / (n(acide)/V × n(alcool)/V).
2. V se simplifie, car il y a deux facteurs 1/V en haut et deux en bas.
3. Avec le tableau : Π = x² / ((n(acide)₀ − x)(n(alcool)₀ − x)).
4. À x = 0, Π = 0 ; quand x grandit, le numérateur monte et le dénominateur baisse, donc Π augmente.

:::

La figure suivante donne Π calculée pour le mélange équimolaire de 17,3 mmol, avec les avancements relevés par le manuel.

::: figure Π part de 0 et monte, puis reste sur un palier voisin de 3,9 à partir de 60 min
<svg viewBox="0 0 340 236"><title>Π au cours du temps pour le mélange équimolaire</title><line x1="120.0" y1="30.0" x2="120.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><line x1="186.0" y1="30.0" x2="186.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><line x1="252.0" y1="30.0" x2="252.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><line x1="318.0" y1="30.0" x2="318.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="158.0" x2="318.0" y2="158.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="126.0" x2="318.0" y2="126.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="94.0" x2="318.0" y2="94.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="62.0" x2="318.0" y2="62.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="30.0" x2="318.0" y2="30.0" stroke="#e2e8f0" stroke-width="1"/><line x1="54.0" y1="190.0" x2="326.0" y2="190.0" stroke="#0f172a" stroke-width="1.6"/><line x1="54.0" y1="190.0" x2="54.0" y2="20.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="332,190 324,186 324,194" fill="#0f172a"/><polygon points="54,16 50,24 58,24" fill="#0f172a"/><text x="54.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="48.0" y="194.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="120.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="186.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="252.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="318.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><text x="48.0" y="162.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="48.0" y="130.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="48.0" y="98.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="48.0" y="66.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="48.0" y="34.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="334.0" y="222.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (min)</text><text x="62.0" y="14.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Π</text><line x1="54.0" y1="64.2" x2="318.0" y2="64.2" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="6 4"/><text x="100.0" y="58.2" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">palier 3,9</text><polyline points="54.0,190.0 70.5,189.1 87.0,185.8 103.5,181.0 120.0,172.1 136.5,164.0 153.0,150.6 186.0,124.0 219.0,97.2 252.0,64.2 285.0,64.2 318.0,64.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="54.0" cy="190.0" r="3.2" fill="#0f6e56"/><circle cx="70.5" cy="189.1" r="3.2" fill="#0f6e56"/><circle cx="87.0" cy="185.8" r="3.2" fill="#0f6e56"/><circle cx="103.5" cy="181.0" r="3.2" fill="#0f6e56"/><circle cx="120.0" cy="172.1" r="3.2" fill="#0f6e56"/><circle cx="136.5" cy="164.0" r="3.2" fill="#0f6e56"/><circle cx="153.0" cy="150.6" r="3.2" fill="#0f6e56"/><circle cx="186.0" cy="124.0" r="3.2" fill="#0f6e56"/><circle cx="219.0" cy="97.2" r="3.2" fill="#0f6e56"/><circle cx="252.0" cy="64.2" r="3.2" fill="#0f6e56"/><circle cx="285.0" cy="64.2" r="3.2" fill="#0f6e56"/><circle cx="318.0" cy="64.2" r="3.2" fill="#0f6e56"/></svg>
:::

Chaque point vert vaut x²/(17,3 − x)² à la date lue, et la ligne pointillée marque le palier.

::: piege
**Erreur : garder les quantités de matière quand V ne se simplifie pas.** Pour Fe³⁺ + SCN⁻ ⇄ Fe(SCN)²⁺, il reste un facteur V : il faut diviser chaque quantité par V. C'est tentant de l'oublier après l'estérification, où V disparaît.
:::

::: propriete
**Quand V se simplifie** — Si la somme des coefficients est la même à gauche et à droite, Π se calcule avec les quantités de matière.
Cas limite : sans produit, Π = 0 ; si un réactif est absent et que tous les produits sont présents, le dénominateur est nul et Π est infiniment grande. Π va donc de 0 à l'infini.
:::

::: verifie À toi : un échange de proton
HF + NH₃ ⇄ F⁻ + NH₄⁺ : n(HF) = 2,0, n(NH₃) = 4,0, n(F⁻) = 8,0 et n(NH₄⁺) = 6,0 mmol. Que vaut Π ?

---

Deux coefficients de chaque côté : V se simplifie. Π = (8,0 × 6,0) / (2,0 × 4,0) = 6,0.
:::

::: retenir
[X] = n(X)/V ; si les sommes des coefficients sont égales, V disparaît et les quantités suffisent.
:::

## 📏 La loi d'action de masse

On chauffe à 80 °C trois systèmes très différents : un mélange équimolaire d'acide et d'alcool, un mélange avec un excès d'alcool, et un mélange d'ester et d'eau. À la fin, plus rien ne change.
Les trois compositions diffèrent ; que valent les trois fonctions Π ?

::: definition
**Loi d'action de masse** — Pour un système en équilibre, la fonction des concentrations prend une valeur constante, la constante d'équilibre K, qui ne dépend que de la température : Π_éq = K. Elle ne dépend pas de la composition initiale.
:::

| au départ (mmol)        | à la fin : acide ; alcool ; ester ; eau | Π à l'équilibre |
| ----------------------- | --------------------------------------- | --------------- |
| 17,3 acide + 17,3 alcool | 5,8 ; 5,8 ; 11,5 ; 11,5                 | 3,9             |
| 8,3 acide + 16,7 alcool  | 1,25 ; 9,65 ; 7,05 ; 7,05               | 4,1             |
| 10 ester + 10 eau        | 3,3 ; 3,3 ; 6,7 ; 6,7                   | 4,1             |

Les trois dernières valeurs sont voisines de 4, alors que les quantités n'ont rien en commun.

::: exemple Lire K dans le tableau

1. Première ligne : Π = 11,5² / 5,8² = 3,9, car V se simplifie.
2. Deuxième ligne : Π = 7,05² / (1,25 × 9,65) = 4,1.
3. Troisième ligne : Π = 6,7² / 3,3² = 4,1.
4. On retient K ≈ 4 à 80 °C : les écarts viennent des mesures (réactifs pas absolument purs, eau apportée par le catalyseur).

:::

::: piege
**Erreur : écrire Π = K à tout instant.** C'est tentant, car les deux s'écrivent avec les mêmes concentrations. Mais au début du premier mélange Π = 0 : l'égalité n'est vraie qu'à l'équilibre dynamique.
:::

::: propriete
**Portée de la loi** — La loi d'action de masse est expérimentale ; elle porte sur les concentrations molaires, jamais sur les masses, malgré son nom. À température donnée, K est unique pour une équation écrite.
Cas limite : un système peut sembler immobile sans être à l'équilibre dynamique si la réaction est bloquée ; ce cas est hors programme.
:::

::: verifie À toi : encore une composition d'équilibre
À 80 °C, un mélange à l'équilibre contient 0,050 mol d'acide, 0,20 mol d'alcool, 0,20 mol d'ester et 0,20 mol d'eau. Que vaut K ?

---

K = (0,20 × 0,20) / (0,050 × 0,20) = 4,0, comme pour les trois mélanges du tableau.
:::

::: retenir
À l'équilibre, Π = K ; K ne dépend que de la température, pas de la composition initiale.
:::

## 🔄 Réaction inverse et somme d'équations

L'ion Ag(NH₃)₂⁺ perd ses deux ligands en deux étapes : (1) Ag(NH₃)₂⁺ ⇄ Ag(NH₃)⁺ + NH₃ avec K₁ = 5,0·10⁻⁴, puis (2) Ag(NH₃)⁺ ⇄ Ag⁺ + NH₃ avec K₂ = 1,26·10⁻⁴, à 25 °C.
Quelle est la constante de la perte des deux ligands d'un coup, et celle de leur fixation ?

::: definition
**Constantes liées** — L'équation inverse a pour constante K' = 1/K. L'équation somme de deux équations a pour constante le produit K = K₁·K₂.
:::

::: exemple Sommer puis inverser

1. La somme de (1) et (2) donne (3) Ag(NH₃)₂⁺ ⇄ Ag⁺ + 2 NH₃, car Ag(NH₃)⁺ se simplifie.
2. Π₃ = [Ag⁺][NH₃]² / [Ag(NH₃)₂⁺] = Π₁ × Π₂ : la concentration de l'intermédiaire disparaît du produit.
3. À l'équilibre, K₃ = K₁·K₂ = 5,0·10⁻⁴ × 1,26·10⁻⁴ = 6,3·10⁻⁸.
4. La fixation Ag⁺ + 2 NH₃ ⇄ Ag(NH₃)₂⁺ est l'inverse : K₃' = 1/K₃ = 1,6·10⁷.

:::

| opération sur les équations | opération sur les constantes |
| --------------------------- | ---------------------------- |
| on inverse                  | on prend l'inverse           |
| on additionne               | on multiplie                 |

Le tableau résume : on ne fait jamais une somme de constantes.

::: piege
**Erreur : additionner les constantes.** K₁ + K₂ = 6,3·10⁻⁴ serait faux. C'est tentant puisqu'on additionne les équations, mais ce sont les fonctions Π qui se multiplient.
:::

::: propriete
**Soustraire une équation** — Soustraire une équation revient à additionner son inverse : on divise par sa constante.
Cas limite : ces relations supposent les mêmes conditions de température pour toutes les constantes.
:::

::: verifie À toi : deux étapes
Avec des valeurs d'illustration : Ag⁺ + Cl⁻ ⇄ AgCl (K₁ = 2,0·10³) et AgCl + Cl⁻ ⇄ AgCl₂⁻ (K₂ = 1,25·10²), AgCl étant ici dissous. Constante de Ag⁺ + 2 Cl⁻ ⇄ AgCl₂⁻ ?

---

C'est la somme : K = 2,0·10³ × 1,25·10² = 2,5·10⁵.
:::

::: retenir
Inverse : 1/K. Somme : K₁·K₂. Différence : K₁/K₂.
:::

## 🎚️ Ce que dit la taille de K

Au choix, une équation a K = 4, une autre K = 7,7·10³⁶, et une troisième K = 1,6·10⁻⁵.
Sans calculer, que peut-on dire de la composition finale ?

::: definition
**Réaction pratiquement totale** — Si K est très grande (supérieure à 10⁴), la réaction est pratiquement totale et son taux d'avancement final est pratiquement égal à 1. Si K est faible (inférieure à 10⁴), elle est limitée.
:::

| équation (25 °C)                   | K        |
| ---------------------------------- | -------- |
| estérification (alcool primaire)   | 4        |
| Fe³⁺ + SCN⁻ ⇄ Fe(SCN)²⁺            | 1,25·10² |
| Ag⁺ + 2 Cl⁻ ⇄ AgCl₂⁻              | 2,5·10⁵  |
| Fe²⁺ + 6 CN⁻ ⇄ Fe(CN)₆⁴⁻           | 7,7·10³⁶ |

Le tableau se lit du haut vers le bas : K grandit, la réaction va de plus en plus loin.

::: exemple Comparer deux cas

1. Pour 2 Fe³⁺ + 2 I⁻ ⇄ I₂ + 2 Fe²⁺, K = 1,0·10⁸ : le numérateur de Π est beaucoup plus grand que le dénominateur à l'équilibre, donc au moins un réactif est presque épuisé.
2. Pour CH₃CO₂H + H₂O ⇄ CH₃CO₂⁻ + H₃O⁺, K = 1,6·10⁻⁵ : le numérateur est très petit devant le dénominateur.
3. La première réaction est pratiquement totale, la seconde très limitée.

:::

::: piege
**Erreur : confondre grande constante et réaction rapide.** C'est tentant, car « grand » évoque « vite ». K décrit la composition à l'équilibre et ne contient aucune durée.
:::

::: propriete
**Lire K** — K > 10⁴ : on traite la réaction comme totale pour trouver la composition, puis on revient à K pour le réactif presque disparu.
Cas limite : 10⁴ est un repère commode, pas une frontière brutale.
:::

::: verifie À toi : deux constantes
L'une vaut 7,7·10³⁶, l'autre 1,6·10⁻⁵ : laquelle donne une réaction pratiquement totale ?

---

La première, car elle dépasse 10⁴ ; la seconde est bien plus petite, la réaction est limitée.
:::

::: retenir
K > 10⁴ : pratiquement totale (τ_f ≈ 1) ; sinon limitée. K ne dit rien de la vitesse.
:::

## 🧭 Prévoir le sens d'évolution

Un mélange contient 1 mol d'acide éthanoïque, 2 mol d'éthanol, 3 mol d'éthanoate d'éthyle et 4 mol d'eau, avec K = 4.
Estérification ou hydrolyse : laquelle va-t-on observer ?

::: definition
**Évolution spontanée** — La réaction possible spontanément est celle qui rapproche Π de K. Π < K : la réaction directe. Π > K : la réaction inverse. Π = K : équilibre dynamique, aucune transformation à notre échelle.
:::

::: figure La flèche verte fait grandir Π, l'orange la fait diminuer : les deux visent K
<svg viewBox="0 0 340 150"><title>Sens d’évolution selon la position de Π par rapport à K</title><line x1="20.0" y1="80.0" x2="318.0" y2="80.0" stroke="#0f172a" stroke-width="2"/><polygon points="330,80 320,75 320,85" fill="#0f172a"/><line x1="20.0" y1="72.0" x2="20.0" y2="88.0" stroke="#0f172a" stroke-width="2"/><text x="20.0" y="104.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="324.0" y="104.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Π</text><line x1="170.0" y1="62.0" x2="170.0" y2="98.0" stroke="#0f172a" stroke-width="2.5"/><text x="170.0" y="116.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Π = K</text><text x="170.0" y="132.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">équilibre dynamique</text><line x1="40.0" y1="52.0" x2="140.0" y2="52.0" stroke="#0f6e56" stroke-width="3"/><polygon points="152,52 138,46 138,58" fill="#0f6e56"/><line x1="300.0" y1="52.0" x2="200.0" y2="52.0" stroke="#c2410c" stroke-width="3"/><polygon points="188,52 202,46 202,58" fill="#c2410c"/><text x="92.0" y="20.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Π &lt; K</text><text x="92.0" y="36.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">réaction directe</text><text x="246.0" y="20.0" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Π &gt; K</text><text x="246.0" y="36.0" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">réaction inverse</text></svg>
:::

Sur l'axe, la position de Π par rapport au repère K indique le sens.

::: exemple Trois jeux de concentrations

1. Mélange de départ : Π = (3 × 4) / (1 × 2) = 6 > 4, la réaction inverse (hydrolyse) est possible spontanément.
2. HF + C₂O₄²⁻ ⇄ F⁻ + HC₂O₄⁻, K ≈ 10. Avec [HF] = 0,01, [F⁻] = 0,2, [HC₂O₄⁻] = 0,05 et [C₂O₄²⁻] = 0,02, Π = 50 > K : HC₂O₄⁻ réagit avec F⁻.
3. Avec [HF] = 0,02, [C₂O₄²⁻] = 0,05, [F⁻] = 0,005 et [HC₂O₄⁻] = 0,001, Π = 0,005 < K : HF réagit avec C₂O₄²⁻.
4. 2 Fe³⁺ + 2 I⁻ ⇄ I₂ + 2 Fe²⁺ avec [Fe²⁺] = 10⁻³, [I⁻] = 0,2, [I₂] = 10⁻⁴ et [Fe³⁺] = 0,02 : Π ≈ 6·10⁻⁶ < K = 10⁸, les ions Fe³⁺ oxydent les ions iodure.

:::

::: piege
**Erreur : juger sur les quantités de produits.** « Il y a beaucoup d'ester, donc hydrolyse » : c'est tentant, mais le critère est Π face à K. Avec un gros excès d'acide et d'alcool, beaucoup d'ester peut encore laisser Π < K.
:::

::: propriete
**Après une perturbation** — Ajouter un constituant à un système en équilibre change Π tout de suite, mais pas K : la réaction qui ramène Π vers K se produit.
Cas limite : ces conditions sont nécessaires mais non suffisantes ; une réaction permise peut être si lente qu'on ne voit rien.
:::

::: verifie À toi : le sens d'un mélange
0,50 mol d'acide, 0,20 mol d'alcool, 0,50 mol d'ester et 0,40 mol d'eau, K = 4. Sens ?

---

Π = (0,50 × 0,40) / (0,50 × 0,20) = 2,0 < 4 : la réaction directe, l'estérification.
:::

::: retenir
Π < K : sens direct ; Π > K : sens inverse ; Π = K : équilibre dynamique.
:::

## 🎯 La composition à l'équilibre

Le mélange 1 / 2 / 3 / 4 mol évolue dans le sens inverse.
Où s'arrêtera-t-il exactement ?

::: methode Trouver la composition finale
1. Calculer Π au départ et la comparer à K pour connaître le sens.
2. Compter l'avancement x dans ce sens et dresser le tableau.
3. Écrire K = Π(x_f), puis résoudre (second degré).
4. Garder la racine comprise entre 0 et la quantité permise par le réactif limitant de ce sens.
:::

::: exemple Résoudre le mélange 1 / 2 / 3 / 4

1. Sens inverse : acide 1 + x, alcool 2 + x, ester 3 − x, eau 4 − x.
2. (3 − x)(4 − x) / ((1 + x)(2 + x)) = 4 conduit à 3x² + 19x − 4 = 0.
3. Les racines sont x ≈ 0,20 et x ≈ −6,54 ; la négative est rejetée, car elle contredit le sens choisi.
4. Composition : acide 1,20 ; alcool 2,20 ; ester 2,80 ; eau 3,80 mol.

:::

::: piege
**Erreur : prendre x_max pour x_f.** Avec des réactifs mélangés seuls, x_max n'est atteint que si la réaction est totale. C'est tentant par habitude, mais une réaction limitée s'arrête avant : x_f < x_max.
:::

::: propriete
**Raccourci et problème à l'envers** — Pour A + B ⇄ C + D équimolaire sans produits, K = (τ_f/(1 − τ_f))², avec τ_f = x_f/x_max. La même égalité K = Π donne aussi une quantité initiale inconnue ou la constante, quand la composition finale est connue.
Cas limite : quand K est très grande, on prend d'abord x_f = x_max puis on calcule la trace restante avec K.
:::

::: verifie À toi : un équilibre équimolaire
A + B ⇄ C + D, 0,40 mol de A et de B, K = 9. Que vaut x_f ?

---

x²/(0,40 − x)² = 9 donne x/(0,40 − x) = 3, soit x_f = 0,30 mol et τ_f = 0,75.
:::

::: retenir
Sens d'abord, tableau ensuite, K = Π(x_f), puis la seule racine physiquement possible.
:::

> 🏆 Tu sais désormais prévoir où un système va et s'il y est arrivé. Le chapitre suivant étudie ce qui peut déplacer cet équilibre.
