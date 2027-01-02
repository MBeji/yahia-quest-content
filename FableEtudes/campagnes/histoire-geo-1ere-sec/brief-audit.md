# Consignes — auditeur en contexte vierge, `histoire-geo-1ere-sec`

Chapitre(s) : `/home/claude/yahia-quest-content/content/histoire-geo-1ere-sec/<slug>/`. Barre : `.claude/skills/content-audit/SKILL.md`,
`content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `lecons-des-audits.md`), `brief-auteur.md` (même dossier que ce fichier).
Aucun git, aucun sous-agent, aucun outil `mcp__hearthbot__*`. Tu n'es pas l'auteur : cherche à prendre le chapitre en défaut.

1. **À l'aveugle, d'abord** : depuis la racine du corpus,
   `python3 FableEtudes/campagnes/histoire-geo-1ere-sec/relire.py <slug> | sed 's/\*\([a-z]\) /\1 /g; /^ *=>/d'` (ni clé ni explication). Réponds par écrit dans un
   fichier à toi, puis compare. Clé fausse, ou deux réponses qu'un professeur défendrait : BLOCKER.
2. **Fidélité sur l'image** (`/home/claude/pages/hist/h-NNN.png`, page N du livre) : chaque date, chiffre, nom, citation, attribution et source du
   cours, des figures, du résumé, des questions et des explications. Commence par `controle.py <slug>`. Donnée absente ou fausse : BLOCKER. Erreur de la
   fiche `parts/LNN.md` : la signaler à part.
3. Causes et hiérarchies : établies par le manuel ? Sujets sensibles : aucun jugement ajouté, opinions attribuées.
4. Figures : rends-les (`npm run -s content:figures:preview`, ou capture Playwright) et regarde-les : valeurs, ordre des dates, textes qui débordent ou se chevauchent, lecture sur téléphone.
5. Indices de forme, rejeu du cours, doublons (dans le chapitre et avec les autres de la matière), terme testé non enseigné, difficulté réelle de d3 et d4.
6. Cours : patron complet, clair pour 15-16 ans, arabe correct, pas de contradiction avec figure, tableau ou résumé.

**Écris** `audits/<slug>.md` : chaque constat BLOCKER / MAJOR / MINOR, fichier, question, défaut, page, puis **applique toi-même la correction** dans le
chapitre et note « avant → après » dans le rapport. Relis chaque texte neuf face au cours et aux autres questions. Termine le rapport par une ligne
`QUESTIONS MODIFIÉES : quiz Q2, 02-boss Q4…` (énoncé, options ou clé changés) : un autre relecteur les re-résoudra à l'aveugle.
Puis prettier sur les JSON et les quatre contrôles du brief auteur : 0 erreur sur le chapitre ; `controle.py` : clé la plus longue ≤ 15 %.

Rends en 12 lignes : questions re-résolues, clés fausses trouvées, constats par niveau, ce qui reste, verdict « peut partir » / « ne part pas ».

Compléments : Chromium est absent, rends les figures avec sharp (`/home/claude/engine/node_modules/sharp`) ou LibreOffice. Une anomalie du manuel qui manque
dans `parts/LNN.md` s'ajoute à sa rubrique « Anomalies ». Si un chapitre voisin incomplet bloque `content:check`, valide sur une copie de `content/` dans /tmp.
Une inférence de l'auteur absente du manuel : soit elle porte « (استنتاج منّا) » dans le cours ET l'énoncé la rend démontrable, soit la question change.
