# Reprise — histoire-géographie de 1ère secondaire (`histoire-geo-1ere-sec`)

Branche `wip/histoire-geo-1ere-sec`, PR 1619. État au 2027-01-02.

- **Histoire, chapitres 01 à 18 : finis.** R-7 intégrale (`r7-journal.md`), écriture (`brief-auteur.md`), audit de chaque chapitre
  (`audits/<slug>.md`, 540 questions re-résolues à l'aveugle, 0 clé fausse), 112 questions retouchées re-résolues par un autre relecteur
  (`audits/relecture-finale-*.md`), contrôles du moteur verts.
- **Publication : accordée par Mohamed le 2027-01-01** (« Oui, les deux »), livrée par la PR 1619 le 2027-01-02. Preuve de la mise en ligne :
  `content_releases` en base (sujet `histoire-geo-1ere-sec`), pas ce fichier.
- **Géographie, chapitres 19 à 34 : bloquée.** Manuel 206103P00 (11,9 Mo) hors de portée du connecteur ; relais par lien refusé par le
  réseau de la session. Il faut le manuel au Drive en PDF de moins de 10 Mo. Ensuite : transcription par vision (§ 4 de la fiche pour les pages),
  R-7, écriture avec le même brief (`domain` « الجغرافيا »), audit ; ajouter `206103P00` aux `manuels` de `subject.json` et la géographie à sa description.
- **Outils** : `fiche.py` (découper / remettre les leçons), `controle.py`, `relire.py`, `addtag.py`.
- **Non vu** : le rendu dans l'application (Chromium absent ; les 50 figures ont été rendues avec sharp et regardées).
