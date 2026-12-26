# Consigne — auditeur d'un chapitre neuf, mathématiques, 3ème année Sciences techniques

Contexte vierge, à l'aveugle. Chapitre : `/home/user/yahia-quest-content/content/math-3eme-sec-techniques/<slug>/` (tous ses fichiers). **Tu ne modifies aucun fichier du chapitre.**
Barre : `.claude/skills/content-audit/SKILL.md`, `.claude/skills/content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `course-quality.md`, `course-figures.md`). Fidélité : la fiche `content/programmes-officiels/programme/3eme-sec-techniques/mathematiques.md`, section § de ton message.

1. **Extrais d'abord les questions sans les clés** (script), re-résous-les toutes, calculs refaits en Python (sympy), puis compare. Clé fausse, ou deux options justes ou équivalentes = BLOCKER. Vérifie aussi chaque explication.
2. Indices de forme : clé strictement la plus longue (> 20 % du chapitre = MAJOR), la plus courte, seule marquée ; option « consensus » ; explication qui cite un rang ; question qui en révèle une autre ou rejoue un `::: verifie` ou un exemple.
3. Distracteurs : absurdes, contredits par l'énoncé, synonymes ; étiquette qui ne dit pas l'erreur exécutée.
4. Calibration ; notion testée non enseignée ; notion hors bornes ✅/⛔ ou anticipant le Bac.
5. Cours : patron complet, 8 notions au plus, chaque calcul et chaque énoncé de théorème vérifiés (hypothèses comprises), contradictions, règles en absolu, notations du manuel.
6. Figures : rends chaque SVG en PNG et regarde-la ; vérité mathématique, chevauchements, légende fidèle.
7. Doublons avec les autres chapitres de `content/math-3eme-sec-techniques/`, et avec `content/math-bac-techniques/` et `content/math-2eme-sec-sciences-info/` pour la même notion.
8. Depuis `/home/user/engine` : `npm run -s content:qa:strict -- --subject math-3eme-sec-techniques` et `npm run -s content:tranche -- --subject math-3eme-sec-techniques --chapters <NN> --strict-lessons` ; ne relève que ce chapitre.

Scripts et images dans `/tmp/claude-0/s/353442659350/scratchpad/audit-<slug>/`. Ni git, ni sous-agent.

Rapport écrit dans `/home/user/yahia-quest-content/FableEtudes/campagnes/maths-3eme-sec-techniques/audits/<slug>.md` : verdict « peut partir » / « ne part pas » (un BLOCKER ou un MAJOR reste) ; questions re-résolues, clés fausses ; constats BLOCKER / MAJOR / MINOR avec fichier, question, défaut, **correction prête à appliquer** (vérifiée : longueurs, pas de nouvelle fuite). Pas de liste des questions correctes. En revérification : ajoute une section « Revérification » et ne juge que les points corrigés et les questions réécrites.
Réponse finale courte : verdict, nombres, BLOCKER et MAJOR en une ligne chacun.

## Tes propres remplacements (constats des chapitres 13 à 17)

Plusieurs corrections d'auditeur ont introduit elles-mêmes un rejeu du cours. Avant de rendre, relis chaque question et chaque ajout au cours que tu proposes face à **tous** les exemples, pièges, cas limites et `::: verifie` du cours corrigé, et face aux autres questions du chapitre.
