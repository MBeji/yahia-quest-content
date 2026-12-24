# Brief des missions d'examen — technologie bac techniques, génie électrique

Ordre général : `.claude/skills/content-ingest/references/gisement-auteur-examen.md` (à lire en entier). Ce qui suit le précise.

- Transcriptions : `content/programmes-officiels/examens-nationaux/bac-techniques/technologie/<session>.md`. Lis la **partie B**
  confiée ET, dans le même fichier, les pages du **dossier technique** qui portent les données (tables d'affectation, documents
  constructeurs, plaques, schémas). Aucun corrigé officiel : l'explication est la tienne, re-résolue deux fois.
- Affectation : la ligne de ton chapitre dans `ROUTAGE-MISSIONS.md` (même dossier). Une question routée → une mission.
- Fichier : `exercices/NN-examen-<annee>-<controle|principale>-q<repere>-<slug>.json`, NN à partir de 05, sessions dans l'ordre
  chronologique ; `displayOrder` = NN. Titre : « 🏛️ Bac 2016 contrôle · <système> ⭐⭐⭐ : <notions, jamais un résultat> ».
  En-tête : d2 → `practice` 75/15 ; d3 → `boss` 120/30 ; d4 → `challenge` 300/60.
- 4 à 8 questions, au moins une sur trois en `numeric`, `multi`, `matching` ou `ordering`. Chaque énoncé se lit SEUL : système, données
  officielles, schéma (en mots ou en SVG). Tolérance et unité dans `answerKey` ; arrondi demandé dans l'énoncé.
- Programmes : MikroPascal du sujet, cité tel quel. « Compléter la ligne » devient : quelle ligne convient, que vaut TRISA, que fait
  cette ligne, chasse à l'erreur. Une coquille de syntaxe du sujet se corrige et se dit dans ton rapport.
- Tracé, chronogramme ou câblage à compléter : question fermée sur une valeur, un niveau, une liaison. Si le schéma ne se restitue pas
  sans deviner, écarte la sous-question et dis-le.
- Circuit absent du manuel (4029, 74190, 40193, 40160, 4585…) : donne sa table de fonctionnement utile dans l'énoncé.
- `[hors programme en vigueur]`, `[illisible]`, valeur lue approchée sur une courbe : pas de clé dessus, ou tolérance large annoncée.
- `chapter.json` › `sources[]` : ajoute « Sujets officiels de l'examen national — Baccalauréat, section Sciences techniques,
  technologie, Ministère de l'Éducation (corpus officiel, reprise citée, étude 36) — transcriptions :
  programmes-officiels/examens-nationaux/bac-techniques/technologie/ ». Pas de `misconceptionTag` (le sujet n'en emploie pas).
- Une notion que la mission demande et que `cours.md` n'enseigne pas : si elle est dans la fiche, ajoute-la au cours (une phrase et un
  exemple) ; sinon écarte la sous-question.
- Valide comme au brief auteur, plus `node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <fichiers>`.
- Réponse finale, 15 lignes au plus : par mission `session | repère officiel | fichier | difficulté | nombre de questions`, puis les
  sous-questions écartées et pourquoi, les doutes.
