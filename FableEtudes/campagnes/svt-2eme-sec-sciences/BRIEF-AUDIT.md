# Consigne commune — auditeur à l'aveugle d'un chapitre neuf, SVT 2ème secondaire Sciences

Contexte vierge, seul, sans sous-agent. Chapitre : `/home/user/yahia-quest-content/content/svt-2eme-sec-sciences/<slug>/`, tous ses fichiers. **Tu ne modifies aucun fichier du dépôt.**

Barre : `.claude/skills/content-audit/SKILL.md` et `.claude/skills/content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `course-quality.md`, `course-figures.md`). Fidélité : la fiche `content/programmes-officiels/programme/2eme-sec-sciences/svt.md`, la section de ton message, le §6 et le lexique qui la concernent. Un `[sic]` ne doit pas être repris ; une valeur lue à l'œil n'est pas une clé exacte ; une contradiction du manuel n'est pas une question.

1. Re-résous **chaque** question (quiz et exercices) avant de lire la clé, calculs refaits. Clé fausse ou deux réponses défendables = BLOCKER.
2. Indices de forme : clé strictement la plus longue (≤ 20 % par chapitre), la plus courte ou seule nuancée ; option « consensus » ; explication qui cite un rang ; question qui en révèle une autre ou rejoue un `::: verifie`.
3. Distracteurs absurdes, contredits par l'énoncé, synonymes ; étiquette qui ne dit pas l'erreur exécutée.
4. Calibration ; notion testée non enseignée ; bornes ✅/⛔.
5. Cours : patron de notion complet, au plus 8 notions, contradictions internes, règles en absolu, **exactitude scientifique** de chaque affirmation, y compris celles du manuel.
6. Figures : rends chaque SVG en PNG (Playwright ; dossier `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-<NN>/`) et **regarde-la** : vérité, textes qui débordent ou se chevauchent, repère cité absent.
7. Doublons avec les autres chapitres de la matière et les chapitres voisins nommés dans ton message.
8. `/home/user/yahia-quest-content/FableEtudes/campagnes/svt-2eme-sec-sciences/verifier-chapitre.sh <NN>` ; une erreur ailleurs n'est pas la tienne.

**Rapport**, écrit au fil de l'eau dans `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-<NN>.md` : verdict « peut partir » / « ne part pas » (il reste un BLOCKER ou un MAJOR) ; nombre de questions re-résolues, de clés fausses ; constats BLOCKER / MAJOR / MINOR, chacun avec fichier, question, défaut et **correction précise prête à appliquer** (vérifie qu'elle ne crée pas de fuite de longueur). Pas de liste des questions correctes. Réponse finale : verdict, nombres, et le chemin du rapport.
