# Audit à l'aveugle — `english-1ere-sec/14-are-neighbours-necessary`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Leçon 14 « Are neighbours necessary? »,
pp. 56-58 du corps (permutation 14↔15 des tables notée dans les Incertitudes de la fiche).

Source de vérité : `content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 14.

## Constats (au fil de l'eau)

### Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6), énoncé et options lus avant
`correctOption`. Mes 23 réponses coïncident avec les clés. Une question admet toutefois deux
options défendables (ci-dessous, BLOCKER 1). `content:tranche` : clé strictement la plus longue
0/23, strictement la plus courte 0/23 (mesure maison), 0 paire proche.

### BLOCKER

1. **`exercices/01-pratique.json` — « Complete: "The car was very dirty, so we ___ at the garage on
   Saturday." »** — deux options défendables : « had it washed » (clé) et « washed it » (« we washed
   it at the garage on Saturday » est une phrase correcte, une station de lavage en libre-service
   suffit). Rien dans l'énoncé ne dit que quelqu'un d'autre a fait le travail.
   Correction : préciser l'énoncé — « …so we ___ at the garage on Saturday: a worker there did it
   for us. » ; l'explication renvoie à cette précision pour écarter « washed it ».

### MAJOR

2. **`exercices/03-revision.json` — « A pupil writes: "The Bouldrys were rich because they had a
   well-kept garden." What is the weakness of this answer? »** — la prémisse est contestable : la
   fiche range le jardin bien tenu parmi les détails de richesse des Bouldrys (question 3 du manuel,
   « relever des détails montrant que les Bouldrys sont une famille riche »), et le manuel n'a pas
   de corrigé. Déclarer « faible » une preuve que le manuel attend sans doute, c'est risquer de
   contredire le professeur. Le cours se contredit d'ailleurs sur ce point (constat 3).
   Correction : réécrire la question sur le piège du cours qui, lui, est sûr (« quatre enfants ne
   prouvent rien sur l'argent »), clé au même identifiant `b`, quatre options de longueur voisine.
3. **`cours.md`, § « Describing a family by its details », exemple et propriété** — l'étape 2 de
   l'exemple ajoute le jardin comme preuve (« Add what they own: a piano and a well-kept garden »),
   la conclusion de l'étape 3 le retire sans le dire, et le cas limite de la propriété affirme qu'il
   ne prouve rien. Contradiction interne, et affirmation plus forte que la source.
   Correction : étape 2 = le piano, objet coûteux, le jardin signalé comme preuve plus faible ; cas
   limite adouci (« peut appuyer la conclusion, mais seul il montre surtout le soin ») ; résumé
   aligné.

### MINOR

4. **`exercices/02-boss.json` — « Which sentence of the text best proves that the difference in
   money did not matter to Mrs Bouldry? »** — les options sont des paraphrases, pas des phrases
   citées du texte (la fiche ne donne pas le texte mot à mot). Correction : « Which detail of the
   text… ».
5. **`exercices/02-boss.json` — « In which sentence did the speaker do the work himself? »** —
   « himself » genre le locuteur, et une option est à « We ». Correction : « In which sentence did
   the speaker do the work? ». Difficulté d3 un peu haute pour un item qui rejoue le cas limite du
   cours ; laissée (rampe non décroissante, rien à réordonner).
6. **`quiz.json` — « "Mrs Ben Ali had her kitchen painted last month." Who painted the kitchen? »** —
   l'explication dit « had painted tells a finished job », ce qui ressemble au past perfect.
   Correction : « had her kitchen painted tells a finished job ».
7. **`exercices/01-pratique.json` — « Complete: "I forgot my pen at home, so I ___ one from my
   friend." »** — l'explication genre l'ami (« he lent me a pen »). Correction : « my friend lent me
   a pen ».
8. **`cours.md`, § « "The Bouldrys were that kind of neighbours." »** — « There is no noun just
   before it that that can replace » est une affirmation sur le texte du manuel que la fiche ne
   permet pas de vérifier. Correction : raisonner sur la phrase citée elle-même (**that** est suivi
   de **kind**, pas d'un nom de personne), dans le texte et à l'étape 1 de l'exemple.
9. **`cours.md`, § « Past habits », piège** — « Use used to or the simple past: The Covells had four
   children » : *used to have four children* ajoute que ce n'est plus vrai. Correction : le passé
   simple, avec une parenthèse sur la nuance de *used to have*.
10. **`cours.md`, § « The words of good neighbours »** — le cours liste les six définitions des
    mots-croisés puis une table où « look after » figure comme mot, alors que l'indice « Look after,
    for example » définit un mot dont *look after* est un exemple ; « Have problems » n'a aucun mot
    en face. Le cours ne dit pas que ce sont les réponses, mais le laisse croire (et le manuel est
    sans corrigé). Correction : une phrase qui dit que le manuel ne donne pas les réponses et que la
    table présente des mots de la leçon porteurs de ces sens.
11. **`cours.md`** — tableau du § « What makes a good neighbour? » non aligné : `prettier --check`
    échoue. Correction : `prettier --write`.
12. **Recoupement `02-boss` « Which sentence about the story uses the past habit correctly? » /
    `03-revision` « Which sentence tells a single event… »** — les deux reposent sur la maladie de
    Mrs Covell comme événement unique et sur le piano comme état. Mission de révision : recoupement
    admis, pas de doublon de fait (tâches et clés différentes). Laissé.

### Fidélité à la fiche

- Pages 56-58 et `sources[]` conformes à la fiche (corps du manuel ; renvoi aux Incertitudes pour la
  permutation 14↔15). La permutation n'est pas présentée comme tranchée.
- Rien n'est attribué au manuel comme encadré de grammaire : la fiche dit « aucun encadré explicite »,
  le cours part des phrases du texte (« My father used to say… », « My mother would say… », « to have
  it mended »), toutes citées par la fiche. *would* d'habitude n'est pas dans le Grammar summary
  (rubrique 19 = *used to*) mais figure dans le texte et dans la progression de la fiche (L14, L26).
- Détails du texte conformes (Bouldrys aisés, domestique, deux ouvriers à l'année, piano, jardin ;
  Covells plus pauvres, Old Covell qui emprunte ; Mrs Bouldry qui soigne Mrs Covell et ses 4 enfants,
  dort sur place, fait toute la lessive). Les questions du manuel 1 à 7 sont couvertes ; la question 8
  (paragraphe suivant à prédire) ne l'est pas — acceptable, le texte de la suite n'est pas transcrit.
- 7 notions + mur des pièges (≤ 8). Aucune notion d'un chapitre ultérieur (*'d rather* = L12, présent
  parfait = L2-3, passif = L9-10).

## Corrections appliquées

- **1 (BLOCKER)** — énoncé précisé (« …: a worker there did it for us. »), explication réécrite.
  **Corrigé et revérifié** : re-résolue à l'aveugle, seule « had it washed » convient ; « washed it »
  est écarté par l'énoncé.
- **2 (MAJOR)** — question réécrite : « A pupil writes: "The Covells were poor because Mrs Covell had
  four children." What is the weakness of this answer? » ; options a « The Covells were in fact a
  rich family. », b (clé) « Four children prove nothing about money. », c « A description must never
  use the verb had. » (inchangée), d « Mrs Covell had five children, not four. » ; explication
  réécrite. **Corrigé et revérifié** : une seule juste (b), clé non strictement la plus longue (40
  contre 39/42/39 caractères).
- **3 (MAJOR)** — exemple (étape 2) et cas limite de la propriété réécrits, résumé aligné.
  **Corrigé et revérifié** : exemple, propriété, conclusion et résumé disent désormais la même chose.
- **4, 5, 6, 7 (MINOR)** — corrigés tels que décrits. **Revérifiés** : les deux questions du boss
  re-résolues, toujours une seule juste (clés inchangées).
- **8, 9, 10 (MINOR)** — corrigés dans `cours.md` tels que décrits. **Revérifiés** à la relecture.
- **11 (MINOR)** — `prettier --write` sur `cours.md` et `resume.md`. **Revérifié** : `prettier --check` vert.
- **12** — laissé (recoupement admis en révision).

## Contrôles (depuis `/home/user/engine`, après corrections)

- `content:check` : vert (136 matières, 40005 questions validées).
- `content:qa:strict -- --subject english-1ere-sec` : « no suspicious answer keys flagged », 0 erreur.
- `content:figures:check` : vert.
- `content:tranche -- --changed --fresh --strict-lessons` : chapitre 14 à 0 clé strictement la plus
  longue, 0 paire proche, patron de notion sans recul (la seule alerte de la tranche porte sur
  `16-how-to-review-your-lessons`, hors de mon périmètre).
- `npx prettier --check content/english-1ere-sec/14-are-neighbours-necessary` : vert.

## Bilan

23 questions re-résolues, 0 clé fausse, 1 question à double réponse défendable. BLOCKER 1/1 corrigé,
MAJOR 2/2 corrigés, MINOR 9 trouvés, 8 corrigés, 1 laissé (12). Verdict : **conforme après corrections**.

Ce que seul le propriétaire peut trancher : la permutation 14↔15 (tables du manuel contre corps
imprimé) reste ouverte dans la fiche ; le chapitre suit le corps (pp. 56-58). Pour les mots-croisés,
le manuel ne donne pas de corrigé : un enseignant pourrait vérifier les réponses attendues
(« Have problems », « Look after, for example »).
