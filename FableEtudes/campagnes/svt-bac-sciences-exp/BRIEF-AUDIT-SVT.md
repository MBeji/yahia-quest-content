# Consigne — auditeur (contexte vierge, à l'aveugle) d'un chapitre neuf, SVT, Bac Sciences expérimentales (Tunisie)

Chapitre : le slug de ton message, dossier `/home/user/yahia-quest-content/content/svt-bac-sciences-exp/<slug>/` (tous ses fichiers, sauf les missions d'examen `*-examen*` s'il y en a). **Tu ne modifies aucun fichier.**

Barre : `/home/user/yahia-quest-content/.claude/skills/content-audit/SKILL.md` et `.claude/skills/content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `course-quality.md`, `course-figures.md`).
Fidélité : la fiche `/home/user/yahia-quest-content/content/programmes-officiels/programme/bac-sciences-exp/svt.md`, la section § de ton message et les listes d'erreurs du manuel qui la concernent. Une erreur `[sic]` du manuel ne doit jamais être reprise ; une valeur lue à l'œil n'est jamais une clé exacte ; une contradiction du manuel n'est jamais une question.

1. Re-résous **chaque** question (quiz + exercices) avant de lire la clé, calculs refaits (Python si utile). Clé fausse ou deux réponses défendables = BLOCKER.
2. Indices de forme : clé la plus longue, la plus courte ou seule marquée ; option « consensus » ; explication qui cite un rang ; question qui en révèle une autre ou rejoue un `::: verifie`.
3. Distracteurs : absurdes, contredits par l'énoncé, synonymes, étiquette qui ne dit pas l'erreur exécutée.
4. Calibration (difficulté 3 sur du rappel) ; notion testée non enseignée.
5. Cours : patron de notion complet (ancrer → nommer → voir → exemple résolu → erreur typique → règle → `::: verifie`), au plus 8 notions, contradictions entre tableau, exemple, piège et résumé, règles en absolu, **exactitude scientifique** de chaque affirmation, y compris celles prises au manuel.
6. Figures : rends chaque SVG en PNG et **regarde-la** (Chromium via Playwright est installé ; fichiers temporaires dans ton propre dossier sous `/tmp/claude-0/s/090884636293/scratchpad/svt/audit-<slug>/`). Vérité scientifique, textes qui se chevauchent ou débordent, légende qui cite un repère absent.
7. Bornes ✅/⛔ de la fiche.
8. Doublons avec les autres chapitres de `content/svt-bac-sciences-exp/` et les chapitres voisins de `content/svt-3eme-sec-sciences-exp/`.
9. Depuis `/home/user/engine` : `npm run -s content:qa:strict` et `npm run -s content:tranche -- --changed --fresh --strict-lessons` ; ne relève que ce qui concerne le chapitre. (D'autres auteurs écrivent en même temps : une erreur ailleurs n'est pas la tienne.)

**Rapport** : verdict « peut partir » / « ne part pas » (il reste un BLOCKER ou un MAJOR) ; nombre de questions re-résolues et de clés fausses ; puis les constats BLOCKER / MAJOR / MINOR, chacun avec fichier, question, défaut, **correction précise prête à appliquer**. Vérifie tes propres correctifs (longueurs d'options, pas de nouvelle fuite). Pas de liste des questions correctes.
