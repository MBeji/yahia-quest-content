# Reprise — Bac section Informatique (maths, physique, chimie)

Branche de réservation : `wip/duet-info`. Consigne de Mohamed du 2026-12-31. Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sources** : le Drive s'arrête à 2023 (maths, déjà transcrit) et 2019 (sciences physiques). examens.tn, orientini.com et reviserbac.tn sont refusés par le
  réseau de cet environnement (2026-12-31). À transcrire quand une source s'ouvre : maths 2024, 2025, 2026 ; sciences physiques 2020 à 2026 (deux sessions chaque).
- **Maths 2009** (deux sessions) : l'exercice 1 est entièrement hors programme en vigueur (graphes, géométrie dans l'espace). Pas de mission, donc pas d'examen blanc 2009.
- **Méthode** : `BRIEF-FUITES.md` (correcteurs), `BRIEF-AUTEUR-REDACTION.md` (chapitre « rédiger »), `BRIEF-AUDITEUR.md` (relecture à l'aveugle), puis
  `node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.info.json --write`. Outils : `voir.py`, `modifiees.py`, `appliquer.py`.

- **Maths** : en ligne et vérifiées le 2026-12-31 (PR 1603) : 121 missions sans fuite, chapitre 14, 28 examens blancs 2010-2023. Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : 88 missions relues, physique ch.14, chimie ch.10, 22 examens blancs 2009-2019 (PR 1605, fusionnée le 2026-12-31).
  Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Reste** : les sujets récents ci-dessus. Pour chacun : transcrire (`campagnes/bac-sciences-exp-2020-2026/BRIEF-LECTEUR.md`), une mission par exercice
  (`BRIEF-AUTEUR-MISSIONS.md`, même dossier), relecture à l'aveugle, puis `scripts/mock-exams-bac.mjs … --write`.
- **Bases de données** : 21 sujets transcrits, mais ni fiche ni chapitre. Matière à créer par la procédure `campagne` (fiche d'après le manuel et le programme actuels, chapitres, puis missions).
- **À regarder à l'écran** (Chromium absent ici) : `content:overflow:check`, et les deux chapitres de physique et de chimie à 390 px.
- **PILOTAGE.md** : ne pas y passer Prettier.

## Journal

- 2026-12-31, 8 h 30 UTC : section réservée, consignes écrites, contrôles verts au départ.
- 2026-12-31 : maths, correcteurs de fuites passés sur les 121 missions, chapitre 14 écrit ; relecture à l'aveugle en cours.
- 2026-12-31, 9 h UTC : maths relues, 28 examens blancs composés, livraison par `duet/bac-info-mathematiques`. Sciences physiques à faire ensuite (examens blancs ordre 401, config déjà écrite).
- 2026-12-31 : sciences physiques, correcteurs passés sur les 88 missions, chapitres physique 14 et chimie 10 écrits ; relecture à l'aveugle en cours.
- 2026-12-31, 8 h 50 UTC : maths en ligne. Ensuite : sciences physiques prêtes, livraison.
- 2026-12-31 : sciences physiques fusionnées et publiées (PR 1605).
