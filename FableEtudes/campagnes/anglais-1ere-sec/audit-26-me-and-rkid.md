# Audit à l'aveugle — `english-1ere-sec/26-me-and-rkid` (Me and R'Kid)

Date : 2026-12-12 · Auditeur indépendant (contexte vierge), brief `auditor.md` · Source de vérité :
fiche `programmes-officiels/programme/1ere-sec/anglais.md`, leçon 26 (p. 94-97), Vocabulaire officiel
(L26), Incertitudes (⚠ L26 : 4 titres pour un nombre de parties incertain).

Consigne particulière : thème de la drogue chez un frère aîné — vérifier l'absence de toute
description de produit, dose, mode de consommation ou effet, que rien ne rend la drogue attirante, le
ton pour des élèves de 15 ans, et qu'aucun long passage du poème n'est recopié (seuls les fragments
donnés par la fiche).

## Constats (au fil de l'eau)

### Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) : **0 clé fausse**. Une question à
deux options défendables (voir B-1). `content:tranche` avant correction : clé strictement la plus
longue 0/23, positions a 5 · b 7 · c 4 · d 7, 0 paire proche.

### BLOCKER

- **B-1 — `exercices/02-boss.json`, « You want to ask your grandmother about the habits of her
  childhood. Which question is correct? »** — le distracteur « Used you to sleep in your sister's
  room? » est une forme interrogative qui existe (anglais britannique soutenu, vieilli : les grammaires
  de référence la donnent). Un élève ou un parent armé d'une grammaire peut la défendre : deux options
  défendables face à « Which question is correct? ». Correction : distracteur remplacé par « Did you
  use to slept in your sister's room? » (erreur distincte : -ed sur le verbe après _to_, déjà
  enseignée par le cours et par la boss « Which sentence is correct? »), explication alignée.
  **Corrigé et revérifié** (une seule juste : « Did you use to sleep in your sister's room? »).

### MAJOR

- **M-1 — contradiction interne « first line » (cours, résumé, quiz, pratique, chapter.json).** Le
  cours appelle « the first line » à la fois « Me and R'Kid, my dad and mum » (tableau, exemple,
  piège, résumé, explications du quiz « Who are the two main characters of the poem? » et de la
  pratique « Who is R'Kid in the poem? » / « Which title fits part 1? ») et « life was good fun »
  (vérifie « Which words of the first line show how the poet felt… »). La fiche donne
  « In the late Eighties, life was good fun, Me and R'Kid, my dad and mum… » sans la coupe des vers :
  les deux ne peuvent pas être tous deux « le premier vers », et le découpage n'est pas attesté.
  Correction : « the opening lines » partout (9 occurrences, 5 fichiers). **Corrigé et revérifié.**

### MINOR

- **m-1 — `cours.md`, méthode « Three parts, three titles »** : « Find the words of time:
  _in the late Eighties_, _in the Nineties_ » donne _in the Nineties_ comme mots du poème ; la fiche
  ne cite que « In the late Eighties » (les années 90 n'y sont qu'en français). Correction : « the
  poem opens _In the late Eighties_, and part 2 takes you into the Nineties ». **Corrigé.**
- **m-2 — `cours.md`, section « Did you use to…? »** : « the d stays in used only in the
  affirmative » contredit le cas limite _I never used to_ (sens négatif, d conservé). Correction :
  « only when there is no did, as in the affirmative » (aligné sur le résumé). **Corrigé.**
- **m-3 — `cours.md`, introduction** : « The questions of the lesson never ask about drugs » affirme
  en absolu ce que fait le manuel. Correction : « In this chapter, the questions never ask about
  drugs ». **Corrigé.**
- **m-4 — `cours.md`, méthode des pronoms** : règle sans cas limite (R-6). Ajout : _they_ et _we_
  peuvent renvoyer à plusieurs personnes, les garder toutes. **Corrigé.**
- **m-5 — `exercices/01-pratique.json`, « What did the little brother do? » (join in)** : rejouait
  presque mot pour mot l'exemple du cours (enfants qui jouent dans la rue, le petit frère les
  rejoint). Réécrite : « When the class started to sing for the teacher's birthday, Sami quickly
  joined in. What did Sami do? » (clé c inchangée : « he sang with the class »). **Corrigé et
  revérifié.**
- **m-6 — `exercices/02-boss.json`, « What does relating mean here? »** : rejouait l'exemple du
  tableau de vocabulaire (« She related her first day at school »). Réécrite avec Grandfather et son
  premier voyage en train, clé a inchangée (« telling »). **Corrigé et revérifié.**
- **m-7 (laissé)** — `exercices/01-pratique.json`, « Which feeling do his words show? » (despair) :
  reprend exactement les indices du tableau des sentiments (_it's all over_, _nothing can help now_).
  Reconnaissance voulue en pratique d2 ; acceptable.
- **m-8 (laissé)** — `cours.md`, « Part 2 … the family is hurt » : inférence non écrite dans la
  fiche, mais portée par le titre officiel _An unhappy family event_. Acceptable.

### Thème sensible (consigne particulière)

- **Drogue** : le mot n'apparaît que dans « falls into drugs » (cours, résumé, chapter.json,
  explications). Aucun produit, aucune dose, aucun mode de consommation, aucun effet ; lignes
  d'entraînement centrées sur la famille (visites au « centre », lettres, « Is he safe? »,
  rehabilitation = retour à une vie normale). Rien ne rend la drogue attirante ; la fin est le retour,
  pas la consommation. Ton juste pour des élèves de 15 ans. **Conforme.**
- **Citations du poème** : seuls les fragments donnés par la fiche (« In the late Eighties », « life
  was good fun », « Me and R'Kid, my dad and mum », « Mum used to smile », « So don't cry for me, cos
  R'KID IS BACK! »). Après m-1, plus aucun mot attribué au poème hors fiche. **Conforme.**
- **Incertitude de la fiche (4 titres)** : le cours ne nomme pas le titre douteux (« An interesting
  competition ») et le dit seulement à écarter s'il ne résume aucune partie ; aucune question ne
  l'utilise (le distracteur de la pratique est « A brother in danger »). **Conforme.**

### Contrôles relancés (depuis `/home/user/engine`, après corrections)

- `content:check` : ✓ (136 matières, 0 erreur).
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte, 0 erreur sur le chapitre.
- `content:figures:check` : ✓.
- `content:tranche -- --changed --fresh --strict-lessons` : ✓ (chapitre 26 : 0 clé strictement la
  plus longue ; patron de notion 0 en recul ; 0 paire proche).
- `npx prettier --check` (chemin absolu du chapitre) : ✓.

### Bilan

23 questions re-résolues · 0 clé fausse · BLOCKER 1/1 corrigé · MAJOR 1/1 corrigé · MINOR 8 (6
corrigés, 2 laissés). **Verdict : conforme après corrections.**
