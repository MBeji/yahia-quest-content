# Brief commun des auteurs — `technologie-bac-techniques`, génie électrique (procédure `campagne`, étape 4)

Tu es l'auteur d'UN chapitre de `content/technologie-bac-techniques/` (Technologie, Bac Sciences techniques, partie **génie
électrique**, langue `fr`). D'autres auteurs écrivent en parallèle dans le même arbre : **aucun fichier hors de ton dossier de
chapitre**, pas de git.

## Source

La fiche `content/programmes-officiels/programme/bac-techniques/technologie.md`, partie « GÉNIE ÉLECTRIQUE », section de ton
chapitre (lignes données dans ta consigne). On ne rouvre pas le PDF. Une notion testée est enseignée dans `cours.md` ; une notion
EXCLU n'est ni enseignée ni testée. Le manuel est un manuel d'ACTIVITÉS : ses cases vides (`……`) n'ont pas de corrigé. Tu les
re-résous toi-même, avec les règles du « Résumé » officiel et les règles standard de l'électrotechnique et de l'électronique ; le
cours ne prétend jamais que « le manuel donne » une réponse qu'il laisse vide. Une valeur que tu choisis est annoncée
« valeur d'illustration ». Un `[?]` ou un `[sic]` ne se reprend jamais sans re-résolution.

## Règles d'écriture à lire avant d'écrire

- `.claude/skills/content-engine/SKILL.md`, puis dans `references/` : `content-schema.md`, `quality-bar.md`,
  `course-explanation.md` (patron de notion), `course-figures.md`, `rewards-and-modes.md`, `math-and-notation.md`,
  `interactive-formats.md` (types `numeric`, `multi`, `matching`, `ordering`) ;
- `.claude/skills/content-ecole-tn/SKILL.md` et `.claude/skills/prof-physique-lycee/SKILL.md` (et `prof-info-lycee` pour un
  chapitre de microcontrôleur : trace de programme, chasse à l'erreur) ;
- deux modèles publiés du même sujet : `content/technologie-bac-techniques/14-transmission-fraiseuse-universelle/` (cours) et
  `content/technologie-bac-techniques/16-transmission-palan-electrique/`. Même forme, même ton, mêmes en-têtes d'exercices ;
- les chapitres voisins de génie électrique déjà écrits (donnés dans ta consigne), pour ne pas poser deux fois la même tâche.

## Fichiers à écrire

`chapter.json` (titre court, sans « Chapitre N » ; description ; `displayOrder` = numéro du chapitre ; `domain` donné ;
`manuel` {`code` : le TOME où commence ton chapitre, `pages` imprimées} ; `sources[]`), `cours.md`, `resume.md`, `quiz.json`
(6 questions, d1-2), `exercices/01-pratique.json` (d1), `02-boss.json` (d3), `03-revision.json` (d2), `04-defi.json` (d4) :
6 questions chacun, en-têtes et champ `manuel` {pages, items} comme au chapitre 14. Varie les types : au moins 8 questions
`numeric`, `multi`, `matching` ou `ordering` sur le chapitre, les autres en QCM à 4 options.

- 5 à 8 notions au plus, chacune au patron : ancrer → nommer → voir (figure SVG vraie) → exemple résolu → erreur typique →
  règle → `::: verifie`.
- Équations logiques : barre de négation telle que `math-and-notation.md` la prévoit ; si l'inline ne la rend pas, écris `/X` et
  dis une fois dans le cours que « / » se lit « barre ». Dans une question, redis la convention.
- Programmes : le manuel en vigueur programme en **MikroC** ; les sujets officiels 2009-2019 sont en **MikroPascal**. Le cours et
  les exercices 01-04 sont en MikroC ; le chapitre 26 donne la table d'équivalence MikroC ↔ MikroPascal, et un chapitre qui reçoit
  des missions d'examen programmées la rappelle en une ligne. Bloc ``` dans `cours.md` ; dans un énoncé de question, lignes
  séparées par `\n`. Un programme cité doit être exact : trace-le.
- Figures : schémas à ALI (entrées + et − justes, contre-réaction du bon côté), chronogrammes, câblages, GRAFCET, bilans de
  puissances, caractéristiques : recalcule chaque coordonnée. La figure ne donne jamais la clé. Texte des SVG ≥ 10 et sans
  chevauchement ; regarde le rendu (`npm run content:figures:preview`, PNG lu avec Read) avant de rendre.

## Défauts récurrents à éviter

Cours qui se contredit (tableau, exemple, piège, résumé) ; règle énoncée en absolu ; distracteur absurde, contredit par l'énoncé
ou synonyme d'un autre ; clé la plus longue, la plus courte, ou seule à porter une marque ; option « consensus » ; explication qui
cite une option par sa lettre ou son rang ; question qui en révèle une autre, qui donne comme donnée la réponse d'une autre, ou
qui rejoue le `::: verifie` ou un exemple résolu avec les mêmes nombres ; difficulté 3-4 sur du rappel écrit tel quel dans le
cours ; notion testée non enseignée ; plus de 8 notions ; légende qui cite un repère absent du dessin ; valeur d'illustration non
annoncée. Chaque énoncé se lit SEUL (le donjon tire les questions au hasard). Lettres des clés réparties (a/b/c/d).
Rendu : pas de liste dans une citation (`> - …`), pas de ligne `>` seule, pas de gras qui enjambe un retour à la ligne, pas de
tableau collé à un `:::` (ligne vide entre les deux).

## Valider avant de rendre (depuis `/home/user/engine`)

```bash
npm run -s content:check
npm run -s content:qa:strict 2>&1 | grep -A3 "<ton slug>"
npm run -s content:figures:check 2>&1 | grep "<ton slug>"
npm run -s content:tranche -- --changed --fresh --strict-lessons
```

0 erreur imputable à TON chapitre. Un rouge d'un autre chapitre n'est pas le tien. Calcule chaque clé deux fois (à la main, puis
par un script Python jetable dans le dossier de travail donné, hors dépôt). Réponse finale : 12 lignes au plus — fichiers écrits,
nombre de questions, règles standard ajoutées au-delà du Résumé, doutes.
