# Audit indépendant — 03-limites-continuite-branches-infinies

Méthode : 32 questions (5 quiz + 27) extraites sans clé ni explication, résolues, contrôlées par sympy, puis comparées aux clés. 11 figures (6 cours, 5 questions) rendues en PNG et regardées, points et courbes recalculés depuis les coordonnées SVG. Quasi-doublons : comparaison automatique aux 17 202 autres questions de `content/math*`, puis lecture des chapitres voisins ; même contrôle pour chaque remplacement. Numéros 1-based.

**Clés : 32/32 justes et uniques** (multi, association et rangement compris ; le rangement n'a qu'un ordre valide : a, b, c, d).
**Interdits** (valeurs intermédiaires, dichotomie, prolongement, bijection, « conjuguée », « forme indéterminée ») : aucune occurrence.

## BLOCKER

### B1 — `cours.md`, tableau des opérations : la règle du signe est fausse pour la somme
« Le signe de ±∞ suit la règle des signes » s'applique, telle quelle, à la colonne f + g. Avec lim f = −3 et lim g = +∞, l'élève conclut −∞ ; la limite est +∞.

- ancien : « Le signe de ±∞ suit la règle des signes ; pour f/g avec g → 0, g doit garder un signe constant près de x₀. »
- nouveau : « Pour f + g, ±∞ garde le signe de la limite infinie ; pour f × g et f/g, il suit la règle des signes. Pour f/g avec g → 0, g doit garder un signe constant près de x₀. Les colonnes f + g et f × g se lisent aussi en échangeant f et g. »

## MAJOR

### M1 — `cours.md`, même tableau : la ligne « ±∞ et 0 » a disparu
La p.72 la donne (+∞ ; 0 : somme +∞, produit ■, quotient +∞ ou −∞). La ligne « 0 ; ±∞ » ne la remplace pas : son quotient vaut 0, celui-ci est infini. Ajouter sous la ligne `| ±∞    | L′ ≠ 0 | …` :

`| ±∞    | 0      | ±∞          | ■           | ±∞        |`

Reste du tableau, case par case : juste et cohérent avec la p.72. Les lignes ajoutées (L ≠ 0 et ±∞ ; 0 et ±∞ ; −∞ et L′) sont exactes ; la condition sur le signe de g corrige à raison le manuel ; α × lim f est juste pour α ≠ 0 ; lignes |f| et √f conformes.

### M2 — `02-boss.json` n° 6 : quasi-doublon, et la levée avec racines n'est travaillée nulle part
« Plus petit P tel que 7/(x − 3) < 0,01 » refait `math-3eme-sec-math/04-limites-comportements-asymptotiques/exercices/03-revision.json` n° 3 (5/(x − 2) < 0,01) ; voir aussi `math-3eme-sec-techniques/02-notion-limite` révision n° 6 et `math-3eme-sec-sciences-exp/04-…` défi n° 3. L'activité tableur de la p.80 reste couverte par le défi n° 3 et la pratique n° 5.
À l'inverse, les racines sont une vraie tâche du manuel (auto-évaluation 2 p.73, Ex. 15 p.84, Ex. 20 p.85), enseignée dans le cours et jamais testée. Remplacer par (reprise de l'Ex. 15, `type` : multi, d3) :

- `prompt` : « Sur [−4 ; +∞[, on pose f(0) = 1/2 et, pour x ≠ 0 :\nf(x) = (√(x + 4) − 2)/x\nSélectionne toutes les affirmations vraies. »
- options : a « Pour x ≠ 0, f(x) = 1/(√(x + 4) + 2) » ; b « f est continue en 0 » ; c « lim x→0 f(x) = 1/4 » ; d « y = 0 est asymptote en +∞ » ; e « lim x→+∞ f(x) = +∞ »
- `answerKey` : {"correct": ["a", "c", "d"]}
- `explanation` : « On multiplie et on divise par √(x + 4) + 2 : le numérateur devient x + 4 − 4 = x, donc f(x) = 1/(√(x + 4) + 2) pour x ≠ 0. En 0, f(x) → 1/4, mais f(0) = 1/2 : f n'est pas continue en 0. En +∞, le dénominateur tend vers +∞, donc f(x) → 0 et y = 0 est asymptote. Répondre +∞ ne regarde que le numérateur de départ. »

Le plus proche voisin (`math-3eme-sec-math/03-…` pratique n° 5) cherche k pour une limite donnée : tâche différente.

### M3 — `01-pratique.json` n° 7 : doublon
Mêmes données et même question que `math-3eme-sec-techniques/05-etude-fonctions/quiz.json` n° 3 et `math-bac-sciences-exp/05-etudes-de-fonctions/quiz.json` n° 4. Remplacer par une lecture de tableur (d2) :

- `prompt` : « Un tableur donne ces valeurs d'une fonction f.\n\n| x | 10² | 10⁴ | 10⁶ |\n| --- | --- | --- | --- |\n| f(x) | 20 | 200 | 2 000 |\n\nOn suppose que cette tendance se poursuit. Quelle branche infinie la courbe de f présente-t-elle en +∞ ? »
- options : a « Une asymptote horizontale » (étiquette actuelle conservée) ; b « Une branche parabolique de direction (x'Ox) » ; c « Une branche parabolique de direction (y'Oy) » ; d « Une asymptote oblique » ; `correctOption` : b
- `explanation` : « f(x) grandit sans borne (20, 200, 2 000) : pas d'asymptote horizontale. Le quotient f(x)/x vaut 0,2, puis 0,02, puis 0,002 : il tend vers 0, donc la direction est (x'Ox). Pour (y'Oy), f(x)/x tendrait vers l'infini ; pour une asymptote oblique, vers un réel non nul. »

### M4 — `01-pratique.json` n° 4 : quasi-doublon
E d'un décimal négatif est déjà demandé par les quiz de `01-generalites-fonctions` en 3ᵉ math (n° 1), sciences exp. (n° 2) et techniques (n° 6). Remplacer par le sens inverse (d1) ; l'étiquette `math.ana.partie-entiere-negatif-tronquee`, portée par cette seule question, est conservée :

- `prompt` : « Un thermomètre affiche E(t), la partie entière de la température t en degrés. Il affiche −4. Quelle peut être la valeur de t ? »
- options : a « −4,3 » (étiquette `math.ana.partie-entiere-negatif-tronquee`) ; b « −3 » ; c « −5 » ; d « −3,6 » ; `correctOption` : d
- `explanation` : « E(t) = −4 signifie −4 ≤ t < −3 : seul −3,6 convient. E(−4,3) = −5, car −5 ≤ −4,3 < −4 : effacer la virgule d'un nombre négatif donne à tort −4. E(−3) = −3 (la borne −3 est exclue) et E(−5) = −5. »

### M5 — `02-boss.json` n° 2 : quasi-doublon
« Quel m supprime l'asymptote verticale ? » est posé par `math-3eme-sec-techniques/05-etude-fonctions` révision n° 1, et la même annulation du numérateur par `math-3eme-sec-techniques/02-notion-limite` défi n° 2, `math-3eme-sec-sciences-exp/03-…` boss n° 5, `math-bac-info/02-limites-de-fonctions` défi n° 4. Remplacer par (reprise de l'Ex. 19 c, `numeric`, d2) :

- `prompt` : « Pour x ≠ −4 et x ≠ 4, on pose :\nf(x) = 3x/(|x| − 4)\nCombien de droites, verticales ou horizontales, sont asymptotes à la courbe de f ? »
- `answerKey` : {"value": 4}
- `explanation` : « En 4 et en −4, le dénominateur tend vers 0 et pas le numérateur : x = 4 et x = −4 sont asymptotes. En +∞, |x| = x et f(x) = 3x/(x − 4) → 3. En −∞, |x| = −x et f(x) = 3x/(−x − 4) → −3. Donc y = 3 et y = −3 aussi : 4 droites. Oublier la valeur absolue n'en donne que 2. »

### M6 — `02-boss.json` n° 1 : quasi-doublon
Trouver f(3) = a après simplification : même tâche que `math-3eme-sec-techniques/03-continuite` pratique n° 3, `math-bac-math/01-continuite-limites` pratique n° 4 et `math-bac-sciences-exp/01-continuite-limites` pratique n° 4 ((x³ − 8)/(x² − 4)). Garder la fonction et reprendre l'Ex. 21 en entier (QCM, d2 ; supprimer `type` et `answerKey`) :

- `prompt` : « Pour x ∉ {0 ; 3}, on pose :\nf(x) = (x³ − 27)/(x² − 3x)\nOn pose de plus f(3) = a et f(0) = b. Quelles valeurs de a et de b rendent f continue en 3 et en 0 ? »
- options : a « a = 9 ; b = 0 » ; b « a n'existe pas ; b = 9 » ; c « a = 0 ; b n'existe pas » (étiquette `math.ana.zero-sur-zero-conclu`) ; d « a = 9 ; b n'existe pas » ; `correctOption` : d
- `explanation` : « x³ − 27 = (x − 3)(x² + 3x + 9) et x² − 3x = x(x − 3), donc f(x) = (x² + 3x + 9)/x pour x ∉ {0 ; 3}. En 3, f(x) → 27/3 = 9 : a = 9. En 0, le numérateur tend vers 9 et le dénominateur vers 0 : la limite est infinie de chaque côté, aucun réel b ne convient. Prendre a = 0 conclut à tort sur 0/0. »

### M7 — `quiz.json` n° 4 : quasi-doublon
Limite de f × g avec un réel négatif et un infini : c'est `math-3eme-sec-techniques/02-notion-limite/quiz.json` n° 6. Passer au quotient, avec les mêmes données (d2) :

- `prompt`, fin : « Que vaut la limite de f × g en +∞ ? » → « Que vaut la limite de g/f en +∞ ? »
- options : a « 0 » ; b « +∞ » ; c « −3 » ; d « −∞ » (aucune étiquette) ; `correctOption` : a
- `explanation` : « g s'approche de −3 et f grandit sans borne : on divise un nombre proche de −3 par un nombre immense, le quotient tend vers 0. Le résultat infini serait celui de f/g (−∞, par la règle des signes) ; −3 oublie la division par f. »

`math.ana.limite-infinie-signe-du-cote` reste portée par le quiz n° 3 et la pratique n° 6.

## MINOR

- **m1 — `01-pratique.json` n° 5** : la formule contient le signe « − » (U+2212), refusé par un tableur ; le cours et le chapitre 2 écrivent « - ». `=(A2^2−A2−30)/(A2−6)` → `=(A2^2-A2-30)/(A2-6)`.
- **m2 — `cours.md` et `resume.md`, racines** : « la même expression à signe changé » peut se lire −(√(x + 1) − √x). Cours : « on multiplie et divise par la même expression à signe changé : » → « on multiplie et divise par la somme des deux termes au lieu de leur différence : ». Résumé : « par l'expression à signe changé » → « par la somme au lieu de la différence ».
- **m3 — `cours.md`, graduations traversées par une courbe** (rendu vérifié après correction) :
  - partie entière : « −1 » de l'axe y se lit « 1 » : `<text x="99.3" y="168.6" text-anchor="end"` → `<text x="111.3" y="168.6" text-anchor="start"`
  - 1/x : `x="144" y="165.6" text-anchor="end"` → `x="156" y="165.6" text-anchor="start"` ; de même pour y="186.4" et y="207.2"
  - hyperbole : étiquette « x = 1 » coupée par la courbe : `x="143.8" y="37.6"` → `x="143.8" y="236.4"`
- **m4 — `04-defi.json` n° 5, figure** : « −3 » et « −4 » traversés : `x="69.6" y="186.4" text-anchor="end"` → `x="81.6" y="186.4" text-anchor="start"` ; de même pour y="207.2".
- **m5 — titres de figures** : `cours.md` « … et de celle du carré » → « … et de celle de x²/2 » ; `03-revision.json` n° 2 « g(t) en litres après t secondes » → « g(x) en litres après x secondes ».
- **m6 — `02-boss.json` n° 3, explication** : « 0 conclut sur 4/0 × 0 » → « 0 conclut sur la case ■ « ∞ × 0 » ».
- **m7 — `03-revision.json` n° 5, explication** : « −x³, qui vaut +∞ en −∞ et −∞ en +∞ » → « −x³, qui tend vers +∞ en −∞ et vers −∞ en +∞ ».
- **m8 — `cours.md`, première situation** : « vers quoi se rapproche-t-il quand t se rapproche de 2 ? » → « de quoi se rapproche-t-il quand t se rapproche de 2 ? ».
- **m9 — `cours.md`, continuité sur un intervalle** : la question du réservoir reste sans réponse. Après « … par une fonction continue est un intervalle. », ajouter : « Le réservoir est donc passé par le niveau 3 m. »

## Points signalés par l'auteur

- **Racines** : oui, il manque une tâche du manuel ; comblé par M2.
- **Tableur « plus petit P »** : quasi-doublon, remplacé (M2). Le défi n° 3 (seuil 10⁻ⁿ en 2⁺, l'autre moitié de la p.80) est gardé.
- **J et I en lecture graphique** (révision n° 4) : aucun voisin ne demande de choisir I sur une courbe ; gardé.
- **(x² − x − 6) × E(x)** (défi n° 2) : trois voisins étudient (x − 2) × E(x) en 2 ; ici l'élève doit trouver lui-même tous les entiers, tâche différente ; gardé.
- **Clé d 2 fois sur 18** : pas gênant (aucune lettre au-dessus de 40 %). Après M4 et M6, d passe à 4 sur 19.

## Verdict

32 questions re-résolues, 32 clés justes. **1 BLOCKER, 7 MAJOR, 9 MINOR.** Non publiable en l'état ; publiable une fois B1 et M1 à M7 appliqués, avec contre-vérification du tableau et des six questions réécrites. Après correction, relancer les gates : ils n'ont pas été rejoués sur les textes proposés.

## Contre-vérification

Portée : le `git diff da915d8c1` du chapitre. B1, M1 à M7 et m1 à m9 sont appliqués.

- **Tableau des opérations** : les 10 lignes sont justes, dont « ±∞ ; 0 » (±∞, ■, ±∞). La règle du signe est correcte pour la somme, le produit et le quotient ; la condition sur le signe de g et l'échange de f et g sont là. Le résumé dit la même chose.
- **Questions refaites sans la clé** : quiz n° 5 (0) ; pratique n° 4 (−3,6), n° 5 (11), n° 7 (direction (x'Ox)) ; boss n° 1 (a = 9, aucun b), n° 2 (4), n° 6 (a, c, d). Clés justes et uniques. Les erreurs citées redonnent leur distracteur. Les quiz n° 2 à 4 n'ont fait que changer de rang : inchangés sur le fond, difficulté non décroissante.
- **Révision n° 7**, options reformulées : même sens, un seul ordre valide (a, b, c, d).
- **Racine du cours**, coupée en deux lignes : juste.
- **Figures** : seuls des graduations, une étiquette et deux titres ont changé ; aucune courbe, aucun point. Les 11 PNG ont été regardés : plus aucune graduation barrée dans les figures reprises, chaque nombre reste en face de sa graduation.
- **375 px** : 32 questions et 2 textes mesurés, 0 débordement.

### Reste à corriger : C1 (MAJOR) — `02-boss.json` n° 6
Remarque de l'auteur fondée, et mon M2 est en cause : je n'avais cherché que dans les questions, pas dans les cours. (√(x + 4) − 2)/x en 0 est un exemple résolu de `math-3eme-sec-math/03-limites-et-continuite/cours.md` et de `math-bac-info/03-continuite/cours.md`, avec la même transformation et la même limite 1/4 : les options a et c y sont écrites telles quelles. Autres données (cherchées dans les questions, cours et résumés de `content/math*` : √(2x + 9) n'y figure pas) et autres pièges :

- `prompt` : « Sur [−4,5 ; +∞[, on pose f(0) = 1/3 et, pour x ≠ 0 :\nf(x) = (√(2x + 9) − 3)/x\nSélectionne toutes les affirmations vraies. »
- options : a « Pour x ≠ 0, f(x) = 1/(√(2x + 9) + 3) » ; b « f est continue en 0 » ; c « y = 0 est asymptote en +∞ » ; d « Une branche parabolique (x'Ox) en +∞ » ; e « x = 0 est asymptote verticale »
- `answerKey` : {"correct": ["b", "c"]}
- `explanation` : « On multiplie et on divise par √(2x + 9) + 3 : le numérateur devient 2x + 9 − 9 = 2x, donc f(x) = 2/(√(2x + 9) + 3) pour x ≠ 0. Écrire 1 au numérateur oublie le facteur 2. En 0, f(x) → 2/6 = 1/3 = f(0) : f est continue en 0, et x = 0 n'est pas asymptote. En +∞, f(x) → 0 : y = 0 est asymptote. Une branche parabolique demanderait que f tende vers l'infini. »

Calculé par sympy (limite 1/3 en 0, 0 en +∞) ; mesuré à 375 px : 0 débordement. Plus proches voisins : `math-3eme-sec-math/03-…` pratique n° 5 (trouver k) et `math-bac-math/01-…` quiz n° 5 (valeur en 0 seule) : tâches différentes.

### Gates
`content:figures:check` : vert. `content:check`, `content:qa:strict` et `content:tranche` **n'ont rien évalué** : ils s'arrêtent sur le chapitre 05, en cours d'écriture (`quiz.json` absent). À relancer quand il sera complet.

### Verdict
**Publiable dès que C1 est appliqué tel quel** et que les trois gates bloqués passent. Aucun autre défaut trouvé dans les endroits modifiés ; pas de troisième passage nécessaire si le texte de C1 est repris sans changement.
