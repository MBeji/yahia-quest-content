# Consigne commune — lecteur du manuel de physique, 2ᵉ année secondaire, section Sciences

Tu lis un manuel officiel du CNP (Tunisie) et tu écris une fiche de programme **à profondeur de génération** : des auteurs écriront les cours et les exercices **uniquement** à partir de ta fiche, sans rouvrir le manuel.

**Source** : « Physique, 2ème année de l'enseignement secondaire, Sciences », code `223231`, 344 pages. PDF : `~/.cache/yqa-manuels/223231P00.pdf` (jamais copié dans git). Page imprimée = page du PDF. Déjà extraits dans `$S` = `/tmp/claude-0/s/082605847149/scratchpad` : couche texte `$S/txt/pNNN.txt`, images 110 dpi `$S/img/p-NNN.png`. Zoom : `pdftoppm -r 200 -png -f N -l N <pdf> $S/zoom-<LOT>-N`.

## Fidélité
- Rien d'inventé. Illisible : « [?] ».
- Définitions, lois, encadrés, « L'essentiel du cours » : verbatim.
- Tout ajout de ta part : « (complément du lecteur) ».
- Erreur **imprimée** (science, calcul, donnée manquante) : `[sic]` + la version juste.

## Lecture : une seule fois par page
1. Texte d'abord : la prose y est fiable.
2. Image (Read du PNG) pour toute formule, tout encadré, « L'essentiel », exercice résolu, tableau, montage, schéma de forces, courbe ou oscillogramme, et toute page sans texte. Les formules viennent de l'image, en Unicode lisible (U = E − r·I, F⃗, kg·m⁻³).
3. Sondage : au moins 1 page sur 10, parmi les plus denses, confrontée en entier à l'image ; note les écarts.

Figures : décris assez pour qu'un auteur puisse les redessiner (éléments, valeurs, sens, axes, unités, points lus). Une valeur lue à l'œil sur une courbe est marquée « (lu à l'œil) ».

## Ce que tu écris, par chapitre
`## T<n> Chapitre NN — <titre exact> (p.X–Y)` avec les rubriques, dans cet ordre :
**Objectifs** (verbatim) et plan · **Activités, situations et expériences** (une par une : dispositif, mesures, questions, conclusion) · **Cours** (définitions, lois, formules, unités, notations du manuel) · **Exercices résolus** (énoncé, données, solution ; refais les calculs) · **Activité expérimentale** · **L'essentiel du cours** (verbatim) · **Exercices** (chacun : énoncé, données, demande, réponse imprimée s'il y en a une ; sinon un résultat de contrôle « (complément du lecteur) » quand il se calcule) · **Infoscience** (résumé fidèle, faits et chiffres) · **Vocabulaire et notations officiels** · **Bornes** ✅ INCLUS / ⛔ EXCLU (ce que le manuel ne traite pas ou renvoie ailleurs) · **Erreurs et doutes** de la source.

Dense, sans redite : chaque fait une fois. Un seul niveau `##` par chapitre, `###` pour les rubriques. Modèle de forme : une section de `content/programmes-officiels/programme/3eme-sec-sciences-exp/physique.md`.

## Fichiers (dans `/home/user/yahia-quest-content/FableEtudes/campagnes/physique-2eme-sec-sciences/`)
- `lots/T<NN>.md` : **un fichier par chapitre, écrit dès que le chapitre est lu** (une coupure ne doit rien perdre). Si un fichier existe déjà, il est fait : passe au suivant.
- `notes-lecture/lot-<LOT>.md` : plages exactes, pages lues à l'image, sondage, erreurs de la source, doutes, slug proposé (`NN-mots-cles`) et notion d'une ligne par chapitre ; transcription des pages de partie et de prérequis de ta plage.

Ne touche à aucun autre fichier du dépôt, pas de git, pas de sous-agent. Supprime tes zooms à la fin.

## Réponse finale (≤ 15 lignes)
Chapitres faits, sondage (pages, écarts), erreurs de la source, doutes.
