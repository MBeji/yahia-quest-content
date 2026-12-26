# AUDIT-20 : Les nombres premiers

**Verdict : À CORRIGER (retouches légères). 0 BLOCKER, 1 MAJOR, 11 MINOR.** Aucune clé fausse. Les 30 questions ont été résolues sans voir les clés, puis
recalculées par script (`scratchpad/audit-20/calc.py`) : valeur de vérité de chaque option des QCM et des `multi`, réponses numériques, appariements. Les
exemples et les `::: verifie` calculables du cours sont recalculés aussi. Le chapitre n'a pas été modifié.

## MAJOR

**M1. `exercices/01-pratique.json` Q3 (un seul est premier) : la question 2 donne la réponse aux deux tiers.** Q2 fait trouver 187 = 11 × 17 et
221 = 13 × 17, qui sont les distracteurs a et b de Q3.
- Correction : option a « 209 », option b « 253 » ; c « 247 » et d « 223 » inchangées, étiquettes inchangées (aucun n'est divisible par 2, 3, 5 ou 7).
- Explication : « 209 = 11 × 19, 253 = 11 × 23 et 247 = 13 × 19. Pour 223, on a 15² = 225 : aucun des premiers 2, 3, 5, 7, 11, 13 ne le divise. »

## MINOR

**m1. `exercices/02-boss.json` Q3 (12 diviseurs) : la réponse 72 est la figure du cours**, une grille de 12 cases légendée « Les diviseurs de 72 ».
- Énoncé : remplacer « 2ᵃ × 3ᵇ » par « 2ᵃ × 5ᵇ ». `value` : **160**.
- Explication : « Il faut (a + 1)(b + 1) = 12. Les choix (11, 0), (5, 1), (3, 2), (2, 3), (1, 5) et (0, 11) donnent 2 048, 160, 200, 500, 6 250 et
  48 828 125. Le plus petit est 160. »

**m2. `exercices/03-revision.json` Q1 et Q2, explications : la règle générale « plus petit / plus grand exposant » est énoncée**, alors que la fiche la
classe ⛔. Le cours, lui, raisonne sur un exemple et respecte la borne. Écrire :
- Q1 : « Un diviseur commun divise b, donc son exposant de 2 ne dépasse pas 2. Il divise a, donc son exposant de 3 ne dépasse pas 2. 5 et 7 ne sont pas
  communs. a ∧ b = 2² × 3² = 36. »
- Q2 : « Un multiple commun contient 2³, 5 et 7², à cause de a, et 3², à cause de b. Le plus petit est a ∨ b = 2³ × 3² × 5 × 7². Le produit 2 × 7 est le PGCD. »

**m3. `exercices/04-defi.json` Q4, explication : inverse de 11 modulo 26 déguisé** (« 19 × 11 = 8 × 26 + 1 » sort de nulle part ; l'inverse est ⛔). Clé 17
juste. Écrire : « 11x + 4 = 26q + 9 donne 11x = 26q + 5 = 22q + (4q + 5), donc 11 divise 4q + 5. Comme x ≤ 25, q ≤ 10, et 4q + 5 est l'un des nombres 5, 9,
13, …, 45 : seul 33 convient, avec q = 7. Alors 11x = 187 et x = 17. »

**m4. `exercices/03-revision.json` Q5 (clés de cryptage) : proche de deux textes.** Les valeurs 9, 13 et 4 sont celles de `math-bac-math/17`, mission
interactive Q5 ; et le cours vient de montrer que 4 ∧ 26 = 2. Prendre a « 21 » au lieu de 9 et d « 22 » au lieu de 4 ; clés a, c, e inchangées.
Explication : « La condition est a ∧ 26 = 1, avec 26 = 2 × 13. Elle est vraie pour 21, 15 et 25. Elle est fausse pour 13 et 39, multiples de 13, et pour 22, pair. »

**m5. `exercices/01-pratique.json` Q4 (12³ × 15²) : garder, préciser l'énoncé.** Voir « Points demandés ». Énoncé : « Quelle est la décomposition canonique
de 12³ × 15² en facteurs premiers ? » Au passage, d « 2⁵ × 3⁶ × 5² » (194 400 × 3, faux) évite que la clé réunisse les facteurs majoritaires 3⁵ et 5².

**m6. `exercices/04-defi.json` Q5, explication : « p impair donne 16 divise p⁴ − 1 » n'est pas justifié.** Écrire : « p⁴ − 1 = (p² − 1)(p² + 1). p = 2k + 1
donne p² − 1 = 4k(k + 1), multiple de 8, et p² + 1 est pair : 16 divise p⁴ − 1. 3, 5 et 16 sont premiers entre eux deux à deux, donc 240 divise toujours. »
Garder la suite (3, Fermat pour 5, PGCD de 2 400 et 14 640).

**m7. `exercices/02-boss.json` Q6 : les coefficients b et c heurtent la racine a/b du cours.** Écrire f(x) = 4x³ + mx² + nx − 9, « où m et n sont des entiers
relatifs inconnus ». Clé 9 inchangée ; les 9 fractions sont chacune racine pour un choix de coefficients entiers (vérifié).

**m8. `cours.md`, critère de primalité : « soit p son plus petit diviseur premier », puis « m divise n, donc m ≥ p ».** m n'est pas supposé premier : il faut
le plus petit diviseur tout court. Écrire : « si n est composé, soit p son plus petit diviseur distinct de 1 : il est premier. On écrit n = pm. » La suite est juste.

**m9. `cours.md`, cryptage : « on fixe a et b dans ℕ »** laisse passer a = 0, pour lequel a ∧ 26 n'est pas défini au chapitre 19 (PGCD dans ℕ*). Écrire :
« on fixe a dans ℕ* et b dans ℕ ».

**m10. `cours.md`, diviseurs de pᵃ × qᵇ : la somme n'est pas justifiée.** Ajouter après « pS − S = pᵃ⁺¹ − 1 » : « Pour pᵃ × qᵇ, on développe
(1 + p + … + pᵃ)(1 + q + … + qᵇ) : chaque diviseur pⁱ × qʲ apparaît une seule fois. »

**m11. `cours.md`, `::: retenir` de la même section : « On ajoute 1 à chaque exposant, puis on multiplie »** se lit comme la formule générale, classée ⛔.
Écrire : « Pour pᵃ : a + 1 diviseurs. Pour pᵃ × qᵇ : (a + 1)(b + 1). »

## Points demandés

- **Pratique Q4 : garder.** Le cours définit la décomposition canonique par des nombres premiers p₁ < p₂ < … < pₖ, et son piège classique traite « 360 =
  2³ × 45 ». Les options a et c valent bien 388 800, comme la clé, mais ne sont pas des décompositions canoniques : une seule réponse est défendable. C'est
  exactement l'erreur que nomme l'étiquette. La 2ᵉ (`04-arithmetique`, quiz Q5, 396) fait de même. La précision de m5 lève le dernier doute.
- **Nombre de diviseurs : conforme.** La fiche inclut une puissance d'un premier et un produit de deux. Nombre justifié par l'unicité et la grille ; somme à
  compléter (m10). Défi Q1 emploie trois facteurs premiers, mais compte des choix d'exposants sans invoquer de formule : admissible en défi.
- **Preuves : justes, sauf la formulation de m8.** 1 (ni premier ni composé), 2 (seul premier pair) et 0 (divisible par 2) sont traités. Infinité : correcte,
  N ≥ 2. Existence : récurrence sur « tous les entiers de 2 à n », correcte. Unicité : dite admise, dans le cours et le résumé. Le 19 énonce bien ce qui
  sert : différence, diviseur commun qui divise le PGCD, Gauss (étendu à c = 0). Le binôme et Cₙᵖ viennent du 18.
- **Doublons : aucun, seulement la proximité de m4.** Énoncés lus un à un dans 19, dans `math-2eme-sec-sciences-info/04` et dans `math-bac-math` 16 et 17,
  annales comprises. Voisins sans être re-chiffrés : 19 quiz Q2 (diviseurs de 50, par liste), 19 défi Q4 (divisibilité par 6), bac 16 (Fermat en congruences).
- **Erreurs du manuel : absentes ou rectifiées.** 38 est dans le crible ; critère écrit « p ≤ √n » ; ni record de 2005 ni égalité de fractions sans hypothèse.
- **⛔ : ni congruence, ni ≡, ni Bézout, ni φ.** Restent m2, m3 et m11.
- **Figures : 2 rendues et regardées, justes.** Crible : 49 cases de 2 à 50, vertes si et seulement si premières, barrées sinon. Grille : les 12 diviseurs de 72.
  Aucun texte superposé, légendes conformes.
- **Forme** : clé strictement la plus longue 0 fois sur 11 QCM. Étiquettes d'erreur conformes à leurs libellés. 8 notions.

## Contre-vérification

**Verdict : CONFORME.** Les 12 corrections (M1, m1 à m11) sont dans les fichiers, relues une à une. Aucun reste à corriger ; je n'ai rien modifié dans le chapitre.

- **Calculs relancés** (`calc.py`, mis à jour pour boss Q3 et l'option d de pratique Q4) : toutes les clés, chaque option des QCM et des `multi`, tout concorde.
  Pratique Q3 : 209 = 11 × 19, 253 = 11 × 23, 247 = 13 × 19, 223 premier. Pratique Q4 : a, b et c valent 388 800, d vaut 583 200 ; seule b n'a que des bases
  premières. Boss Q3 : 160. Révision Q5 : 21, 15 et 25 conviennent ; 13, 22 et 39 non. Défi Q4 : 17, seule solution entre 0 et 25.
- **Diviseurs** : nombre et somme justifiés, énoncés pour pᵃ et pᵃ × qᵇ seulement, dans le cours, le « retenir » et le résumé. Défi Q1 (trois facteurs)
  compte des choix d'exposants, sans formule.
- **⛔** : règle min / max absente du cours, du résumé et des explications ; l'inverse modulo 26 a disparu de l'explication du défi Q4.
- **Doublons** : aucun. 209 figure aussi dans `math-bac-math/17`, examen 2022 principale (décomposition de 209, puis congruences), mais ici c'est un
  distracteur d'une question de primalité. 160, 253, 21 et 22 ne rejouent aucune question.
- **Gates** : `content:check` et `content:figures:check` verts. `content:tranche --chapters 20` vert : clé la plus longue 0 sur 11, aucun candidat gabarit. Il
  signale une paire proche (0,47), révision Q4 et défi Q4 : voulue, l'une fait crypter quatre lettres, l'autre décrypter un rang avec d'autres coefficients.
  `content:qa:strict` sort en 1 : 13 erreurs, toutes au chapitre 21 (étiquettes `math.vec.*` non déclarées). Aucune ligne, erreur ou avertissement, sur le 20.
