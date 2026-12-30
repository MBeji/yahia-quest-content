# Audit : `content/math-bac-sciences-exp/18-rediger-sa-copie`

## Verdict : NE PART PAS

- **Exercices :** 29 questions re-résolues (quiz 5, quatre exercices de 6). **0 clé fausse**, mais 4 à reprendre, dont 2 avec plus d'une réponse défendable.
- **Cours :** les 14 copies (7 modèles, 7 « à toi ») ont été refaites, valeurs numériques par script. **Aucun résultat final n'est faux.** Le défaut est ailleurs : plusieurs copies données comme modèles sautent une justification que le cours exige lui-même.
- **Fidélité :** les questions citées ont été confrontées aux transcriptions et aux images des 9 sessions. Aucun nombre, signe ni exposant ne diffère. Il reste des guillemets autour de textes condensés (m1).
- **Contrôles :** `content:check`, Prettier et longueur des clés sont verts. `content:qa` ne signale rien sur ce chapitre.

**Lecture sur téléphone.** Un élève moyen peut le lire seul : phrases courtes, blocs bien séparés, aucun débordement de page à 390 px. Mais le cours fait environ 29 écrans réponses ouvertes, donc une section par séance (à dire dans l'introduction), et les formules denses (`e^(2x)(−1/2 + e^(−x) + 2x e^(−2x))`, intégrales en toutes lettres, vecteurs sans flèche) ralentissent la lecture.

## BLOCKER : la copie n'aurait pas le barème plein

**B1. `cours.md`, section 3, « à toi » 2022, limite en +∞.** La copie écrit `f(x) = ln x (x − (1/2) ln x) → +∞`. La parenthèse est encore une forme ∞ − ∞, alors que la méthode de la section dit « lever l'indétermination par écrit ». De plus, `(x − 1) ln x ≥ 0` est affirmé sans preuve : c'est la question 2.b du sujet, et l'énoncé ne l'admet pas. Le tableau demandé n'est pas dressé. Remplacer toute la réponse, avant la grille, par :

> En 0⁺ : x ln x → 0 et ln²x → +∞, donc f(x) → −∞ : la droite x = 0 est asymptote à la courbe.
>
> En +∞ : f(x) = x ln x (1 − (ln x)/(2x)). Or (ln x)/x → 0, donc la parenthèse tend vers 1 et f(x) → +∞. De même f(x)/x = ln x (1 − (ln x)/(2x)) → +∞ : branche parabolique de direction (O, j⃗) au voisinage de +∞.
>
> Signe de f′ : x − 1 et ln x sont tous deux négatifs ou nuls sur ]0 ; 1], positifs ou nuls sur [1 ; +∞[. Donc (x − 1) ln x ≥ 0 et, comme x > 0, f′(x) ≥ 1 > 0 : f est strictement croissante.
>
> | x     | 0⁺  |     | +∞  |
> | ----- | --- | --- | --- |
> | f′(x) |     | +   |     |
> | f(x)  | −∞  | ↗   | +∞  |

**B2. `cours.md`, section 3, copie modèle, étape 5.** La section s'appelle « Tableau de variation », mais le tableau est raconté en prose, puis « le correcteur cherche les flèches ». Les tableaux avec ↗ et ↘ existent déjà dans d'autres cours de la matière. Remplacer l'étape 5 par :

> 5. f(ln 2) = −2 + 2 + 2 ln 2 = 2 ln 2. Tableau de variation :
>
> | x     | −∞  |     | ln 2   |     | +∞  |
> | ----- | --- | --- | ------ | --- | --- |
> | f′(x) |     | +   | 0      | −   |     |
> | f(x)  | −∞  | ↗   | 2 ln 2 | ↘   | −∞  |

**B3. `cours.md`, section 7, copie modèle, étape 4.** Les probabilités 0,76, 0,14, 0,04 et 0,06 tombent sans aucun calcul, alors que le sujet demande « Vérifier que p(X = 0) = 0.76 ». Remplacer la phrase avant le tableau par :

> 4. Loi de X :
>    p(X = 0) = p(D̄ ∩ R̄) = 0,8 × 0,95 = 0,76 ;
>    p(X = 2000) = p(D ∩ R̄) = 0,2 × 0,7 = 0,14 ;
>    p(X = 3000) = p(D̄ ∩ R) = 0,8 × 0,05 = 0,04 ;
>    p(X = 6000) = p(D ∩ R) = 0,2 × 0,3 = 0,06.

Commentaire à mettre après le tableau : `_Le correcteur cherche : chaque valeur traduite en événement, le produit, puis le tableau complet._`

**B4. `cours.md`, section 7, « à toi » 2024.** La grille compte « l'indépendance pour les produits », mais la copie n'écrit jamais ce mot : elle perd un point à sa propre grille. Remplacer le premier paragraphe par :

> Soit T_k « le test du k-ième cheval est positif », avec p(T_k) = 0,3 et p(T̄_k) = 0,7. Les tests sont indépendants, donc les probabilités se multiplient. Si le premier positif est le k-ième (1 ≤ k ≤ 5), le fermier paie k tests et 5 vaccins : X = 10k + 200, et p(X = 10k + 200) = 0,7^(k−1) × 0,3. Si les cinq sont négatifs, X = 5 × 10 = 50, et p(X = 50) = 0,7⁵.

## MAJOR

**M1. Section 2, « à toi » 2023.** `lim f = +∞ en +∞` est posé sans preuve, alors que (x + 1)e^(−x) y est une forme indéterminée. Remplacer « ; et lim f = +∞ en +∞. » par :
> . Quand x tend vers +∞, (x + 1)e^(−x) = x e^(−x) + e^(−x) → 0, donc f(x) → +∞.

**M2. Section 2, copie modèle, étape 2.** Les limites sont données sans justification ni renvoi. Remplacer par :
> 2. En 0⁺ : ln x → −∞ et (ln x)/x → −∞, donc f(x) → −∞. En +∞ : (ln x)/x → 0, donc f(x) → +∞. Ainsi f(]0 ; +∞[) = ℝ.

**M3. Section 1, copie modèle.** L'hérédité ne se conclut pas : `uₙ₊₁ ≥ −1` n'est jamais écrit.
- Phrase d'ouverture : `Pour x ≥ −1, f′(x) = (x + 1)/(x + 2) ≥ 0, donc f est croissante sur [−1 ; +∞[.`
- Fin de l'étape 2 : `… Comme f est croissante sur [−1 ; +∞[, f(uₙ) ≥ f(−1) = −1 − ln 1 = −1, c'est-à-dire uₙ₊₁ ≥ −1.`

**M4. Section 1, « à toi » 2026.** Il manque l'appartenance à [1/2 ; 1], la valeur f(1) et la conclusion de l'hérédité. Remplacer de « Comme g est croissante » à « pour tout n. » par :
> Comme 1/2 < α ≤ uₙ ≤ 1 et g est croissante sur [1/2 ; 1] : g(α) ≤ uₙ₊₁ ≤ g(1). Or f(α) = 0 donne g(α) = α, et f(1) = 1 donne g(1) = 5/6 ≤ 1. Donc α ≤ uₙ₊₁ ≤ 1. Par récurrence, α ≤ uₙ ≤ 1 pour tout n.

Puis remplacer « Minorée par α, elle converge » par « Décroissante et minorée par α, elle converge ».

**M5. Section 3, copie modèle, étape 1.** La limite de la parenthèse n'est pas dite. Remplacer par :
> 1. En +∞ : f(x) = e^(2x) (−1/2 + e^(−x) + 2x e^(−2x)). Or e^(−x) → 0 et x e^(−2x) → 0 : la parenthèse tend vers −1/2 et e^(2x) → +∞, donc f(x) → −∞.

À l'étape 2, ajouter « car e^(2x)/x → +∞ » après « → −∞ ».

**M6. Trois « copies qui perdent des points » contiennent une deuxième erreur, non annoncée.**
- **Section 1 :** l'hérédité n'est pas justifiée non plus. Remplacer la citation par : « Soit n ∈ ℕ. Supposons uₙ ≥ −1. Comme f est croissante sur [−1 ; +∞[, uₙ₊₁ = f(uₙ) ≥ f(−1) = −1. Donc pour tout n, uₙ ≥ −1 ».
- **Section 2 :** la continuité manque aussi. Remplacer par : « f est continue sur ]0 ; +∞[ et f(0,7) × f(0,8) < 0, donc f(x) = 0 a une solution unique ». Puis remplacer « Avec la continuité, ces signes donnent » par « La continuité et ces signes donnent ».
- **Section 4 :** l'unité manque aussi. Remplacer par : « 𝒜 = ∫₋₁⁰ (f(x) − f′(x)) dx = (e − 9/2) u.a ».

**M7. Vecteurs et intégrales ne sont pas écrits comme sur une copie.** Les chapitres 11, 13 et 14 écrivent AB⃗, et le chapitre 7 écrit ∫₋₂⁰. Ici, `AB` désigne un vecteur puis une longueur, et « l'intégrale de −1 à 0 de » remplace le symbole.
- **Section 5 :** `(AB⃗, AD⃗) ≡ π/2 [2π]` ; `(OA⃗, OC⃗)` ; `donc AB⃗ = OC⃗` à la place de « AB (vecteur) = OC (vecteur) ».
- **Section 6 :** `AB⃗(1, −4, −3), AC⃗(2, 2, −1) et AB⃗ ∧ AC⃗ = (10, −5, 10) ≠ 0⃗` ; `n⃗(2, −1, 2) = (1/5)(AB⃗ ∧ AC⃗) est normal à P` ; `IA⃗(−2, 1, −2) = −n⃗` ; `IA⃗(2, 2, 2) est normal à P`.
- **Section 3 :** `(O, j⃗)` et `(O, i⃗)`.
- **Section 4, étape 2 :** `∫₋₁⁰ (x + 1)e^(−x) dx = [−(x + 1)e^(−x)]₋₁⁰ + ∫₋₁⁰ e^(−x) dx = −1 + (e − 1) = e − 2.`
- **Section 4, étape 4 :** `𝒜 = ∫₋₁⁰ (f′(x) − f(x)) dx = [f(x)]₋₁⁰ − (e − 2) − ∫₋₁⁰ x dx = 2 − (e − 2) + 1/2 = (9/2 − e) u.a.`
- **Section 4, « à toi » :** `∫₁ᵉ x ln x dx = [(x²/2) ln x]₁ᵉ − ∫₁ᵉ (x/2) dx = e²/2 − (e² − 1)/4 = (e² + 1)/4.`
- **Aussi :** le boss (Q2, Q6) et le défi (Q5).

**M8. `04-defi.json` Q3 : plusieurs réponses défendables.** « Encadrement d'amplitude 0,1 » admet aussi 2,15 < α < 2,25 (vérifié : g(2,15) < 0 < g(2,25)). Remplacer « alors qu'on demande un encadrement d'amplitude 0,1. Quelle est la borne inférieure de cet encadrement ? » par :
> alors qu'on demande d'encadrer α par deux décimaux consécutifs à un chiffre après la virgule. Quelle est la borne inférieure de cet encadrement ?

**M9. `01-pratique.json` Q2 : deux options défendables.** La copie affirme « g(ℝ) = ℝ » sans les limites, donc « g(x) = 0 a une unique solution » n'est pas pleinement justifié non plus. Dans l'énoncé, remplacer « g(ℝ) = ℝ, donc g(x) = 0 a une unique solution α. » par :
> g tend vers −∞ en −∞ et vers +∞ en +∞, donc g(ℝ) = ℝ et g(x) = 0 a une unique solution α.

## MINOR

- **m1. Guillemets sur des textes condensés.** Section 5 : retirer « » autour de « Vérifier que… exponentielle ». Section 6 : écrire `On demande de montrer que A, B et C déterminent un plan P, qu'une équation de P est 2x − y + 2z − 3 = 0, puis que P coupe…`. Section 4 : la citation devient « Montrer que ∫₋₁⁰ (x + 1)e^(−x) dx = e − 2 ».
- **m2. Introduction, « Vérifier ».** « Constater l'égalité » ne couvre pas « Vérifier que 0,7 < α < 0,8 », cité en section 2. Écrire `« Vérifier » : remplacer ou calculer, puis constater le résultat donné.` Aligner le quiz Q1, option r3 (`Remplacer ou calculer, puis constater le résultat donné`) et son explication. « Montrer que », la consigne la plus fréquente, n'est pas expliqué : ajouter `« Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer.`
- **m3. Section 5, « à retenir ».** « Module égal aux longueurs » est faux. Écrire `Le module du rapport donne le rapport des longueurs, son argument donne l'angle, et la conclusion cite le sommet.`
- **m4. Section 3, piège.** La copie ne dit pas que f(x) → +∞. Écrire : « f(x) → +∞ et f(x)/x → 0, donc la droite y = 0 est asymptote ».
- **m5. Section 7, ancrage.** La copie traite p(R) et p(D/R), que l'ancrage ne demande pas. Remplacer la dernière phrase par `On demande p(R), puis p(D/R), puis la loi du coût X. Comment les présenter ?`
- **m6. Commentaires « Le correcteur cherche » absents** aux étapes 3 et 5 de la section 1 et à l'étape 3 de la section 7 (la consigne en veut un par étape).
- **m7. Tableau du fermier.** Il est coupé à 390 px et défile. Le mettre en deux colonnes (`x`, `p(X = x)`) et six lignes.
- **m8. `03-revision.json` Q1.** 0,1 et 0,25 n'apparaissent que dans la copie. Après « sinon l'urne B. », ajouter `On gagne avec la probabilité 0,1 dans l'urne A et 0,25 dans l'urne B.`
- **m9. `03-revision.json` Q4.** La clé est la seule à dire « en +∞ » ; les trois autres disent « au voisinage de +∞ ». Mettre « en +∞ » partout, et remplacer l'option d par `La droite y = 2x + 1 est asymptote à la courbe en +∞`, sans étiquette (même longueur que la clé). Ajouter à l'explication : `Avec y = 2x + 1, l'écart tend vers −2.`
- **m10. `quiz.json` Q4.** Elle rejoue mot pour mot le piège de la section 3. À défaut de la changer, donner une fonction : `Pour f(x) = √x + 3, quelle phrase…` L'explication reste juste.
- **m11. `04-defi.json` Q4.** « Aire exacte, arrondie » se contredit : écrire « Quelle est la bonne valeur de l'aire, arrondie au centième (en u.a) ? ».
- **m12. Introduction.** Ajouter `Travaille une section par séance.`
- **m13. Clés en « a » : 11 sur 13.** Sans effet pour l'élève, l'ordre étant mélangé à l'affichage.

## Portée de mes vérifications
Les textes de remplacement sont vérifiés pour le calcul. Ils n'ont **pas** été rejoués dans les gates ni rendus à l'écran : relancer `content:gates -- --tranche` et un rendu à 390 px après correction. Aucun fichier du dépôt n'a été modifié.
