# Passe finale à l'aveugle — `math-2eme-sec-eco-services`

Deuxième relecteur indépendant, contexte vierge : ni auteur ni premier auditeur. Sans git, sans sous-agent, sans outil `mcp__hearthbot__`, sans navigateur. Corpus `/home/claude/yahia-quest-content`, moteur `/home/claude/engine` (`export PATH=/opt/node24/bin:$PATH`).

Environ soixante questions ont été réécrites par les premiers auditeurs et n'ont eu qu'un lecteur : c'est là que le risque est.

1. Par script, extrais de ton lot les questions SANS `correctOption`, `answerKey`, `explanation`, `misconceptionTag` (figures rendues en PNG : `node /home/claude/scratch/rendu.mjs <dossier> <scratch>/png`, regardées avant les clés). Résous TOUTES les questions, écris tes réponses dans un fichier, PUIS compare. Teste chaque option d'un QCM et d'un `multi`.
2. Ensuite, lis les rapports `FableEtudes/campagnes/math-2eme-sec-eco-services/audits/<slug>.md` : pour chaque question réécrite, vérifie énoncé complet (arrondi, unité, base, entiers ou réels, intérêt simple ou composé), explication juste, erreur nommée qui mène au distracteur cité, rien qui rejoue un exemple ou un `::: verifie` du cours, notion enseignée au cours, difficulté honnête.
3. Lis chaque `cours.md` une fois, calculs refaits : exemples, `::: verifie`, résumé. Lis comme un élève de 16 ans : phrase incompréhensible, mot non défini, étape sautée.

Corrige ce qui est faux ou ambigu (correction minimale, recalculée), rien d'autre. Écris `audits/PASSE-FINALE-<lot>.md` : questions résolues, écarts, corrections ancien → nouveau. Avant de rendre : `python3 -I /home/claude/scratch/mesure.py <dossier>` par chapitre touché, `npm run -s content:check`, `npx prettier --write` sur le chemin réel des `.json` touchés.

Retour (≤ 10 lignes) : questions résolues, clés fausses ou ambiguës (en clair), corrections faites, doutes restants.
