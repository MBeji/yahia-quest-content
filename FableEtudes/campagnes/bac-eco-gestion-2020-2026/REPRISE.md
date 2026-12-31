# Reprise — Bac section Économie et gestion (maths, gestion)

Branche de réservation : `wip/duet-eco-gestion`, partie de `wip/bac-eco-gestion-2020-2026` (session précédente arrêtée ; Mohamed a confirmé la reprise le 2026-12-31).
Un agent doit pouvoir continuer avec ce seul fichier. Avant chaque livraison, revérifier que `wip/bac-eco-gestion-2020-2026` n'a pas bougé (dernier commit connu : 32903d39).

## État

- **Transcriptions** : complètes, 36 sujets par matière, 2009 à 2026, deux sessions par an.
- **Maths** : 144 missions relues, chapitre 11 « rédiger sa copie », 36 examens blancs 2009-2026. Fusionnées le 2026-12-31 (PR 1608).
  Rapport : `audits/maths-2026-12-31.md`.
- **Gestion** : 192 missions relues, chapitre 30 « rédiger sa copie », 36 examens blancs 2009-2026. Livraison par `duet/bac-eco-gestion-gestion`.
  Rapport : `audits/gestion-2026-12-31.md`.
- **Reste** : trois données à revérifier sur l'image des sujets (rapport de gestion) ; rendu à l'écran.
- **Économie** : hors de ce lot, voir `ECONOMIE-SOURCES.md` (manuel du nouveau programme à fournir).
- **Outils** : `voir.py`, `modifiees.py`, `appliquer.py`, `fuites.py`. Consignes : `BRIEF-*.md`.
- **PILOTAGE.md** : ne pas y passer Prettier.

## Journal

- 2026-12-31, 9 h 45 UTC : reprise, `main` fusionné.
- 2026-12-31, 10 h 20 UTC : maths prêtes, livraison. Gestion ensuite.
- 2026-12-31, 10 h UTC : la livraison des maths est poussée (`duet/bac-eco-gestion-mathematiques`), mais GitHub ne démarre plus aucun job du dépôt (message de facturation). Relancer « Auto PR » par une poussée quand les jobs repartent, puis suivre `content-ci`, la fusion, `apply-content` et l'alerte.
- 2026-12-31, 10 h 28 UTC : dépôt de nouveau public, livraison des maths relancée (PR 1608). Gestion prête, à livrer ensuite.
- 2026-12-31, 10 h 35 UTC : maths en ligne et vérifiées (PR 1608, `apply-content` vert, alerte 1609 fermée). Gestion livrée par la PR 1610.
- 2026-12-31, 10 h 43 UTC : gestion en ligne et vérifiée (PR 1610, `apply-content` vert, alerte 1611 fermée). Section maths et gestion terminée.
