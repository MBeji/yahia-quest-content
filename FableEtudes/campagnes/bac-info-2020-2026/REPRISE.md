# Reprise — Bac section Informatique (maths, physique, chimie)

Branche de réservation : `wip/duet-info`. Consigne de Mohamed du 2026-12-31. Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sujets récents : tous disponibles depuis le 2027-01-02.** Transcrits dans `content/programmes-officiels/examens-nationaux/bac-info/`, lus à l'image
  puis relus par un second lecteur : maths 2024, 2025, 2026 (6 sujets) ; sciences physiques 2020 à 2026 (14 sujets), principale et contrôle. Aucun sujet introuvable.
  Chaque fichier finit par `## Rattachement` : chapitre publié visé par exercice, et questions hors programme. Liens et empreintes : `sources.json` ; contrôle de forme :
  `python3 controle-transcriptions.py bac-info`. Points à connaître avant d'écrire : section « Sujets récents, à savoir » ci-dessous.
- **Maths 2009** (deux sessions) : l'exercice 1 est entièrement hors programme en vigueur (graphes, géométrie dans l'espace). Pas de mission, donc pas d'examen blanc 2009.
- **Méthode** : `BRIEF-FUITES.md` (correcteurs), `BRIEF-AUTEUR-REDACTION.md` (chapitre « rédiger »), `BRIEF-AUDITEUR.md` (relecture à l'aveugle), puis
  `node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.info.json --write`. Outils : `voir.py`, `modifiees.py`, `appliquer.py`.

- **Maths** : en ligne et vérifiées le 2026-12-31 (PR 1603) : 121 missions sans fuite, chapitre 14, 28 examens blancs 2010-2023. Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : 88 missions relues, physique ch.14, chimie ch.10, 22 examens blancs 2009-2019. Livraison par `duet/bac-info-sciences-physiques`.
  Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Reste** : les missions et les examens blancs des 20 sujets récents ci-dessus (transcription faite). Pour chacun : une mission par exercice
  (`campagnes/bac-sciences-exp-2020-2026/BRIEF-AUTEUR-MISSIONS.md`), relecture à l’aveugle, puis `scripts/mock-exams-bac.mjs … --write`.
- **Bases de données** : 21 sujets transcrits, mais ni fiche ni chapitre. Matière à créer par la procédure `campagne` (fiche d'après le manuel et le programme actuels, chapitres, puis missions).
- **À regarder à l'écran** (Chromium absent ici) : `content:overflow:check`, et les deux chapitres de physique et de chimie à 390 px.
- **PILOTAGE.md** : ne pas y passer Prettier.

## Sujets récents, à savoir

Relevé par les lecteurs, à lire avant d'écrire la mission. Une valeur « lu ≈ » vient d'un dessin : une comparaison ou un sens, pas une donnée.

- **Hors programme** : estérification en chimie (absente de la fiche) : principale 2024 question 6, contrôle 2025 question 2, principale 2026 question 3 c. Marquée dans le texte.
- **Contrôle 2026, chimie** : l'équation de dosage imprimée est fausse (« 5 Ni²⁺ … → 5 Ni » : charges non équilibrées, aucun réducteur). Les nombres 2 et 5 servent au calcul ;
  ne pas présenter l'équation comme juste ni interroger dessus.
- **Principale 2026, chimie question 4** : (D₂) est un acide faible, hors fiche ; garder la seule relation à l'équivalence.
- **Contrôle 2021, physique, figure 2** : le décalage dessiné (π/6) ne s'accorde pas avec les amplitudes et r (≈ 50°). Ne pas croiser les deux.
- **Contrôle 2020, figure 2** : 𝒞₁ = triangle, 𝒞₂ = créneau, lus à la forme de l'indice ; nommer plutôt les courbes par leur forme.
- **Contrôle 2023, partie B, 3 a** : on demande r alors que r = 10 Ω est déjà dans les données.
- **Contrôle 2024, figures 8 et 9** : tout le choix 9(a) / 9(b) tient au rapport des interlignes (0,62 et 0,31) ; le dessin doit le garder.
- **Maths, principale 2024, exercice 4, 5 b** : le sujet ne dit pas sur quel repère tracer la courbe.

## Journal

- 2026-12-31, 8 h 30 UTC : section réservée, consignes écrites, contrôles verts au départ.
- 2026-12-31 : maths, correcteurs de fuites passés sur les 121 missions, chapitre 14 écrit ; relecture à l'aveugle en cours.
- 2026-12-31, 9 h UTC : maths relues, 28 examens blancs composés, livraison par `duet/bac-info-mathematiques`. Sciences physiques à faire ensuite (examens blancs ordre 401, config déjà écrite).
- 2026-12-31 : sciences physiques, correcteurs passés sur les 88 missions, chapitres physique 14 et chimie 10 écrits ; relecture à l'aveugle en cours.
- 2026-12-31, 8 h 50 UTC : maths en ligne. Ensuite : sciences physiques prêtes, livraison.
- 2027-01-02 : les 20 sujets récents sont transcrits et relus (session de lecture ; aucune mission écrite). La suite est à Duet.
