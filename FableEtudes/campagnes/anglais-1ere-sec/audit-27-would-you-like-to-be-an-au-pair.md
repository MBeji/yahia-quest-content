# Audit à l'aveugle — `27-would-you-like-to-be-an-au-pair` (english-1ere-sec)

Date : 2026-12-12. Auditeur indépendant (contexte vierge). Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon **27** (p. 97-101), Bornes de scope,
Incertitudes, Vocabulaire officiel.

## Re-résolution à l'aveugle

23 questions re-résolues sans regarder la clé (quiz 5, pratique 6, boss 6, révision 6) :
**23/23 concordent**, aucune clé fausse, aucune double réponse. Longueur de clé : 0/23 strictement
la plus longue (`content:tranche`). Aucun doublon avec les chapitres 01 à 29 (recherche sur
want/would like + objet, let/make, scared, fire/sack, refuse) ; le seul recoupement est interne
(constat 2).

## Les deux choix signalés par l'auteur

- **let / make + base verbale (notion 2)** — retenu, conforme. La fiche ne nomme comme grammaire
  que _want / would like + objet + to_, mais les items 3 et 4 de l'Activity 1 (« ils ne me
  laisseront jamais abandonner l'école », « ils me font parfois faire des choses que je n'aime
  pas ») ne peuvent être transformés sans _let / make + personne + base verbale_ : la notion sert
  l'activité du manuel, elle n'est pas un ajout. Le cours ne l'attribue à aucun encadré (« There is
  no grammar box in this lesson ») et le renvoi à _let me explain_ de la leçon 22 est exact (cours
  du chapitre 22, l. 174). Seule réserve : `sources[]` ne disait pas d'où venait la notion (constat 6).
- **Réponses des mots croisés** — retenues, conformes. La fiche liste les définitions, sans
  corrigé (Bornes de scope : « pas de corrigés ») ; les réponses (few, punch, cry, ironing, remind,
  share, scared, promise, caught, sack/fire, refuse) se déduisent de la définition seule, et le cours
  les donne comme « a word that fits each clue », jamais comme la grille du manuel. Les deux
  définitions ambiguës (7. _One or two_, 10. _Change to_) sont omises à bon droit ; _Opposite of
  employ_ est enseigné avec ses deux réponses (sack / fire). Deux excès corrigés : une question qui
  prêtait à la grille du manuel une lettre qu'elle ne donne pas, et des formulations qui affirmaient
  le mot anglais du texte quand la fiche ne donne que la paraphrase française (constats 3, 5, 7).

## Constats

1. **MAJOR — `exercices/03-revision.json`, « Which adjective describes the relationship between
   Sandra and Valentina, with the right proof? »** L'explication affirme qu'elles « teach each other
   English and Italian » : faux selon la fiche (Sandra va **inscrire** Valentina au collège ;
   seule Valentina enseigne, l'italien). La réfutation de « Formal » (« wrong twice: a friend gave
   Valentina the agency's address ») est confuse. Correction : « Valentina is going to teach Sandra
   Italian » ; « Formal speaks of how they met, through an agency whose address a friend gave
   Valentina, and says nothing about how they get on now ». **Corrigé et revérifié** (clé
   « Friendly » inchangée, explication désormais fidèle).
2. **MAJOR — `exercices/02-boss.json`, « Complete: "Valentina's parents did not stop her: they **_
   her go to London, because they wanted her _** happy." »** Le second blanc rejoue mot pour mot le
   quiz « Valentina's parents wanted her **_ happy in London. » (même phrase, même clé \_to be_) :
   doublon de fait. Correction : second blanc → _wanted her _** languages* ; options let / learn,
   made / to learn, let / to learn, let to / to learn (ids et clé `c` conservés), explication
   réécrite. **Corrigé et revérifié** : re-résolue à l'aveugle → \_let / to learn*, seule défendable
   (_made_ grammatical mais contredit « did not stop her »).
3. **MAJOR — `exercices/02-boss.json`, « In the crossword, the answer to "Opposite of employ" has
   four squares, and its first square is an S shared with another word. »** L'énoncé prête à la
   grille du manuel une case S que la fiche ne donne pas, et l'explication affirme « Sandra sacked
   her Spanish au pair: that is the word in the story » alors que la fiche ne donne que « renvoyée ».
   Correction : grille hypothétique (« A crossword clue says "Opposite of employ". In this grid the
   answer has four squares, and its first square is an S given by another word. ») ; l'explication
   dit « It is what Sandra did to her Spanish au pair after the slap ». **Corrigé et revérifié** :
   clé _sack_ unique (fire éliminé par la lettre, hire synonyme, quit acte du salarié).
4. **MINOR — même question** : « quit is what a worker does when he decides » → « when they
   decide » (pas de genre supposé pour un sujet générique). **Corrigé.**
5. **MINOR — `exercices/03-revision.json`, « Complete: "Valentina finds the underground easy, but
   she is \_\_\_ of the traffic." »** L'explication affirmait « the text says she is scared » : la fiche
   ne donne que « elle a peur ». Correction : « it names the fear the traffic gives Valentina ».
   **Corrigé** (clé _scared_ inchangée, revérifiée).
6. **MINOR — `chapter.json` `sources[]`** : la provenance de la notion let / make et l'absence de
   corrigé des mots croisés n'étaient pas dites. Ajouté à la première source : items de l'Activity 1
   sur « letting and making », cadre que la fiche ne nomme pas comme grammaire enseignée ; réponses des
   mots croisés tirées des définitions, sans corrigé dans la fiche. **Corrigé.**
7. **MINOR — `cours.md`, tableau des mots croisés** : la colonne « In the story » présentait comme
   mots du texte des formulations anglaises que la fiche n'atteste qu'en français (sauf _punched the
   air_). En-tête → « The idea in the story ». **Corrigé.**
8. **MINOR — `exercices/03-revision.json`, « A pupil's table of Valentina's duties and rights has
   four lines. Find the error. »** L'option erronée était la seule à rompre le patron « she + verbe »
   (« her weekends are free… ») : indice de forme. → « Duty: she has free weekends for the sights. »
   (pas plus longue que les autres). **Corrigé et revérifié** (seule ligne fausse, clé `d`).
9. **MINOR — `cours.md` § London / `resume.md`** : la question 5 du manuel compte trois phrases à
   compléter ; la deuxième (_Oxford Street in London is known for…_) n'était pas modelée. Ajout d'une
   phrase dans le bloc `propriete` (« its clothes shops, since clothes are cheaper in Italy ») et
   dans le résumé. **Corrigé.**
10. **MINOR — laissé, pour mémoire** : le piège « She went to an employment agency » suggère
    « faux » (une _au pair agency_, adresse donnée par une amie) ; la fiche n'a pas de corrigé et une
    agence au pair est une sorte d'agence de placement — lecture plausible, non tranchée par la
    source. Le tableau des devoirs compte 3 lignes quand le manuel prévoit 4 cases (a-d) : la fiche
    ne dit pas quel quatrième devoir est attendu, rien à inventer.

## Cours et résumé

8 notions (plafond respecté), patron complet dans chaque section (ancrage, question, définition ou
règle, représentation, exemple raisonné, piège, propriété + cas limite, vérification, à retenir) ;
exemples, pièges et vérifications re-résolus : tous justes. Anglais correct. Aucun `> - `, aucun `>`
seul, ligne vide entre chaque tableau et `:::`. Résumé fidèle au cours, une puce par section.

## Contrôles relancés (depuis `/home/user/engine`)

- `content:check` : OK (136 matières validées).
- `content:qa:strict --subject english-1ere-sec` : aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche --changed --fresh --strict-lessons` : chapitre 27 à 0/23 clé strictement la plus
  longue après correction ; patron de notion 0 en recul.
- `prettier --check` (chemin absolu du chapitre) : conforme.

## Bilan

| Questions | Clés fausses | BLOCKER | MAJOR          | MINOR                                  |
| --------- | ------------ | ------- | -------------- | -------------------------------------- |
| 23        | 0            | 0       | 3 (3 corrigés) | 8 (6 corrigés, 2 laissés pour mémoire) |

Verdict : **conforme après corrections.**
