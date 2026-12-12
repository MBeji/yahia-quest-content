# Audit à l'aveugle — `english-1ere-sec/34-social-problems`

Date : 2026-12-12 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 34 (p. 120–121), Vocabulaire officiel,
Bornes de scope, Incertitudes.

## 1. Re-résolution à l'aveugle

23 questions re-résolues sans regarder `correctOption` (quiz 5, pratique 6, boss 6, révision 6) :
23/23 concordent avec la clé. Aucune clé fausse, aucune question à deux options défendables.

## 2. Constats

### MAJOR-1 — ton : « being overweight » rangé comme « the least serious » (3 endroits)

- Fichiers : `quiz.json` (« Your partner thinks that being overweight does less harm than every
  other problem of the list… »), `exercices/03-revision.json` (« Which sentence ranks two problems on
  two scales correctly? », 4 options + explication), `cours.md` (piège de la section « Ranking the
  problems »).
- Problème : le même problème de santé, le seul qui touche au corps de l'élève, est trois fois
  présenté comme le moins grave, sans marque d'opinion dans le cours. Cela banalise une question de
  santé et vise un groupe d'élèves qui peut s'y reconnaître ; répété, cela se lit comme la position du
  cours, non comme celle d'un camarade.
- Correction : exemple remplacé par **overpopulation** (problème collectif, sans personne visée) et
  cadré comme une opinion : piège du cours « _In my opinion, overpopulation is the least serious
  problem of the list._ » ; quiz « Your partner thinks that overpopulation does less harm… » ;
  révision « Your partner gives an opinion on two scales. Which sentence ranks the two problems
  correctly? ». **Corrigé et revérifié** (quiz → « the least », révision → la phrase en « the most
  widespread … the least serious » ; une seule option juste dans chaque cas).

### MINOR-1 — « the hardest » alors que le cours enseigne « the most difficult / the least easy »

- Fichier : `exercices/01-pratique.json`, « Your partner thinks that overpopulation is at the bottom
  of the "easy to solve" scale… ».
- Problème : la clé « the hardest » est un anglais juste et suit la règle du cours (adjectif court
  → -est ; vue en leçon 21 « Learning Languages »), mais le cours de la leçon ne la nomme pas pour le
  bas de l'échelle « easy » : il donne « the most difficult » ou « the least easy ».
- Correction : options alignées sur le cours — clé « the most difficult problem to solve »,
  distracteurs « the easiest » (sens inverse), « a more difficult » (comparatif), « the most
  difficultest » (double marque) ; explication réécrite. Dans le cours, le cas limite ajoute que
  « the hardest to solve » (vu en « Learning Languages ») dit la même chose. **Corrigé et revérifié**
  (une seule option juste ; la clé n'est pas la plus longue).

### MINOR-2 — `chapter.json` : familles de mots attribuées à la grille

- Problème : « the word families behind the word grid (… helpless and helplessness, poor and
  poverty, violent and violence) » laisse croire que ces mots sont dans la grille ; la fiche n'atteste
  que _hunger, strength, strong_ (les 9 autres restent à identifier).
- Correction : « the word families of the theme, starting from hunger, strength and strong, three of
  the twelve words of the word grid (…) ». **Corrigé.**

### MINOR-3 — définition de _helpless_ citée en partie (laissé)

- Fichier : `cours.md`, section « Pity, compassion, helplessness ».
- Le cours cite « you are unable to do anything useful » et « for example because you are very
  weak », en omettant « or unable to protect » de la définition imprimée. Les deux morceaux sont
  littéraux et l'omission ne change pas le sens enseigné ; la coquille « if your are » n'est pas
  reprise (choix acceptable, signalée dans la fiche). **Laissé.**

## 3. Points vérifiés sans constat

- **Récit à écouter (pas de tapescript)** : rien n'en est inventé. Le cours le dit explicitement, ne
  remplit pas le blanc de l'introduction, ne décrit ni la mère ni l'enfant (seulement ce que
  demandent les questions 2.4) ; « drought » vient de l'Activity 2.5 (« victims of the drought »),
  attesté par la fiche. La pratique du tableau se fait sur un texte d'exemple (Nour, overpopulation)
  annoncé comme écrit pour le cours, et sans sécheresse. Aucune question n'interroge le contenu du
  récit.
- **Ton** : les problèmes sont nommés par « ce qui manque », jamais par les personnes qui les vivent
  (le cours le dit) ; _youth problems_ défini comme les difficultés que rencontrent les jeunes, le
  sens « problèmes causés par les jeunes » n'est qu'un distracteur expliqué ; _being overweight_
  décrit comme un risque de santé, sans jugement. Aucune autre formulation stigmatisante.
- **Fidélité** : liste des 6 problèmes, modèles d'opinion, introduction, tableau à 4 rubriques,
  7 sentiments, deux définitions (_compassion_ citée exactement), 12 mots de la grille, pages
  120–121, `sources[]` : conformes à la fiche.
- **Rendu Markdown** : pas de `> - `, pas de `>` seul ; 8 notions (≤ 8).
- **Doublons** : aucun prompt partagé avec les autres chapitres de la matière.

## 4. Bilan

- Questions re-résolues : 23 ; clés fausses : 0.
- BLOCKER 0 · MAJOR 1 (corrigé) · MINOR 3 (2 corrigés, 1 laissé).
- Verdict : **conforme après corrections**.
- Contrôles relancés : `content:check` ✓ ; `content:qa:strict --subject english-1ere-sec` ✓ (aucune
  clé suspecte) ; `content:figures:check` ✓ ; `content:tranche --changed --fresh --strict-lessons`
  ✓ (clé la plus longue 0/230, paires proches 0) ; Prettier ✓.
