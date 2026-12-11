# Audit à l'aveugle — `english-1ere-sec/13-a-diary` (leçon 13, A diary, pp. 53-56)

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 13, Vocabulaire officiel (L13),
Bornes de scope, Incertitudes.

## 1. Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6), sans regarder `correctOption`.
**23/23 concordantes, 0 clé fausse, 0 question à deux réponses défendables.**
Mesure stricte « clé strictement la plus longue » : 0/23. Aucune explication ne cite une option par
son rang. Aucun doublon avec les chapitres 01-12 (comparaison automatique des énoncés + recherche
ciblée cinquain / acrostiche / pronoms « X and I »).

## 2. Constats

### BLOCKER

Aucun.

### MAJOR

1. **`quiz.json` — « The writer of a diary speaks about the whole family, the writer included.
   Complete: "___ stayed in the kitchen all night." »** — rejoue presque mot pour mot le `::: verifie`
   de la notion « Writing in the first person » (_The family stayed in the kitchen… → **We** stayed in
   the kitchen_) : l'élève qui vient de lire le cours recopie la réponse sans raisonner.
   **Correction** : la question teste désormais la colonne objet, enseignée dans le même tableau et
   jamais vérifiée ailleurs — _"After the worst night, the neighbours came to see ___."_, options
   _we / us / our / them_, clé **us**, explication réécrite (us objet après _see_ ; we sujet ; our devant
   un nom ; them exclut l'auteur). **Corrigé et revérifié** (re-résolu à l'aveugle : _us_, une seule
   réponse défendable ; clé non la plus longue).
2. **`cours.md` (piège « Went into the garden. »), `resume.md` (Short sentences), mur des pièges,
   `exercices/02-boss.json` (explication de « Which of these is a complete short sentence… »)** —
   règle énoncée en absolu à tort : « English never does: every sentence keeps its subject » / « An
   English sentence never drops its subject ». Faux pour l'impératif, que le cours emploie lui-même à
   chaque ligne (_Look at the heading_, _Find its class_…). **Correction** : « every statement keeps its
   subject… Only an order, like _Look at the nest!_, has no subject » (cours), « An English statement
   always keeps its subject; only an order (_Look!_) has none » (résumé), « statement » dans le mur des
   pièges et dans l'explication du boss. **Corrigé et revérifié.**

### MINOR

3. **`exercices/02-boss.json` — « Which of these is a complete short sentence, built on subject +
   verb + complement? »** — sa clé _We stayed in the kitchen all night._ redoublait le même `verifie`
   (et l'ancienne question 5 du quiz). **Correction** : jeu d'options réécrit sur _We waited at home
   until morning._ (distracteurs : sans sujet / sans sujet ni verbe / deux noms sans verbe),
   explication alignée. **Corrigé et revérifié** (re-résolu : clé c, seule phrase complète ; clé non
   la plus longue).
4. **`cours.md`, notion « The words of war and danger »** — l'introduction présentait toutes les
   définitions du tableau comme celles de la grille de mots, en italique comme des citations, alors
   que _a shaking of the ground_ vient de la question 4 du Day 2 et que plusieurs définitions sont
   reformulées (la fiche ne donne que des paraphrases françaises de la grille ; _the contrary of
   "live"_ y devient _not alive any more_). **Correction** : l'introduction nomme les deux sources
   (grille + question 4 du Day 2), les définitions ne sont plus en italique de citation, et une phrase
   précise « The definitions are given here in simple words ». **Corrigé et revérifié.**

### Remarque pour le propriétaire (aucune modification du chapitre)

5. **Cinquain WRITERS : 4 ou 5 lignes ?** La fiche (activité 4) parle de « Quatrain **WRITERS** » et
   ne met dans les guillemets que quatre lignes, _WRITERS_ restant hors citation ; le chapitre compte
   _WRITERS_ comme ligne 1 et décrit un cinquain de cinq lignes. Les questions du manuel tranchent en
   faveur du chapitre : 4.1 d « point commun aux lignes 3 et 4 » n'a de sens qu'avec _WRITERS_ en
   ligne 1 (lignes 3-4 = les deux lignes en _-ing_), 4.1 b parle **des** lignes sur le sujet (1 et 5),
   et 4.2 demande d'écrire « son propre **cinquain** ». Je garde donc le chapitre tel quel ; le mot
   « Quatrain » de la fiche mériterait une vérification sur le scan p. 56 (Drive `cnp-officiel`),
   inaccessible à cet audit.

## 3. Cours et résumé — points vérifiés sans défaut

- 8 notions (≤ 8), chacune au patron (accroche, question, définition / propriété / méthode,
  tableau, exemple pas à pas, piège, `verifie`, `retenir`) ; le mur des pièges reprend les six pièges.
- Aucune contradiction tableau / exemple / piège / résumé (opposés par classe, survive / save,
  scared → despair → hope, colonnes I / me / my, cadre du cinquain).
- Fidélité à la fiche : six entrées conformes (Day 1 à Day 6), définition du journal à trous
  reconstituée avec _happenings – day – yourself_, dix paires d'opposés exactes, liste de sentiments
  de la question 5 b, six consignes du Day 7, grammaire « sans encadré formel » non présentée comme une
  règle du manuel. Aucun lieu, date ou pays inventé ; genre de l'auteur du journal non supposé.
- Rendu Markdown : pas de `> - `, pas de `>` seul, pas de gras sur deux lignes, ligne vide entre
  chaque tableau et le bloc suivant.
- `chapter.json` : pages 53-56 et `sources[]` justes.

## 4. Contrôles

Relancés après corrections, depuis `/home/user/engine` :

- `content:check` : ✓ english-1ere-sec, 13 chapitres, 39 exercices, 234 questions ; 0 erreur.
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓.
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0/92,
  positions de clé équilibrées, 0 paire proche, 0 gabarit, patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/13-a-diary` : 5 fichiers n'étaient pas formatés à
  la livraison (dont 01-pratique et 03-revision, non touchés par l'audit) ; `prettier --write`
  appliqué (alignement des tableaux et des tableaux JSON uniquement), puis ✓.

## 5. Verdict

**Conforme après corrections** — 23 questions re-résolues, 0 clé fausse ; BLOCKER 0, MAJOR 2/2
corrigés, MINOR 2/2 corrigés ; une remarque de fiche (« Quatrain ») laissée au propriétaire.
