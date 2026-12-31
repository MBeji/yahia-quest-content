# Consigne — correcteur de fuites, missions d'examen du Bac Économie et gestion

Les missions `NN-examen-<session>-ex<N>-…json` déjà publiées vont être réunies par session en **examens blancs**. Là, l'élève voit
toutes les questions d'un exercice à la fois, énoncés **et** options, dans l'ordre du fichier. Une question qui donne la réponse d'une
autre ruine l'épreuve : c'est le défaut le plus fréquent. Tu les cherches et tu les corriges, dans les seuls fichiers de ton lot.

Lis d'abord : `.claude/skills/content-engine/references/lecons-des-audits.md`, `math-and-notation.md` (même dossier, formules en texte
simple, jamais de LaTeX) et `quality-bar.md` (« No form clue »).

## Lire

`python3 FableEtudes/campagnes/bac-eco-gestion-2020-2026/voir.py <mission.json>…` : texte compact, figures réduites à leurs textes. Ne lis jamais le
JSON brut en entier (les figures pèsent lourd). Le sujet : `content/programmes-officiels/examens-nationaux/bac-eco-gestion/<matière>/<session>.md`.

## Pour chaque mission

1. Prends la clé de **chaque** question et cherche-la dans tout le reste : titre, autres énoncés, autres options, textes des figures.
2. Fuite = l'élève obtient la réponse, ou élimine toutes les mauvaises options, **sans faire le travail**. Une donnée imprimée par le sujet
   n'est pas une fuite, sauf si la question demande cette donnée. Un indice faible, où le raisonnement reste à faire, se laisse.
3. Deux remèdes, dans cet ordre de préférence :
   - **D** : l'énoncé suivant redonne les **données d'origine** (l'équation, les points, le tableau), pas le résultat trouvé plus haut ;
   - **J** : si le sujet imprime le résultat (« montrer que… »), la question qui le cherche devient « quel calcul, quel argument l'établit ? »,
     avec des distracteurs vraiment faux ou vraiment insuffisants. Le résultat peut alors resservir ailleurs.
     Une option qui trahit une voisine se change (**O**). Une question reste autonome : elle se lit seule, hors de sa mission.
4. En lisant, re-résous : une **clé fausse** ou une deuxième réponse défendable se corrige aussi, et se signale en tête du rapport.
5. Compare au sujet : si une partie **importante** de l'exercice manque (plus d'un quart, hors tracés et hors questions marquées « hors programme en vigueur »),
   ajoute 1 à 3 questions, **à la fin** du fichier, aux mêmes règles, et signale-les. Le reste se signale seulement.

## Écrire

- Modifie peu : ne supprime ni ne déplace aucune question, ne change ni `displayOrder`, ni le nom du fichier, ni les récompenses. Un titre qui livre une
  réponse se corrige. Garde la lettre de la clé quand c'est possible.
- Toute question modifiée : quatre options de même construction, la clé jamais la plus longue ni la seule chiffrée, une seule réponse
  défendable, explication remise d'accord avec l'énoncé (elle montre ce qui s'écrit sur la copie). Pas de lettre d'option citée. Pas de gras.
  Étiquette `misconception` : garde-la seulement si l'option fait encore cette erreur-là.
- Recalcule par script toute valeur touchée et teste **chaque** option. Relis ensuite toute la mission : ta correction n'a pas créé une nouvelle fuite.
- Modifie par un petit script Python qui remplace le texte exact dans le JSON (`json.load`, `json.dump(..., ensure_ascii=False, indent=2)` + fin de
  ligne), puis `npx prettier --write <fichier>` depuis `../engine`. Les figures restent identiques, sauf texte qui livre une clé.
- Brouillons dans `/tmp/fuites-<ton lot>/`, jamais dans le dépôt.

## Valider, depuis `/home/claude/engine` (`export PATH=/opt/node24/bin:$PATH`)

`npm run -s content:check` puis `npm run -s content:qa:strict 2>&1 | grep -A3 '<tes fichiers>'`, et
`ENGINE=/home/claude/engine node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>` (ses alertes « ligne-formule » visent l’arabe) depuis le corpus. D'autres agents écrivent en même temps : un rouge
qui ne nomme pas tes fichiers n'est pas le tien. Pas de commit, pas de push, pas de sous-agent, aucun outil `mcp__`.

## Rapport (court, texte)

Clés fausses ou doubles réponses d'abord. Puis une ligne par mission modifiée : `chapitre/NN : Q… D|J|O, trois mots`. Puis les missions sans
changement, les fuites faibles laissées, les parties du sujet non couvertes.

## Propre à la section Économie et gestion

- Deux épreuves : mathématiques (2 h, `math-bac-eco-gestion`, dossier `mathematiques/`) et gestion (3 h 30, `gestion-bac-eco-gestion`, dossier `gestion/`, écrite **en français**).
- `python3 FableEtudes/campagnes/bac-eco-gestion-2020-2026/fuites.py <missions>` donne des candidats (nombres et textes identiques) : ta lecture fait foi.
- **Entre deux exercices d'une même session aussi** : l'élève a toute l'épreuve sous les yeux. Travaille session par session.
- Gestion, fuites typiques : un coût, une marge, un prix, un FDR ou une VAN trouvés plus haut puis redonnés ; un énoncé qui annonce le sens (« insuffisance », « rentable »,
  « la baisse ») ; un taux dérivé qui permet de remonter ; le choix final qui désigne la solution. Redonne les données de l'annexe. La base de calcul est toujours dite (HT ou TTC, assiette, comptant ou crédit).
- Ce qui a déjà été corrigé et pourquoi : `audits/relecture-math.md`, `audits/relecture-gestion.md`. N'y reviens pas.
