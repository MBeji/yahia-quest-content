# Audit à l'aveugle — `english-1ere-sec/22-family-matters`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon **22. Family matters** (p. 81–84),
Bornes de scope, Incertitudes, Vocabulaire officiel (L5 : get on well with, freedom), appendice.

## Re-résolution à l'aveugle

23 questions re-résolues sans regarder `correctOption` (quiz 5, pratique 6, boss 6, révision 6) :
**23/23 concordent avec la clé, 0 clé fausse, 0 question à deux réponses défendables.**
Aucune explication ne cite une option par sa lettre. Aucun doublon de question avec les chapitres
01 à 25 (comparaison automatique énoncés + options, puis lecture des paires proches ; le « Find the
error » DO's/DON'Ts du boss 16 porte sur les modaux, pas sur l'impératif).

Mesure de forme (stricte) : la clé est la plus longue dans **0/23** questions, mais elle est
**strictement la plus courte dans 14/23** (quiz 3/5, pratique 5/6, boss 5/6, révision 1/6).

## Points signalés par l'auteur

- **Réponse à la lettre A** : rien n'est attribué au manuel. Le cours dit « The book prints no
  answer to Letter A », l'exemple est présenté comme « how one pupil could start », le résumé et
  `chapter.json` parlent d'une réponse « your own ». Conforme à la fiche (« une seule réponse
  fournie », Activity 3 : écrire la réponse à la lettre restée sans réponse). **Rien à corriger.**
- **Boss, question 1 trop proche du `::: verifie` de la section 1** : confirmé, voir MAJOR 2.

## Constats

### MAJOR 1 — tout le chapitre : la clé est la plus COURTE (14/23)

- **Problème** : la clé était strictement l'option la plus courte dans 14 questions sur 23 (61 %,
  le hasard est à 25 %). C'est un indice de forme pour tout le chapitre : un élève qui choisit
  toujours la réponse courte gagne souvent. La jauge `content:tranche` ne mesure que la clé la plus
  longue, elle ne voyait rien.
- **Correction** : longueurs rendues homogènes dans 10 questions (on allonge un peu la clé ou on
  raccourcit des distracteurs, sans changer le sens) :
  quiz « Two letters were written to Melissa… » (clé « Letter B: the reply speaks about your
  mother. », distracteurs raccourcis) ; quiz « According to the reply to Letter B, why is the mother
  so strict? » (distracteur « She does not love her daughter any more. ») ; pratique « In Letter A,
  what happens when the girl of 15 asks… » (distracteurs « He gives her more freedom. », « He sits
  down calmly to explain. ») ; pratique « Which DON'T is correct? » (distracteur « Never to
  answer… » remplacé par « Not answer your parents rudely. », explication mise à jour) ; pratique
  « The printed reply to Letter B both explains and advises… » (clé « Sit down calmly with your
  mother and explain. ») ; boss « Key 3 says that parents and children all have rights… » (clé
  « Don't try to get all that you want from them. ») ; boss « Imagine a new reply on the page… »
  (distracteur « Letter B: the girl feels desperate and lonely. ») ; boss « You are writing the
  missing answer to Letter A… » (voir MINOR 3) ; boss « Your father says: "Stay at home this
  evening." » (distracteur « You're wrong, dad, so let me tell you my plan. ») ; révision
  « Imagine the daughter of Letter B shouts… » (clé « No: shouting shows that she is neither calm
  nor mature. »). Il reste 4 clés les plus courtes, imposées par la grammaire (« Be » contre
  « Are / Being / You are » ; « Offer… » contre « You offer / To offer / Offering » ; « Don't
  shouting » ; « They spoil it. », 1 à 2 caractères d'écart) : 4/23 = 17 %. Clé la plus longue :
  0/23.
- **Statut** : corrigé et revérifié (les 10 questions re-résolues à l'aveugle : 10/10 concordent).

### MAJOR 2 — `02-boss.json`, « A classmate says: "Talking about your problems to your parents always helps." Which answer disagrees only with the absolute word? »

- **Problème** : la question rejoue le `::: verifie` de la section 1 : même énoncé (le n° 8), même
  mot absolu (always), même réponse (« It often helps, but not always »). L'élève qui a lu le cours
  recopie, il ne transfère pas. Le cas limite de la `::: propriete` donne aussi cette phrase.
- **Correction** : la question porte maintenant sur l'énoncé 1, « Get on well with your parents at
  any cost » : « Which answer keeps the idea but refuses only its absolute words? » Clé : « Getting
  on well with them matters, but not at any cost. » Distracteurs : rejet de toute l'idée (« …does
  not matter at all. »), accord (« Yes, at any cost, because they are your parents. »), autre débat
  (le classement : « Getting on well with your brothers matters more. »). Nouvelle explication.
- **Statut** : corrigé et revérifié (re-résolue à l'aveugle : b, une seule réponse défendable).

### MINOR 1 — `cours.md`, section « Two letters, one reply », `::: propriete` + quiz « Two letters were written to Melissa… », explication

- **Problème** : le cours dit « the reply speaks of no age at all ». Mais la réponse parle bien
  d'âge : « at the same age », et le chapitre lui-même cite « at your age » (pratique, explication
  contre conseil). Le cours se contredit.
- **Correction** : « the reply never gives an age in years » (cours) et « the reply never gives an
  age in years, while only Letter A says 15 » (explication du quiz).
- **Statut** : corrigé et revérifié.

### MINOR 2 — `cours.md`, section « What the reply explains… » + révision « The printed reply ends with what will follow… », option c

- **Problème** : « explain how you feel, politely » est donné comme le conseil de la réponse.
  La fiche dit seulement « s'asseoir calmement avec sa mère pour lui expliquer, poliment ». Le
  « how you feel » n'est pas attesté.
- **Correction** : « explain things to her, politely » (cours) ; option « Explain things to her
  politely. » (révision).
- **Statut** : corrigé et revérifié (la révision garde la clé a).

### MINOR 3 — `02-boss.json`, « You are writing the missing answer to Letter A. Which sentence fits the step "explain the parent's side"? »

- **Problème** : la clé « Your father probably worries when you go out. » recopie l'exemple de la
  section 7 (« He probably worries about you when you go out. »). La clé était aussi la plus courte.
- **Correction** : clé « Your father probably fears for you when you are out. ».
- **Statut** : corrigé et revérifié (c, une seule réponse défendable).

### MINOR 4 — laissés tels quels (choix motivé)

- Boss « Your father says: "Stay at home this evening." » est proche du `::: verifie` de la
  section 4 (même structure « That's a good idea, …, but let me… »). Laissé : le QCM teste la forme
  après _let me_ (to / -ing), que le verifie ne teste pas, et le contexte change.
- Révision « The printed reply ends with what will follow… » touche au `::: verifie` de la
  section 3 (le résultat). Laissé : le verifie fait produire, la question fait trier résultat et
  conseils.
- Boss « Imagine a new reply on the page… » reprend le mécanisme du verifie de la section 2 avec un
  autre indice (le respect, _him_) : vrai transfert, laissé.

## Fidélité à la fiche

Pages 81–84 et code 241104P00 justes ; `sources[]` justes. Les huit énoncés, les deux lettres, la
réponse, les six clés du cercle, les deux exemples DO / DON'T, la tâche PLANNING AHEAD (leçon 25)
sont fidèles à la fiche. Renvois aux autres leçons vérifiés (L5 get on well with, L16 should, L17
« Eat beans and lentils », L21 superlatif, L23 Health matters). Rien d'EXCLU n'est utilisé.
Rendu Markdown conforme (pas de `> - `, pas de `>` seul, gras sur une ligne, ligne vide avant
chaque `:::`). 7 notions + le mur des pièges.

## Contrôles relancés (depuis `/home/user/engine`)

- `content:check` : ✓ (136 matières validées).
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓.
- `content:tranche -- --changed --fresh --strict-lessons` : ✓ ; aucun signal sur
  22-family-matters (la paire proche signalée est dans 23-health-matters).
- `npx prettier --check` sur le chapitre : ✓.

## Bilan

23 questions re-résolues, 0 clé fausse. BLOCKER 0 · MAJOR 2 (2 corrigés) · MINOR 4 (3 corrigés,
1 groupe laissé avec raison). Verdict : **conforme après corrections**.
