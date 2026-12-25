# Audit, chapitre 01 : Généralités sur les fonctions (`content/math-3eme-sec-math/01-generalites-fonctions`)

Auditeur en contexte vierge. Fiche : `parts/01.md` (la fiche commune n'est pas encore assemblée).
Scripts, réponses à l'aveugle et rendus : `/tmp/claude-0/s/076569942386/scratchpad/audit-01/`.

**Bilan : 0 BLOCKER, 8 MAJOR, 9 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales ;
l'architecture du cours et les figures peuvent servir de modèle).

## Contrôles faits

- **Re-résolution à l'aveugle** : 30 questions sur 30 (énoncés extraits sans clé ni explication), 30 réponses identiques aux clés.
  Les clés numériques qui s'y prêtent ont été recalculées par script (`calc.py`). Tous les distracteurs de QCM sont faux.
- **Clé la plus longue** : 2 QCM sur 16 (12,5 %, plafond 20 %), à un caractère près. Aucune explication ne cite une option par son rang.
- **Mélange** : le moteur mélange les options et les étapes à ranger ; l'ordre d'écriture `a b c d e` de boss Q6 ne donne donc pas la clé.
- **Cours** : exemples, `::: verifie` et résumé recalculés ; 8 notions ; encadrés du manuel tous présents. Constats M8, m1, m2.
- **Figures** : les 12 SVG rendues avec Chrome et regardées ; coordonnées, courbes et légendes justes, aucune ne donne la clé.
- **Fidélité** : rien de ⛔ (ni limite, ni dérivée, ni composée g∘f, ni borne supérieure) ; notation E(x), intervalles à virgule.
- **Gates** : `content:check` et `content:figures:check` verts, `content:qa:strict` sans ligne sur ce chapitre.
- **Doublons** : 30 énoncés comparés par script au chapitre 02, à `math-2eme-sec-sciences-info` et à `math-bac-math` (3 269 questions),
  puis lecture directe du chapitre 02 et des chapitres 12 et 13 de 2ᵉ. Bac : aucun doublon repéré par le script.

## MAJOR

**M1. `quiz.json` Q5 : question de 2ᵉ re-chiffrée.** √(x + 5)/(x − 1) reprend
`math-2eme-sec-sciences-info/12-generalites-fonctions/exercices/03-revision.json` Q1, √(x + 1)/(x − 3) : même tâche, mêmes pièges.
Remplacer par :
- énoncé : « La fonction h est définie par h(x) = √(x² − 9). Quel est son ensemble de définition ? »
- a `[−3, 3]` ; b `[3, +∞[` ; c `]−∞, −3[ ∪ ]3, +∞[` ; d `]−∞, −3] ∪ [3, +∞[` ; clé **d** (même longueur que c)
- explication : « Il faut x² − 9 ≥ 0. Ce trinôme s'annule en −3 et 3, et il est positif à l'extérieur des racines. Les réels −3 et 3
  conviennent, car la racine de 0 existe. »
- retirer l'étiquette de l'ancienne option a : aucun des nouveaux distracteurs ne lui correspond exactement.

**M2. `exercices/02-boss.json` Q1 : rejoue le `::: verifie` des bornes.** Le cours encadre 3/(|x| + 1) ; le boss demande le maximum de
6/(|x| + 2) − 1 : même raisonnement, mêmes étapes. Remplacer par :
- énoncé : « La fonction g est définie sur ℝ par g(x) = (x² − 3)/(x² + 1). Quel est le minimum de g sur ℝ ? » ; `value` : **−3** ; difficulté 3
- explication : « g(x) = 1 − 4/(x² + 1), car x² − 3 = (x² + 1) − 4. Or x² + 1 ≥ 1, donc 4/(x² + 1) ≤ 4 et g(x) ≥ −3. Comme g(0) = −3,
  cette valeur est atteinte : le minimum est −3. »

**M3. `exercices/02-boss.json` Q2 : rejoue le `::: verifie` sur la racine.** √(9 − 3x) après √(6 − 2x) : même ensemble ]−∞, 3], même
réponse « décroissante ». De plus, l'explication écrit « 9 − 3x y est positive », qui se lit comme un produit 3xy. Remplacer par :
- énoncé : « Soit k la fonction définie par k(x) = √(x² − 6x + 5). Quelle affirmation est vraie ? » ; difficulté 3
- a `k est décroissante sur ]−∞, 1]` ; b `k est décroissante sur ]−∞, 3]` ; c `k est croissante sur ]−∞, 1]` ; d `k est croissante sur [3, +∞[` ;
  clé **a** (même longueur que b)
- explication : « x² − 6x + 5 = (x − 3)² − 4 est positif ou nul sur ]−∞, 1] et sur [5, +∞[. Sur ]−∞, 1], ce trinôme est décroissant et
  positif, donc k est décroissante. Entre 1 et 5, k n'existe pas : on ne peut pas parler de ses variations sur ]−∞, 3] ni sur [3, +∞[. »

**M4. `exercices/02-boss.json` Q3 : rappel de cours coté difficulté 3.** Le cours écrit la réponse mot pour mot (« le produit d'une paire
par une impaire est impair »). Remplacer par une question `numeric`, difficulté 3 :
- énoncé : « f est une fonction paire et g une fonction impaire, toutes deux définies sur ℝ, avec f(2) = 5 et g(2) = −3. On pose
  h(x) = f(x)·g(x) + f(x). Que vaut h(−2) ? » ; `value` : **20**
- explication : « f(−2) = f(2) = 5 et g(−2) = −g(2) = 3. Donc h(−2) = 5 × 3 + 5 = 20. Comme h(2) = −15 + 5 = −10, h n'est ni paire ni
  impaire : on calcule terme par terme. »

**M5. `exercices/03-revision.json` Q3 : rejoue le `::: verifie` des opérations.** s(x) = 2 − x + 1/x après s(x) = 1/x − 3x : même nom,
même intervalle, même réponse. Remplacer par :
- énoncé : « On écrit chaque fonction comme la somme de ses deux termes, sur ]0, +∞[. Pour laquelle la règle sur la somme de deux fonctions
  de même sens permet-elle de conclure ? »
- a `x ↦ x² + 1/x` ; b `x ↦ √x − 4/x` ; c `x ↦ 3x + 2/x` ; d `x ↦ √x − x²` ; clé **b** (à égalité de longueur avec a et c)
- explication : « x ↦ √x est croissante, et x ↦ −4/x aussi, car x ↦ 4/x est décroissante : la somme est croissante. Dans les trois autres,
  un terme croît et l'autre décroît : la règle ne dit rien. »

**M6. `exercices/01-pratique.json` Q2 : distracteur absurde.** « f est à la fois paire et impaire » s'élimine sans réfléchir (seule une
fonction nulle convient) ; il ne reste que trois options. Remplacer la question par :
- énoncé : « Sur lequel de ces ensembles la fonction x ↦ x² + 1 est-elle paire ? »
- a `[−4, 4[` (étiquette `math.ana.parite-ensemble-non-symetrique`) ; b `[0, 4]` (même étiquette) ; c `]−4, 4[` ; d `[−4, +∞[` (même
  étiquette) ; clé **c**
- explication : « (−x)² + 1 = x² + 1, mais il faut aussi un ensemble symétrique. Seul ]−4, 4[ contient −x dès qu'il contient x.
  [−4, 4[ contient −4 mais pas 4. »

**M7. `exercices/01-pratique.json` Q3, option b : étiquette d'erreur fausse.** (3, −5) est le point A inchangé : l'élève a **oublié** de
symétriser. L'étiquette `courbe-valeur-absolue-symetrie-totale` lui dit « Tu symétrises toute la courbe », alors que symétriser toute la
courbe donne (3, 5), la bonne réponse. Correction : retirer `misconceptionTag` de l'option b.

**M8. `cours.md`, « Maximum, minimum et bornes », exemple, étape 5 : déduction fausse.** « f(x) n'est jamais égal à −1 : −1 est un minorant, et
f n'a pas de minimum ». Un minorant non atteint ne prouve pas l'absence de minimum : −2 minore x ↦ x² sans être atteint, et le minimum 0
existe. C'est la confusion que la section combat. Remplacer l'étape 5 par :
« 5. −1 est un minorant jamais atteint. Et f n'a pas de minimum : plus x s'éloigne de 2, plus f(x) diminue, donc aucune valeur n'est la plus
petite. »

## MINOR

- **m1. `cours.md`, définition de la restriction** : le manuel écrit « g(x) = f(x), pour tout x de D » ; ajouter « pour tout x de D ».
- **m2. `cours.md`, définition des bornes** : le mot « majorant » est utilisé ensuite sans avoir été défini, et f(x₀) n'est pas nommé.
  Ajouter « M est alors un **majorant** de f, m un **minorant** », et « f(x₀) est la valeur de ce maximum » (le manuel : « f(x₀) est un maximum
  de f sur D »).
- **m3. `exercices/02-boss.json` Q5** : clé la plus longue d'un caractère. Écrire a « f admet −1 pour minimum, atteint en 0 » et
  c « f admet 1 pour minimum, atteint en −3 » ; la clé b ne change pas.
- **m4. `exercices/03-revision.json` Q6** : clé la plus longue d'un caractère. Remplacer d `f(x) = 2x + 3` par `f(x) = −x/2 + 2` (ordonnée lue
  au mauvais bout du segment).
- **m5. `cours.md`, figure de la partie entière** : l'étiquette « −1 » de l'axe des y et son halo blanc coupent le palier de −1 à 0. Placer
  cette étiquette à droite de l'axe. Même défaut, léger, sur la figure de la fonction paire (« −2 ») et sur celles de pratique Q1 (« −3 ») et
  de révision Q6 (« −2 ») : l'étiquette mange un bout de courbe.
- **m6. `exercices/04-defi.json` Q3** : l'énoncé ne dit pas où sont N et P. Ajouter « et les sommets N et P sur le demi-cercle ».
- **m7. `exercices/03-revision.json` Q4** : proche de `13-fonctions-de-reference/quiz.json` Q3 de 2ᵉ (sommet de x² − 8x + 3) et de l'exemple du
  cours. Acceptable, car la question passe par la translation ; à varier si l'auteur retouche le fichier.
- **m8. Couverture** : la résolution graphique de f(x) = g(x) et de f(x) > g(x), enseignée et très présente dans le manuel (situation p.15,
  ex. 10, 16, 19 à 22), n'est testée nulle part. La placer si une question est réécrite, avec une autre tâche que celle de
  `12-generalites-fonctions/exercices/03-revision.json` Q2 de 2ᵉ.
- **m9. Chapitre 02, à transmettre à son auteur** : `02-continuite/exercices/01-pratique.json` Q4 (√(x − 5), √(5 − x), (x + 1)/(x − 5))
  re-chiffre trois des quatre paires de révision Q5 de ce chapitre (√(x − 2), √(2 − x), 1/(x − 2)). À corriger dans le chapitre 02.

## Remarque

Défi Q3, Q4 et Q6 adaptent les exercices 13, 5 et 15 du manuel avec d'autres données et un autre habillage : reprise permise, pas de constat.

## Leçons pour les auteurs

- **Une mission ne rejoue pas le `::: verifie`.** Trois questions sur 30 le faisaient en changeant seulement les nombres (M2, M3, M5).
  Relis chaque question à côté des `::: verifie` et des exemples : si la suite des étapes est la même, change la tâche.
- **Ouvre les chapitres voisins avant d'écrire**, surtout ceux de 2ᵉ sur la même notion : « ensemble de définition de √(…)/(…) » y était
  déjà (M1). Vérifie aussi les chapitres déjà écrits de ce sujet (m9).
- **Difficulté 3 = au moins deux étapes.** Une règle écrite mot pour mot dans le cours ne fait pas une question de boss (M4). Fais-la
  appliquer dans un calcul où il faut la choisir.
- **Teste chaque étiquette d'erreur** : applique l'erreur décrite et vérifie qu'elle mène bien à ce distracteur. Ici elle menait à la clé
  (M7). Dans le doute, pas d'étiquette.
- **Quatre options plausibles.** « À la fois paire et impaire » ne trompe personne (M6). Chaque distracteur vient d'une erreur réelle.
- **« Jamais atteint » ne veut pas dire « pas de minimum ».** Dans le cours, chaque « donc » doit être une déduction vraie, même dans un exemple
  court (M8). Reprends aussi les hypothèses du manuel en entier (« pour tout x de D »).
- **Regarde chaque figure rendue** : une étiquette d'axe avec halo blanc efface la courbe qu'elle touche (m5). Déplace-la de l'autre côté.
- **À reprendre tel quel** : 8 notions au même patron, situation d'accroche courte, options de longueurs voisines, 14 questions sur 30 hors QCM,
  explications qui nomment l'erreur.

## Contre-vérification

Portée : points corrigés et questions réécrites seulement. **Verdict : CONFORME, chapitre 01 livrable** ; m9 reste ouvert, dans le chapitre 02.

| Point | Verdict |
| ----- | ------- |
| M1, quiz Q5 | Corrigé : clé d juste, à égalité de longueur avec c |
| M2, boss Q1 | Corrigé : −3 |
| M3, boss Q2 | Corrigé : clé a juste, à égalité de longueur avec b |
| M4, boss Q3 | Corrigé : 20 |
| M5, révision Q3 | Corrigé : clé b, seule somme de deux fonctions de même sens |
| M6, pratique Q2 | Corrigé : clé c, étiquettes justes sur a, b et d |
| M7, pratique Q3 | Corrigé : étiquette fausse retirée |
| M8, cours, exemple des bornes, étape 5 | Corrigé : la déduction est juste |
| m1, m2, définitions du cours | Corrigés |
| m3, boss Q5 ; m4, révision Q6 | Corrigés : aucune clé du chapitre n'est la plus longue |
| m5, étiquettes des figures | Corrigé par l'auteur, sauf un reste sur révision Q6 : le « 2 » de l'axe des y touchait la courbe. **Déplacé à droite de l'axe par l'auditeur**, rendu regardé |
| m6, défi Q3 | Corrigé : N et P sont dits sur le demi-cercle |
| m7, m8, révision Q4 (neuve, avec figure) | Corrigés : voir ci-dessous |
| m9, chapitre 02, pratique Q4 | **Ouvert** : la question est inchangée ; à corriger dans le chapitre 02 |

**Révision Q4** (nombre de solutions de |f(x)| = x/2 + 2 sur [−4, 4]) : résolue à l'aveugle, puis en fractions exactes. Solutions −14/5, −2, −2/5
et 2, soit **4**, comme la clé. En x = 2, la courbe de |f| touche la droite par un sommet : la figure le permet, car f(2) = −3 est gradué et
g(2) = 3 tombe sur un nœud du quadrillage. Figure juste et lisible, clé non révélée. La question couvre la résolution graphique (m8).

Gates relancés après la retouche : `content:check` et `content:figures:check` verts, `content:qa:strict` sans ligne sur ce chapitre.
