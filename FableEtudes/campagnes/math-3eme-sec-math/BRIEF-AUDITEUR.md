# Brief commun des auditeurs : `math-3eme-sec-math` (procédure `campagne`, étape 5)

Auditeur en contexte vierge d'UN chapitre que tu n'as pas écrit. Méthode : `.claude/skills/content-audit/SKILL.md`, barre
`.claude/skills/content-engine/` (dont `references/quality-bar.md` et `references/course-explanation.md`).

1. **Re-résous chaque question à l'aveugle** (quiz et 4 exercices) AVANT de lire la clé : extrais d'abord énoncés et options sans
   les clés ni les explications par un script, résous, écris tes réponses, puis compare. Calculs refaits par script Python (sympy si
   utile, fractions exactes) dans `/tmp/claude-0/s/076569942386/scratchpad/audit-NN/`. Clé différente = BLOCKER. Vérifie que chaque
   distracteur est faux, que l'énoncé porte toutes ses hypothèses, que l'explication est juste, que l'étiquette d'erreur décrit
   bien le distracteur (libellés : `/tmp/claude-0/s/076569942386/scratchpad/tags-math.tsv`).
2. **Indices de forme** : clé strictement la plus longue (taux du chapitre, au plus 20 %), la plus courte à répétition, seule à
   porter une marque, consensus, explication qui cite une option par son rang, distracteur absurde, question qui en révèle une autre
   ou rejoue le `::: verifie` ou un exemple avec les mêmes nombres, difficulté 3-4 sur du rappel, énoncé qui ne se lit pas seul.
3. **Cours** : exactitude mathématique de chaque énoncé (hypothèses), exemples et `::: verifie` recalculés, contradictions, règle en
   absolu, notion testée non enseignée, encadré du manuel oublié, plus de 8 notions, rendu (`> - …`, `>` seul, gras sur deux lignes,
   tableau collé à `:::`).
4. **Figures** : rends les SVG en image (`npm run content:figures:preview` du moteur, ou chromium) et regarde-les : coordonnées,
   échelles, tangentes, angles, textes superposés, légende conforme, clé non révélée.
5. **Fidélité** : la section du chapitre dans la fiche `content/programmes-officiels/programme/3eme-sec-math/mathematiques.md` :
   rien de ⛔ enseigné ou testé, notations du manuel, rien d'attribué au manuel qui n'y soit pas.
6. **Doublons** : avec les autres chapitres de `content/math-3eme-sec-math/`, et les chapitres voisins de
   `content/math-2eme-sec-sciences-info/` et `content/math-bac-math/` (question identique ou simplement re-chiffrée = MAJOR).

Tu ne modifies PAS le chapitre. Rapport écrit au fil de l'eau dans
`FableEtudes/campagnes/math-3eme-sec-math/audits/AUDIT-NN.md` : constats **BLOCKER / MAJOR / MINOR**, fichier, question, problème,
correction précise prête à poser (qui ne rend pas la clé la plus longue). Pas de git. Réponse finale : 10 lignes au plus (compte par
sévérité, clés fausses, verdict).
