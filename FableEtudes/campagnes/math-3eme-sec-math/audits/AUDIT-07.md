# Audit, chapitre 07 : Exemples d'étude de fonctions (`content/math-3eme-sec-math/07-exemples-etude-fonctions`)

Auditeur en contexte vierge. Fiche : `parts/07.md`. Scripts et rendu : `/tmp/claude-0/s/076569942386/scratchpad/audit-07/`.

**Bilan : 0 BLOCKER, 3 MAJOR, 11 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (3 questions, corrections
rédigées ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 identiques à la clé. Limite : l'extraction masquait les clés des QCM et les explications, mais
  laissait voir `answerKey` ; les `numeric`, `multi` et `matching` ont donc été refaits par le calcul, pas à l'aveugle strict. Calculs
  délicats repris avec sympy.
- **Forme** : clé strictement la plus longue 0 sur 12 QCM, la plus courte 1 sur 12 (quiz Q5). Aucune explication ne cite une option par
  sa lettre. Les 7 `coursePitfalls` sont chacun portés par un distracteur.
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 8 notions ; les 5 encadrés du manuel sont présents.
- **Figures** : les 6 SVG rendues et regardées ; tracés justes, aucune ne donne une clé ; deux retouches d'étiquette (m9).
- **Doublons** : comparé aux chapitres 01 à 06 et 08 du même niveau, à `math-bac-math` 01, 03, 04, 06 et à
  `math-2eme-sec-sciences-info` 02, 03, 12, 13 (tri par mots-clés, puis lecture).
- **Gates** : `content:check`, `content:figures:check` et `content:qa:strict` verts. `content:overflow:check` n'a pas tourné : la version
  de chromium qu'il attend n'est pas installée ici.
- Les corrections proposées ont été vérifiées par le calcul, mais **pas posées ni passées aux gates**.

## Points à juger

- **Défi Q6 : à remplacer** (M1). Le pire n'est pas la `::: methode` du cours : le chapitre 04 pose déjà la même question.
- **Chapitre 04** : l'asymptote de √(trinôme) et le centre de symétrie y sont déjà enseignés. La reprise dans le cours est légitime (le
  manuel encadre les deux ici). Reste à réécrire défi Q6, et à écarter révision Q3 et l'exemple du centre (m1, m2).
- **Chapitre 06** : pas de doublon. La discussion f(x) = m revient, mais sur |f| à sept solutions (boss Q3), une homographique (révision
  Q5) et une fraction traitée par le discriminant (défi Q4). Les questions d'optimisation sont différentes.
- **Chapitre 08** : rien n'est anticipé. Ni sinus, ni cosinus, ni le mot « période ». Boss Q6 (f(x + 2) = f(x) sur [0, 2]) vient de
  l'exercice 8 p.131 du manuel. Seul le raisonnement par encadrement de défi Q2 est en avance (M2).

## MAJOR

**M1. `04-defi.json` Q6 : doublon.** √(x² − 6x + 10), asymptote en −∞ y = 3 − x. Le chapitre 04 défi Q3 demande l'asymptote en −∞ de
√(x² − 6x + 13) : même trinôme à la constante près, même réponse y = −x + 3. Révision Q3 (option d) teste la même erreur, la `::: methode`
du cours donne le modèle, et la forme « étape fausse » ① à ④ est celle du chapitre 04 révision Q6. Remplacer par (activité 10 p.123) :
- énoncé : « a, b et c sont trois réels, avec a ≠ 0. L'équation ax⁴ + bx² + c = 0 admet exactement trois solutions réelles. Quelle
  condition est alors toujours vérifiée ? »
- a `c = 0 et ab > 0` ; b `b = 0 et ac < 0` ; c `c = 0 et ab < 0` ; d `c < 0 et ab < 0` ; clé **c** ; difficulté 3 ; sans étiquette
- explication : « x ↦ ax⁴ + bx² + c est paire : ses solutions non nulles vont par deux. Un nombre impair de solutions impose donc que 0
  soit solution, soit c = 0. Il reste x²(ax² + b) = 0 : on veut x² = −b/a > 0, donc ab < 0. Si ab > 0, il n'y a que la solution 0. »

**M2. `04-defi.json` Q2 : le théorème des gendarmes est testé et cité, alors qu'il n'est enseigné dans aucun des chapitres 01 à 07.** Les
fiches 03 et 04 le classent ⛔, et le chapitre 08 n'emploie l'idée que pour (sin x)/x. La même limite s'obtient par
l'expression conjuguée, enseignée aux chapitres 03 et 04. La clé (−0,125) et la tolérance ne changent pas :
- énoncé : « Pour x ∈ ]0, 1], on pose q(x) = (√(1 + x) − 1 − x/2)/x². Calcule la limite de q(x) quand x tend vers 0 par la droite.
  (nombre décimal) »
- explication : « On multiplie par l'expression conjuguée √(1 + x) + 1 + x/2. Le numérateur devient 1 + x − (1 + x/2)² = −x²/4. Donc
  q(x) = −1/(4(√(1 + x) + 1 + x/2)), qui tend vers −1/8 = −0,125. »

**M3. `01-pratique.json` Q5 : un distracteur est vrai.** « Sur quel ensemble suffit-il de l'étudier ? » : l'option d
`]−3, 3[ ∪ ]3, +∞[` contient la clé `[0, 3[ ∪ ]3, +∞[`, donc elle suffit aussi. Remplacer d par `]−∞, −3[ ∪ ]3, +∞[` (il manque les réels
de ]−3, 3[ ; la clé n'est pas la plus longue).

## MINOR

**m1. `03-revision.json` Q3** : √(x² + 6x + 13) est l'image par x ↦ −x de la fonction du chapitre 04 défi Q3. Prendre
f(x) = √(x² + 10x + 34) = √((x + 5)² + 9). Options : a `La droite x = −5 est un axe de symétrie de C` ; b `Le minimum de f est égal à 3` ;
c et d avec `y = x + 5` ; e avec `x = −5`. Clé inchangée (a, b, c). Explication : axe x = −5, minimum 3, asymptotes y = x + 5 en +∞ et
y = −x − 5 en −∞.

**m2. `cours.md`, « Prouver que I(2, 3) est centre de symétrie »** : le chapitre 04 a déjà un exemple titré « Le point I(2, 3) ». Prendre
f(x) = x³ − 6x² + 9x − 1 : accroche f(1) = 3, f(2) = 1, f(3) = −1, « la moyenne de 3 et −1 est 1 » ; titre I(2, 1) ; lignes 2 et 3 avec
+ 1 au lieu de + 3 ; ligne 4 : f(4 − x) = 2 − f(x), centre I(2, 1).

**m3. `02-boss.json` Q4** : f(x) = x − 1 + 1/(x − 1) est la fonction k du `::: verifie` « une somme avec inverse », translatée de 2 ;
l'option a rejoue sa réponse. Prendre f(x) = (x² − x + 1)/(x − 1) = x + 1/(x − 1) : a `Le point (1, 1)…` ; b `La droite y = x…` ;
c inchangée ; d inchangée (f(x) = 1 donne x² − 2x + 2 = 0, sans solution) ; e avec f(x) = 4 (x² − 5x + 5 = 0, deux solutions). Clé
inchangée (a, b, c, e) ; adapter l'explication.

**m4. `cours.md`, propriété « Demi-tangente verticale »** : il manque « f continue en x₀ du côté étudié ». Sans elle, f(0) = 0 et f(x) = 1
pour x > 0 donne un taux infini sans demi-tangente. Le manuel l'omet aussi, mais le chapitre 05 l'écrit. Mettre : « Si f est continue en
x₀ du côté étudié et si le taux (f(x) − f(x₀))/(x − x₀) a une limite infinie de ce côté, f n'y est pas dérivable et C admet… ».

**m5. `cours.md`, `::: methode` « Racine d'un trinôme »** : elle donne des résultats sans étapes ni raison, et ne dit rien d'un coefficient
négatif (défi Q3) ni d'un ensemble en deux morceaux (boss Q2). Mettre : « Cherche D, puis écris la forme canonique. Pour
√(x² − 2x + 10) = √((x − 1)² + 9) : D = ℝ et la droite x = 1 est un axe. L'écart avec |x − 1| tend vers 0 à l'infini (expression conjuguée) :
y = x − 1 est asymptote en +∞, y = 1 − x en −∞. Si le trinôme a deux racines, étudie la demi-tangente à chaque bord de D. Si le
coefficient de x² est négatif, D est un segment : pas d'asymptote. »

**m6. `cours.md`, propriété « Racine d'une fonction affine »** : préciser « en +∞ si a > 0, en −∞ si a < 0 » ; f n'est définie que d'un côté.

**m7. `cours.md`, exemple « Les solutions de u(x) = m »** : la ligne 1 ne donne pas les limites, dont dépend la ligne 4. Ajouter « et u tend
vers +∞ en −∞ et en +∞ ».

**m8. `01-pratique.json` Q2, option d** : l'étiquette `math.ana.axe-symetrie-formule-a-moins-x` parle à l'élève d'un axe et de
f(2a − x) = f(x), alors que la question porte sur un centre. La retirer (elle reste portée par quiz Q1).

**m9. Figures du cours** : figure de √(2x + 6), les étiquettes « A » et « −3 » se touchent : placer A en x = 38, y = 172. Figure de
x³ − 3x² + 2, « −1 » est sur la courbe : la placer en x = 46.

**m10. `quiz.json` Q4** : x ↦ f(x + 3) est proche d'une des quatre paires du chapitre 01 pratique Q4 (x ↦ f(x + 2)). Acceptable en quiz de
rappel : le piège est celui du chapitre. Rien d'obligatoire.

**m11. `03-revision.json` Q4** : la paire x − 2 + 1/(x − 1) reprend le geste du chapitre 04 boss Q6 (centre de 2x − 1 + 4/(x + 3)). Une paire
sur quatre : acceptable.

## Contre-vérification

**Verdict : CONFORME.** 0 BLOCKER, 0 MAJOR, 1 MINOR trouvé et corrigé. Jugé sur les fichiers, sans le rapport de l'auteur.

- **M1, défi Q6** : clé **c** confirmée. Test sur tous les triplets entiers de [−4, 4] avec a ≠ 0 : a donne 1 solution, b en donne 2, c en
  donne 3, d en donne 0, 2 ou 4 ; toute équation à trois solutions vérifie c = 0 et ab < 0. Options de même longueur, explication juste.
  Aucun doublon : chapitres 01 à 08 (et début du 09), `math-bac-math` et `math-2eme-sec-sciences-info` triés par mots-clés (degré 4,
  nombre de solutions). Les bicarrées de 2ème année (chapitre 02) sont des résolutions numériques.
- **M2, défi Q2** : limite −1/8 refaite avec sympy et par l'expression conjuguée. Ni énoncé ni explication n'encadrent. Le mot « gendarmes »
  est absent du chapitre ; la partie « Encadrer une racine » ne conclut sur aucune limite.
- **M3, pratique Q5** : a suffit ; b contient 3, hors de D ; c et d omettent des réels positifs de D (0 et ]3, +∞[ pour c, [0, 3[ pour d).
  Une seule option juste.
- **m1 à m9** : posés. Boss Q4 : centre (1, 1), asymptote y = x, f(x) = 1 sans solution, f(x) = 4 deux solutions, clé a, b, c, e. Révision
  Q3 : axe −5, minimum 3, y = x + 5 en +∞ seulement, clé a, b, c. Exemple du centre I(2, 1) recalculé. m9 : figures rendues et regardées,
  « A » et « −3 » séparés, « −1 » hors de la courbe. m10 et m11 laissés tels quels, comme convenu.
- **Corrigé par l'auditeur, `cours.md`, méthode « Racine d'un trinôme »** : la phrase que j'avais proposée en m5 était trop large
  (√(−x² − 1) n'est définie nulle part). Elle dit maintenant : « Si le trinôme a deux racines distinctes […]. Si de plus le coefficient de
  x² est négatif, D est un segment ».
- **Gates, relancés après cette correction** : `content:check`, `content:figures:check`, `content:qa:strict` et `content:tranche` (chapitre
  07) sortent en 0. Clé la plus longue 0 sur 12 ; positions a 2, b 3, c 4, d 3. Trois paires proches à 0,47, relues : savoir-faire
  différents, acceptées.
