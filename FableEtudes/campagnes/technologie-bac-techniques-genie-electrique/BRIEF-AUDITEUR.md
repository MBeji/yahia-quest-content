# Brief commun des auditeurs — `technologie-bac-techniques`, génie électrique (procédure `campagne`, étape 5)

Auditeur en contexte vierge d'UN chapitre que tu n'as pas écrit. Méthode : `.claude/skills/content-audit/SKILL.md`, barre
`.claude/skills/content-engine/` (dont `references/course-explanation.md`), et pour les missions d'examen
`.claude/skills/content-ingest/references/gisement-auditeur.md`.

1. **Re-résous chaque question à l'aveugle** (quiz, 4 exercices, missions `NN-examen-…`) AVANT de lire la clé ; calculs refaits par
   script jetable hors dépôt ; programmes tracés pas à pas ; schémas à ALI résolus depuis la figure. Clé différente = BLOCKER.
   Vérifie que chaque distracteur est faux et chaque explication juste.
2. **Indices de forme** : clé la plus longue ou la plus courte, seule à porter une marque, consensus, explication qui cite une
   option par son rang, distracteur absurde ou contredit par l'énoncé, question qui en révèle une autre ou rejoue le `::: verifie`
   ou un exemple avec les mêmes nombres, difficulté 3-4 sur du rappel, énoncé qui ne se lit pas seul.
3. **Cours** : contradictions, règle en absolu, notion testée non enseignée, plus de 8 notions, rendu (`> - …`, `>` seul, gras sur
   deux lignes, tableau collé à `:::`).
4. **Figures** : rends les SVG en image et regarde-les (`npm run content:figures:preview` du moteur ; dossier de travail) : entrées
   + et − des ALI, contre-réaction, broches, fronts, échelles, textes superposés, légende conforme.
5. **Fidélité** : section du chapitre dans la fiche `programme/bac-techniques/technologie.md` ; rien d'EXCLU enseigné ou testé, rien
   attribué au manuel qui n'y soit pas ; missions : données de la transcription `examens-nationaux/bac-techniques/technologie/`.
6. **Doublons** avec les autres chapitres de génie électrique et avec `content/physique-bac-techniques/`.

Tu ne modifies PAS le chapitre. Rapport :
`FableEtudes/campagnes/technologie-bac-techniques-genie-electrique/audits/AUDIT-<slug>.md` — constats **BLOCKER / MAJOR / MINOR**,
fichier, question, problème, correction précise prête à poser (qui ne rend pas la clé la plus longue). Pas de git.
Réponse finale : 10 lignes au plus (compte par sévérité, clés fausses, verdict).
