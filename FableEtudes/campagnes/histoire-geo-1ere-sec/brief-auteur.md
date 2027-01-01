# Consignes — auteur d'un chapitre, التاريخ والجغرافيا, 1ère année secondaire (`histoire-geo-1ere-sec`)

Tu écris UN chapitre complet dans `/home/claude/yahia-quest-content/content/histoire-geo-1ere-sec/<slug>/`. D'autres écrivent
les voisins : aucun autre dossier. Pas de git, pas de SQL, pas de sous-agent, aucun outil `mcp__hearthbot__*`. Élèves de 15-16 ans, tronc commun :
phrases courtes, chaque mot difficile expliqué à sa première apparition. Aucun examen national à ce niveau : pas de mission d'examen.

## Source unique
La section de ta leçon : `FableEtudes/campagnes/histoire-geo-1ere-sec/parts/LNN.md` (copie exacte de la fiche
`content/programmes-officiels/programme/1ere-sec/histoire-geo.md`), avec sa « Synthèse » et ses « Anomalies ». Pages du manuel en image :
`/home/claude/pages/hist/h-NNN.png` (page N du livre), à ouvrir pour une citation exacte, une figure ou une carte.
- **Aucune date, aucun chiffre, aucun nom, aucune citation hors de la fiche ou de la page.** « … » = verbatim, avec son auteur. Un passage
  résumé dans la fiche se paraphrase sans guillemets, ou se vérifie à l'image.
- Un élément `[sic]`, `[?]` ou listé dans « Anomalies » ne devient ni une question ni une affirmation du cours.
- **Sujets sensibles** (religions, conquêtes, colonisation, partis, personnalités) : les mots et l'analyse du manuel, aucun jugement
  ajouté ; une opinion citée est attribuée à son auteur. Une contrainte (esclavage, travail forcé) n'est jamais un « avantage ».

## À lire avant d'écrire (`.claude/skills/`)
`content-engine/SKILL.md` ; ses `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md`, `course-figures.md`,
`lecons-des-audits.md` (rends son tableau-plan du § 1 pour toi-même avant d'écrire), `expert-exercises.md`, `rewards-and-modes.md` ;
`prof-histoire-geo-lycee/SKILL.md`. Modèle de forme (JSON, ton, patron) : `content/histoire-geo-bac/06-tunis-ishrinat/`. Si des chapitres
existent déjà dans `content/histoire-geo-1ere-sec/`, lis-en un ou deux : change la TÂCHE, pas seulement le sujet.

## À écrire
- `chapter.json` : `title`, `description`, `displayOrder` (numéro de la leçon), `domain` « التاريخ », `manuel` {"code": "207103P00", "pages"},
  `coursePattern: "notion"`, `coursePitfalls` (ids de `content/misconceptions.json` réellement exécutés), `sources` (programme officiel, manuel avec pages, fiche).
- `cours.md`, patron de notion : ancrer → nommer (`::: definition`) → voir → exemple résolu (`::: exemple`) → erreur typique
  (`::: piege`) → règle ou lien (`::: propriete` / `::: methode`) → `::: verifie` ; `::: retenir` à la fin. **4 à 7 notions**, 60 lignes au plus
  chacune. Le plan du manuel (ses نشاط) ouvre le cours. Au moins une figure SVG utile : frise des dates de la leçon, ou schéma
  (organisation du pouvoir, circuit commercial, plan d'un monument…). Pas de carte dessinée de mémoire. Chaque figure est commentée.
- `resume.md` : une puce par notion, même ordre.
- `quiz.json` : 6 questions. `exercices/01-pratique.json` (d1, practice 50/10), `02-boss.json` (d3, boss 120/30), `03-revision.json`
  (d2, practice 75/15), `04-defi.json` (d4, challenge 300/60) : 6 questions chacun.

## Ce qui se teste
Lire un document (texte, tableau, image décrite dans l'énoncé), relier cause et conséquence, ordonner, situer dans le temps et l'espace, comparer
deux institutions, deux périodes ou deux acteurs, distinguer deux notions voisines, choisir la donnée qui prouve une idée. Date ou nom à
restituer seul : 1 question sur 6 au plus, jamais en d3 ou d4. **L'énoncé contient tout ce dont la question a besoin** et ne cite jamais un
numéro de document du manuel (« الوثيقة 4 ») : il redonne le texte ou décrit l'image.

## Défauts que l'audit rejettera
1. Question qui rejoue le cours (exemple, piège, `::: verifie`, tableau, liste, frise). Un même contenu interrogé plus de deux fois.
2. Clé la plus longue dans plus de 15 % des questions, la plus courte, la seule nuancée ou chiffrée, ou reprenant un mot de l'énoncé.
3. Deux réponses défendables ; « principale » sans hiérarchie dans le manuel ; distracteur absurde, synonyme d'un autre, hors période, ou
   fondé sur un fait vrai que le cours n'enseigne pas.
4. « لأنّ », « أدّى إلى » pour un lien que le manuel n'établit pas ; cause postérieure à son effet.
5. Document inventé présenté comme « وثيقة » : seulement « يقول تلميذ… ». Une règle, distinction ou typologie absente du manuel.
6. Terme testé non défini dans le cours ; rappel classé d3 ou d4 ; d4 sans croisement de deux données ou de deux notions.
7. Liste du manuel (réformes, revendications, institutions) tronquée ou réordonnée sans le dire ; définition du manuel remplacée par la nôtre.
   Une définition de ta main porte « (شرح منّا) » et reste au sens courant.
8. Explication qui cite le rang ou la lettre d'une option ; qui ne dit pas pourquoi le distracteur tentant est faux. En d4 : « الخطأ الشائع… ».
9. Question d'ordre à plusieurs ordres possibles, ou éléments déjà affichés dans l'ordre.
10. Vocabulaire du patron ou choix de l'auteur visibles par l'élève (« حالة حدّية », « لا نسأل »). Cours, figure, tableau, résumé en désaccord.

## Étiquettes
D'abord dans `content/misconceptions.json` (`hist.*`, douze étiquettes : lis leurs libellés). Une étiquette de plus seulement si aucune ne nomme
l'erreur : `python3 FableEtudes/campagnes/histoire-geo-1ere-sec/addtag.py hist.<famille>.<erreur> "<fr>" "<en>" "<ar>"`, réutilisable d'un chapitre à l'autre.

## Rendu
Pas de liste dans une citation, pas de ligne `>` seule, pas de gras à cheval sur deux lignes, une ligne vide entre un tableau ou une
liste et un `:::`. Chiffres 0-9. Jamais « ← » entre deux nombres. Siècles et « ق.م » comme le manuel : en ق.م, un nombre plus grand est plus
ancien, rappelle-le quand c'est utile. Puis : `/home/claude/engine/node_modules/.bin/prettier --config /home/claude/engine/.prettierrc --write "content/histoire-geo-1ere-sec/<slug>/**/*.json"`.

## Validation, depuis `/home/claude/engine` (lancer ensemble, `&` puis `wait`, sorties dans un dossier /tmp à toi)
`npm run -s content:check` ; `npm run -s content:qa:strict` ; `npm run -s content:figures:check` ;
`npm run -s content:tranche -- --changed --fresh --strict-lessons`. 0 erreur sur ton chapitre (ignore celles des voisins en cours d'écriture).
Ni `content:gates`, ni `content:catalogue`, ni `content:build`. Puis, depuis la racine du corpus :
`python3 FableEtudes/campagnes/histoire-geo-1ere-sec/controle.py <slug>` : chaque nombre et chaque citation signalés sont justifiés ou corrigés.

## Rapport (10 lignes au plus)
Notions, questions, taux de clé la plus longue, commandes, nombres ou citations absents de la fiche, doutes.
