# Consigne — auteur d'un chapitre neuf, العربية, 4ème année Lettres (`arabic-bac-lettres`)

Tu écris UN chapitre complet dans `/home/user/yahia-quest-content/content/arabic-bac-lettres/<slug>/`. D'autres auteurs
écrivent les chapitres voisins : ne touche à aucun autre dossier. Pas de git, pas de SQL, pas de sous-agent, aucun PDF.

## Source unique
La section `C<N>` de ton chapitre dans `content/programmes-officiels/programme/bac-lettres/arabe.md`, et son bloc « Synthèse »
(notions, bornes ✅/⛔, coquilles).
- **N'invente ni vers, ni citation, ni attribution, ni date.** Tout texte entre guillemets est recopié de la fiche, avec
  auteur, numéro du texte et page. Un passage que la fiche ne donne qu'en résumé se paraphrase sans guillemets.
- Interprétation : seulement ce que la fiche établit (« (déduit) » compris) ou ce que le texte cité prouve à lui seul.
  Une lecture critique est attribuée à son auteur (« يرى فلان… »), jamais donnée comme un fait.
- `[?]` et `[sic]` ne deviennent jamais une question ni une citation.
- Un mètre, une figure de style, une glose : uniquement si la fiche le donne, ou si le vers cité le montre sans débat.

## À lire avant d'écrire
`/home/user/yahia-quest-content/.claude/skills/` : `content-engine/SKILL.md` et `references/` (`content-schema.md`,
`quality-bar.md`, `course-explanation.md`, `course-quality.md`, `style-guide.md`, `rewards-and-modes.md`,
`expert-exercises.md`), `content-ecole-tn/SKILL.md`, `prof-arabe-lycee/SKILL.md`. Modèle de forme (JSON, ton) :
`content/philosophie-bac-lettres/01-aniyya-ghayriyya/` sans ses missions `*-examen*`. Lis aussi les chapitres déjà écrits
de `content/arabic-bac-lettres/` : change la TÂCHE d'un chapitre à l'autre, pas seulement le texte.

## À écrire
- `chapter.json` : `title`, `description` (liste des notions), `displayOrder` = N, `manuel` = {code, pages} du manifeste,
  `sources` = programme officiel (4ème année, شعبة الآداب, CNP) + manuel avec textes et pages + la fiche §C<N>.
- `cours.md` au patron de notion, dans cet ordre : ancrer (un vers, une scène, une question) → nommer (`::: definition`) →
  voir (vers ou extrait cité + tableau de lecture ; pas de figure SVG, sauf خطاطة du manuel) → exemple résolu
  (`::: exemple` : une analyse menée pas à pas, texte → procédé → effet → sens, chaque pas avec son « لأنّ ») → erreur
  typique (`::: piege`) → règle (`::: propriete` ou `::: methode`) → `::: verifie` (réponse repliée) ; `::: retenir`.
  **8 notions au plus.** L'élève passe un مقال et un تحليل نصّ : montre comment chaque notion y sert.
- `resume.md` : une puce par notion, même ordre.
- `quiz.json` : 5 questions, une par notion principale.
- `exercices/01-pratique.json` (d1, practice 50/10), `02-boss.json` (d3, boss 120/30), `03-revision.json` (d2, practice
  75/15), `04-defi.json` (d4, challenge 300/60) : 6 questions chacun, `displayOrder` 1 à 4. Mêmes modes et libellés que le modèle.
- Aucune mission d'examen : elles viennent ensuite.

## Ce qui se teste
Sens d'un mot DANS le vers, relier un vers au معنى, nommer un procédé et dire son effet, repérer la structure d'un texte,
distinguer la thèse défendue de la thèse combattue, type d'argument, fonction d'un personnage, d'un lieu, d'un dialogue,
choisir l'argument ou le شاهد qui sert une إشكاليّة, ordonner un plan. Peu de restitution (« qui a écrit… ») : 1 question
sur 6 au plus, jamais en difficulté 3 ou 4. Chaque question contient le vers ou l'extrait dont elle a besoin (tirage au hasard).

## Défauts que l'audit rejettera
Deux réponses défendables (le plus fréquent en littérature : si une lecture concurrente se tient, resserre la question sur
ce que dit le texte cité) ; clé la plus longue, la plus courte, ou seule nuancée ; option « tout à la fois » ; distracteur
absurde ou synonyme ; explication qui cite le rang d'une option ; question qui en révèle une autre ou rejoue un
`::: verifie` ; rappel classé difficile ; notion testée non enseignée ; règle en absolu ; cours, tableau et résumé qui se
contredisent ; citation retouchée. L'explication dit pourquoi la clé est juste ET pourquoi le distracteur tentant ne l'est pas.

## Étiquettes
Cherche d'abord dans `content/misconceptions.json` (`arabe.*`). S'il en manque une, SEULEMENT par
`python3 /home/user/yahia-quest-content/FableEtudes/campagnes/arabe-bac-lettres/addtag.py <id> "<fr>" "<en>" "<ar>"`.
Le libellé dit l'erreur commise, à la 2ᵉ personne. Familles neuves permises : `arabe.hamasa`, `arabe.aqli`,
`arabe.ghufran`, `arabe.riwaya`, `arabe.masrah`, `arabe.maqal`.

## Validation, depuis `/home/user/engine`
`npm run -s content:check` ; `npm run -s content:qa:strict` ; `npm run -s content:figures:check` ;
`npm run -s content:tranche -- --changed --fresh --strict-lessons`. 0 erreur sur ton chapitre, avertissements traités.
Ni `content:gates`, ni `content:catalogue`, ni `content:build`. Une erreur dans un autre dossier n'est pas la tienne.
Puis vérifie par un petit script que chaque citation « … » du chapitre se retrouve dans la fiche (en ignorant les voyelles
et les espaces) et liste les exceptions.

## Rapport (15 lignes au plus)
Fichiers, notions, nombre de questions, résultat des commandes, résultat du contrôle des citations, doutes.

## Défauts trouvés par les premiers audits
- Page d'un vers : un poème court souvent sur deux pages. Vérifie la page de CHAQUE vers cité dans
  `/tmp/claude-0/s/038429364870/scratchpad/txt/<code>-NNN.txt`, jamais par déduction.
- Question d'ordre : un seul ordre possible, et chaque étape doit porter le mot qui la rend dépendante de la précédente
  (« هذا الترتيب »، « الوظيفة الأخيرة »).
- Sujet des verbes et des pronoms : si le vers isolé ne dit pas qui agit, l'énoncé le dit.
- Étiquette : elle nomme l'erreur du distracteur. Un distracteur qui prête au vers une idée absente prend
  `arabe.hamasa.ma3na-ghayr-madhkur`, pas une étiquette voisine.
- Terme de وزن ou de عروض : vérifié lettre par lettre, ou absent.
- Rappel déguisé : une question difficile (d3) ne reprend ni le tableau, ni l'exemple, ni le `::: verifie` du cours. Prends un vers ou un passage
  que le cours ne commente pas.
- Clé visible : la bonne option ne doit être ni la seule nuancée (« لكنّ »), ni la seule avec des guillemets, ni la plus longue.
- Citation de critique : reprends la phrase avec ses réserves (« في بعض الأحيان »، « إلاّ ما ندر ») ; ne coupe jamais une restriction.
- Vers isolé : ce que la clé affirme doit être prouvé par le vers cité seul, sinon l'énoncé donne la situation.
- Libellé `fr` d'une étiquette : en français.
- `cours.md` : ligne vide avant chaque `:::` qui suit une liste, puis Prettier (commande : depuis la racine du corpus,
  `../engine/node_modules/.bin/prettier --config ../engine/.prettierrc --write "content/arabic-bac-lettres/<slug>/**/*.{md,json}"`) ;
  aucun `:::` indenté après coup.
- Qui parle : dans un texte à plusieurs voix (débat, récit, réfutation), l'énoncé ET l'explication nomment le même locuteur que le texte ;
  « الكاتب » ne remplace jamais un personnage, un adversaire ou une école cités.
- L'auteur du passage est nommé dans l'énoncé, et la citation va jusqu'à la phrase qui prouve la clé.
- Tout terme technique qui fait la clé (type de question, procédé, notion d'un critique) est enseigné dans `cours.md`.
- Un distracteur nomme un procédé ou une idée que le passage pourrait suggérer ; jamais un procédé dont il ne contient aucune trace.
- Question d'ordre : les étapes ne s'affichent jamais déjà dans l'ordre de la réponse (clé a, b, c, d interdite).
