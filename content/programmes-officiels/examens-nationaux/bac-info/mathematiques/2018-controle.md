---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: mathématiques
session: 2018
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Math%C3%A9matiques/math-2018-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Math%C3%A9matiques/math-2018-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: df51e9592752
lecture: vision
entete_ministere: true
---


> République Tunisienne — Ministère de l'Éducation · Examen du baccalauréat · Session 2018 · Session de contrôle · Épreuve : Mathématiques · Section : Sciences de l'informatique · Durée : 3h · Coefficient de l'épreuve : 3. Le sujet comporte 3 pages numérotées de 1/3 à 3/3.

## Exercice 1 (4 points)

On considère la matrice A = [−1 −2 1 ; 1 1 1 ; 2 −1 1]

1) Calculer det A. En déduire que A est inversible.
2) a) Montrer que A² = [1 −1 −2 ; 2 −2 3 ; −1 −6 2]
   b) Vérifier que A³ − A² = −7 × I₃ où I₃ est la matrice unité d'ordre 3.
   c) En déduire A⁻¹ la matrice inverse de A.
3) On considère le système (S) suivant { −x − 2y + z = 3 ; x + y + z = 7 ; 2x − y + z = 1 } où x, y et z sont des réels
   a) Écrire ce système sous forme matricielle.
   b) Résoudre alors le système (S).

## Exercice 2 (4,5 points)

Une urne contient trois boules blanches et trois boules noires. On tire au hasard, successivement et avec remise, n boules de l'urne (n étant un entier supérieur ou égal à 2)

On considère les événements :
A : « obtenir des boules de couleurs différentes »
B : « obtenir au plus une boule blanche »
C : « obtenir n boules de même couleur »
D : « obtenir une seule boule blanche »

1) a) Montrer que p(C) = 1/2^(n−1)
   b) Calculer p(D)
2) a) Montrer que p(A) = 1 − 1/2^(n−1)
   b) Montrer que p(B) = (n + 1)/2ⁿ
   c) Vérifier que p(A∩B) = p(D)
3) Soit (uₙ) la suite définie pour n ≥ 2 par : uₙ = 2^(n−1) − (n + 1)
   a) Montrer que (uₙ) est croissante.
   b) En déduire que uₙ s'annule uniquement pour n = 3.
4) Pour quelles valeurs de n a-t-on p(A∩B) = p(A)×p(B) ?

## Exercice 3 (5,5 points)

1) On considère l'équation (E) : 5x − 26y = 1 où x et y sont des entiers relatifs.
   a) Vérifier que (−5 , −1) est une solution de (E).
   b) En déduire l'ensemble des solutions de (E).
2) On assimile chaque lettre de l'alphabet à un entier comme l'indique le tableau ci-dessous

| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |

On définit un procédé de codage de la façon suivante :
- à la lettre que l'on veut coder, on associe l'entier n correspondant dans le tableau.
- on calcule le reste de la division euclidienne de 5n + 2 par 26 que l'on note m.
- à l'entier m, on associe la lettre correspondante dans le tableau.

   a) Vérifier que la lettre F est « codée » B.
   b) Coder le mot BAC, sachant que le codage s'effectue ''lettre par lettre'' et dans l'ordre.
3) a) Montrer que pour tous entiers n et m, on a :
      5n + 2 ≡ m [26] ⇔ n ≡ 21m + 10 [26]
   b) En déduire un procédé permettant de reconnaitre une lettre « codée »
   c) Reconnaitre le mot dont le code est « UA ».

## Exercice 4 (6 points)

1) On considère la fonction f définie sur ]1, +∞[ par : f(x) = x/ln x.
   a) Calculer les limites suivantes : lim_{x→1⁺} f(x) et lim_{x→+∞} f(x)
   b) Déterminer lim_{x→+∞} f(x)/x et interpréter graphiquement le résultat.
2) a) Vérifier que pour tout x ∈ ]1, +∞[, f'(x) = (ln x − 1)/(ln x)².
   b) Dresser le tableau de variations de f.
   c) Montrer que la restriction de f réalise une bijection de [e, +∞[ sur [e, +∞[. On note f⁻¹ sa réciproque.
3) Tracer les courbes représentatives de f et f⁻¹ dans un repère orthonormé (O, vec(i), vec(j)).
4) On définit la suite (uₙ) par u₀ = 3 et pour tout n ∈ ℕ, uₙ₊₁ = f(uₙ)
   a) Montrer, par récurrence, que pour tout n ∈ ℕ, uₙ ≥ e
   b) Montrer que la suite (uₙ) est décroissante.
   c) En déduire que la suite (uₙ) est convergente et déterminer sa limite.
5) a) Montrer que pour tout x ≥ e, f'(x) = 1/4 − (1/4)(1 − 2/ln x)²
   b) En déduire que pour tout x ≥ e, 0 ≤ f'(x) ≤ 1/4
6) a) Montrer, à l'aide de l'inégalité des accroissements finis, que pour tout n ∈ ℕ,
      |uₙ₊₁ − e| ≤ (1/4)|uₙ − e|
   b) En déduire que, pour tout n ∈ ℕ, |uₙ − e| ≤ 1/4ⁿ
   c) Retrouver ainsi la limite de la suite (uₙ).

## Rattachement

- Exercice 1 : déterminant, carré, inverse par polynôme annulateur, système → 11 matrices et systèmes linéaires.
- Exercice 2 : tirages avec remise, schéma de Bernoulli, indépendance, suite auxiliaire → 13 probabilités.
- Exercice 3 : équation ax + by = c, congruences, codage → 09 arithmétique.
- Exercice 4 : ln (limites, variations), réciproque, suite récurrente, inégalité des accroissements finis → 06 logarithme (dominante : étude de f et suite).
