# Audit à l'aveugle — `english-1ere-sec/24-job-hunting`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 24 (p. 87-91).

## Constats (au fil de l'eau)

### BLOCKER

1. **`quiz.json` — « Complete the question of the lesson: "Which job is ___ to get?" »** — deux
   options défendables : en position attributive, _Which job is easiest to get?_ (sans _the_) est de
   l'anglais correct, et le distracteur `easiest` l'était donc autant que la clé `the easiest`.
   **Correction** : énoncé attributif, où l'article devient obligatoire devant le nom — _Lara simply
   asked for her job. Complete: "Her job is ___ job to get of the seven."_ ; explication alignée
   (« easiest forgets the before the noun job »). **Corrigé et revérifié** (re-résolu à l'aveugle :
   seule `the easiest` est grammaticale).

### MAJOR

2. **`exercices/03-revision.json` — « Which reader does the TV presenter text encourage to go for
   it? »** — doublon de fait de `01-pratique` « what kind of person should go for it? » (même ligne
   _go for it if…_, même distracteur « timide + sécurité de l'emploi »). **Correction** : la question
   teste désormais la ligne _money_ du texte (« Which reader has understood what the TV presenter text
   says about money? ») ; clé : _famous ones probably have no money problems; local TV differs_ ;
   distracteurs : généralisation « tous riches » (`reponse-sans-appui-dans-le-texte`), comparaison
   inversée (`mot-de-sens-inverse`), lien abusif heures longues → bon salaire. Longueurs homogénéisées
   (clé 71 car., non la plus longue). **Corrigé et revérifié.**
3. **`exercices/01-pratique.json` — « Which word of the lesson's first list does \*\*not\*\* belong to
   the world of work? »** — gras Markdown dans un champ de question (erreur `content:qa:strict` : l'élève
   lit les astérisques) et gabarit identique à `21-learning-languages/quiz#1` (Jaccard 0,46).
   **Correction** : « Activity 1 mixes words of work with intruders. Which of these is an intruder? ».
   **Corrigé et revérifié** (clé _to steal_ inchangée ; la paire proche a disparu de `content:tranche`).
4. **`exercices/02-boss.json` — « Which statement about the hourly pay in the table can you
   prove? »** — la fiche ne donne pas le salaire de Gaelle Monin ; « the worst paid per hour » sur « the
   table » n'est prouvable que sur les salaires que la leçon liste. **Correction** : « …about the hourly
   pays listed in the lesson's table… » (le tableau du cours met un tiret pour Gaelle). **Corrigé et
   revérifié** (clé : Lucie, £2.20). ⚠ Question au propriétaire : si le manuel (p. 87-88) donne un
   salaire horaire pour Gaelle, le vérifier — la fiche ne le transcrit pas.

### MINOR

5. **`quiz.json` — « Which of these is a perk of Andrew's job at the swimming pool? »** — rejoue
   mot pour mot le piège du cours (§ Seven teenagers : _Andrew's perk is £3.75 an hour_ ✗).
   **Correction** : même savoir-faire sur Lara (clé _40% off clothes she buys_ ; distracteurs : la paie
   `mot-voisin-du-meme-champ`, la façon d'obtenir le poste, le type d'emploi). **Corrigé et revérifié.**
6. **`cours.md` § The top of the list, piège** — ~~Stacey is best paid of the seven.~~ ✗ présentait
   comme fautif un superlatif attributif sans _the_, acceptable en anglais. **Correction** :
   ~~Stacey is the better paid of the seven.~~ ✗ (comparatif pour un groupe — l'erreur réellement
   visée par le titre du piège). **Corrigé.**
7. **`exercices/03-revision.json` — « …Lucie's discount is ___ Lara's »** — l'explication invoque le
   redoublement de consonne (_big → bigger_), enseigné nulle part dans le cours. **Correction** : ajout
   au `::: propriete` de « Comparing two jobs » : « A short adjective ending in one vowel + one consonant
   doubles it: big → bigger ». **Corrigé.**
8. **`exercices/03-revision.json` — « In the notebook table of Activity 3, which column takes
   Hannah's… »** — le tableau de l'activité 3 porte sur le texte TV, pas sur Hannah ; formulation
   réajustée (« Using the columns of the notebook table in Activity 3, where would Hannah's… go? »).
   **Corrigé et revérifié** (clé WEIRDEST TASK).
9. **Laissé** — _the least qualifications_ (cours, table du superlatif) : formulation du manuel
   (Activity 2.3 d) ; l'anglais normé préfère _the fewest_ devant un dénombrable. Fidélité au manuel
   conservée ; à trancher par le propriétaire s'il veut une note.
10. **Laissé** — l'activité 2.2 b (quel emploi est « typiquement » pour filles / garçons) et la ligne
    du texte TV sur l'attrait physique ne sont pas reprises : omission défendable (stéréotypes), pas
    une notion testée.

## Complétude (auteur interrompu)

- Patron de notion : 7 sections × (ancrage + question → tableau → `::: exemple` → piège `> ⚠️` →
  `::: propriete`/`::: methode` avec cas limite → `::: verifie` → `::: retenir`), + mur des pièges.
  7 notions (≤ 8). Rendu Markdown conforme (pas de `> - `, pas de `>` seul, tableaux suivis de prose).
- `resume.md` : une puce par section, miroir fidèle ; aucun `::: verifie`.
- `chapter.json` : `displayOrder` 24, manuel `241104P00` p. 87-91 (= fiche), `sources[]` justes,
  7 `coursePitfalls` tous présents dans `content/misconceptions.json` et portés par au moins un
  distracteur. Tous les `misconceptionTag` des questions existent au registre.
- Fidélité à la fiche : faits des sept adolescents et du texte TV conformes ; rien d'attribué au manuel
  qu'il ne dit pas.

## Re-résolution à l'aveugle

23 questions (quiz 5 + pratique 6 + boss 6 + révision 6) : 0 clé fausse ; 1 clé ambiguë (constat 1).
Clé strictement la plus longue : 0/23 ; positions a 5 · b 6 · c 6 · d 6.

## Contrôles relancés (après corrections)

- `content:check` ✓ · `content:qa:strict --subject english-1ere-sec` ✓ (0 erreur ; l'erreur Markdown
  du constat 3 a disparu) · `content:figures:check` ✓ · `content:tranche --changed --fresh
  --strict-lessons` ✓ (0 alerte sur 24 ; patron de notion 0 en recul) · Prettier ✓.

## Verdict

**Conforme après corrections** — 1 BLOCKER, 3 MAJOR, 6 MINOR (dont 2 laissés, motivés).
