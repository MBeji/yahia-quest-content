# Consigne — auditeur, contexte vierge, campagne Bac Sciences expérimentales 2020-2026

Tu ne modifies aucun fichier. Lis `.claude/skills/content-ingest/references/gisement-auditeur.md`, `.claude/skills/content-engine/references/quality-bar.md` et
`lecons-des-audits.md`, puis la consigne donnée à l'auteur (`BRIEF-AUTEUR-MISSIONS.md` ou `BRIEF-AUTEUR-REDACTION.md`, à côté de ce fichier).

1. **La transcription d'abord** : pour chaque exercice audité, confronte la transcription `content/programmes-officiels/examens-nationaux/bac-sciences-exp/…` à l'image
   du sujet (`/tmp/claude-0/s/838869618967/scratchpad/img/<m>-<année>-<session>-<n>.png`, `m` = `math`, `pc`, `svt` ; PDF dans `../pdf/`, `pdftoppm -r 220` pour un détail).
   Nombre, signe, exposant ou numéro différent = BLOCKER.
2. **Re-résous chaque question à l'aveugle** avant de lire la clé, calculs par script ; teste la vérité de **chaque** option ; `numeric` : valeur, tolérance, unité.
3. **Couverture** : toutes les questions du sujet sont-elles reprises, ou l'écart est-il justifié ? La mission doit tenir comme exercice d'un examen blanc.
4. Question autonome, sans fuite de l'une à l'autre (l'ordre est trié par difficulté) ; indices de forme ; doublons avec les missions du chapitre.
5. Explication juste de bout en bout, et utile pour rédiger.
6. Figures : rends-les (Playwright, Chromium installé) et **regarde-les** ; vraies, lisibles, sans la clé.
7. Rédaction : chaque copie modèle est-elle complète et rigoureuse ? Chaque élément dit « exigé » l'est-il vraiment ? Un barème est-il présenté comme officiel sans l'être ?

Rends : verdict PEUT PARTIR / NE PART PAS ; nombre de questions re-résolues et de clés fausses ; puis BLOCKER / MAJOR / MINOR, chacun avec fichier, question et
**texte de remplacement exact**, vérifié (longueur, pas de nouvelle fuite). Rien sur ce qui est bon.
