# Campagne physique et chimie 3ème sec Sciences expérimentales — dossier de reprise (pause du 2026-11-29)

> **Campagne terminée le 2026-11-30** : physique 13/13 et chimie 14/14 écrites, auditées et livrées ; l'état vit dans `FableEtudes/PILOTAGE.md`. Ce qui suit décrit l'état à la pause du 2026-11-29 et reste comme trace de méthode.

État à la pause :

- Fiches `content/programmes-officiels/programme/3eme-sec-sciences-exp/physique.md` et `chimie.md` : **validées R-7** (manuels `223333` et `224333` lus en entier ; 13 et 14 chapitres codifiés au manifeste).
- **Physique ch.01 à 04 : écrits, audités, mergés et publiés** en production (`physique-3eme-sec-sciences-exp`, 4 chapitres, 20 exercices dont 4 quiz, 123 questions — `apply-content.yml` du 2026-11-29, commit `6da56517`).
- **Physique ch.05 à 08 : écrits, PAS audités.** Ils sont sur la branche de sauvegarde `wip/physique-3eme-sec-sciences-exp-tranche2` (commit `a39aa819`), jamais sur `main`.
  - ch.05, 06, 07 : l'auteur a terminé et rendu son rapport ; l'audit n'a pas eu lieu.
  - ch.08 : les fichiers existent, mais l'auteur a été interrompu avant son rapport — le chapitre est à relire ou à réécrire avant audit.
- **Reste à écrire** : physique ch.09 à 13 ; chimie ch.01 à 14 (rien d'écrit).

Pour reprendre (procédure `campagne`, étape 4) :

1. Brancher le moteur (`campagne` étape 1).
2. Repartir de la sauvegarde : `git fetch origin wip/physique-3eme-sec-sciences-exp-tranche2`, puis reprendre les dossiers `content/physique-3eme-sec-sciences-exp/05-…` à `08-…` et `content/misconceptions.json` de cette branche. Ne jamais la pousser telle quelle sur une branche qui fusionne seule : ces chapitres n'ont pas passé l'audit.
3. Copier les consignes de ce dossier dans le scratchpad, ajuster la constante `S` de `workflow-tranche.js` (chemin du scratchpad de la session), puis le relancer avec les arguments de la tranche. Les auteurs n'ont pas besoin des PDF : la fiche suffit.
   - Tranche 2 (audit à faire, ch.08 à reprendre) : `{"subject":"physique-3eme-sec-sciences-exp","fiche":"physique.md","label":"physique","code":"223333","chapters":[{"n":"05","slug":"05-interaction-forte","sec":"T4","title":"Interaction forte et cohésion du noyau","pages":"99–105"},{"n":"06","slug":"06-cinematique-translation","sec":"T5","title":"Étude cinématique d'un solide en mouvement de translation","pages":"107–137"},{"n":"07","slug":"07-dynamique-translation","sec":"T6","title":"Étude dynamique d'un solide en mouvement de translation (lois de Newton)","pages":"138–153"},{"n":"08","slug":"08-energie-cinetique","sec":"T7","title":"Énergie cinétique et théorème de l'énergie cinétique","pages":"154–171"}]}`. Dans une session neuve le script réécrit les quatre chapitres ; pour garder les ch.05–07 déjà écrits, ne lancer que l'audit et les reprises.
   - Tranche 3 : physique ch.09 à 13 — le ch.8 du manuel est découpé en trois leçons (A projectile p.172–190, B champ électrique p.191–218, C champ magnétique p.219–239), puis lentilles minces (T9, p.241–273) et instruments d'optique (T10, p.274–295).
   - Chimie : `"subject":"chimie-3eme-sec-sciences-exp","fiche":"chimie.md","label":"chimie","code":"224333"`, sections T1 à T14 de la fiche, par tranches de quatre chapitres.
   - Les slugs, sections et pages sont au §4 de chaque fiche et au manifeste `content/programmes-officiels/manifest/3eme-sec-sciences-exp.json`.
4. Après chaque tranche : `content:gates -- --tranche` (committer `content/CATALOGUE.md` régénéré), commit avec `misconceptions.json` et la ligne de `PILOTAGE.md`, PR, merge, `apply-content.yml` (`subjects: physique-3eme-sec-sciences-exp` ou `chimie-3eme-sec-sciences-exp`), vérification en base, puis `content-drift`.

Relevé de la tranche 1, utile pour calibrer la suite : sur quatre chapitres, l'audit à l'aveugle a d'abord rendu « ne part pas » partout (2 BLOCKER, 12 MAJOR au total), puis « peut partir » après une ou deux reprises. Les paires proches signalées par `content:tranche` (8) étaient des exercices parallèles voulus (même montage, inconnue inversée) ; elles ont été justifiées dans la PR, pas réécrites.

Contenu du dossier :

- `BRIEF-LECTEUR-PC.md`, `BRIEF-R7-PC.md`, `BRIEF-AUTEUR-PC.md` : consignes des sous-agents.
- `notes-lecture/` : notes des 10 lecteurs (lots PA–PE physique, CA–CE chimie : plages, sondages, doutes).
- `r7/` : les 6 rapports de relecture R-7 (PR1–PR3 physique, CR1–CR3 chimie).
- `workflow-tranche.js` : le script de tranche (auteur, audit à l'aveugle, reprises, revérification).
