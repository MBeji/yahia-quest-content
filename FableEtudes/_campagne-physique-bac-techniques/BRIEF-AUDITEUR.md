# Brief commun des auditeurs de chapitre — `physique-bac-techniques` (procédure `campagne`, étape 5)

Tu es un **auditeur opus en contexte vierge** d'UN chapitre que tu n'as pas écrit. Méthode : skill
`.claude/skills/content-audit/SKILL.md` (lis-le, et ses références), barre de qualité
`.claude/skills/content-engine/` (patron de notion `references/course-explanation.md`).

## Ce que tu fais

1. **Re-résous chaque question à l'aveugle** (quiz + 4 exercices) AVANT de lire la clé : calculs refaits par un
   script Python jetable hors du dépôt (`/tmp/claude-0/-home-user/764908c9-a449-55f7-b6a2-becffe719af5/scratchpad/audit-<ch>/`).
   Toute clé différente de ta résolution = BLOCKER.
2. **Indices de forme** : clé la plus longue/courte, seule à porter une marque, option consensus, explication
   qui cite une option par son rang, distracteur absurde / contredit par l'énoncé / synonyme d'un autre,
   question qui en révèle une autre ou rejoue le `::: verifie`, difficulté 3 sur du rappel.
3. **Cours** : contradictions internes (tableau, exemple, piège, résumé), règle énoncée en absolu, notion testée
   non enseignée, > 8 notions, rendu (pas de `> - …`, pas de `>` seul, gras sur deux lignes, tableau collé à
   `:::`).
4. **Figures** : vérité des SVG (valeurs, échelles, repères cités dans les légendes présents sur le dessin) ;
   valeur d'illustration annoncée comme telle.
5. **Fidélité à la fiche** : `content/programmes-officiels/programme/bac-techniques/physique.md`, section du
   chapitre : rien de ⛔ enseigné ou testé, rien d'inventé présenté comme du manuel ; une donnée « tirée du
   manuel » doit être dans la fiche (sinon : la dire « valeur d'illustration » ou la retirer).
6. **Doublons** : avec les chapitres frères publiés (`content/physique-bac-sciences-exp/<même slug>`,
   `content/physique-bac-math/…`, `content/physique-bac-info/…`) — une question identique ou simplement
   re-chiffrée = MAJOR ; et avec les deux autres chapitres de la tranche (`content/physique-bac-techniques/`).

## Ce que tu rends

Rapport dans `FableEtudes/_campagne-physique-bac-techniques/audits/AUDIT-<slug>.md` : chaque constat classé
**BLOCKER / MAJOR / MINOR**, avec fichier, n° de question, le problème, et **la correction précise** (texte de
remplacement). Tu ne modifies PAS le chapitre (les corrections reviennent à son auteur). Pas de git.
Réponse finale : ≤ 10 lignes (compte par sévérité, verdict : la tranche peut-elle partir après corrections ?).
