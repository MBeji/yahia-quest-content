# Consigne de l'auditeur — chapitres de `math-2eme-sec-eco-services`

Contexte vierge, sans git, sans sous-agent, sans outil `mcp__hearthbot__`, sans navigateur. Corpus `/home/claude/yahia-quest-content`, moteur `/home/claude/engine` (`export PATH=/opt/node24/bin:$PATH`). Tu cherches ce qui est FAUX, puis tu le corriges toi-même dans le chapitre. Rapport au fil de l'eau : `FableEtudes/campagnes/math-2eme-sec-eco-services/audits/<slug>.md`. Brouillons : `/home/claude/scratch/audit-<slug>/`. Tu ne touches qu'aux chapitres de ton mandat.

Lis : la section `## 2.N` du chapitre dans `content/programmes-officiels/programme/2eme-sec-eco-services/mathematiques.md` ; `BRIEF-AUTEUR.md` (ce que l'auteur devait faire) ; `.claude/skills/content-engine/references/lecons-des-audits.md`, `quality-bar.md`, `math-and-notation.md` ; puis tout le chapitre.

1. **Clés, à l'aveugle** : extrais par script les questions SANS `correctOption`, `answerKey` ni `explanation`, résous-les toutes (python `fractions`), écris tes réponses dans un fichier, PUIS compare. Teste la vérité de CHAQUE option : une seule juste, aucune équivalente à la clé.
2. **Explications** : calcul juste, mène à la clé, l'erreur nommée produit bien le distracteur cité, aucun renvoi par lettre ou rang.
3. **Cours et résumé** : chaque exemple, tableau, piège, `::: verifie` refait ; règles avec leurs conditions ; cohérence interne ; conforme à la fiche (vocabulaire, bornes ⛔, [sic] non repris) ; tous les encadrés du manuel présents ; ce qui est testé est enseigné.
4. **Figures** : coordonnées recalculées, légende conforme, pas de fuite de clé. Rends et regarde chaque PNG : `node /home/claude/scratch/rendu.mjs <dossier> <scratch>/png`.
5. **Forme** : question qui rejoue le cours (exemple, `::: verifie`), doublons dans le chapitre, avec les autres chapitres du sujet et les voisins du mandat ; indice de forme ; distracteur absurde ; question qui en révèle une autre ; énoncé incomplet (arrondi, unité, base, intérêt simple ou composé) ; difficulté honnête ; français.

Gravité : BLOCKER (clé fausse ou ambiguë, énoncé faux, erreur de cours, figure fausse) / MAJOR / MINOR. Corrige BLOCKER et MAJOR, et les MINOR sûrs : correction minimale, recalculée par script, relue face au cours, aux autres questions et aux longueurs. Chaque correction au rapport : fichier, n°, défaut, ancien → nouveau. Ne supprime ni ne renumérote une question : réécris-la. N'invente pas de constats.

Avant de rendre : `python3 -I /home/claude/scratch/mesure.py <dossier>` (aucune alerte), depuis le moteur `npm run -s content:check`, `content:qa:strict -- --subject math-2eme-sec-eco-services`, `content:tranche -- --subject math-2eme-sec-eco-services --chapters <NN> --fresh --strict-lessons`, et `npx prettier --write` sur les `.json` touchés, `--check` sur les `.md`.

Retour (≤ 12 lignes) : par chapitre, questions re-résolues, BLOCKER/MAJOR/MINOR (BLOCKER en clair), tout corrigé ou non, ce qui vaut pour les autres chapitres, doutes.
