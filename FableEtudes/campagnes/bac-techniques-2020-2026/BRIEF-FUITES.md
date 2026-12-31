# Consigne — correcteur de fuites, missions d'examen du Bac Sciences techniques

Les missions `NN-examen-<session>-ex<N>-…json` déjà publiées vont être réunies par session en **examens blancs**. Là, l'élève voit
toutes les questions d'un exercice à la fois, énoncés **et** options, dans l'ordre du fichier. Une question qui donne la réponse d'une
autre ruine l'épreuve : c'est le défaut le plus fréquent. Tu les cherches et tu les corriges, dans les seuls fichiers de ton lot.

Lis d'abord : `.claude/skills/content-engine/references/lecons-des-audits.md`, `math-and-notation.md` (même dossier, formules en texte
simple, jamais de LaTeX) et `quality-bar.md` (« No form clue »).

## Lire

`python3 FableEtudes/campagnes/bac-techniques-2020-2026/voir.py <mission.json>…` : texte compact, figures réduites à leurs textes. Ne lis jamais le
JSON brut en entier (les figures pèsent lourd). Le sujet : `content/programmes-officiels/examens-nationaux/bac-techniques/<matière>/<session>.md`.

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

## Propre à la section Sciences techniques

- Trois épreuves : mathématiques (3 h, `mathematiques/`), sciences physiques (3 h, chimie puis physique, `sciences-physiques/`), technologie (4 h, `technologie/`,
  partie A génie mécanique puis partie B génie électrique, 10 points chacune).
- `python3 FableEtudes/campagnes/bac-techniques-2020-2026/fuites.py <missions>` donne des candidats (nombres et textes identiques) : ta lecture fait foi.
- **Entre deux exercices d'une même session aussi** : l'élève a toute l'épreuve sous les yeux. Travaille session par session.
- Ce qui a été corrigé ailleurs, à lire vite pour les types de fuites et les remèdes : `campagnes/bac-sciences-exp-2020-2026/audits/fuites-*.md`.
- **Maths** : programme en vigueur `content/programmes-officiels/programme/bac-techniques/`. Fuites typiques : une dérivée, un signe, une limite ou une racine redonnée ;
  un énoncé qui dit « croissante » ou « perpendiculaires » alors qu'une autre question le demande ; l'équation du plan ou l'affixe trouvée plus haut.
- **Physique, chimie** : `exN` est le numéro **dans sa partie**. Fuites typiques : une valeur trouvée plus haut redonnée comme donnée (r, L, C, τ, N₀, pH, Ka) ; un titre ou un
  énoncé qui nomme le phénomène demandé ; une graduation de figure qui livre la valeur ; deux courbes déjà identifiées. Redonne la courbe, le tableau ou la mesure d'origine.
  Une donnée imprimée en tête du sujet se garde. Unités, chiffres significatifs et tolérances des `numeric` restent justes après ta correction.
- **Technologie** : plusieurs missions (`q1-q2-…`) reprennent des questions choisies d'une même session ; certaines questions du sujet ont été écartées, voir
  `campagnes/technologie-bac-techniques-genie-electrique/ROUTAGE-MISSIONS.md` : ne les ajoute pas. Fuites typiques : rapport de réduction, vitesse, couple, puissance ou
  diamètre trouvé dans une question et donné dans une autre, y compris **entre génie mécanique et génie électrique** ; repère d'une pièce nommé dans un FAST ou une
  chaîne puis demandé ; équation de GRAFCET ou niveau logique redonné. Une valeur imprimée au dossier technique n'est pas une fuite.
  L'étape 5 (ajouter des questions) ne s'applique pas à la technologie : signale seulement la part du sujet qui manque.
