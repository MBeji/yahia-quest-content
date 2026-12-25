# Audit, chapitre 10 : Limites de suites réelles (`content/math-3eme-sec-math/10-limites-suites-reelles`)

Auditeur en contexte vierge. Fiche : `parts/10.md`.

**Bilan : 0 BLOCKER, 2 MAJOR, 11 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales, rédigées
ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 résolues avant lecture des clés, à la main : 30 identiques. Boss Q1 et Q3, révision Q6 et défi Q5
  refaits en plus en Python. Aucun distracteur n'est vrai.
- **Clé strictement la plus longue** : 0 QCM sur 14. Strictement la plus courte : 3 (boss Q2, défi Q2, défi Q4).
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 8 notions ; tous les encadrés du manuel sont présents.
- **Figures** : les 2 SVG rendues dans Chrome et regardées ; coordonnées recalculées, justes.
- **Étiquettes** : les six de `coursePitfalls` sont chacune portées par au moins un distracteur de QCM.
- **Gates** : `content:check` passe ; `content:qa:strict` et `content:figures:check` ne signalent rien sur ce chapitre.
- **Doublons** : les 30 questions comparées par script (mots communs, nombres neutralisés) à tout `math-3eme-sec-math`, `math-bac-math` et
  `math-2eme-sec-sciences-info` ; 09 et 02 du Bac relus en entier (énoncés). Le 11 n'a pas été relu à la main.

## Points à juger

- **09 et 10, question par question** : deux doublons, déjà tranchés par AUDIT-09. Boss Q1 : le 09 a changé la sienne (vérifié dans le
  fichier). Boss Q5 : au 10 de changer (M1). Pas d'autre doublon ; une suite commune dans deux appariements (m3). Paires proches mais
  de tâches différentes : quiz Q3 et 09 pratique Q6 (bornée mais divergente ; bornée) ; pratique Q6 et 09 révision Q6 (limite ; calcul de
  u₂) ; boss Q6 et 09 révision Q2 (preuve de la limite 0 ; rang du maximum). La méthode de la suite auxiliaire est enseignée deux fois ; le
  10 y ajoute la limite, c'est acceptable.
- **Boss Q5 et le Bac** : 02 du Bac demande trois fois un rang (défi Q2, annales Q4, suites croisées Q7), toujours avec une borne donnée,
  jamais en cherchant d'abord L. Ce n'est pas un doublon du Bac ; la question tombe à cause du 09.
- **03 pratique Q4 et 10 boss Q3** : pas un doublon. L'une est la limite en 2 d'un quotient à simplifier, l'autre une limite de puissances
  à factoriser. Seule la forme de l'énoncé se ressemble.
- **Gendarmes** : conforme. Le cours n'enseigne que |uₙ| ≤ vₙ → 0 et |uₙ − L| ≤ vₙ → 0, qui en découle par la conséquence du manuel
  (p.176). Le théorème n'est ni énoncé ni nommé, et boss Q6 n'utilise que la forme permise.

## MAJOR

**M1. `02-boss.json` Q5 : même question que 09 boss Q5** (AUDIT-09, M3). Remplacer par (`numeric`, d3) :
- énoncé : « On pose a₀ = 2, a₁ = 11 et, pour tout entier naturel n, aₙ₊₂ = (aₙ + aₙ₊₁)/2. En étudiant la suite xₙ = aₙ₊₁ − aₙ, trouve la
  limite de (aₙ). » ; réponse : 8 ;
- explication : « xₙ₊₁ = aₙ₊₂ − aₙ₊₁ = (aₙ − aₙ₊₁)/2 = −xₙ/2 : (xₙ) est géométrique de raison −1/2, avec x₀ = 9. En additionnant,
  aₙ − a₀ = x₀ + x₁ + … + xₙ₋₁ = 9 × (1 − (−1/2)ⁿ)/(3/2) = 6(1 − (−1/2)ⁿ), qui tend vers 6. La limite est 2 + 6 = 8. »

Adapté de l'ex. 15 du manuel (p.188), autres nombres. Aucune question de ce type en 2ᵉ, en 3ᵉ ni au Bac.

**M2. `02-boss.json` Q1 : même question que `04-limites-comportements-asymptotiques/exercices/03-revision.json` Q3.** Là : f(x) = 1 + 5/(x − 2),
plus petit B tel que |f(x) − 1| < 0,01. Ici : uₙ − 3 = 5/(n + 1), même seuil, même inéquation 5/(…) < 0,01. C'est aussi l'exemple « Trouver
un rang N » et son `::: verifie`. AUDIT-09 laissait cette question au 10, mais n'avait comparé que 09 et 10. La définition de « tend vers
+∞ » (A, N) n'est mise en œuvre dans aucun calcul du chapitre. Remplacer par (`numeric`, d3) :
- énoncé : « On pose uₙ = n(4 + 2(−1)ⁿ) pour tout entier naturel n. Quel est le plus petit rang N tel que uₙ > 500 pour tout n ≥ N ? » ;
  réponse : 250, sans tolérance ;
- explication : « Si n est pair, uₙ = 6n ; si n est impair, uₙ = 2n. Pour n impair, il faut 2n > 500, donc n ≥ 251, et u₂₄₉ = 498 ne
  convient pas. À partir de 250, tout convient : u₂₅₀ = 1500, u₂₅₁ = 502. Donc N = 250. Le piège est de s'arrêter à u₈₄ = 504, le premier
  terme qui dépasse 500 : u₈₅ = 170. »

## MINOR

**m1. `01-pratique.json` Q4 : la clé est la seule option nuancée** (« peut converger ou ne pas converger »). Garder l'énoncé, remplacer les
options : a « Elle converge vers un nombre de [−1, 1] » (étiquette `bornee-crue-convergente`) ; b « Elle converge ou bien tend vers +∞ » ;
c « Elle ne tend ni vers +∞ ni vers −∞ » (clé) ; d « Elle diverge si elle n'est pas constante ». Énoncé : finir par « Que peut-on
affirmer ? ». Explication : « Aucun terme ne dépasse 1 ni ne descend sous −1 : une limite infinie est impossible. Être bornée ne suffit pas pour
converger : (−1)ⁿ diverge. Et 1/(n + 1) converge sans être constante. »

**m2. `01-pratique.json` Q6 : rejoue l'exemple « Étudier une suite récurrente »** (même forme, mêmes étapes). Remplacer par (d2) : « On pose
vₙ = 2uₙ + 6. La suite (vₙ) est géométrique, de premier terme 4 et de raison 0,9. Quelle est la limite de (uₙ) ? » ; a « 0 » (étiquette
`limite-auxiliaire-pour-limite`, à garder) ; b « −3 » (clé) ; c « 3 » ; d « −6 ». Explication : « |0,9| < 1, donc vₙ tend vers 0. Or
uₙ = (vₙ − 6)/2, qui tend vers −6/2 = −3. »

**m3. `03-revision.json` Q5, l3 : n × (−1)ⁿ est déjà dans 09 révision Q5 (même format) et dans `quiz.json` Q3 c.** Remplacer l3 par
« uₙ = n sin(nπ/2) » ; r3 inchangée. Explication : remplacer la phrase sur n × (−1)ⁿ par « n sin(nπ/2) vaut 0 si n est pair, et n ou −n si n
est impair. »

**m4. `quiz.json` Q6 : rejoue le `::: verifie` « deux opérations »** (même limite 4, même geste), et la réponse 4 est écrite dans l'énoncé.
Remplacer par (`numeric`, d2) : « Pour tout n, uₙ ≠ 0. La suite (uₙ) converge vers 5 et la suite (uₙ vₙ) converge vers −20. Quelle est la
limite de (vₙ) ? » ; réponse : −4. Explication : « vₙ = (uₙ vₙ) × 1/uₙ. Comme 5 ≠ 0, 1/uₙ tend vers 1/5. Par produit, la limite est
−20 × 1/5 = −4. »

**m5. `03-revision.json` Q2 : l'explication cite les options par leur rang** (« la première », « la quatrième », « les deux suivantes »),
alors que l'ordre affiché est mélangé. Écrire : « Si uₙ tend vers +∞, la définition avec A = 1 donne uₙ > 1 à partir d'un rang. Si |uₙ| tend
vers 0, la conséquence avec L = 0 donne uₙ → 0. 1/(n + 1) est strictement positive et tend vers 0, et son inverse n + 1 ne converge pas. (−1)ⁿ
ne converge pas et n'a pas de limite infinie. » Option c : écrire « Si uₙ ≠ 0 pour tout n et converge, alors (1/uₙ) converge ».

**m6. `cours.md`, « Somme et produit avec l'infini » : la révision Q4 utilise −∞ + 0, que le tableau ne donne pas** (ni ligne −∞ et L′, ni
L′ = 0). Après le tableau (ligne vide avant), ajouter : « Pour la somme, L′ = 0 convient aussi : si vₙ tend vers 0, uₙ + vₙ a la même limite
infinie que uₙ. Avec −∞ à la place de +∞ dans la deuxième ligne, la somme tend vers −∞ et le produit suit la règle des signes. »

**m7. `cours.md`, « Opérations sur les limites finies », piège.** « Garder une inégalité stricte à la limite » suppose le passage à la limite
dans une inégalité, ⛔ de la fiche. Écrire : « croire qu'une suite strictement positive a une limite non nulle. 1/n > 0 pour tout n ≥ 1, et
pourtant lim 1/n = 0. »

**m8. `cours.md`, « Limite de f(n) » : f est supposée définie sur [0, +∞[, mais le chapitre s'en sert pour 1/n, 1/√n ou 3/√n.** Ajouter à la
fin de la propriété : « Le résultat reste vrai si f est définie seulement sur ]0, +∞[ ou sur un intervalle [p, +∞[. »

**m9. `resume.md`, première puce : « La limite est unique ; sinon la suite peut diverger, même bornée » ne veut rien dire.** Écrire : « La
limite, si elle existe, est unique. Une suite bornée peut diverger. » Dans « Infini », ajouter après 1/uₙ → 0 : « ; pour uₙ < 0, uₙ → −∞
équivaut à 1/uₙ → 0 ».

**m10. `01-pratique.json` Q1 : difficulté 2 en tête, suivie de trois questions de difficulté 1.** Le moteur trie par difficulté : la question
s'affichera en quatrième. La déplacer après Q4.

**m11. `cours.md`, figure des puissances : l'axe vertical descend jusqu'au chiffre 0.** Dans cette ligne, remplacer `y1="180"` par
`y1="174"`.

## Après correction

Les réponses proposées (8, 250, −3, −4) ont été calculées à la main ; 8 et 250 aussi en Python. Les remplacements n'ont pas été posés sur une
copie : relancer les gates. Aucune clé proposée n'est strictement la plus longue.

## Contre-vérification

**Verdict : CONFORME.** 0 BLOCKER, 0 MAJOR restant ; 1 MINOR trouvé et corrigé par l'auditeur.

- **M1, M2, m1 à m11** : relus un par un sur les fichiers, tous traités.
- **Clés refaites** (questions nouvelles ou modifiées) : quiz Q6 = −4 ; pratique Q3 = c, Q6 = −3 ; boss Q1 = 250 et Q5 = 8 (ces deux-là aussi en
  Python) ; révision Q2 = a et d, Q5 inchangée. Explications justes, étiquettes conformes, aucun distracteur vrai.
- **Clé strictement la plus longue** : 0 QCM sur 14.
- **m5** : plus aucune explication ne cite une option par son rang. **m6** : −∞ + 0 est enseigné sous le tableau, avant la révision Q4.
  **m7** : plus aucun passage à la limite dans une inégalité, ni dans le cours, ni dans les questions.
- **Cours relu en entier** : exemples et `::: verifie` recalculés, aucune ancienne valeur restante.
- **Corrigé ici** : `01-pratique.json` Q3, les options commencent par « Elle » sans que l'énoncé nomme la suite ; il finit maintenant par
  « Que peut-on affirmer de la suite (uₙ) ? ».
- **Paire signalée par `content:tranche`** (03 pratique Q4 et 10 boss Q3, 0,50) : justifiée plus haut, tâches différentes.
- **Gates relancés après correction** : `content:check`, `content:qa:strict` et `content:figures:check` passent. `content:tranche` sort en
  échec à cause du seul `12-probabilites`, en cours d'écriture ; rien sur le chapitre 10.
