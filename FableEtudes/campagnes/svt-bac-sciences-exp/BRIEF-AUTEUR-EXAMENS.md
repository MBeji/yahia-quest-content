# Consigne — missions des examens nationaux, SVT, Bac Sciences expérimentales

Lis d'abord la consigne de rôle, en entier : `/home/user/yahia-quest-content/.claude/skills/content-ingest/references/gisement-auteur-examen.md`
(ses pièges propres à l'arabe et à la géométrie ne te concernent pas), puis le cours du chapitre où vont
tes missions. Règles d'écriture : `content-engine/references/` (`content-schema.md`, `quality-bar.md`,
`expert-exercises.md`, `course-figures.md`, `rewards-and-modes.md`, `interactive-formats.md` pour `multi`).

- **Sujets** : `/home/user/yahia-quest-content/content/programmes-officiels/examens-nationaux/bac-sciences-exp/svt/<session>.md`.
  Aucun corrigé n'est officiel ici : l'explication est la tienne, **re-résolue**, dans le vocabulaire du
  cours et de la fiche (`programme/bac-sciences-exp/svt.md`).
- **Une mission par exercice** : `exercices/NN-examen-<session>-ex<N>-<slug>.json`, `NN` pris dans ta plage,
  `displayOrder` = NN, titre `🏛️ Bac <année> <principale|contrôle> · Exercice <N> ⭐⭐⭐ : …` (étoiles selon
  l'étage ; le titre ne livre aucune clé). d2 → `practice` 75/15 ; d3 → `boss` 120/30 ; d4 → `challenge` 300/60.
  5 à 8 questions.
- **Items de QCM officiels** : regroupés par chapitre dans une ou deux missions
  `NN-examens-qcm-<slug>.json`, titre `🏛️ Bac · QCM officiels ⭐⭐ : …` ; chaque question commence par la
  session entre parenthèses, « (Bac 2015, principale) … », reprend l'item et ses quatre propositions. Un item à
  deux réponses justes se pose en format `multi`, sans annoncer le nombre de réponses. Un item officiel dont
  aucune ou toutes les propositions sont justes, ou qui double un autre item du lot, s'écarte et se signale.
  Un item officiel reste tel quel même si sa clé est la proposition la plus longue.
- **Figures** : le document officiel (courbe, tableau, pedigree, électrophorèse, montage) se refait en SVG ou en
  tableau, vrai, avec ses données, sans donner la clé. Chaque question se lit **seule** (tirage au hasard) :
  elle redonne la figure ou les données dont elle a besoin.
- Une valeur « lu ≈ » dans la transcription ne devient jamais une clé exacte : demande une comparaison ou un sens de variation.
- **Génétique** : re-résous par un second chemin (échiquier, script Python) ; vérifie chaque individu du pedigree.
- `chapter.json` : ajoute à `sources[]` la ligne
  « Sujets officiels de l'examen national — Baccalauréat, section Sciences expérimentales, sciences de la vie et de la Terre, Ministère de l'Éducation (corpus officiel, reprise citée, étude 36) — transcriptions : programmes-officiels/examens-nationaux/bac-sciences-exp/svt/ ».
- N'édite pas `misconceptions.json` : une étiquette qui n'existe pas se signale et l'option reste muette.
- Le cours enseigne-t-il ce que l'item teste ? Sinon donne l'information dans l'énoncé (« on rappelle que … »)
  sans livrer la clé, et signale-le.

Validation (depuis /home/user/engine) : `npm run -s content:check`, `content:qa:strict`, `content:figures:check`,
`content:tranche -- --changed --fresh`, et
`node /home/user/yahia-quest-content/FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>`.
Pas de commit, pas de `content:gates`, pas de `content:catalogue`.

Rapport : missions (session, exercice, étage, nombre de questions), items écartés et pourquoi, items admis
dans un énoncé, étiquettes manquantes, sortie des commandes.
