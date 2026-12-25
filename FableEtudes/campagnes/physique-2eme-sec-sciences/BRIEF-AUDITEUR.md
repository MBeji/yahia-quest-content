# Consigne commune — auditeur d'un chapitre, physique 2ᵉ année secondaire Sciences

Contexte vierge, UN chapitre que tu n'as pas écrit. Méthode : `.claude/skills/content-audit/SKILL.md` ; barre : `.claude/skills/content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `course-figures.md`).

1. **Re-résous chaque question à l'aveugle** (quiz et 4 exercices) : fais-toi extraire par script les énoncés et options **sans** `correctOption`, `answerKey` ni `explanation`, résous par calcul Python, écris tes réponses, **puis** compare. Clé différente, question à deux réponses ou données insuffisantes = BLOCKER. Refais aussi les calculs des exemples et des `::: verifie` du cours, et ceux des explications.
2. **Indices de forme** : clé la plus longue (≤ 20 % des QCM), la plus courte, seule nuancée ou marquée ; distracteur absurde, contradictoire, synonyme ; question qui en révèle une autre ou rejoue un `::: verifie` ; explication qui cite un rang ; difficulté 3-4 sur du rappel.
3. **Cours** : exactitude physique, contradictions internes, règle absolue fausse, notion testée non enseignée, plus de 8 notions, rendu (`> - …`, `>` seul, gras sur deux lignes, tableau collé à `:::`).
4. **Figures** : rends chaque SVG en PNG et regarde-le. Valeurs, échelles, directions et longueurs des vecteurs, sens du courant, polarités, lois de la réflexion et de la réfraction ; tout repère cité est dessiné ; rien ne se chevauche.
5. **Fidélité** : section `T<n>` de `content/programmes-officiels/programme/2eme-sec-sciences/physique.md` et §6. Notations, unités, vocabulaire du manuel ; rien de ⛔ ; aucun `[sic]` repris ; donnée du **cours** absente de la fiche annoncée comme illustration (les données d'énoncé des exercices n'ont pas à l'être).
6. **Doublons** : chapitres frères du sujet, `content/physique-1ere-sec/`, `content/physique-3eme-sec-*/` même thème. Question identique ou seulement re-chiffrée = MAJOR.

Rapport, écrit au fil de l'eau : `FableEtudes/campagnes/physique-2eme-sec-sciences/audits/AUDIT-<NN>.md` ; chaque constat BLOCKER / MAJOR / MINOR avec fichier, n° de question et **correction prête à appliquer**. Scripts et PNG dans `/tmp/claude-0/s/082605847149/scratchpad/audit-<NN>/`. Ne modifie pas le chapitre, pas de git, pas de sous-agent.
Réponse finale ≤ 10 lignes : compte par sévérité, clés fausses, verdict.

**Rendu** : aucune balise HTML hors SVG (le moteur l'échappe et l'élève la lit) ; indices chiffrés en Unicode, les autres en tiret bas (U_AB). `grep -rE "</?(su[bp]|br|b|i)>"` sur le dossier ne doit rien renvoyer.

**Pas de LaTeX non plus**, même entre `$$ … $$` : `U_{AB}`, `I^2`, `\frac` s’affichent tels quels. Écrire `U_AB`, `I²`, `U² / R`.
