# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Un calcul juste sans une phrase, c'est un pont sans garde-fou : le correcteur n'ose pas te suivre.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types, tirées des sujets officiels de la section Sciences techniques, et montre ce qu'une copie doit contenir : les hypothèses, les étapes, la justification et la conclusion.

**Comment l'utiliser.** Prends du papier, un stylo, ta calculatrice et un chronomètre. Pour chaque section, lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. Travaille une section par séance. La grille « compte tes points » est celle du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer. « Justifier » : donner la raison (définition, théorème ou calcul). « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Calculer » : détailler le calcul jusqu'à la valeur. « Déterminer » : trouver l'objet demandé et prouver que c'est lui. « Résoudre » : trouver toutes les solutions et écrire leur ensemble. « Interpréter graphiquement » : nommer une droite ou une direction de la courbe.

**Gérer les 3 heures.** L'épreuve est notée sur 20 et dure 180 minutes. Compte 8 minutes par point imprimé : un exercice à 4 points vaut environ 32 minutes, un exercice à 6 points environ 48 minutes. Il te reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » te bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir.

**Deux habitudes de la section.** Beaucoup de sujets ont une annexe à rendre avec la copie : complète son en-tête, et laisse visibles les traits de construction. Certaines sessions (par exemple 2019 principale, 2020 et 2021 de contrôle) ouvrent sur un questionnaire où « Aucune justification n'est demandée » : écris le numéro de la question et la lettre choisie, sans rédiger.

## 📈 Étude de fonction : limites, asymptote, tableau, bijection

Session principale 2023, exercice 4 : f(x) = (x² − 1 + ln x)/x sur ]0 ; +∞[, de courbe C_f dans un repère orthonormé (O, i⃗, j⃗). La partie A établit que g(x) = x² + 2 − ln x est strictement positif sur ]0 ; +∞[. On demande les limites de f en 0⁺ et en +∞, l'asymptote Δ : y = x et la position de C_f par rapport à Δ. On montre ensuite que f′(x) = g(x)/x², on dresse le tableau de variation, et l'on montre que f réalise une bijection de ]0 ; +∞[ dans ℝ. Quelle ligne justifie chaque résultat ?

::: exemple La copie modèle

1. **En 0⁺.** x² − 1 → −1 et ln x → −∞, donc x² − 1 + ln x → −∞. De plus 1/x → +∞, donc f(x) → −∞. La droite d'équation x = 0 est une asymptote à C_f.

_Le correcteur cherche : la limite du numérateur, celle de 1/x, puis la droite nommée par son équation._

2. **En +∞.** f(x) = x − 1/x + (ln x)/x. Or x → +∞, 1/x → 0 et (ln x)/x → 0, donc f(x) → +∞. De plus f(x) − x = −1/x + (ln x)/x → 0. La droite Δ : y = x est une asymptote à C_f au voisinage de +∞.

_Le correcteur cherche : la limite usuelle (ln x)/x → 0, puis f(x) − x → 0._

3. **Position.** f(x) − x = (ln x − 1)/x. Comme x > 0, cette différence a le signe de ln x − 1, et ln x > 1 ⟺ x > e. Donc C_f est au-dessous de Δ sur ]0 ; e[, au-dessus sur ]e ; +∞[, et elle coupe Δ au point (e ; e).

_Le correcteur cherche : le signe de la différence sur chaque intervalle, puis le point commun._

4. **Dérivée et tableau.** f est dérivable sur ]0 ; +∞[, comme quotient de fonctions dérivables, et f′(x) = [(2x + 1/x) × x − (x² − 1 + ln x)]/x² = (x² + 2 − ln x)/x² = g(x)/x². D'après la partie A, g(x) > 0, et x² > 0, donc f′(x) > 0 : f est strictement croissante sur ]0 ; +∞[.

| x     | 0   |     | +∞  |
| ----- | --- | --- | --- |
| f′(x) | ‖   | +   |     |
| f(x)  | −∞  | ↗   | +∞  |

_Le correcteur cherche : le calcul de f′, son signe avec la partie A citée, la double barre et les limites._

5. **Bijection.** f est dérivable, donc continue, et strictement croissante sur ]0 ; +∞[. Avec les deux limites, f(]0 ; +∞[) = ]−∞ ; +∞[ = ℝ. Donc f réalise une bijection de ]0 ; +∞[ sur ℝ.

_Le correcteur cherche : « continue », « strictement croissante », puis l'image obtenue par les limites._

:::

::: piege
**Erreur : passer de « croissante » à « bijection sur ℝ ».** Une copie écrit : « f′(x) = g(x)/x² > 0, donc f est continue et strictement croissante sur ]0 ; +∞[. Donc f réalise une bijection de ]0 ; +∞[ sur ℝ ». Elle tente parce que la conclusion est juste. Mais x ↦ −1/x est aussi continue et strictement croissante sur ]0 ; +∞[, et son image est ]−∞ ; 0[. La ligne qui manque est « f(x) → −∞ en 0⁺ et f(x) → +∞ en +∞, donc f(]0 ; +∞[) = ℝ ».
:::

::: methode

1. Limite : dire vers quoi tend chaque terme ; si la forme est indéterminée, transformer l'écriture.
2. Droite : x = x₀ si la limite est infinie en x₀ ; y = ax + b si f(x) − (ax + b) → 0. Sinon, limite de f(x)/x et direction de la branche.
3. Position : signe de f(x) − (ax + b), intervalle par intervalle, puis point commun.
4. Tableau : f′ calculée, signe justifié, flèches, limites aux bouts.
5. Bijection ou solution unique : continue, strictement monotone, image par les limites, puis la conclusion.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2017, exercice 4 : f(x) = x + (x − 1)e^(2x) sur ℝ, de courbe (C). Le sujet donne le tableau de f′ : elle décroît de 1 à 0 sur ]−∞ ; 0], puis croît vers +∞ sur [0 ; +∞[. Calculer les limites de f(x) et de f(x)/x en +∞ et interpréter. Montrer que f(x) → −∞ en −∞, et que Δ : y = x est une asymptote à (C) au voisinage de −∞. Étudier la position de (C) par rapport à Δ. Dresser le tableau de variation. Montrer que f(x) = 0 admet une unique solution α, avec 0,8 < α < 0,9.

---

En +∞ : x − 1 → +∞ et e^(2x) → +∞, donc f(x) → +∞. De plus f(x)/x = 1 + (1 − 1/x)e^(2x) → +∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

En −∞ : (x − 1)e^(2x) = (1/2)(2x)e^(2x) − e^(2x). Or X eˣ → 0 quand X → −∞, avec X = 2x, et e^(2x) → 0. Donc (x − 1)e^(2x) → 0, et f(x) → −∞. De plus f(x) − x = (x − 1)e^(2x) → 0 : la droite Δ est une asymptote à (C) au voisinage de −∞.

Position : e^(2x) > 0, donc f(x) − x a le signe de x − 1. (C) est au-dessous de Δ sur ]−∞ ; 1[, au-dessus sur ]1 ; +∞[, et elle coupe Δ au point (1 ; 1).

Variation : d'après le tableau donné, le minimum de f′ est 0, atteint seulement en x = 0. Donc f′(x) > 0 pour tout x ≠ 0 et f′(0) = 0 : f est strictement croissante sur ℝ. De plus f(0) = −1.

| x     | −∞  |     | 0   |     | +∞  |
| ----- | --- | --- | --- | --- | --- |
| f′(x) |     | +   | 0   | +   |     |
| f(x)  | −∞  | ↗   | −1  | ↗   | +∞  |

f est dérivable, donc continue, et strictement croissante sur ℝ. Avec les deux limites, f(ℝ) = ]−∞ ; +∞[ = ℝ, qui contient 0. Donc f(x) = 0 admet une unique solution α. De plus f(0,8) ≈ −0,19 < 0 et f(0,9) ≈ 0,30 > 0, donc 0,8 < α < 0,9.

**Compte tes points** (6 éléments attendus) :

- limites de f(x) et de f(x)/x en +∞, puis branche de direction (O, j⃗) ;
- limite de X eˣ citée, puis f(x) → −∞ et f(x) − x → 0, avec Δ nommée ;
- signe de x − 1, deux intervalles et point (1 ; 1) ;
- signe de f′ tiré de son minimum ;
- tableau avec f′(0) = 0 et les deux limites ;
- continue, strictement croissante, 0 dans l'image, puis deux signes contraires.

:::

::: retenir
Chaque limite se termine par une phrase sur la courbe, et chaque bijection cite l'image avec ses limites.
:::

## 📐 Aire : position, intégration par parties, unité

Session principale 2018, exercice 4 : f(x) = 1 + (x − 1) ln x sur ]0 ; +∞[, de courbe (C), et Δ : y = x. On demande de résoudre f(x) = x, de montrer que f(x) ≤ x si et seulement si x ∈ [1 ; e], et de montrer par une intégration par parties que ∫₁ᵉ x ln x dx = (1/4)e² + 1/4. On calcule ensuite l'aire A, en u.a, de la partie limitée par (C), Δ et les droites d'équations x = 1 et x = e. Que faut-il écrire avant le premier symbole ∫ ?

::: figure Entre x = 1 et x = e, la courbe (C) passe sous la droite Δ : on intègre x − f(x).
<svg viewBox="0 0 310 320"><title>Courbe (C) et droite Δ : y = x, domaine compris entre x = 1 et x = e</title><path d="M114 206 L120 205.6 L126 204.4 L132 202.5 L138.1 199.9 L144.1 196.8 L150.1 193.1 L156.1 188.9 L162.1 184.2 L168.1 179.1 L174.1 173.5 L180.2 167.6 L186.2 161.2 L192.2 154.6 L198.2 147.5 L204.2 140.2 L210.2 132.5 L216.2 124.6 L222.3 116.4 L228.3 107.9 L234.3 99.1 L240.3 90.1 L246.3 80.9 L252.3 71.4 L258.3 61.7 Z" fill="#0f6e56" opacity="0.3"/><g stroke="#0f172a" stroke-width="1.6" fill="none"><path d="M10 290 L300 290"/><path d="M30 310 L30 12"/></g><path d="M292 285 L300 290 L292 295" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M25 20 L30 12 L35 20" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M17.4 302.6 L290.4 29.6" stroke="#b45309" stroke-width="2" fill="none"/><path d="M44.3 82.5 L49.3 110.9 L54.4 132.2 L59.4 148.7 L64.4 161.8 L69.5 172.4 L74.5 180.9 L79.6 187.8 L84.6 193.3 L89.6 197.7 L94.7 201 L99.7 203.3 L104.8 204.9 L109.8 205.8 L114.8 206 L119.9 205.6 L124.9 204.7 L130 203.2 L135 201.3 L140 199 L145.1 196.2 L150.1 193.1 L155.2 189.6 L160.2 185.8 L165.2 181.6 L170.3 177.1 L175.3 172.4 L180.4 167.4 L185.4 162.1 L190.4 156.5 L195.5 150.8 L200.5 144.7 L205.6 138.5 L210.6 132.1 L215.6 125.4 L220.7 118.5 L225.7 111.5 L230.8 104.3 L235.8 96.9 L240.8 89.3 L245.9 81.5 L250.9 73.6 L256 65.5 L261 57.3 L266 48.9 L271.1 40.4 L276.1 31.7 L281.2 22.9 L286.2 14" stroke="#0f6e56" stroke-width="2.4" fill="none" stroke-linejoin="round"/><g stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 4" fill="none"><path d="M114 290 L114 206 L30 206"/><path d="M258.3 290 L258.3 61.7 L30 61.7"/></g><circle cx="114" cy="206" r="4" fill="#0f172a"/><circle cx="258.3" cy="61.7" r="4" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="114" y="309" text-anchor="middle" fill="#0f172a" font-size="15">1</text><text x="258.3" y="309" text-anchor="middle" fill="#0f172a" font-size="15">e</text><text x="18" y="211" text-anchor="middle" fill="#0f172a" font-size="15">1</text><text x="18" y="66.7" text-anchor="middle" fill="#0f172a" font-size="15">e</text><text x="18" y="309" text-anchor="middle" fill="#0f172a" font-size="15">O</text><text x="180.2" y="105.8" text-anchor="middle" fill="#b45309" font-size="15">Δ</text><text x="80.2" y="137.1" text-anchor="middle" fill="#0f6e56" font-size="15">(C)</text></g></svg>
:::

::: exemple La copie modèle

1. **Équation f(x) = x.** f(x) − x = 1 − x + (x − 1) ln x = (x − 1)(ln x − 1). Donc f(x) = x ⟺ x = 1 ou ln x = 1 ⟺ x = 1 ou x = e. L'ensemble des solutions est {1 ; e}.

_Le correcteur cherche : la factorisation, puis l'ensemble des solutions._

2. **Position.** Je dresse le tableau de signe du produit.

| x        | ]0 ; 1[ | 1   | ]1 ; e[ | e   | ]e ; +∞[ |
| -------- | ------- | --- | ------- | --- | -------- |
| x − 1    | −       | 0   | +       | +   | +        |
| ln x − 1 | −       | −   | −       | 0   | +        |
| f(x) − x | +       | 0   | −       | 0   | +        |

Donc f(x) ≤ x si et seulement si x ∈ [1 ; e] : sur [1 ; e], (C) est au-dessous de Δ.

_Le correcteur cherche : le signe de chaque facteur, puis la phrase sur la position._

3. **Intégration par parties.** Je pose u(x) = ln x et v′(x) = x, donc u′(x) = 1/x et v(x) = x²/2. u et v sont dérivables, à dérivées continues sur [1 ; e]. Ainsi ∫₁ᵉ x ln x dx = [(x²/2) ln x]₁ᵉ − ∫₁ᵉ (x/2) dx = e²/2 − [x²/4]₁ᵉ = e²/2 − e²/4 + 1/4 = (1/4)e² + 1/4.

_Le correcteur cherche : les quatre fonctions, les dérivées continues, le crochet, puis la seconde intégrale._

4. **Aire.** Sur [1 ; e], f(x) ≤ x, donc A = ∫₁ᵉ (x − f(x)) dx = ∫₁ᵉ (x − 1) dx − ∫₁ᵉ x ln x dx + ∫₁ᵉ ln x dx. Or ∫₁ᵉ (x − 1) dx = [x²/2 − x]₁ᵉ = e²/2 − e + 1/2, et ∫₁ᵉ ln x dx = [x ln x − x]₁ᵉ = 0 − (−1) = 1. Donc A = (e²/2 − e + 1/2) − (e²/4 + 1/4) + 1 = (e²/4 − e + 5/4) u.a.

_Le correcteur cherche : la fonction du haut moins celle du bas, une primitive par morceau, puis l'unité._

5. **Contrôle.** A ≈ 0,38 u.a : ce nombre est positif, et la figure montre bien une partie plus petite qu'un carré de côté 1.

_Le correcteur cherche : un résultat positif et vraisemblable._

:::

::: piege
**Erreur : intégrer dans le mauvais ordre.** Une copie écrit : « Sur [1 ; e], (C) est au-dessous de Δ, donc A = ∫₁ᵉ (f(x) − x) dx = (−e²/4 + e − 5/4) u.a ». Elle tente parce que l'énoncé cite la courbe avant la droite. Mais ce nombre vaut environ −0,38, et une aire n'est jamais négative. L'intégrale porte sur la fonction du haut moins celle du bas : A = ∫₁ᵉ (x − f(x)) dx.
:::

::: methode

1. Position des deux courbes sur l'intervalle, démontrée ou citée.
2. Aire : intégrale de la fonction du haut moins celle du bas, bornes dans l'ordre croissant.
3. Intégration par parties : quatre fonctions, dérivées continues, crochet, seconde intégrale.
4. Unité : u.a ; si l'énoncé donne l'unité graphique, 1 u.a = ‖i⃗‖ × ‖j⃗‖, en cm².
5. Contrôle : un résultat positif et vraisemblable.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2023, exercice 4 : f(x) = x² + 1 + ln(1 − x) sur ]−∞ ; 1[. Le repère est orthonormé, d'unité graphique 3 cm, et T : y = −x + 1 est la tangente à C_f au point d'abscisse 0. On pose g(x) = f(x) + x − 1. Les questions précédentes établissent que g(α) = 0, avec 0,6 < α < 0,7, et que g(x) ≥ 0 sur [0 ; α]. Vérifier que 1/(1 − x) − 1 = x/(1 − x). Montrer, par une intégration par parties, que ∫₀^α ln(1 − x) dx = −α³. En déduire que l'aire 𝒜 de la partie limitée par C_f, T et les droites x = 0 et x = α vaut (3/2)α²(3 − 4α) cm².

---

Pour x < 1 : 1/(1 − x) − 1 = (1 − (1 − x))/(1 − x) = x/(1 − x).

On pose u(x) = ln(1 − x) et v′(x) = 1, donc u′(x) = −1/(1 − x) et v(x) = x. u et v sont dérivables, à dérivées continues sur [0 ; α], car α < 1. Ainsi ∫₀^α ln(1 − x) dx = [x ln(1 − x)]₀^α + ∫₀^α x/(1 − x) dx.

D'après l'égalité vérifiée, ∫₀^α x/(1 − x) dx = ∫₀^α (1/(1 − x) − 1) dx = [−ln(1 − x) − x]₀^α = −ln(1 − α) − α. Donc ∫₀^α ln(1 − x) dx = α ln(1 − α) − ln(1 − α) − α = (α − 1) ln(1 − α) − α.

Or g(α) = α² + α + ln(1 − α) = 0, donc ln(1 − α) = −α² − α. Ainsi ∫₀^α ln(1 − x) dx = (α − 1)(−α² − α) − α = −α³ + α − α = −α³.

L'écart entre C_f et T est f(x) − (−x + 1) = g(x) ≥ 0 sur [0 ; α] : C_f est au-dessus de T. Donc 𝒜 = ∫₀^α (x² + x + ln(1 − x)) dx = α³/3 + α²/2 − α³ = α²/2 − 2α³/3, en u.a.

L'unité graphique est 3 cm, donc 1 u.a = 3 × 3 = 9 cm². Ainsi 𝒜 = 9(α²/2 − 2α³/3) = (9/2)α² − 6α³ = (3/2)α²(3 − 4α) cm².

**Compte tes points** (6 éléments attendus) :

- même dénominateur pour l'égalité à vérifier ;
- quatre fonctions, dérivées continues, crochet ;
- l'égalité vérifiée, réutilisée pour la seconde intégrale ;
- ln(1 − α) remplacé grâce à g(α) = 0 ;
- C_f au-dessus de T, avec g(x) ≥ 0 cité, avant l'intégrale de l'aire ;
- 1 u.a = 9 cm², puis la forme demandée.

:::

::: retenir
Une aire commence par une position et finit par une unité.
:::

## 🔁 Suite récurrente : récurrence, convergence, limite

Session de contrôle 2023, exercice 2 : u₀ = 3 et, pour tout n ∈ ℕ, uₙ₊₁ = 1 + (1/3)(uₙ − 1)². On demande de montrer par récurrence que 1 ≤ uₙ ≤ 4, puis que uₙ₊₁ − uₙ = (1/3)(uₙ − 1)(uₙ − 4), d'en déduire que la suite est décroissante, puis de montrer qu'elle converge vers 1. On pose enfin vₙ = ln((uₙ − 1)/3) : on montre que (vₙ) est géométrique et l'on exprime vₙ en fonction de n. Que faut-il écrire avant chaque « donc » ?

::: exemple La copie modèle

1. **Récurrence.** Pour n = 0 : u₀ = 3 et 1 ≤ 3 ≤ 4, la propriété est vraie. Soit n ∈ ℕ ; je suppose que 1 ≤ uₙ ≤ 4. Alors 0 ≤ uₙ − 1 ≤ 3 et, la fonction carré étant croissante sur [0 ; +∞[, 0 ≤ (uₙ − 1)² ≤ 9. Donc 0 ≤ (1/3)(uₙ − 1)² ≤ 3, et 1 ≤ uₙ₊₁ ≤ 4. Par récurrence, 1 ≤ uₙ ≤ 4 pour tout n ∈ ℕ.

_Le correcteur cherche : le rang 0, l'hypothèse pour un n, le rang n + 1, puis « pour tout n »._

2. **Variation.** uₙ₊₁ − uₙ = (1/3)(uₙ − 1)² − (uₙ − 1) = (1/3)(uₙ − 1)(uₙ − 1 − 3) = (1/3)(uₙ − 1)(uₙ − 4). D'après la question précédente, uₙ − 1 ≥ 0 et uₙ − 4 ≤ 0, donc uₙ₊₁ − uₙ ≤ 0 pour tout n : la suite (uₙ) est décroissante.

_Le correcteur cherche : le facteur commun, puis le signe de chaque facteur avec sa raison._

3. **Convergence.** (uₙ) est décroissante et minorée par 1, donc elle converge vers un réel ℓ. De plus, pour tout n, 1 ≤ uₙ ≤ u₀ = 3, donc 1 ≤ ℓ ≤ 3.

_Le correcteur cherche : les deux mots « décroissante » et « minorée », puis l'encadrement de ℓ._

4. **Limite.** uₙ₊₁ = h(uₙ), avec h(x) = 1 + (1/3)(x − 1)² continue sur ℝ, donc h(ℓ) = ℓ. Cela s'écrit (1/3)(ℓ − 1)(ℓ − 4) = 0, d'où ℓ = 1 ou ℓ = 4. Comme ℓ ≤ 3, je rejette 4 : la suite (uₙ) converge vers 1.

_Le correcteur cherche : la continuité de h, l'équation h(ℓ) = ℓ, puis la raison du rejet._

5. **Suite auxiliaire.** u₀ − 1 = 2 > 0, et si uₙ − 1 > 0, alors uₙ₊₁ − 1 = (1/3)(uₙ − 1)² > 0 : par récurrence, uₙ − 1 > 0 pour tout n, donc vₙ existe. De plus (uₙ₊₁ − 1)/3 = ((uₙ − 1)/3)², donc vₙ₊₁ = ln(((uₙ − 1)/3)²) = 2vₙ. La suite (vₙ) est géométrique de raison 2 et de premier terme v₀ = ln(2/3), donc vₙ = 2ⁿ ln(2/3).

_Le correcteur cherche : la relation entre vₙ₊₁ et vₙ, la raison, le premier terme, puis vₙ._

:::

::: piege
**Erreur : prendre le minorant pour la limite.** Une copie écrit : « (uₙ) est décroissante et minorée par 1, donc elle converge vers 1 ». Elle tente parce que la conclusion est juste. Mais la suite de terme général 2 + 1/(n + 1) est aussi décroissante et minorée par 1, et elle converge vers 2. Le théorème donne l'existence de la limite, pas sa valeur. La valeur vient de l'équation h(ℓ) = ℓ.
:::

::: methode

1. Récurrence : rang 0, hypothèse pour un n, rang n + 1, conclusion pour tout n.
2. Variation : signe de uₙ₊₁ − uₙ pour tout n, avec sa raison.
3. Convergence : décroissante et minorée, ou croissante et majorée ; puis encadrement de ℓ.
4. Limite : fonction continue, équation vérifiée par ℓ, rejet justifié s'il y a deux solutions.
5. Suite auxiliaire : vₙ₊₁ en fonction de vₙ, raison, premier terme, puis vₙ en fonction de n.

:::

::: verifie Rédige sur ta feuille
Session principale 2022, exercice 2 : u₀ = 2 et uₙ₊₁ = (2uₙ − 1)/uₙ. Montrer par récurrence que uₙ > 1. Montrer que uₙ₊₁ − uₙ = −(uₙ − 1)²/uₙ, puis que (uₙ) converge, et calculer sa limite. On pose vₙ = 1/(uₙ − 1) : montrer que (vₙ) est arithmétique de raison 1, puis que uₙ = (n + 2)/(n + 1). On pose enfin Sₙ = ln(u₀) + ln(u₁) + … + ln(uₙ) : montrer que Sₙ = ln(n + 2), et trouver le plus petit entier n tel que Sₙ > 10.

---

Pour n = 0 : u₀ = 2 > 1, vrai. Soit n ∈ ℕ ; je suppose que uₙ > 1. Alors uₙ₊₁ − 1 = (2uₙ − 1 − uₙ)/uₙ = (uₙ − 1)/uₙ > 0, donc uₙ₊₁ > 1. Par récurrence, uₙ > 1 pour tout n ∈ ℕ.

uₙ₊₁ − uₙ = (2uₙ − 1 − uₙ²)/uₙ = −(uₙ − 1)²/uₙ. Comme uₙ > 1, cette différence est strictement négative pour tout n : (uₙ) est décroissante.

(uₙ) est décroissante et minorée par 1, donc elle converge vers un réel ℓ, avec ℓ ≥ 1. La fonction x ↦ (2x − 1)/x est continue sur [1 ; +∞[, donc ℓ = (2ℓ − 1)/ℓ. Ainsi ℓ² − 2ℓ + 1 = 0, soit (ℓ − 1)² = 0 : la limite est 1.

Comme uₙ − 1 > 0, vₙ existe pour tout n. De plus vₙ₊₁ = 1/(uₙ₊₁ − 1) = uₙ/(uₙ − 1) = 1 + 1/(uₙ − 1) = vₙ + 1. (vₙ) est arithmétique de raison 1 et de premier terme v₀ = 1, donc vₙ = n + 1. De vₙ(uₙ − 1) = 1, on tire uₙ = 1 + 1/(n + 1) = (n + 2)/(n + 1).

Pour tout entier k, ln(uₖ) = ln(k + 2) − ln(k + 1). En additionnant de k = 0 à k = n, les termes intermédiaires se simplifient : Sₙ = ln(n + 2) − ln 1 = ln(n + 2).

Sₙ > 10 ⟺ n + 2 > e¹⁰ ⟺ n > e¹⁰ − 2 ≈ 22 024,5. Le plus petit entier est n = 22 025.

**Compte tes points** (6 éléments attendus) :

- rang 0, hypothèse, rang n + 1, conclusion pour tout n ;
- signe de la différence, avec uₙ > 1 cité ;
- « décroissante et minorée par 1 », puis continuité et équation en ℓ ;
- raison, premier terme, vₙ, puis retour à uₙ ;
- somme écrite avec des différences qui se simplifient ;
- inéquation résolue avec e¹⁰, puis l'entier.

:::

::: retenir
« Monotone et bornée du bon côté » donne l'existence de la limite ; sa valeur demande un autre argument, comme l'équation en ℓ.
:::

## 🧭 Complexes : équation, forme exponentielle, quadrilatère

Session principale 2019, exercice 2 : (E) : z² − (1 + i√3)(1 − i)z + 2√3 = 0. On demande de vérifier que 1 − i est une solution de (E), puis d'en déduire l'autre. Dans un repère orthonormé direct (O, u⃗, v⃗), A, B et C ont pour affixes z_A = 1 − i, z_B = √3 + i√3 et z_C = 2√2 e^(iπ/12). On demande la forme exponentielle de z_A et de 1 + i√3, de vérifier que z_B = (i√3)z_A, d'en déduire que z_A + z_B = z_C, puis de montrer que OACB est un rectangle. Comment passer des affixes à une phrase de géométrie ?

::: figure OACB : le côté [AC] est parallèle à [OB] et de même longueur, et l'angle en O est droit.
<svg viewBox="0 0 290 260"><title>Plan complexe : points O, A(1 − i), B(√3 + i√3) et C</title><g stroke="#0f172a" stroke-width="1.6" fill="none"><path d="M10 150 L280 150"/><path d="M50 250 L50 12"/></g><path d="M272 145 L280 150 L272 155" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M45 20 L50 12 L55 20" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M50 150 L120 220 L241.2 98.8 L171.2 28.8 Z" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><path d="M58.4 158.4 L66.8 150 L58.4 141.6" fill="none" stroke="#0f172a" stroke-width="1.4"/><g stroke="#0f172a" stroke-width="1.6"><path d="M120 145 L120 155"/><path d="M45 80 L55 80"/><path d="M45 220 L55 220"/></g><circle cx="50" cy="150" r="4" fill="#0f172a"/><circle cx="120" cy="220" r="4" fill="#0f172a"/><circle cx="171.2" cy="28.8" r="4" fill="#0f172a"/><circle cx="241.2" cy="98.8" r="4" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="38" y="168" text-anchor="middle" fill="#0f172a" font-size="15">O</text><text x="124" y="242" text-anchor="middle" fill="#0f172a" font-size="15">A</text><text x="175.2" y="16.8" text-anchor="middle" fill="#0f172a" font-size="15">B</text><text x="255.2" y="88.8" text-anchor="middle" fill="#0f172a" font-size="15">C</text><text x="122" y="138" text-anchor="middle" fill="#0f172a" font-size="13">1</text><text x="32" y="85" text-anchor="middle" fill="#0f172a" font-size="13">1</text><text x="30" y="225" text-anchor="middle" fill="#0f172a" font-size="13">−1</text></g></svg>
:::

::: exemple La copie modèle

1. **Solution donnée.** (1 − i)² = 1 − 2i + i² = −2i, donc (1 − i)² − (1 + i√3)(1 − i)² + 2√3 = −2i + 2i(1 + i√3) + 2√3 = −2i + 2i − 2√3 + 2√3 = 0. Donc 1 − i est une solution de (E).

_Le correcteur cherche : z remplacé partout, puis un calcul qui finit par 0._

2. **Autre solution.** Le produit des deux solutions de az² + bz + c = 0 est c/a, ici 2√3. Donc l'autre solution est 2√3/(1 − i) = 2√3(1 + i)/2 = √3 + i√3.

_Le correcteur cherche : la propriété citée, puis la forme algébrique._

3. **Formes exponentielles.** |1 − i| = √2 et 1 − i = √2(√2/2 − i√2/2), donc z_A = √2 e^(−iπ/4). |1 + i√3| = 2 et 1 + i√3 = 2(1/2 + i√3/2), donc 1 + i√3 = 2e^(iπ/3).

_Le correcteur cherche : le module, puis le cosinus et le sinus lus ensemble._

4. **Relations.** (i√3)z_A = i√3 − i²√3 = √3 + i√3 = z_B. Donc z_A + z_B = (1 + i√3)z_A = 2e^(iπ/3) × √2 e^(−iπ/4) = 2√2 e^(i(π/3 − π/4)) = 2√2 e^(iπ/12) = z_C.

_Le correcteur cherche : z_A mis en facteur, les modules multipliés, les arguments additionnés._

5. **Rectangle.** z_C = z_A + z_B, donc OC⃗ = OA⃗ + OB⃗ : OACB est un parallélogramme. De plus z_B/z_A = i√3 est imaginaire pur, donc les vecteurs OA⃗ et OB⃗ sont orthogonaux. Un parallélogramme qui a un angle droit, ici en O, est un rectangle : OACB est un rectangle.

_Le correcteur cherche : le parallélogramme d'abord, puis « imaginaire pur », « orthogonaux » et le sommet._

:::

::: piege
**Erreur : conclure avec une seule propriété.** Une copie écrit : « z_B/z_A = i√3 est imaginaire pur, donc (OA) et (OB) sont perpendiculaires. Donc OACB est un rectangle ». Elle tente parce que la conclusion est juste. Mais un quadrilatère peut avoir un seul angle droit. La ligne qui manque est « z_C = z_A + z_B, donc OACB est un parallélogramme ».
:::

::: methode

1. Solution donnée : remplacer z, calculer, arriver à 0.
2. Autre solution : produit c/a ou somme −b/a, propriété citée. Sans solution connue : Δ, une de ses racines carrées, puis les deux solutions.
3. Forme exponentielle : module, puis cosinus et sinus ensemble, puis argument.
4. Quotient de deux affixes : le module compare des longueurs, l'argument donne un angle, imaginaire pur donne l'orthogonalité.
5. Quadrilatère : parallélogramme d'abord, par une égalité de vecteurs ; ensuite un angle droit, des côtés égaux, ou les deux.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2022, exercice 2 : vérifier que (2√3 + 2i)² = 8 + 8i√3, puis résoudre z² − 2i√3 z − 5 − 2i√3 = 0. E, F et G ont pour affixes z_E = 1, z_F = √3 + i(1 + √3) et z_G = −√3 + i(−1 + √3). Vérifier que z_G − 1 = i(z_F − 1), en déduire que EFG est rectangle et isocèle en E, déterminer l'affixe du milieu H de [FG], puis montrer que le cercle de centre H et de rayon 2 est circonscrit au triangle EFG.

---

(2√3 + 2i)² = 12 + 8i√3 + 4i² = 12 + 8i√3 − 4 = 8 + 8i√3.

Δ = (−2i√3)² + 4(5 + 2i√3) = −12 + 20 + 8i√3 = 8 + 8i√3 = (2√3 + 2i)². Donc 2√3 + 2i est une racine carrée de Δ, et les solutions sont (2i√3 + 2√3 + 2i)/2 = √3 + i(1 + √3) et (2i√3 − 2√3 − 2i)/2 = −√3 + i(−1 + √3). L'ensemble des solutions est {√3 + i(1 + √3) ; −√3 + i(−1 + √3)}.

i(z_F − 1) = i(√3 − 1) + i²(1 + √3) = −1 − √3 + i(√3 − 1), et z_G − 1 = −√3 − 1 + i(−1 + √3) : les deux nombres sont égaux.

Donc (z_G − z_E)/(z_F − z_E) = i. Son module est 1, donc EG = EF. Il est imaginaire pur, donc EF⃗ et EG⃗ sont orthogonaux. Le triangle EFG est rectangle et isocèle en E.

z_H = (z_F + z_G)/2 = (i(1 + √3) + i(−1 + √3))/2 = i√3.

EFG est rectangle en E, donc le milieu H de l'hypoténuse [FG] est le centre de son cercle circonscrit. Son rayon est HE = |1 − i√3| = √(1 + 3) = 2. Le cercle de centre H et de rayon 2 est donc circonscrit au triangle EFG.

**Compte tes points** (6 éléments attendus) :

- carré développé, avec i² = −1 ;
- Δ reconnu comme un carré, puis l'ensemble des solutions ;
- les deux membres calculés et comparés ;
- quotient égal à i : module 1 et imaginaire pur, chacun traduit ;
- affixe du milieu ;
- hypoténuse [FG] citée, puis le rayon calculé.

:::

::: retenir
Un calcul d'affixes se termine toujours par une phrase de géométrie, avec le sommet nommé.
:::

## 📦 Espace : plan par trois points, aire, distance, volume

Session principale 2023, exercice 2 : dans un repère orthonormé direct (O, i⃗, j⃗, k⃗), A(1 ; −2 ; 3), B(1 ; 0 ; 5) et C(3 ; −2 ; 3). On demande AB⃗ ∧ AC⃗, puis de montrer que l'aire 𝒜 du triangle ABC est 2√2 et qu'une équation du plan 𝒫 passant par A, B et C est y − z + 5 = 0. On calcule ensuite la distance de D(1 ; 2 ; 3) à 𝒫, et l'on en déduit le volume v du tétraèdre ABCD. Quel calcul sert à toutes les questions ?

::: exemple La copie modèle

1. **Produit vectoriel.** AB⃗(0 ; 2 ; 2) et AC⃗(2 ; 0 ; 0). Donc AB⃗ ∧ AC⃗ a pour composantes (2 × 0 − 2 × 0 ; 2 × 2 − 0 × 0 ; 0 × 0 − 2 × 2) = (0 ; 4 ; −4).

_Le correcteur cherche : les deux vecteurs, puis les trois composantes détaillées._

2. **Aire.** 𝒜 = (1/2)‖AB⃗ ∧ AC⃗‖ = (1/2)√(0² + 4² + (−4)²) = (1/2) × 4√2 = 2√2.

_Le correcteur cherche : la formule avec son facteur 1/2, puis la norme._

3. **Équation du plan.** AB⃗ ∧ AC⃗ ≠ 0⃗, donc A, B et C ne sont pas alignés : ils déterminent le plan 𝒫, et n⃗(0 ; 1 ; −1) = (1/4)(AB⃗ ∧ AC⃗) est un vecteur normal à 𝒫. M(x ; y ; z) ∈ 𝒫 ⟺ AM⃗ . n⃗ = 0 ⟺ (y + 2) − (z − 3) = 0 ⟺ y − z + 5 = 0.

_Le correcteur cherche : « non alignés », le vecteur normal, puis l'équivalence avec AM⃗ . n⃗ = 0._

4. **Distance.** d(D, 𝒫) = |2 − 3 + 5|/√(0² + 1² + (−1)²) = 4/√2 = 2√2.

_Le correcteur cherche : la valeur absolue en haut, la racine carrée en bas._

5. **Volume.** Dans le tétraèdre ABCD, la hauteur issue de D est d(D, 𝒫) et la base est ABC. Donc v = (1/3) × 𝒜 × d(D, 𝒫) = (1/3) × 2√2 × 2√2 = 8/3.

_Le correcteur cherche : la base et la hauteur nommées, le facteur 1/3, puis la valeur._

:::

::: piege
**Erreur : oublier la racine carrée au dénominateur.** Une copie écrit : « d(D, 𝒫) = |2 − 3 + 5|/(0² + 1² + (−1)²) = 4/2 = 2 ». Elle tente parce que les trois carrés sont justes. Mais on divise par la norme du vecteur normal, donc par √2 : la distance est 4/√2 = 2√2. L'erreur coûte aussi le volume, qui utilise cette distance.
:::

::: methode

1. Deux vecteurs, puis les trois composantes de leur produit vectoriel.
2. Aire du triangle : la moitié de la norme du produit vectoriel.
3. Plan : produit vectoriel non nul, donc points non alignés ; vecteur normal ; AM⃗ . n⃗ = 0.
4. Distance à un plan : valeur absolue en haut, racine carrée en bas.
5. Volume du tétraèdre : (1/3) × aire de la base × hauteur, chacune nommée.

:::

::: verifie Rédige sur ta feuille
Session principale 2022, exercice 1 : A(−1 ; −1 ; −1), B(−2 ; −1 ; 0), C(1 ; 1 ; −5) et N⃗(1 ; 1 ; 1), dans un repère orthonormé direct. Vérifier que AB⃗ ∧ AC⃗ = −2N⃗, en déduire que A, B et C ne sont pas alignés, puis montrer qu'une équation du plan P passant par A, B et C est x + y + z + 3 = 0. On donne E(1 ; 0 ; 2) et H(−1 ; −2 ; 0). Vérifier que HE⃗ = 2N⃗, en déduire que H est le projeté orthogonal de E sur P, puis calculer le volume du tétraèdre EABC.

---

AB⃗(−1 ; 0 ; 1) et AC⃗(2 ; 2 ; −4). AB⃗ ∧ AC⃗ a pour composantes (0 × (−4) − 1 × 2 ; 1 × 2 − (−1) × (−4) ; (−1) × 2 − 0 × 2) = (−2 ; −2 ; −2), donc AB⃗ ∧ AC⃗ = −2N⃗.

Ce vecteur n'est pas nul, donc AB⃗ et AC⃗ ne sont pas colinéaires : A, B et C ne sont pas alignés.

N⃗ est un vecteur normal à P. M(x ; y ; z) ∈ P ⟺ AM⃗ . N⃗ = 0 ⟺ (x + 1) + (y + 1) + (z + 1) = 0 ⟺ x + y + z + 3 = 0.

HE⃗ a pour composantes (1 + 1 ; 0 + 2 ; 2 − 0) = (2 ; 2 ; 2), donc HE⃗ = 2N⃗ : la droite (EH) est perpendiculaire à P. De plus −1 − 2 + 0 + 3 = 0, donc H ∈ P. Ainsi H est le projeté orthogonal de E sur P.

La hauteur issue de E est donc EH = ‖2N⃗‖ = 2√3. L'aire de la base ABC est (1/2)‖−2N⃗‖ = √3. Le volume est (1/3) × √3 × 2√3 = 2.

**Compte tes points** (6 éléments attendus) :

- deux vecteurs, puis trois composantes ;
- vecteur non nul, donc non colinéaires, donc non alignés ;
- AM⃗ . N⃗ = 0, développé ;
- HE⃗ colinéaire à N⃗ ;
- H ∈ P, vérifié dans l'équation ;
- aire √3, hauteur 2√3, puis le volume.

:::

::: retenir
Le produit vectoriel AB⃗ ∧ AC⃗ donne trois choses : le plan existe, sa normale, et l'aire du triangle.
:::

## 🌐 Sphère et plan : comparer, centrer, conclure

Session de contrôle 2020, exercice 3 : dans un repère orthonormé de l'espace, P : 2x + 2y − z + 7 = 0, et S est l'ensemble des points M(x ; y ; z) tels que x² + y² + z² − 6x + 2y − 4z − 11 = 0. On demande de montrer que S est la sphère de centre I(3 ; −1 ; 2) et de rayon 5, puis que P coupe S suivant le cercle (ζ) de centre H(1 ; −3 ; 3) et de rayon 4. Plus loin, le sujet étudie une droite Δ du plan P : elle passe par le point (−1 ; 0 ; 5), noté E ici, et a pour vecteur directeur u⃗(−2 ; 1 ; −2). On montre qu'elle est tangente à (ζ). Dans quel ordre écrire ces résultats ?

::: figure Vue de profil : IH = 3 et IM = 5, donc HM = 4. Le centre du cercle est H, pas I.
<svg viewBox="0 0 300 250"><title>Coupe de la sphère S par un plan contenant I et H</title><path d="M150 118 L150 184 L238 184 Z" fill="#0f6e56" opacity="0.14"/><circle cx="150" cy="118" r="110" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M14 184 L286 184" stroke="#b45309" stroke-width="2.2" fill="none"/><path d="M150 118 L150 184" stroke="#0f6e56" stroke-width="2.4" fill="none"/><path d="M150 118 L238 184" stroke="#0f6e56" stroke-width="2.4" fill="none"/><path d="M150 173 L161 173 L161 184" stroke="#0f172a" stroke-width="1.4" fill="none"/><circle cx="150" cy="118" r="4" fill="#0f172a"/><circle cx="150" cy="184" r="4" fill="#0f172a"/><circle cx="238" cy="184" r="4" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="146" y="106" text-anchor="middle" fill="#0f172a" font-size="15">I</text><text x="136" y="204" text-anchor="middle" fill="#0f172a" font-size="15">H</text><text x="256" y="204" text-anchor="middle" fill="#0f172a" font-size="15">M</text><text x="24" y="174" text-anchor="middle" fill="#b45309" font-size="15">P</text><text x="134" y="156" text-anchor="middle" fill="#0f6e56" font-size="15">3</text><text x="208" y="142" text-anchor="middle" fill="#0f6e56" font-size="15">5</text><text x="196" y="204" text-anchor="middle" fill="#0f6e56" font-size="15">4</text><text x="246" y="40" text-anchor="middle" fill="#0f172a" font-size="15">S</text></g></svg>
:::

::: exemple La copie modèle

1. **Sphère.** M ∈ S ⟺ (x − 3)² − 9 + (y + 1)² − 1 + (z − 2)² − 4 − 11 = 0 ⟺ (x − 3)² + (y + 1)² + (z − 2)² = 25 ⟺ IM = 5. Donc S est la sphère de centre I(3 ; −1 ; 2) et de rayon R = √25 = 5.

_Le correcteur cherche : les trois carrés complétés, le second membre positif, puis la racine pour R._

2. **Comparaison.** d(I, P) = |2 × 3 + 2 × (−1) − 2 + 7|/√(2² + 2² + (−1)²) = 9/3 = 3. Comme 3 < 5, P coupe S suivant un cercle.

_Le correcteur cherche : la distance, puis sa comparaison écrite avec R._

3. **Centre du cercle.** 2 × 1 + 2 × (−3) − 3 + 7 = 0, donc H ∈ P. De plus IH⃗(−2 ; −2 ; 1) = −n⃗, où n⃗(2 ; 2 ; −1) est normal à P. Donc H est le projeté orthogonal de I sur P : c'est le centre du cercle.

_Le correcteur cherche : les deux conditions, H ∈ P et IH⃗ colinéaire à n⃗._

4. **Rayon.** r = √(R² − d²) = √(25 − 9) = 4. Donc P coupe S suivant le cercle (ζ) de centre H(1 ; −3 ; 3) et de rayon 4.

_Le correcteur cherche : la relation de Pythagore, puis une phrase avec le centre et le rayon._

5. **Tangente.** HE⃗(−2 ; 3 ; 2) et HE⃗ ∧ u⃗ = (−8 ; −8 ; 4), de norme √(64 + 64 + 16) = 12. Comme ‖u⃗‖ = √(4 + 1 + 4) = 3, d(H, Δ) = ‖HE⃗ ∧ u⃗‖/‖u⃗‖ = 12/3 = 4. Δ est une droite de P, à une distance de H égale au rayon : elle est tangente à (ζ).

_Le correcteur cherche : la formule de la distance à une droite, puis la comparaison avec le rayon, dans le plan P._

:::

::: piege
**Erreur : donner au cercle le centre de la sphère.** Une copie écrit : « d(I, P) = 3 < 5, donc P coupe S suivant le cercle de centre I et de rayon √(25 − 9) = 4 ». Elle tente parce que, dans d'autres sujets, le plan passe par le centre de la sphère, et les deux centres sont alors confondus. Mais ici d(I, P) = 3 ≠ 0, donc I n'est pas dans P : il ne peut pas être le centre d'un cercle de P. Le centre est H, projeté orthogonal de I sur P.
:::

::: methode

1. Sphère : carrés complétés, centre, second membre positif, racine pour R.
2. Distance d du centre au plan, comparée à R : d > R, vide ; d = R, plan tangent ; d < R, cercle.
3. Centre du cercle : projeté orthogonal du centre de la sphère sur le plan, avec les deux conditions.
4. Rayon du cercle : √(R² − d²), puis une phrase complète.
5. Avec un paramètre : traiter tous les cas, égalité comprise.

:::

::: verifie Rédige sur ta feuille
Session principale 2018, exercice 2 : P : x + z = 0 dans un repère orthonormé direct. Δ est la droite perpendiculaire à P en A(1 ; 2 ; −1), et I_α(α + 1 ; 2 ; α − 1) est un point de Δ, où α est un réel. Montrer que d(I_α, P) = √2|α|. (S_α) est la sphère de centre I_α et de rayon 2√2 : déterminer, suivant les valeurs de α, la position relative de (S_α) et de P. Pour quelles valeurs de α le point B(2 ; 0 ; −2) appartient-il à (S_α) ? Caractériser alors l'intersection de (S_α) et de P.

---

d(I_α, P) = |α + 1 + α − 1|/√(1² + 0² + 1²) = |2α|/√2 = √2|α|.

On compare √2|α| à 2√2, c'est-à-dire |α| à 2 :

- si |α| > 2, soit α < −2 ou α > 2, la distance est supérieure au rayon : (S_α) et P n'ont aucun point commun ;
- si |α| = 2, soit α = −2 ou α = 2, la distance est égale au rayon : P est tangent à (S_α) ;
- si |α| < 2, soit −2 < α < 2, la distance est inférieure au rayon : P coupe (S_α) suivant un cercle.

B ∈ (S_α) ⟺ I_αB² = 8 ⟺ (1 − α)² + (−2)² + (−1 − α)² = 8 ⟺ 2α² + 6 = 8 ⟺ α² = 1 ⟺ α = 1 ou α = −1.

Pour α = 1 et pour α = −1, d(I_α, P) = √2 < 2√2 : l'intersection est un cercle. Son centre est le projeté orthogonal de I_α sur P. Or Δ passe par I_α, elle est perpendiculaire à P, et elle coupe P en A : ce projeté est A. Le rayon est √(8 − 2) = √6. L'intersection est donc le cercle de P de centre A et de rayon √6.

**Compte tes points** (6 éléments attendus) :

- distance avec la valeur absolue de α ;
- comparaison ramenée à |α| et 2 ;
- les trois cas, avec les deux valeurs de l'égalité ;
- I_αB² calculé, puis les deux valeurs de α ;
- centre A justifié par la droite Δ ;
- rayon √6, puis la phrase complète.

:::

::: retenir
La distance dit s'il y a un cercle, le projeté orthogonal donne son centre, Pythagore donne son rayon.
:::

## 🎲 Probabilités : arbre, sachant, loi

Session principale 2020, exercice 1 : une urne U₁ contient trois boules blanches et deux noires, une urne U₂ une blanche et deux noires, indiscernables au toucher. On tire une boule de U₁ et on la met dans U₂, puis on tire une boule de U₂ et on la met dans U₁. B₁ et B₂ désignent « la boule tirée de U₁ est blanche » et « la boule tirée de U₂ est blanche ». On demande de vérifier que p(B₂/B₁) = 0,5, de compléter l'arbre, de montrer que p(B₂) = 0,4, puis de calculer p(B₁/B₂). X est le nombre de boules noires restant dans U₂ à la fin : on demande sa loi et son espérance. Comment présenter ces calculs ?

::: figure L'arbre complété : à chaque nœud, la somme des branches vaut 1.
<svg viewBox="0 0 320 240"><title>Arbre pondéré des deux tirages</title><g stroke="#0f172a" stroke-width="1.8" fill="none"><path d="M20 120 L112 64"/><path d="M20 120 L112 176"/><path d="M152 58 L252 32"/><path d="M152 64 L252 88"/><path d="M152 176 L252 150"/><path d="M152 182 L252 208"/></g><circle cx="20" cy="120" r="4" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="132" y="66" text-anchor="middle" fill="#0f172a" font-size="15">B₁</text><text x="132" y="184" text-anchor="middle" fill="#0f172a" font-size="15">B̄₁</text><text x="272" y="36" text-anchor="middle" fill="#0f172a" font-size="15">B₂</text><text x="272" y="94" text-anchor="middle" fill="#0f172a" font-size="15">B̄₂</text><text x="272" y="154" text-anchor="middle" fill="#0f172a" font-size="15">B₂</text><text x="272" y="214" text-anchor="middle" fill="#0f172a" font-size="15">B̄₂</text><text x="60" y="80" text-anchor="middle" fill="#0f6e56" font-size="14">0,6</text><text x="60" y="170" text-anchor="middle" fill="#0f6e56" font-size="14">0,4</text><text x="200" y="34" text-anchor="middle" fill="#0f6e56" font-size="14">0,5</text><text x="200" y="96" text-anchor="middle" fill="#0f6e56" font-size="14">0,5</text><text x="200" y="152" text-anchor="middle" fill="#0f6e56" font-size="14">0,25</text><text x="200" y="216" text-anchor="middle" fill="#0f6e56" font-size="14">0,75</text></g></svg>
:::

::: exemple La copie modèle

1. **Arbre.** p(B₁) = 3/5 = 0,6 et p(B̄₁) = 0,4. Si B₁ est réalisé, U₂ contient deux blanches et deux noires : p(B₂/B₁) = 2/4 = 0,5. Sinon, U₂ contient une blanche et trois noires : p(B₂/B̄₁) = 1/4 = 0,25. Les autres branches se complètent à 1.

_Le correcteur cherche : le contenu de U₂ dans chaque cas, puis l'arbre complet._

2. **Probabilités totales.** {B₁, B̄₁} est une partition de l'univers, donc p(B₂) = p(B₁) × p(B₂/B₁) + p(B̄₁) × p(B₂/B̄₁) = 0,6 × 0,5 + 0,4 × 0,25 = 0,3 + 0,1 = 0,4.

_Le correcteur cherche : le mot « partition », la formule, puis les deux produits._

3. **Sachant B₂.** p(B₁/B₂) = p(B₁ ∩ B₂)/p(B₂) = 0,3/0,4 = 0,75.

_Le correcteur cherche : le quotient, avec p(B₂) au dénominateur._

4. **Loi de X.** Au départ, U₂ a deux noires. X = 1 si l'on ajoute une blanche et retire une noire ; X = 3 si l'on ajoute une noire et retire une blanche ; X = 2 si les deux boules ont la même couleur.
   p(X = 1) = p(B₁ ∩ B̄₂) = 0,6 × 0,5 = 0,3 ;
   p(X = 2) = p(B₁ ∩ B₂) + p(B̄₁ ∩ B̄₂) = 0,3 + 0,4 × 0,75 = 0,6 ;
   p(X = 3) = p(B̄₁ ∩ B₂) = 0,4 × 0,25 = 0,1.

| Valeur k | p(X = k) |
| -------- | -------- |
| 1        | 0,3      |
| 2        | 0,6      |
| 3        | 0,1      |

La somme est 0,3 + 0,6 + 0,1 = 1.

_Le correcteur cherche : chaque valeur traduite en événement, le tableau, puis la somme égale à 1._

5. **Espérance.** E(X) = 1 × 0,3 + 2 × 0,6 + 3 × 0,1 = 1,8. En moyenne, il reste 1,8 boule noire dans U₂.

_Le correcteur cherche : la somme des produits écrite, puis la valeur._

:::

::: piege
**Erreur : oublier un chemin de l'arbre.** Une copie écrit : « X = 2 quand les deux boules tirées sont blanches, donc p(X = 2) = 0,3 », puis donne p(X = 1) = 0,3 et p(X = 3) = 0,1. Elle tente parce que ce chemin convient bien. Mais la somme vaut 0,7, et non 1 : il manque le chemin « deux noires », de probabilité 0,4 × 0,75 = 0,3. Donc p(X = 2) = 0,6.
:::

::: methode

1. Arbre : événements nommés, « sachant » ou « parmi » devient une branche, somme 1 à chaque nœud.
2. Probabilités totales : partition citée, un produit par chemin, puis la somme.
3. Sachant B : p(A/B) = p(A ∩ B)/p(B), avec p(B) au dénominateur.
4. Loi de X : une valeur, ses chemins, le tableau, la somme égale à 1 ; puis E(X).
5. Loi connue : la nommer avec ses paramètres (binomiale ou exponentielle) avant de calculer ; « au moins un » passe par « aucun ».

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2018, exercice 3 : un lot contient 50 % de bougies d'origine, dont 2 % sont défectueuses ; les autres sont adaptables, dont 20 % sont défectueuses. On prélève une bougie : montrer que la probabilité qu'elle soit non défectueuse est 0,89. On en prélève quatre, ce qu'on assimile à un tirage avec remise : quelle est la probabilité qu'elles soient toutes non défectueuses ? La durée de vie X, en kilomètres, d'une bougie non défectueuse suit une loi exponentielle de paramètre λ, de moyenne 40 000. Montrer que λ = 2,5 × 10⁻⁵. Calculer la probabilité qu'elle dure entre 20 000 et 40 000 km, puis, sachant qu'elle a duré 40 000 km, celle qu'elle dure 5 000 km de plus. Résultats arrondis au centième.

---

Soit O « la bougie est d'origine » et D « elle est défectueuse ». p(O) = p(Ō) = 0,5, p(D/O) = 0,02 et p(D/Ō) = 0,2.

{O, Ō} est une partition de l'univers, donc p(D) = 0,5 × 0,02 + 0,5 × 0,2 = 0,01 + 0,1 = 0,11. Donc p(D̄) = 1 − 0,11 = 0,89.

Les quatre prélèvements sont identiques et indépendants, à deux issues. Le nombre N de bougies non défectueuses suit donc la loi binomiale de paramètres 4 et 0,89, et p(N = 4) = 0,89⁴ ≈ 0,63.

La moyenne d'une loi exponentielle est 1/λ. Donc 1/λ = 40 000, et λ = 1/40 000 = 2,5 × 10⁻⁵.

p(20 000 ≤ X ≤ 40 000) = e^(−20 000λ) − e^(−40 000λ) = e^(−0,5) − e^(−1) ≈ 0,24.

p(X ≥ 45 000 / X ≥ 40 000) = p(X ≥ 45 000)/p(X ≥ 40 000) = e^(−1,125)/e^(−1) = e^(−0,125) ≈ 0,88.

**Compte tes points** (6 éléments attendus) :

- les quatre données traduites, dont deux « sachant » ;
- partition citée, somme de deux produits, puis le contraire ;
- loi binomiale justifiée et nommée, puis 0,89⁴ ;
- moyenne 1/λ, puis la valeur de λ ;
- différence de deux exponentielles ;
- quotient pour « sachant », puis e^(−0,125).

:::

::: retenir
Une probabilité se rédige en événements : on nomme, on cite la formule, on calcule, et une loi se contrôle par sa somme.
:::

> 🏆 Avant de rendre ta copie, relis-la avec les yeux du correcteur : chaque « donc » a sa raison, chaque résultat a sa phrase, et l'annexe est dans la copie.
