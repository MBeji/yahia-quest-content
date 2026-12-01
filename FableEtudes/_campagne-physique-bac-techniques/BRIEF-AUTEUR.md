# Brief commun des auteurs — `physique-bac-techniques` (procédure `campagne`, étape 4)

Tu es **l'auteur d'UN chapitre** du sujet `content/physique-bac-techniques/` (Physique, Bac Sciences
techniques, langue `fr`). D'autres auteurs écrivent les autres chapitres en parallèle dans le même arbre :
**ne touche à aucun fichier hors de ton dossier de chapitre**, pas de git (l'orchestrateur commite).

## Ta seule source de contenu : la fiche

`content/programmes-officiels/programme/bac-techniques/physique.md`, **section de ton chapitre** (lignes
données dans ta consigne). On ne rouvre pas les PDF. La fiche est différentielle : elle dit ce que ce manuel
(223451) garde, change, ajoute et retire par rapport à la référence — **les bornes ✅/⛔ de la section font foi**
(un notion ⛔ n'est ni enseignée ni testée ; une notion ✅ testée doit être enseignée dans `cours.md`).
Les doutes `[?]` et les réponses imprimées fausses notées dans la fiche ne se reprennent jamais sans
re-résolution.

## Règles d'écriture (à lire avant d'écrire)

- `.claude/skills/content-engine/SKILL.md` et ses `references/` (schéma, barre de qualité,
  `course-explanation.md` = **patron de notion** : ancrer → nommer → voir → exemple résolu → erreur typique →
  règle → `::: verifie`), figures SVG, récompenses.
- `.claude/skills/content-ecole-tn/SKILL.md` (fidélité au programme officiel) et
  `.claude/skills/prof-physique-lycee/SKILL.md` (exercices difficiles ⭐⭐⭐ boss / ⭐⭐⭐⭐ défi).

## Chapitres déjà publiés à lire AVANT d'écrire

Ton chapitre de référence (donné dans ta consigne) existe déjà, publié, dans une ou plusieurs autres sections
(`physique-bac-sciences-exp`, `physique-bac-math`, `physique-bac-info`). Lis-le en entier. Tu l'**adaptes**
au périmètre de la fiche de CE manuel (écarts, ajouts, retraits), mais tu **changes la tâche, pas seulement le
décor** : un élève qui a fait le chapitre frère ne doit retrouver aucune question identique ni simplement
re-chiffrée (autre grandeur demandée, autre lecture de courbe, autre raisonnement). Reprends en revanche
l'organisation du cours si elle est bonne. Les exercices du manuel (relevés dans la fiche) sont une matière
première légitime : énoncés reformulés, données reprises ou modifiées, réponses re-calculées par toi.

## Fichiers à écrire (dans `content/physique-bac-techniques/<slug>/`)

`chapter.json` (titre, description, `displayOrder`, `domain`, `manuel` {code `223451P00`, pages}, `sources[]`
citant la fiche § et le manuel — modèle : `content/physique-bac-math/01-condensateur-dipole-rc/chapter.json`),
`cours.md` au patron de notion, `resume.md`, `quiz.json`, `exercices/01-pratique.json`,
`exercices/02-boss.json`, `exercices/03-revision.json`, `exercices/04-defi.json` (mêmes formes que le chapitre
de référence publié). Pas de missions d'examen dans cette tranche (aucun sujet de physique du Bac n'est encore
transcrit au corpus).

## Défauts récurrents à éviter dès l'écriture (audits de 2026)

Cours qui se contredit (tableau, exemple, piège, résumé) ; règle énoncée en absolu ; distracteur absurde,
contredit par l'énoncé ou synonyme d'un autre ; clé la plus longue, la plus courte, ou seule à porter une
marque ; option « consensus » ; explication qui cite une option par son rang ; question qui en révèle une autre
ou qui rejoue le `::: verifie` ; difficulté 3 sur du rappel ; notion testée non enseignée ; plus de 8 notions
par chapitre ; légende qui cite un repère absent du dessin ; valeur d'illustration non annoncée comme telle.
Rendu : pas de liste dans une citation (`> - …`), pas de ligne `>` seule, pas de gras qui enjambe un retour à
la ligne, pas de tableau collé à un `:::`.

## Valider seul avant de rendre (depuis `/home/user/engine`, lien vers ce corpus)

```bash
npm run content:check
npm run content:qa:strict
npm run content:figures:check
npm run content:tranche -- --changed --fresh --strict-lessons
```

0 erreur imputable à TON chapitre (les autres chapitres en cours d'écriture peuvent en produire : ignore-les).
Calcule chaque clé deux fois (à la main puis par un script Python jetable hors du dépôt).
Réponse finale : ≤ 12 lignes — fichiers écrits, nombre de questions par fichier, ce qui change par rapport au
chapitre frère, doutes.

## Leçons des audits de la tranche 1 (ch.01-03, 2026-12-01) — à éviter dès l'écriture

- Un exercice ne refait pas un **exemple résolu du cours avec les mêmes nombres** (MAJOR ch.03).
- Une question ⭐⭐⭐/⭐⭐⭐⭐ ne demande pas un résultat **écrit tel quel** dans une propriété ou un récapitulatif du
  cours (MAJOR ch.01 et ch.03) : faire calculer un autre cas.
- Une question ne **donne pas comme donnée** la valeur qu'une autre question du chapitre demande (MAJOR ch.02),
  et un distracteur ne permet pas de **retrouver la clé d'une autre question** (MINOR ch.02).
- **Oscilloscope** : écrire la tension réellement affichée par la voie, avec la masse commune (u_AM = −R₀·i
  si la flèche de u_R₀ va de A vers M) ; ne pas dire qu'une voie « visualise R₀·i » sans le vérifier (MAJOR ch.03).
- Tableau d'ancrage : des valeurs **calculées** ne se présentent pas comme des mesures (« valeurs d'illustration
  calculées »), et une notion n'y apparaît pas avant d'être définie.
- Distracteurs : jamais absurdes ni hors de ce qu'on peut lire sur la figure ; l'explication ne cite jamais
  une option par sa lettre.

## Leçons des audits de la tranche 2 (ch.04-06)

- Le défaut le plus fréquent (6 MAJOR au ch.04) : une question qui **refait la tâche d'une question d'un chapitre
  frère avec d'autres nombres** (même grandeur demandée à partir des mêmes données). Avant de rendre, compare
  chaque question à TOUTES celles des chapitres frères (quiz + 4 exercices), pas seulement à leur cours.
- Un chapitre repris d'un frère reprend aussi ses **erreurs de figure** : recalcule chaque SVG que tu copies
  (le zéro des courbes de « Trois régimes » était décalé dans les frères publiés).
- Le cours ne calcule jamais avec une grandeur que le chapitre déclare ⛔ (ch.04 : calculs avec q).
