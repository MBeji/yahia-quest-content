# Reprise — maths 2ème Économie et services (`math-2eme-sec-eco-services`)

- Branche de travail : `wip/math-2eme-sec-eco-services` (jamais fusionnée automatiquement). La fusion vers `main` publie toute seule : elle attend l'accord de Mohamed pour ce couple.
- Source : manuel élève 222261P00 (168 p., Drive `cnp-officiel`), lu en entier le 2027-01-01. Chapitrage : `CHAPITRAGE.md` (13 chapitres).
- Consignes : `BRIEF-LECTEUR.md`, `BRIEF-R7.md`, `BRIEF-AUTEUR.md`, `BRIEF-AUDITEUR.md`, `BRIEF-PASSE-FINALE.md`. Outils : `mesure.py`, `rendu.mjs`, `svgplot.py`.

## État au 2027-01-01
- [x] Fiche validée R-7 (1 correction de fond, 18 de forme), manifeste, registre
- [x] 13 chapitres : cours, résumé, quiz, 4 missions ; 52 missions, 442 questions (364 dans les missions, 78 dans les quiz)
- [x] Premier audit à l'aveugle, un rapport par chapitre : 442 clés justes, 0 BLOCKER ; environ 60 questions réécrites, surtout des rejeux du cours
- [x] Cohérence des 13 cours (`audits/COHERENCE.md`), appliquée
- [x] Passe finale à l'aveugle par d'autres relecteurs : 442 clés justes ; 1 BLOCKER corrigé (ch. 09, remise en ordre à deux ordres valables)
- [x] Contrôles locaux `content:gates -- --tranche` verts
- [x] PR 1620 en brouillon, label `no-automerge`, Content CI verte (dispatchée sur la branche `wip/`)
- [x] Accord de Mohamed pour la mise en ligne (1er janvier 2027)
- [x] Livraison depuis `duet/math-2eme-sec-eco-services` : Auto PR ouvre la PR, automerge fusionne au vert, `apply-content` publie
- [ ] Regarder l'affichage sur téléphone, surtout les figures

## Non vérifié
- Rendu sur téléphone et débordement de texte des figures (`content:overflow:check`) : demandent un navigateur, non lancés ici. Figures regardées une par une en PNG.
- `math.alg.systeme-verification-partielle` dit « équation » alors que le ch. 10 s'en sert pour une inéquation (1 distracteur).
