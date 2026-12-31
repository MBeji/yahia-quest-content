# Reprise — Bac section Mathématiques (maths, physique, chimie)

Branche de réservation : `wip/duet-math`. Consigne de Mohamed du 2026-12-31. Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sources bloquées (2026-12-31)** : examens.tn, orientini.com et reviserbac.tn sont refusés par le réseau de cet environnement, et le Drive
  s'arrête à 2024 principale (maths) et 2019 (physique-chimie). Sujets à transcrire quand une source s'ouvre : maths contrôle 2024, 2025 et 2026
  (deux sessions) ; sciences physiques 2020 à 2026 (deux sessions). Une autre session peut les pousser sur `wip/duet-math-sources` : les contrôler avant usage.
- **Maths** : en ligne et vérifiées le 2026-12-31 (PR 1599) : 131 missions sans fuite, chapitre 20 « rédiger sa copie », 31 examens blancs 2009-2024.
  Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : fusionnées le 2026-12-31 (PR 1601) : 110 missions relues, chapitres « rédiger sa copie » (physique ch.12, chimie ch.13),
  22 examens blancs 2009-2019. Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Reste** : les sujets récents ci-dessus. Pour chacun : transcrire (`campagnes/bac-sciences-exp-2020-2026/BRIEF-LECTEUR.md`), écrire une mission par
  exercice (`BRIEF-AUTEUR-MISSIONS.md`, même dossier), relire à l'aveugle, puis relancer `scripts/mock-exams-bac.mjs` avec `--write`.
- **À regarder à l'écran** (Chromium absent ici) : `content:overflow:check`, et sur téléphone 07/07 Q7 et 07/10 Q6 (deux figures empilées) en physique.
- **PILOTAGE.md** : ne pas y passer Prettier, il réaligne tout le tableau et crée des conflits avec les autres sessions.
- **Outils** : `voir.py` (lire sans les figures, `--aveugle`), `modifiees.py`, `appliquer.py` (corrections d'auditeur). `lot-lint.mjs` se lance avec `ENGINE=<moteur>`.

## Journal

- 2026-12-31 : section réservée, consignes écrites, contrôles verts au départ.
- 2026-12-31, 7 h 45 UTC : maths prêtes, livraison.
- 2026-12-31, 8 h 15 UTC : maths en ligne ; sciences physiques prêtes, livraison.
- 2026-12-31, 8 h 30 UTC : recherche web d'autres hébergeurs des sujets récents : rien d'exploitable (devoir.tn s'arrête à 2019 en sciences physiques, digischool sans PDF).
