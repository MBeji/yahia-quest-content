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

## Plan des missions
Tes missions, avec leurs numéros `NN` imposés : registre `gisement.json`, section de ton chapitre. Un item de QCM rattaché à un chapitre antérieur se teste avec le cours de ce chapitre-là.

## Pièges relevés par les audits des chapitres (valent aussi ici)
Applique les sections « Pièges relevés » et « Autonomie » de `BRIEF-AUTEUR-SVT.md`. En bref :
- chaque question redonne ses données et sa figure ; aucune ne suppose la réponse d'une autre ;
- `<title>` neutre : il s'affiche au survol ;
- chaque distracteur est faux en physiologie réelle, pas seulement absent du manuel ;
- ne rejoue pas les questions des exercices 01 à 04 du chapitre ;
- n'écris pas `sources-externes/web-bac-sciences-exp-svt/gisement.json` : l'orchestrateur le tient.

## Pièges relevés par l'audit des missions ch.01-02
- Un repère ajouté (« la valeur normale est… ») se vérifie contre les données de la figure : il ne doit jamais contredire la clé.
- Un titre de mission n'élimine aucune option ; un même élément numéroté (« cellule 1 ») réutilisé dans deux questions fait fuir la clé de l'une par l'explication de l'autre : pas de numéro quand la question ne montre qu'un élément.
- L'explication d'une question ne donne pas la réponse d'une autre question de la mission.
- `misconceptionTag` seulement si le libellé décrit exactement l'erreur du distracteur ; sinon option muette.
- `lot-lint` se lance avec `ENGINE=/home/user/engine`.

## Pièges relevés par l'audit des missions ch.03
- Une figure refaite respecte l'orientation et la position réelles du document officiel (sens des cellules, repère posé SUR la structure visée, pas à côté) : confronte-la au scan, pas seulement à la transcription.
- Une réponse que le cours d'un autre chapitre rend défendable suffit à écarter l'item, sauf si l'énoncé peut dire « une ou deux réponses exactes » et que les autres sont certaines.
- L'énoncé décrit seulement ce que la figure de CETTE question montre.

## Pièges relevés par l'audit des missions ch.04
- Une question qui demande une prédiction donne les faits qui la fixent (liaison, dominance, sexe, phénotype du parent) : sans eux, une autre option devient juste.
- Deux missions sur le même type d'exercice ne reposent pas la même question avec les mêmes options : change ce qu'on demande (parent, chromosome reçu, chromatides, effectif).
- « On suppose au contraire », « ces femelles », « la même famille » : interdit, la question se lit seule.

## Pièges relevés par l'audit des missions ch.05
- « Quel fait prouve… » : chaque distracteur-argument se teste seul ; s'il suffit aussi à prouver la conclusion, la question a deux réponses.
- L'énoncé d'une question ne contient pas la réponse d'une question voisine, et l'explication d'une question ne donne pas la clé de la suivante.
- Même gabarit (mêmes options, même raisonnement) dans deux missions du chapitre : interdit, même si les sujets officiels se ressemblent.

## Pièges relevés par l'audit des missions ch.09-10
- Item officiel dont une proposition « fausse » est vraie d'après un autre chapitre du cours ou en physiologie réelle : précise le cadre dans l'énoncé (« on s'en tient à… », « l'effet d'ensemble… »), sans livrer la clé ; si aucune précision ne suffit, écarte.
- Un terme du sujet absent du cours se définit dans l'énoncé.
- Dans un lot de QCM, l'explication d'un item ne donne pas la clé d'un autre item du lot.
- Confronte chaque figure au scan : `~/.cache/yqa-examens/svt-bac-sciences-exp/`.

## Pièges relevés par l'audit des missions ch.06 et 08
- Avant d'écrire une question, relis les questions des missions déjà écrites du chapitre et les exemples résolus du cours : même donnée ou même raisonnement = à changer.
- Une donnée ajoutée au sujet s'annonce dans l'énoncé (« on admet que… »).
- N'écris jamais dans un fichier du scratchpad que tu n'as pas créé : travaille dans un sous-dossier à toi.
