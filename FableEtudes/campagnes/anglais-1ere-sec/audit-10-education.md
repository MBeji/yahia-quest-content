# Audit à l'aveugle — `english-1ere-sec/10-education` (leçon 10, Education / Maria Montessori, pp. 44-46)

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 10 + Bornes de scope, Incertitudes,
Vocabulaire officiel.

## 1. Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) avant lecture de `correctOption`.
**23/23 concordent avec la clé. 0 clé fausse, 0 question à deux réponses défendables.**

Fuite de forme mesurée à la main : clé strictement la plus longue dans **0/23** questions ; pas
d'option seule marquée, pas d'explication qui cite une option par son rang (toutes citent le texte).

## 2. Dates de Montessori (note de l'auteur vérifiée)

La fiche donne : née 1870, diplôme de médecine 1894, école à Rome 1901, inspectrice 1922, décès 1953
à 82 ans. L'histoire couramment admise diffère (diplôme 1896, Casa dei Bambini 1907, décès 1952 à 81
ans). Vérification du chapitre :

- cours, tableau : « These are the dates **the text of the lesson** gives » + colonne « What the text
  says happened » ; résumé : « according to the text » ; chapter.json : « told through the dates of the
  text » ; quiz « According to the text of the lesson » ; pratique « According to the dates of the
  text ». Les dates sont donc présentées comme celles du texte. Conforme.
- Calculs : 1894 − 1870 = 24, 1922 − 1901 = 21, 1901 − 1870 = 31, 1922 − 1870 = 52 — tous justes
  avec les dates du texte. **Aucun calcul de l'âge au décès** (1953 − 1870 = 83 ≠ 82 aurait été un
  piège) : rien de faux n'est tiré de ces dates.

## 3. Constats

### BLOCKER

Aucun.

### MAJOR

1. **`cours.md`, section « From passive to active — the real subject first », paragraphe « A second
   case, with an irregular verb »** — la phrase « for many irregular verbs they [participe et prétérit]
   are not [the same word]: _given_ → gave, **_taught_ → taught**, _written_ → wrote, _beaten_ → beat »
   donne comme contre-exemple un verbe dont les deux formes SONT identiques : faux et contradictoire
   avec la règle qu'il illustre. **Correction** : retirer « _taught_ → **taught**, » (liste devenue
   _given_ → gave, _written_ → wrote, _beaten_ → beat, cohérente avec le résumé). **Corrigé et revérifié.**
2. **`quiz.json`, « Ibn Khaldun compares a person who knows a lot about the rules of sewing with a
   tailor. What does that comparison say about knowing a language? »** — le distracteur « A good tailor
   must first learn the rules of grammar. » est absurde (un tailleur et la grammaire), éliminé à vue.
   **Correction** : remplacé par « Grammar is useless to anyone who wants to use a language. », l'erreur
   réelle que le cours réfute explicitement (« Ibn Khaldun does not say that grammar is useless »).
   Explication réécrite (réfute la nouvelle option, garde la réfutation des deux autres). Longueurs :
   clé 56, options 63/57/53 — la clé n'est pas la plus longue. **Corrigé et revérifié** (re-résolu à
   l'aveugle : seule « Using a language is a skill the rules alone do not give. » est juste).

### MINOR

1. **`quiz.json`, « Read: "Bright colours are used in today's classrooms." What is the tense of to be
   in this sentence? »** — « today's » donne le présent sans lire « are », alors que la notion testée est
   « le temps se lit sur to be ». **Correction** : « …are used in many classrooms. » **Corrigé et
   revérifié** (clé « the present simple » seule juste).
2. **`exercices/02-boss.json`, « Our essays have been marked by the English teacher. Which active
   version… »** — seule phrase-support de la matière posée sans « Read: » ni guillemets : la phrase à
   transformer se confond avec la consigne. **Correction** : « Read: "Our essays have been marked by the
   English teacher." Which active version of that sentence is correct and in the same tense? »
   **Corrigé et revérifié** (clé « The English teacher has marked our essays. » seule juste).
3. **`cours.md`, `::: verifie Work with the dates`** — « after her first school » : le texte dit
   seulement qu'elle a fondé une école à Rome en 1901, pas que c'était sa première. **Correction** :
   « after the school she founded in Rome ». **Corrigé.**
4. **`cours.md`, tableau des dates de Montessori** — les dates du texte diffèrent de celles des
   biographies courantes ; le chapitre les attribue bien au texte, mais rien ne prévient l'élève qui
   les recouperait ailleurs. **Correction** : phrase ajoutée sous le tableau, sans nouvelle date
   affirmée : « Other books and encyclopaedias date some of these events differently. In this lesson,
   always reason with the dates of the text, as the questions do. » **Corrigé.**
5. **`exercices/03-revision.json`, « Read: "In the old schools, every word of the lesson was repeated
   after the teacher." Who performs the action of repeating? »** — le distracteur « the headmaster » est
   faible (rien ne l'introduit). Laissé : la clé reste unique, le piège principal (« the teacher ») est
   bien construit ; pas de remplaçant plus plausible sans créer une seconde réponse défendable.
6. **`quiz.json`, « Which of these sentences is in the passive? »** — le distracteur « The teacher was
   shouting at the boys. » reprend presque mot pour mot le piège du cours (« The teacher was shouting at
   the class. »). Acceptable (c'est le piège enseigné, pas un `::: verifie` rejoué) ; laissé.

## 4. Cours, résumé, fidélité

- Patron des notions de grammaire (passif, temps porté par to be, passif → actif) : accroche →
  définition → tableau → exemple pas à pas → piège → propriété/méthode avec cas limite → vérifie →
  retenir, dans l'ordre. 6 sections `##` de contenu (≤ 8). Résumé en miroir de chaque section.
- Pas de contradiction tableau / exemple / piège / résumé après correction du point MAJOR 1.
  Anglais correct ; « learnt » britannique cohérent avec le manuel.
- Rendu Markdown : pas de `> - `, pas de `>` seul, gras équilibré ligne à ligne, aucun tableau collé à
  un `:::`.
- Fidélité : Ibn Khaldun (métaphore du tailleur, paragraphe à 2 blancs), les 7 mots de l'activité 2.1,
  le contraste ancienne école / méthode Montessori, la citation « smacked or flogged on the spot »,
  l'exercice 8 (sujet réel, temps de to be, réécriture actif) : tout est dans la fiche. Le passif est
  présenté comme induit par l'exercice (la fiche note l'absence d'encadré) — le cours ne prétend pas
  citer un encadré du manuel. Première apparition du passif en L10 (L9 n'enseigne que le génitif et
  les temps du récit) : « a verb form you meet for the first time » est exact. Pages 44-46 et
  `sources[]` justes ; coquille « MONTESSORRI » signalée dans `sources[]` comme titre imprimé.
- Doublons : aucune question proche (> 0,6 de similarité normalisée) dans les chapitres 01-13.

## 5. Contrôles (depuis `/home/user/engine`, après corrections)

- `content:check` : ✓ english-1ere-sec 13 chapitres, 39 exercices, 234 questions ; 0 erreur.
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓.
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0/92, paires
  proches 0, candidats gabarit 0, patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/10-education` : le chapitre livré par l'auteur
  échouait déjà (tableaux du cours mal alignés, options JSON trop longues sur une ligne, y compris
  `03-revision.json` non touché par l'audit) → `prettier --write` sur le seul dossier du chapitre,
  puis ✓.

## 6. Verdict

**Conforme après corrections.** 23 questions re-résolues, 0 clé fausse ; 0 BLOCKER, 2 MAJOR (2
corrigés), 6 MINOR (4 corrigés, 2 laissés avec justification). Rien à trancher par le propriétaire.
