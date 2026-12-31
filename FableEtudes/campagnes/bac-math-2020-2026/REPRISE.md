# Reprise — Bac section Mathématiques (maths, physique, chimie)

Branche de réservation : `wip/duet-math`. Consigne de Mohamed du 2026-12-31. Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sources bloquées (2026-12-31)** : examens.tn, orientini.com et reviserbac.tn sont refusés par le réseau de cet environnement, et le Drive
  s'arrête à 2024 principale (maths) et 2019 (physique-chimie). Sujets à transcrire quand une source s'ouvre : maths contrôle 2024, 2025 et 2026
  (deux sessions) ; sciences physiques 2020 à 2026 (deux sessions). Une autre session peut les pousser sur `wip/duet-math-sources` : les contrôler avant usage.
- **Maths** : fuites corrigées et relues à l'aveugle, chapitre 20 « rédiger sa copie » relu, 31 examens blancs (2009-2024) au registre. Livraison par la
  branche `duet/bac-math`. Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : à faire. 110 missions (66 de physique, 44 de chimie), 22 sessions 2009-2019. Ordre : fuites (`BRIEF-FUITES.md`), chapitres
  « Réussir l'épreuve » (physique ch.12, chimie ch.13, `BRIEF-AUTEUR-REDACTION.md`), relecture à l'aveugle (`BRIEF-AUDITEUR.md`), puis
  `node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.math.json --write` (22 épreuves de plus).
- **Outils** : `voir.py` (lire sans les figures, `--aveugle`), `modifiees.py`, `appliquer.py` (corrections d'auditeur). `lot-lint.mjs` se lance avec `ENGINE=<moteur>`.

## Journal

- 2026-12-31 : section réservée, consignes écrites, contrôles verts au départ.
- 2026-12-31, 7 h 45 UTC : maths prêtes, livraison.
