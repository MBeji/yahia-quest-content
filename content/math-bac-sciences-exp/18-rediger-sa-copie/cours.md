# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Le correcteur ne lit pas dans tes pensées : il note ce qui est écrit.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types, tirées des sujets officiels, et montre ce qu'une copie doit contenir : les hypothèses, les étapes, la justification, l'unité et la conclusion.

**Comment l'utiliser.** Prends du papier, un stylo et un chronomètre. Pour chaque section, lis la copie modèle, cache-la, puis rédige seul la question du bloc « à toi » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. Travaille une section par séance. La grille « compte tes points » est celle du portail, pas un barème du Ministère : les sujets de mathématiques impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer. « Justifier » : donner la raison (définition, théorème ou calcul). « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Calculer » : détailler le calcul jusqu'à la valeur. « Résoudre » : trouver toutes les solutions et les énoncer. « Interpréter graphiquement » : nommer une droite ou une direction de la courbe.

**Gérer les 3 heures.** L'épreuve est notée sur 20 et dure 180 minutes. Compte environ 8 minutes par point imprimé : un exercice à 3 points vaut 25 minutes, un exercice à 7,5 points vaut 60 minutes. Il te reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question bloque, admets son résultat, écris « on admet que… » et passe à la suivante.

## 🧭 Récurrence, convergence et limite d'une suite

La session de contrôle 2023 donne f(x) = x − ln(x + 2), puis la suite u₀ = 0, uₙ₊₁ = f(uₙ). Elle demande : « Montrer par récurrence que pour tout n ∈ ℕ, uₙ ≥ −1 », puis que la suite est décroissante, convergente, et de calculer sa limite. Comment enchaîner sans trou ?

::: exemple La copie modèle

Pour x ≥ −1, f′(x) = (x + 1)/(x + 2) ≥ 0, donc f est croissante sur [−1 ; +∞[.

1. **Initialisation.** u₀ = 0 et 0 ≥ −1 : la propriété est vraie au rang 0.

_Le correcteur cherche : le premier rang, avec sa valeur comparée à −1._

2. **Hérédité.** Soit n ∈ ℕ. Supposons uₙ ≥ −1 et montrons uₙ₊₁ ≥ −1. Comme f est croissante sur [−1 ; +∞[, f(uₙ) ≥ f(−1) = −1 − ln 1 = −1, c'est-à-dire uₙ₊₁ ≥ −1.

_Le correcteur cherche : « soit n », l'hypothèse, et la croissance de f citée sur le bon intervalle._

3. **Conclusion.** Par récurrence, pour tout n ∈ ℕ, uₙ ≥ −1.

_Le correcteur cherche : la conclusion écrite en entier, pour tout n._

4. **Sens de variation.** uₙ₊₁ − uₙ = −ln(uₙ + 2). Or uₙ ≥ −1, donc uₙ + 2 ≥ 1 et ln(uₙ + 2) ≥ 0 : la suite est décroissante.

_Le correcteur cherche : la différence, puis son signe justifié._

5. **Convergence.** La suite est décroissante et minorée par −1, donc elle converge vers un réel ℓ ≥ −1.

_Le correcteur cherche : le sens de variation, la borne, puis le théorème._

6. **Limite.** f est continue sur [−1 ; +∞[, donc ℓ = f(ℓ), c'est-à-dire ln(ℓ + 2) = 0, soit ℓ = −1.

_Le correcteur cherche : la continuité de f avant d'écrire ℓ = f(ℓ)._

:::

::: piege
**Erreur : la récurrence sans initialisation.** Une copie écrit « Soit n ∈ ℕ. Supposons uₙ ≥ −1. Comme f est croissante sur [−1 ; +∞[, uₙ₊₁ = f(uₙ) ≥ f(−1) = −1. Donc pour tout n, uₙ ≥ −1 ». Elle tente parce que l'hérédité est la partie difficile. Mais sans la ligne « u₀ = 0 ≥ −1 », rien ne démarre : ajoute-la avant l'hérédité.
:::

::: methode

1. Initialisation : le premier rang, calculé.
2. Hérédité : « soit n », l'hypothèse, la propriété de f avec son intervalle.
3. Conclusion par récurrence, écrite en entier.
4. Convergence : sens de variation et borne, puis le théorème.
5. Limite : continuité de f, puis ℓ = f(ℓ), dans le bon intervalle.

:::

::: verifie Rédige sur ta feuille
Session principale 2026. α est l'unique solution de f(x) = 0, où f(x) = x − 1/x + e^(x−1) est strictement croissante sur ]0 ; +∞[. On pose g(x) = x − f(x)/6, fonction croissante sur [1/2 ; 1], puis u₀ = 1 et uₙ₊₁ = g(uₙ). On admet 0,6 < α < 0,7. Montrer que α ≤ uₙ ≤ 1, que la suite est décroissante, puis convergente, et trouver sa limite.

---

u₀ = 1 et α ≤ 1 : la propriété est vraie au rang 0. Soit n ∈ ℕ, supposons α ≤ uₙ ≤ 1. Comme 1/2 < α ≤ uₙ ≤ 1 et g est croissante sur [1/2 ; 1] : g(α) ≤ uₙ₊₁ ≤ g(1). Or f(α) = 0 donne g(α) = α, et f(1) = 1 donne g(1) = 5/6 ≤ 1. Donc α ≤ uₙ₊₁ ≤ 1. Par récurrence, α ≤ uₙ ≤ 1 pour tout n.

uₙ₊₁ − uₙ = −f(uₙ)/6. Or uₙ ≥ α et f est croissante, donc f(uₙ) ≥ f(α) = 0 : la suite est décroissante. Décroissante et minorée par α, elle converge vers ℓ ∈ [α ; 1]. g est continue, donc ℓ = g(ℓ), soit f(ℓ) = 0, d'où ℓ = α.

**Compte tes points** (6 éléments attendus) :

- rang 0 vérifié ;
- hérédité avec la croissance de g ;
- g(α) = α et g(1) ≤ 1 ;
- signe de uₙ₊₁ − uₙ justifié ;
- théorème de convergence cité ;
- continuité, puis ℓ = α.

:::

::: retenir
Récurrence : initialisation, hérédité, conclusion ; limite : convergence prouvée, puis f continue, puis ℓ = f(ℓ).
:::

## 🎯 Une solution unique, puis son encadrement

Session de contrôle 2026 : f(x) = x + ln x + (ln x)/x sur ]0 ; +∞[. « Montrer que l'équation f(x) = 0 admet dans ]0 ; +∞[ une unique solution α. Vérifier que 0,7 < α < 0,8. » La question précédente a établi que f est strictement croissante. Que faut-il écrire avant de conclure ?

::: exemple La copie modèle

1. f est continue (somme et quotient de fonctions continues) et strictement croissante sur ]0 ; +∞[.

_Le correcteur cherche : les deux mots « continue » et « strictement », avec l'intervalle._

2. En 0⁺ : ln x → −∞ et (ln x)/x → −∞, donc f(x) → −∞. En +∞ : (ln x)/x → 0, donc f(x) → +∞. Ainsi f(]0 ; +∞[) = ℝ.

_Le correcteur cherche : l'intervalle image, obtenu par les limites._

3. 0 ∈ ℝ, donc l'équation f(x) = 0 admet une unique solution α dans ]0 ; +∞[.

_Le correcteur cherche : « 0 appartient à l'image », puis « unique »._

4. f(0,7) ≈ −0,17 < 0 et f(0,8) ≈ 0,30 > 0, donc 0,7 < α < 0,8.

_Le correcteur cherche : les deux valeurs, avec leurs signes, et l'encadrement._

:::

::: piege
**Erreur : deux signes contraires pour prouver l'unicité.** Une copie écrit « f est continue sur ]0 ; +∞[ et f(0,7) × f(0,8) < 0, donc f(x) = 0 a une solution unique ». Elle tente parce que le calcul est rapide. La continuité et ces signes donnent au moins une solution entre 0,7 et 0,8. L'unicité sur tout ]0 ; +∞[ vient de la stricte monotonie, à écrire.
:::

::: methode

1. Continuité sur l'intervalle.
2. Stricte monotonie (dérivée ou question précédente).
3. Intervalle image (limites ou valeurs aux bornes).
4. 0 (ou k) appartient à cet intervalle : solution unique.
5. Encadrement : deux images de signes contraires.

:::

::: verifie Rédige sur ta feuille
Session principale 2023 : f(x) = (x + 1)e^(−x) + x, strictement croissante sur ℝ. Montrer que f(x) = 0 admet une unique solution α et que −0,7 < α < −0,6.

---

f est continue et strictement croissante sur ℝ. Quand x tend vers −∞, x + 1 → −∞ et e^(−x) → +∞, donc f(x) → −∞. Quand x tend vers +∞, (x + 1)e^(−x) = x e^(−x) + e^(−x) → 0, donc f(x) → +∞. Ainsi f(ℝ) = ℝ, qui contient 0 : solution unique α. f(−0,7) ≈ −0,10 < 0 et f(−0,6) ≈ 0,13 > 0, donc −0,7 < α < −0,6.

**Compte tes points** (5 éléments attendus) :

- continuité sur ℝ ;
- stricte croissance ;
- les deux limites et l'image ℝ ;
- « unique solution » ;
- deux images signées.

:::

::: retenir
Continue, strictement monotone, 0 dans l'image : une seule solution ; deux signes contraires la placent.
:::

## 📈 Tableau de variation et lecture d'une limite

Session principale 2024 : f(x) = −(1/2)e^(2x) + e^x + 2x. On demande les limites en +∞ et −∞, leur interprétation graphique, l'asymptote Δ : y = 2x, puis le tableau de variation. Comment transformer un calcul en phrase sur la courbe ?

::: exemple La copie modèle

1. En +∞ : f(x) = e^(2x) (−1/2 + e^(−x) + 2x e^(−2x)). Or e^(−x) → 0 et x e^(−2x) → 0 : la parenthèse tend vers −1/2 et e^(2x) → +∞, donc f(x) → −∞.

_Le correcteur cherche : la forme indéterminée levée, pas seulement le résultat._

2. De même f(x)/x = (e^(2x)/x)(−1/2 + e^(−x) + 2x e^(−2x)) → −∞ car e^(2x)/x → +∞. La courbe admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

_Le correcteur cherche : la phrase géométrique, avec la direction et le voisinage._

3. En −∞ : e^x → 0, e^(2x) → 0 et 2x → −∞, donc f(x) → −∞. De plus f(x) − 2x = e^x − (1/2)e^(2x) → 0. La droite Δ : y = 2x est asymptote à la courbe au voisinage de −∞.

_Le correcteur cherche : la limite de la différence, égale à 0._

4. f′(x) = −e^(2x) + e^x + 2 = (e^x + 1)(2 − e^x). Comme e^x + 1 > 0, f′ a le signe de 2 − e^x : f croît sur ]−∞ ; ln 2] et décroît sur [ln 2 ; +∞[.

_Le correcteur cherche : le signe justifié facteur par facteur._

5. f(ln 2) = −2 + 2 + 2 ln 2 = 2 ln 2. Tableau de variation :

| x     | −∞  |     | ln 2   |     | +∞  |
| ----- | --- | --- | ------ | --- | --- |
| f′(x) |     | +   | 0      | −   |     |
| f(x)  | −∞  | ↗   | 2 ln 2 | ↘   | −∞  |

_Le correcteur cherche : les flèches, l'extremum et les limites reportées aux bouts._

:::

::: piege
**Erreur : appeler « asymptote » une branche parabolique.** Une copie écrit « f(x) → +∞ et f(x)/x → 0, donc la droite y = 0 est asymptote ». Elle tente parce que le mot « limite » évoque une droite. Si f(x) → ∞ et f(x)/x → 0, c'est une branche parabolique de direction (O, i⃗), pas une asymptote.
:::

::: methode

1. Chaque limite : lever l'indétermination par écrit.
2. Une phrase par limite : droite nommée ou direction, et voisinage.
3. Signe de f′ justifié.
4. Tableau complet : bornes, valeurs, limites.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2022 : f(x) = x ln x − (1/2) ln²x sur ]0 ; +∞[. Étudier les limites en 0⁺ et en +∞ et interpréter ; on admet f′(x) = 1 + ((x − 1) ln x)/x. Dresser le tableau de variation.

---

En 0⁺ : x ln x → 0 et ln²x → +∞, donc f(x) → −∞ : la droite x = 0 est asymptote à la courbe.

En +∞ : f(x) = x ln x (1 − (ln x)/(2x)). Or (ln x)/x → 0, donc la parenthèse tend vers 1 et f(x) → +∞. De même f(x)/x = ln x (1 − (ln x)/(2x)) → +∞ : branche parabolique de direction (O, j⃗) au voisinage de +∞.

Signe de f′ : x − 1 et ln x sont tous deux négatifs ou nuls sur ]0 ; 1], positifs ou nuls sur [1 ; +∞[. Donc (x − 1) ln x ≥ 0 et, comme x > 0, f′(x) ≥ 1 > 0 : f est strictement croissante.

| x     | 0⁺  |     | +∞  |
| ----- | --- | --- | --- |
| f′(x) |     | +   |     |
| f(x)  | −∞  | ↗   | +∞  |

**Compte tes points** (5 éléments attendus) :

- limite en 0⁺ et droite x = 0 ;
- limite en +∞ ;
- f(x)/x et la direction (O, j⃗) ;
- signe de f′ justifié ;
- tableau avec −∞ et +∞.

:::

::: retenir
Toute limite demandée « à interpréter » se termine par une phrase qui nomme une droite ou une direction.
:::

## 🧮 Intégration par parties et aire

Session principale 2023 : f(x) = (x + 1)e^(−x) + x, et Γ est la courbe de f′. « Montrer que ∫₋₁⁰ (x + 1)e^(−x) dx = e − 2 », puis calculer l'aire comprise entre les courbes, l'axe des ordonnées et la droite x = −1. Que faut-il justifier avant d'écrire une aire ?

::: exemple La copie modèle

1. On pose u(x) = x + 1 et v′(x) = e^(−x), donc u′(x) = 1 et v(x) = −e^(−x). u et v sont dérivables, à dérivées continues sur [−1 ; 0].

_Le correcteur cherche : les quatre fonctions écrites et la continuité des dérivées._

2. ∫₋₁⁰ (x + 1)e^(−x) dx = [−(x + 1)e^(−x)]₋₁⁰ + ∫₋₁⁰ e^(−x) dx = −1 + (e − 1) = e − 2.

_Le correcteur cherche : le crochet, puis le calcul détaillé jusqu'à e − 2._

3. f′(x) = e^(−x) − (x + 1)e^(−x) + 1 = 1 − x e^(−x). On pose d = f′ − f : d(x) = 1 − x − (2x + 1)e^(−x). Sur [−1 ; 0], d′(x) = −1 − 2e^(−x) + (2x + 1)e^(−x) = (2x − 1)e^(−x) − 1 < 0 : d est décroissante, et d(0) = 0, donc d(x) ≥ 0. Γ est au-dessus de la courbe de f.

_Le correcteur cherche : la position des deux courbes, avant toute aire._

4. f(0) = 1, f(−1) = −1 et ∫₋₁⁰ x dx = −1/2. Donc 𝒜 = ∫₋₁⁰ (f′(x) − f(x)) dx = [f(x)]₋₁⁰ − (e − 2) − ∫₋₁⁰ x dx = 2 − (e − 2) + 1/2 = (9/2 − e) u.a.

_Le correcteur cherche : la valeur exacte et l'unité d'aire._

:::

::: piege
**Erreur : une aire sans ordre ni signe.** Une copie écrit « 𝒜 = ∫₋₁⁰ (f(x) − f′(x)) dx = (e − 9/2) u.a ». Elle tente parce qu'on soustrait dans l'ordre de l'énoncé. Le résultat est négatif : une aire ne l'est jamais. On soustrait la courbe du bas à celle du haut.
:::

::: methode

1. Choisir u (qui se simplifie en dérivant) et v′ (facile à intégrer).
2. Écrire u, v′, u′, v et la continuité.
3. Étudier le signe de la différence.
4. Conclure avec « u.a » (ou convertir en cm² si l'unité du repère est donnée).

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2022 : « Montrer que ∫₁ᵉ x ln x dx = (e² + 1)/4 ». Dis aussi ce que ce nombre mesure sur le graphique.

---

u(x) = ln x, v′(x) = x, donc u′(x) = 1/x et v(x) = x²/2, dérivées continues sur [1 ; e]. ∫₁ᵉ x ln x dx = [(x²/2) ln x]₁ᵉ − ∫₁ᵉ (x/2) dx = e²/2 − (e² − 1)/4 = (e² + 1)/4. Sur [1 ; e], x ≥ 1 et ln x ≥ 0 : x ln x est continue et positive, c'est, en u.a, l'aire entre la courbe de x ln x, l'axe des abscisses et les droites x = 1 et x = e.

**Compte tes points** (5 éléments attendus) :

- choix de u et v′ ;
- u′, v et continuité ;
- crochet ;
- calcul jusqu'à (e² + 1)/4 ;
- signe positif et interprétation en u.a.

:::

::: retenir
Une aire se rédige en trois temps : signe ou position, intégrale, unité.
:::

## 🔺 Complexes : forme exponentielle et nature d'une figure

Session principale 2024 : z_A = √3 + i, z_B = 2z_A et z_D = (1 + i)z_A. On demande de vérifier que (z_D − z_A)/(z_B − z_A) = i, de montrer que BAD est rectangle isocèle, puis d'écrire z_A et z_D sous forme exponentielle. Comment passer du nombre à la figure ?

::: exemple La copie modèle

1. z_D − z_A = (1 + i)z_A − z_A = i z_A et z_B − z_A = z_A ≠ 0, donc (z_D − z_A)/(z_B − z_A) = i.

_Le correcteur cherche : le dénominateur non nul et la simplification._

2. |i| = 1, donc AD/AB = 1 : AD = AB. arg(i) = π/2, donc (AB⃗, AD⃗) ≡ π/2 [2π].

_Le correcteur cherche : le module pour les longueurs, l'argument pour l'angle._

3. BAD est donc un triangle rectangle et isocèle en A.

_Le correcteur cherche : le sommet de l'angle droit, nommé._

4. |z_A| = 2, cos θ = √3/2 et sin θ = 1/2, donc z_A = 2e^(iπ/6). Comme 1 + i = √2 e^(iπ/4), z_D = √2 × 2 e^(i(π/4 + π/6)) = 2√2 e^(i5π/12).

_Le correcteur cherche : module, cosinus et sinus, puis les arguments ajoutés._

:::

::: piege
**Erreur : l'angle lu sur la tangente seule.** Pour z = −√3 + i, une copie écrit « |z| = 2 et tan θ = −1/√3, donc θ = −π/6 et z = 2e^(−iπ/6) ». Elle tente parce que la calculatrice le donne. Mais cos θ < 0 et sin θ > 0 : θ = 5π/6. Écris toujours cos θ et sin θ ensemble.
:::

::: methode

1. Module, puis cos θ et sin θ, puis z = r e^(iθ).
2. Figure : calculer le rapport (z_D − z_A)/(z_B − z_A).
3. Module du rapport : longueurs ; argument : angle.
4. Conclusion complète : nature et sommet.

:::

::: verifie Rédige sur ta feuille
Session principale 2021 : z_A = 1 + √3 − i(1 − √3), z_B = 2 + 2i√3, z_C = 1 − √3 + i(1 + √3). Montrer que z_C = i z_A, que OAC est rectangle isocèle, puis que OABC est un carré.

---

i z_A = i(1 + √3) + (1 − √3) = z_C. Comme z_A ≠ 0, z_C/z_A = i : OC = OA et (OA⃗, OC⃗) ≡ π/2 [2π], donc OAC est rectangle isocèle en O. Puis z_A + z_C = 2 + 2i√3 = z_B, donc AB⃗ = OC⃗ : OABC est un parallélogramme. Avec un angle droit en O et OA = OC, c'est un carré.

**Compte tes points** (5 éléments attendus) :

- calcul de i z_A ;
- module et argument interprétés ;
- « rectangle isocèle en O » ;
- z_A + z_C = z_B et parallélogramme ;
- angle droit et côtés égaux : carré.

:::

::: retenir
Le module du rapport donne le rapport des longueurs, son argument donne l'angle, et la conclusion cite le sommet.
:::

## 🧱 Espace : un plan et une sphère

Session de contrôle 2024 : A(1, 1, 1), B(2, −3, −2), C(3, 3, 0), I(3, 0, 3). On demande de montrer que A, B et C déterminent un plan P, qu'une équation de P est 2x − y + 2z − 3 = 0, puis que P coupe la sphère S, d'équation x² + y² + z² − 6x − 6z − 7 = 0, suivant le cercle de centre A et de rayon 4. Quelles hypothèses écrire ?

::: exemple La copie modèle

1. AB⃗(1, −4, −3), AC⃗(2, 2, −1) et AB⃗ ∧ AC⃗ = (10, −5, 10) ≠ 0⃗ : A, B, C ne sont pas alignés, ils déterminent un plan P.

_Le correcteur cherche : le produit vectoriel non nul et ce qu'il prouve._

2. n⃗(2, −1, 2) = (1/5)(AB⃗ ∧ AC⃗) est normal à P. M ∈ P donne 2x − y + 2z + d = 0 ; A ∈ P donne d = −3.

_Le correcteur cherche : le vecteur normal, puis d trouvé avec un point._

3. x² + y² + z² − 6x − 6z − 7 = (x − 3)² + y² + (z − 3)² − 25, donc S : (x − 3)² + y² + (z − 3)² = 25 : sphère de centre I(3, 0, 3) et de rayon R = 5.

_Le correcteur cherche : le carré complété._

4. d(I, P) = |6 − 0 + 6 − 3|/√9 = 3 < R : P coupe S suivant un cercle de rayon r = √(R² − d²) = √(25 − 9) = 4.

_Le correcteur cherche : la comparaison d < R avant le rayon._

5. IA⃗(−2, 1, −2) = −n⃗ et A ∈ P (2 − 1 + 2 − 3 = 0) : A est le projeté de I sur P, donc le centre du cercle.

_Le correcteur cherche : le centre justifié, pas recopié de l'énoncé._

:::

::: piege
**Erreur : une distance sans division par la norme.** Une copie écrit d(I, P) = |2 × 3 − 0 + 2 × 3 − 3| = 9 et conclut « 9 > 5, donc P ne coupe pas S ». Elle tente parce que le numérateur ressemble à l'équation. Il faut diviser par √(2² + 1² + 2²) = 3 : d = 3.
:::

::: methode

1. Produit vectoriel non nul : plan.
2. Vecteur normal, puis d avec un point.
3. Centre et rayon de la sphère.
4. Comparer d et R, puis r = √(R² − d²) et le centre projeté.

:::

::: verifie Rédige sur ta feuille
Session principale 2026 : P : x + y + z − 4 = 0, I(−1, 0, −1), S de centre I et de rayon 3√2, A(1, 2, 1) et B(−1, 3, 2) sur P. Montrer que S et P sont sécants suivant le cercle de centre A passant par B.

---

d(I, P) = |−1 + 0 − 1 − 4|/√3 = 6/√3 = 2√3. Comme 2√3 < 3√2 (12 < 18), S et P sont sécants suivant un cercle de rayon r = √(18 − 12) = √6. IA⃗(2, 2, 2) est normal à P et A ∈ P : A est le centre. AB = √(4 + 1 + 1) = √6 = r et B ∈ P : le cercle passe par B.

**Compte tes points** (5 éléments attendus) :

- distance avec la norme ;
- comparaison avec le rayon ;
- r = √6 ;
- centre A justifié ;
- AB = r et B ∈ P.

:::

::: retenir
Distance comparée au rayon, puis rayon du cercle, puis centre : dans cet ordre.
:::

## 🎲 Probabilités : des événements nommés à la loi

Session principale 2025 : 20 % d'une population sont diabétiques ; 30 % des diabétiques et 5 % des autres ont une insuffisance rénale. On note D « la personne est diabétique » et R « elle a une insuffisance rénale ». Le coût des soins vaut 0, 2000, 3000 ou 6000 dinars selon les maladies. On demande p(R), puis p(D/R), puis la loi du coût X. Comment les présenter ?

::: exemple La copie modèle

1. p(D) = 0,2 ; p(R/D) = 0,3 ; p(R/D̄) = 0,05.

_Le correcteur cherche : les données traduites avec les événements de l'énoncé._

2. {D, D̄} est une partition. Par la formule des probabilités totales, p(R) = 0,2 × 0,3 + 0,8 × 0,05 = 0,1.

_Le correcteur cherche : le nom de la formule, puis les produits._

3. p(D ∩ R) = p(D) × p(R/D) = 0,2 × 0,3 = 0,06, donc p(D/R) = p(D ∩ R)/p(R) = 0,06/0,1 = 0,6.

_Le correcteur cherche : la définition de la probabilité conditionnelle, avec p(R) au dénominateur._

4. Loi de X :
   p(X = 0) = p(D̄ ∩ R̄) = 0,8 × 0,95 = 0,76 ;
   p(X = 2000) = p(D ∩ R̄) = 0,2 × 0,7 = 0,14 ;
   p(X = 3000) = p(D̄ ∩ R) = 0,8 × 0,05 = 0,04 ;
   p(X = 6000) = p(D ∩ R) = 0,2 × 0,3 = 0,06.

| x    | p(X = x) |
| ---- | -------- |
| 0    | 0,76     |
| 2000 | 0,14     |
| 3000 | 0,04     |
| 6000 | 0,06     |

_Le correcteur cherche : chaque valeur traduite en événement, le produit, puis le tableau complet._

5. Contrôle : 0,76 + 0,14 + 0,04 + 0,06 = 1.

_Le correcteur cherche : une loi dont la somme vaut 1._

:::

::: piege
**Erreur : échanger p(D/R) et p(R/D).** Une copie répond « 0,3 » à « la personne a une insuffisance rénale, quelle est la probabilité qu'elle soit diabétique ? ». Elle tente parce que 30 % est dans l'énoncé. La condition connue est R : on calcule p(D/R) = 0,06/0,1 = 0,6.
:::

::: methode

1. Nommer les événements et lire les données.
2. Dire la formule : totales (partition), Bayes, ou loi binomiale (épreuves identiques et indépendantes).
3. Présenter la loi en tableau.
4. Vérifier que la somme vaut 1.

:::

::: verifie Rédige sur ta feuille
Session principale 2024 : un test est positif pour un cheval avec la probabilité 0,3. Un fermier teste ses 5 chevaux un par un et s'arrête au premier positif, puis vaccine les 5 (test : 10 dinars ; vaccin : 40 dinars par cheval). S'ils sont tous négatifs, il ne vaccine pas. Donner la loi de sa dépense X (on suppose les tests indépendants).

---

Soit T_k « le test du k-ième cheval est positif », avec p(T_k) = 0,3 et p(T̄_k) = 0,7. Les tests sont indépendants, donc les probabilités se multiplient. Si le premier positif est le k-ième (1 ≤ k ≤ 5), le fermier paie k tests et 5 vaccins : X = 10k + 200, et p(X = 10k + 200) = 0,7^(k−1) × 0,3. Si les cinq sont négatifs, X = 5 × 10 = 50, et p(X = 50) = 0,7⁵.

| x   | p(X = x) |
| --- | -------- |
| 50  | 0,16807  |
| 210 | 0,3      |
| 220 | 0,21     |
| 230 | 0,147    |
| 240 | 0,1029   |
| 250 | 0,07203  |

La somme vaut 0,16807 + 0,3 + 0,21 + 0,147 + 0,1029 + 0,07203 = 1.

**Compte tes points** (5 éléments attendus) :

- événements nommés ;
- les six valeurs de X ;
- l'indépendance pour les produits ;
- le tableau ;
- la somme égale à 1.

:::

::: retenir
Événements nommés, formule dite, loi en tableau, somme égale à 1.
:::

> 🏆 Relis ta copie avec les yeux du correcteur : chaque « donc » doit avoir son « car ».
