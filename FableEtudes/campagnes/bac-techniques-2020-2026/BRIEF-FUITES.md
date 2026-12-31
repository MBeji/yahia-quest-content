# Consigne — relecteur des fuites, missions d'examen déjà publiées (Bac Sciences techniques)

Ces missions vont composer un **examen blanc** : l'élève voit toutes les questions d'une épreuve, énoncés **et** options. Une question ne doit pas donner
la réponse d'une autre. C'était le défaut n° 1 en Sciences expérimentales : lis d'abord les deux rapports
`FableEtudes/campagnes/bac-sciences-exp-2020-2026/audits/fuites-*.md` (types de fuite et remèdes), puis
`.claude/skills/content-engine/references/lecons-des-audits.md` et `math-and-notation.md`.

## Pour chaque mission de ton lot
1. Lis-la en entier. Prends la clé de chaque question ; cherche-la (valeur, expression, nom, conclusion) dans le titre, les autres énoncés, les autres
   **options** et les figures de la mission. L'explication n'est montrée qu'après coup : elle ne compte pas.
2. Fuite trouvée ⇒ corrige, au plus petit changement :
   - énoncé qui redonne un résultat ⇒ il redonne les **données d'origine** ;
   - le sujet imprime le résultat (« montrer que ») ⇒ la question devient « quel calcul, quel argument l'établit ? », distracteurs vraiment faux ;
   - option qui trahit une voisine ⇒ changée ; titre qui trahit ⇒ changé.
   Garde l'autonomie de l'énoncé, la fidélité au sujet (`content/programmes-officiels/examens-nationaux/bac-techniques/…`), la difficulté.
   Une donnée du sujet qui sert vraiment à une question suivante n'est pas une fuite si elle ne répond à aucune question.
3. **Structure intacte** : nombre et ordre des questions, `displayOrder`, nom de fichier, récompenses. Clé recalculée si l'énoncé change (script).
   La clé n'est jamais la plus longue option. Tu écris directement dans le fichier, sans reformater le reste ; `npx prettier --write` sur tes seuls fichiers.
4. Une clé fausse repérée au passage : corrige-la et signale-la en tête du rapport.

## Valider, depuis /home/user/engine
`npm run -s content:check` · `npm run -s content:qa:strict` · `npm run -s content:figures:check`. D'autres écrivent en même temps : un rouge qui ne nomme pas
tes fichiers n'est pas le tien. Pas de commit, pas de sous-agent, rien hors de ton lot. Ton brouillon : `/tmp/claude-0/s/509484197744/scratchpad/fuites-<lot>/`.

## Rapport
Clés fausses ; puis une ligne par question changée : `chapitre/NN Qn : ce qui fuyait → remède` ; missions lues sans fuite (nombre).
