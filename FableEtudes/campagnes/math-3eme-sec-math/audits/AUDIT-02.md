# Audit, chapitre 02 : Continuité (`content/math-3eme-sec-math/02-continuite`)

Auditeur en contexte vierge. Fiche : `parts/02.md` (la fiche commune n'est pas encore assemblée).
Scripts, réponses à l'aveugle et rendus : `/tmp/claude-0/s/076569942386/scratchpad/audit-02/`.

**Bilan : 1 BLOCKER, 4 MAJOR, 11 MINOR. Clés fausses : 0 sur 30, mais un distracteur vrai (défi Q4). Verdict : à corriger avant
livraison** (corrections locales, toutes rédigées ci-dessous).

## Contrôles faits

- **Re-résolution à l'aveugle** : 30 questions sur 30, énoncés extraits sans clé ni explication ; 30 réponses identiques aux clés.
  Dichotomie du boss, nombre de pas, exemples de dichotomie du cours et `h` du défi Q4 recalculés par script ; le reste à la main.
- **Forme** : `content:tranche` donne 0 clé strictement la plus longue sur 17, clés a 4, b 4, c 4, d 5, aucune paire proche.
- **Cours** : exemples et `::: verifie` recalculés, tous justes ; 8 notions ; constats m1 à m6.
- **Figures** : les 4 SVG rendues avec Chromium et regardées ; coordonnées, échelles et légendes justes, clé non révélée. Constat m7.
- **Fidélité** : ni limite, ni « valeurs intermédiaires », ni unicité par monotonie, ni composée v∘u nommée. Constat m8.
- **Doublons** : énoncés lus et comparés au chapitre 01, à `math-bac-math/01-continuite-limites` (tous les exercices) et aux chapitres
  12 et 13 de 2ᵉ (filtre par mots-clés). Les autres chapitres de ces deux sujets n'ont pas été comparés.
- **Gates** : `content:check` et `content:figures:check` verts, `content:qa:strict` sans ligne sur ce sujet.

## BLOCKER

**B1. `exercices/04-defi.json` Q4 : le distracteur d est vrai.** h(x) = 4√x − x² − 1 est donnée par sa formule. Elle croît sur [0 ; 1],
décroît sur [1 ; 4], et s'annule exactement deux fois (≈ 0,063 et ≈ 2,23). « Elle admet exactement deux solutions, pas plus » est donc
vrai, et l'élève qui trace la courbe est compté faux.
- option d : `Elle admet une solution avant 1, mais aucune après` ; retirer son `misconceptionTag`. La clé b reste plus courte.
- explication : « h(0) < 0 < h(1) : au moins une solution dans [0 ; 1]. h(4) < 0 < h(1) : au moins une dans [1 ; 4]. Comme h(1) ≠ 0,
  elles sont distinctes. Que h(0) et h(4) aient le même signe n'interdit rien. »

## MAJOR

**M1. `quiz.json` Q5 : question du Bac re-chiffrée.** `math-bac-math/01-continuite-limites/exercices/04-defi.json` Q2 pose la même
question (g(0) = 3, g(4) = −1) avec les mêmes quatre idées : au moins une, exactement une, valeur hors des images, monotonie. Remplacer :
- énoncé : « On sait que f(2) = −1 et f(6) = 4. Quelle information supplémentaire suffit à garantir une solution de f(x) = 0 dans
  [2 ; 6] ? »
- a `f est définie sur [2 ; 6]` (étiquette `math.ana.continuite-confondue-avec-definie`) ; b `f est croissante sur [2 ; 6]` ;
  c `f est continue sur [2 ; 6]` ; d `f est continue à droite en 2` ; clé **c**, difficulté 2
- explication : « 0 est entre f(2) = −1 et f(6) = 4. Si f est continue sur [2 ; 6], le théorème donne au moins une solution. Une fonction
  seulement définie, ou même croissante, peut sauter de −1 à 4 sans passer par 0. »

**M2. `exercices/01-pratique.json` Q3 : question du Bac re-chiffrée, et tâche rejouée dans le chapitre.** Même tâche que l'épisode 1 de
`math-bac-math/01-continuite-limites/exercices/06-histoire-le-pont-de-la-continuite.json` (2x² + m / 5x − 1), et que le défi Q2.
Garder le défi Q2 et remplacer celle-ci par une `multi`, difficulté 1 :
- énoncé : « Coche toutes les fonctions continues en 3. »
- a `f(x) = x + 2 si x < 3, et f(x) = 2x − 1 si x ≥ 3` ; b `f(x) = x² si x ≤ 3, et f(x) = 3x si x > 3` ;
  c `f(x) = 4 − x si x < 3, et f(x) = x − 1 si x ≥ 3` ; d `f(x) = 6/x si x ≤ 3, et f(x) = x + 1 si x > 3` ; clés **a, b**
- explication : « On compare les valeurs des deux expressions en 3 : 5 et 5, puis 9 et 9, donc les deux côtés se raccordent. Pour
  4 − x et x − 1, on trouve 1 et 2 ; pour 6/x et x + 1, on trouve 2 et 4 : la courbe saute. »

**M3. `exercices/02-boss.json` Q1 : rappel coté 3, et explication par rang.** Le « Piège classique » du cours donne déjà f = 1 puis −1 ;
la clé est la même fonction avec 2 et −2. De plus l'explication dit « la première », « la deuxième », « les deux dernières », alors que
le moteur mélange les options. Remplacer par une `numeric`, difficulté 3 :
- énoncé : « f(x) = x + 1 si x ≤ 2, et f(x) = 2x + m si x > 2. Pour quelle valeur de m la fonction |f| est-elle continue en 2 alors que
  f ne l'est pas ? » ; `value` : **−7**
- explication : « f(2) = 3 et, à droite, 2x + m s'approche de 4 + m. |f| est continue en 2 si |4 + m| = 3, donc m = −1 ou m = −7. Avec
  m = −1, f est continue en 2. Avec m = −7, f saute de 3 à −3 : m = −7. »

**M4. `exercices/03-revision.json` Q5 : rejoue un piège du cours.** Même fonction 1/x, même intervalle [−1 ; 1], même réponse que le
« Piège classique » de la section « Continuité sur un intervalle ». Le piège « même signe », lui, n'est l'objet principal d'aucune
question. Remplacer, difficulté 2 :
- énoncé : « f est continue sur [0 ; 4], avec f(0) = 2 et f(4) = 5. Que peut-on dire de l'équation f(x) = 0 dans [0 ; 4] ? »
- a `Elle n'a aucune solution, car 2 et 5 sont positifs` (étiquette `math.ana.meme-signe-aucune-solution`) ;
  b `Elle a au moins une solution, car f est continue` ; c `On ne peut rien conclure de ces seules données` ;
  d `Elle a exactement une solution, entre 0 et 4` ; clé **c**
- explication : « 0 n'est pas entre 2 et 5 : le théorème ne dit rien. La courbe peut rester au-dessus de l'axe, ou descendre sous l'axe
  puis remonter : les deux cas sont possibles. »

## MINOR

**m1. `cours.md`, « Équations f(x) = k », exemple, étape 4.** Les intervalles se touchent en −1 et en 0 : trois solutions distinctes
demandent un mot. Écrire : « 4. −1 et 0 ne sont pas solutions : les trois solutions trouvées sont distinctes. Un polynôme de degré 3 en a
au plus trois : il y en a exactement trois. »

**m2. `cours.md`, « Encadrer une solution » : hypothèses absentes.** La méthode ne dit pas d'où l'on part. Commencer par : « f est
continue sur [a ; b], et f(a) et f(b) sont de signes contraires. » Pour le balayage, donner un cas chiffré, puisque la révision Q6 le
teste : « Pour x³ + x − 3, f(1,2) = −0,072 et f(1,3) = 0,497 : 1,2 approche α à 0,1 près par défaut, et 1,3 par excès. »

**m3. `cours.md` : partie entière jamais citée, alors que trois questions l'utilisent** (quiz Q4, révision Q2, défi Q3). Elle est
enseignée au chapitre 1, et le manuel l'étudie ici (p.27). Après l'exemple de la section « à droite et à gauche », ajouter : « La partie
entière E saute à chaque entier. Près de 2, E(x) = 2 pour 2 ≤ x < 3, mais E(x) = 1 pour 1 ≤ x < 2 : E est continue à droite en 2, et pas
à gauche. »

**m4. `cours.md`, « Continuité en un réel » : moitié de l'encadré p.24 oubliée.** Seul le saut est dit. Ajouter avant la figure : « Un
tracé sans saut sur un intervalle ouvert I indique que f est continue en tout réel de I. »

**m5. `cours.md`, « Image d'un intervalle » : bornes ouvertes non montrées**, alors que le boss Q3 et le défi Q5 les testent. Ajouter à
l'exemple : « Sur ]−1 ; 2], −1 n'est plus l'image de la borne, mais elle est encore atteinte en 1 : l'image reste [−2 ; 2]. »

**m6. Phrases obscures.** `cours.md`, retenir de « Continuité sur un intervalle » : remplacer « droite à gauche de l'intervalle, gauche à
droite » par « à droite en la borne inférieure, à gauche en la borne supérieure ». `resume.md` : remplacer « Même signe des deux côtés
de k : on ne peut rien dire » par « Si k n'est pas entre f(a) et f(b), on ne peut rien dire ».

**m7. Figures du cours : étiquettes qui coupent la courbe** (halo blanc). Positions essayées au rendu, courbe dégagée :
- parabole x² − 2 : `−2` de l'axe vertical, passer de (140 ; 188) à **(162 ; 200)** ; `−1`, de (108 ; 134) à **(108 ; 113)** ;
- x³ − 3x − 1 : `O`, de (141 ; 134) à **(160 ; 134)**.

**m8. `exercices/01-pratique.json` Q5 : « est un intervalle [m ; M] ».** C'est la forme du théorème que la fiche classe ⛔. Écrire :
« Soit f(x) = x² + 1. Quelle est la plus petite valeur prise par f sur [−2 ; 3] ? » ; clé inchangée (1). Dans l'explication, supprimer
« , donc m = 1 ».

**m9. `exercices/01-pratique.json` Q6 : trop proche du `::: verifie`** (x³ + 2x − 7, déjà [1 ; 2]). Prendre f(x) = x³ + x − 12 ; clé **b**,
[2 ; 3] ; explication : « f(2) = −2 et f(3) = 18 : 0 est entre ces deux valeurs, donc une solution est dans [2 ; 3]. Sur les trois autres
intervalles, les images aux bornes ont le même signe. »

**m10. `exercices/02-boss.json` Q4 : option b absurde** (deux intervalles qui se recouvrent) **et énoncé lourd.** Énoncé : « Soit
f(x) = √((x − 1)/(x + 2)). Quel est l'ensemble de définition de f, sur les intervalles duquel elle est continue ? » ; option b :
`]−2 ; 1]` (signe du quotient inversé). Boss Q6, option d : écrire `Pour tout x où g est définie, on a g(x) > 3`.

**m11. Notation des intervalles, à arbitrer pour tout le sujet.** Ce chapitre écrit [a ; b], le chapitre 1 et le manuel [a, b]. Le
point-virgule évite l'ambiguïté avec la virgule décimale (]−2,5 ; 3,5[), mais les deux chapitres doivent s'accorder.

## Contre-vérification (après les corrections de l'auteur)

Les 11 questions réécrites ou retouchées (quiz Q5 ; pratique Q3 à Q6 ; boss Q1, Q2, Q4, Q6 ; révision Q5 ; défi Q4)
ont été re-résolues avant lecture des clés : **11 clés justes sur 11**, distracteurs tous faux, explications justes.

- **B1, défi Q4** : LEVÉ. L'option d est fausse (une solution ≈ 2,23 après 1) et ne porte plus d'étiquette ; b est la seule vraie.
- **M1, quiz Q5** : LEVÉ. Clé c.
- **M2, pratique Q3** : LEVÉ. Clés a (5 et 5) et b (9 et 9) ; c change (2x et x + 4 : 6 et 7) et reste fausse, comme d (2 et 4).
- **M3, boss Q1** : LEVÉ. Clé −7, aucune option citée par son rang.
- **M4, révision Q5** : LEVÉ. Clé c.
- **m1 à m6, cours et résumé** : LEVÉS. Ajouts relus et recalculés (f(1,2) = −0,072 ; f(1,3) = 0,497).
- **m7, figures** : LEVÉ. Les 4 SVG rendues de nouveau : plus aucune étiquette sur la courbe.
- **m8, pratique Q5** : LEVÉ. Clé 1.
- **m9, pratique Q6** : LEVÉ. Clé b.
- **m10, boss Q4 et Q6** : LEVÉS. Clés c et b.
- **m11, notation** : LEVÉ. Intervalles à virgule partout, « ; » seulement avec une borne décimale. **Corrigé par l'auditeur** :
  révision Q3 écrivait encore les ensembles ℝ ∖ {1 ; 3} ; ils passent à ℝ ∖ {1, 3}, comme au chapitre 01 (options et explication).
- **Question neuve, pratique Q4** (associer au résultat qui traite la dernière opération) : CONFORME, une seule association possible.
- **Question neuve, boss Q2** (raccord de x² et 2x + 3) : CONFORME. c² = 2c + 3 donne −1 et 3, clé 3.

- **Paires proches signalées par `content:tranche`**, à garder : boss Q1 ↔ défi Q2 (0,46), même forme d'énoncé, mais le boss demande de
  trier deux valeurs selon |f| et f. Deux paires touchent les chapitres 03 et 04 (quiz Q1 ↔ ch. 04 quiz Q3, 0,51 ; défi Q2 ↔ ch. 03
  boss Q4, 0,45) : non jugées ici, à trancher par leurs auditeurs.

**Verdict : chapitre 02 CONFORME, livrable.** `content:check`, `content:qa:strict` et `content:figures:check` sans défaut sur ce
chapitre (l'erreur et l'avertissement de `qa:strict` visent les chapitres 03 et 04) ; clé la plus longue sous le plafond.
