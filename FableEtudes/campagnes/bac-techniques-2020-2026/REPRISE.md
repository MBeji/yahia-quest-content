# Reprise — Bac section Sciences techniques (maths, physique-chimie, technologie)

Branche de réservation : `wip/duet-techniques`, partie de `wip/bac-techniques-2020-2026` (session précédente archivée ; Mohamed a confié la section le 2026-12-31).
Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Méthode** : `BRIEF-FUITES.md` (correcteurs), `BRIEF-AUTEUR-REDACTION.md` (chapitre « rédiger »), `BRIEF-AUDITEUR.md` (relecture à l'aveugle), puis
  `node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.techniques.json --write`. Outils : `voir.py`, `modifiees.py`, `appliquer.py`, `fuites.py`.
- **Maths** : 28 sujets 2009-2023, 112 missions relues, chapitre 17 « rédiger sa copie », 28 examens blancs. En ligne et vérifiées le 2026-12-31 (PR 1612). Rapport : `audits/maths-2026-12-31.md`.
  Sujets à transcrire quand une source s'ouvre (`sources.json` ; examens.tn et orientini.com refusés par le réseau d'ici, Drive sans ces sujets) : maths 2015 et 2021 principales, 2024 à 2026 ; physique-chimie et technologie 2020 à 2026.
- **Sciences physiques** : 22 sujets 2009-2019, 99 missions relues, physique ch.10 et chimie ch.11 « rédiger sa copie », 18 examens blancs 2011-2019 (2009 et 2010 ont des exercices hors programme, sans mission). En ligne et vérifiées le 2026-12-31 (PR 1614). Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Technologie** : 22 sujets 2009-2019, 113 missions relues, chapitre 42 « rédiger sa copie » (les deux génies), 22 examens blancs de questions choisies. En ligne et vérifiée le 2026-12-31 (PR 1616).
  Rapport : `audits/technologie-2026-12-31.md`. Les épreuves sont composées par l'option `choisies` de `scripts/mock-exams-bac.techniques.json` : 10 points par génie, 5 minutes par question.
- **Reste** : les sujets récents ci-dessus (pour chacun : `BRIEF-LECTEUR.md`, `BRIEF-AUTEUR-MISSIONS.md`, relecture à l'aveugle, `registre.py`, puis `scripts/mock-exams-bac.mjs … --write`) ;
  le rendu à l'écran (`content:overflow:check`, chapitres « rédiger » à 390 px).
- **PILOTAGE.md** : ne pas y passer Prettier.

## Journal

- 2026-12-31, 13 h 45 UTC : section réservée, `main` fusionné, consignes écrites.
- 2026-12-31, 14 h 15 UTC : maths en ligne (PR 1612). Sciences physiques prêtes, livraison ; technologie corrigée, à relire.
- 2026-12-31, 14 h 40 UTC : sciences physiques en ligne (PR 1614). Technologie relue, 22 examens blancs, livraison.
- 2026-12-31, 14 h 42 UTC : technologie en ligne (PR 1616, alerte content-drift 1617 fermée). Section livrée ; restent les points de la ligne « Reste ».
- 2026-12-31 : principale 2012 de sciences physiques composée ; elle attendait que le moteur accepte une majuscule dans un nom de mission.
- 2027-01-01 : correction du moteur en ligne (arena PR 1543), examen blanc 2012 livré.
