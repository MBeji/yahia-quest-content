# Audit à l'aveugle — `english-1ere-sec/15-john-grisham` (leçon 15, John Grisham, pp. 58-61)

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 15, Incertitudes (permutation 14/15),
Appendice (Functions).

## 1. Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) sans regarder `correctOption`.
Mes 23 réponses coïncident avec les 23 clés : **0 clé fausse**. Deux questions ont pourtant une
deuxième option défendable ou douteuse (voir constats 1 et 2).

## 2. Constats

### Constat 1 — MAJOR — `quiz.json`, « Mona finished school and started work last month. Complete: "My cousin Mona ___ a pupil." »

Problème : le distracteur `d` « no longer is » n'est pas franchement faux. « She no longer is a pupil »
se rencontre en anglais réel (emphase) ; un élève qui le choisit peut le défendre, et la question a alors
deux options défendables face à la clé `b` « is no longer ».
Correction : `d` « no longer is » → « is still » (bien construit, mais de sens inverse : Mona a quitté
l'école). Dans l'explication, « "no longer is" puts it on the wrong side of be. » → « "is still" is well
built but says the opposite: nothing has changed, while Mona has left school. ».
**Corrigé et revérifié** : une seule option juste, `b` ; la clé n'est pas la plus longue.

### Constat 2 — MAJOR — `exercices/03-revision.json`, « A classmate says: "Writing is easy: a good writer finishes a novel in a few weeks." Which answer disagrees politely and uses a true fact from the text? »

Problème : le distracteur `c` « I'm afraid I can't agree: as a boy, Grisham was not good enough to play
professional baseball. » remplit les deux critères de l'énoncé, à la lettre : la réponse est polie, elle
exprime un désaccord et le fait est vrai. Seule la pertinence l'écarte, ce que l'énoncé ne demande pas.
Il y a donc deux options défendables (avec la clé `b`).
Correction : `c` → « No, you're completely wrong: Grisham needed three years to finish his first novel. »
(le fait est vrai, mais l'ouverture est impolie). Dans l'explication, la réfutation de l'ancienne `c` →
« and "No, you're completely wrong: …" has the right fact but a rude opening that closes the discussion. ».
**Corrigé et revérifié** : `a` est d'accord, `c` est impolie, `d` avance un fait faux, donc une seule
option juste, `b` ; la clé n'est pas la plus longue (80 caractères contre 83 pour `c`).

### Constat 3 — MINOR — `cours.md`, section « Is writing a gift? », phrases pour donner son avis

Problème : le cours présentait toute la liste de phrases (dont « I'm afraid I can't agree ») comme déjà
connue grâce à « Queen of Soul ». Or la fiche donne CETTE leçon comme source de _I (don't)
think/believe/agree, in my opinion_. « I'm afraid I can't agree » n'est pas dans la fiche : c'est un ajout
du corpus (chapitre 03), qu'on peut garder.
Correction : « The lesson gives you the phrases: _I (don't) think…_, _I (don't) believe…_, _I (don't)
agree._, _In my opinion…_ You can add _I'm afraid I can't agree._, met in "Queen of Soul". »
**Corrigé.**

### Constat 4 — MINOR — mise en forme (`cours.md`, `chapter.json`)

Problème : `npx prettier --check` échouait. Les deux tableaux du cours (« His past / Today » et
« The law / Writing ») étaient mal alignés, et `coursePitfalls` tenait sur une seule ligne.
Correction : `prettier --write` sur le chapitre. Le diff ne touche que la mise en forme. **Corrigé.**

### Constat 5 — MINOR (sans changement) — chevauchement avec `03-queen-of-soul`

`quiz.json`, « A classmate says: "Good readers become good writers." You disagree… », a pour clé une
réplique en « I'm afraid I can't agree », comme `03-queen-of-soul/exercices/01-pratique.json`. Le cadre
diffère pourtant : ici, la réponse doit donner une raison, et le distracteur « I think no » est propre à la
leçon 15. `content:tranche` ne signale aucun gabarit commun. Pas de doublon : je n'ai rien changé.

## 3. Contrôles demandés par le mandat

- **Faits biographiques** : chaque fait du cours, du résumé, de la description et des options a été
  confronté au texte cité par la fiche. Je l'ai fait pour le baseball, le droit, les 70 h par semaine, la
  défense pénale, la fillette de 12 ans, les 3 ans d'écriture, les 28 éditeurs, un roman par an, les six
  films avec Tom Cruise et Julia Roberts, les plus de 60 millions d'exemplaires, les 29 langues, les 47 ans,
  le côté terre-à-terre, Renee et les deux enfants, et la citation « Turning pages… ». **Aucun fait étranger
  à la fiche n'est affirmé** : ni nationalité, ni lieu, ni date, ni autre titre. Les inventions se trouvent
  seulement dans des distracteurs signalés faux (« only writes when a publisher has paid him first »,
  « has stopped writing »), et l'explication les réfute.
- **« 28 millions de livres » → £28 million** : la fiche dit « il gagne aujourd'hui 28 millions de livres
  par an ». Le verbe « gagner » désigne un revenu, donc de l'argent ; les ventes, elles, sont comptées
  ailleurs en « exemplaires » (« plus de 60 millions d'exemplaires vendus »). « Livres » veut donc dire
  livres sterling, et le rendu « £28 million a year » est **fidèle**. Réserve : la fiche paraphrase en
  français un texte anglais, donc le symbole exact du manuel (£) n'est pas transcrit, mais c'est la seule
  lecture cohérente.
- **`coursePitfalls`** : `english.vocab.mot-de-sens-inverse` et
  `english.read.reponse-sans-appui-dans-le-texte` existent bien comme clés de `content/misconceptions.json`
  (sujet `english`, libellés fr/en/ar). Les `misconceptionTag` des options utilisent les deux mêmes clés.
- **Pages et sources** : « 58-61 » correspond au corps du manuel (fiche : p. 58–61). La permutation 14/15
  est présentée comme dans les Incertitudes de la fiche, sans trancher. L'appendice Functions (pp. 126-128,
  agreement / disagreement) est juste. Le contenu de l'encadré still / no longer / no more / any longer /
  any more est fidèle (« still » en questions et affirmatives ; verbe positif + no longer / no more ; verbe
  négatif + any longer / any more). Le conseil « no more : surtout dans les chansons et les poèmes » est un
  commentaire du cours : il n'est pas attribué au manuel.
- **Cours** : 7 sections, donc ≤ 8 notions. Le patron est respecté (patron é35 : 0 en recul). Les
  tableaux, exemples, pièges et le résumé ne se contredisent pas. L'anglais est correct. Rendu Markdown
  vérifié : pas de `> - `, pas de `>` seul, pas de gras sur deux lignes, une ligne vide avant chaque `:::`.
- **Questions** : aucune explication ne renvoie à une option par sa position. Aucun indice de forme (clé
  la plus longue : 0 dans la tranche). Rien n'est testé qui ne soit enseigné dans le cours. Aucun doublon
  still / no longer avec les chapitres frères (07, 11, 13, 14).

## 4. Contrôles automatiques (après corrections)

- `content:check` : vert (136 matières, 40005 questions).
- `content:qa:strict -- --subject english-1ere-sec` : « no suspicious answer keys flagged ».
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 0/183, paires proches 0,
  gabarits 0, patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/15-john-grisham` : vert.

## 5. Verdict

**Conforme après corrections.** 23 questions re-résolues, 0 clé fausse. 2 MAJOR, trouvés et corrigés
(deux options défendables). 3 MINOR : 2 corrigés, 1 sans changement nécessaire. 0 BLOCKER.
