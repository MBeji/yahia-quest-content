# Audit à l'aveugle — `english-1ere-sec/28-about-teachers`

Date : 2026-12-12. Auditeur indépendant (contexte vierge). Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 28 (p. 101–104).

## Constats (au fil de l'eau)

### Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) sans regarder `correctOption`.
**23/23 concordent avec la clé ; 0 clé fausse, 0 question à double réponse.** Aucune clé
strictement la plus longue dans le chapitre. Aucune explication ne renvoie à une option par sa lettre ou son rang.

### Les trois points signalés par l'auteur — jugement

1. **Attribution des adjectifs aux personnages sans corrigé dans la fiche** — conforme, aucun constat.
   Le cours ne prête au manuel aucun corrigé : chaque attribution s'appuie sur une action du texte
   (prêt → generous ; chercher à garder Raul à l'école → caring ; notes en hausse → hard-working ;
   « I owe a lot more than money » → grateful ; rester et rembourser → true to his word). _brave_ est
   laissé ouvert (« only with a reason »), _selfish_ n'est attribué à personne. Les questions qui
   testent l'attribution (quiz « Which two words… describe the teacher? », révision « best proves
   that the teacher was caring », boss « Sami ») ne portent que sur les attributions non
   contestables ; aucune ne repose sur _brave_.
2. **Lecture de la condition du prêt** — fidèle à la fiche (rembourser l'intégralité, pas avant
   d'être diplômé ; il reste parce qu'il ne peut pas rembourser avant). Un écart de forme (voir
   MINOR 1) : l'intention du professeur était présentée comme dite par le texte.
3. **« don't have to / mustn't » hors encadré** — conforme, aucun constat. _don't have to_ est
   dans l'encadré de la leçon (négatives `don't-doesn't + have to + verb`) ; _mustn't_ est enseigné
   en leçon 16 (chapitre `16-how-to-review-your-lessons`, § Must and mustn't). Comme l'encadré pose
   « Have to-must » côte à côte au présent, l'élève est exposé à croire que leurs négatives sont
   équivalentes : la mise en garde est un cas limite nécessaire, enseignée dans le cours
   (`::: propriete`) et reprise au résumé avant d'être testée une fois (boss, d3, « wearing a uniform
   is not necessary »). Rien hors programme.

### MINOR

1. **`cours.md`, § The loan, cas limite de `::: propriete`** — « Read it as the text does: the
   teacher did not want the money quickly, the teacher wanted Raul to stay at school » : le texte ne
   dit pas l'intention du professeur ; c'est une inférence, que le cours lui-même enseigne à marquer
   par _probably_ + le fait. Correction : « Read it with the facts of the text: Raul stayed at school
   because he could not pay back before he graduated, so the teacher **probably** did not want the
   money quickly, but wanted Raul to **stay at school** until the end. » — **corrigé et revérifié.**
2. **`cours.md`, § The room…, tableau des preuves, ligne « It is Raul's story »** — « every event
   after paragraph 1 is about Raul » : la fiche ne permet pas de situer la fin du 1ᵉʳ paragraphe
   (Raul pourrait y figurer). Correction : « every event after the school is described is about
   Raul ». — **corrigé et revérifié.**
3. **`cours.md`, § Three meanings of have, phrases de l'Activity 3** — « The pupils had their own
   classes » : la fiche transcrit « les élèves avaient 3 cours ». Correction : « The pupils had three
   lessons. » (même sens de _have_ : posséder ; _lessons_ évite la contradiction visible avec les
   quatre matières propres de l'école). — **corrigé et revérifié.**
4. **`cours.md`, § Generous, grateful…, ouverture** — « Activity 2 ends with a list » : selon la
   fiche, l'Activity 2 se termine par « proposer 3 titres possibles ». Correction : « Near its end,
   Activity 2 gives a list ». — **corrigé.**
5. **`exercices/03-revision.json`, « Complete: "Can I ……… your dictionary?…" »** — quasi-doublon
   inter-chapitres de `14-are-neighbours-necessary/01-pratique` (« I \_\_\_ one from my friend », clé
   _borrowed_, distracteur _lent_) : même notion, même côté (_borrow_). Correction : on teste l'autre
   côté, celui du piège du cours (« the teacher ~~borrowed~~ Raul ») — énoncé « Can you ……… me your
   dictionary? I'll give it back after the lesson. », option d (clé, id inchangé) _lend_, option a
   _borrow_ (garde son tag `english.vocab.mot-de-sens-inverse`), _owe_ / _pay back_ inchangés ;
   explication réécrite (« you borrow something from somebody, you never borrow somebody
   something »). Re-résolue à l'aveugle : seule _lend_ est juste ; la clé n'est pas la plus longue. —
   **corrigé et revérifié.**

### Laissés sans correction (notés)

- Deux distracteurs « X and selfish » (quiz, boss) s'éliminent par la règle « selfish fits nobody » :
  c'est un savoir du cours, pas un indice de forme — laissé.
- `01-pratique` « What does has mean… bicycle » : le distracteur _to borrow_ n'est pas un sens de
  _have_ ; plausible pour un élève qui mélange les deux leçons, faible mais pas absurde — laissé.

### Fidélité à la fiche

Pages 101–104 et `sources[]` (leçon 28, Grammar summary rubriques 11–12, pp. 133–139) justes. Récit,
citations (« Here I am… », « That's O.K, Raul. », « I owe a lot more than money… »), encadrés
(_Clause + who/that/which + Clause_ ; _Had to / Have to-must / Will have to_) conformes. Aucune
incertitude de la fiche ne concerne la leçon 28. Renvois croisés vérifiés : « Who Was the Man? »
(L9, _what_ = _the thing that_), leçon 1 (_have got_), leçon 16 (_must / mustn't_).

### Cours et résumé

Patron de notion présent dans les six sections (amorce → définition → représentation → exemple →
piège → propriété + cas limite → vérifie → retenir), 6 notions + mur des pièges (≤ 8). Exemples,
pièges et `::: verifie` re-résolus : justes. Résumé fidèle au cours. Rendu Markdown : pas de `> - `,
pas de `>` seul, ligne de texte entre chaque tableau et le bloc `:::` suivant.

### Contrôles relancés (depuis `/home/user/engine`)

- `content:check` : 136 matières, 0 erreur.
- `content:qa:strict -- --subject english-1ere-sec` : « no suspicious answer keys flagged », 0 erreur.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 2/184 (hors de ce
  chapitre : `23-health-matters`), 0 paire proche, 0 recul du patron de notion.
- `npx prettier --check` (chemin absolu du chapitre) : vert.

## Bilan

| Questions re-résolues | Clés fausses | BLOCKER | MAJOR | MINOR (trouvés / corrigés) |
| --------------------- | ------------ | ------- | ----- | -------------------------- |
| 23                    | 0            | 0       | 0     | 5 / 5                      |

**Verdict : conforme après corrections (MINOR seulement).** Rien à trancher par le propriétaire.
