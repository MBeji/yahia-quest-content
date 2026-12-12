# Audit à l'aveugle — `33-the-environment-does-matter` (english-1ere-sec)

Date : 2026-12-12. Auditeur indépendant (contexte vierge). Source de vérité : fiche
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 33 (pp. 117-119), Vocabulaire
officiel L33, Incertitudes L33 (« green house effecst », « 80 » du cloze de l'Activity 3.2).

## Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, 01-pratique 6, 02-boss 6, 03-revision 6) : **23/23 conformes à
`correctOption`**, aucune clé fausse, aucune question à deux réponses défendables.

Indice de forme : la clé n'est **jamais** strictement la plus longue (0/23) ni systématiquement la plus
courte ; les quatre options de boss « Activity 1.4 d », revision « chain » et revision « punctuated »
ont la même longueur. Aucune explication ne cite une option par sa lettre ou son rang. Aucun doublon
avec les chapitres 01-32 (aucun autre chapitre ne traite du réchauffement, de unless ni du 1er
conditionnel). Difficultés non décroissantes dans chaque fichier ; quiz d1-d2 ; récompenses conformes
à la convention de la matière (révision 70 XP, comme les 32 autres chapitres).

## Justesse scientifique (au niveau de la fiche)

- Chaîne cause → effet (charbon, pétrole, gaz → gaz à effet de serre dont le CO2 → couverture qui
  s'épaissit → la Terre se réchauffe → temps extrême, inondations, sécheresse, montée de la mer d'au
  moins trois pieds) : fidèle au texte du manuel, juste.
- Définition de « greenhouse effect » : attribuée au dictionnaire du manuel, telle quelle (« the
  problem of… ») ; la coquille « effecst » n'est pas reprise. Juste au niveau de la fiche.
- Aucun chiffre inventé : seuls « three feet » et « 50 years old » (texte du manuel) ; le « 80 » douteux
  du cloze (Incertitudes) n'est repris nulle part, ni sous forme « 8° ».
- Faits simples ajoutés par l'auteur, tous justes : un nombre impair (1, 3, 5) ; une couverture garde
  la chaleur du corps ; une voiture brûle un carburant tiré du pétrole et brûler du pétrole ajoute du
  CO2 ; définitions de flood, drought, desert, rainforest, atmosphere, sea level, freak weather.
- Figure SVG : géométrie revérifiée — la flèche du soleil traverse l'anneau et touche la Terre (pointe
  à 45,6 du centre, rayon 48) ; la flèche rouge part de la Terre (45,3), touche l'anneau (66,5, dans
  le trait 65-75) et redescend entre la Terre et l'anneau (54,3) ; aucun texte ne déborde du
  `viewBox` 320 × 220. Elle ne contredit pas le texte. Seul défaut : formulation absolue (MINOR 2).

## Constats

### MAJOR 1 — piège du rapport sans étiquette du registre, distracteurs non étiquetés

- Fichiers : `cours.md` § « The report for the school newspaper », `::: piege` (« putting the effect in
  the if part and the cause in the result ») ; `exercices/02-boss.json`, question « Which sentence puts
  the cause in the if part, as the text explains global warming? » ; `chapter.json` → `coursePitfalls`.
- Problème : le piège n'a aucune étiquette dans `coursePitfalls`, et les trois distracteurs qui
  l'encodent (« If the world warms up, people will burn more coal and oil. », « If the sea level rises,
  the blanket of gases will thicken. », « If there is more flooding, we will pump more gases into the
  air. ») n'en portent aucune (é35 C-5 : piège sans étiquette = MAJOR).
- Jugement sur l'étiquette : deux candidates du registre.
  `english.link.cause-et-consequence-inversees` nomme l'erreur (« You swap the cause and the
  consequence ») mais sa règle parle de because / so, absents de ces items : l'élève recevrait une
  correction hors sujet. `english.cond.condition-et-resultat-confondus` (« You mix up the condition and
  the result: the condition is the clause that starts with if… ») est de la famille du chapitre, sa
  première phrase décrit l'erreur (l'effet mis en condition), sa seconde reste vraie, et c'est
  l'usage déjà établi par `english/05-conditionals` boss (« The visit is the condition for fine
  weather »). **Retenue : `english.cond.condition-et-resultat-confondus`.**
- Correction : étiquette ajoutée aux trois distracteurs de la question boss, et à `coursePitfalls`.
  **Corrigé et revérifié** (question re-résolue : clé « If we pump more gases into the air, the
  blanket will thicken. », inchangée ; le tag est désormais porté par un vrai distracteur, C-5 satisfait).

### MINOR 1 — maillon de chaîne scientifiquement glissant dans l'exemple du rapport

- Fichier : `cours.md` § « The report… », `::: exemple`, étape 3 : « If there is less carbon dioxide in
  the air, the thermal blanket won't get thicker. »
- Problème : l'étape 2 donne pour résultat « they will pump less carbon dioxide into the air » ;
  l'étape 3 devait le reprendre comme condition (méthode annoncée) et le change en « less carbon dioxide
  in the air ». Émettre moins n'est pas en avoir moins dans l'air, et la couverture continue de
  s'épaissir, seulement moins vite (le texte : « As we pump more of them… this blanket thickens »).
- Correction : « If they pump less carbon dioxide into the air, the thermal blanket won't get thicker
  so fast. » **Corrigé et revérifié** (reprend mot pour mot le résultat de l'étape 2, juste).

### MINOR 2 — « la couverture empêche la chaleur de sortir », en absolu

- Fichier : `cours.md`, légende de la figure, étiquette SVG « heat cannot / get out », phrase-pont
  « the greenhouse gases keep it from leaving ».
- Problème : dans la voix de l'auteur, l'affirmation est absolue ; une couverture ralentit la perte de
  chaleur, elle ne l'arrête pas, et la Terre continue de rayonner vers l'espace. La définition du
  dictionnaire (« cannot leave ») reste citée telle quelle dans l'exemple et le `::: verifie`, comme
  parole du manuel.
- Correction : légende « keeps part of it from leaving », étiquette « part of the heat / stays in »,
  phrase-pont « keep part of it from leaving ». **Corrigé et revérifié** (largeur de l'étiquette ≈ 85 px,
  centrée en x = 262, dans le `viewBox`).

### MINOR 3 — anglais non idiomatique dans le cours

- Fichier : `cours.md` § « Predicting the future… », `::: propriete` : « The problem won't go away
  alone. » → « The problem won't go away by itself. » **Corrigé et revérifié.**

### MINOR 4 — calque dans un énoncé

- Fichier : `exercices/01-pratique.json`, « Complete: "After weeks of heavy rain, the river left its
  bed, and ………… covered the fields." » : « left its bed » calque « sortir de son lit ».
- Correction : « the river rose, and ». **Corrigé et revérifié** (clé « flooding » inchangée, seule
  réponse : drought et desert contredisent la pluie, carbon dioxide ne couvre pas un champ).

### MINOR 5 — deux items de vocabulaire en miroir partiel (laissé)

- Fichiers : `01-pratique.json` « After weeks of heavy rain… » (clé flooding ; flooding, drought,
  desert, carbon dioxide) et `03-revision.json` « For two years not a drop of rain fell… » (clé
  drought ; flooding, drought, ocean, desert).
- Problème : la même paire de contraires et trois options communes, clés inversées. Les deux items
  testent pourtant deux mots différents, dans deux exercices différents : pas un doublon au sens strict.
- Laissé : une réécriture de la question de révision serait possible (tester desert ou sea level) mais
  ne s'impose pas.

### MINOR 6 — distracteurs de la chaîne sans étiquette (laissé)

- Fichier : `03-revision.json`, « Which chain follows the text, from the cause to its effects? » : les
  trois distracteurs (ordre inversé, maillons mélangés) ne portent aucune étiquette.
- Problème : aucune étiquette du registre ne convient. `english.cond.condition-et-resultat-confondus`
  parle de la proposition en if, absente ici ; `english.link.cause-et-consequence-inversees` donnerait
  la règle de because / so, absente aussi. Une étiquette dont la correction parle d'autre chose est pire
  que pas d'étiquette.
- Laissé. **Question pour le propriétaire** : créer au registre une étiquette de lecture du type
  `english.read.cause-et-effet-inverses` (« Tu lis la chaîne à l'envers : la cause vient d'abord »),
  utilisable ici et par la boss « cause in the if part ». Hors périmètre d'un auditeur de chapitre.

## Cours et résumé

- 8 sections de notion + mur des pièges (≤ 8 notions). Patron respecté dans chaque section : ancrage,
  question, définition, représentation (tableau ou figure), exemple pas à pas avec le pourquoi, piège
  corrigé, propriété ou méthode avec cas limite, `::: verifie`, `::: retenir`. Chaque exemple, piège et
  vérification re-résolu : tous justes.
- Aucune contradiction tableau / exemple / piège / résumé ; `resume.md` reprend une puce par section,
  sans matière nouvelle. Rendu Markdown : pas de `> - `, pas de `>` seul, ligne vide entre chaque
  tableau et `:::`.
- Fidélité à la fiche : activités 1.1 à 1.4, 2 (projet, quatre questions, « at least three times ») et
  3 (grille de 14 mots, cloze à 5 blancs) décrites comme dans la fiche ; grammaire (If + present simple
  → future) et fonctions (expressing an opinion, predicting) couvertes ; pages 117-119 et `sources[]`
  justes. Les mots soulignés de l'Activity 1.2 ne sont pas nommés par la fiche : le cours présente les
  six appariements comme « expressions du paragraphe », sans dire qu'ils sont soulignés — acceptable.

## Bilan

| Sévérité | Trouvés | Corrigés |
| -------- | ------- | -------- |
| BLOCKER  | 0       | 0        |
| MAJOR    | 1       | 1        |
| MINOR    | 6       | 4        |

Verdict : **conforme après corrections**.

## Contrôles relancés

Depuis `/home/user/engine`, après corrections :

- `npm run -s content:check` : 0 erreur (136 sujets validés, registre 1710 étiquettes).
- `npm run -s content:qa:strict -- --subject english-1ere-sec` : 0 erreur, aucune clé suspecte.
- `npm run -s content:figures:check` : figures OK.
- `npm run -s content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue
  0/184, paires proches 0, candidats gabarit 0, patron de notion 0 en recul.
- `npx prettier --check` (chemin absolu du chapitre et de ce rapport) : conforme.
