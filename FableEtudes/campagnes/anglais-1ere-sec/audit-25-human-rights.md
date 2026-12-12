# Audit à l'aveugle — `english-1ere-sec/25-human-rights`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 25 (p. 91-94) et leçon 22, Activity 5
(Planning ahead).

Contexte : l'auteur a été interrompu avant ses propres contrôles ; Prettier signalait les 5 fichiers.

## Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) : **0 clé fausse**, aucune
question à deux réponses défendables.

## Constats (au fil de l'eau)

### Questions

1. **MAJOR — `quiz.json`, « In the last paragraph, human rights give all citizens equality at work.
   What does equality mean? »** Indice de forme : la clé « being equal: the same rights for everyone »
   reprenait le mot de l'énoncé (equal-ity) et était strictement la plus longue ; distracteur « a job
   that pays a lot of money » sans erreur plausible derrière. Correction : clé « the same rights for
   everyone » ; distracteur → « permission to do something » (`english.vocab.mot-voisin-du-meme-champ`,
   sens de _to be allowed to_) ; explication réécrite. **Corrigé et revérifié** (une seule juste : b ;
   clé non la plus longue).
2. **MAJOR — `exercices/02-boss.json`, « Back from college, Brian went to football matches… Why did they
   do it? »** Clé strictement la plus longue et distracteur « They wanted him to stay at home the next
   time. » éliminé à vue (contredit par le texte : ses amis refusent qu'il reste enfermé). Correction :
   clé « He was there but could not see the goals. » ; distracteur → « He arrived after the goals were
   scored. » (`english.read.reponse-sans-appui-dans-le-texte`) ; explication réécrite. **Corrigé et
   revérifié** (b seule juste).
3. **MAJOR — `exercices/03-revision.json`, « A text called "The Right to Learn" begins… Which prediction
   fits all the clues? »** Seule la clé reprenait le titre de l'énoncé (« right to learn ») et elle
   était strictement la plus longue. Correction : clé « a story about a girl in a wheelchair and her
   right to learn » ; distracteur « teachers who arrive at a new school every year » → « a story about
   teachers and their right to learn new methods » (garde le titre, oublie Amira —
   `english.read.detail-pris-pour-idee-principale`), de même longueur ; explication réécrite. **Corrigé et
   revérifié** (b seule juste).
4. **MAJOR — `cours.md` § Be allowed to, `::: verifie` (« Put this sentence in the past: The children
   are allowed to play… ») rejouait `01-pratique.json` « Last year, the pupils \_\_\_ the library » (même
   tâche : passé pluriel *were allowed to*). Correction : le verifie porte sur le singulier négatif
   (« My brother is not allowed to watch TV after ten » → *was not allowed to watch*). **Corrigé et
   revérifié.\*\*

Mesure de la fuite de longueur : 2 clés strictement les plus longues sur 23 avant (quiz q3, boss q4),
0 après.

### Cours et résumé

5. **MAJOR — `cours.md` § Be allowed to, tableau** : la ligne _question_ annonçait « Are … allowed to +
   base verb? » mais son exemple était « Are guide dogs allowed on buses? » (sans _to_ ni verbe) —
   contradiction tableau / forme. Corrigé : « Are guide dogs allowed to travel? » ; même exemple
   harmonisé dans `resume.md`. **Corrigé.**
6. **MINOR — `cours.md` § Reading between the lines, `::: definition`** : « You met inference in "Who
   Was the Man?" » — ce chapitre n'emploie pas ce terme ; la lecture entre les lignes est enseignée dans
   « Queen of Soul », la lecture des sentiments dans « Who Was the Man? ». La définition nomme désormais
   la notion (« Reading between the lines means… ») et renvoie aux deux chapitres. **Corrigé.**
7. **MINOR — `cours.md` § The plan of the text** : `::: methode` (T6) avant `::: piege` (T5), ordre du
   patron inversé. Blocs permutés. Et « three sides (the person, the dog, the right) » invitait un titre
   « chien » que le boss q6 rejette : → « (the person, his work, the right) ». **Corrigé.**
8. **MINOR — `cours.md` § Small words, piège** : « He listens ~~the radio~~ » barrait le mauvais
   segment (l'erreur est l'absence de _to_) → « He ~~listens the radio~~ ». **Corrigé.**
9. **MINOR — `cours.md` § Small words, tableau** : colonne « Example about Brian » alors que « He is
   proud of his children » n'est pas dans le texte du manuel tel que la fiche le résume → colonne
   « Example ». **Corrigé.**
10. **MINOR — `cours.md` § Words, `::: propriete`** (ton respectueux) : « describe the person first: a
    blind engineer » se contredisait (l'adjectif vient d'abord). Réécrit : parler de la personne, pas
    seulement du handicap — _a blind engineer_, _a person with a disability_, jamais _a blind_ seul.
    **Corrigé.**
11. **MINOR — `cours.md`, clôture** : « a poem about two brothers » — le genre du poète de la leçon 26
    n'est pas établi par la fiche → « a poem about a family and a brother in trouble ». **Corrigé.**

12. **MAJOR — `cours.md`, trois blancs `___` en italique** (verifie de § Words, exemple et verifie de
    § Small words) : Prettier 3.8 lancé depuis la racine du corpus les réécrit en `\_…_\_\_` et, sur
    le verifie à deux blancs, en **gras** — rendu cassé, et les deux Prettier (corpus 3.8 / moteur 3.9)
    ne s'accordent pas. Blancs remplacés par `………`, la convention des chapitres 21 et 23. **Corrigé** :
    `prettier --check` vert depuis la racine du corpus ET depuis le moteur. (Le chapitre 20 porte
    déjà la forme cassée `\_… _\_\_` — hors de mon périmètre, à signaler à son auditeur.)

### Complétude et fidélité

- Patron de notion : 8 sections de notion + mur des pièges ; chaque section s'ouvre sur un ancrage et
  une question, exemple pas à pas avant la règle, piège diagnostiqué, verifie plié, retenir. Résumé :
  une puce par section, miroir fidèle. Markdown : aucun `> - `, aucun `>` seul, gras équilibré, ligne
  vide entre chaque tableau et le bloc suivant ; 44 blocs `:::` ouverts/fermés intacts après Prettier.
- `chapter.json` : displayOrder 25, pages 91-94 (= fiche), `sources[]` (fiche L25 + L22 Activity 5,
  manuel 241104P00 pp. 91-94), 6 `coursePitfalls` existant tous dans `content/misconceptions.json` et
  tous portés par au moins un distracteur. Tous les `misconceptionTag` des options existent.
- Fidélité : récit (Brian, 24 ans, Jessica, six mois, collège, braille, Rover, droits spéciaux en
  Grande-Bretagne, clients par email/téléphone, il y a cent ans) conforme à la fiche ; les énoncés
  vrai/faux du manuel ne sont pas présentés avec un corrigé attribué au manuel. Le cours ajoute une
  section _be allowed to_ alors que la fiche note « aucun encadré de grammaire » : extension tirée de
  l'item lexical officiel _to be allowed to do something_, non attribuée au manuel — pas de constat.
- Renvois inter-chapitres vérifiés : leçon 16 (_can_ = allowed), leçon 19 (tri known / context /
  unimportant ; _look forward to + -ing_), leçon 22 (Planning ahead). Aucun doublon de question trouvé
  avec les chapitres 01-24.
- Ton : respectueux envers le personnage aveugle (le récit montre ce que Brian fait, le piège du § 3
  corrige la vision « il ne peut rien faire »).

### Laissé

- MINOR non corrigé — `03-revision.json` « Read: "After his accident, Sami's company…" » : distracteur
  « It led him. » faible ; laissé (erreur lexicale possible pour un élève faible, sans risque sur la clé).
- Longueur du cours (≈ 470 lignes avec blocs) au-dessus de la fourchette indicative 110-240 ; même ordre
  de grandeur que les chapitres frères (334-423) ; aucune coupe, signalé seulement.

## Contrôles relancés (après corrections)

- `content:check` : ✓ english-1ere-sec, 25 chapitres, 75 exercices, 450 questions.
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte, 0 erreur.
- `content:figures:check` : ✓.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 0 sur ce chapitre
  (3/273 sur la tranche, toutes dans 23-health-matters) ; patron de notion : 0 en recul ; la paire
  proche signalée est dans 23-health-matters.
- `prettier --check` : vert depuis la racine du corpus et depuis le moteur.

## Bilan

23 questions re-résolues, 0 clé fausse. BLOCKER 0 · MAJOR 6 (6 corrigés) · MINOR 7 (6 corrigés, 1
laissé) + 1 signalement de longueur. Verdict : **conforme après corrections**.
