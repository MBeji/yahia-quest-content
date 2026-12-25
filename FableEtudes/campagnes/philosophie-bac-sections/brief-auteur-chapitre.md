# Brief — auteur d'un chapitre neuf (Bac philosophie, cinq sections)

Skills à charger : `prof-philo-lycee`, `content-engine` (dont `references/course-explanation.md`,
`quality-bar.md`, `course-figures.md`), `content-ecole-tn`. Arabe, 17-19 ans, sections **non littéraires**
(coefficient 1, épreuve de 3 h) : clair, concret, jamais érudit pour l'être.

**Seule source** : la section du مبحث dans
`content/programmes-officiels/programme/bac-math/philosophie.md` (on ne rouvre pas le PDF). Lis-la en
entier, par tranches de 400 à 500 lignes, avant d'écrire. Modèle de forme et de profondeur : les chapitres
publiés `content/philosophie-bac/04-…` et `05-…` (cours, resume, quiz, exercices, chapter.json) ; lis-les
aussi pour ne pas refaire leurs tâches. `content/philosophie-bac-lettres/` porte des chapitres au titre voisin :
**lecture seule**, n'en reprends ni question ni passage.

**Tu écris** dans ton dossier : `chapter.json`, `cours.md`, `resume.md`, `quiz.json` (5 à 6 questions),
`exercices/01-pratique.json`, `02-boss.json`, `03-revision.json`, `04-defi.json` (6 à 8 questions chacun ;
récompenses selon `rewards-and-modes.md`), puis les missions d'examen décrites dans
`brief-auteur-missions.md` (même dossier que ce brief), à partir du numéro 05.

**Cours** : au patron de notion (ancrer → nommer → voir → exemple résolu → erreur typique → règle →
`::: verifie`). 8 notions au plus : regroupe les سندات par problème, ne les récite pas un par un. Une carte
« من قال ماذا » en fin de cours couvre tous les سندات. Garde les définitions de دعائم, les كيفيّات (exemples résolus
de l'épreuve : تحديد مفهوم، كشف ضمنيّة، تبعة، حجّة، رهان) et ce que retiennent les مختصرات. Au moins une figure SVG
utile et vraie (carte conceptuelle, tableau de positions). Ne tranche pas ce que le manuel laisse ouvert.

**Fidélité** : aucune citation, date, œuvre ou thèse qui ne soit dans la fiche. Une citation entre « » est
verbatim de la fiche. Le texte d'un سند n'y est pas recopié : reformule. Garde-toi du contresens par négation et de la
thèse combattue prêtée à l'auteur. Ne reprends pas les coquilles, ni les dates que les Notes de la fiche signalent
douteuses, ni les passages marqués « à ne pas transformer en question ».

**Défauts récurrents à éviter** : cours qui se contredit d'une section à l'autre ; règle absolue ; distracteur absurde ;
clé la plus longue ou la plus nuancée ; explication qui cite un rang d'option ; question qui en révèle une autre ou
rejoue le `::: verifie` ; difficulté 3 sur du rappel (« qui a dit ? ») ; notion testée non enseignée.
**Rendu** : pas de liste dans une citation, pas de ligne `>` seule, pas de gras à cheval sur deux lignes, une ligne vide
entre un tableau et un `:::`.

**Valider** depuis `/home/user/engine` : `npm run -s content:check`, `content:qa:strict` (filtre ton chapitre),
`content:figures:check`, `content:tranche -- --changed --fresh --strict-lessons`. Écris fichier par fichier, dans l'ordre
cours → resume → quiz → exercices → missions. Ni git, ni autre chapitre, ni sous-agent. Rends en moins de 20 lignes.
