# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Le correcteur ne note que ce qui est écrit : chaque résultat a besoin de sa ligne.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types, tirées des sujets officiels de la section Économie et gestion, et montre ce qu'une copie doit contenir : les hypothèses, les étapes, la justification, l'unité et la conclusion.

**Comment l'utiliser.** Prends du papier, un stylo, ta calculatrice et un chronomètre. Pour chaque section, lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. Travaille une section par séance. La grille « compte tes points » est celle du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat imprimé, sans le supposer. « Justifier » : donner la raison (définition, théorème ou calcul). « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Calculer » : détailler le calcul jusqu'à la valeur. « Déterminer » : trouver l'objet demandé et prouver que c'est lui. « Estimer » : appliquer l'ajustement, puis donner la valeur avec son unité. « Interpréter graphiquement » : nommer une droite ou une direction de la courbe. Dans un questionnaire où l'énoncé dit qu'aucune justification n'est demandée, recopie le numéro et la lettre, rien d'autre.

**Gérer les 2 heures.** L'épreuve est notée sur 20 et dure 120 minutes, pour quatre exercices. Compte 5 minutes par point imprimé : un exercice à 4 points vaut environ 20 minutes, un exercice à 6 points environ 30 minutes. Il te reste 20 minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » te bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir. Si le sujet a une annexe, complète-la et rends-la avec ta copie.

## 📈 Étude de fonction : asymptote, branche, tableau, nombre de solutions

Session principale 2021, exercice 4 : f(x) = x − e^(x − 2) sur ℝ, de courbe (C) dans un repère orthonormé (O, i⃗, j⃗). La question 2.a établit que f(x) = x (1 − (eˣ/x) e⁻²) pour x ≠ 0. On demande de vérifier que la droite Δ d'équation y = x est asymptote à (C) au voisinage de −∞, de calculer les limites de f(x) et de f(x)/x en +∞ avec leur interprétation graphique, puis de dresser le tableau de variation et de montrer que l'équation f(x) = 0 admet exactement deux solutions. Quelle ligne justifie chaque résultat ?

::: exemple La copie modèle

1. **Asymptote.** f(x) − x = −e^(x − 2). Quand x → −∞, x − 2 → −∞, donc e^(x − 2) → 0 et f(x) − x → 0. La droite Δ : y = x est asymptote à (C) au voisinage de −∞.

_Le correcteur cherche : la différence f(x) − x, sa limite 0, puis le voisinage._

2. **Limites en +∞.** Quand x → +∞, eˣ/x → +∞, donc 1 − (eˣ/x) e⁻² → −∞. D'après la question 2.a, f(x) = x (1 − (eˣ/x) e⁻²), donc f(x) → −∞. De plus f(x)/x = 1 − (eˣ/x) e⁻² → −∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

_Le correcteur cherche : la limite de eˣ/x, les deux limites, puis la direction de la branche._

3. **Dérivée et signe.** f est dérivable sur ℝ, comme différence de fonctions dérivables, et f′(x) = 1 − e^(x − 2). f′(x) > 0 ⟺ e^(x − 2) < 1 ⟺ x − 2 < 0 ⟺ x < 2. De même, f′(x) < 0 ⟺ x > 2, et f′(2) = 0. De plus f(2) = 2 − e⁰ = 1.

_Le correcteur cherche : « dérivable », f′(x), puis le signe résolu et non affirmé._

4. **Tableau.** En −∞, e^(x − 2) → 0, donc f(x) → −∞, comme x.

| x     | −∞  |     | 2   |     | +∞  |
| ----- | --- | --- | --- | --- | --- |
| f′(x) |     | +   | 0   | −   |     |
| f(x)  | −∞  | ↗   | 1   | ↘   | −∞  |

_Le correcteur cherche : le signe de f′, les flèches, la valeur en 2 et les limites aux bouts._

5. **Deux solutions.** Sur ]−∞ ; 2], f est continue et strictement croissante, et f(]−∞ ; 2]) = ]−∞ ; 1], qui contient 0 : l'équation f(x) = 0 y admet une unique solution α. Sur [2 ; +∞[, f est continue et strictement décroissante, et f([2 ; +∞[) = ]−∞ ; 1], qui contient 0 : elle y admet une unique solution β. Comme f(2) = 1 ≠ 0, on a α < 2 < β. L'équation admet donc exactement deux solutions dans ℝ.

_Le correcteur cherche : pour chaque intervalle, « continue », « strictement monotone » et l'image qui contient 0._

:::

::: piege
**Erreur : conclure au maximum parce que la dérivée s'annule.** Une copie écrit : « f′(x) = 1 − e^(x − 2) et f′(2) = 0, donc f admet un maximum en 2, égal à f(2) = 1 ». Elle tente parce que la conclusion est juste. Mais la dérivée de x ↦ x³ s'annule en 0, sans maximum ni minimum. La ligne qui manque est « f′ est positive avant 2 et négative après 2 ».
:::

::: methode

1. Asymptote y = ax + b : calculer f(x) − (ax + b), sa limite, puis dire au voisinage de quoi.
2. Limite infinie à l'infini : calculer la limite de f(x)/x, puis nommer la branche et sa direction.
3. Dérivée : « dérivable », f′(x), puis le signe résolu.
4. Tableau : signe de f′, flèches, valeurs aux changements de sens, limites aux bouts.
5. Nombre de solutions : un intervalle à la fois, avec continue, strictement monotone et l'image qui contient la valeur.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2015, exercice 4 : f(x) = (1 + ln x)/x sur ]0 ; +∞[, de courbe (C). Calculer la limite de f à droite en 0 et interpréter. En remarquant que f(x) = 1/x + (ln x)/x, calculer la limite de f en +∞ et interpréter. Montrer que f′(x) = −(ln x)/x², dresser le tableau de variation, puis montrer que f(x) = 0 admet une unique solution α, que l'on précisera.

---

Quand x → 0⁺, 1 + ln x → −∞ et 1/x → +∞, donc f(x) = (1 + ln x) × (1/x) → −∞. La droite d'équation x = 0 est asymptote verticale à (C).

En +∞, 1/x → 0 et (ln x)/x → 0, donc f(x) → 0. La droite d'équation y = 0 est asymptote horizontale à (C) au voisinage de +∞.

f est dérivable sur ]0 ; +∞[, comme quotient de fonctions dérivables dont le dénominateur ne s'annule pas, et f′(x) = ((1/x) × x − (1 + ln x))/x² = −(ln x)/x². Comme x² > 0, f′(x) a le signe contraire de ln x : f′(x) > 0 sur ]0 ; 1[, f′(1) = 0 et f′(x) < 0 sur ]1 ; +∞[. De plus f(1) = 1.

| x     | 0   |     | 1   |     | +∞  |
| ----- | --- | --- | --- | --- | --- |
| f′(x) | ‖   | +   | 0   | −   |     |
| f(x)  | ‖−∞ | ↗   | 1   | ↘   | 0   |

Pour x > 0 : f(x) = 0 ⟺ 1 + ln x = 0 ⟺ ln x = −1 ⟺ x = e⁻¹. L'équation admet une unique solution, α = e⁻¹ = 1/e. Ici l'équation se résout : les équivalences prouvent l'unicité, le tableau n'est pas nécessaire.

**Compte tes points** (6 éléments attendus) :

- limite en 0⁺, facteur par facteur ;
- droite x = 0 nommée asymptote verticale ;
- limite 0 en +∞, terme par terme, puis droite y = 0 ;
- dérivée calculée et son signe donné par celui de ln x ;
- tableau avec la double barre en 0, f(1) = 1 et les deux limites ;
- équation résolue par équivalences, puis α = e⁻¹.

:::

::: retenir
Le signe de f′ fait le tableau, et le tableau compte les solutions, un intervalle à la fois.
:::

## 📐 Primitive, aire et valeur moyenne : du calcul au bénéfice

Session de contrôle 2018, exercice 4 : f(x) = x e^(2 − x) − 1 sur [0 ; +∞[, de courbe (C). On demande de montrer que F(x) = −(x + 1) e^(2 − x) − x est une primitive de f, puis de calculer, en unités d'aire, l'aire 𝒜 comprise entre (C), l'axe des abscisses et les droites d'équations x = 1/2 et x = 3. Une entreprise vend entre 50 et 300 litres de peinture par jour ; pour x centaines de litres, son bénéfice est f(x) milliers de dinars. Quel est son bénéfice moyen, à un dinar près ? Comment passer d'une intégrale à une somme en dinars ?

::: figure Entre 1/2 et 3, la courbe reste au-dessus de l'axe des abscisses : l'aire est l'intégrale de f.
<svg viewBox="0 0 375 215"><title>Courbe de f, positive entre 1/2 et 3 ; le domaine compris entre la courbe et l'axe des abscisses est coloré</title><path d="M82.5 135 L82.5 60.5 L86.2 54.3 L90.0 49.0 L93.8 44.6 L97.5 40.9 L101.2 37.9 L105.0 35.6 L108.8 33.9 L112.5 32.8 L116.2 32.1 L120.0 31.9 L123.8 32.1 L127.5 32.7 L131.2 33.6 L135.0 34.8 L138.8 36.2 L142.5 37.9 L146.2 39.8 L150.0 41.9 L153.8 44.2 L157.5 46.6 L161.2 49.1 L165.0 51.8 L168.8 54.5 L172.5 57.3 L176.2 60.2 L180.0 63.1 L183.8 66.0 L187.5 69.0 L191.2 72.0 L195.0 75.0 L198.8 78.0 L202.5 81.0 L206.2 84.0 L210.0 86.9 L213.8 89.9 L217.5 92.8 L221.2 95.6 L225.0 98.5 L228.8 101.3 L232.5 104.0 L236.2 106.7 L240.0 109.4 L243.8 112.0 L247.5 114.6 L251.2 117.1 L255.0 119.5 L258.8 121.9 L262.5 124.3 L266.2 126.5 L270.0 128.8 L270 135 Z" fill="#0f6e56" opacity="0.18"/><g stroke="#0f172a" stroke-width="1.4"><path d="M20 135 L360 135"/><path d="M45 208 L45 10"/></g><g stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"><path d="M82.5 135 L82.5 60.5"/><path d="M270 135 L270 128.8"/></g><g stroke="#0f172a" stroke-width="1.4"><path d="M120 131 L120 139"/><path d="M82.5 131 L82.5 139"/><path d="M270 131 L270 139"/><path d="M41 75 L49 75"/></g><path d="M45.0 195.0 L48.8 173.9 L52.5 154.9 L56.2 137.8 L60.0 122.4 L63.8 108.7 L67.5 96.5 L71.2 85.7 L75.0 76.1 L78.8 67.8 L82.5 60.5 L86.2 54.3 L90.0 49.0 L93.8 44.6 L97.5 40.9 L101.2 37.9 L105.0 35.6 L108.8 33.9 L112.5 32.8 L116.2 32.1 L120.0 31.9 L123.8 32.1 L127.5 32.7 L131.2 33.6 L135.0 34.8 L138.8 36.2 L142.5 37.9 L146.2 39.8 L150.0 41.9 L153.8 44.2 L157.5 46.6 L161.2 49.1 L165.0 51.8 L168.8 54.5 L172.5 57.3 L176.2 60.2 L180.0 63.1 L183.8 66.0 L187.5 69.0 L191.2 72.0 L195.0 75.0 L198.8 78.0 L202.5 81.0 L206.2 84.0 L210.0 86.9 L213.8 89.9 L217.5 92.8 L221.2 95.6 L225.0 98.5 L228.8 101.3 L232.5 104.0 L236.2 106.7 L240.0 109.4 L243.8 112.0 L247.5 114.6 L251.2 117.1 L255.0 119.5 L258.8 121.9 L262.5 124.3 L266.2 126.5 L270.0 128.8 L273.8 131.0 L277.5 133.1 L281.2 135.2 L285.0 137.2 L288.8 139.1 L292.5 141.0 L296.2 142.9 L300.0 144.7 L303.8 146.4 L307.5 148.1 L311.2 149.8 L315.0 151.4 L318.8 152.9 L322.5 154.4 L326.2 155.9 L330.0 157.3 L333.8 158.7 L337.5 160.0 L341.2 161.3 L345.0 162.5" fill="none" stroke="#0f6e56" stroke-width="2.4"/><text x="85.5" y="155" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1/2</text><text x="126" y="155" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="270" y="155" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">3</text><text x="36" y="80" text-anchor="end" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="37" y="152" text-anchor="end" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="173" y="109.8" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">aire</text><text x="197" y="54.0" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(C)</text></svg>
:::

::: exemple La copie modèle

1. **Primitive.** F est dérivable sur [0 ; +∞[ et F′(x) = −e^(2 − x) − (x + 1) × (−e^(2 − x)) − 1 = (−1 + x + 1) e^(2 − x) − 1 = x e^(2 − x) − 1 = f(x). Donc F est une primitive de f sur [0 ; +∞[.

_Le correcteur cherche : la dérivée du produit, le signe donné par e^(2 − x), puis l'égalité F′(x) = f(x)._

2. **Signe de f.** f est dérivable et f′(x) = e^(2 − x) − x e^(2 − x) = (1 − x) e^(2 − x), du signe de 1 − x : f est croissante sur [1/2 ; 1] et décroissante sur [1 ; 3]. Or f(1/2) = (1/2) e^(3/2) − 1 ≈ 1,24 > 0 et f(3) = 3/e − 1 ≈ 0,10 > 0. Donc f(x) > 0 pour tout x ∈ [1/2 ; 3].

_Le correcteur cherche : le signe de f sur tout l'intervalle, justifié avant l'aire._

3. **Aire.** f > 0 sur [1/2 ; 3], donc 𝒜 = ∫ₐᵇ f(x) dx avec a = 1/2 et b = 3. Ainsi 𝒜 = F(3) − F(1/2) = (−4/e − 3) − (−(3/2) e^(3/2) − 1/2) = ((3/2) e^(3/2) − 4/e − 5/2) u.a., soit environ 2,751 u.a.

_Le correcteur cherche : F(3) − F(1/2) dans cet ordre, la valeur exacte, puis l'unité d'aire._

4. **Valeur moyenne.** f̄ = (1/(3 − 1/2)) × (F(3) − F(1/2)) = (2/5) × ((3/2) e^(3/2) − 4/e − 5/2) ≈ 1,1004.

_Le correcteur cherche : la division par la longueur 3 − 1/2 de l'intervalle._

5. **Réponse à l'entreprise.** De 50 à 300 litres, x varie de 0,5 à 3. f̄ est en milliers de dinars et 1,1004 × 1000 ≈ 1100. Le bénéfice moyen de l'entreprise est d'environ 1100 dinars par jour.

_Le correcteur cherche : les litres traduits en x, puis les milliers de dinars traduits en dinars._

:::

::: piege
**Erreur : oublier l'unité de f(x).** Une copie écrit : « f̄ ≈ 1,10, donc le bénéfice moyen est de 1,10 dinar ». Elle tente parce que le calcul est exact. Mais f(x) est en milliers de dinars : il faut multiplier par 1000. Relis dans l'énoncé la phrase qui dit ce que mesure f(x) avant de conclure, et demande-toi si une entreprise peut gagner un dinar par jour.
:::

::: methode

1. Primitive donnée : « F est dérivable », F′(x) calculée, puis F′(x) = f(x).
2. Aire : signe de f sur tout l'intervalle, avant l'intégrale.
3. Calcul : F(borne du haut) − F(borne du bas), valeur exacte, u.a.
4. Valeur moyenne : diviser par la longueur de l'intervalle.
5. Situation : traduire les quantités en x, puis le résultat dans l'unité demandée.

:::

::: verifie Rédige sur ta feuille
Session principale 2025, exercice 4 : f(x) = 3x e^(2 − x) sur [0 ; +∞[. Vérifier que F(x) = −3(x + 1) e^(2 − x) est une primitive de f. Justifier que ∫₁³ f(t) dt = 6e − 12/e. Une pâtisserie produit et vend x centaines de pièces de gâteaux par mois ; son bénéfice, en milliers de dinars, est f(x). Déterminer, à un dinar près par excès, le bénéfice moyen pour une production de 100 à 300 pièces.

---

F est dérivable sur [0 ; +∞[ et F′(x) = −3 e^(2 − x) − 3(x + 1) × (−e^(2 − x)) = (−3 + 3x + 3) e^(2 − x) = 3x e^(2 − x) = f(x). Donc F est une primitive de f sur [0 ; +∞[.

∫₁³ f(t) dt = F(3) − F(1) = −12 e⁻¹ − (−6e) = 6e − 12/e.

De 100 à 300 pièces, x varie de 1 à 3. La valeur moyenne de f sur [1 ; 3] est f̄ = (1/(3 − 1)) × (6e − 12/e) = 3e − 6/e ≈ 5,94757.

f̄ est en milliers de dinars : 5,94757 × 1000 = 5947,57. Le bénéfice moyen est de 5948 dinars par mois, à un dinar près par excès.

**Compte tes points** (6 éléments attendus) :

- F dérivable, puis F′(x) détaillée ;
- égalité F′(x) = f(x) écrite ;
- F(3) − F(1), avec le signe moins devant F(1) ;
- pièces traduites en x : de 1 à 3 ;
- division par 3 − 1 = 2 ;
- passage en dinars, puis arrondi par excès.

:::

::: retenir
Une intégrale devient une réponse quand tu as écrit le signe de f, divisé si l'on demande une moyenne, et rétabli l'unité.
:::

## 🔁 Suite récurrente : récurrence, convergence, rang d'un seuil

Session principale 2018, exercice 2 : U₁ = 800 et, pour tout n ∈ ℕ*, Uₙ₊₁ = 0,7Uₙ + 300. On demande de montrer par récurrence que Uₙ ≤ 1000, de montrer que la suite est croissante et d'en déduire qu'elle est convergente. La question 2.c établit ensuite que Uₙ = 200(5 − 0,7ⁿ⁻¹). Uₙ est le nombre de clients d'un magasin lors du n-ième mois d'ouverture : quel est le rang du mois où ce nombre dépassera 990 ? Que faut-il écrire avant chaque « donc » ?

::: exemple La copie modèle

1. **Récurrence.** Pour n = 1 : U₁ = 800 et 800 ≤ 1000, la propriété est vraie. Soit n ∈ ℕ* ; je suppose que Uₙ ≤ 1000. Alors 0,7Uₙ ≤ 700, donc Uₙ₊₁ = 0,7Uₙ + 300 ≤ 1000. Par récurrence, Uₙ ≤ 1000 pour tout n ∈ ℕ*.

_Le correcteur cherche : le rang 1, l'hypothèse pour un n, le rang n + 1, puis « pour tout n »._

2. **Variation.** Pour tout n ∈ ℕ*, Uₙ₊₁ − Uₙ = 300 − 0,3Uₙ = 0,3(1000 − Uₙ). D'après la question précédente, 1000 − Uₙ ≥ 0, donc Uₙ₊₁ − Uₙ ≥ 0 : la suite (Uₙ) est croissante.

_Le correcteur cherche : la différence factorisée, puis son signe avec la question citée._

3. **Convergence.** La suite (Uₙ) est croissante et majorée par 1000, donc elle est convergente.

_Le correcteur cherche : les deux mots « croissante » et « majorée »._

4. **Inéquation.** Uₙ > 990 ⟺ 200(5 − 0,7ⁿ⁻¹) > 990 ⟺ 5 − 0,7ⁿ⁻¹ > 4,95 ⟺ 0,7ⁿ⁻¹ < 0,05 ⟺ (n − 1) ln 0,7 < ln 0,05. Comme ln 0,7 < 0, cela équivaut à n − 1 > (ln 0,05)/(ln 0,7) ≈ 8,4.

_Le correcteur cherche : la puissance isolée, le logarithme, puis le sens changé avec sa raison._

5. **Rang.** n − 1 est un entier, donc n − 1 ≥ 9, soit n ≥ 10. Contrôle : U₉ ≈ 988,5 et U₁₀ ≈ 991,9. Le nombre de clients dépassera 990 à partir du 10ᵉ mois.

_Le correcteur cherche : le premier entier qui convient, puis une phrase sur le magasin._

:::

::: piege
**Erreur : s'arrêter à n − 1.** Une copie écrit : « n − 1 > 8,4 et le premier entier supérieur à 8,4 est 9, donc le magasin dépasse 990 clients le 9ᵉ mois ». Elle tente parce que 9 est bien le premier entier qui convient. Mais c'est la valeur de n − 1, pas celle de n : il manque la ligne « donc n ≥ 10 ». Le calcul de U₉ ≈ 988,5 aurait montré l'erreur.
:::

::: methode

1. Récurrence : premier rang, hypothèse pour un n, rang n + 1, conclusion pour tout n.
2. Variation : signe de Uₙ₊₁ − Uₙ pour tout n, avec sa raison.
3. Convergence : croissante et majorée, ou décroissante et minorée.
4. Seuil : isoler qⁿ ou qⁿ⁻¹, passer au logarithme, changer le sens si ln q < 0.
5. Rang : revenir à n, contrôler les deux termes voisins, conclure sur la situation.

:::

::: verifie Rédige sur ta feuille
Session principale 2020, exercice 3 : u₀ = 0 et uₙ₊₁ = (3uₙ + 2)/(uₙ + 4). On admet que uₙ₊₁ − 1 = 2(uₙ − 1)/(uₙ + 4). Montrer par récurrence que 0 ≤ uₙ ≤ 1. Vérifier que uₙ₊₁ − uₙ = (uₙ + 2)(1 − uₙ)/(uₙ + 4) et en déduire que la suite est croissante, puis convergente. On admet que uₙ = (2 − 2(2/5)ⁿ)/(2 + (2/5)ⁿ) : calculer la limite de la suite.

---

Pour n = 0 : u₀ = 0 et 0 ≤ 0 ≤ 1, vrai. Soit n ∈ ℕ ; je suppose que 0 ≤ uₙ ≤ 1. Alors 3uₙ + 2 > 0 et uₙ + 4 > 0, donc uₙ₊₁ ≥ 0. De plus uₙ − 1 ≤ 0 et uₙ + 4 > 0, donc uₙ₊₁ − 1 = 2(uₙ − 1)/(uₙ + 4) ≤ 0, soit uₙ₊₁ ≤ 1. Par récurrence, 0 ≤ uₙ ≤ 1 pour tout n ∈ ℕ.

uₙ₊₁ − uₙ = (3uₙ + 2 − uₙ² − 4uₙ)/(uₙ + 4) = (2 − uₙ − uₙ²)/(uₙ + 4). Or (uₙ + 2)(1 − uₙ) = uₙ − uₙ² + 2 − 2uₙ = 2 − uₙ − uₙ². L'égalité est vérifiée.

Comme 0 ≤ uₙ ≤ 1, on a uₙ + 2 > 0, 1 − uₙ ≥ 0 et uₙ + 4 > 0. Donc uₙ₊₁ − uₙ ≥ 0 pour tout n : la suite est croissante. Elle est croissante et majorée par 1, donc elle converge.

Comme −1 < 2/5 < 1, (2/5)ⁿ → 0. Donc uₙ → (2 − 0)/(2 + 0) = 1 : la limite de la suite est 1.

**Compte tes points** (6 éléments attendus) :

- rang 0, hypothèse, conclusion pour tout n ;
- au rang n + 1, uₙ₊₁ ≥ 0 et uₙ₊₁ ≤ 1 prouvés tous les deux ;
- même dénominateur, puis les deux numérateurs comparés ;
- signe des trois facteurs, puis « croissante » ;
- « croissante et majorée par 1 » ;
- −1 < 2/5 < 1 écrit avant (2/5)ⁿ → 0, puis la limite.

:::

::: retenir
Une récurrence a quatre temps, une convergence a deux mots, et un rang se contrôle avec le terme d'avant.
:::

## 🧮 Matrices : inverse, système et mise en équation

Session de contrôle 2025, exercice 2 : A = (1 1 1 ; 4 2 1 ; 9 3 1) et B = (0,5 −1 0,5 ; −2,5 4 −1,5 ; 3 −3 1). On demande de montrer que B est la matrice inverse de A, puis de résoudre dans ℝ³ le système (S) : a + b + c = 10, 4a + 2b + c = 29, 9a + 3b + c = 58. Un coût de production, en millions de dinars, est C(x) = ax³ + bx² + cx + 100, où x est le nombre de bouteilles en dizaines de millions, avec C(1) = 110, C(2) = 158 et C(3) = 274. On montre que (a, b, c) est solution de (S), puis que C(x) = 5x³ + 4x² + x + 100. Une matrice s'écrit ici ligne par ligne ; sur ta copie, dessine le tableau. Comment relier la matrice, le système et la situation ?

::: exemple La copie modèle

1. **Produit.** Je calcule les neuf coefficients de A × B. Première ligne : 0,5 − 2,5 + 3 = 1 ; −1 + 4 − 3 = 0 ; 0,5 − 1,5 + 1 = 0. Deuxième ligne : 2 − 5 + 3 = 0 ; −4 + 8 − 3 = 1 ; 2 − 3 + 1 = 0. Troisième ligne : 4,5 − 7,5 + 3 = 0 ; −9 + 12 − 3 = 0 ; 4,5 − 4,5 + 1 = 1. Donc A × B = I₃.

_Le correcteur cherche : le détail des coefficients, puis la matrice unité nommée I₃._

2. **Inverse.** A × B = I₃, donc A est inversible et A⁻¹ = B.

_Le correcteur cherche : l'égalité avec I₃ citée avant « donc »._

3. **Système.** (S) s'écrit A × X = K, avec X = (a ; b ; c) et K = (10 ; 29 ; 58), en colonnes. A est inversible, donc (S) a une unique solution X = A⁻¹ × K = B × K. On calcule a = 5 − 29 + 29 = 5, b = −25 + 116 − 87 = 4 et c = 30 − 87 + 58 = 1.

_Le correcteur cherche : l'écriture matricielle, « inversible », puis A⁻¹ placée à gauche de K._

4. **Contrôle et ensemble.** 5 + 4 + 1 = 10 ; 4 × 5 + 2 × 4 + 1 = 29 ; 9 × 5 + 3 × 4 + 1 = 58. L'ensemble des solutions de (S) est {(5 ; 4 ; 1)}.

_Le correcteur cherche : les trois équations contrôlées, puis l'ensemble des solutions._

5. **Situation.** C(1) = 110 donne a + b + c = 10. C(2) = 158 donne 8a + 4b + 2c = 58, soit 4a + 2b + c = 29 en divisant par 2. C(3) = 274 donne 27a + 9b + 3c = 174, soit 9a + 3b + c = 58 en divisant par 3. Donc (a, b, c) est la solution de (S), et C(x) = 5x³ + 4x² + x + 100.

_Le correcteur cherche : une équation par donnée, la simplification dite, puis la réponse à la question posée._

:::

::: piege
**Erreur : lire l'inverse sans regarder le nombre devant I₃.** Pour deux autres matrices A et B, une copie écrit : « Le calcul donne A × B = 4I₃, donc A⁻¹ = B ». Elle tente parce que tous les zéros sont à leur place. Mais A × A⁻¹ doit valoir I₃, pas 4I₃. On divise par 4 : A × (1/4)B = I₃, donc A⁻¹ = (1/4)B. Avec A⁻¹ = B, les solutions du système seraient quatre fois trop grandes, et le contrôle dans une équation le montrerait.
:::

::: methode

1. Produit : détailler les coefficients et nommer la matrice obtenue.
2. Inverse : déterminant non nul pour dire « inversible » ; produit égal à I₃ pour lire A⁻¹.
3. Système : A × X = K, A inversible, X = A⁻¹ × K dans cet ordre.
4. Contrôle dans les trois équations, puis ensemble des solutions.
5. Situation : une équation par donnée, simplifiée s'il le faut, puis une phrase de réponse.

:::

::: verifie Rédige sur ta feuille
Session principale 2023, exercice 2 : A = (1 1 0 ; −2 1 1 ; 1 −2 2) et B = (4 −2 1 ; 5 2 −1 ; 3 3 3). Calculer le déterminant de A et en déduire que A est inversible. Calculer A × B, puis donner A⁻¹. Donner l'écriture matricielle du système (S) : a + b = 2, −2a + b + c = −6, a − 2b + 2c = −11, puis déterminer a, b et c.

---

Je développe suivant la première colonne : dét(A) = 1 × |1 1 ; −2 2| − (−2) × |1 0 ; −2 2| + 1 × |1 0 ; 1 1| = (2 + 2) + 2 × 2 + 1 = 9. Comme dét(A) ≠ 0, A est inversible.

A × B : première ligne 4 + 5 = 9 ; −2 + 2 = 0 ; 1 − 1 = 0. Deuxième ligne −8 + 5 + 3 = 0 ; 4 + 2 + 3 = 9 ; −2 − 1 + 3 = 0. Troisième ligne 4 − 10 + 6 = 0 ; −2 − 4 + 6 = 0 ; 1 + 2 + 6 = 9. Donc A × B = 9I₃, soit A × (1/9)B = I₃, et A⁻¹ = (1/9)B.

(S) s'écrit A × X = K, avec X = (a ; b ; c) et K = (2 ; −6 ; −11), en colonnes. A est inversible, donc (S) a une unique solution X = A⁻¹ × K = (1/9)B × K. a = (8 + 12 − 11)/9 = 1, b = (10 − 12 + 11)/9 = 1 et c = (6 − 18 − 33)/9 = −5.

Contrôle : 1 + 1 = 2 ; −2 + 1 − 5 = −6 ; 1 − 2 − 10 = −11. Donc a = 1, b = 1 et c = −5.

**Compte tes points** (6 éléments attendus) :

- déterminant détaillé, avec la colonne ou la ligne choisie et les signes + − + ;
- « dét(A) ≠ 0 » écrit avant « inversible » ;
- A × B = 9I₃, avec le détail ;
- division par 9 pour lire A⁻¹ ;
- écriture matricielle, puis A⁻¹ × K ;
- a, b et c, contrôlés dans les équations.

:::

::: retenir
On n'écrit A⁻¹ qu'après un déterminant non nul ou un produit égal à I₃, et on ne quitte un système qu'après l'avoir contrôlé.
:::

## 📊 Statistiques : ajuster, prévoir, choisir un ajustement

Session de contrôle 2022, exercice 1 : le tableau donne yᵢ, montant brut du SMIG en dinars pour une heure de travail (régime de 40 heures par semaine).

| Année | Rang xᵢ | Montant yᵢ |
| ----- | ------- | ---------- |
| 2011  | 1       | 1,421      |
| 2012  | 2       | 1,497      |
| 2013  | 3       | 1,497      |
| 2014  | 4       | 1,584      |
| 2015  | 5       | 1,671      |
| 2016  | 6       | 1,671      |
| 2017  | 7       | 1,763      |
| 2018  | 8       | 1,866      |
| 2019  | 9       | 1,984      |

Une fois le nuage tracé, on demande de justifier un ajustement affine, puis de déterminer une équation de la droite D′ de régression de y en x par la méthode des moindres carrés (résultats au millième) et d'en déduire le SMIG pour une semaine de travail en 2021. La droite de Mayer est D : y = 0,064x + 1,342. En 2021, le SMIG hebdomadaire réel est de 83,12 dinars : lequel des deux ajustements est le plus approprié ? Que faut-il écrire autour des nombres de la calculatrice ?

::: exemple La copie modèle

1. **Ajustement justifié.** Les points du nuage sont presque alignés autour d'une droite qui monte : un ajustement affine entre x et y est justifié.

_Le correcteur cherche : une phrase sur la forme du nuage, pas seulement « oui »._

2. **Paramètres.** x̄ = 5 et ȳ ≈ 1,662. V(x) = (1/9)Σxᵢ² − x̄² = 285/9 − 5² ≈ 6,667 et cov(x ; y) = (1/9)Σxᵢyᵢ − x̄ × ȳ = 78,748/9 − 5 × ȳ ≈ 0,442. Je garde toutes les décimales dans la calculatrice et j'arrondis à la fin.

_Le correcteur cherche : le point moyen, la variance et la covariance, avec leurs formules._

3. **Droite D′.** a = cov(x ; y)/V(x) ≈ 0,0663, soit 0,066 au millième, et b = ȳ − a x̄ ≈ 1,6616 − 0,0663 × 5 ≈ 1,330. Donc D′ : y = 0,066x + 1,330.

_Le correcteur cherche : a et b avec leurs formules, l'arrondi demandé, puis l'équation complète._

4. **Prévision.** L'année 2011 a le rang 1, donc 2021 a le rang 2021 − 2011 + 1 = 11. y = 0,066 × 11 + 1,330 = 2,056 dinars pour une heure, et 2,056 × 40 = 82,24. Le SMIG estimé pour une semaine de travail en 2021 est de 82,24 dinars.

_Le correcteur cherche : le rang calculé, puis le passage de l'heure à la semaine._

5. **Choix.** Avec D : (0,064 × 11 + 1,342) × 40 = 81,84 dinars. Écarts avec la valeur réelle : |83,12 − 82,24| = 0,88 et |83,12 − 81,84| = 1,28. Comme 0,88 < 1,28, l'ajustement par les moindres carrés est le plus approprié.

_Le correcteur cherche : les deux écarts à la valeur réelle, puis leur comparaison._

:::

::: piege
**Erreur : choisir un ajustement par son nom.** Une copie écrit : « La méthode des moindres carrés est plus précise que celle de Mayer, donc D′ est la plus appropriée ». Elle tente parce que la conclusion est juste ici. Mais la question donne une valeur réelle : c'est elle qui départage. La ligne qui manque est la comparaison des deux écarts, 0,88 et 1,28.
:::

::: methode

1. Justifier : dire que les points sont presque alignés autour d'une droite.
2. Paramètres : x̄, ȳ, V(x) et cov(x ; y), sans arrondir avant la fin.
3. Droite : a = cov(x ; y)/V(x), b = ȳ − a x̄, arrondi demandé, équation.
4. Prévoir : calculer le rang de l'année, remplacer, puis donner la valeur dans l'unité demandée.
5. Choisir : calculer les deux écarts à la valeur réelle et garder le plus petit.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2020, exercice 3 : X est le rang de l'année et Y le bénéfice, en dinars, d'un hectare de blé traité par une méthode moderne. De 2012 (X = 1) à 2019 (X = 8), Y vaut successivement 1800 ; 1700 ; 1600 ; 1550 ; 1420 ; 1400 ; 1300 ; 1200. Résultats à 10⁻³ près. Déterminer le coefficient r₁ de corrélation linéaire de la série (X, Y), écrire une équation de la droite D₁ de régression de Y en X, puis estimer le bénéfice d'un hectare en 2024.

---

X̄ = 4,5 et Ȳ = 1496,25. V(X) = 5,25 et cov(X ; Y) = 6300 − 4,5 × 1496,25 = −433,125. De plus σ_X ≈ 2,291 et σ_Y ≈ 189,996.

r₁ = cov(X ; Y)/(σ_X × σ_Y) ≈ −0,995. |r₁| est très proche de 1 : la corrélation est très forte, et l'ajustement affine est justifié.

a = cov(X ; Y)/V(X) = −433,125/5,25 = −82,5 et b = Ȳ − a X̄ = 1496,25 + 82,5 × 4,5 = 1867,5. Donc D₁ : Y = −82,5X + 1867,5.

L'année 2012 a le rang 1, donc 2024 a le rang 2024 − 2012 + 1 = 13. Y = −82,5 × 13 + 1867,5 = 795. Le bénéfice estimé en 2024 est de 795 dinars par hectare.

**Compte tes points** (6 éléments attendus) :

- moyennes et covariance, avec le signe moins ;
- r₁ avec sa formule, compris entre −1 et 1 ;
- a = cov(X ; Y)/V(X), négatif comme r₁ ;
- b calculé avec le point moyen, puis l'équation ;
- rang 13 calculé et écrit ;
- 795 dinars par hectare, en phrase.

:::

::: retenir
Un ajustement se rédige en trois phrases : pourquoi une droite, quelle droite, et ce qu'elle prévoit, avec son unité.
:::

## 🎲 Probabilités : de l'arbre à l'espérance

Session de contrôle 2019, exercice 4 : un client achète au plus un tapis (150 dinars) et un lustre (50 dinars). T est l'événement « le client achète un tapis » et L l'événement « le client achète un lustre ». On donne p(T) = 0,2, p(L/T) = 0,7 et p(L/T̄) = 0,1. On demande de compléter l'arbre pondéré, de montrer que p(L) = 0,22, de donner la loi de X, dépense du client en dinars, puis de calculer son espérance et de l'interpréter. Comment présenter ces calculs ?

::: figure La somme des poids des branches issues d'un même point vaut 1.
<svg viewBox="0 0 300 250"><title>Arbre pondéré complété : T de poids 0,2, puis L de poids 0,7 et son contraire de poids 0,3 ; contraire de T de poids 0,8, puis L de poids 0,1 et son contraire de poids 0,9</title><line x1="30" y1="125" x2="130" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="125" x2="130" y2="185" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="65" x2="240" y2="30" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="65" x2="240" y2="100" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="185" x2="240" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="185" x2="240" y2="220" stroke="#0f172a" stroke-width="1.6"/><circle cx="30" cy="125" r="3.5" fill="#0f172a"/><circle cx="130" cy="65" r="3.5" fill="#0f172a"/><circle cx="130" cy="185" r="3.5" fill="#0f172a"/><circle cx="240" cy="30" r="3.5" fill="#0f172a"/><circle cx="240" cy="100" r="3.5" fill="#0f172a"/><circle cx="240" cy="150" r="3.5" fill="#0f172a"/><circle cx="240" cy="220" r="3.5" fill="#0f172a"/><text x="70" y="88" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,2</text><text x="180" y="38" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,7</text><text x="180" y="158" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,1</text><text x="130" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">T</text><text x="130" y="210" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">T̄</text><text x="252" y="35" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">L</text><text x="252" y="105" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">L̄</text><text x="252" y="155" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">L</text><text x="252" y="225" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">L̄</text><text x="70" y="172" text-anchor="end" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,8</text><text x="180" y="102" text-anchor="end" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,3</text><text x="180" y="222" text-anchor="end" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,9</text></svg>
:::

::: exemple La copie modèle

1. **Arbre.** p(T̄) = 1 − 0,2 = 0,8 ; p(L̄/T) = 1 − 0,7 = 0,3 ; p(L̄/T̄) = 1 − 0,1 = 0,9. Je reporte ces valeurs sur l'arbre ci-dessus.

_Le correcteur cherche : les six poids sur l'arbre, de somme 1 à chaque départ._

2. **Probabilités totales.** T et T̄ forment une partition. Donc p(L) = p(T ∩ L) + p(T̄ ∩ L) = p(T) × p(L/T) + p(T̄) × p(L/T̄) = 0,2 × 0,7 + 0,8 × 0,1 = 0,14 + 0,08 = 0,22.

_Le correcteur cherche : la formule en lettres avant les nombres, puis les deux chemins._

3. **Événements de X.** X = 0 : ni tapis ni lustre, p(X = 0) = p(T̄ ∩ L̄) = 0,8 × 0,9 = 0,72. X = 50 : un lustre seul, p(X = 50) = p(T̄ ∩ L) = 0,08. X = 150 : un tapis seul, p(X = 150) = p(T ∩ L̄) = 0,2 × 0,3 = 0,06. X = 200 : les deux, p(X = 200) = p(T ∩ L) = 0,14.

_Le correcteur cherche : pour chaque valeur, l'événement écrit avec T et L, puis son calcul._

4. **Loi de X.** Contrôle : 0,72 + 0,08 + 0,06 + 0,14 = 1.

| xᵢ  | p(X = xᵢ) |
| --- | --------- |
| 0   | 0,72      |
| 50  | 0,08      |
| 150 | 0,06      |
| 200 | 0,14      |

_Le correcteur cherche : le tableau complet, dont la somme vaut 1._

5. **Espérance.** E(X) = 0 × 0,72 + 50 × 0,08 + 150 × 0,06 + 200 × 0,14 = 4 + 9 + 28 = 41. Sur un grand nombre de clients, un client dépense en moyenne 41 dinars.

_Le correcteur cherche : la somme des produits, puis une phrase avec « en moyenne » et l'unité._

:::

::: piege
**Erreur : prendre une branche pour un chemin.** Une copie écrit : « X = 200 si le client achète les deux articles, donc p(X = 200) = p(L/T) = 0,7 ». Elle tente parce que 0,7 est écrit sur la dernière branche. Mais 0,7 suppose que le tapis est déjà acheté. Acheter les deux, c'est suivre tout le chemin : p(T ∩ L) = 0,2 × 0,7 = 0,14. Avec 0,7, la somme du tableau dépasserait 1.
:::

::: methode

1. Arbre : traduire l'énoncé en lettres, compléter chaque branche par 1 moins l'autre.
2. Probabilités totales : la partition, la formule en lettres, puis les nombres.
3. Variable aléatoire : un événement écrit pour chaque valeur ; pour une loi binomiale, le succès, n et p, puis « au moins un » par le contraire « aucun ».
4. Loi : un tableau, avec la somme contrôlée.
5. Espérance : la somme des produits, puis une phrase avec l'unité.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2026, exercice 3 : A est « l'appel choisi est effectué avec la SIM1 » et B « l'appel choisi est professionnel ». On donne p(A) = 0,6, p(B/A) = 0,84 et p(B/Ā) = 0,24. Montrer que p(B) = 0,6. On choisit au hasard 4 appels et X est le nombre d'appels professionnels parmi eux ; on admet que X suit une loi binomiale. Déterminer ses paramètres, puis la probabilité qu'au moins un des 4 appels soit professionnel.

---

A et Ā forment une partition, et p(Ā) = 1 − 0,6 = 0,4. Donc p(B) = p(A) × p(B/A) + p(Ā) × p(B/Ā) = 0,6 × 0,84 + 0,4 × 0,24 = 0,504 + 0,096 = 0,6.

On répète 4 fois, de façon indépendante, la même épreuve, dont le succès est « l'appel est professionnel », de probabilité p(B) = 0,6. X suit la loi binomiale de paramètres n = 4 et p = 0,6.

« Au moins un appel professionnel » est le contraire de « aucun appel professionnel ». Donc p(X ≥ 1) = 1 − p(X = 0) = 1 − 0,4⁴ = 1 − 0,0256 = 0,9744.

La probabilité qu'au moins un des 4 appels soit professionnel est 0,9744.

**Compte tes points** (6 éléments attendus) :

- partition citée et p(Ā) = 0,4 ;
- formule en lettres, puis les deux produits ;
- p(B) = 0,6 atteint par le calcul ;
- succès nommé, puis n = 4 et p = 0,6 ;
- événement contraire « aucun » écrit ;
- 1 − 0,4⁴ calculé, puis la phrase de réponse.

:::

::: retenir
On multiplie le long d'un chemin, on ajoute les chemins, et l'on termine par une phrase qui parle du client.
:::

## 🕸️ Graphes : parcours, couleurs, chaînes

Session principale 2022, exercice 4 : chaque sommet du graphe (G) est une boutique qui vend une seule marque de téléphone, chaque arête une rue entre deux boutiques ; deux boutiques d'une même rue ne vendent pas la même marque. On demande si un piéton peut visiter toutes les boutiques en passant par chaque rue une fois et une seule. On cherche ensuite le nombre minimal n de marques : donner un sous-graphe complet, justifier que 3 ≤ n ≤ 5, puis déterminer n. Enfin certaines rues passent à sens unique, et l'on compte les chaînes de longueur 4 de B vers D. Comment prouver avec un dessin ?

::: figure Cinq boutiques et sept rues : A a quatre voisines, C et D en ont trois.
<svg viewBox="0 0 360 285"><title>Graphe non orienté des boutiques : sommets A, B, C, D, E et sept rues</title><line x1="160" y1="40" x2="310" y2="55" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="40" x2="40" y2="140" stroke="#0f172a" stroke-width="1.8"/><line x1="40" y1="140" x2="160" y2="245" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="40" x2="160" y2="245" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="40" x2="310" y2="225" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="245" x2="310" y2="225" stroke="#0f172a" stroke-width="1.8"/><line x1="310" y1="55" x2="310" y2="225" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="140" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="40" y="144.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">E</text><circle cx="160" cy="40" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="44.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">A</text><circle cx="310" cy="55" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="310" y="59.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">B</text><circle cx="160" cy="245" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="249.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">D</text><circle cx="310" cy="225" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="310" y="229.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">C</text></svg>
:::

::: figure Les sens de circulation : chaque flèche donne un arc du graphe orienté (G′).
<svg viewBox="0 0 360 285"><title>Graphe orienté G′ des sens de circulation : sommets A, B, C, D, E et dix arcs</title><path d="M 172.3 44.3 Q 233.2 65.4 297.1 56.7" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="297.1,56.7 288.7,61.9 287.7,54" fill="#0f172a"/><path d="M 297.7 50.7 Q 236.8 29.6 172.9 38.3" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="172.9,38.3 181.3,33.1 182.3,41" fill="#0f172a"/><path d="M 51.6 134.1 Q 111.5 103.8 152.1 50.4" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="152.1,50.4 149.9,59.9 143.5,55.1" fill="#0f172a"/><path d="M 148.4 45.9 Q 88.5 76.2 47.9 129.6" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="47.9,129.6 50.1,120.1 56.5,124.9" fill="#0f172a"/><line x1="49.8" y1="148.6" x2="150.2" y2="236.4" stroke="#0f172a" stroke-width="1.8"/><polygon points="150.2,236.4 140.8,233.5 146.1,227.5" fill="#0f172a"/><line x1="160" y1="53" x2="160" y2="232" stroke="#0f172a" stroke-width="1.8"/><polygon points="160,232 156,223 164,223" fill="#0f172a"/><line x1="172.9" y1="243.3" x2="297.1" y2="226.7" stroke="#0f172a" stroke-width="1.8"/><polygon points="297.1,226.7 288.7,231.9 287.7,223.9" fill="#0f172a"/><line x1="301.8" y1="214.9" x2="168.2" y2="50.1" stroke="#0f172a" stroke-width="1.8"/><polygon points="168.2,50.1 177,54.6 170.7,59.6" fill="#0f172a"/><path d="M 307.3 67.7 Q 292 140 307.3 212.3" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="307.3,212.3 301.5,204.3 309.4,202.6" fill="#0f172a"/><path d="M 312.7 212.3 Q 328 140 312.7 67.7" fill="none" stroke="#0f172a" stroke-width="1.8"/><polygon points="312.7,67.7 318.5,75.7 310.6,77.4" fill="#0f172a"/><circle cx="40" cy="140" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="40" y="144.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">E</text><circle cx="160" cy="40" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="44.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">A</text><circle cx="310" cy="55" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="310" y="59.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">B</text><circle cx="160" cy="245" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="249.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">D</text><circle cx="310" cy="225" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="310" y="229.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">C</text></svg>
:::

::: exemple La copie modèle

1. **Parcours.** La chaîne E-A-B-C-D passe par tous les sommets, donc (G) est connexe. Les degrés de A, B, C, D et E sont 4, 2, 3, 3 et 2 : exactement deux sommets, C et D, sont de degré impair. Donc (G) admet une chaîne eulérienne, d'extrémités C et D. Oui, le piéton le peut, par exemple par C-A-B-C-D-A-E-D.

_Le correcteur cherche : « connexe », le nombre de sommets de degré impair, puis la réponse au piéton._

2. **Minimum.** A, B et C sont deux à deux adjacents : ils forment un sous-graphe complet d'ordre 3. Ces trois boutiques ont trois marques différentes, donc n ≥ 3.

_Le correcteur cherche : les sommets nommés, « deux à deux adjacents », puis l'inégalité._

3. **Maximum.** n est le nombre chromatique de (G). Le plus grand degré est 4, donc n ≤ 4 + 1 = 5. Ainsi 3 ≤ n ≤ 5.

_Le correcteur cherche : le plus grand degré, augmenté de 1._

4. **Valeur de n.** Je donne la marque 1 à A, la marque 2 à B et D, la marque 3 à C et E. B et D ne sont pas adjacents, C et E non plus : trois marques suffisent, donc n ≤ 3. Comme n ≥ 3, on a n = 3.

_Le correcteur cherche : une coloration écrite, sa vérification, puis les deux inégalités réunies._

5. **Chaînes.** Pour (G′), l'énoncé donne M⁴ = (7 3 6 4 2 ; 5 6 3 4 3 ; 5 5 4 4 3 ; 3 2 2 2 1 ; 3 5 2 3 3), sommets dans l'ordre alphabétique. Le coefficient de la ligne B et de la colonne D est 4 : il y a 4 chaînes orientées de longueur 4 de B vers D. L'une d'elles est B-C-A-E-D.

_Le correcteur cherche : la ligne du départ, la colonne de l'arrivée, puis une chaîne qui suit les flèches._

:::

::: piege
**Erreur : lire la valeur dans l'encadrement.** Une copie écrit : « 3 ≤ n ≤ 5 et l'on cherche le nombre minimal, donc n = 3 ». Elle tente parce que la réponse est juste. Mais un cycle de cinq sommets, tous reliés à un sixième, contient un sous-graphe complet d'ordre 3 et aucun d'ordre 4 ; il faut pourtant quatre couleurs. La ligne qui manque est une coloration à trois marques, vérifiée.
:::

::: methode

1. Parcours eulérien : connexe, sommets de degré impair comptés, puis conclusion et extrémités.
2. Minimum de couleurs : un sous-graphe complet, avec ses sommets nommés.
3. Maximum : le plus grand degré, plus 1.
4. Valeur : une coloration écrite et vérifiée, puis les deux inégalités.
5. Chaînes de longueur k : ligne du départ et colonne de l'arrivée dans Mᵏ, puis un exemple suivi sur le dessin.

:::

::: figure Le graphe de la question à rédiger : six sommets et dix arêtes.
<svg viewBox="0 0 380 285"><title>Graphe G d'ordre 6 : sommets A, B, C, D, E, F et dix arêtes</title><line x1="190" y1="30" x2="70" y2="110" stroke="#0f172a" stroke-width="1.8"/><line x1="190" y1="30" x2="200" y2="110" stroke="#0f172a" stroke-width="1.8"/><line x1="190" y1="30" x2="330" y2="125" stroke="#0f172a" stroke-width="1.8"/><line x1="70" y1="110" x2="200" y2="110" stroke="#0f172a" stroke-width="1.8"/><line x1="70" y1="110" x2="140" y2="180" stroke="#0f172a" stroke-width="1.8"/><line x1="70" y1="110" x2="80" y2="250" stroke="#0f172a" stroke-width="1.8"/><line x1="200" y1="110" x2="330" y2="125" stroke="#0f172a" stroke-width="1.8"/><line x1="200" y1="110" x2="140" y2="180" stroke="#0f172a" stroke-width="1.8"/><line x1="140" y1="180" x2="330" y2="125" stroke="#0f172a" stroke-width="1.8"/><line x1="140" y1="180" x2="80" y2="250" stroke="#0f172a" stroke-width="1.8"/><circle cx="190" cy="30" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="190" y="34.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">E</text><circle cx="70" cy="110" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="70" y="114.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">C</text><circle cx="200" cy="110" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="200" y="114.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">D</text><circle cx="140" cy="180" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="140" y="184.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">B</text><circle cx="330" cy="125" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="330" y="129.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">A</text><circle cx="80" cy="250" r="13" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.5"/><text x="80" y="254.5" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">F</text></svg>
:::

::: verifie Rédige sur ta feuille
Session de contrôle 2023, exercice 1 : (G) est le graphe d'ordre 6 ci-dessus. Montrer qu'il admet une chaîne eulérienne et justifier qu'il n'admet pas de cycle eulérien. Montrer que son nombre chromatique γ vérifie 3 ≤ γ ≤ 5, puis donner une coloration avec le minimum de couleurs. M est la matrice associée à (G), sommets dans l'ordre alphabétique ; la ligne C de M² est (3 2 4 2 1 1) et celle de M³ est (5 10 6 10 9 6). Combien de chaînes de longueur inférieure ou égale à 3 relient C à F ?

---

La chaîne A-E-C-F-B-D passe par tous les sommets, donc (G) est connexe. Les degrés de A, B, C, D, E et F sont 3, 4, 4, 4, 3 et 2 : exactement deux sommets, A et E, sont de degré impair. Donc (G) admet une chaîne eulérienne. Un cycle eulérien exige que tous les degrés soient pairs : (G) n'en admet pas.

C, D et E sont deux à deux adjacents : ils forment un sous-graphe complet d'ordre 3, donc γ ≥ 3. Le plus grand degré est 4, donc γ ≤ 5. Ainsi 3 ≤ γ ≤ 5.

Couleur 1 : A et C. Couleur 2 : B et E. Couleur 3 : D et F. Aucune arête ne joint A à C, B à E ni D à F : cette coloration convient. Donc γ ≤ 3, et γ = 3 : c'est le minimum de couleurs.

C et F sont adjacents : il y a 1 chaîne de longueur 1. Le coefficient de la ligne C et de la colonne F vaut 1 dans M² et 6 dans M³. Il y a donc 1 + 1 + 6 = 8 chaînes de longueur inférieure ou égale à 3.

**Compte tes points** (6 éléments attendus) :

- « connexe » justifié par une chaîne ;
- deux sommets de degré impair nommés, puis la chaîne eulérienne ;
- cycle eulérien exclu, avec sa raison ;
- sous-graphe complet nommé et plus grand degré, pour l'encadrement ;
- coloration à trois couleurs vérifiée, puis γ = 3 ;
- longueurs 1, 2 et 3 additionnées : 8 chaînes.

:::

::: retenir
Un dessin ne prouve rien tout seul : nomme les sommets, compte les degrés, écris les couleurs.
:::
