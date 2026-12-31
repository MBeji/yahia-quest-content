# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Une idée juste qui reste dans ta tête ne rapporte rien : seule la ligne écrite compte.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types, tirées des sujets officiels de la section Mathématiques, et montre ce qu'une copie doit contenir : les hypothèses, les étapes, la justification et la conclusion.

**Comment l'utiliser.** Prends du papier, un stylo et un chronomètre. Pour chaque section, lis la copie modèle, cache-la, puis rédige seul la question du bloc « à toi » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. Travaille une section par séance. La grille « compte tes points » est celle du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer. « Justifier » : donner la raison (définition, théorème ou calcul). « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Calculer » : détailler le calcul jusqu'à la valeur. « Déterminer » : trouver l'objet demandé et prouver que c'est lui. « Résoudre » : trouver toutes les solutions et écrire leur ensemble. « Interpréter graphiquement » : nommer une droite ou une direction de la courbe.

**Gérer les 4 heures.** L'épreuve est notée sur 20 et dure 240 minutes. Compte 11 minutes par point imprimé : un exercice à 3 points vaut environ 35 minutes, un exercice à 7 points environ 75 minutes. Il te reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » te bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir.

## 📈 Étude de fonction : limites, branche infinie, tableau

Session principale 2024, exercice 3 : f(x) = x − (x − 1) ln(x + 1) sur ]−1 ; +∞[, de courbe (C). On demande les limites aux bornes, celle de f(x)/x, leur interprétation graphique, puis le tableau de variation avec f(0) et f(1). Le sujet donne le tableau de f′, strictement décroissante ; une question précédente établit que f′(x) = 0 admet une unique solution α, avec 1,3 < α < 1,4. Comment passer du calcul à la courbe ?

::: exemple La copie modèle

1. **Limite en +∞.** Pour x > 0, f(x) = x [1 − (1 − 1/x) ln(x + 1)]. Or 1 − 1/x → 1 et ln(x + 1) → +∞, donc le crochet tend vers −∞. Comme x → +∞, f(x) → −∞.

_Le correcteur cherche : la forme indéterminée levée par une factorisation, facteur par facteur._

2. **Branche infinie.** f(x)/x = 1 − (1 − 1/x) ln(x + 1) → −∞. La courbe (C) admet une branche parabolique de direction (O, j⃗) au voisinage de +∞.

_Le correcteur cherche : la limite de f(x)/x, puis la phrase avec la direction et le voisinage._

3. **Limite en −1 à droite.** x − 1 → −2 et ln(x + 1) → −∞, donc (x − 1) ln(x + 1) → +∞ et f(x) → −∞. La droite d'équation x = −1 est une asymptote à (C).

_Le correcteur cherche : le signe du produit, puis la droite nommée par son équation._

4. **Dérivée et signe.** f est dérivable sur ]−1 ; +∞[ et f′(x) = 1 − ln(x + 1) − (x − 1)/(x + 1) = 2/(x + 1) − ln(x + 1). f′ est strictement décroissante et f′(α) = 0, donc f′(x) > 0 sur ]−1 ; α[ et f′(x) < 0 sur ]α ; +∞[.

_Le correcteur cherche : le signe de f′ justifié par le sens de variation de f′ et par α._

5. **Tableau de variation.** f(0) = 0 et f(1) = 1, avec 0 < 1 < α.

| x     | −1  | 0   | 1   | α      |     | +∞  |
| ----- | --- | --- | --- | ------ | --- | --- |
| f′(x) |     | +   | +   | 0      | −   |     |
| f(x)  | −∞  | ↗ 0 | ↗ 1 | ↗ f(α) | ↘   | −∞  |

_Le correcteur cherche : les limites aux bouts, les flèches et les deux valeurs demandées._

:::

::: piege
**Erreur : écrire « +∞ − ∞ = 0 ».** Une copie écrit : « Quand x tend vers +∞, x → +∞ et (x − 1) ln(x + 1) → +∞, donc f(x) → +∞ − ∞ = 0 ». Elle tente parce que les deux limites sont justes. Mais +∞ − ∞ est une forme indéterminée : elle ne donne aucun résultat. Il faut factoriser par x, comme à l'étape 1, et l'on trouve −∞.
:::

::: methode

1. Limite : écrire ce que fait chaque facteur ; si la forme est indéterminée, factoriser.
2. Limite infinie en +∞ : calculer aussi la limite de f(x)/x, puis nommer la branche et sa direction.
3. Limite infinie en un réel a : la droite x = a est une asymptote.
4. Signe de f′ : une raison écrite, jamais « on voit que ».
5. Tableau complet : limites, flèches, valeurs demandées.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2020 : f(x) = (x ln(1 + x))/(1 + x) sur ]−1 ; +∞[. Étudier les limites en −1 à droite et en +∞, puis celle de f(x)/x en +∞, et interpréter. On admet f′(x) = (x + ln(1 + x))/(1 + x)². Dresser le tableau de variation.

---

En −1 à droite : x → −1 et ln(1 + x) → −∞, donc x ln(1 + x) → +∞. Comme 1 + x → 0⁺, f(x) → +∞. La droite d'équation x = −1 est une asymptote à la courbe.

En +∞ : f(x) = (x/(1 + x)) × ln(1 + x). Or x/(1 + x) → 1 et ln(1 + x) → +∞, donc f(x) → +∞. De plus f(x)/x = (ln(1 + x))/(1 + x) → 0, car (ln X)/X → 0 quand X → +∞. La courbe admet une branche parabolique de direction (O, i⃗) au voisinage de +∞.

Signe de f′ : (1 + x)² > 0, donc f′(x) a le signe de u(x) = x + ln(1 + x). u est une somme de fonctions strictement croissantes, donc elle est strictement croissante, et u(0) = 0. Donc f′(x) < 0 sur ]−1 ; 0[ et f′(x) > 0 sur ]0 ; +∞[. Enfin f(0) = 0.

| x     | −1  |     | 0   |     | +∞  |
| ----- | --- | --- | --- | --- | --- |
| f′(x) |     | −   | 0   | +   |     |
| f(x)  | +∞  | ↘   | 0   | ↗   | +∞  |

**Compte tes points** (6 éléments attendus) :

- limite en −1 et droite x = −1 ;
- limite en +∞, facteur par facteur ;
- limite de f(x)/x justifiée ;
- branche parabolique de direction (O, i⃗) ;
- signe de f′ par la croissance de u et u(0) = 0 ;
- tableau avec les deux limites et f(0) = 0.

:::

::: retenir
Une limite se justifie facteur par facteur et se termine par une phrase sur la courbe.
:::

## 🔁 Bijection, réciproque et solution unique

Session principale 2020, exercice 4 : f(x) = 1/√(1 + e^(2x)) sur ℝ. Une question précédente donne f′(x) = −e^(2x)/((1 + e^(2x)) √(1 + e^(2x))). On demande de montrer que f réalise une bijection de ℝ sur un intervalle J à préciser, puis : « Montrer que l'équation f(x) = x admet une unique solution α telle que 0,5 < α < 0,6. » Plus loin, on trace la courbe de f⁻¹. La bijection de f suffit-elle pour conclure sur f(x) = x ?

::: exemple La copie modèle

1. **Hypothèses.** f est dérivable, donc continue sur ℝ. Pour tout réel x, e^(2x) > 0, donc f′(x) < 0 : f est strictement décroissante sur ℝ.

_Le correcteur cherche : « continue » et « strictement », avec l'intervalle._

2. **Image et bijection.** En −∞, e^(2x) → 0, donc f(x) → 1. En +∞, e^(2x) → +∞, donc f(x) → 0. Ainsi f(ℝ) = ]0 ; 1[, et f réalise une bijection de ℝ sur J = ]0 ; 1[.

_Le correcteur cherche : les deux limites, puis J avec les bons crochets : 0 et 1 ne sont pas atteints._

3. **Réciproque.** f⁻¹ est définie sur ]0 ; 1[ et, pour x ∈ ℝ et y ∈ ]0 ; 1[, f(x) = y ⟺ f⁻¹(y) = x. Comme f(0) = 1/√2 = √2/2, on a f⁻¹(√2/2) = 0. La courbe de f⁻¹ est la symétrique de celle de f par rapport à la droite y = x : elle passe par le point (√2/2 ; 0).

_Le correcteur cherche : l'équivalence f(x) = y ⟺ f⁻¹(y) = x, et la symétrie citée._

4. **Équation f(x) = x.** Je pose g(x) = f(x) − x. g est dérivable, donc continue, et g′(x) = f′(x) − 1 < 0 : g est strictement décroissante sur ℝ. En −∞, f(x) → 1 et −x → +∞, donc g(x) → +∞. En +∞, f(x) → 0 et −x → −∞, donc g(x) → −∞. Ainsi g(ℝ) = ℝ, qui contient 0 : g(x) = 0, c'est-à-dire f(x) = x, admet une unique solution α.

_Le correcteur cherche : la fonction auxiliaire g, étudiée comme f, puis « 0 appartient à g(ℝ) »._

5. **Encadrement.** g(0,5) ≈ 0,02 > 0 et g(0,6) ≈ −0,12 < 0, donc 0,5 < α < 0,6.

_Le correcteur cherche : les deux valeurs de g, avec leurs signes contraires._

:::

::: piege
**Erreur : utiliser la bijection de f pour résoudre f(x) = x.** Une copie écrit : « f réalise une bijection de ℝ sur ]0 ; 1[, donc l'équation f(x) = x admet une unique solution ». Elle tente parce que le mot « unique » est dans la définition d'une bijection. Mais cette définition parle de f(x) = k, où k est un nombre fixé. Dans f(x) = x, le second membre change avec x. La fonction x ↦ x³ est une bijection de ℝ sur ℝ, et pourtant x³ = x a trois solutions : −1, 0 et 1. Il faut étudier g(x) = f(x) − x.
:::

::: methode

1. Continuité et stricte monotonie, avec l'intervalle.
2. Image par les limites ou les valeurs aux bornes, crochets compris, puis la phrase « f réalise une bijection de I sur J ».
3. Réciproque : écrire f(x) = y ⟺ f⁻¹(y) = x.
4. Équation f(x) = x : poser g(x) = f(x) − x et étudier g.
5. Encadrement : deux valeurs de g de signes contraires.

:::

::: verifie Rédige sur ta feuille
Session principale 2019 : f(x) = √(1 − e^(−x)) sur [0 ; +∞[. Montrer que f possède une fonction réciproque g définie sur [0 ; 1[, que g(x) = −ln(1 − x²), puis que l'équation g(x) = x admet une solution α dans [0,7 ; 0,8].

---

x ↦ 1 − e^(−x) est continue, positive et strictement croissante sur [0 ; +∞[, et la fonction racine carrée est continue et strictement croissante sur [0 ; +∞[ : f est donc continue et strictement croissante. f(0) = 0 et, en +∞, e^(−x) → 0, donc f(x) → 1, et f(x) < 1 car e^(−x) > 0 : 1 n'est pas atteint. Ainsi f réalise une bijection de [0 ; +∞[ sur [0 ; 1[, et sa réciproque g est définie sur [0 ; 1[.

Soit x ∈ [0 ; 1[ et y ≥ 0. g(x) = y ⟺ f(y) = x ⟺ 1 − e^(−y) = x² (les deux membres sont positifs) ⟺ e^(−y) = 1 − x² ⟺ y = −ln(1 − x²), car 1 − x² > 0. Cette valeur est bien positive ou nulle, puisque 1 − x² ≤ 1. Donc g(x) = −ln(1 − x²).

Je pose h(x) = g(x) − x. g est continue sur [0 ; 1[, comme réciproque d'une fonction continue et strictement monotone, donc h est continue sur [0,7 ; 0,8]. De plus h(0,7) ≈ −0,03 < 0 et h(0,8) ≈ 0,22 > 0. Donc h s'annule au moins une fois : g(x) = x admet une solution α dans [0,7 ; 0,8].

**Compte tes points** (6 éléments attendus) :

- f continue et strictement croissante, justifié ;
- image [0 ; 1[, avec 0 atteint et 1 non atteint ;
- équivalence g(x) = y ⟺ f(y) = x ;
- calcul de y, avec 1 − x² > 0 ;
- fonction auxiliaire h, continue ;
- deux valeurs de h de signes contraires.

:::

::: retenir
Une bijection résout f(x) = k ; pour f(x) = x, on étudie g(x) = f(x) − x.
:::

## 🧮 Suite d'intégrales : encadrer, puis passer à la limite

Session de contrôle 2023, exercice 3 : f(x) = e^(−1/(x + 1)) si x > −1, et f(−1) = 0. Les questions précédentes donnent f′(x) = f(x)/(x + 1)², f croissante, et α > 0 l'unique solution de f(x) = x. On pose uₙ = ∫₀^α f(x)/(x + 1)^(n+2) dx. On demande u₀, puis : « Montrer que pour tout n ≥ 0, 0 ≤ uₙ ≤ α/(n + 1) », la limite de uₙ, une relation par intégration par parties, et la limite de n uₙ. Dans quel ordre écrire les arguments ?

::: exemple La copie modèle

1. **Premier terme.** u₀ = ∫₀^α f(x)/(x + 1)² dx = ∫₀^α f′(x) dx = [f(x)]₀^α = f(α) − f(0) = α − 1/e.

_Le correcteur cherche : la dérivée reconnue, le crochet, puis f(α) = α._

2. **Encadrement.** Soit n ∈ ℕ. f est croissante sur [0 ; α] et f(0) = 1/e > 0, donc, pour tout x ∈ [0 ; α], 0 ≤ f(x) ≤ f(α) = α. Comme (x + 1)^(n+2) > 0, 0 ≤ f(x)/(x + 1)^(n+2) ≤ α/(x + 1)^(n+2). Les fonctions sont continues et 0 < α, donc on intègre de 0 à α : 0 ≤ uₙ ≤ α [−1/((n + 1)(x + 1)^(n+1))]₀^α = (α/(n + 1)) (1 − 1/(α + 1)^(n+1)) ≤ α/(n + 1), car 1/(α + 1)^(n+1) > 0.

_Le correcteur cherche : l'encadrement de la fonction « pour tout x », puis l'ordre des bornes avant d'intégrer._

3. **Limite de uₙ.** Pour tout n, 0 ≤ uₙ ≤ α/(n + 1), et α/(n + 1) → 0. Les deux bornes tendent vers 0, donc, par le théorème des gendarmes, uₙ → 0.

_Le correcteur cherche : les deux bornes de même limite et le nom du théorème._

4. **Intégration par parties.** Soit n ≥ 1. On écrit uₙ = ∫₀^α f′(x) × 1/(x + 1)ⁿ dx. On pose v′(x) = f′(x) et w(x) = 1/(x + 1)ⁿ, donc v(x) = f(x) et w′(x) = −n/(x + 1)^(n+1). v et w sont dérivables, à dérivées continues sur [0 ; α]. Donc uₙ = [f(x)/(x + 1)ⁿ]₀^α + n ∫₀^α f(x)/(x + 1)^(n+1) dx = α/(α + 1)ⁿ − 1/e + n uₙ₋₁.

_Le correcteur cherche : les quatre fonctions, les dérivées continues, le crochet._

5. **Limite de n uₙ.** Au rang n + 1, la relation donne (n + 1)uₙ = uₙ₊₁ − α/(α + 1)^(n+1) + 1/e. Or uₙ₊₁ → 0 et, comme α + 1 > 1, α/(α + 1)^(n+1) → 0. Donc (n + 1)uₙ → 1/e. Enfin n uₙ = (n + 1)uₙ − uₙ → 1/e : la suite (n uₙ) converge vers 1/e.

_Le correcteur cherche : le terme isolé dans la relation, puis la limite de chaque morceau._

:::

::: piege
**Erreur : conclure avec une seule borne.** Une copie écrit : « Pour tout n, uₙ ≤ α/(n + 1). Or α/(n + 1) → 0, donc uₙ → 0 ». Elle tente parce que le résultat est juste. Mais la suite constante égale à −1 vérifie la même inégalité et ne tend pas vers 0. Il manque la borne du bas : « 0 ≤ uₙ », car on intègre une fonction positive entre des bornes rangées dans l'ordre croissant.
:::

::: methode

1. Premier terme : chercher une dérivée reconnaissable, puis écrire le crochet.
2. Encadrer la fonction pour tout x de l'intervalle, puis intégrer, bornes dans l'ordre croissant.
3. Limite : deux bornes de même limite, théorème des gendarmes.
4. Intégration par parties : quatre fonctions, dérivées continues, crochet.
5. Limite de n uₙ : isoler ce terme dans la relation.

:::

::: verifie Rédige sur ta feuille
Session principale 2023 : pour n ≥ 1, Uₙ = ∫₁ᵉ √t (1 − ln t)ⁿ dt. Montrer que 1/(n + 1) ≤ Uₙ ≤ e^(3/2)/(n + 1), puis en déduire la limite de Uₙ. Indication ajoutée ici : √t = (t√t)/t.

---

Soit n ≥ 1. Pour tout t ∈ [1 ; e], 0 ≤ ln t ≤ 1, donc (1 − ln t)ⁿ ≥ 0. De plus t ↦ t√t est croissante, comme produit de deux fonctions positives et croissantes, donc 1 ≤ t√t ≤ e√e = e^(3/2). On multiplie par (1 − ln t)ⁿ/t ≥ 0 : (1 − ln t)ⁿ/t ≤ √t (1 − ln t)ⁿ ≤ e^(3/2) (1 − ln t)ⁿ/t.

Les fonctions sont continues et 1 < e, donc on intègre de 1 à e. Une primitive de (1 − ln t)ⁿ/t est −(1 − ln t)^(n+1)/(n + 1), donc ∫₁ᵉ (1 − ln t)ⁿ/t dt = [−(1 − ln t)^(n+1)/(n + 1)]₁ᵉ = 0 + 1/(n + 1). D'où 1/(n + 1) ≤ Uₙ ≤ e^(3/2)/(n + 1).

Les deux bornes tendent vers 0 : par le théorème des gendarmes, Uₙ → 0.

**Compte tes points** (6 éléments attendus) :

- encadrement de t√t pour tout t de [1 ; e] ;
- facteur positif cité avant de multiplier ;
- ordre des bornes avant d'intégrer ;
- primitive et crochet ;
- encadrement final ;
- deux bornes de limite 0 et théorème nommé.

:::

::: retenir
On encadre la fonction, on intègre, puis on conclut avec deux bornes, jamais une seule.
:::

## 📐 Similitudes : nature, rapport, angle, centre, axe

Session de contrôle 2020, exercice 1 : ABC est un triangle équilatéral direct de centre O, J est le milieu de [AC] et K celui de [AB]. S est la similitude directe de centre B telle que S(J) = C. On demande l'angle et le rapport de S, puis S(K), puis les éléments caractéristiques de σ = S ∘ S_(AB), où S_(AB) est la symétrie orthogonale d'axe (AB). Que faut-il écrire pour chaque élément ?

::: figure S envoie J sur C et K sur O : on part toujours de B. L'axe Δ de σ coupe l'angle KBO en deux.
<svg viewBox="0 0 290 260"><path d="M40 220 L240 220 L140 46.8 Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><g fill="none" stroke="#0f6e56" stroke-width="2"><path d="M240 220 L90 133.4"/></g><path d="M259.3 225.2 L32.3 164.4" fill="none" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><g fill="#0f172a"><circle cx="40" cy="220" r="4"/><circle cx="240" cy="220" r="4"/><circle cx="140" cy="46.8" r="4"/><circle cx="140" cy="220" r="4"/></g><g fill="#0f6e56"><circle cx="90" cy="133.4" r="4"/><circle cx="140" cy="162.3" r="4"/></g><g font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"><text x="28" y="238" text-anchor="middle" fill="#0f172a">A</text><text x="244" y="244" text-anchor="middle" fill="#0f172a">B</text><text x="140" y="34" text-anchor="middle" fill="#0f172a">C</text><text x="140" y="242" text-anchor="middle" fill="#0f172a">K</text><text x="76" y="128" text-anchor="middle" fill="#0f6e56">J</text><text x="146" y="148" text-anchor="middle" fill="#0f6e56">O</text><text x="20" y="160" text-anchor="middle" fill="#b45309">Δ</text></g></svg>
:::

::: exemple La copie modèle

1. **Angle de S.** S est de centre B et S(J) = C, donc son angle est (BJ⃗, BC⃗). ABC est équilatéral direct, donc (BC⃗, BA⃗) ≡ π/3 [2π]. La médiane [BJ] est aussi bissectrice, donc (BC⃗, BJ⃗) ≡ π/6 [2π], et (BJ⃗, BC⃗) ≡ −π/6 [2π]. L'angle de S est −π/6.

_Le correcteur cherche : le vecteur de départ écrit en premier, puis le signe justifié par « direct »._

2. **Rapport de S.** Le rapport est BC/BJ. Le triangle BJC est rectangle en J et son angle en B mesure π/6, donc BJ = BC cos(π/6) = (√3/2) BC. Le rapport est 2/√3 = 2√3/3.

_Le correcteur cherche : la longueur d'arrivée divisée par celle de départ, puis la valeur calculée._

3. **Image de K.** O est le centre de gravité du triangle, donc O est sur [BJ] et BO = (2/3) BJ = (√3/3) BC, tandis que BK = BC/2. Donc BO/BK = 2√3/3. De plus (BK⃗, BO⃗) ≡ (BA⃗, BJ⃗) ≡ −π/6 [2π]. Le rapport et l'angle conviennent : S(K) = O.

_Le correcteur cherche : les deux vérifications, la distance et l'angle._

4. **Nature, rapport et centre de σ.** S est directe et S_(AB) est indirecte, de rapport 1, donc σ est une similitude indirecte de rapport 2√3/3 × 1 = 2√3/3. B ∈ (AB), donc S_(AB)(B) = B et σ(B) = S(B) = B. Le rapport est différent de 1, donc σ a un unique point fixe : B est le centre de σ.

_Le correcteur cherche : la nature de la composée, le produit des rapports, puis le point fixe._

5. **Axe de σ.** K ∈ (AB), donc σ(K) = S(K) = O. L'axe de σ porte la bissectrice intérieure de l'angle formé par un point, le centre et l'image du point : c'est la droite Δ qui porte la bissectrice intérieure de l'angle KBO.

_Le correcteur cherche : un point et son image, puis la droite nommée._

:::

::: piege
**Erreur : lire l'angle à l'envers.** Une copie écrit : « S a pour centre B et S(J) = C, donc son angle est (BC⃗, BJ⃗) ≡ π/6 [2π] ». Elle tente parce que la mesure π/6 est juste. Mais l'angle d'une similitude directe va du point vers son image : c'est (BJ⃗, BC⃗) ≡ −π/6 [2π]. Écris d'abord « J ↦ C », puis les vecteurs dans cet ordre.
:::

::: methode

1. Directe, de centre I, avec M ↦ M′ : angle (IM⃗, IM′⃗), du départ vers l'arrivée.
2. Rapport : IM′/IM, longueur d'arrivée sur longueur de départ.
3. Image d'un point : vérifier la distance et l'angle.
4. Composée : nature (directe ou indirecte), produit des rapports, puis centre par le point fixe.
5. Indirecte, de rapport différent de 1 : l'axe est l'ensemble des M tels que IM′⃗ = k IM⃗ ; il porte la bissectrice intérieure de l'angle MIM′.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2019 : dans un repère orthonormé direct (O, u⃗, v⃗), I, D et K ont pour affixes 1 + i, 2i et 3i. g est la similitude indirecte telle que g(I) = D et g(D) = K. Déterminer son rapport, son écriture complexe, son centre Ω et son axe Δ.

---

Rapport : k = DK/ID = |3i − 2i|/|2i − (1 + i)| = 1/|−1 + i| = 1/√2 = √2/2.

Écriture : g est indirecte, donc z′ = a z̄ + b. g(I) = D donne a(1 − i) + b = 2i ; g(D) = K donne −2ia + b = 3i. Par différence, a(1 + i) = −i, donc a = −i/(1 + i) = −(1 + i)/2. Puis b = 3i + 2ia = 3i − i(1 + i) = 1 + 2i. Donc z′ = −((1 + i)/2) z̄ + 1 + 2i.

Centre : k ≠ 1, donc g a un unique point fixe Ω, et z_Ω = (a b̄ + b)/(1 − |a|²). Or a b̄ = −(1 + i)(1 − 2i)/2 = (−3 + i)/2, donc a b̄ + b = (−1 + 5i)/2. Comme 1 − |a|² = 1/2, z_Ω = −1 + 5i.

Axe : M ∈ Δ ⟺ ΩM′⃗ = (√2/2) ΩM⃗. On pose Z = z − z_Ω. Comme Ω est fixe, z′ − z_Ω = a Z̄, avec a = (√2/2) e^(i5π/4). Pour M ≠ Ω, la condition devient e^(i5π/4) Z̄ = Z, soit 5π/4 − arg Z ≡ arg Z [2π], donc arg Z ≡ 5π/8 [π]. Δ est la droite passant par Ω et dirigée par le vecteur d'affixe e^(i5π/8).

**Compte tes points** (6 éléments attendus) :

- rapport DK/ID calculé ;
- forme a z̄ + b, avec le conjugué ;
- a et b obtenus par deux équations ;
- point fixe unique, car k ≠ 1 ;
- affixe de Ω calculée ;
- axe : condition ΩM′⃗ = k ΩM⃗, puis la droite nommée.

:::

::: retenir
Du départ vers l'arrivée : c'est l'ordre des vecteurs pour l'angle et des longueurs pour le rapport.
:::

## 🔢 Arithmétique : résoudre au + bv = c

Session principale 2022, exercice 3 : (E) : 19u + 11v = 1. « Vérifier que (−4, 7) est une solution de (E) », puis « Résoudre dans ℤ × ℤ l'équation (E) ». Ensuite, montrer que u = 7 est l'unique entier de {1, 2, …, 10} tel que 19u ≡ 1 (mod 11). Où le lemme de Gauss intervient-il, et avec quelle hypothèse ?

::: exemple La copie modèle

1. **Solution particulière.** 19 × (−4) + 11 × 7 = −76 + 77 = 1, donc (−4 ; 7) est une solution de (E).

_Le correcteur cherche : le calcul écrit, pas seulement « on vérifie »._

2. **Soustraction.** (u ; v) est solution de (E) ⟺ 19u + 11v = 19 × (−4) + 11 × 7 ⟺ 19(u + 4) = 11(7 − v).

_Le correcteur cherche : une égalité entre deux produits, avec les bons signes._

3. **Bézout, puis Gauss.** L'égalité 19 × (−4) + 11 × 7 = 1 montre, par le théorème de Bézout, que 19 ∧ 11 = 1. Or 11 divise 19(u + 4), donc, d'après le lemme de Gauss, 11 divise u + 4 : il existe k ∈ ℤ tel que u = −4 + 11k.

_Le correcteur cherche : « 19 ∧ 11 = 1 » écrit avant le mot Gauss._

4. **Report et réciproque.** En reportant, 19 × 11k = 11(7 − v), donc v = 7 − 19k, avec le même k. Réciproquement, 19(−4 + 11k) + 11(7 − 19k) = −76 + 77 = 1. L'ensemble des solutions est {(−4 + 11k ; 7 − 19k), k ∈ ℤ}.

_Le correcteur cherche : le même entier k pour u et v, la réciproque, puis l'ensemble._

5. **Congruence.** 19u ≡ 1 (mod 11) ⟺ il existe v ∈ ℤ tel que 19u + 11v = 1 ⟺ u = −4 + 11k, k ∈ ℤ. La condition 1 ≤ −4 + 11k ≤ 10 donne 5 ≤ 11k ≤ 14, donc k = 1 et u = 7. C'est l'unique entier qui convient.

_Le correcteur cherche : la congruence traduite en équation, puis k encadré._

:::

::: piege
**Erreur : appliquer Gauss sans son hypothèse.** Une copie écrit : « 19(u + 4) = 11(7 − v), donc 11 divise 19(u + 4), donc 11 divise u + 4 ». Elle tente parce que la conclusion est juste. Mais 6 divise 4 × 3 sans diviser 3 : la règle est fausse sans condition. La ligne qui manque est « 19 ∧ 11 = 1, donc, d'après le lemme de Gauss ».
:::

::: methode

1. Solution particulière : le calcul écrit.
2. Soustraire les deux égalités pour obtenir deux produits égaux.
3. PGCD égal à 1, justifié (par Bézout), puis lemme de Gauss.
4. Reporter le même k, vérifier la réciproque, écrire l'ensemble.
5. Question qui suit : la traduire par l'équation, puis choisir k.

:::

::: verifie Rédige sur ta feuille
Session principale 2024 : (E) : 5u − 53v = 24. Vérifier que (26 ; 2) est une solution, résoudre (E) dans ℤ × ℤ, puis déterminer les entiers x pour lesquels il existe (u ; v) ∈ ℤ × ℤ avec x = 3 + 5u et x = 27 + 53v.

---

5 × 26 − 53 × 2 = 130 − 106 = 24 : (26 ; 2) est une solution. (u ; v) est solution ⟺ 5u − 53v = 5 × 26 − 53 × 2 ⟺ 5(u − 26) = 53(v − 2).

5 × (−21) + 53 × 2 = 1, donc 5 ∧ 53 = 1 par Bézout. 53 divise 5(u − 26), donc, d'après le lemme de Gauss, 53 divise u − 26 : u = 26 + 53k, k ∈ ℤ. En reportant, 5 × 53k = 53(v − 2), donc v = 2 + 5k. Réciproquement, 5(26 + 53k) − 53(2 + 5k) = 130 − 106 = 24. L'ensemble des solutions est {(26 + 53k ; 2 + 5k), k ∈ ℤ}.

x = 3 + 5u = 27 + 53v équivaut à 5u − 53v = 24 : (u ; v) est solution de (E). Donc x = 3 + 5(26 + 53k) = 133 + 265k. Contrôle avec v : 27 + 53(2 + 5k) = 133 + 265k. Les entiers cherchés sont les x = 133 + 265k, k ∈ ℤ.

**Compte tes points** (6 éléments attendus) :

- vérification calculée ;
- égalité 5(u − 26) = 53(v − 2) ;
- 5 ∧ 53 = 1 justifié, puis Gauss ;
- même k pour u et v ;
- réciproque et ensemble des solutions ;
- x relié à (E), puis x = 133 + 265k.

:::

::: retenir
Pas de Gauss sans la ligne « a ∧ b = 1 », et un seul k pour les deux inconnues.
:::

## 🔺 Complexes : forme exponentielle et angle

Session principale 2024, exercice 1 : (E) : 2√3 z² − (7 − i√3) z + 2√3 − 2i = 0. On demande de vérifier que 2/√3 est solution et d'écrire l'autre sous forme exponentielle. Puis, pour θ ∈ ]−π ; π[ \ {0}, les points M, N et Q ont pour affixes z_M = (2/√3) e^(iθ), z_N = 2/√3 et z_Q = e^(i(θ − π/6)). Il faut montrer que z_M − z_N = (4/√3) sin(θ/2) e^(i(θ/2 + π/2)), et trouver θ pour que MNQ soit rectangle en M. Le sujet imprime aussi z_M − z_Q = (1/√3) e^(i(θ + π/3)). Comment conduire ces calculs ?

::: exemple La copie modèle

1. **Vérification.** 2√3 × (2/√3)² − (7 − i√3)(2/√3) + 2√3 − 2i = 8/√3 − 14/√3 + 2i + 6/√3 − 2i = 0, car 2√3 = 6/√3. Donc 2/√3 est une solution de (E).

_Le correcteur cherche : le remplacement écrit, puis le résultat 0._

2. **Autre solution.** Le produit des solutions est (2√3 − 2i)/(2√3) = 1 − i/√3. Donc z₂ = (√3/2)(1 − i/√3) = √3/2 − i/2. |z₂| = √(3/4 + 1/4) = 1, cos φ = √3/2 et sin φ = −1/2, donc φ = −π/6 convient et z₂ = e^(−iπ/6).

_Le correcteur cherche : le produit c/a, puis le module, le cosinus et le sinus ensemble._

3. **Angle moitié.** z_M − z_N = (2/√3)(e^(iθ) − 1) = (2/√3) e^(iθ/2) (e^(iθ/2) − e^(−iθ/2)) = (2/√3) e^(iθ/2) × 2i sin(θ/2). Comme i = e^(iπ/2), z_M − z_N = (4/√3) sin(θ/2) e^(i(θ/2 + π/2)).

_Le correcteur cherche : e^(iθ/2) mis en facteur, puis la formule d'Euler._

4. **Points distincts et quotient.** θ/2 ∈ ]−π/2 ; π/2[ \ {0}, donc sin(θ/2) ≠ 0 et M ≠ N. MQ = 1/√3, donc M ≠ Q. (z_N − z_M)/(z_Q − z_M) = (z_M − z_N)/(z_M − z_Q) = 4 sin(θ/2) e^(i(π/6 − θ/2)).

_Le correcteur cherche : des points distincts avant de parler d'angle, puis le quotient simplifié._

5. **Conclusion.** MNQ est rectangle en M ⟺ (MQ⃗, MN⃗) ≡ π/2 [π] ⟺ ce quotient est imaginaire pur. Le facteur 4 sin(θ/2) est un réel non nul : qu'il soit positif ou négatif, il ne change pas cette condition, qui équivaut à π/6 − θ/2 ≡ π/2 [π], soit θ ≡ −2π/3 [2π]. Dans ]−π ; π[ \ {0}, la seule valeur est θ = −2π/3.

_Le correcteur cherche : le modulo gardé jusqu'au bout, puis la valeur choisie dans l'intervalle._

:::

::: piege
**Erreur : prendre un facteur négatif pour un module.** Une copie écrit : « z_M − z_N = (4/√3) sin(θ/2) e^(i(θ/2 + π/2)), donc MN = (4/√3) sin(θ/2) pour tout θ de ]−π ; π[ \ {0} ». Elle tente parce que l'écriture ressemble à r e^(iφ). Mais pour θ < 0, sin(θ/2) < 0, et une distance n'est jamais négative. La bonne ligne est MN = (4/√3) |sin(θ/2)|. Pour θ < 0, l'argument de z_M − z_N est alors θ/2 + π/2 + π.
:::

::: methode

1. Vérifier une solution : remplacer et arriver à 0.
2. Autre solution : somme ou produit des racines ; puis module, cosinus et sinus.
3. Somme ou différence avec e^(iθ) : factoriser par e^(iθ/2), puis regarder le signe du facteur réel.
4. Avant un angle ou un quotient : écrire que les points sont distincts.
5. Résoudre avec le modulo, puis garder les valeurs de l'intervalle.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2021 : résoudre z² + z + 1/3 = 0 dans ℂ et écrire sous forme exponentielle la solution z₁ dont la partie imaginaire est positive. A, C et D ont pour affixes 1, z₁ et z_D = i/(3√3). Vérifier que z_D = z₁³ et que (z_D − 1)/(z₁ − 1) = 2/3, puis expliquer comment construire D à partir de A et C.

---

Le discriminant est 1 − 4/3 = −1/3 = (i/√3)². Les solutions sont (−1 + i/√3)/2 et (−1 − i/√3)/2, donc z₁ = −1/2 + i√3/6.

|z₁| = √(1/4 + 1/12) = √(1/3) = 1/√3. cos φ = −√3/2 et sin φ = 1/2, donc φ = 5π/6 convient et z₁ = (1/√3) e^(i5π/6).

z₁³ = (1/√3)³ e^(i5π/2) = (1/(3√3)) e^(iπ/2) = i/(3√3) = z_D.

z₁ ≠ 1, donc A ≠ C. (2/3)(z₁ − 1) = (2/3)(−3/2 + i√3/6) = −1 + i√3/9 = −1 + i/(3√3) = z_D − 1. Donc (z_D − 1)/(z₁ − 1) = 2/3.

Ainsi AD⃗ = (2/3) AC⃗, donc D est sur le segment [AC]. De plus z_D est imaginaire pur, donc D est sur l'axe (O, v⃗). D est le point d'intersection de [AC] et de cet axe.

**Compte tes points** (6 éléments attendus) :

- discriminant et deux solutions ;
- module de z₁ ;
- cosinus et sinus, puis 5π/6 ;
- z₁³ calculé avec la forme exponentielle ;
- quotient vérifié, avec z₁ ≠ 1 ;
- quotient traduit en vecteurs, puis position de D.

:::

::: retenir
Un module est positif, un angle demande des points distincts, un modulo se garde jusqu'à l'intervalle.
:::

## 🎲 Probabilités : tous les chemins, puis la loi

Session de contrôle 2023, exercice 2 : un dé équilibré a deux faces −2 et quatre faces 1 ; une boîte contient deux cartes vertes et trois rouges, indiscernables au toucher. On lance le dé deux fois. Si le produit est positif (événement A), on tire simultanément trois cartes ; sinon, deux cartes. B est « avoir deux cartes vertes » et X est la réduction : 20 dinars par carte verte tirée. On demande p(A), p(B), p(A/B), la loi de X et son espérance. Comment ne perdre aucun cas ?

::: exemple La copie modèle

1. **Événement A.** Le dé est équilibré : à chaque lancer, p(−2) = 2/6 = 1/3 et p(1) = 4/6 = 2/3. Les deux lancers sont indépendants et le produit est positif si et seulement si les deux nombres sont égaux : p(A) = (1/3)² + (2/3)² = 5/9, donc p(Ā) = 4/9.

_Le correcteur cherche : l'indépendance citée et les deux cas favorables._

2. **Événement B.** Les cartes sont indiscernables au toucher et le tirage est simultané : on compte des combinaisons. p(B/A) = (C_2^2 × C_3^1)/C_5^3 = 3/10 et p(B/Ā) = C_2^2/C_5^2 = 1/10. {A, Ā} est une partition de l'univers. Par la formule des probabilités totales, p(B) = 5/9 × 3/10 + 4/9 × 1/10 = 19/90.

_Le correcteur cherche : le type de tirage, la partition et le nom de la formule._

3. **Probabilité conditionnelle.** p(A/B) = p(A ∩ B)/p(B) = (5/9 × 3/10)/(19/90) = (15/90)/(19/90) = 15/19.

_Le correcteur cherche : la définition, avec p(B) au dénominateur._

4. **Loi de X.** On tire 0, 1 ou 2 cartes vertes, donc X prend les valeurs 0, 20 et 40. Chaque valeur s'obtient par A ou par Ā :
   p(X = 0) = 5/9 × C_3^3/C_5^3 + 4/9 × C_3^2/C_5^2 = 5/90 + 12/90 = 17/90 ;
   p(X = 20) = 5/9 × (C_2^1 × C_3^2)/C_5^3 + 4/9 × (C_2^1 × C_3^1)/C_5^2 = 30/90 + 24/90 = 54/90 ;
   p(X = 40) = p(B) = 19/90.

| x   | p(X = x) |
| --- | -------- |
| 0   | 17/90    |
| 20  | 54/90    |
| 40  | 19/90    |

Contrôle : 17/90 + 54/90 + 19/90 = 1.

_Le correcteur cherche : les deux chemins pour chaque valeur, le tableau et la somme égale à 1._

5. **Espérance.** E(X) = 0 × 17/90 + 20 × 54/90 + 40 × 19/90 = 1840/90 = 184/9 ≈ 20,44 dinars.

_Le correcteur cherche : la somme des produits, puis la valeur avec son unité._

:::

::: piege
**Erreur : ne garder qu'un chemin.** Une copie écrit : « X = 0 signifie que toutes les cartes tirées sont rouges, donc p(X = 0) = 5/9 × C_3^3/C_5^3 = 5/90 ». Elle tente parce que « trois rouges » vient tout de suite à l'esprit. Mais on obtient aussi X = 0 avec un produit négatif, en tirant deux rouges : il faut ajouter 4/9 × C_3^2/C_5^2 = 12/90. La somme des probabilités, 78/90 au lieu de 1, aurait donné l'alerte.
:::

::: methode

1. Dire le type d'épreuve : indépendance, tirage simultané, combinaisons.
2. Citer la partition et la formule des probabilités totales.
3. Probabilité conditionnelle : la définition, puis le quotient.
4. Loi : toutes les valeurs, tous les chemins, tableau, somme égale à 1.
5. Espérance : somme des produits, avec l'unité s'il y en a une.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2020 : U₁ contient deux boules noires et deux blanches ; U₂ contient une noire et trois blanches ; toutes les boules sont indiscernables au toucher. On tire au hasard une boule de U₁. Si elle est blanche (événement A), on la remet dans U₁ ; si elle est noire, on la met dans U₂. Puis on tire simultanément deux boules de U₂. B est « tirer deux boules blanches de U₂ » et X le nombre de boules noires restantes dans U₂. Calculer p(B), puis donner la loi de X.

---

Les boules sont indiscernables au toucher et le second tirage est simultané : on compte des combinaisons. p(A) = 2/4 = 1/2 = p(Ā).

Si A est réalisé, U₂ contient 1 noire et 3 blanches : p(B/A) = C_3^2/C_4^2 = 1/2. Si Ā est réalisé, U₂ contient 2 noires et 3 blanches : p(B/Ā) = C_3^2/C_5^2 = 3/10. {A, Ā} est une partition de l'univers. Par la formule des probabilités totales, p(B) = 1/2 × 1/2 + 1/2 × 3/10 = 2/5.

X prend les valeurs 0, 1 et 2.

- X = 0 : on a tiré la seule noire (cas A) ou les deux noires (cas Ā). p(X = 0) = 1/2 × (C_1^1 × C_3^1)/C_4^2 + 1/2 × C_2^2/C_5^2 = 1/4 + 1/20 = 6/20.
- X = 1 : on a tiré deux blanches (cas A) ou une noire et une blanche (cas Ā). p(X = 1) = 1/2 × 1/2 + 1/2 × (C_2^1 × C_3^1)/C_5^2 = 1/4 + 3/10 = 11/20.
- X = 2 : on a tiré deux blanches dans le cas Ā. p(X = 2) = 1/2 × 3/10 = 3/20.

| x   | p(X = x) |
| --- | -------- |
| 0   | 6/20     |
| 1   | 11/20    |
| 2   | 3/20     |

Contrôle : 6/20 + 11/20 + 3/20 = 1.

**Compte tes points** (6 éléments attendus) :

- tirage simultané et combinaisons ;
- contenu de U₂ dans chaque cas ;
- partition et formule des probabilités totales ;
- p(B) = 2/5 ;
- les deux chemins pour X = 0 et pour X = 1 ;
- tableau et somme égale à 1.

:::

::: retenir
Pour chaque valeur de X, cherche tous les chemins ; la somme égale à 1 est ton alarme.
:::

> 🏆 Relis ta copie avec les yeux du correcteur : chaque « donc » doit avoir son « car », chaque théorème ses hypothèses.
