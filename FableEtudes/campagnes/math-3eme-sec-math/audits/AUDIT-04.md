# Audit, chapitre 04 : Limites et comportements asymptotiques (`content/math-3eme-sec-math/04-limites-comportements-asymptotiques`)

Auditeur en contexte vierge. Fichiers lus : version du 2026-12-25, 13 h 59 (inchangée à 18 h 14).
Script et rendus : `/tmp/claude-0/s/076569942386/scratchpad/audit-04/`.

**Bilan : 0 BLOCKER, 5 MAJOR, 11 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (rien de faux dans les
clés ; les MAJOR sont des redites et deux trous entre cours et missions ; toutes les corrections sont rédigées ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 sur 30, réponses fixées avant lecture des clés et des explications, 30 identiques aux clés. Limite du
  protocole : l'extraction montrait les `misconceptionTag`, donc 8 QCM n'étaient pas totalement à l'aveugle. 13 questions
  recalculées par sympy, le reste à la main. Aucun distracteur vrai ; les étiquettes mènent bien à leur distracteur.
- **Forme** : aucune clé strictement la plus longue ; aucune explication ne cite une option par son rang.
- **Cours** : définitions comparées à la fiche, exemples et `::: verifie` recalculés, tous justes ; 8 notions.
- **Figures** : 4 SVG rendues avec Chromium et regardées ; tous les points recalculés (écart maximal 0,3 px).
- **Fidélité** : aucun ⛔ (ni « forme indéterminée », ni gendarmes, ni branche parabolique, ni composée). Notations du manuel.
- **Doublons** : énoncés du sujet (01 à 03) et de `math-bac-math/01` lus en entier ; bac 02, 03, 04, 07, 08 et 2ᵉ 12, 13 filtrés
  par mots-clés seulement ; les autres chapitres n'ont pas été comparés.
- **Gates** : `content:check`, `content:figures:check` et `content:tranche` sortent en 0. `content:qa:strict` est rouge ; les erreurs
  affichées lors du second passage portent sur le chapitre 05, aucune sur le 04.

## Paires à juger

| Paire | Jugement |
| --- | --- |
| 01-pratique Q4 et 02-boss Q2 | **À garder.** Lecture directe d'une asymptote, puis recherche d'un paramètre : tâche inverse, difficulté 1 puis 3. |
| 01-pratique Q2 et 03-revision Q5 | **Pas un doublon** (terme dominant, puis produit), mais chacune est à remplacer pour une autre raison : M1 et M2. |
| quiz Q3 et 02-continuite quiz Q1 | **Trop proches** : même tâche, deux distracteurs identiques (quantificateurs inversés). Voir m1. |

## MAJOR

**M1. `01-pratique.json` Q1, Q2, Q6 : redites du cours ou du Bac.**

- **Q2** : `math-bac-math/01-continuite-limites/exercices/01-pratique.json` Q2 demande lim x→+∞ (−2x³ + 5x² − 7), même terme dominant,
  mêmes options −∞, +∞, −2. Remplacer (QCM, difficulté 1) :
  - énoncé : « Quelle fonction tend vers −∞ en +∞ et vers +∞ en −∞ ? »
  - a `x ↦ 4x² − x³` ; b `x ↦ x³ − 4x²` ; c `x ↦ 4x² − x⁴` ; d `x ↦ x⁴ − 4x²` ; clé **a**
  - explication : « Le terme de plus haut degré décide. −x³ tend vers −∞ en +∞ et vers +∞ en −∞. x³ fait l'inverse. −x⁴ tend vers −∞
    des deux côtés, et x⁴ tend vers +∞ des deux côtés. »
- **Q6** : mêmes étapes que le `::: verifie` « une racine d'une fraction », et que `math-bac-math/01` révision Q4,
  √((4x² + 1)/(x² + 1)). Remplacer (`numeric`, difficulté 1, `value` **3**) :
  - énoncé : « f est positive sur [0, +∞[ et la droite y = 25 est asymptote à sa courbe en +∞. Calcule lim x→+∞ (√(f(x)) − 2). »
  - explication : « L'asymptote y = 25 signifie que f(x) tend vers 25. Donc √(f(x)) tend vers √25 = 5, et √(f(x)) − 2 tend vers 3. »
- **Q1** : mêmes étapes que la ligne 2 de l'exemple « Trois limites », et 03-revision Q1 (l2) la rejoue encore. Remplacer (`numeric`,
  difficulté 1, `value` **6**) :
  - énoncé : « En +∞, f tend vers −3 et g tend vers −∞. Calcule lim x→+∞ (2|f(x)| + 5/g(x)). »
  - explication : « |f| tend vers |−3| = 3, donc 2|f| tend vers 6. g tend vers −∞, donc 5/g tend vers 0. La somme tend vers 6. »

**M2. `03-revision.json` Q5 : rejoue le `::: verifie` « un produit »** ((1/x − 3)(x + 2)) : un facteur vers +∞, l'autre vers un réel
négatif. Le cas 0 × ∞, annoncé par le cours, n'est testé nulle part. Remplacer (QCM, difficulté 2) :

- énoncé : « Que vaut lim x→+∞ x·(5/x² − 2/x) ? »
- a `5` ; b `0` ; c `−2` ; d `−∞` ; clé **c**
- explication : « x tend vers +∞ et la parenthèse vers 0 : le tableau du produit ne conclut pas. On développe, pour x > 0 :
  x·(5/x² − 2/x) = 5/x − 2. Comme 5/x tend vers 0, la limite est −2. »

**M3. `02-boss.json` Q1 : question du Bac re-chiffrée.** `math-bac-math/01-continuite-limites/exercices/07-annales-bac.json` Q2 :
lim x→−∞ (√(x² + 2x) + x), mêmes étapes. Remplacer (`numeric`, difficulté 3, `value` **−2.5**) :

- énoncé : « Calcule lim x→−∞ x·(√(x² + 5) + x). (nombre décimal) »
- explication : « L'expression conjuguée donne √(x² + 5) + x = 5/(√(x² + 5) − x). Pour x < 0, √(x² + 5) = −x·√(1 + 5/x²), donc le
  dénominateur vaut −x·(√(1 + 5/x²) + 1). Le produit égale −5/(√(1 + 5/x²) + 1), qui tend vers −5/2 = −2,5. »

**M4. `02-boss.json` Q3 rejoue l'exemple « Étudier f(x) = (x² − x)/(x − 2) », et le cours n'enseigne pas l'étape qui manque.**
Seuls les nombres changent. De plus Q3 et `04-defi` Q1 demandent de trouver la décomposition ax + b + c/(x − d), que le cours donne
toute faite (« on vérifie ») ; les explications disent « la division donne », jamais montrée.

- Cours, exemple, ligne 1 : « On fait apparaître x − 2 au numérateur : x² − x = (x − 2)(x + 1) + 2. Donc, pour x ≠ 2,
  f(x) = x + 1 + 2/(x − 2). »
- Q3, remplacer (QCM, difficulté 3) : « f est définie sur ℝ \ {1} par f(x) = −x + 2 + (x − 3)/(x − 1)². Sa courbe C a une asymptote
  oblique Δ en +∞. Sur quel ensemble C est-elle strictement au-dessus de Δ ? »
  - a `]3, +∞[` ; b `]1, +∞[` ; c `]−∞, 1[ ∪ ]1, 3[` (étiquette `math.ana.position-asymptote-inversee`) ; d `ℝ \ {1}` ; clé **a**
  - explication : « (x − 3)/(x − 1)² tend vers 0 en +∞, donc Δ a pour équation y = −x + 2. L'écart f(x) − (−x + 2) a le signe de
    x − 3, car (x − 1)² est positif. Il est strictement positif pour x > 3 seulement. »

**M5. Le centre de symétrie, huitième notion du cours, n'est testé par aucune des 30 questions.** `02-boss.json` Q6 s'en approche, mais
se résout par une seule substitution, faible pour une difficulté 3. Garder la fonction et `value` **−7**, changer la tâche :

- énoncé : « f est définie sur ℝ \ {−3} par f(x) = 2x − 1 + 4/(x + 3). Sa courbe a pour centre de symétrie un point I d'abscisse −3.
  Quelle est l'ordonnée de I ? »
- explication : « Si I(−3, b) est le centre, alors f(−6 − x) + f(x) = 2b. Or f(−6 − x) = −2x − 13 − 4/(x + 3). En ajoutant f(x), les
  termes en x et les fractions se détruisent : la somme vaut −14. Donc b = −7. »

## MINOR

- **m1. `quiz.json` Q3** (paire ci-dessus). Remplacer, difficulté 2 : « f est définie sur ]−∞, a]. Quelle phrase, où x désigne un réel de
  ]−∞, a], définit lim x→−∞ f(x) = −∞ ? »
  a `Pour tout A > 0, il existe B < 0 tel que x < B entraîne f(x) > A` ; b `Pour tout B < 0, il existe A < 0 tel que x < B entraîne f(x) < A` ;
  c `Pour tout A < 0, il existe B < 0 tel que x > B entraîne f(x) < A` ; d `Pour tout A < 0, il existe B < 0 tel que x < B entraîne f(x) < A` ;
  clé **d**. Explication : « On se donne un seuil A négatif, aussi bas qu'on veut. On doit trouver B négatif tel que f(x) passe sous A
  dès que x est à gauche de B. Avec f(x) > A et A > 0, on définirait la limite +∞. »
- **m2. `04-defi.json` Q3** applique le `::: methode` (forme canonique, droite en −∞) sans rien ajouter. Ajouter la position. Fin de
  l'énoncé : « Quelle réponse donne l'asymptote oblique à sa courbe C en −∞, et la position de C ? » ; a `y = x − 3 ; C au-dessus`
  (étiquette actuelle) ; b `y = −x + 3 ; C au-dessous` (`math.ana.position-asymptote-inversee`) ; c `y = −x + 3 ; C au-dessus` ;
  d `y = −x − 3 ; C au-dessus` ; clé **c**. Ajouter à l'explication : « Cet écart est positif : C est au-dessus. »
- **m3. `04-defi.json` Q1** : difficulté 2 pour trois étapes (décomposer, identifier a et b, calculer f(3)). Mettre 3.
- **m4. `cours.md`, `::: methode` « Situer C »** : les deux droites sont affirmées sans raison. Ajouter : « En effet,
  f(x) − (x + 2) = −1/(f(x) + x + 2) tend vers 0 en +∞. »
- **m5. `cours.md`, « Prouver que (x − 3)² »** : la parenthèse « les deux membres sont positifs » justifie l'étape 3, pas l'étape 2.
  Étape 2 : « (on retranche 3) » ; étape 3 : « (100 et x − 3 sont positifs : le carré conserve l'ordre) ».
- **m6. `cours.md`, « Polynômes »** : « −x⁴ tire vers le bas et 4x tire vers le haut » n'est vrai qu'en +∞ ; écrire « En +∞, dans
  −x⁴ + 4x + 1, … ». Dans la propriété, écrire « un polynôme non nul ».
- **m7. `cours.md`, tableau du quotient** : pour L ≠ 0 sur 0, préciser sous le tableau : « On étudie alors le signe du dénominateur à
  gauche, puis à droite. »
- **m8. `cours.md`** : « au voisinage de +∞ » est employé sans être expliqué (encadré du manuel, p.59 et p.61). Ajouter à la fin de la première
  notion : « Étudier f au voisinage de +∞, c'est étudier f(x) quand x est positif et très grand ; de même en −∞, avec x négatif et |x| très
  grand. »
- **m9. Figure de l'asymptote oblique** : le halo de l'étiquette « O » efface un bout de C. Placer « O » à droite et sous l'axe, par exemple
  x = 95, y = 234, puis revoir le rendu.
- **m10. Figure de f(x) = 2 + 1/(x − 1)** : « y = 2 » est posé au-dessus de la courbe et semble la nommer. Le mettre sous la droite
  pointillée (y = 157).
- **m11. Poids des SVG** : 1 921 à 2 789 points par branche, soit 47 Ko et 64 Ko dans le cours, 66 Ko dans l'énoncé de 01-pratique Q5.
  Une centaine de points par branche, plus serrés près de l'asymptote, suffit ; revoir ensuite le rendu.

## Après correction

Les valeurs numériques des remplacements (M1 Q2, M2, M3, M4, M5, m2) sont calculées par sympy ; les autres à la main. Relancer
`content:tranche` après pose : la règle de longueur n'a été contrôlée qu'à l'œil sur les nouvelles options.

## Contre-vérification (2026-12-25, fichiers de 18 h 17)

**Verdict : CONFORME.** 0 BLOCKER, 0 MAJOR restant. Contrôle fait sur les fichiers, par l'auditeur qui avait proposé les corrections.

- **MAJOR** : M1 à M5 posés. La décomposition est enseignée dans l'exemple « Étudier f(x) = (x² − x)/(x − 2) » avant d'être demandée
  (défi Q1). Boss Q6 demande l'ordonnée du centre de symétrie, avec la relation f(2a − x) + f(x) = 2b dans l'explication. La réponse
  s'obtient aussi en plaçant x = −3 dans 2x − 1, comme dans la figure du cours : chemin admis.
- **MINOR** : m1 à m11 posés.
- **Clés** : les 10 questions modifiées (quiz Q3 ; pratique Q1, Q2, Q6 ; boss Q1, Q3, Q6 ; révision Q5 ; défi Q1, Q3) refaites, numériquement ou
  à la main ; clés et explications justes, aucun distracteur vrai, aucune clé strictement la plus longue.
- **Figures** : 4 SVG rendues et regardées, 19 à 32 points par branche, écart entre tracé et courbe d'au plus 0,14 px, étiquettes « O »
  et « y = 2 » bien placées. Le cours passe de 137 à 28 Ko, 01-pratique de 70 à 9 Ko.
- **Corrigé ici, dans `04-defi.json`** (explications seulement) : Q1 disait encore « la division donne », elle suit maintenant la méthode du
  cours ; Q3, « cet écart » nommé explicitement.
- **Gates** : `content:check`, `content:figures:check`, `content:tranche` sortent en 0. `content:qa:strict` est rouge pour une seule erreur,
  au chapitre 05.
