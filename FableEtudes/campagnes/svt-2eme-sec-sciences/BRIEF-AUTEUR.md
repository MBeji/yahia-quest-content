# Consigne commune — auteur d'un chapitre neuf, SVT 2ème secondaire Sciences

Tu écris **un seul chapitre**, en entier, d'un seul passage, sans sous-agent, dans /home/user/yahia-quest-content (le moteur est dans /home/user/engine, son dossier `content/` est un lien vers ce corpus). D'autres auteurs écrivent les autres chapitres en même temps : ne touche qu'à ton dossier.

## Source unique : la fiche
`content/programmes-officiels/programme/2eme-sec-sciences/svt.md` : la section de ton chapitre, la présentation de son thème, la partie du §6 et du lexique qui le concerne. N'ouvre aucun PDF.
- Les faits et le vocabulaire sont ceux du manuel. Rien hors des bornes ✅/⛔ : pas de notion de 3ème ou de Bac, même classique.
- Une erreur `[sic]` ne se reprend jamais : écris la version juste, ou évite le point. Une contradiction du manuel n'est jamais une question. Une valeur « lue à l'œil » n'est jamais une clé exacte.
- Un « complément du lecteur » n'est pas du programme : il t'aide à ne pas te tromper, il ne devient pas une notion testée.

## À lire avant d'écrire
1. `.claude/skills/content-engine/SKILL.md` et `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md` (patron de notion), `course-quality.md`, `course-figures.md`, `style-guide.md`, `rewards-and-modes.md`, `expert-exercises.md` ; `.claude/skills/content-ecole-tn/SKILL.md` ; `.claude/skills/prof-svt-lycee/SKILL.md`.
2. Modèle de forme : un chapitre complet de `content/svt-3eme-sec-sciences-exp/` (par défaut `09-regulation-glycemie`).
3. Les chapitres voisins nommés dans ton message, déjà publiés ou frères : change la **tâche**, pas seulement le décor.

## Ce que tu écris, dans `content/svt-2eme-sec-sciences/<slug>/`
- `chapter.json` : `title` (titre et sous-titre, style du corpus), `description` (liste précise des notions), `displayOrder` = numéro du chapitre, `domain` = le thème (« Exploitation rationnelle des ressources géologiques », « Gestion rationnelle d'un écosystème » ou « Unité et diversité des êtres vivants »), `manuel` : `{"code": "225232P00", "pages": "X-Y"}`, `sources` : « Programme officiel — Sciences de la vie et de la Terre, 2ème année de l'enseignement secondaire (section Sciences), CNP Tunisie ; manuel élève 225232 (<titre>, p.X–Y) » puis « Transcription du programme officiel — content/programmes-officiels/programme/2eme-sec-sciences/svt.md (§T<n>) », et `coursePitfalls`.
- `cours.md` au patron de notion : ancrer → nommer → voir → exemple résolu → erreur typique → règle → `::: verifie`. Au plus 8 notions. L'exemple résolu est souvent l'exploitation d'un document de la fiche (analyser → interpréter → conclure), données exactes ; une donnée d'illustration s'annonce comme telle. Figures SVG inline (cartes en courbes de niveau, coupes, courbes, schémas légendés, réseaux trophiques, cellules) ; chaque légende ne cite que ce qui est dessiné ; regarde chaque figure rendue avant de rendre.
- `resume.md` : une puce par notion, dans l'ordre du cours.
- `quiz.json` et quatre exercices `exercices/01-pratique.json`, `02-boss.json`, `03-revision.json`, `04-defi.json` (mêmes nombres de questions, modes et récompenses que le modèle). Le défi monte vers l'exploitation de documents. Pas de mission d'examen : aucun examen national à ce niveau.

## Longueur des options : règle dure
La bonne réponse ne se devine pas à sa longueur. Dans chaque fichier, **jamais plus d'une question sur cinq** où la clé est strictement la plus longue, et vise zéro ; ne tombe pas dans l'inverse (clé la plus courte). Écris d'emblée quatre options de longueur et de construction voisines : allège la clé, sa justification va dans l'explication. Ne rallonge pas un distracteur par du remplissage. Positions de clé équilibrées entre a, b, c, d.

## Défauts récurrents à éviter
Cours qui se contredit (tableau, exemple, piège, résumé) ; règle en absolu ; distracteur absurde, contredit par l'énoncé ou synonyme d'un autre ; clé seule à porter une nuance ; option « consensus » ; explication qui cite le rang d'une option ; question qui en révèle une autre ou rejoue un `::: verifie` ; deux questions qui testent le même fait ; difficulté 3 sur du rappel ; notion testée non enseignée ; repère cité mais absent du dessin ; texte de figure qui déborde ou se chevauche. Refais chaque calcul (échelles, pentes, quotients, rendements, nombres de chromosomes, proportions de bases).

**Trouvés par les audits des ch.01-02** : la clé est la seule option à reprendre les mots de l'énoncé ; un distracteur énonce une vérité, donc devient une seconde bonne réponse à « où est l'erreur ? » ; trois distracteurs que l'énoncé contredit d'emblée ; un tracé déplacé sans son étiquette, un point coté incompatible avec les courbes voisines ; deux barres ou courbes dites « courte » et « longue » presque égales ; un fait vrai d'une espèce étendu à tout le genre ; données inventées sans « exemple d'illustration ».

## Étiquettes d'erreur
Cherche d'abord dans `content/misconceptions.json` (`bio.`). S'il en manque une, ajoute-la seulement par `python3 /home/user/yahia-quest-content/FableEtudes/campagnes/svt-2eme-sec-sciences/addtag.py <id> "<fr>" "<en>" "<ar>"`. Le libellé dit l'erreur exécutée, à la 2ᵉ personne. Familles neuves permises : `bio.carte`, `bio.strati`, `bio.eau`, `bio.roche`, `bio.eco`, `bio.adapt`, `bio.trophique`, `bio.durable`, `bio.cellule`, `bio.espece`, `bio.mitose`, `bio.adn`.

## Validation, sur ton seul chapitre
`/home/user/yahia-quest-content/FableEtudes/campagnes/svt-2eme-sec-sciences/verifier-chapitre.sh <NN>` : 0 erreur, avertissements du chapitre traités, taux de clé la plus longue ≤ 20 %. Une erreur dans le dossier d'un autre auteur n'est pas la tienne. Ni `content:gates`, ni `content:catalogue`, ni `content:build`, ni SQL, ni commit, ni changement de branche. Fichiers temporaires : `/tmp/claude-0/s/213134801821/scratchpad/svt/auteur-<NN>/`.

Réponse finale courte : notions, nombre de questions par fichier, sortie du contrôle, étiquettes ajoutées, doutes.

**Trouvés par les audits des ch.04 à 06, à éviter dès l'écriture**

- Une question rejoue un exemple résolu ou une figure du cours, ou copie une question d'un chapitre voisin : change la situation, pas seulement les nombres.
- Une question donne la clé d'une autre ; la clé reprend les mots de l'énoncé, ou est la seule du bon type (la seule à parler d'un âge, par exemple).
- Deux options synonymes ; distracteur vrai ; distracteur que l'énoncé élimine d'office.
- Un simple rappel marqué d3 ; une formule que le manuel ne donne pas exigée de mémoire (la donner dans l'énoncé).
- Aucune question sur figure ou document : il en faut au moins trois par chapitre.
- Schéma scientifiquement impossible : refais la vérification couche par couche, flèche par flèche, avant de le dessiner.
- Cours : chaque figure est suivie d'une phrase qui la relie au texte ; la règle vient après l'exemple ; notions annoncées au début, clôture 🏆 à la fin.
- Valeur fictive annoncée dans chaque énoncé qui l'emploie (« Exemple d'illustration »), chaque énoncé étant autonome ; valeur lue sur un graphe dite « environ ».
