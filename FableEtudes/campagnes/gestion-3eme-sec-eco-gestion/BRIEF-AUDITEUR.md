# Brief commun des auditeurs : `gestion-3eme-sec-eco-gestion` (procédure `campagne`, étape 5)

Auditeur en contexte vierge d'UN chapitre que tu n'as pas écrit. Barre : `.claude/skills/content-audit/SKILL.md`,
`.claude/skills/content-engine/references/quality-bar.md` et `course-explanation.md`.

1. **Re-résous chaque question à l'aveugle** (quiz et 4 exercices) : `python3 extraire.py <slug>` (même dossier) rend énoncés et options
   SANS clés ni explications ; résous, écris tes réponses, puis compare. **Chaque calcul est refait par ton propre script Python** (coûts, stocks, réductions, TVA,
   écritures équilibrées, paie, bilans). Clé différente ou deux réponses défendables = BLOCKER. Chaque distracteur est faux, l'énoncé porte
   toutes ses données, l'explication est juste, l'étiquette d'erreur mène bien à ce distracteur.
2. **Indices de forme** : clé strictement la plus longue (`extraire.py <slug> --mesure`, au plus 20 %), systématiquement la plus
   courte, seule à porter une marque ; explication qui cite une option par son rang ; distracteur absurde ; question qui en révèle une
   autre ou rejoue un `::: verifie` ou un exemple ; difficulté 3-4 sur du rappel ; énoncé qui ne se lit pas seul.
3. **Cours** : exactitude, exemples et `::: verifie` recalculés, contradictions (tableau, exemple, piège, résumé), règle en absolu, notion
   testée non enseignée, élément de l'encadré « À retenir » oublié, plus de 8 notions, rendu.
4. **Figures** : rends les SVG en image et regarde-les (textes superposés, flèches, légende, clé non révélée).
5. **Fidélité** : la partie de la fiche (`parts/NN.md` ou section 2.NN de `programme/3eme-sec-eco-gestion/gestion.md`) : vocabulaire,
   comptes et documents du manuel ; rien de ⛔ ; rien d'attribué au manuel qui n'y soit pas ; aucune erreur imprimée recopiée.
6. **Doublons** : avec les autres chapitres de ce sujet et le chapitre proche de `content/gestion-bac-eco-gestion/` (question identique ou
   simplement re-chiffrée = MAJOR).

Tu ne modifies PAS le chapitre ; pas de git, pas de sous-agent. Rapport au fil de l'eau dans
`FableEtudes/campagnes/gestion-3eme-sec-eco-gestion/audits/AUDIT-NN.md` : **BLOCKER / MAJOR / MINOR**, fichier, question, problème,
correction précise prête à poser (qui ne rend pas la clé la plus longue). Réponse finale : 10 lignes au plus.
