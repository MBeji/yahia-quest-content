# Audit à l'aveugle — `english-1ere-sec/29-a-narrow-escape`

Date : 2026-12-12 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon **29. A narrow escape** (p. 104–106),
vocabulaire officiel L29, Grammar summary rubriques 4 et 16, Incertitudes (pas de tapescript).

## 1. Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6), sans regarder `correctOption`.
**23/23 concordent avec la clé ; 0 clé fausse, 0 question à deux réponses défendables.**

Clé strictement la plus longue : 0/5 (quiz), 0/6, 0/6, 0/6 — aucune fuite de longueur.
Doublons cherchés dans les 28 chapitres frères (drown, rolled over, might to be, between the boxes,
into the box, overtook…) : aucun (seul `09` emploie _overtook_, dans une question de compréhension
sans rapport).

## 2. Figures SVG (7 : 4 dans le cours, 3 dans les exercices)

Toutes ont un `viewBox`, une encre sombre (`#1f2937`), aucun texte hors cadre.

- Cours, spidergram THE EVENT : quatre jambes = les quatre rubriques de l'Activity 2.2 de la fiche,
  libellés exacts ; « Place where it occurred » (9 px) tient dans sa boîte de 128 px. Juste.
- Cours, frise « was driving / overtook » : barre longue + flèche rouge qui la coupe ; cohérent avec
  le texte. Juste.
- Cours, prépositions de lieu : in (boîte ouverte, balle dedans), on (balle posée), under (sous la
  table), over (au-dessus, écart visible), behind (balle à moitié cachée), between (entre deux
  boîtes) justes ; **in front of** : voir constat F-1.
- Cours, prépositions de mouvement : into (flèche qui finit dans la boîte), out of (flèche qui sort),
  from A to B. Justes et lisibles.
- Pratique « Where is the red ball? » (**between**) : balle (50–70) entre deux boîtes (10–40 et
  80–110), sans recouvrement : seule « between » est vraie. Juste.
- Boss « into » : la flèche part de la balle dehors et finit dans la boîte ouverte. Juste — mais
  l'énoncé dit la réponse, voir Q-2.
- Révision « The smoke is ___ the car » (**over**) : fumée y 6–31, toit y 44 : au-dessus, sans
  contact ; ni on, ni under, ni in front of ne sont vrais. Juste.

## 3. Constats

### MAJOR

- **M-1 · `cours.md`, section « The words of the accident » — vocabulaire attribué à
  l'enregistrement sans appui.** « The six words of Activity 1 come back in the story, with others of
  the same scene: to roll, to drown, exhausted. » La fiche ne range _roll, drown, exhausted_ que dans
  la liste de vocabulaire L29 (colonne VOCABULARY du Book map) ; seul _roll_ est appuyé par
  l'Activity 2.4 (« tourner et retourner plusieurs fois »). Rien ne dit que _drown_ et _exhausted_
  sont dans l'enregistrement (absent, pas de tapescript). Correction : « The book's word list for this
  lesson adds three words of the same scene: to roll, to drown, exhausted. » **Corrigé et revérifié.**
- **M-2 · `cours.md`, même section — fausse citation du manuel.** « for example "to turn over and over
  several times" » : formulation anglaise entre guillemets, alors que la fiche ne donne qu'une
  paraphrase française (« tourner et retourner plusieurs fois »). Correction : retirer les guillemets
  et présenter la définition comme une paraphrase (« a word that means to turn over and over several
  times »). **Corrigé et revérifié.**
- **Q-1 · `exercices/01-pratique.json`, « Complete with an expression of uncertainty: "The text is ___
  about a road accident." »** — _must_ et _might_ sont éliminés d'emblée par la grammaire (« is must »,
  « is might ») : deux distracteurs absurdes, et _must_ ne teste plus la confusion qu'il étiquette.
  Correction (2ᵉ version) : la première réécriture (_is probably / must be / is certainly / might is_)
  faisait une paire proche du quiz « Which sentence gives a guess correctly… » (Jaccard 0,48, signalée
  par `content:tranche`). Version retenue : « You have not heard the text yet. Which sentence reports
  your guess with an expression of uncertainty? », options _The text is certainly… / The text is
  about… / The text is probably… (clé) / I'm sure that the text is about…_ ; explication réécrite.
  **Corrigé et revérifié** : re-résolue à l'aveugle → _probably_, seule clé ; clé non la plus longue ;
  plus de paire proche.
- **Q-2 · `exercices/02-boss.json`, « The arrow in the drawing shows the movement of the ball, from
  outside to inside. Which sentence describes the drawing? »** — l'énoncé donne la définition de
  _into_ : la figure ne sert plus à rien. Correction : « The arrow in the drawing shows where the ball
  goes. Which sentence describes the drawing? » **Corrigé et revérifié** : re-résolue sur
  la figure seule → _into_ (la pointe de flèche finit dans la boîte), seule clé.
- **Q-3 · `exercices/02-boss.json`, « In "Job Hunting", to fire someone meant … what does fire mean,
  and why? »** — le distracteur « flames, because in English fire is always a noun and never a verb »
  est contredit par la prémisse de l'énoncé (fire était un verbe dans Job Hunting) : éliminé à vue.
  Correction : « flames, because brave tells you that someone fought a fire » (bon sens, mauvaise
  raison : brave seul ne choisit pas) ; explication mise à jour. **Corrigé et revérifié** : re-résolue →
  clé inchangée (flames + les autres mots), le nouveau distracteur n'est pas défendable.

### MINOR

- **m-1 · `cours.md`, section « Saying a guess you are not sure of »** — « asks you to report your
  guess to the class "using different expressions of uncertainty" » : seule l'étiquette _expressions
  of uncertainty_ est en anglais dans la fiche ; « using different » est une traduction mise entre
  guillemets. Correction : guillemets réduits à « expressions of uncertainty » (et la reprise de l'exemple : « what Activity 1
  means by different "expressions of uncertainty" »). **Corrigé et revérifié.**
- **m-2 · `cours.md`, piège _drown_** — « in French or in Arabic the same verb can say "was drowning"
  and "drowned" » : l'anglais aussi emploie le même verbe pour les deux ; l'argument n'explique pas
  l'erreur. Correction : l'erreur vient de prendre _drowned_ pour « était en danger dans l'eau ». **Corrigé et revérifié.**
- **m-3 · `quiz.json`, « After it hit a wall, the car turned over and over several times. Which
  sentence says this… »** — la clé dit « rolled over twice » : _twice_ ne rend pas _several times_.
  Correction : énoncé « …the car turned over and over, two times. » **Corrigé et revérifié** : → _rolled over
  twice_, seule clé.
- **m-4 · `exercices/03-revision.json`, « A boy fell into a river… Which sentence tells this
  correctly? »** — deux distracteurs synonymes (« He drowned in the river. » / « He was brave and
  drowned in the river. ») fautifs pour la même raison. Correction : le second devient « He drowned,
  but the fisherman saved him. » (la confusion même du piège du cours), explication réécrite. **Corrigé et revérifié** :
  → _He nearly drowned_, seule clé ; clé non la plus longue.
- **F-1 · `cours.md`, figure des prépositions de lieu, case _in front of_** — la balle est entièrement
  dans le contour de la boîte : elle peut se lire comme _in_. Correction : balle descendue
  (cy 72 → 80, cx 270 → 264) pour qu'elle déborde du bord inférieur et le cache ; étiquette (y 102) toujours libre.
  **Corrigé et revérifié.**

### Laissé (observations, pas de correction)

- `cours.md` intro : l'Activity 5 de la fiche renvoie à « la leçon 12 (modèle du cinquain) » ; le
  modèle WRITERS est en L13 « A diary ». Le cours dit « the five-line poem you wrote in "A Diary" »,
  ce qui est vrai (fiche L13 Activity 4) et n'attribue pas le renvoi au manuel. Rien à corriger ; le
  numéro « 12 » imprimé reste une question de numérotation que seul le manuel papier tranche.
- `03-revision.json`, « Activity 1 also asks for five other words… » : la clé (crash, driver, flames,
  rescue, hospital) est voisine de la liste de l'exemple du cours ; acceptable en révision.
- `02-boss.json`, « which part of the report is the longest, and why? » : la clé reprend la phrase du
  cours ; c'est une question de rappel, pas un `::: verifie` rejoué.

## 4. Fidélité à la fiche

Personnages (Victoria, Kevin), Activities 1 à 5, rubriques du spidergram, adjectifs de
l'Activity 2.5, consigne du rapport de 10 lignes, pages 104–106 et `sources[]` : conformes. Le cours
ne raconte pas l'enregistrement et s'appuie sur une histoire d'exemple signalée comme telle. Après
M-1 et M-2, plus rien n'est attribué au manuel sans appui.

## 5. Contrôles relancés (depuis `/home/user/engine`, après corrections)

- `content:check` : ✓ 136 matières, 0 erreur.
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓ figures OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0 sur ce
  chapitre (2/184 sur la tranche, toutes deux en `23`) ; paires proches 0 (après la 2ᵉ réécriture de
  Q-1) ; patron de notion : 0 en recul.
- `npx prettier --check` sur le chapitre (chemin absolu) : ✓.

## Bilan

23 questions re-résolues, 0 clé fausse. BLOCKER 0 · MAJOR 5 (5 corrigés) · MINOR 5 (5 corrigés) ;
3 observations laissées. **Verdict : conforme après corrections.**
