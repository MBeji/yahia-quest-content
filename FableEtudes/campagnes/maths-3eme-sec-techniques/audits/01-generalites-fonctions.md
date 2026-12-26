# Audit — 01-generalites-fonctions (fiche § 2.1)

**Verdict : ne part pas** (0 BLOCKER, 8 MAJOR, 11 MINOR).

- 30 questions re-résolues sans les clés, calculs refaits en Python : **0 clé fausse**, aucune question à deux réponses justes, 30 explications conformes à leur clé.
- Clé strictement la plus longue : 3/30 (10 %). Clés a 10, b 10, c 5, d 5.
- Cours : tous les exemples, pièges et `::: verifie` refaits, exacts. 9 figures du cours et 4 figures de questions rendues en PNG : toutes justes.
- `content:qa:strict` : aucune erreur sur ce chapitre (les 20 erreurs relevées pendant l'audit visent `03-continuite`). `content:tranche` : 5 paires proches, jugées plus bas.
- Hors-programme ou anticipation du Bac : rien.

## MAJOR

**M1 — `chapter.json` : pas de `coursePitfalls`.** Les pièges du cours ne sont reliés à aucune étiquette (chapitres 02 et 03 : présent). Ajouter, chaque étiquette étant déjà portée par un distracteur du chapitre :
```json
"coursePitfalls": [
  "math.fn.domaine-condition-oubliee",
  "math.fn.extremum-local-absolu-confondus",
  "math.fn.periode-mal-calculee"
]
```

**M2 — `cours.md`, « Taux d'accroissement et sens de variation » : la définition de croissante / décroissante / strictement manque.** C'est un encadré du manuel (p.10). Le cours de 2ème ne donne que le sens large ; or `01-pratique` q2 et `03-revision` q2 testent « strictement ». Insérer entre l'ancrage et la définition du taux (section : 52 → 58 lignes, sous le seuil de 60) :
```markdown
::: definition Rappel : sens de variation
f est **croissante** sur I si, pour tous a et b de I, a < b entraîne f(a) ≤ f(b) ; elle est **décroissante** si a < b entraîne f(a) ≥ f(b).
Avec f(a) < f(b), ou f(a) > f(b), on dit **strictement** croissante, ou **strictement** décroissante.
:::
```

**M3 — `03-revision` q2 : deux distracteurs équivalents.** f étant paire, « f(−5) < f(−2) » et « f(2) > f(−5) » disent la même chose : l'élève les élimine ensemble. Remplacer l'option c par `f(−5) = −f(5)` (parité confondue avec imparité ; certaine seulement si f(5) = 0). Même longueur que la clé. Ajouter à l'explication : « L'égalité f(−5) = −f(5) serait celle d'une fonction impaire. »

**M4 — `quiz` q4 ↔ `02-boss` q3 : doublon de fait, non signalé par l'outil.** Même clé mot pour mot (« f a un maximum local en 1 »), et « maximum absolu en 1 » dans les deux. Garder le quiz et la figure du boss ; réécrire le boss q3 (d2) :
- Énoncé : « Voici la courbe d'une fonction f définie sur [−3, 5]. Combien f a-t-elle d'extremums locaux ? »
- Options : a `1` · b `2` · c `3` · d `5` ; clé **c**. Étiquette `math.fn.extremum-local-absolu-confondus` sur b et d.
- Explication : « Minimum local en −1, maximum local en 1, minimum local en 3 : 3 extremums locaux. Répondre 5 compte aussi les extrémités −3 et 5, qu'aucun intervalle ouvert du domaine ne contient. Répondre 2 compte les deux extremums absolus, atteints en −3 et en 3. »

**M5 — `quiz` q6 ↔ `03-revision` q6 : même tâche, autres nombres.** E(−2,3) = −3 puis E(−2,4) = −3 ; le `::: verifie` du cours fait déjà E(√20) et E(−√20). De plus, la révision est notée d3 pour deux lectures directes. Réécrire `03-revision` q6 en gardant options et clé a :
- Énoncé : « Soit x un réel qui n'est pas entier. Que vaut E(x) + E(−x) ? »
- Explication : « Si n < x < n + 1, alors −n − 1 < −x < −n, donc E(x) = n et E(−x) = −n − 1. La somme vaut −1. Elle vaudrait 0 seulement si x était entier. »

**M6 — `quiz` q5 ↔ `02-boss` q5 : même tâche, autres nombres** (période de cos(4x + 3), puis de sin(2 − πx/3)), après deux exemples et un `::: verifie` identiques. Réécrire le boss q5 en sens inverse (d2) :
- Énoncé : « Pour quel réel a > 0 la formule du cours donne-t-elle la période 6 à la fonction x ↦ sin(ax + 2) ? »
- Options : a `π/3` · b `3/π` · c `12π` · d `3` ; clé **a**. Étiquette `math.fn.periode-mal-calculee` sur b, c et d.
- Explication : « 2π/a = 6 donne a = 2π/6 = π/3. 12π vient de 2π × 6 et 3/π du quotient inversé. Le terme 2 n'intervient pas. »

**M7 — `02-boss` q1 ↔ `04-defi` q1 (0,57) : même tâche.** « Ensemble de définition de √(…)/(…) » apparaît aussi dans l'exemple et le `::: verifie` du cours, et en 2ème (`12-generalites-fonctions`, révision q1 : √(x + 1)/(x − 3), même dénominateur que le boss). Réécrire les deux.

*Boss q1* (d2, copie à corriger) :
- Énoncé : « Pour f(x) = √(x² − 4)/(x − 3), une copie donne D_f = [2, 3[ ∪ ]3, +∞[. Quelle est son erreur ? »
- Options : a `Elle oublie l'intervalle [−2, 2]` · b `Elle oublie l'intervalle ]−∞, −2]` · c `Elle garde 2, alors qu'il faut l'exclure` · d `Elle exclut 3, alors qu'il faut le garder` ; clé **b** (33 caractères ; les autres 32, 40, 41). Étiquettes : c `math.num.intervalle-borne-mal-incluse`, d `math.fn.domaine-condition-oubliee`.
- Explication : « x² − 4 ≥ 0 équivaut à x ≤ −2 ou x ≥ 2 : la copie a perdu les réels de ]−∞, −2]. Le nombre 2 convient, car √0 existe ; 3 annule le dénominateur, il faut l'exclure. D_f = ]−∞, −2] ∪ [2, 3[ ∪ ]3, +∞[. »

*Défi q1* (d2, fonction par morceaux, inclus ✅ dans la fiche et testé nulle part) :
- Énoncé : « Soit f(x) = 1/(x − 2) si x < 1, et f(x) = √(5 − x)/(x − 3) si x ≥ 1. Quel est l'ensemble de définition de f ? »
- Options : a `]−∞, 2[ ∪ ]2, 3[ ∪ ]3, 5]` · b `]−∞, 1[ ∪ ]1, 3[ ∪ ]3, 5]` · c `]−∞, 3[ ∪ ]3, 5]` · d `[1, 3[ ∪ ]3, 5]` ; clé **c**, ni la plus longue ni la plus courte.
- Explication : « Pour x < 1, le dénominateur x − 2 ne s'annule pas : 2 n'est pas dans ce morceau, tout ]−∞, 1[ convient. Pour x ≥ 1, il faut x ≤ 5 et x ≠ 3. En 1, la seconde formule s'applique et existe. D_f = ]−∞, 3[ ∪ ]3, 5]. »
- À ajouter au cours, après « Cas limite : un polynôme… » : « Pour une fonction définie par morceaux, on cherche les conditions morceau par morceau : une valeur interdite ne compte que si elle appartient au morceau. »

**M8 — `01-pratique` q6 ↔ `04-defi` q6 (0,45) : même tâche.** E(x) = 3, puis E(x/2) = −3, avec le même jeu de crochets. Réécrire le défi q6 (d3), qui testera enfin x − E(x) :
- Énoncé : « Combien l'équation x − E(x) = 1/4 a-t-elle de solutions dans [−2, 3[ ? »
- Options : a `1` · b `3` · c `5` · d `6` ; clé **c**.
- Explication : « x ↦ x − E(x) est de période 1 et vaut x sur [0, 1[ : une seule solution, 1/4, sur cet intervalle. [−2, 3[ contient 5 intervalles de longueur 1, donc 5 solutions : −7/4, −3/4, 1/4, 5/4 et 9/4. Répondre 3 oublie les solutions négatives. »

## Paires signalées par `content:tranche`

| paire | verdict |
| --- | --- |
| boss q1 ↔ défi q1 (0,57) | à changer : M7 |
| pratique q1 ↔ boss q1 (0,50) | disparaît avec M7 ; pratique q1 reste (racine seule, bornes incluses) |
| boss q6 ↔ défi q2 (0,50) | à garder : seul « minimum absolu » est commun ; découpage de valeurs absolues d'un côté, identité puis imparité de l'autre |
| quiz q3 ↔ révision q3 (0,46) | à garder : la révision ajoute l'imparité, sans laquelle f(−1) est inconnu |
| pratique q6 ↔ défi q6 (0,45) | à changer : M8 |

Non signalées par l'outil : M4, M5, M6. Boss q4 (u(99)) reste : il faut choisir le représentant dans [−2, 3[, ce que quiz q3 ne demande pas.
Les énoncés proposés n'ont pas pu passer `content:tranche` (aucun fichier modifié) : le relancer après application.

## MINOR

1. `cours.md`, extremums : « Une **valeur absolue** atteinte en une extrémité reste un extremum absolu » se lit comme |x|. → « La plus grande ou la plus petite valeur, même atteinte en une extrémité du domaine, est un extremum absolu. »
2. `cours.md`, domaine, étape 5 : « On réunit les conditions » alors qu'on les cumule. → « On garde les x qui vérifient les deux conditions : D_f = … »
3. `cours.md`, partie entière, piège : enlever la virgule de 3,4 donne 34. → « Supprimer les chiffres après la virgule » ne marche que pour les positifs et les entiers.
4. `cours.md`, extremums : le `::: verifie` s'intitule « un tableau » sans tableau. → « À toi : les extremums de g ».
5. `cours.md` : pas de clôture `> 🏆`. → `> 🏆 Tu sais décrire une fonction avant de la calculer : domaine, variations, symétries, extremums, période. Prochaine étape : ce qu'elle devient près d'une valeur, avec les limites.`
6. Figure de g (partie affine) : l'étiquette « 1 » de l'axe des ordonnées est barrée par le pointillé. La placer à droite de l'axe (`x="191"`, `text-anchor="start"`). Même défaut : « 4 » et le « 3 » des abscisses dans la figure de boss q3, « 3 » dans celle de révision q4.
7. Figure de P(i) : graduation « 6 » en ordonnée inutilisée, et « i (A) » touche le bord droit. Retirer la première, passer le second à `x="322"`. Même bord pour « t (s) » (signal u et pratique q3).
8. `02-boss` q6, étiquettes fausses. b « 0, en −1 et 2 seuls » n'est pas l'erreur de distribution : |2x − 1| donne 0 en 1/2. Retirer l'étiquette de b, ainsi que celle de a (aucun calcul sans barres ne donne 1 sur tout l'intervalle) et celle de c (il n'y a pas d'inéquation).
9. `quiz` q6 a (0,7) : étiquette plus juste, `math.num.partie-entiere-et-decimale-confondues`. `04-defi` q3 d (40, la fréquence) : `math.alg.reponse-a-l-autre-inconnue`.
10. `resume.md`, extremum : trop vague pour réviser. → « **Extremum** en x₀ : f(x) ≤ f(x₀) (maximum) ou f(x) ≥ f(x₀) (minimum) ; absolu si c'est vrai sur tout D, local si c'est vrai sur un intervalle ouvert de D contenant x₀. »
11. `quiz` q3 et q5 rejouent un `::: verifie` ou un exemple avec d'autres nombres (v(26) ; cos(−3x + 1)). Toléré pour un contrôle de compréhension ; à varier si le quiz est retouché.

## Cours, axe par axe

- Clarté : bonne ; 8 notions, une par section, 43 à 56 lignes hors SVG.
- Compréhension : ancrage avec question, exemple, piège, `::: verifie` et `::: retenir` présents dans les 8 sections ; tout est refait et juste.
- Exhaustivité : manque la définition du sens de variation (M2) ; le domaine d'une fonction par morceaux est absent (M7).
- Expérience : épigraphe présente, clôture absente ; le résumé suit l'ordre du cours.
- Illustration : une figure au moins par notion, toutes exactes ; quelques étiquettes barrées.

## Revérification (commit 4443234bc)

**Verdict : ne part pas** — 1 MAJOR nouveau, dans le quiz q5 réécrit ; une phrase à changer. Tout le reste est réglé.

- Questions réécrites ou permutées re-résolues sans les clés (quiz q1, q3, q4, q5 ; boss q1, q2, q3, q5 ; révision q2, q6 ; défi q1, q6) : 12, **0 clé fausse**, explications conformes.
- M1 à M8 : appliqués et justes. MINOR 1 à 11 : appliqués.
- Les 5 figures retouchées, rendues en PNG : justes, plus d'étiquette barrée ni au bord.
- `content:qa:strict` : 0 erreur. `content:tranche` : clé la plus longue 2/30 (7 %) ; une seule paire, boss q6 ↔ défi q2, déjà jugée à garder.

**MAJOR (nouveau) — `quiz` q5 : la prémisse est fausse.** L'énoncé dit que la copie se trompe en annonçant que x ↦ cos(4x + 3) « a pour période 8π ». Or cos(4(x + 8π) + 3) = cos(4x + 3 + 32π) = cos(4x + 3) : 8π = 16 × π/2 est bien une période, au sens de la définition du cours et de la règle f(x + kT) = f(x). L'erreur est dans l'application de la formule. Remplacer le seul énoncé ; options, clé a et explication restent valables :
> Une copie applique la formule du cours à x ↦ cos(4x + 3) et trouve 8π. Quelle est son erreur ?

Une fois cette phrase remplacée à l'identique, le chapitre **peut partir** sans nouvelle revérification.

## Clôture

Dernière correction demandée appliquée à l'identique (énoncé du quiz q5 remplacé), contrôles relancés le 2026-12-25 : 0 erreur. **Peut partir.**
