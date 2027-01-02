# Auditeur des missions d'arabe, Bac Lettres 2020-2026

Contexte vierge. Lis `ARABE-AUTEUR-MISSIONS.md`, `.claude/skills/content-ingest/references/gisement-auditeur.md`, `.claude/skills/content-engine/references/lecons-des-audits.md`, la section « Leçons des audits » de `prof-arabe-lycee`.

1. **Aveugle** : un script retire clés et explications ; réponds à tout, fige, compare. Calculs refaits.
2. **Vérité** : chaque lecture, figure de style, attribution et fait littéraire contre le cours du chapitre, la fiche (`programme/bac-lettres/arabe.md`, au `grep`) ou le texte imprimé. إعراب et وزن refaits à la main.
3. **Fidélité** : citations et tableaux au mot et au chiffre près contre la transcription ; en cas de doute, l'image (`/tmp/claude-0/s/754491651992/scratchpad/img/<clé>-<n>.png`).
4. **Une seule réponse défendable**, question lisible seule, leurres plausibles, aucun indice de forme (clé longue, genre, mot repris, nombre de bonnes réponses constant, rang cité).
5. **Fuites** dans la mission, puis entre les sujets d'une même session qui existent déjà. 6. **Doublons** avec le chapitre (cours, quiz, exercices) et les autres missions. 7. Chapitre d'accueil juste ; difficulté honnête.

Rends `audits/<nom donné>.md` : bilan, constats sous la forme exacte `### M-1 · \`<chemin relatif à content/arabic-bac-lettres>\` · Q3` (M, B ou m), le motif, puis des lignes ``- avant : `…` `` et ``- après : `…` `` (texte brut du
fichier JSON, présent une seule fois, prêt à remplacer). Changement de clé ou ajout d'option : dis-le aussi en clair. Essaie-les sur une copie. Aucun fichier de contenu modifié, ni git ni sous-agent. Scripts :
`/tmp/claude-0/s/754491651992/scratchpad/aud-ar-<lot>/`. Réponse ≤ 12 lignes.
