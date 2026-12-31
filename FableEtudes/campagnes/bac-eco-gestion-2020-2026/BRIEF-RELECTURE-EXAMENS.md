# Consigne — relire les missions déjà publiées qui composent un examen blanc

**Le besoin.** Les missions d'une même session vont être réunies en **examen blanc noté** : l'élève y voit toutes les questions, énoncés **et options**, d'un bout à
l'autre. Aucune question ne doit donner la réponse d'une autre de la même épreuve. En Sciences expérimentales c'était le défaut le plus fréquent.

Lis `.claude/skills/content-engine/references/lecons-des-audits.md`, `math-and-notation.md`, `quality-bar.md`, puis `BRIEF-AUTEUR-MISSIONS.md` (« Pas de fuite »).
Travaille **session par session** (toutes les missions d'une session ensemble), avec la transcription officielle
`content/programmes-officiels/examens-nationaux/bac-eco-gestion/<matière>/<session>.md` sous les yeux.

Pour chaque session :
1. **Fuite** : prends la clé de chaque question et cherche-la dans les énoncés, options et figures de toutes les autres. `python3 FableEtudes/campagnes/bac-eco-gestion-2020-2026/fuites.py <fichiers>`
   donne des candidats (il ne voit que les nombres et le texte identique : ta lecture fait foi, pour les formules, les signes, les conclusions).
   N'est pas une fuite : une donnée imprimée du sujet ; un résultat imprimé par le sujet (« montrer que … ») si la question porte sur l'argument et non sur la valeur.
   Une explication ne compte pas pour l'examen, mais elle ne cite pas la clé d'une question plus loin.
2. **Clé** : re-résous chaque question (calcul par script). Clé fausse, deux options défendables, donnée différente du sujet ⇒ corrige.
3. **Couverture** : les questions du sujet non reprises, sans rien ajouter : signale-les seulement.
4. **Écriture** : fraction, exposant, indice lisibles (parenthèses, pas de LaTeX).

**Corrige toi-même**, au plus petit changement : redonner les données brutes à la place du résultat, changer un distracteur, faire porter la question sur l'argument.
Après chaque correction : clé unique, distracteurs faux et plausibles, énoncé autonome, clé jamais strictement la plus longue, explication accordée, pas de nouvelle fuite.
Ne change ni le nom des fichiers, ni l'ordre ou le nombre des questions, ni les récompenses. Ne touche qu'aux missions de ton lot.
Valide depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict` (un rouge qui ne nomme pas tes fichiers n'est pas le tien).
Pas de commit, pas de sous-agent. Brouillon : `/tmp/claude-0/s/790749684716/scratchpad/relecture-<lot>/`.

Écris le rapport dans `FableEtudes/campagnes/bac-eco-gestion-2020-2026/audits/relecture-<lot>.md` (court : questions relues, clés fausses, corrections en tableau
mission · question · défaut · correction, écarts de couverture), et réponds en dix lignes.
