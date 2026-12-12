# Audit à l'aveugle — `english-1ere-sec/17-tips-to-keep-your-blood-healthy`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Leçon 17, _Tips to keep your blood healthy_, manuel 241104P00 pp. 64-67.

Source de vérité : fiche `programmes-officiels/programme/1ere-sec/anglais.md`, ligne `**17. `, Bornes de scope, Incertitudes, Vocabulaire officiel, appendice.

## Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) sans regarder `correctOption`.
Mes 23 réponses coïncident avec les clés : **0 clé fausse**, aucune question à deux réponses défendables
au sens strict. Aucune bonne réponse ne porte de `misconceptionTag`. Les 4 tags employés
(`english.verb.auxiliaire-mal-accorde`, `english.modal.to-en-trop`, `english.verb.imperatif-mal-forme`,
`english.pron.sujet-apres-verbe-ou-preposition`) et les 3 `coursePitfalls` existent dans
`content/misconceptions.json`.

Indice de longueur : aucune clé strictement la plus longue (0/23). Aucune explication ne cite une option
par son rang. Aucun doublon de question avec les chapitres 01-16 (similarité max 0,8 sur un énoncé
générique « Which of these sentences… », notion différente).

## Exactitude médicale et bornes de la leçon

Faits vérifiés contre la fiche et contre les connaissances établies :

- groupes A, B, AB, O + rhésus positif/négatif ; O rhésus négatif donnable à tous (fait du manuel,
  médicalement exact pour les globules rouges) ; O positif **non** universel : juste ;
- globules rouges congelés pour garder un stock des groupes **rares** : juste ;
- donneurs africains et afro-caribéens nécessaires pour la drépanocytose (_sickle-cell disorders_) : fait du manuel ;
- sang testé avant de devenir donneur : fait du manuel ;
- viande rouge et foie = fer ; vitamine C qui favorise l'absorption du fer ; aliments enrichis pour la B12
  des végétariens ; escaliers qui stimulent la circulation ; éviter de fumer : conformes à la fiche
  (Activity 2) et exacts ;
- BLOOD FACTS (1,8 million de donneurs, 6 % de la population éligible, 2,4 millions de pintes, 35 jours) :
  conformes à la fiche.

Aucun fait médical ne dépasse la leçon (pas d'antigènes, pas de compatibilité détaillée, pas de chiffres
inventés). Les phrases d'entraînement inventées (_Doctors must test every bag of blood_, _The nurse tested
my blood_) ne sont pas attribuées au manuel.

Note (non défaut) : la fiche transcrit « A, B, AB and 0 » / « Type 0 » (chiffre zéro, coquille ou
artefact d'extraction) ; le cours cite avec la lettre **O**, seule graphie correcte du groupe sanguin. Rien à changer.

## Constats

Aucun BLOCKER, aucun MAJOR. Cinq MINOR, tous corrigés.

### MINOR 1 — `quiz.json`, « Which explanation goes with the word a biologist? »

Problème : le distracteur « someone who puts things into groups » est à moitié défendable dans ce chapitre,
où le cours écrit lui-même _Biologists classify blood groups into A, B, AB and O_ et où l'affirmation du
manuel fait diviser le sang en groupes par des biologistes. Un élève qui raisonne sur le texte peut
hésiter.

Correction : distracteur remplacé par « someone who looks after patients in hospital » (une infirmière,
proche du thème mais sans lien avec « study living things »), explication réécrite en conséquence.
**Corrigé et revérifié** : re-résolue à l'aveugle, clé « someone who studies living things », seule défendable.

### MINOR 2 — `exercices/03-revision.json`, « According to the box, which donors are needed to help people with sickle-cell disorders? »

Problème : la question rejoue le même fait que la première question de la pratique (« English blood banks
need only white donors », clé « False: African and Afro-Caribbean donors are needed. »), dont la clé
donne mot pour mot la réponse attendue ici.

Correction : question réécrite sur l'autre moitié de la ligne, le but : « According to the box, why are
African and Afro-Caribbean donors needed? », clé « to help people with sickle-cell disorders », trois
distracteurs tirés chacun d'une autre ligne de l'encadré (stock des groupes rares, sang pour tous les
patients, test des futurs donneurs), longueurs homogènes (clé 42, plus long distracteur 44).
**Corrigé et revérifié** : re-résolue à l'aveugle, une seule réponse défendable ; la question de la
pratique ne la dévoile plus.

### MINOR 3 — `exercices/01-pratique.json`, « A fact of the BLOOD FACTS box, in the active: "Blood banks can keep red cells for 35 days." »

Problème : la formulation laisse croire que l'encadré du manuel contient cette phrase active ; la fiche
ne donne que le fait (sang total et globules rouges conservés 35 jours), pas cette phrase ni l'agent
« blood banks ».

Correction : « …, rewritten in the active: … ». **Corrigé et revérifié** (clé inchangée, « Red cells can be kept for 35 days. »).

### MINOR 4 — `cours.md`, section « The words of the box »

Problème : « The book gives you five words of the box » ; or _a biologist_ et _to donate_ ne sont pas
dans l'encadré (biologist vient d'une affirmation de l'activité 1, l'encadré dit _donors_).

Correction : « five words linked to the box ». **Corrigé et revérifié.**

### MINOR 5 — `cours.md`, `::: retenir` de « No object, no passive »

Problème : « be, become, happen, arrive, live, die always stay active » énonce en absolu une règle que
la propriété donne correctement (sans objet → pas de passif).

Correction : « … take no object, so they stay active. » **Corrigé et revérifié.**

## Points relus sans défaut

- Cours : 8 notions (limite respectée), patron de notion respecté (tranche : 0 en recul), aucun `> - `,
  aucun `>` seul, ligne vide entre tableaux et blocs `:::`, anglais correct, aucune contradiction entre
  tableaux, exemples, pièges, `verifie`, mur des pièges et résumé.
- Tout ce qui est testé est enseigné (passif simple, passif modal, verbes sans objet dont _become_,
  _avoid_ + -ing, impératif, acrostiche sur le modèle de la leçon 8).
- Fidélité : la leçon 10 a bien fait passer du passif à l'actif (fiche, activité 8) ; questions au
  professeur de biologie, mots à deviner, acrostiche DONORS, faits BLOOD FACTS : conformes. Pages 64-67
  et `sources[]` justes, code manuel 241104P00 identique aux chapitres frères.
- Incertitude non bloquante : la fiche résume en français le dernier conseil (« éviter de fumer ») ;
  la forme anglaise exacte du manuel (_Avoid smoking_ ou _Don't smoke_) n'est pas attestée. Le cours
  et la question de pratique « Which sentence gives the last tip of the text correctly? » restent justes
  dans les deux cas (_Avoid smoking._ est une formulation correcte du conseil).

## Contrôles (depuis `/home/user/engine`)

- `content:check` : 0 erreur (english-1ere-sec : 17 chapitres, 51 exercices, 306 questions).
- `content:qa:strict -- --subject english-1ere-sec` : aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0/183,
  paires proches 0, candidats gabarit 0, patron de notion 0 en recul.
- `npx prettier --check` sur le chapitre : conforme après `--write` (alignement de deux tableaux de
  `cours.md` et saut de ligne final de `01-pratique.json`, défauts antérieurs à l'audit).

## Verdict

**Conforme après corrections** (0 BLOCKER, 0 MAJOR, 5 MINOR corrigés). Rien ne demande l'arbitrage du propriétaire.
