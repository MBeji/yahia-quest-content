# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Le correcteur ne lit pas dans ta tête : il compte les lignes que tu as écrites.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types, tirées des sujets officiels de la section Sciences de l'informatique, et montre ce qu'une copie doit contenir : les hypothèses, les étapes, la justification et la conclusion.

**Comment l'utiliser.** Prends du papier, un stylo, ta calculatrice et un chronomètre. Pour chaque section, lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. Travaille une section par séance. La grille « compte tes points » est celle du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer. « Justifier » : donner la raison (définition, théorème ou calcul). « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Calculer » : détailler le calcul jusqu'à la valeur. « Déterminer » : trouver l'objet demandé et prouver que c'est lui. « Résoudre » : trouver toutes les solutions et écrire leur ensemble. « Interpréter graphiquement » : nommer une droite ou une direction de la courbe.

**Gérer les 3 heures.** L'épreuve est notée sur 20 et dure 180 minutes. Compte 8 minutes par point imprimé : un exercice à 4 points vaut environ 32 minutes, un exercice à 6 points environ 48 minutes. Il te reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » te bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir.

## 📈 Étude de fonction : limites, tableau, solution unique, aire

Session principale 2023, exercice 4 : f(x) = (1/2)e^(2x) − x² + 1/2 sur ℝ, de courbe (C) dans un repère orthonormé (O, i⃗, j⃗). La question 1 établit que g(x) = e^(2x) − 2x est strictement positif pour tout réel x. On demande les limites de f(x) et de f(x)/x en −∞ et en +∞ avec leur interprétation graphique, puis f′(x) et le tableau de variation. On montre ensuite que (C) coupe l'axe des abscisses en un unique point d'abscisse α, avec −0,8 < α < −0,7, et l'on calcule l'aire 𝒜 entre (C), l'axe des abscisses et les droites d'équations x = 0 et x = 1. Quelle ligne justifie chaque résultat ?

::: exemple La copie modèle

1. **En −∞.** e^(2x) → 0 et −x² → −∞, donc f(x) → −∞. De plus f(x)/x = e^(2x)/(2x) − x + 1/(2x). Or e^(2x)/(2x) → 0, 1/(2x) → 0 et −x → +∞, donc f(x)/x → +∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de −∞.

_Le correcteur cherche : la limite de chaque terme, puis la phrase avec la direction et le voisinage._

2. **En +∞.** e^(2x) → +∞ et −x² → −∞ : la forme est indéterminée. Pour x > 0, je factorise par x² : f(x) = x² [(1/2)(eˣ/x)² − 1] + 1/2, car (eˣ)² = e^(2x). Or eˣ/x → +∞, donc le crochet tend vers +∞, et f(x) → +∞. De même f(x)/x = x [(1/2)(eˣ/x)² − 1] + 1/(2x) → +∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

_Le correcteur cherche : la forme indéterminée nommée, la factorisation, puis la limite de f(x)/x._

3. **Dérivée et tableau.** f est dérivable sur ℝ, comme somme de fonctions dérivables, et f′(x) = (1/2) × 2e^(2x) − 2x = e^(2x) − 2x = g(x). D'après la question 1, g(x) > 0 pour tout réel x, donc f est strictement croissante sur ℝ.

| x     | −∞  |     | +∞  |
| ----- | --- | --- | --- |
| f′(x) |     | +   |     |
| f(x)  | −∞  | ↗   | +∞  |

_Le correcteur cherche : le signe de f′ avec la question citée, la flèche et les limites aux bouts._

4. **Solution unique.** (C) coupe l'axe des abscisses là où f(x) = 0. f est continue et strictement croissante sur ℝ, et f(ℝ) = ℝ, qui contient 0. Donc l'équation f(x) = 0 admet une unique solution α. De plus f(−0,8) ≈ −0,04 < 0 et f(−0,7) ≈ 0,13 > 0, donc −0,8 < α < −0,7.

_Le correcteur cherche : « continue », « strictement », l'image qui contient 0, puis les deux signes contraires._

5. **Aire.** f est croissante et f(0) = 1, donc f(x) > 0 sur [0 ; 1]. Ainsi 𝒜 = ∫₀¹ f(x) dx = [(1/4)e^(2x) − x³/3 + x/2]₀¹ = (e²/4 − 1/3 + 1/2) − 1/4 = (e²/4 − 1/12) u.a, soit environ 1,76 u.a.

_Le correcteur cherche : le signe de f avant l'intégrale, la primitive dans le crochet, puis l'unité d'aire._

:::

::: piege
**Erreur : échanger les deux directions.** Une copie écrit : « En −∞, f(x) → −∞ et f(x)/x → +∞. La courbe (C) admet donc une branche parabolique de direction (O, i⃗) au voisinage de −∞ ». Elle tente parce que x parcourt l'axe des abscisses. Mais f(x)/x infini veut dire que l'ordonnée grandit bien plus vite que l'abscisse : la direction est (O, j⃗). C'est f(x)/x → 0, avec f(x) de limite infinie, qui donne (O, i⃗).
:::

::: methode

1. Limite : dire vers quoi tend chaque terme ; si la forme est indéterminée, factoriser.
2. Limite infinie en +∞ ou en −∞ : calculer la limite de f(x)/x, puis nommer la branche et sa direction.
3. Tableau : signe de f′ justifié, flèches, limites aux bouts.
4. Équation f(x) = 0 : continue, strictement monotone, image qui contient 0, puis deux images de signes contraires.
5. Aire : signe de f sur l'intervalle, primitive, crochet, unité d'aire.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2022, exercice 5 : f(x) = x²(1 − 2 ln x) si x > 0, et f(0) = 0. On admet que f est dérivable à droite en 0, avec f′_d(0) = 0. Déterminer les limites de f(x) et de f(x)/x en +∞ et interpréter. Montrer que f′(x) = −4x ln x pour x > 0 et dresser le tableau de variation. Calculer enfin, par une intégration par parties, l'aire 𝒜 entre la courbe (C), l'axe des abscisses et les droites x = 1 et x = √e.

---

En +∞ : ln x → +∞, donc 1 − 2 ln x → −∞. Comme x² → +∞, f(x) → −∞. De plus f(x)/x = x(1 − 2 ln x) → −∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

Pour x > 0, f′(x) = 2x(1 − 2 ln x) + x² × (−2/x) = 2x − 4x ln x − 2x = −4x ln x. Comme −4x < 0, f′(x) a le signe contraire de ln x : f′(x) > 0 sur ]0 ; 1[ et f′(x) < 0 sur ]1 ; +∞[. De plus f(1) = 1.

| x     | 0   |     | 1   |     | +∞  |
| ----- | --- | --- | --- | --- | --- |
| f′(x) | 0   | +   | 0   | −   |     |
| f(x)  | 0   | ↗   | 1   | ↘   | −∞  |

Pour x ∈ [1 ; √e], ln x ≤ 1/2, donc 1 − 2 ln x ≥ 0 et f(x) ≥ 0. Ainsi 𝒜 = ∫₁^(√e) x²(1 − 2 ln x) dx.

On pose u(x) = 1 − 2 ln x et v′(x) = x², donc u′(x) = −2/x et v(x) = x³/3. Ces fonctions sont dérivables, à dérivées continues sur [1 ; √e]. La formule donne 𝒜 = [(x³/3)(1 − 2 ln x)]₁^(√e) + ∫₁^(√e) (2/3)x² dx = (0 − 1/3) + [(2/9)x³]₁^(√e) = −1/3 + (2/9)e√e − 2/9 = ((2/9)e√e − 5/9) u.a.

**Compte tes points** (6 éléments attendus) :

- limite de f(x), facteur par facteur ;
- limite de f(x)/x, puis branche de direction (O, j⃗) ;
- f′(x) calculée et son signe donné par celui de ln x ;
- tableau avec f(0) = 0, f(1) = 1 et la limite −∞ ;
- f(x) ≥ 0 sur [1 ; √e], justifié ;
- quatre fonctions, crochet, puis la valeur de 𝒜 en u.a.

:::

::: retenir
Chaque limite se termine par une phrase sur la courbe, et chaque aire commence par un signe.
:::

## 🔁 Suite récurrente : récurrence, convergence, limite

Session principale 2021, exercice 2 : u₀ = 0 et, pour tout n ∈ ℕ, uₙ₊₁ = (3 + 5uₙ)/(5 + 3uₙ). On demande de montrer par récurrence que 0 ≤ uₙ < 1, de vérifier que uₙ₊₁ − uₙ = 3(1 − uₙ²)/(5 + 3uₙ), d'en déduire que la suite est croissante, puis convergente, et de calculer sa limite. On pose enfin vₙ = (1 − uₙ)/(1 + uₙ) et l'on exprime uₙ en fonction de n. Que faut-il écrire avant chaque « donc » ?

::: exemple La copie modèle

1. **Récurrence.** Pour n = 0 : u₀ = 0 et 0 ≤ 0 < 1, la propriété est vraie. Soit n ∈ ℕ ; je suppose que 0 ≤ uₙ < 1. Alors 3 + 5uₙ > 0 et 5 + 3uₙ > 0, donc uₙ₊₁ ≥ 0. De plus 1 − uₙ₊₁ = (5 + 3uₙ − 3 − 5uₙ)/(5 + 3uₙ) = 2(1 − uₙ)/(5 + 3uₙ) > 0, donc uₙ₊₁ < 1. Par récurrence, 0 ≤ uₙ < 1 pour tout n ∈ ℕ.

_Le correcteur cherche : le rang 0, l'hypothèse pour un n, le rang n + 1, puis « pour tout n »._

2. **Variation.** uₙ₊₁ − uₙ = (3 + 5uₙ − 5uₙ − 3uₙ²)/(5 + 3uₙ) = 3(1 − uₙ²)/(5 + 3uₙ). Comme 0 ≤ uₙ < 1, on a uₙ² < 1 et 5 + 3uₙ > 0. Donc uₙ₊₁ − uₙ > 0 pour tout n : la suite (uₙ) est croissante.

_Le correcteur cherche : le même dénominateur, puis le signe justifié par la question précédente._

3. **Convergence.** La suite (uₙ) est croissante et majorée par 1, donc elle converge vers un réel ℓ. Comme 0 ≤ uₙ < 1 pour tout n, on a 0 ≤ ℓ ≤ 1.

_Le correcteur cherche : les deux mots « croissante » et « majorée », puis les inégalités larges sur ℓ._

4. **Limite.** uₙ₊₁ = f(uₙ) avec f(x) = (3 + 5x)/(5 + 3x), continue sur [0 ; 1], donc f(ℓ) = ℓ. Cela donne 3 + 5ℓ = 5ℓ + 3ℓ², soit ℓ² = 1, donc ℓ = 1 ou ℓ = −1. Comme ℓ ∈ [0 ; 1], je rejette −1 : la limite est 1.

_Le correcteur cherche : la continuité de f, l'équation f(ℓ) = ℓ, puis la raison du rejet._

5. **Suite auxiliaire.** 1 + uₙ₊₁ = 8(1 + uₙ)/(5 + 3uₙ) et 1 − uₙ₊₁ = 2(1 − uₙ)/(5 + 3uₙ), donc vₙ₊₁ = (1/4)vₙ. La suite (vₙ) est géométrique de raison 1/4 et de premier terme v₀ = 1, donc vₙ = 1/4ⁿ. De vₙ(1 + uₙ) = 1 − uₙ, je tire uₙ = (1 − vₙ)/(1 + vₙ) = (4ⁿ − 1)/(4ⁿ + 1).

_Le correcteur cherche : la relation entre vₙ₊₁ et vₙ, la raison, le premier terme, puis le retour à uₙ._

:::

::: piege
**Erreur : écrire « croissante, donc convergente ».** Une copie écrit : « Pour tout n, uₙ₊₁ − uₙ > 0, donc la suite (uₙ) est croissante. Elle est croissante, donc elle converge ». Elle tente parce que la conclusion est juste. Mais la suite de terme général n est croissante et tend vers +∞. La ligne qui manque est « et (uₙ) est majorée par 1, d'après la première question ».
:::

::: methode

1. Récurrence : rang 0, hypothèse pour un n, rang n + 1, conclusion pour tout n.
2. Variation : signe de uₙ₊₁ − uₙ pour tout n, avec sa raison.
3. Convergence : croissante et majorée, ou décroissante et minorée.
4. Limite : f continue, f(ℓ) = ℓ, puis rejet justifié de la solution qui ne convient pas.
5. Suite auxiliaire : vₙ₊₁ en fonction de vₙ, raison, premier terme, puis retour à uₙ.

:::

::: verifie Rédige sur ta feuille
Session principale 2019, exercice 3 : u₀ = 1 et uₙ₊₁ = √(1 + uₙ) − 1. Montrer par récurrence que 0 ≤ uₙ ≤ 1. Montrer que uₙ₊₁ − uₙ = √(1 + uₙ) (1 − √(1 + uₙ)) et en déduire que la suite est décroissante. Montrer qu'elle converge et calculer sa limite. On pose vₙ = ln(1 + uₙ) : montrer que (vₙ) est géométrique, puis exprimer vₙ et uₙ en fonction de n.

---

Pour n = 0 : u₀ = 1 et 0 ≤ 1 ≤ 1, vrai. Soit n ∈ ℕ ; je suppose que 0 ≤ uₙ ≤ 1. Alors 1 ≤ 1 + uₙ ≤ 2 et, la racine carrée étant croissante, 1 ≤ √(1 + uₙ) ≤ √2. Donc 0 ≤ uₙ₊₁ ≤ √2 − 1 ≤ 1. Par récurrence, 0 ≤ uₙ ≤ 1 pour tout n ∈ ℕ.

uₙ₊₁ − uₙ = √(1 + uₙ) − (1 + uₙ) = √(1 + uₙ) (1 − √(1 + uₙ)), car 1 + uₙ est le carré de √(1 + uₙ). Or √(1 + uₙ) ≥ 1, donc le premier facteur est positif et le second négatif ou nul : uₙ₊₁ − uₙ ≤ 0 pour tout n, et (uₙ) est décroissante.

(uₙ) est décroissante et minorée par 0, donc elle converge vers un réel ℓ, avec 0 ≤ ℓ ≤ 1. La fonction x ↦ √(1 + x) − 1 est continue sur [0 ; 1], donc ℓ = √(1 + ℓ) − 1. Ainsi (ℓ + 1)² = 1 + ℓ, soit ℓ(ℓ + 1) = 0 : ℓ = 0 ou ℓ = −1. Comme ℓ ≥ 0, la limite est 0.

vₙ₊₁ = ln(1 + uₙ₊₁) = ln(√(1 + uₙ)) = (1/2) ln(1 + uₙ) = (1/2)vₙ. (vₙ) est géométrique de raison 1/2 et de premier terme v₀ = ln 2, donc vₙ = (ln 2)/2ⁿ. Enfin 1 + uₙ = e^(vₙ), donc uₙ = e^(vₙ) − 1, avec vₙ = (ln 2)/2ⁿ.

**Compte tes points** (6 éléments attendus) :

- rang 0, hypothèse, rang n + 1, conclusion pour tout n ;
- factorisation, puis signe de chaque facteur ;
- « décroissante et minorée par 0 » ;
- continuité, puis équation vérifiée par ℓ ;
- rejet de −1 justifié ;
- raison, premier terme, vₙ, puis uₙ.

:::

::: retenir
Une suite monotone ne converge que si elle est aussi bornée du bon côté : écris les deux mots.
:::

## 📐 Complexes : équation, produit avec un conjugué, triangle rectangle

Session principale 2022, exercice 1 : (E) : z² − (4 − 3i)z + 1 − 7i = 0. On vérifie d'abord que (2 + i)² = 3 + 4i, puis on résout (E). Dans un repère orthonormé direct (O, u⃗, v⃗), A, B et C ont pour affixes z_A = 3 − i, z_B = 1 − 2i et z_C = 1 + 3i, et (𝒞) est le cercle de diamètre [BC]. On demande de calculer (z_A − z_B) conj(z_A − z_C), où conj(z) désigne z̄, d'en déduire que A appartient à (𝒞), puis l'affixe du centre Ω et la distance ΩA. Comment passer d'un produit de complexes à une phrase de géométrie ?

::: figure L'angle droit en A place ce point sur le cercle de diamètre [BC].
<svg viewBox="-10 0 230 230"><title>Plan complexe : A(3 − i), B(1 − 2i) et C(1 + 3i) sur le cercle de diamètre [BC], de centre Ω(1 + i/2)</title><g stroke="#0f172a" stroke-width="1.4"><path d="M-6 126 L216 126"/><path d="M70 226 L70 4"/></g><circle cx="106" cy="108.0" r="90.0" fill="none" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M178 162 L106 198 L106 18 Z" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round"/><path d="M168.2 166.9 L163.2 157.1 L173.1 152.2" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="178" cy="162" r="4" fill="#0f172a"/><circle cx="106" cy="198" r="4" fill="#0f172a"/><circle cx="106" cy="18" r="4" fill="#0f172a"/><circle cx="106" cy="108.0" r="4" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="192" y="176" text-anchor="middle" fill="#0f172a" font-size="15">A</text><text x="110" y="218" text-anchor="middle" fill="#0f172a" font-size="15">B</text><text x="120" y="14" text-anchor="middle" fill="#0f172a" font-size="15">C</text><text x="92" y="104.0" text-anchor="middle" fill="#b45309" font-size="15">Ω</text><text x="58" y="142" text-anchor="middle" fill="#0f172a" font-size="15">O</text></g></svg>
:::

::: exemple La copie modèle

1. **Racine carrée.** (2 + i)² = 4 + 4i + i² = 4 + 4i − 1 = 3 + 4i.

_Le correcteur cherche : le carré développé, avec i² remplacé par −1._

2. **Équation (E).** Δ = (4 − 3i)² − 4(1 − 7i) = 7 − 24i − 4 + 28i = 3 + 4i = (2 + i)². Donc 2 + i est une racine carrée de Δ, et les solutions sont z₁ = ((4 − 3i) + (2 + i))/2 = 3 − i et z₂ = ((4 − 3i) − (2 + i))/2 = 1 − 2i. L'ensemble des solutions est {3 − i ; 1 − 2i}.

_Le correcteur cherche : Δ calculé, reconnu comme un carré, puis les deux solutions._

3. **Produit.** z_A − z_B = 2 + i et z_A − z_C = 2 − 4i, donc (z_A − z_B) conj(z_A − z_C) = (2 + i)(2 + 4i) = 4 + 8i + 2i + 4i² = 10i.

_Le correcteur cherche : les deux différences, le conjugué du second facteur, puis la forme algébrique._

4. **Triangle et cercle.** 10i est imaginaire pur, donc les vecteurs non nuls BA⃗ et CA⃗, d'affixes z_A − z_B et z_A − z_C, sont orthogonaux. Le triangle ABC est rectangle en A, d'hypoténuse [BC]. Donc A appartient au cercle (𝒞) de diamètre [BC].

_Le correcteur cherche : « imaginaire pur », « orthogonaux », le sommet de l'angle droit, puis le cercle._

5. **Centre et distance.** Ω est le milieu de [BC], donc z_Ω = (z_B + z_C)/2 = 1 + (1/2)i. ΩA = |z_A − z_Ω| = |2 − (3/2)i| = √(4 + 9/4) = 5/2. C'est bien la moitié de BC = |5i| = 5.

_Le correcteur cherche : le milieu, puis la distance écrite comme le module d'une différence._

:::

::: piege
**Erreur : oublier le conjugué.** Une copie écrit : « z_A − z_B = 2 + i et z_A − z_C = 2 − 4i. Leur produit est (2 + i)(2 − 4i) = 8 − 6i, qui n'est pas imaginaire pur, donc ABC n'est pas rectangle en A ». Elle tente parce que le calcul est exact. Mais le critère d'orthogonalité porte sur un produit où l'un des deux facteurs est conjugué. Avec la barre sur le second facteur, on trouve 10i. Que la barre soit sur le premier ou sur le second, la conclusion est la même : les deux produits sont conjugués l'un de l'autre.
:::

::: methode

1. Racine carrée donnée : développer le carré et retrouver le nombre.
2. Équation : Δ calculé, reconnu comme un carré, puis les deux solutions et leur ensemble.
3. Produit : deux différences d'affixes, le conjugué d'un seul facteur, la forme algébrique.
4. Conclusion : imaginaire pur, donc vecteurs non nuls orthogonaux ; nommer le sommet.
5. Distance : le module d'une différence d'affixes.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2020, exercice 1 : vérifier que (3 + 3i)² = 18i, puis résoudre z² − (1 + i)z − 4i = 0. A, B et C ont pour affixes z_A = 2 + 2i, z_B = 4i et z_C = −1 − i. Calculer (z_B − z_A) conj(z_C − z_A), en déduire que (AB) et (AC) sont perpendiculaires, puis déterminer l'affixe de D pour que ABDC soit un rectangle.

---

(3 + 3i)² = 9 + 18i + 9i² = 9 + 18i − 9 = 18i.

Δ = (1 + i)² + 16i = 2i + 16i = 18i = (3 + 3i)². Donc 3 + 3i est une racine carrée de Δ, et les solutions sont ((1 + i) + (3 + 3i))/2 = 2 + 2i et ((1 + i) − (3 + 3i))/2 = −1 − i. L'ensemble des solutions est {2 + 2i ; −1 − i}.

z_B − z_A = −2 + 2i et z_C − z_A = −3 − 3i, donc (z_B − z_A) conj(z_C − z_A) = (−2 + 2i)(−3 + 3i) = 6 − 6i − 6i + 6i² = −12i.

−12i est imaginaire pur, donc les vecteurs non nuls AB⃗ et AC⃗ sont orthogonaux : les droites (AB) et (AC) sont perpendiculaires.

ABDC est un parallélogramme si et seulement si AB⃗ = CD⃗, c'est-à-dire z_B − z_A = z_D − z_C. Donc z_D = z_C + z_B − z_A = −1 − i + 4i − 2 − 2i = −3 + i. Ce parallélogramme a un angle droit en A : c'est un rectangle.

**Compte tes points** (6 éléments attendus) :

- carré développé ;
- Δ reconnu comme un carré, puis l'ensemble des solutions ;
- deux différences et conjugué du second facteur ;
- −12i imaginaire pur, donc vecteurs orthogonaux ;
- égalité de vecteurs AB⃗ = CD⃗, puis z_D ;
- angle droit en A cité pour passer au rectangle.

:::

::: retenir
Un produit avec un conjugué ne vaut des points que traduit en mots : imaginaire pur, vecteurs orthogonaux, sommet nommé.
:::

## 🔢 Arithmétique : résoudre ax + by = c, puis trouver un PGCD

Session principale 2023, exercice 3 : (E) : 7x − 6y = 3 dans ℤ × ℤ. On vérifie que (3 ; 3) est une solution, on résout (E), puis on montre que, pour toute solution (x ; y), d = PGCD(x, y) vaut 1 ou 3. On pose ensuite a = 6 × 5²⁰²³ + 3 et b = 7 × 5²⁰²³ + 3. On vérifie que (a ; b) est une solution de (E), on cherche le reste de b dans la division par 3, puis PGCD(a, b). Comment relier l'équation, les congruences et le PGCD ?

::: exemple La copie modèle

1. **Solution particulière et soustraction.** 7 × 3 − 6 × 3 = 21 − 18 = 3, donc (3 ; 3) est une solution. (x ; y) est solution de (E) ⟺ 7x − 6y = 7 × 3 − 6 × 3 ⟺ 7(x − 3) = 6(y − 3).

_Le correcteur cherche : le calcul écrit, puis une égalité entre deux produits._

2. **Lemme de Gauss.** 7 × 1 − 6 × 1 = 1, donc 6 ∧ 7 = 1 d'après le théorème de Bézout. Or 6 divise 7(x − 3), donc, d'après le lemme de Gauss, 6 divise x − 3 : il existe k ∈ ℤ tel que x = 6k + 3.

_Le correcteur cherche : « 6 ∧ 7 = 1 » écrit avant le mot Gauss._

3. **Report et réciproque.** En reportant, 7 × 6k = 6(y − 3), donc y = 7k + 3. Réciproquement, 7(6k + 3) − 6(7k + 3) = 21 − 18 = 3. L'ensemble des solutions est {(6k + 3 ; 7k + 3), k ∈ ℤ}.

_Le correcteur cherche : le même entier k pour x et y, la réciproque, puis l'ensemble._

4. **Valeurs possibles de d.** d divise x et y, donc d divise 7x − 6y = 3. Les diviseurs positifs de 3 sont 1 et 3, donc d = 1 ou d = 3.

_Le correcteur cherche : la combinaison 7x − 6y écrite, puis la liste des diviseurs._

5. **PGCD de a et b.** 7a − 6b = 42 × 5²⁰²³ + 21 − 42 × 5²⁰²³ − 18 = 3, donc (a ; b) est une solution de (E), et PGCD(a, b) vaut 1 ou 3. De plus 5² = 25 ≡ 1 [3] et 2023 = 2 × 1011 + 1, donc 5²⁰²³ = (5²)¹⁰¹¹ × 5 ≡ 5 ≡ 2 [3]. Comme 7 ≡ 1 [3] et 3 ≡ 0 [3], b ≡ 1 × 2 + 0 = 2 [3] : le reste de b est 2. Donc 3 ne divise pas b, et PGCD(a, b) = 1.

_Le correcteur cherche : l'exposant décomposé, le reste de b, puis la valeur 3 écartée._

:::

::: piege
**Erreur : lire le PGCD dans l'équation.** Une copie écrit : « 7a − 6b = 3, donc PGCD(a, b) = 3 ». Elle tente parce que le théorème de Bézout lie une telle égalité au PGCD. Mais une égalité de second membre 3 prouve seulement que le PGCD divise 3. Le couple (9 ; 10) vérifie 7 × 9 − 6 × 10 = 3, et pourtant 9 ∧ 10 = 1. Il faut encore décider si 3 divise b.
:::

::: methode

1. Solution particulière : le calcul écrit, puis la soustraction des deux égalités.
2. PGCD des coefficients égal à 1, justifié, puis lemme de Gauss.
3. Report du même k, réciproque, ensemble des solutions.
4. PGCD inconnu : il divise une combinaison qui donne un nombre fixe ; lister ses diviseurs.
5. Choisir la valeur : un reste, calculé par congruence avec l'exposant décomposé.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2022, exercice 3 : (E′) : 2x − y = 7. Vérifier que (3 ; −1) est une solution et résoudre (E′) dans ℤ × ℤ. Vérifier que 5⁶ ≡ 1 [7] et donner, suivant n, le reste de 5ⁿ dans la division par 7. On pose aₙ = 5ⁿ + 3 et bₙ = 2 × 5ⁿ − 1. Montrer que aₙ ∧ bₙ vaut 1 ou 7, puis que aₙ ∧ bₙ = 7 si et seulement si n ≡ 2 [6].

---

2 × 3 − (−1) = 7, donc (3 ; −1) est une solution. (x ; y) est solution ⟺ y = 2x − 7, avec x entier quelconque : y est alors entier. L'ensemble des solutions est {(k ; 2k − 7), k ∈ ℤ}.

5² = 25 ≡ 4 [7], 5³ ≡ 4 × 5 = 20 ≡ −1 [7], donc 5⁶ = (5³)² ≡ 1 [7]. Si n = 6q + r avec 0 ≤ r ≤ 5, alors 5ⁿ = (5⁶)^q × 5ʳ ≡ 5ʳ [7] : le reste ne dépend que de r.

| r, reste de n par 6 | reste de 5ⁿ par 7 |
| ------------------- | ----------------- |
| 0                   | 1                 |
| 1                   | 5                 |
| 2                   | 4                 |
| 3                   | 6                 |
| 4                   | 2                 |
| 5                   | 3                 |

2aₙ − bₙ = 2 × 5ⁿ + 6 − 2 × 5ⁿ + 1 = 7 : (aₙ ; bₙ) est une solution de (E′). Donc aₙ ∧ bₙ divise 7, et il vaut 1 ou 7.

Si aₙ ∧ bₙ = 7, alors 7 divise aₙ. Réciproquement, si 7 divise aₙ, il divise aussi bₙ = 2aₙ − 7, donc aₙ ∧ bₙ = 7. Ainsi aₙ ∧ bₙ = 7 ⟺ 5ⁿ + 3 ≡ 0 [7] ⟺ 5ⁿ ≡ 4 [7] ⟺ n ≡ 2 [6], d'après le tableau.

**Compte tes points** (6 éléments attendus) :

- vérification calculée et ensemble des solutions ;
- 5⁶ ≡ 1 [7] calculé, sans grand nombre ;
- n = 6q + r, puis les six restes ;
- 2aₙ − bₙ = 7, donc 1 ou 7 ;
- équivalence entre aₙ ∧ bₙ = 7 et « 7 divise aₙ » ;
- 5ⁿ ≡ 4 [7], puis n ≡ 2 [6] par le tableau.

:::

::: retenir
Une égalité ax + by = c limite les PGCD possibles ; c'est un reste qui désigne le bon.
:::

## 🧮 Matrices : inversible, inverse, système

Session de contrôle 2022, exercice 2 : M = (α −1 1 ; 2 −2 1 ; −2 1 −2), où α est un réel. On demande de montrer que det(M) = 3α − 4 et de trouver la valeur de α pour laquelle M n'est pas inversible. On prend ensuite α = 1 : on calcule M², on vérifie que M² + 2M = −I₃, on montre que M⁻¹ = −M − 2I₃, puis on résout le système (S) : x − y + z = 1, 2x − 2y + z = 1, −2x + y − 2z = −3. Une matrice s'écrit ici ligne par ligne ; sur ta copie, dessine le tableau. Comment enchaîner sans recalculer ?

::: exemple La copie modèle

1. **Déterminant.** Je développe suivant la première ligne : det(M) = α × |−2 1 ; 1 −2| − (−1) × |2 1 ; −2 −2| + 1 × |2 −2 ; −2 1| = α(4 − 1) + (−4 + 2) + (2 − 4) = 3α − 4.

_Le correcteur cherche : la ligne choisie, les signes + − +, puis les trois déterminants d'ordre 2._

2. **Inversibilité.** M n'est pas inversible ⟺ det(M) = 0 ⟺ 3α − 4 = 0 ⟺ α = 4/3.

_Le correcteur cherche : l'équivalence entre « non inversible » et « déterminant nul »._

3. **Relation.** Pour α = 1, M = (1 −1 1 ; 2 −2 1 ; −2 1 −2) et M² = M × M = (−3 2 −2 ; −4 3 −2 ; 4 −2 3). Comme 2M = (2 −2 2 ; 4 −4 2 ; −4 2 −4), on obtient M² + 2M = (−1 0 0 ; 0 −1 0 ; 0 0 −1) = −I₃.

_Le correcteur cherche : M² écrite en entier, puis la somme qui donne −I₃._

4. **Inverse.** M² + 2M = −I₃ s'écrit M × (M + 2I₃) = −I₃, donc M × (−M − 2I₃) = I₃. De même (−M − 2I₃) × M = I₃. Donc M est inversible et M⁻¹ = −M − 2I₃ = (−3 1 −1 ; −2 0 −1 ; 2 −1 0).

_Le correcteur cherche : M mise en facteur avec 2I₃, puis un produit égal à I₃._

5. **Système.** (S) s'écrit M × X = K avec X = (x ; y ; z) et K = (1 ; 1 ; −3). M est inversible, donc (S) a une unique solution X = M⁻¹ × K = (−3 + 1 + 3 ; −2 + 0 + 3 ; 2 − 1 + 0) = (1 ; 1 ; 1). L'ensemble des solutions est {(1 ; 1 ; 1)}. Contrôle dans la première équation : 1 − 1 + 1 = 1.

_Le correcteur cherche : l'écriture matricielle, M⁻¹ placée à gauche de K, puis l'ensemble des solutions._

:::

::: piege
**Erreur : traiter une matrice comme un nombre.** Une copie écrit : « M² + 2M = −I₃, donc M × (M + 2) = −I₃, et M⁻¹ = −M − 2 ». Elle tente parce que la factorisation ressemble à celle de m² + 2m. Mais on n'additionne pas une matrice et un nombre : 2M = M × 2I₃. Il faut écrire M × (M + 2I₃), puis M⁻¹ = −M − 2I₃.
:::

::: methode

1. Déterminant : dire la ligne ou la colonne choisie et respecter la grille des signes.
2. Non inversible : écrire « det = 0 », puis résoudre.
3. Relation donnée : écrire chaque matrice en entier, puis la somme.
4. Inverse : arriver à un produit égal à I₃, avec 2I₃ et jamais 2 tout seul.
5. Système : forme M × X = K, X = M⁻¹ × K, contrôle dans une équation, ensemble des solutions.

:::

::: verifie Rédige sur ta feuille
Session principale 2019, exercice 2 : M_α = (α 2 2 ; −2α −4 0 ; 1 1 −1). Montrer que det(M_α) = −4α + 8 et trouver α pour que M_α ne soit pas inversible. Pour α = 2, on note C cette matrice ; résoudre C × X = (4 ; −4 ; −4). Pour α = −2, on note A cette matrice et B = (1 1 2 ; 1 0 2 ; 2 1 0) ; montrer que A × B = 4I₃, en déduire A⁻¹, puis résoudre A × X = (4 ; −4 ; −4).

---

Suivant la première ligne : det(M_α) = α × |−4 0 ; 1 −1| − 2 × |−2α 0 ; 1 −1| + 2 × |−2α −4 ; 1 1| = 4α − 2 × 2α + 2(−2α + 4) = −4α + 8. M_α n'est pas inversible ⟺ −4α + 8 = 0 ⟺ α = 2.

α = 2 : C n'est pas inversible, donc on revient aux équations. 2x + 2y + 2z = 4, −4x − 4y = −4 et x + y − z = −4. La deuxième donne x + y = 1. La première devient 2 + 2z = 4, donc z = 1. La troisième devient 1 − 1 = −4, ce qui est faux. L'ensemble des solutions est vide.

α = −2 : A = (−2 2 2 ; 4 −4 0 ; 1 1 −1). Ligne 1 par les colonnes de B : −2 + 2 + 4 = 4 ; −2 + 0 + 2 = 0 ; −4 + 4 + 0 = 0. Ligne 2 : 4 − 4 + 0 = 0 ; 4 + 0 + 0 = 4 ; 8 − 8 + 0 = 0. Ligne 3 : 1 + 1 − 2 = 0 ; 1 + 0 − 1 = 0 ; 2 + 2 + 0 = 4. Donc A × B = 4I₃.

Ainsi A × (1/4)B = I₃. A est inversible, car det(A) = 16 ≠ 0, donc A⁻¹ = (1/4)B.

X = A⁻¹ × (4 ; −4 ; −4) = (1/4)B × (4 ; −4 ; −4) = B × (1 ; −1 ; −1) = (1 − 1 − 2 ; 1 + 0 − 2 ; 2 − 1 + 0) = (−2 ; −1 ; 1). L'ensemble des solutions est {(−2 ; −1 ; 1)}. Contrôle dans la troisième équation : −2 − 1 − 1 = −4.

**Compte tes points** (6 éléments attendus) :

- développement suivant une ligne, avec les signes ;
- « det = 0 », puis α = 2 ;
- pour C, retour aux équations et ensemble vide justifié ;
- les neuf coefficients de A × B ;
- A⁻¹ = (1/4)B, avec un produit égal à I₃ ;
- X = A⁻¹ × K, contrôle, ensemble des solutions.

:::

::: retenir
Déterminant nul : on revient aux équations. Déterminant non nul : on écrit X = M⁻¹ × K.
:::

## 🎲 Probabilités : arbre, condition, lois

Session principale 2020, exercice 2 : dans un lot d'ordinateurs, 50 % sont de type D (événement A), les autres de type L (événement B). Sur 5 ans, 59 % des ordinateurs de type D ont eu au moins une panne (événement C), et 30 % de ceux de type L n'en ont eu aucune. On demande l'arbre, p(C̄), puis la probabilité que l'ordinateur soit de type D sachant qu'il n'a eu aucune panne. La durée de vie X d'un ordinateur de type D, en années, suit la loi exponentielle de paramètre 0,18 ; on demande la probabilité de n'avoir aucune panne avant 6 ans. Enfin, sur 10 ordinateurs de type D, on demande la probabilité p que l'un au moins dure plus de 6 ans. On arrondit à 10⁻² près et l'on suppose les 10 durées indépendantes. Comment traduire chaque phrase ?

::: figure Les poids écrits sur les branches d'un même nœud ont une somme égale à 1.
<svg viewBox="0 0 260 220"><title>Arbre pondéré : A (0,5) puis C (0,59) ou C̄ (0,41) ; B (0,5) puis C (0,7) ou C̄ (0,3)</title><g stroke="#0f172a" stroke-width="1.8" fill="none"><path d="M22 110 L96 59"/><path d="M22 110 L96 161"/><path d="M124 52 L200 29"/><path d="M124 58 L200 80"/><path d="M124 162 L200 140"/><path d="M124 168 L200 191"/></g><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="110" y="60" text-anchor="middle" fill="#0f6e56" font-size="15">A</text><text x="110" y="170" text-anchor="middle" fill="#0f6e56" font-size="15">B</text><text x="214" y="33" text-anchor="middle" fill="#b45309" font-size="15">C</text><text x="214" y="87" text-anchor="middle" fill="#b45309" font-size="15">C̄</text><text x="214" y="143" text-anchor="middle" fill="#b45309" font-size="15">C</text><text x="214" y="197" text-anchor="middle" fill="#b45309" font-size="15">C̄</text><text x="48" y="72" text-anchor="middle" fill="#0f172a" font-size="13">0,5</text><text x="48" y="160" text-anchor="middle" fill="#0f172a" font-size="13">0,5</text><text x="164" y="30" text-anchor="middle" fill="#0f172a" font-size="13">0,59</text><text x="160" y="90" text-anchor="middle" fill="#0f172a" font-size="13">0,41</text><text x="164" y="138" text-anchor="middle" fill="#0f172a" font-size="13">0,7</text><text x="160" y="200" text-anchor="middle" fill="#0f172a" font-size="13">0,3</text></g></svg>
:::

::: exemple La copie modèle

1. **Traduction et arbre.** p(A) = 0,5 et p(B) = 0,5. Parmi les ordinateurs de type D, 59 % ont eu au moins une panne : p(C/A) = 0,59, donc p(C̄/A) = 0,41. De même p(C̄/B) = 0,3, donc p(C/B) = 0,7. Je complète l'arbre avec ces valeurs.

_Le correcteur cherche : la barre de condition au bon endroit et la somme 1 à chaque nœud._

2. **Aucune panne.** {A, B} est une partition de l'univers. Par la formule des probabilités totales, p(C̄) = p(A) × p(C̄/A) + p(B) × p(C̄/B) = 0,5 × 0,41 + 0,5 × 0,3 = 0,355 ≈ 0,36.

_Le correcteur cherche : la partition, le nom de la formule, puis les deux produits._

3. **Type D sachant aucune panne.** p(A/C̄) = p(A ∩ C̄)/p(C̄) = (0,5 × 0,41)/0,355 = 0,205/0,355 ≈ 0,58.

_Le correcteur cherche : l'intersection au numérateur, la condition au dénominateur, la valeur non arrondie dans le calcul._

4. **Loi exponentielle.** X suit la loi exponentielle de paramètre 0,18, donc p(X ≥ 6) = e^(−0,18 × 6) = e^(−1,08) ≈ 0,34.

_Le correcteur cherche : la loi et son paramètre, la formule, puis la valeur arrondie._

5. **Au moins un sur 10.** Soit Y le nombre d'ordinateurs, parmi les 10, qui durent plus de 6 ans. Les 10 épreuves sont identiques et indépendantes, à deux issues, de succès 0,34 : Y suit la loi binomiale de paramètres 10 et 0,34. Le contraire de « au moins un » est « aucun », donc p = 1 − p(Y = 0) = 1 − 0,66¹⁰ ≈ 0,98.

_Le correcteur cherche : la loi binomiale justifiée, puis le contraire nommé._

:::

::: piege
**Erreur : retourner la condition.** Une copie écrit : « 41 % des ordinateurs de type D n'ont eu aucune panne, donc p(A/C̄) = 0,41 ». Elle tente parce que la phrase parle bien du type D et de l'absence de panne. Mais « parmi les ordinateurs de type D » met A en condition : 0,41 est p(C̄/A). Pour p(A/C̄), il faut diviser p(A ∩ C̄) = 0,205 par p(C̄) = 0,355, et l'on trouve environ 0,58.
:::

::: methode

1. Traduire chaque pourcentage : « parmi les… » annonce la condition ; compléter à 1 à chaque nœud.
2. Citer la partition et la formule des probabilités totales.
3. Probabilité conditionnelle : intersection sur condition, sans arrondi intermédiaire.
4. Loi : écrire son nom et ses paramètres avant la formule.
5. « Au moins un » : passer par le contraire, « aucun ».

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2017, exercice 2 : un autobus part à temps (événement P) avec la probabilité 0,85, part à temps et arrive à temps avec la probabilité 0,75, et arrive à temps (événement A) avec la probabilité 0,78. Calculer la probabilité qu'il arrive à temps sachant qu'il est parti à temps, puis qu'il ne parte pas à temps et arrive à temps. Un ouvrier prend cet autobus 6 jours par semaine : quelle est la probabilité qu'il arrive en retard au plus une fois ? On suppose les jours indépendants et l'on arrondit à 10⁻².

---

p(P) = 0,85, p(A) = 0,78 et p(P ∩ A) = 0,75.

p(A/P) = p(A ∩ P)/p(P) = 0,75/0,85 ≈ 0,88.

{P, P̄} est une partition de l'univers, donc p(A) = p(P ∩ A) + p(P̄ ∩ A). Ainsi p(P̄ ∩ A) = 0,78 − 0,75 = 0,03.

Chaque jour, l'ouvrier est en retard avec la probabilité p(Ā) = 1 − 0,78 = 0,22. Soit X le nombre de jours de retard sur 6. Les 6 épreuves sont identiques et indépendantes, à deux issues : X suit la loi binomiale de paramètres 6 et 0,22.

« Au plus une fois » signifie X = 0 ou X = 1. p(X ≤ 1) = 0,78⁶ + C₆¹ × 0,22 × 0,78⁵ ≈ 0,2252 + 0,3811 ≈ 0,61.

**Compte tes points** (6 éléments attendus) :

- les trois données traduites, dont p(P ∩ A) ;
- p(A/P) par le quotient, avec p(P) au dénominateur ;
- partition {P, P̄}, puis p(P̄ ∩ A) = 0,03 ;
- probabilité d'un retard : 0,22 ;
- loi binomiale justifiée, avec ses deux paramètres ;
- « au plus une fois » traduit par X = 0 ou X = 1, puis la valeur.

:::

::: retenir
« Parmi les… » désigne la condition, et une loi se nomme avant de se calculer.
:::

## 📊 Séries à deux caractères : ajuster, puis prévoir

Session de contrôle 2015, exercice 4 : la population y de l'Afrique, en millions, est donnée tous les dix ans, de 1950 à 2010. On pose z = ln y. On demande le coefficient de corrélation linéaire r de la série (x, z), arrondi à 10⁻⁴, la droite de régression de z en x avec des coefficients arrondis au centième, la relation y = 172,43 e^(0,26x), puis une estimation pour 2030. Que faut-il écrire, alors que la calculatrice donne tout ?

| Année | Rang xᵢ | zᵢ = ln yᵢ |
| ----- | ------- | ---------- |
| 1950  | 1       | 5,43       |
| 1960  | 2       | 5,65       |
| 1970  | 3       | 5,90       |
| 1980  | 4       | 6,17       |
| 1990  | 5       | 6,45       |
| 2000  | 6       | 6,69       |
| 2010  | 7       | 6,94       |

::: exemple La copie modèle

1. **Coefficient r.** x̄ = 4, z̄ ≈ 6,1757, cov(x ; z) ≈ 1,0229, σ(x) = 2 et σ(z) ≈ 0,5116. Donc r = cov(x ; z)/(σ(x) σ(z)) ≈ 0,9996, calculé avec les valeurs non arrondies.

_Le correcteur cherche : la formule de r, puis l'arrondi demandé, ici quatre décimales._

2. **Justification.** |r| ≥ 0,75 : la corrélation linéaire entre x et z est forte, donc un ajustement affine de la série (x, z) est justifié.

_Le correcteur cherche : la comparaison de |r| à 0,75 et le nom des deux caractères._

3. **Droite de régression.** La droite de régression de z en x a pour équation z = ax + b, avec a = cov(x ; z)/V(x) ≈ 1,0229/4 ≈ 0,26 et b = z̄ − a x̄ ≈ 5,15, calculé avec a non arrondi. Donc z = 0,26x + 5,15.

_Le correcteur cherche : « de z en x », les coefficients arrondis au centième, l'équation complète._

4. **Retour à y.** z = ln y, donc y = e^z = e^(0,26x + 5,15) = e^(5,15) × e^(0,26x). Comme e^(5,15) ≈ 172,43, y = 172,43 e^(0,26x).

_Le correcteur cherche : l'exponentielle de toute la somme, transformée en produit._

5. **Prévision.** Le rang augmente de 1 tous les 10 ans, donc 2030 a le rang x = 7 + 2 = 9. Alors y = 172,43 e^(0,26 × 9) = 172,43 e^(2,34) ≈ 1790. Si la situation se poursuit selon ce modèle, l'Afrique compterait environ 1790 millions d'habitants en 2030.

_Le correcteur cherche : le rang de l'année, le calcul, puis une phrase avec l'unité et l'hypothèse._

:::

::: piege
**Erreur : compter un rang par année.** Une copie écrit : « De 2010 à 2030 il y a 20 ans, donc x = 7 + 20 = 27, et y = 172,43 e^(0,26 × 27) ≈ 193 000 millions d'habitants ». Elle tente parce que, dans d'autres sujets, le rang avance d'un an. Mais ici le tableau est donné tous les 10 ans : 2030 a le rang 9. Le résultat, 193 milliards d'habitants, donne l'alerte : relis toujours l'ordre de grandeur.
:::

::: methode

1. Coefficient r : la formule, puis l'arrondi demandé.
2. Justification : |r| ≥ 0,75, corrélation linéaire forte, ajustement affine justifié.
3. Droite : dire « de z en x », donner l'équation complète, arrondie comme l'énoncé le demande.
4. Changement de variable : revenir à y par la fonction réciproque.
5. Prévision : le rang de l'année, le calcul, une phrase avec l'unité et l'hypothèse « si la situation se poursuit ».

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2020, exercice 2 : le chiffre d'affaires mondial de Microsoft, en milliards de dollars, de 2012 (rang 1) à 2019 (rang 8), vaut 73,7 ; 77,9 ; 86,8 ; 93,6 ; 85,3 ; 90 ; 110,4 ; 125. Déterminer le coefficient de corrélation de la série (x, y), arrondi à 10⁻². Peut-on envisager un ajustement affine ? Donner la droite de régression de y en x, coefficients arrondis à 10⁻¹, puis une estimation pour 2020.

---

x̄ = 4,5, ȳ ≈ 92,84, cov(x ; y) ≈ 32,68, σ(x) ≈ 2,291 et σ(y) ≈ 15,946. Donc r = cov(x ; y)/(σ(x) σ(y)) ≈ 0,89.

|r| ≥ 0,75 : la corrélation linéaire entre x et y est forte, donc on peut envisager un ajustement affine de la série (x, y).

La droite de régression de y en x a pour équation y = ax + b, avec a = cov(x ; y)/V(x) ≈ 32,68/5,25 ≈ 6,2 et b = ȳ − a x̄ ≈ 64,8, calculé avec a non arrondi. Donc y = 6,2x + 64,8.

Le rang augmente de 1 chaque année, donc 2020 a le rang 9. y = 6,2 × 9 + 64,8 = 120,6. Si la tendance se poursuit, le chiffre d'affaires de Microsoft en 2020 est estimé à environ 120,6 milliards de dollars.

**Compte tes points** (6 éléments attendus) :

- formule de r, puis 0,89 ;
- |r| comparé à 0,75, puis conclusion ;
- « droite de régression de y en x » ;
- coefficients 6,2 et 64,8, équation complète ;
- rang de 2020 : 9 ;
- phrase finale avec l'unité et l'hypothèse.

:::

::: retenir
La calculatrice donne les nombres ; la copie donne la formule, la justification, le rang et l'unité.
:::

> 🏆 Avant de rendre ta copie, relis-la avec les yeux du correcteur : chaque « donc » a sa raison, chaque résultat a sa phrase.
