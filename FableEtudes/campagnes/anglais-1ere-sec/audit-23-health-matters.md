# Audit à l'aveugle — `english-1ere-sec/23-health-matters`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Brief : `briefs/auditor.md`

Note : l'auteur a été interrompu avant ses propres contrôles ; complétude (patron de notion,
résumé, chapter.json, coursePitfalls, Prettier) vérifiée en plus.

## Constats

### Re-résolution à l'aveugle

23 questions (quiz 5, pratique 6, boss 6, révision 6) re-résolues avant lecture de `correctOption` :
**23/23 concordantes, 0 clé fausse, 0 question à double réponse.**

### BLOCKER

Aucun.

### MAJOR

1. **cours.md, § « The doctor's answers: will and need », ancre** — « Four of the six answers have
   'll or will » est faux : cinq des six réponses du manuel portent _will_ (_We'll put in plaster_,
   _I'll listen…_, _These cough drops will help_, et les DEUX _You'll need…_) ; seule _Rub a little
   cream…_ n'en a pas. Correction : « Five of the six answers… and the two _You'll need..._ Only
   _Rub a little cream before you go to bed._ has none. » — **corrigé et revérifié**.
2. **cours.md, § « One 's, three jobs » (méthode, exemple, retenir) + resume.md** — règle énoncée en
   absolu à tort : « a past participle → has ». Un participe passé sans complément suit souvent _is_
   (adjectif ou passif : _Her leg's broken._ = is ; le chapitre enseigne lui-même le passif _to be
   taken_). Correction : « got, been, ou participe passé + ce qui a été fait/attrapé (_broken her
   leg_, _caught a cold_) → has », cas limite ajouté (_Her leg's broken._ = is), « noun group → is »
   précisé en « _a / an_ + noun → is » (évite la confusion avec le 's du possesseur) ; résumé aligné ;
   explication du quiz « Read: "Karim's caught a bad cold." » ajustée (« followed by what Karim
   caught »). — **corrigé et revérifié** (les trois items sur 's restent justes avec la règle
   précisée).
3. **exercices/02-boss.json « A patient says: "He's had a bad cough for days." … » ↔
   exercices/03-revision.json « Which answer of the doctor in the book is a prediction about a
   treatment? »** — doublon de fait (paire proche Jaccard 0,46) : même clé _These cough drops will
   help._ et 3 options sur 4 communes. Révision réécrite (clé `a` conservée) : « Which answer of the
   doctor in the book says what is necessary, not what the doctor decides, offers or predicts? » →
   _You'll need some injections before you go._ ; distracteurs _We'll put in plaster._ (décision),
   _I'll listen to your chest…_ (offre), _These cough drops will help._ (prédiction), tagués
   `english.func.fonction-mal-identifiee` ; explication réécrite. — **corrigé et revérifié**
   (re-résolu à l'aveugle : une seule réponse, la clé ; clé non la plus longue ; paires proches 0).
4. **Piège « choosing a saying for one of its words » (§ « Where, why and which saying »)** — aucun
   tag du registre, aucun distracteur tagué. Correction : option « When the cat is away, the mice
   will play: Pru was away from home at the vet's. » du boss (« Which saying sums up Pru's
   story… ») taguée `english.read.detail-pris-pour-idee-principale` (tag existant : un détail commun
   pris pour l'idée d'ensemble), ajouté à `coursePitfalls`. — **corrigé et revérifié** (qa:strict C-5
   vert).
5. **Piège « reading every 's as is » (§ « One 's, three jobs »)** — aucun tag du registre ne décrit
   cette erreur (recherche dans `misconceptions.json` : rien sur la contraction 's = is/has). L'option
   « is » du quiz « Read: "Karim's caught a bad cold." » l'encode mais sans tag. **Laissé** : il faut
   créer un tag dans `content/misconceptions.json` (hors du périmètre de ce chapitre), puis taguer
   cette option et l'ajouter à `coursePitfalls`. À trancher par l'orchestrateur.

### MINOR

1. **Prettier** — 8 tableaux de `cours.md` non alignés. **Corrigé** (`prettier --write`).
2. **cours.md, `verifie` sur _fussy_** — la phrase _cats are usually fussy about what they eat_ était
   en italique, marque de citation du manuel ; la fiche ne donne que le français (« difficiles sur ce
   qu'ils mangent ») : le mot anglais exact n'est pas attesté. Italique retiré (le cours ne prétend
   plus citer). **Corrigé.** Reste à vérifier sur le manuel (Drive) que le mot est bien _fussy_.
3. **03-revision « … What does off-colour mean here? »** — énoncé entre guillemets comme une
   citation du texte alors que c'est une paraphrase. Réécrit : « In Pru's story, four days later she
   was off-colour, so her owner took her to the vet. … ». **Corrigé et revérifié.**
4. **03-revision « Complete the doctor's words: "You've \_\_\_ a temperature…" »** — l'explication
   appelait _have got_ « the present perfect form », contraire au cours qui distingue present perfect
   et _have got_. **Corrigé** (« so none of them makes have got »).
5. **02-boss « In which sentence does 's mean has? »** — clé strictement la plus longue. Distracteur
   allongé : « The patient's coughing again this morning. » (explication alignée). **Corrigé et
   revérifié.**
6. **Clé la plus longue résiduelle** — 01-pratique « You'll need _\_\_ to the hospital » (\_to be
   taken_ / _to be take_, un caractère, inhérent à la grammaire) et 02-boss « Which verb names what a
   doctor does… » (_to prescribe_, verbes d'un mot). Taux du chapitre 2/23 ; items à mot unique, pas
   d'indice réel. **Laissé.**
7. **quiz « Complete the doctor's answer: "Don't worry, this cream \_\_\_ quickly." »** — même cadre que
   le quiz de la leçon 6 (« will to read / will read / will reads / will reading »). Reprise spiralaire
   d'une notion déjà vue, autre contexte, d2 ; c'est le seul porteur du tag `english.modal.to-en-trop`
   du chapitre. **Laissé**, signalé.
8. **03-revision « Which clue shows best that Pru's story comes from a newspaper? »** — proche du
   `verifie` du § « Where, why and which saying » (même raisonnement, autre forme) et son énoncé ne
   révèle rien d'autre. Toléré. **Laissé.**
9. **03-revision (off-colour)** révèle, par son énoncé, la réponse du quiz « why did Pat Huntley take
   Pru to the vet? » (fichiers distincts, quiz fait avant). **Laissé.**

### Cours, résumé, complétude

- 8 sections de notion (limite), chacune au patron T1 (ancre + question) → T3 (tableau) → T4
  (`exemple`) → T5 (`> ⚠️`) → T6 (`methode`/`propriete` avec cas limite) → T7 (`verifie` replié) →
  `retenir` ; mur des pièges et clôture présents. Exemples, pièges et `verifie` re-dérivés : justes
  (après les corrections ci-dessus). Rendu Markdown : pas de `> - `, pas de `>` seul, gras équilibré,
  ligne vide entre tableaux et `:::`.
- `resume.md` : une puce par section, miroir du cours, rien d'inventé.
- `chapter.json` : displayOrder 23, manuel 241104P00 pp. 84-87, `sources[]` juste (fiche, manuel,
  sens usuel des trois dictons signalé comme hors manuel), `coursePitfalls` : 6 tags, tous présents
  dans `misconceptions.json` et encodés par un distracteur.
- Fidélité : appariement patient/médecin, liste des 22 mots (10 intrus), récit de Pru (6 mois, clé de plus de 2,5 cm, 4 jours, off-colour, Pat Huntley, Elizabeth Day, 13 ans, infirmière, intestin, convalescence, rangement) et les trois choix de l'activité 2.3 conformes à la fiche. Les comparatifs/superlatifs que le Book map associe à la leçon (Incertitudes de la fiche) ne sont ni enseignés ni présentés comme un fait : correct. _will_, 's et have/be sont tirés de la langue de la leçon sans être attribués à un encadré du manuel. Renvois aux leçons 3 (present perfect + for) et 9 (génitif, _the driver's window_) vérifiés dans ces chapitres.
- Santé : aucun conseil médical au-delà des réponses du manuel (définitions de mots seulement).

## Contrôles relancés (depuis `/home/user/engine`, après corrections)

- `content:check` : 0 erreur (english-1ere-sec : 25 chapitres, 75 exercices, 450 questions).
- `content:qa:strict -- --subject english-1ere-sec` : aucune clé suspecte, 0 erreur.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 2/273 (les deux items
  MINOR 6 ci-dessus), paires proches 0, gabarit 0, patron de notion 0 en recul.
- `npx prettier --check` sur le chapitre : conforme.

## Bilan

23 questions re-résolues, 0 clé fausse. BLOCKER 0 · MAJOR 5 (4 corrigés, 1 laissé : tag registre à
créer) · MINOR 9 (5 corrigés, 4 laissés). Verdict : **conforme après corrections**, sous réserve du
tag manquant pour le piège « 's lu comme is ».
