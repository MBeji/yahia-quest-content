# Audit à l'aveugle — english-1ere-sec / 19-a-friend-i-could-never-forget

Date : 2026-12-11. Auditeur indépendant (contexte vierge).

## Constats

Périmètre lu : chapter.json, cours.md, resume.md, quiz.json, exercices/01-pratique.json, 02-boss.json,
03-revision.json ; fiche `programme/1ere-sec/anglais.md` § 19 (p. 70-74), Vocabulaire officiel, Bornes,
Incertitudes. 23 questions re-résolues à l'aveugle (quiz 5 + 6 + 6 + 6) : **0 clé fausse**, 0 clé
ambiguë. `content:tranche` avant correction : clé strictement la plus longue 0/23, paires proches 0.

### MAJOR

1. **03-revision.json — « One Christmas, what did Violet wait for from Helen, and did it come? »**
   Énoncé composé (quoi + est-ce venu) et clé « a Christmas card, and it never came » = union de deux
   moitiés des distracteurs (« a Christmas card » porté par une autre option, « it never came » par une
   autre) : l'option « consensus » se trouve sans lire le texte ; en plus « Christmas » de l'énoncé
   souffle « card ». Correction : énoncé simple « Near the end of the story, what was the first sign
   that something was wrong with Helen? », clé « No Christmas card came from Helen. », distracteurs
   chacun faux sur un seul axe (l'ordre : la lettre de John, qui est la nouvelle elle-même et vient
   après ; deux réponses sans appui dans le texte : un appel de Helen, des lettres devenues courtes),
   explication réécrite. Id de clé conservé (d).
2. **03-revision.json — « Amira and a girl in Canada send each other letters by post… What is the girl
   for Amira? »** Distracteur « a school friend, because they write every year » contredit par la
   prémisse de l'énoncé (« They have never met ») : éliminé à vue, il ne teste rien. Correction :
   « her snail mail, because the letters are slow » (confusion réelle enseignée : snail mail nomme le
   courrier, pas l'ami), explication mise à jour.

### MINOR

3. **02-boss.json — « Which sentence belongs in the opinion paragraph at the end of the summary? »**
   Le distracteur « In January, John wrote to Violet with sad news. » est mot pour mot la phrase (1) du
   `::: verifie` de la section « The summary, then your opinion ». Correction : « A few weeks later, a
   letter arrived from America. » (même rôle : un événement au simple past).
4. **cours.md § Pen-friends** — « The first two columns tell the words apart » : c'est la seule
   colonne « How the words travel » qui départage (la phrase le dit elle-même ensuite). Correction :
   « The second column tells the friends apart ».
5. **cours.md § markers of time, exemple** — « In what year, about, did the friendship end? »
   (anglais maladroit). Correction : « In about which year did the friendship end? ».
6. **cours.md § markers of time, tableau** — la colonne « In the story of Violet and Helen » range
   « several weeks later » parmi les mots du récit, alors que la fiche ne transcrit le récit qu'en
   paraphrase française (« attend plusieurs semaines ») et que le récit raconté dans le cours ne
   l'emploie pas. Correction : en-tête « About Violet and Helen » (exemples, sans attribution au texte).
7. **quiz.json — « Complete: "Violet and Helen wrote to each other ___ fifty years." »** Même cadre
   (for / during / since + durée) que des items de quiz de 02-weve-made-it-to-the-top et
   03-queen-of-soul (au present perfect là-bas, au simple past ici). **Laissé** : c'est le piège propre
   du cours de cette leçon (pendant/depuis en narration), et le seul item qui teste « for + durée » dans
   le chapitre ; contexte et temps différents. À arbitrer seulement si la matière veut dédoublonner.
8. **quiz.json — « Which title covers the whole story of Violet and Helen? »** Proche de l'exemple
   résolu du cours (test des trois moments), mais clé et distracteurs différents. **Laissé**.

### Contrôles de fond sans constat

- Fidélité à la fiche : 19 mots de l'Activity 3 tous présents et justes ; déroulé du récit (1946,
  plusieurs semaines, Amérique, timbre, décennies, 38 ans sans téléphone ni rencontre, aéroport,
  plusieurs semaines, cuisine, fous rires, mal du pays, lettres continuées, carte de Noël manquante,
  lettre de John en janvier, 50 ans) conforme ; « aucun encadré de grammaire » respecté (le cours le
  dit) ; pages 70-74 et `sources[]` justes.
- Exemples, pièges et `::: verifie` re-dérivés (1946 + 50 ≈ 1996 ; 1946 + 38 = 1984 ; B, A, C ;
  later/ago ; look forward to + -ing ; assume ≠ assumer) : tous justes.
- Rendu Markdown : pas de `> - `, pas de `>` seul, tableaux séparés des `:::` par une ligne vide.
  8 notions (≤ 8). Résumé = miroir du cours, une puce par section.
- Difficultés non décroissantes, récompenses conformes au tableau canonique, aucune explication
  ne cite d'option par sa lettre ou son rang.

## Corrections appliquées

- Constats 1 à 6 : **corrigés et revérifiés** (les trois questions touchées re-résolues à l'aveugle :
  une seule option défendable chacune ; la clé réécrite du constat 1 n'est pas la plus longue).
  Le distracteur « John's letter arrived in January. » ne porte pas de tag (aucune étiquette du
  registre ne nomme l'erreur d'ordre en anglais) ; les deux autres portent
  `english.read.reponse-sans-appui-dans-le-texte`, déjà dans `coursePitfalls`.
- Constats 7 et 8 : laissés (justification ci-dessus).

## Contrôles relancés (depuis `/home/user/engine`)

- `content:check` : 136 matières validées, 0 erreur.
- `content:qa:strict -- --subject english-1ere-sec` : aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé la plus longue 0 %, paires proches 0,
  patron de notion 0 en recul.
- `npx prettier --check` (chemin absolu du chapitre) : conforme.

## Verdict

**Conforme après corrections** — 0 BLOCKER, 2 MAJOR (2 corrigés), 6 MINOR (4 corrigés, 2 laissés).
