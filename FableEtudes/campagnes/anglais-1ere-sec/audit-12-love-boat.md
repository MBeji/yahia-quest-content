# Audit à l'aveugle — `english-1ere-sec/12-love-boat` (leçon 12, Love boat, pp. 50-52)

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité :
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 12, appendice Functions,
Bornes de scope, Incertitudes, Vocabulaire (L12).

## 1. Re-résolution à l'aveugle

23 questions re-résolues sans regarder `correctOption` (quiz 5, pratique 6, boss 6, révision 6).
Mes 23 réponses coïncident avec les 23 clés : **0 clé fausse**.

## 2. Point demandé — couples célèbres de l'Activity 1

- La fiche ne donne que la liste des quatorze noms et la consigne « dire qui était amoureux de qui,
  ce qui était particulier dans cet amour ». Le cours le dit tel quel (« Your first task is to say who
  was in love with whom ») et ne prétend nulle part que le manuel apparie les noms : **rien n'est
  attribué au manuel à tort**. L'appariement et la colonne « Where the story comes from » sont de
  la culture générale de l'auteur.
- Faits culturels vérifiés, tous justes : Kaïs (Qays ibn al-Mulawwah) est bien « Majnûn Laylâ », le
  fou de Leila ; Antar (Antara ibn Shaddad), poète-chevalier, aimait sa cousine Abla (fille de son
  oncle paternel) ; la Mu'allaqa de Tarafah ibn al-'Abd s'ouvre sur le nom de Khawla (« li-Khawlata
  atlâlun… ») ; Romeo and Juliet et Hamlet sont de Shakespeare ; Antoine, général romain, et
  Cléopâtre, reine d'Égypte ; Paul et Virginie est un roman français (Bernardin de Saint-Pierre,
  1788). La phrase « something stood between the two lovers, a family, a war, the sea or death »
  est prudemment introduite par « Most of these loves » : juste (Tarafah et Khawla, convention du
  prélude amoureux, n'a pas d'obstacle connu, d'où le « most »).
- `coursePitfalls` : les 5 tags déclarés existent dans `content/misconceptions.json`, ainsi que les
  9 `misconceptionTag` portés par les options.

## 3. Constats

### MAJOR

1. **`exercices/02-boss.json` — « You want your partner to choose between going up on the deck and
   staying in the cabin. Which question is correct? »** Le distracteur _Would you rather go up on the
   deck than stay in the cabin?_ est une question anglaise grammaticale (question fermée « préfères-tu
   X plutôt que Y ? ») : un élève avancé peut la juger « correcte », la clé devient discutable.
   Correction : remplacé par _Would you rather going up on the deck or staying in the cabin?_ (tag
   `english.verb.base-verbale-deformee`), faux sans ambiguïté ; explication réécrite pour réfuter le
   nouveau texte. **Corrigé et revérifié** (re-résolue à l'aveugle : seule _Would you rather go up on
   the deck or stay in the cabin?_ est juste ; clé `a` inchangée, pas la plus longue).
2. **`cours.md` § « Would you rather… or…? » — piège « Yes, I would. » sans tag du registre.** Le
   piège n'est encodé par aucun tag de `coursePitfalls` et le distracteur _Yes, I would._ (boss,
   « Would you rather just read the novel or read it and write a report? ») n'en porte pas : aucun tag
   existant ne décrit « répondre oui/non à une question alternative ». **Non corrigé** : créer un tag
   suppose d'éditer `content/misconceptions.json`, hors de mon périmètre. Proposition à l'orchestrateur :
   `english.question.oui-non-a-une-question-alternative` (fr : « Tu réponds Yes/No à une question qui
   offre deux choix avec or : la réponse choisit l'un des deux. »), à ajouter à `coursePitfalls` et à
   l'option `b` de cette question boss.

### MINOR

3. **`cours.md` § « The story, in the order it happens », étape 5** — « He understands what she
   really means » : la fiche dit que la réponse « signifie en réalité » _grandis avant qu'on se moque
   de toi_, pas que le garçon le comprend sur le moment. Remplacé par « What she really means is: grow
   up before somebody laughs at you. » **Corrigé.**
4. **`exercices/02-boss.json` — « …How would you describe her answer? »** Deux distracteurs étiquetés
   « Rude: » alors que la question 8 du manuel propose _romantic, realistic or impolite_. Étiquettes
   passées à « Impolite: » (terme du manuel), explication alignée (« both impolite answers »).
   **Corrigé et revérifié** (seule « Realistic: she knows this love has no future. » est juste).
5. **`exercices/03-revision.json` — « A classmate's Report Card says under Feelings… What should he
   change? »** Genre supposé (« he », « his opinion ») sans nécessité. Énoncé → « What should your
   classmate change? », option → « Move it to My impressions: it is an opinion. ». **Corrigé et
   revérifié** (clé `d` inchangée, pas strictement la plus longue).
6. **`exercices/01-pratique.json` — « What did the narrator do before he got on the boat? »,
   explication** — « His father is the one waiting in America, so nobody buys him a ticket » : logique
   bancale et non fondée sur la fiche. Remplacé par « Nothing in the text speaks of a ticket for his
   father, who is the one inviting him to America ». **Corrigé.**
7. **`chapter.json` `sources[]`** — les faits culturels de l'Activity 1 (appariements, origines) ne
   venaient d'aucune source déclarée. Ajout d'une ligne « General knowledge, not given by the pupil's
   book (Activity 1 lists only the fourteen names) » qui nomme les œuvres. **Corrigé.**
8. **`exercices/02-boss.json` — « …she answers: "this can never be". What does this refer to? »**
   (difficulté 3) rejoue l'`::: exemple` du cours (même texte, même candidat « the prince », même
   réponse) et le résumé. Ce n'est pas un `::: verifie` ; la question teste la question 7 du manuel,
   que l'élève ne peut lire qu'à travers le cours. **Laissé**, signalé : difficulté 3 surévaluée.
9. **Prettier** — 5 fichiers du chapitre (cours + 4 JSON) n'étaient pas au format ; `prettier
   --write` appliqué. **Corrigé.**

### Rien à signaler

Cours : patron de notion respecté (accroche-question, définition, exemple à pas justifiés, piège,
propriété, vérifie, retenir) sur les six sections théoriques ; exemples et vérifies re-dérivés justes
(16/32, 40 → 20, _Karim would rather read…_, _two-week holiday_) ; anglais correct ; rendu Markdown
propre ; 6 notions. Résumé fidèle au cours. Fidélité à la fiche : récit, citations, questions 2-10,
Report Card, Activity 4 et grammaire _'d rather_ conformes ; vocabulaire L12 (deck, cabin, passenger,
delicate, porcelain, undying, declaration, romance) couvert ; pages 50-52 et appendice Functions
pp. 128-129 justes. Aucun doublon avec les chapitres 01-13. Aucune clé strictement la plus longue.

## 4. Contrôles (après corrections)

- `content:check` : vert (136 matières).
- `content:qa:strict -- --subject english-1ere-sec` : « no suspicious answer keys flagged », 0 erreur.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 0/92, paires proches 0,
  gabarits 0, patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/12-love-boat` : vert.

## Verdict

**Conforme après corrections** — 23 questions re-résolues, 0 clé fausse ; MAJOR 2 (1 corrigé, 1 en
attente d'un tag du registre) ; MINOR 7 (6 corrigés, 1 laissé).
