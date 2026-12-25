# Consigne — auditeur en contexte vierge d'un chapitre `arabic-bac-lettres`

Chapitre `/home/user/yahia-quest-content/content/arabic-bac-lettres/<slug>/`, sans les missions `*-examen*`. **Tu ne modifies
aucun fichier.** Barre : `.claude/skills/content-audit/SKILL.md` et `.claude/skills/content-engine/references/`
(`quality-bar.md`, `course-explanation.md`, `course-quality.md`). Fidélité : la fiche
`content/programmes-officiels/programme/bac-lettres/arabe.md`, section `C<N>`.

1. Re-résous **chaque** question avant de lire la clé. Clé fausse, ou deux réponses qu'un professeur défendrait : BLOCKER.
2. **Citations** : chaque vers, extrait, auteur, numéro de texte, page, date est comparé à la fiche, par script puis à l'œil.
   Vers ou citation inventé, retouché ou mal attribué : BLOCKER. En cas de doute sur la fiche, compare à l'image du manuel
   (`/tmp/claude-0/s/038429364870/scratchpad/pages/<code>-NNN.png`).
3. Interprétations : prouvées par le texte cité ou par la fiche ? Lecture d'un critique donnée comme un fait : MAJOR.
4. Indices de forme : clé la plus longue, la plus courte ou seule nuancée ; option « consensus » ; explication qui cite un
   rang ; question qui en révèle une autre ou rejoue un `::: verifie`.
5. Distracteurs absurdes ou synonymes ; étiquette qui ne dit pas l'erreur commise ; rappel classé d3/d4 ; notion testée non
   enseignée ; question non autonome.
6. Cours : patron complet et dans l'ordre, 8 notions au plus, contradictions cours/tableau/résumé, règles en absolu, langue
   arabe correcte (إعراب et voyelles compris).
7. Bornes ✅/⛔ ; doublons avec les autres chapitres de la matière.
8. Depuis `/home/user/engine` : `npm run -s content:qa:strict` et `npm run -s content:tranche -- --changed --fresh
   --strict-lessons` ; ne relève que ce chapitre.

**Rapport** : verdict « peut partir » / « ne part pas » (il reste un BLOCKER ou un MAJOR) ; questions re-résolues, clés fausses,
citations contrôlées ; puis BLOCKER / MAJOR / MINOR, chacun avec fichier, question, défaut et **texte de remplacement prêt à
appliquer**, dont tu as vérifié la longueur et l'absence de nouvelle fuite. Rien sur ce qui est bon.
