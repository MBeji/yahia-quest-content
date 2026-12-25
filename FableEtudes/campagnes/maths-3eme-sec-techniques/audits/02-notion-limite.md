# Audit — `02-notion-limite` (3ème Sciences techniques, fiche § 2.2)

**Verdict : ne part pas** — 0 BLOCKER, 10 MAJOR, 8 MINOR.

- **30 questions re-résolues** à l'aveugle, puis refaites avec sympy : **0 clé fausse**, aucune double réponse. Explications justes.
- Cours : tous les exemples, pièges et `::: verifie` recalculés, aucun résultat faux.
- Figures : 5 SVG rendus en PNG, coordonnées contrôlées : justes, sans chevauchement, légendes fidèles.
- Clé strictement la plus longue : 3/23 = 13 % (conforme). `content:qa:strict` : 0 erreur. Prettier : conforme.

## Les trois points demandés

- **(a) `04-defi` Q1, √(x + 5) − √x : dans les bornes, mais mal préparée.** La fiche met la quantité conjuguée en ✅ et cite l'ex. 12, qui est ce même calcul. La limite de composée (⛔) n'est pas nécessaire : √(x + 5) > A dès que x > A², c'est la définition du cours. En revanche, la technique n'a qu'une phrase de cours, sans exemple, et l'explication ne justifie pas « le dénominateur tend vers +∞ ». Voir MAJOR 1.
- **(b) Ligne « ℓ avec ±∞ » : juste, à garder.** Ce n'est pas un ajout : elle fusionne les deux dernières colonnes du tableau du manuel (p.27). Somme et quotient restent vrais pour ℓ = 0 (la fiche le note), le cas 0 × ∞ est exclu, et la phrase qui suit corrige le `[sic]` du signe. Rien à changer.
- **(c) `04-defi` Q2, numérateur qui s'annule : déductible, pas énoncé.** C'est la contraposée du tableau « ℓ/0 avec ℓ ≠ 0 est infini ». Acceptable en défi, mais la difficulté 2 est sous-évaluée et la conséquence mérite une phrase (MINOR 1). Autre défaut, plus grave : doublon avec le chapitre 03 (MAJOR 2).

## MAJOR

**1. `cours.md` § « Lever une indétermination à l'infini » + `04-defi` Q1 — technique testée sans exemple résolu.** La conjuguée arrive dans le même bloc que la factorisation, sans exemple.
Cours, à insérer juste avant le `::: verifie` de la section :

```
::: exemple Une différence de racines : √(x + 3) − √(x + 1) en +∞
1. Les deux racines tendent vers +∞, car √(x + 1) > A dès que x > A² : forme ∞ − ∞.
2. On multiplie et on divise par √(x + 3) + √(x + 1) : le numérateur devient (x + 3) − (x + 1) = 2.
3. Il reste 2/(√(x + 3) + √(x + 1)) : le dénominateur tend vers +∞, donc la limite est 0.
:::
```

`04-defi` Q1, à réécrire pour ne pas rejouer cet exemple (d2, clé `d`) :
- énoncé : « Que vaut lim x→+∞ 1/(√(x + 5) − √x) ? »
- a « 0 » (`math.lim.forme-indeterminee-concluse`) ; b « 1/5 » (`math.lim.termes-negligeables-gardes`) ; c « 1/√5 » (`math.num.racine-distribuee-sur-somme`) ; d « +∞ »
- explication : « En multipliant en haut et en bas par la quantité conjuguée, on obtient (√(x + 5) + √x)/5. Les deux racines dépassent tout nombre A dès que x > A² : la limite est +∞. Répondre 0, c'est croire que la différence √(x + 5) − √x tend vers +∞. »

**2. `04-defi` Q2 — doublon avec `03-continuite/04-defi` Q3.** Les deux questions aboutissent à la même fonction (x² + x − 6)/(x − 2), au même point 2 et à la même limite 5 ; l'énoncé du chapitre 03 donne cette limite. `content:tranche` ne le signale pas.
- énoncé : « f(x) = (x² + ax − 15)/(x − 3) a une limite finie en 3. Que vaut cette limite ? » ; clé numérique **8** ; `difficulty` 3 (la rampe reste croissante)
- explication : « Le dénominateur tend vers 0. Si le numérateur tendait vers un réel non nul, le quotient serait infini : il doit donc tendre vers 0, soit 9 + 3a − 15 = 0 et a = 2. Alors, pour x ≠ 3, f(x) = (x − 3)(x + 5)/(x − 3) = x + 5, qui tend vers 8. »

**3. `04-defi` Q4 — option « consensus ».** m = 2 est dans deux options, la limite 3 dans trois : la clé (2 ; 3) se trouve en croisant les valeurs les plus fréquentes. Équilibrer en 2 × 2 (clé `d` inchangée) :
- a « (−2 ; 1/4) » (`math.lim.termes-negligeables-gardes`) ; b « (−2 ; 3) » ; c « (2 ; 1/4) » (étiquette actuelle) ; d « (2 ; 3) »
- explication, à ajouter : « Prendre m = −2 est une erreur de signe dans m − 2 = 0. »

**4. `02-boss` Q3 — rejoue l'exemple du cours.** (√(x + 2) − 3)/(x − 7) en 7 est l'exemple (√(x + 1) − 3)/(x − 8) en 8 décalé d'une unité : même calcul, même réponse 1/6.
- énoncé : « Que vaut lim x→4 (√(2x + 1) − 3)/(x − 4) ? » (d2, clé `c`)
- a « 0 » (`math.lim.forme-indeterminee-concluse`) ; b « 1/6 » ; c « 1/3 » ; d « 2/3 »
- explication : « On multiplie par la quantité conjuguée : le numérateur devient 2x + 1 − 9 = 2(x − 4). Pour x ≠ 4, le quotient vaut 2/(√(2x + 1) + 3), qui tend vers 2/6 = 1/3. La valeur 1/6 oublie le facteur 2, et 2/3 oublie le terme + 3 de la somme. »

**5. `03-revision` Q2 — rejoue un `::: verifie`.** (5x + 2)/(x² − 3) est (3x + 1)/(x² − 5) avec d'autres nombres : même décomposition, même réponse 0. La remplacer par la forme 0 × ∞, jamais calculée dans le chapitre (manuel, act. 20) :
- énoncé : « Que vaut lim x→+∞ (3/x) × (x + √x) ? » (d2, clé `b`)
- a « 0 » (`math.lim.forme-indeterminee-concluse`) ; b « 3 » ; c « 6 » (`math.lim.valeur-et-limite-confondues`) ; d « +∞ » (`math.lim.forme-indeterminee-concluse`)
- explication : « Forme 0 × ∞ : on développe. Pour x > 0, le produit vaut 3 + 3/√x, et 3/√x tend vers 0 : la limite est 3. La valeur 6 est celle du produit en x = 1. »

**6. `03-revision` Q4 — rejoue l'exemple h(x) = (x + 1)/(x − 3) en 3.** Même dénominateur, même point, numérateur positif : la réponse −∞ est l'étape 3 de l'exemple.
- énoncé : « Que vaut lim x→2⁺ (x + 3)/(2 − x) ? » (d2, clé `a`)
- a « −∞ » ; b « 0 » ; c « 5 » (`math.lim.termes-negligeables-gardes`) ; d « +∞ » (`math.lim.signe-du-denominateur-voisin`)
- explication : « Le numérateur tend vers 5. À droite de 2, x > 2 donc 2 − x est négatif et tend vers 0 : la limite est −∞. Le piège est de croire que « à droite » veut dire dénominateur positif. »

**7. `cours.md` piège « Conclure avec un seul côté » — sans étiquette, et codé par aucun distracteur.** De plus, aucune question ne porte sur deux côtés différents, alors que c'est l'usage principal du théorème.
- `content/misconceptions.json` : ajouter `math.lim.un-seul-cote-regarde`, `subject` `math`, `fr` « Tu ne calcules qu'un seul côté : f a une limite en x₀ si la limite à gauche et la limite à droite sont égales », `en` « You compute only one side: f has a limit at x₀ when the left and right limits are equal », `ar` « تحسب النهاية من جهة واحدة: للدالة نهاية عند x₀ إذا تساوت النهايتان على اليمين وعلى اليسار ». (`math.cont.un-seul-cote-verifie` existe, mais son texte parle de continuité, notion du chapitre suivant.)
- `chapter.json` : l'ajouter à `coursePitfalls`.
- `03-revision` Q5, à réécrire (elle ne demande aujourd'hui qu'un côté) ; d2, clé `d` :
  - énoncé : « f(x) = (x² − 49)/|x − 7|. Quelle affirmation est juste ? »
  - a « La limite de f en 7 vaut −14 » (`math.lim.un-seul-cote-regarde`) ; b « La limite de f en 7 vaut 0 » (`math.lim.forme-indeterminee-concluse`) ; c « La limite de f en 7 vaut 14 » (`math.num.valeur-absolue-signe-du-contenu-non-teste`) ; d « f n'a pas de limite en 7 »
  - explication : « Pour x > 7, |x − 7| = x − 7 et f(x) = x + 7, qui tend vers 14. Pour x < 7, |x − 7| = −(x − 7) et f(x) = −(x + 7), qui tend vers −14. Les deux côtés diffèrent : f n'a pas de limite en 7. »

**8. `03-revision` Q3 ↔ `02-boss` Q2 — même tâche, autres nombres.** Deux quotients de trinômes en 0/0, factorisés puis simplifiés. Garder le boss, remplacer la révision (numérique, d2) :
- énoncé : « Calculer lim x→0 (x² + 5 sin x)/x. » ; clé **5**
- explication : « Forme 0/0. Pour x ≠ 0, on sépare le quotient : x + 5 × sin x/x. Le premier terme tend vers 0 et sin x/x tend vers 1 : la limite est 0 + 5 × 1 = 5. »

**9. `quiz` Q5 — rejoue le `::: verifie` de « Limite à droite, limite à gauche ».** Deux morceaux dont les deux côtés coïncident : même tâche que g(x) = x² + 1 / 3x − 1 en 1. Remplacer par (d2, clé `a`) :
- énoncé : « f est définie sur ℝ, avec lim x→2⁻ f(x) = 3, lim x→2⁺ f(x) = 3 et f(2) = 8. Que vaut lim x→2 f(x) ? »
- a « 3 » ; b « 11/2 » ; c « 8 » (`math.lim.valeur-et-limite-confondues`) ; d « Elle n'existe pas » (`math.lim.valeur-et-limite-confondues`)
- explication : « Les limites à gauche et à droite sont égales à 3, donc la limite en 2 vaut 3. La valeur f(2) = 8 n'intervient pas : la limite regarde les x voisins de 2. »

**10. `02-boss` Q5 ↔ `03-continuite/02-boss` Q1 — même tâche d'un chapitre à l'autre.** Écrire l'égalité des deux côtés, résoudre pour un paramètre. C'est une notion du chapitre 03, qui lui consacre une section. Remplacer ici (numérique, d3) :
- énoncé : « En quel réel la fonction f(x) = (x² − x − 6)/(x² − 9) a-t-elle des limites infinies à droite et à gauche ? » ; clé **−3**
- explication : « Le dénominateur s'annule en 3 et en −3. En 3, forme 0/0 : f(x) = (x + 2)/(x + 3) après simplification, qui tend vers 5/6. En −3, le numérateur tend vers 6, non nul, et le dénominateur vers 0 : les limites sont infinies. Le piège courant est de répondre 3 sans lever la forme 0/0. »

## MINOR

1. `cours.md`, « Limite infinie en un réel », après l'exemple : ajouter « Conséquence : si un quotient a une limite finie alors que son dénominateur tend vers 0, son numérateur tend aussi vers 0. »
2. `cours.md`, même section, `::: retenir` trop absolu : le quotient peut n'avoir aucune limite en x₀. → « Un quotient « ℓ sur 0 » avec ℓ ≠ 0 tend vers +∞ ou −∞ de chaque côté où le dénominateur garde son signe ; si les deux côtés diffèrent, il n'y a pas de limite en x₀. »
3. `cours.md`, exemple de la résistance : « ne dépasse **donc** jamais » ne découle pas de la limite. → « Comme R(x) − 6 = −36/(x + 6) est négatif, la résistance équivalente reste toujours inférieure à celle de la branche fixe. »
4. `cours.md`, « Lever une forme 0/0 » : l'origine de (1 − cos x)/x² → 1/2 est incomplète. → « La première vient de (1 − cos x)/x² = (sin x/x)² × 1/(1 + cos x), qui tend vers 1 × 1/2, car cos x est proche de 1 près de 0 ; la seconde en multipliant la première par x. »
5. `02-boss` Q4 : le distracteur « +∞ » vient du signe du numérateur, pas de celui du dénominateur → `math.int.produit-signes-negatifs`. Ajouter à l'explication : « Répondre +∞, c'est oublier que le numérateur est négatif. »
6. `01-pratique` Q1 : « −∞ », « 0 » et « 2 » sont peu crédibles pour une somme de termes positifs croissants. → « Que vaut lim x→+∞ (√x + 10/x) ? », a « 0 » (`math.lim.termes-negligeables-gardes`), b « 10 », c « 11 » (`math.lim.valeur-et-limite-confondues`), d « +∞ » (clé). Explication : « √x tend vers +∞ et 10/x tend vers 0 : la somme tend vers +∞. La limite 0 est celle de 10/x seul, et 11 est la valeur en x = 1. »
7. `cours.md` : dans les deux sections « Lever… », `::: methode` précède l'exemple ; le patron de notion veut l'exemple d'abord. Intervertir les blocs.
8. Notation : « lim x→2 f(x) » ici, « lim(x→2) f(x) » au chapitre 03. Choisir une seule écriture pour la matière.

## Paires proches signalées par `content:tranche` (9)

Les neuf sont des ressemblances de formulation (« Que vaut lim… »), pas des doublons :
- `quiz` Q1 ↔ `03` Q2, `03` Q4, `04` Q1 ; `01` Q1 ↔ `04` Q1, `02` Q1 ; `02` Q1 ↔ `03` Q1 ; `03` Q2 ↔ `04` Q1 : fonctions et méthodes différentes. À garder ; `03` Q2, `03` Q4 et `04` Q1 changent pour les raisons ci-dessus.
- `02` Q5 ↔ `03-continuite/02-boss` Q4 et `03-continuite/04-defi` Q3 : la question est remplacée (MAJOR 10).

## Comparaison deux à deux des 30 questions

Faite sur la tâche, pas sur les mots ; étendue aux exemples du cours et au chapitre 03. À changer : MAJOR 2, 4, 5, 6, 8, 9, 10, remplacements prêts. Paires voisines gardées :
- `01` Q6 ↔ `04` Q4 : le défi demande d'abord d'annuler le terme en x² par le paramètre.
- `02` Q3 ↔ `04` Q5 : racine au numérateur, puis au dénominateur avec une factorisation en plus.
- `02` Q4 ↔ `03` Q4 ↔ `04` Q3 ↔ `04` Q6 : carré à reconnaître et deux côtés ; un seul côté ; 0/0 avant ℓ/0 ; erreur à trouver.
- `02` Q4 ↔ `::: verifie` −2/(x − 1)² : même règle, mais le carré est caché et le numérateur varie.
- `quiz` Q2 ↔ `03` Q1 : monôme, puis polynôme à factoriser.
- `04` Q2 (réécrite) ↔ `03-continuite/04-defi` Q3 : une inconnue et la limite à trouver, contre un couple à partir d'une valeur donnée.

Les réécritures proposées ont été recalculées avec sympy. Aucune n'a une clé strictement la plus longue.

## Revérification (2026-12-25)

**Verdict : ne part pas encore** — 0 BLOCKER, 1 MAJOR neuf, d'un seul mot ; « peut partir » dès qu'il est corrigé.

- Questions réécrites ou reformulées : 14 re-résolues à l'aveugle puis avec sympy, 0 clé fausse, explications et étiquettes justes.
- Les 10 MAJOR et les MINOR 1 à 7 sont corrigés dans les fichiers. MINOR 8 (notation) est traité côté chapitre 03, hors de cette revérification.
- Cours : blocs ajoutés ou déplacés recalculés, justes. L'exemple √(x + 3) − √(x + 1) ne donne pas la réponse de `04-defi` Q1.
- Gates : `content:qa:strict` 0 erreur ; clé strictement la plus longue 3/23 = 13 % ; 0 paire proche ; Prettier conforme.

**MAJOR — `quiz` Q1, défaut introduit par la reformulation.** « Vers quel **réel** tend f(x)… » exclut l'option « +∞ », qui n'est pas un réel : elle s'élimine sans calcul.
- énoncé : « Vers quoi tend f(x) = 7 − 4/x² lorsque x devient très grand ? » ; options, clé et explication inchangées.

## Clôture

Dernière correction demandée appliquée à l'identique (énoncé du quiz Q1 remplacé), contrôles relancés le 2026-12-25 : 0 erreur. **Peut partir.**
