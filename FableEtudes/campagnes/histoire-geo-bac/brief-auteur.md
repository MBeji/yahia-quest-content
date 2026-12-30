# Consignes — auteur d'un chapitre, التاريخ والجغرافيا, Bac Lettres et Économie-gestion (`histoire-geo-bac`)

Tu écris UN chapitre complet dans `/home/user/yahia-quest-content/content/histoire-geo-bac/<slug>/`. D'autres écrivent les
voisins : aucun autre dossier. Pas de git, pas de SQL, pas de sous-agent, aucun PDF. Élèves de 18-19 ans, deux sections
(Lettres et Économie-gestion) : n'adresse jamais le texte à une seule des deux.

## Source unique
La section de ta leçon, fichier `FableEtudes/campagnes/histoire-geo-bac/parts/<CODE>.md` (copie exacte de la fiche
`content/programmes-officiels/programme/bac-lettres/histoire-geo.md`, à citer dans `sources`), avec sa « Synthèse » et ses « Anomalies ». Glossaire et
notices : `parts/HL.md` (histoire), `parts/GL.md` (géographie). Slug, titre et pages : `chapitres.tsv`.
- **Aucune date, aucun chiffre, aucun nom, aucune citation qui ne soit dans la fiche.** Une citation entre « » est verbatim, avec
  son auteur. Un passage donné en résumé se paraphrase sans guillemets.
- Un élément marqué `[sic]`, `[?]`, « estimée » ou listé dans « anomalies » ne devient ni une question, ni une affirmation du cours.
- **Statistique : l'année est dans l'énoncé** (« سنة 2009 حسب كتاب الجغرافيا »), et le cours la dit aussi. Jamais « اليوم » ou « حاليا »
  pour un chiffre du manuel.
- **Sujets sensibles** (colonisation, conflits, Palestine, partis, personnalités) : les mots et l'analyse du manuel, aucun jugement ni
  adjectif ajouté. Une opinion citée est attribuée à son auteur.

## À lire avant d'écrire (`/home/user/yahia-quest-content/.claude/skills/`)
`content-engine/SKILL.md` ; `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md`, `course-figures.md`,
`course-quality.md`, `style-guide.md`, `rewards-and-modes.md`, `expert-exercises.md` ; `prof-histoire-geo-lycee/SKILL.md` (sa carte de programme
n'est pas une source). Modèle de forme (JSON, ton) : `content/arabe-bac/02-manhaj-bahth-ilmi/`, sans les missions `*examen*`. Lis
les chapitres déjà écrits de `content/histoire-geo-bac/` : change la TÂCHE, pas seulement le sujet.

## À écrire
- `chapter.json` : `title`, `description`, `displayOrder`, `domain` (التاريخ / الجغرافيا), `manuel` {code, pages}, `coursePattern: "notion"`,
  `coursePitfalls`, `sources` (programme officiel + manuel avec pages + fiche).
- `cours.md` au patron de notion : ancrer → nommer (`::: definition`) → voir → exemple résolu (`::: exemple`, chaque pas avec son
  « لأنّ ») → erreur typique (`::: piege`) → règle ou lien de cause à effet (`::: propriete` / `::: methode`) → `::: verifie` ; `::: retenir`.
  **5 à 8 notions.** Histoire : une frise SVG des dates clés (dates de la fiche) ; géographie : au moins un graphique ou un schéma
  SVG dont chaque valeur est dans la fiche. Pas de carte dessinée de mémoire : un schéma sans prétention de tracé suffit.
  L'examen demande un مقال et une دراسة وثائق : montre comment chaque notion y sert.
- `resume.md` : une puce par notion, même ordre, avec dates ou chiffres clés.
- `quiz.json` : 6 questions. `exercices/01-pratique.json` (d1, practice 50/10), `02-boss.json` (d3, boss 120/30), `03-revision.json`
  (d2, practice 75/15), `04-defi.json` (d4, challenge 300/60) : 6 questions chacun. Aucune mission d'examen (aucun sujet au corpus).

## Ce qui se teste
Lire un document (texte, tableau, graphique décrit dans l'énoncé), relier cause / facteur / conséquence, ordonner, situer, comparer deux
espaces ou deux périodes, distinguer deux notions voisines, choisir la donnée qui prouve une idée, bâtir une إشكاليّة ou un plan. Date ou
chiffre à restituer seul : 1 question sur 6 au plus, jamais en d3 ou d4. L'énoncé contient toute donnée dont la question a besoin.

## Défauts que l'audit rejettera
- **Clé strictement la plus longue dans plus de 20 % des questions du chapitre** (mesure : `python3 …/histoire-geo-bac/controle.py <slug>`),
  ou clé la plus courte, seule nuancée, seule chiffrée, seule à reprendre un mot de l'énoncé.
- Deux réponses défendables : en histoire, une cause « principale » ne se demande que si le manuel la hiérarchise.
- Distracteur absurde, synonyme d'un autre ou vrai par ailleurs ; option « tout à la fois ».
- Explication qui cite le rang d'une option ; question qui en révèle une autre ou rejoue le tableau, l'exemple ou le `::: verifie` du cours.
- Question d'ordre à plusieurs ordres possibles, ou étapes déjà affichées dans l'ordre.
- Rappel classé d3 ou d4 ; notion ou terme testé non enseigné ; règle en absolu ; cours, figure, tableau et résumé qui se contredisent.
- Lien de cause à effet que la fiche ne donne pas. Pourcentage mal recalculé ; part confondue avec un volume ; `%` et points confondus.
L'explication dit pourquoi la clé est juste ET pourquoi le distracteur tentant ne l'est pas.

## Étiquettes
Cherche d'abord dans `content/misconceptions.json` (`hist.*`, `geo.*`). S'il en manque une, SEULEMENT par
`python3 /home/user/yahia-quest-content/FableEtudes/campagnes/histoire-geo-bac/addtag.py <id> "<fr>" "<en>" "<ar>"` (`hist.<famille>.<erreur>` ou
`geo.<famille>.<erreur>`). Le libellé nomme l'erreur commise, réutilisable d'un chapitre à l'autre (ex. cause et conséquence inversées,
part prise pour un volume). Chacun dans sa langue.

## Rendu
Pas de liste dans une citation, pas de ligne `>` seule, pas de gras à cheval sur deux lignes, une ligne vide entre un tableau ou une liste
et un `:::`. Chiffres 0-9. Puis, depuis la racine du corpus : `../engine/node_modules/.bin/prettier --config ../engine/.prettierrc --write
"content/histoire-geo-bac/<slug>/**/*.json"` (jamais sur `cours.md` s'il a un tableau collé à un `:::`).

## Validation, depuis `/home/user/engine` : lance les quatre ensemble (`&` puis `wait`)
`npm run -s content:check` ; `content:qa:strict` ; `content:figures:check` ; `content:tranche -- --changed --fresh --strict-lessons`. 0 erreur
sur ton chapitre. Ni `content:gates`, ni `content:catalogue`, ni `content:build`. Puis `controle.py <slug>` : clé la plus longue ≤ 20 %, et
chaque nombre et chaque citation signalés « absents de la fiche » sont justifiés ou corrigés.

## Rapport (12 lignes au plus)
Notions, nombre de questions, taux de clé la plus longue, commandes, nombres ou citations absents de la fiche, doutes.

## Leçons de l'audit du chapitre 01 (s'imposent à tous les chapitres)

1. Le **plan du manuel** (titres I / II / III) ouvre le cours ; chaque notion se rattache à une de ses parties.
2. Les **termes du manuel**, vérifiés dans le texte transcrit de la leçon, jamais ceux de la seule « Synthèse » du lecteur.
3. Aucune distinction, typologie ou opposition absente du manuel. Une aide de méthode de ta main se présente comme telle.
4. « لأنّ », « بسبب », « أدّى إلى » seulement si le manuel établit cette cause, et dans le seul sens qu'il donne. Pas de cause dite : on constate.
5. Tout fait testé est **enseigné dans le cours** ; relis chaque question avec le cours sous les yeux.
6. Le vocabulaire du patron (« حالة حدّية »…) ne paraît jamais dans le texte de l'élève.
7. Un même piège sert une fois par chapitre, deux au plus. Aucune question ne rejoue un exemple résolu du cours.
8. Un chiffre garde son périmètre exact (monde / Europe, année, unité). Une notion tient en 60 lignes.

## Leçons de l'audit du chapitre 02

9. Un « défi » (d3/d4) croise deux données, applique une notion à un cas neuf ou critique une thèse. Un rappel du cours n'est jamais un défi.
10. Un même contenu s'interroge deux fois au plus sur tout le chapitre (quiz compris) ; l'ancrage d'une notion ne donne pas une réponse.
11. Un schéma garde la hiérarchie et le sens de celui du manuel (sommet, base, flèches) et couvre toute la période du titre.
12. Dans une question, deux options ne disent jamais la même chose en d'autres mots.
13. Clé la plus longue : vise 10 à 15 %, pas le plafond de 20 %.

## Leçons de l'audit du chapitre 03

14. Un document fictif ne se présente jamais comme une « وثيقة » ni entre guillemets de source : « يقول تلميذ… » seulement. Sinon, un vrai document du manuel, attribué.
15. Les notions exigées par les consignes et le lexique de la leçon (مفاهيم, « عرّف ») sont toutes définies dans le cours.
16. Un distracteur ne s'élimine pas à sa seule forme (hors période, absurde, seul de son genre) : il faut savoir pour l'écarter.
17. Le classement du manuel se garde (qui est rangé sous quel titre), surtout pour les partis et les régimes. Page ambiguë : pas de question.
18. Pourcentage calculé : la valeur juste à une décimale (« 28,4 % »), pas « environ » mal arrondi ; « valeur » et « volume » distingués.

## Leçons de l'audit du chapitre 04

19. Question de méthode (plan, إشكالية) : vérifie que la clé couvre **exactement** le sujet donné, et qu'elle suit la partie du manuel qui y répond.
20. Les documents exigés par les consignes et le bilan de la leçon (programmes de partis, traités, lois) sont dans le cours.
21. Une série de chiffres se donne entière : une valeur omise qui changerait la lecture est une faute.
22. L'énoncé ne contient pas la clé ; une traduction de ta main porte « (ترجمتنا) ».
23. Frise : vérifie l'ordre mois par mois, pas seulement année par année.

## Leçons de l'audit du chapitre 05

24. Une cause ne peut pas être postérieure à son effet : contrôle les dates (mois compris) de chaque « لأنّ » et de chaque exemple résolu.
25. Relis la liste des consignes et « نقاط منهجية » de la leçon : chaque comparaison ou explication demandée (« قارن », « فسّر ») est traitée dans le cours.
26. Un exemple résolu pose une question vraie : son titre n'affirme rien de faux.
27. Varie la forme des questions d'un chapitre à l'autre : pas le même moule au même rang (quiz Q5 = remise en ordre, etc.).

## Leçons de l'audit du chapitre 06

28. Un programme, une liste de revendications ou d'articles se donne point par point, dans l'ordre et la numérotation du manuel : jamais regroupé ni abrégé, même si la notion doit être scindée en deux.
29. Une citation coupée ne doit pas changer de portée : donne la phrase entière avant d'en tirer une conclusion.
30. Une accusation ou un qualificatif (« رجل موسكو ») est attribué à celui qui le prononce dans le manuel (presse des colons, résident général, parti), pas à « السلطات » en général.
31. Une série chiffrée se donne avec toutes les années utiles : pas de tendance tirée de deux points si une année intermédiaire la dément.
32. Chaque figure est commentée dans le cours (ce qu'on y lit, ce qu'on en conclut).

## Leçons de l'audit du chapitre 07

33. Un distracteur ne s'appuie jamais sur un fait vrai que le cours n'enseigne pas : l'élève ne pourrait pas l'écarter.
34. Un graphique ne compare que des grandeurs de même nature (même durée, même base) ; sinon, un tableau avec la période.
35. Un rapprochement entre deux documents fait par toi est signalé comme tel, et dit aussi ce qui les sépare.

## Leçons de l'audit du chapitre 08

36. Un `::: verifie` fait expliquer (pourquoi, comment, quelle différence), pas seulement citer un mot, une date ou un nom.
37. Toute statistique porte sa période, dans le cours comme dans l'énoncé ; tout document visé par une consigne du manuel est traité (chiffres, carte ou texte).

## Leçons de l'audit du chapitre 09

38. Quand un fait est écarté parce que le manuel se contredit, le cours le dit en une phrase à l'élève (les deux versions, sans trancher) si une consigne du manuel le demande ; il n'en est jamais fait une question.
39. Si le cours range un événement ailleurs que le manuel, il le signale. Quand le manuel donne deux points de vue sur un même événement (Est et Ouest, colonisateur et colonisé), le cours donne les deux.

## Leçons de l'audit du chapitre 10

40. Un chiffre du manuel se recoupe avec les autres leçons de la fiche (même grandeur, autre page) avant d'être enseigné : s'il est contredit, il ne devient ni affirmation ni question.
41. Une date universellement établie (sciences, traités) que le manuel imprime autrement se donne juste, avec une phrase qui prévient l'élève ; la date d'un article cité n'est pas celle de l'événement.
42. Toute notion ou personnalité listée dans les rubriques de fin de leçon du manuel est définie dans le cours.

43. Séparateur décimal : la virgule (48,3), partout, même quand le manuel imprime un point (décision de Mohamed du 2026-12-30, qui remplace l'ancienne consigne du point).

## Leçons de l'audit du chapitre 12

44. Une question « qu'est-ce qui a précédé / suivi / causé » : vérifier que chaque distracteur est faux dans la chronologie du cours, pas seulement moins bon.
45. Un jour ou un mois que le manuel n'imprime pas n'est pas ajouté à une frise ou à un énoncé, même exact.
46. Permuter les mêmes éléments (trois pays, trois dates) dans les quatre options ne fait pas un raisonnement : un d3 demande de croiser, comparer ou réfuter.

## Leçons de l'audit du chapitre 13

47. Un distracteur faux reste lu par l'élève : aucun ne contient une thèse haineuse, négationniste ou infamante, même pour la réfuter.
48. Un calcul ne mélange pas deux ensembles différents (la surface d'un État et l'effectif d'un peuple) ; un pourcentage imprimé se recalcule sur les effectifs avant d'être repris.
49. Un même fait ou tournant n'est interrogé que deux fois au plus dans le chapitre.

## Leçons de l'audit du chapitre 14

50. Un différend entre deux acteurs se présente avec les arguments de chacun, à longueur comparable : l'équilibre se mesure, il ne se déclare pas.
51. Un fait que le manuel ne date pas n'est pas daté dans une question.
52. Un contenu juridique ou historique que le manuel ne porte pas ne passe pas sous « شرح منّا » : cette mention est réservée au sens courant d'un mot.
53. (audit 15) Une explication ne cite jamais le rang ni la lettre d'une option (« الأوّل », « الرابع ») : elle en reprend le contenu.
54. (audit 15) Un désaccord du manuel avec lui-même s'explique à l'élève avec les deux chiffres et leurs contextes, jamais par un simple « chiffres variables ».
55. (audit 15) Le défi ne rejoue ni un exemple résolu, ni un `::: piege`, ni une liste du cours : il apporte un document, un tri de preuves ou une comparaison que le cours n'a pas traités. Le commentaire d'un graphique cite toutes les valeurs, y compris les paliers.
56. (audit 16) Un document que vise une consigne du manuel (tableau, série) figure dans le cours avec ses valeurs ; un terme testé (« نسبة التداين », « الحصيلة الهجرية ») y est défini.
57. (audit 16) Au plus un quart des questions repose sur un calcul ; en d3, les quatre plans ou problématiques proposés touchent tous au sujet, et chacun a un défaut précis (partie manquante, période tronquée, rôles inversés).
58. (audit 17) Chapitre de méthode : un correcteur du bac accepte souvent plusieurs ordres, ouvertures ou problématiques. Chaque option fausse porte un défaut nommable (hors sujet, limite dépassée, partie absente) que l'explication cite ; sinon la question change.
59. (audit 17) Le sujet modèle va jusqu'au développement rédigé (tableau, sous-parties, transitions, conclusion), et un énoncé donne tout fait venu d'une autre leçon.
60. (audit 18) Une explication qui écarte une option en disant « seul le document 1 le mentionne » se vérifie sur les deux documents à l'image. Une citation dont l'auteur s'est rétracté se donne avec sa rétractation.
61. (audit 18) Une réponse modèle s'appuie explicitement sur les documents (« الوثيقة 2 تبيّن… ») et finit par une conclusion en texte suivi.
62. (géographie, audit 19) « الشمال », « الجنوب » et toute limite ou région servant de cadre se définissent dans le cours, avec les pays que la carte du manuel y range. Une région statistique (آسيا والمحيط الهادي) n'est pas un bloc Nord ou Sud : ne jamais additionner des régions pour obtenir « le Sud ».
63. (géographie, audit 19) Une carte du manuel se lit en entier dans le cours : légende, couleurs, sens et épaisseur des flèches, limites. Ce que la légende n'explique pas est présenté comme une lecture de notre part. Texte et carte en désaccord : dire les deux.
64. (géographie, audit 19) Avant d'enseigner une part ou un total, refaire la somme et le pourcentage. Si le compte est faux : une phrase à l'élève, avec les deux valeurs et celle que les documents appuient ; jamais de question, ni de `::: retenir`, ni de résumé.
65. (géographie, audit 19) « Les dix premiers » : dire selon quel critère. Deux classements (nombre, valeur) ne sont pas la même liste.
66. (géographie, audit 19) Un taux dit s'il est annuel ou total, et sur quelle période. Un chiffre que le manuel ne date pas porte « دون ذكر السنة », dans le cours et dans le résumé.
67. (géographie, audit 19) Une question ne conclut pas au-delà de la grandeur mesurée (transport aérien ≠ touristes, arrivées ≠ départs, dépense ≠ participation, part ≠ effectif).
68. (géographie, audit 19) Avant d'écrire une définition « شرح منّا », chercher le terme dans `parts/GL.md` : l'entrée officielle prime. Vérifier aussi que le texte de la leçon n'emploie pas le terme autrement.
69. (géographie, audit 19) Un lieu cité est situé (pays, mer, façade) sans inventer de rang ni de limite ; une clé ne repose pas sur une localisation que le cours ne donne pas.
70. (géographie, audit 19) Un même calcul (valeur par tête, part, rang) ne sert qu'une fois par chapitre ; le défi critique une méthode ou une thèse plutôt que de refaire l'opération.
71. (géographie, audit 19) Figure : flèches principales et secondaires dans la hiérarchie de la légende, flux internes compris ; aucune étiquette de valeur sur un axe ; ce qui n'est pas dessiné est dit dans le titre.
72. Les images de rendu s'écrivent dans le scratchpad, jamais à la racine du dépôt.
73. (géographie, audit 20) Un rythme se compare par un taux (annuel si les périodes n'ont pas la même durée), jamais par la hausse en valeur ; un exemple résolu ne commet pas l'erreur qu'une question du chapitre sanctionne.
74. (géographie, audit 20) Quand un total ne tombe pas juste, dire aussi si la conclusion tient malgré l'écart (refaire le calcul dans le cas le plus défavorable).
75. (géographie, audit 20) Schéma tiré d'une carte de flux : mesurer chaque flèche sur l'agrandissement et la ranger dans une classe de la légende ; deux flèches de classes différentes n'ont pas la même épaisseur.
76. (géographie, audit 20) Un même nom de région peut couvrir deux ensembles d'un document à l'autre (آسيا avec ou sans le Japon) : le dire à l'élève.
77. (géographie, audit 20) Un sigle d'organisation s'écrit une fois en toutes lettres en arabe ; chaque forme d'intégration porte l'exemple du manuel.
78. (géographie, audit 20) Dans un énoncé, un total mondial et la part d'un groupe ne se collent pas dans la même parenthèse : « 61% من السلع (المجموع العالمي 12490) ».
79. (audit 20) Exception à la règle « estimée » : un graphique du manuel sans valeurs imprimées peut être redessiné avec des valeurs lues à l'œil si le titre le dit, si seules les tendances sont commentées et si aucune question, aucun retenir ni résumé n'en dépend.
80. (audit 21) Un chiffre se donne avec l'ensemble de pays que son document nomme : « البلدان النامية وبلدان أوروبا الوسطى والشرقية » n'est pas « الجنوب ».
81. (audit 21) Quand le cours dit avoir omis une ligne d'un tableau, il cite les valeurs, la raison, et toutes les lignes omises.
82. (audit 21) L'épaisseur d'une flèche ou la taille d'un cercle se mesure contre la légende agrandie avant d'être classée ; le cours donne les valeurs de la légende.
83. (audit 21) Tout terme économique dont une question ou un document a besoin (البورصة, الفائدة, نسبة الصرف) s'explique en une ligne à un élève de Lettres, avec la définition du manuel si une autre leçon la donne.
84. (audit 21) Une ligne ajoutée au cours peut rendre vrai un distracteur : relire les questions après chaque ajout.
85. (contrôle du moteur) Jamais de « ← » entre deux nombres ou formules : il s'affiche à l'envers. Écrire « من … إلى … ».
86. (géographie) Les fichiers de travail vont dans un sous-dossier du scratchpad propre au chapitre, jamais à sa racine.
87. (audit 22) Deux valeurs à comparer ne s'écrivent jamais « 116/67 » : la barre garde l'ordre de gauche à droite sous un intitulé lu de droite à gauche. Écrire « 116 بالعالم المتقدّم و67 بالنامي ».
88. (audit 22) « الفارق أوسع » précise toujours en points ou en rapport ; vérifier que la clé reste vraie dans l'autre lecture, ou changer la formule.
89. (audit 22) Avant de dire « nord », « sud » ou « autour de » d'après une carte, repérer sa projection et le contour des pays : sur une carte centrée sur le pôle, le sud n'est pas en bas.
90. (audit 22) Cercles proportionnels : donner les valeurs de la légende et vérifier que leurs surfaces suivent ces valeurs avant d'en tirer un rapport.
91. (audit 22) Un chiffre du texte que ne porte aucun document de la leçon se donne à l'élève attribué au texte, avec cette précision ; il ne disparaît pas en silence.
92. (audit 23) Un renvoi à une autre leçon nomme la leçon et la page (« درس الأدفاق المالية، ص 35 »), jamais « الفصل السابق » : l'ordre des chapitres trompe.
93. (audit 23) Le texte de l'élève ne parle pas des choix de l'auteur (« لا نسأل », « لا نبني سؤالا ») : il dit quelle donnée ne pas employer, pourquoi, et quoi écrire à la place.
94. (audit 23) Le nom abrégé d'un modèle garde son sens : « المعوّض للتوريد », jamais « نموذج التوريد ».
95. (audit 23) Quand un document nomme un groupe de pays autrement que le glossaire (النمور pour les dragons), la question emploie le nom du cours et le cours signale l'écart.
96. (audit 23) Un indicateur composite (IDH) se donne avec ses composantes, même si le manuel les tait ; deux éditions au calcul différent ne se comparent pas.
97. (audit 23) Un « لأنّ » dans un `::: verifie` se contrôle comme une question : « كما أنّ » dans le document n'est pas une cause.
98. (audit 25) Chapitre de méthode : si une autre leçon ou l'autre matière enseigne le même exercice autrement (ordre des étapes, brouillon ou copie), un tableau court dit ce qui change et cite les deux manuels.
99. (audit 25) Un modèle rédigé se contrôle avec les consignes du cours lui-même : l'accroche élargit le sujet, la conclusion répond à chaque question de l'introduction, le plan suit chaque étape de la démarche citée.
100. (audit 25) Un tableau à remplir du manuel garde toutes ses cases ; si une case contredit le texte, le cours le dit et donne la conduite à tenir.
101. (audit 25) Une question sur le défaut d'une introduction ne contient qu'un défaut : les autres parties sont irréprochables.
102. (audit 24) Une règle de lecture ajoutée au manuel (« critères cumulatifs », « à partir de », « au moins un ») se confronte aux données des autres leçons avant d'être enseignée : un seul contre-exemple imprimé l'interdit, même sous « نقرأ ».
103. (audit 24) Une moyenne de groupe et des valeurs de pays dans un même tableau : vérifier qu'elles ont la même base (dollar courant ou parité de pouvoir d'achat) avant toute comparaison ; sinon le dire à l'élève.
104. (audit 24) Un graphique contredit sur une de ses valeurs par une autre leçon se compare en entier : toutes les grandeurs communes aux deux documents, pas seulement celle déjà signalée.
105. (audit 24) Une question d'ordre ne contient aucune étape que le manuel date mal, même si le cours corrige la date.
106. (audit 24) Un défi « quelle preuve pour cette thèse » : au moins un distracteur porte sur le bon ensemble de pays et échoue pour une autre raison (moyenne qui cache les écarts, mauvaise grandeur).
107. (audit 26) Avant d'enseigner ou d'interroger un rang mondial ou une part, chercher la même grandeur dans la leçon suivante du même pays : un « premier » peut y devenir « deuxième ».
108. (audit 26) Quand un groupe composé (47 %) dépasse le « premier » (43 %), le retenir et le résumé disent que le premier est un ensemble unique et l'autre une addition.
109. (audit 26) Signaler une erreur du manuel, c'est dire ce qui est imprimé, ce qui est juste et quoi écrire ; « ne l'utilise pas » ne suffit pas.
110. (audit 26) Un schéma tiré d'une carte porte les repères qui permettent de se situer (mers, pays voisins, grands lacs).
111. (audit 26) Un nombre de villes ou de symboles sur une carte ne mesure ni un volume ni une production.
112. (audit 26) Un rapport calculé par nous (chiffre d'affaires par actif) se compare aussi aux autres pays du document avant de conclure, et dit ce qu'il ne mesure pas.
113. (audit 27) « Premier » dans une leçon de pays : chercher si le manuel donne le même titre à un ensemble (Union européenne) ; écrire alors « أوّل بلد منفرد » et la valeur de l'ensemble.
114. (audit 27) « Quel groupement comprend tels pays » : vérifier qu'aucun groupement plus large de la liste ne les comprend aussi ; sinon demander celui qui se limite à eux.
115. (audit 27) Un titre de figure reprend le périmètre du document (biens, services ou « échanges » sans précision) sans rien y ajouter.
116. (audit 27) Un mot qui met en doute l'intention (« بدعوى », « بحجّة ») est un jugement : seulement dans une citation attribuée.
117. (audit 27) Une question ne demande pas de « prouver » une thèse politique : elle fait attribuer, comparer ou critiquer des documents.
118. (audit 28) Une explication qui affirme « le document n'en dit rien » se vérifie sur le document entier, encadré compris.
119. (audit 28) Un fait de contrainte (esclavage, travail forcé) n'est jamais proposé comme « avantage » ou « contribution », même en distracteur ; l'énoncé nomme la contrainte.
120. (audit 28) Un rôle attribué à un groupe de population est daté et présenté comme historique ; une origine ne vaut jamais compétence.
121. (audit 28) Deux pourcentages discordants sur les migrations : vérifier d'abord si l'un porte sur les arrivées et l'autre sur le solde.
122. (audit 28) Un nombre négatif dans un texte ou une figure en arabe s'écrit en mots (« ناقص 2.7 », « تراجع بـ2.7% ») : le signe s'affiche du mauvais côté.
123. (audit 28) Une précision ajoutée à une définition du glossaire porte sa propre page, hors de la mention « مصطلحات الكتاب ».
124. (audit 29) Une question qui compare deux parties d'un schéma dont le total est contredit se teste dans le cas le plus défavorable : si l'écart peut inverser l'ordre, pas de question.
125. (audit 29) La part d'un secteur dans le PIB se compare avec toutes les leçons du même pays avant d'écrire un distracteur du type « elle a doublé depuis ».
126. (audit 29) Une discordance signalée à l'élève ne devient jamais la réponse d'une question, même pour critiquer un élève fictif.
127. (audit 29) Une part garantie par la loi et une part constatée une année donnée ne se présentent pas comme deux mesures de la même chose.
128. (audit 29) La phrase de conclusion du cours (« dans la dissertation : A, puis B, puis C ») ne sert pas de clé à une question de plan : changer le sujet.
129. (audit 29) Une page citée d'une autre leçon se vérifie à l'image : c'est la page du document, non celle du texte ou de la fiche voisine.
130. (audit 30) Un contour de pays partagé par plusieurs figures se contrôle d'abord, sur trois repères et une ville intérieure : une erreur de côte fait d'une ville intérieure un port sur toutes les cartes.
131. (audit 30) Une question posée sur une carte se vérifie aussi sur le croquis du cours : il ne doit pas montrer autre chose que la clé.
132. (audit 30) L'étiquette d'une ville touche son propre symbole ; un symbole voisin sans nom est nommé dans le texte.
133. (audit 30) L'année d'une source qui cite un discours n'est pas l'année du discours.
134. (audit 31) Deux fourchettes ne se contredisent que si elles n'ont aucune valeur commune : chercher le recoupement avant d'annoncer une discordance à l'élève.
135. (audit 31) Quand deux chiffres se contredisent, en chercher un troisième (part, total d'une autre leçon) qui départage, avant de dire lequel écarter.
136. (audit 31) « دون ذكر السنة » se vérifie sur tous les documents de la leçon : un graphique peut dater le chiffre que le texte laisse sans année.
137. (audit 31) Une question d'ordre exige des étapes successives dans le manuel ; deux rôles donnés ensemble à un même élément ne sont pas deux étapes.
138. (audit 31) Croquis tiré d'une carte : calculer l'échelle sur trois points, puis contrôler chaque autre point et chaque extrémité de ligne avec elle.
139. (audit 32) Un reste à 100 n'est nommé (« الفلاحة ») que s'il est cohérent sur toutes les années du document et avec la valeur imprimée ailleurs.
140. (audit 32) « المراتب الأولى » au pluriel veut dire les rangs de tête : un rang 2 ne le contredit pas.
141. (audit 32) Un taux de groupe (viandes) se recalcule avec les effectifs de ses composantes avant d'être dit faux à cause d'une seule d'entre elles.
142. (audit 32) Une phrase courte « produit, x % des exportations du monde » nomme toujours le vendeur : « للاتحاد 44% من صادرات الأدوية ».
143. (audit 32) Une carte du manuel est vectorielle dans le PDF (`pdftocairo -svg`) : côtes, symboles et flèches s'y mesurent exactement.
144. (audit 33) Quand plusieurs parts d'un même tableau ne concordent pas, calculer le total que chacune implique : les parts qui donnent le même total se confirment, et celle qui est seule est la suspecte, même si c'est celle du sujet de la leçon.
145. (audit 33) Avant de soupçonner un chapitre publié à cause d'un chiffre d'une autre leçon, chercher le total mondial dans la leçon générale (أدفاق) : il départage les deux.
146. (audit 33) Une expression que le manuel cite sans auteur ne reçoit pas d'auteur dans l'énoncé.
147. (audit 33) Une question sur l'avis d'un auteur donne l'extrait dans l'énoncé, ou le cours donne la partie de l'avis qu'elle interroge, pas seulement une autre partie du même texte.
148. (audit 34) Quand un nombre et une phrase du même paragraphe se contredisent, tester la phrase sur chaque année du document voisin : elle peut être restée juste pour une date antérieure, et la conduite est alors de dater, non de rejeter.
149. (audit 34) Un pays éloigné que le manuel dessine dans un cadre garde ce cadre dans le croquis ; sans lui, sa position devient fausse.
150. (audit 34) Sur une carte refaite, contrôler par calcul que chaque étiquette de pays, et chaque bout de trait, tombe dans son propre tracé ou touche son bord ; une étiquette de mer tombe dans l'eau.
151. (audit 34) Une couleur corrigée par nous sur une carte (île, territoire absent de la légende) se dit à l'élève avec la couleur imprimée.
152. (audit 34) Question d'ordre : une « transformation des années 90 » n'est pas une étape datable ; ne pas la placer à côté d'un événement de la même décennie.
153. (audit 34) « Quels objectifs de telle politique » : les distracteurs viennent de la même politique ou du même thème, sinon le mot de l'énoncé désigne la clé.
154. (audit 34) Une date juste ajoutée contre le manuel porte la mention « تصحيح منّا » et dit que le livre ne l'imprime pas.
155. (audit 35) Une série dont le périmètre n'est pas dit se compare, année par année, au tableau des élargissements ou des membres : une valeur commune ou bien encadrée révèle le nombre de pays, et un saut peut n'être qu'une entrée de membres.
156. (audit 35) Un pourcentage qui ne tombe pas juste sur le total de son année se teste sur les totaux des années voisines et des autres périmètres avant d'être dit faux.
157. (audit 35) Sur une carte refaite, contrôler que chaque pays du tableau a son propre tracé : un pays oublié prend la couleur de la mer sans qu'aucun contrôle ne le signale.
158. (audit 35) Un taux d'accroissement naturel n'est jamais appelé « naissances » : c'est un solde, naissances moins décès.
159. (audit 35) Un sigle employé dans une question figure dans le cours sous la même forme, à côté du nom arabe.
160. (audit 35) Un seuil légal imprimé comme une valeur exacte (« يبلغ 50 مليون ») se rend comme un plafond, avec « تصحيح منّا ».
161. (audit 37) Dans un PDF vectoriel, la pointe d'une flèche est souvent un tracé séparé de sa tige : après extraction, compter les pointes sur l'image et sur le croquis.
162. (audit 37) Les lettres d'une carte vectorielle deviennent des tracés : les retirer à l'extraction et réécrire le mot en texte, sinon il reste des signes illisibles.
163. (audit 37) Une couleur de légende se compare à celle des surfaces dessinées, dans le croquis comme dans le manuel.
164. (audit 37) Une même ville peut couvrir deux périmètres dans la même leçon : diviser le produit total par le produit par habitant donne la population visée, à comparer avec celle du tableau.
165. (audit 37) Un fond et un bord au même tracé s'écrivent dans une seule balise `path` : le dessin est identique et le cours plus léger.
166. (audit 36) Sur une carte refaite, compter les symboles de chaque classe et comparer au PDF vectoriel : un symbole en trop est un lieu inventé.
167. (audit 36) Compter aussi les classes de la légende du manuel : une classe oubliée peut couper une ligne que le texte décrit comme continue.
168. (audit 36) Deux catégories dont l'une contient l'autre dans la langue courante (plaine alluviale, plaine sédimentaire) ne s'opposent pas dans une question.
169. (audit 36) Un SVG de carte s'écrit en coordonnées relatives entières, avec les attributs communs dans un `<g>` : le poids baisse de près de moitié sans changer le dessin.
170. (audit 38) « La croissance ralentit » n'est jamais une phrase à juger sans dire si l'on parle de la hausse en unités ou du taux : les deux peuvent aller en sens contraire.
171. (audit 38) Corriger une formule du manuel, c'est aussi dire si le résultat imprimé est bon, refaire le calcul entier et montrer comment l'obtenir sur la calculatrice.
172. (audit 38) Un corrigé de coût financier distingue engagement, dépense et contribution versée, et donne le coût net quand le document permet de le calculer.
173. (audit 39) Sur une carte refaite, chaque symbole de la légende reste sous l'intertitre du manuel : déplacé pour gagner de la place, il change de catégorie.
174. (audit 39) Quand deux nombres du manuel se contredisent et que rien ne départage, le cours dit les deux valeurs et ce qui reste vrai dans les deux cas ; il n'en déclare aucun faux.
175. (audit 39) Un article de presse qui dit qu'un forum « vient de se former » peut dater une réunion et non la fondation : vérifier avant toute question d'ordre.
176. (audit 39) « La moitié pour trois partenaires » se teste en calculant la part que le partenaire non isolé devrait avoir.
177. (audit 40) Sur une carte refaite, une surface se trace en suivant les points du contour, jamais par morceaux posés dessus : un liseré oublié sur la côte se lit comme une classe de la légende.
178. (audit 40) Un lieu que le livre nomme sans point reste sans point ; s'il en faut un, le prendre sur un autre panneau de la même figure, au même contour.
179. (audit 40) Chaque carte du cours a sa phrase de lecture : contrôler carte par carte, une seule carte commentée ne vaut pas pour les autres.
180. (audit 40) Un texte qui programme ou annonce ne prouve pas un résultat : la clé d'une question ne conclut pas à l'effet, elle peut au contraire demander ce que le texte ne prouve pas.
181. (audit 40) Deux ratios au même numérateur (service de la dette sur le PIB et sur les exportations) donnent le rapport des dénominateurs : bonne question de défi, à calcul unique.
182. (audit 40) Avant « شرح منّا », chercher aussi dans les tableaux du tome 1, pas seulement dans ses encadrés de définition.
183. (audit 41) Une violence rapportée par un document garde sa victime exacte : dirigeants réprimés et paysans assassinés ne se fondent pas en une seule phrase.
184. (audit 41) Une conséquence sociale (violence, délinquance) s'écrit avec la cause que donne le manuel, jamais comme le simple résultat d'un quartier ou d'un groupe.
185. (audit 41) Une formule qui nie la présence d'un peuple (« terre sans hommes ») se cite avec son statut et avec le passage du manuel qui la contredit.
186. (audit 41) Une accusation grave sans date ni source dans le manuel se cite entre guillemets, le dit, et s'accompagne d'une formulation factuelle pour la copie.
187. (audit 41) Une phrase sur la couleur ou l'origine ne se cite jamais seule : prendre le passage qui porte l'argument de l'auteur.
188. (audit 41) Un pourcentage calculé dans chaque groupe s'interroge d'abord sur sa base (part du groupe, non part du total), pas par un rapport entre groupes.
189. (audit 41) Une pente qui change brusquement entre deux colonnes d'un tableau se compare à la phrase du texte sur le même sujet avant d'être enseignée.
190. (audit 42) Deux tableaux qui portent les mêmes chiffres sous deux titres se départagent par une autre donnée de la leçon (courbe, population) avant d'écrire une question sur l'un d'eux.
191. (audit 42) « لا يتعدّى » donne un plafond : une valeur plus basse dans un tableau ne le contredit pas.
192. (audit 42) Un chiffre du texte sans année ne contredit pas un tableau daté : dire que l'année manque et citer le tableau.
193. (audit 42) Une correction « منّا » cite d'abord ce que le livre imprime, avec la page, et dit si elle vient de l'extérieur.
194. (audit 42) Le déplacement d'un peuple s'interroge par la cause que donne le manuel, jamais par le seul conflit.
195. (audit 42) Sur une carte, une limite commune est tracée une fois, le bord du cadre n'est jamais tracé comme une côte, et le nom d'un voisin est posé dans son territoire ou retiré.
196. (audit 42) Plus de dix nombres dans une phrase deviennent un tableau, vérifié à 390 px.
197. (audit 44) Reporter une flèche d'une carte à une autre se fait par calcul sur des repères communs (extrémités du contour, villes), puis on contrôle son rapport aux autres signes : ce qu'elle traverse, où elle s'arrête, si elle reste dans le pays.
198. (audit 44) Une carte modèle d'un chapitre de méthode se contrôle avec les règles du chapitre lui-même : légende complète, symboles identiques, noms lisibles, couleur logique.
199. (audit 44) Une échelle fausse ne se remplace pas par celle d'une carte voisine avant d'avoir mesuré la même distance sur les deux et sur une troisième.
200. (audit 44) Un nom de ville placé plus près du symbole voisin que du sien est une erreur de localisation, pas un défaut de présentation.
201. (audit 44) Une copie modèle remplit chaque case du tableau guide du manuel, seuils compris, et décrit les rubriques dans l'ordre de la légende.
202. (audit 44) Une règle de couleur enseignée (« l'eau en bleu ») peut rendre défendable un distracteur : relire les questions de couleur avec cette règle.
203. (audit 43) Après l'extraction d'une carte, compter les symboles de chaque classe (avions, ports, gares) dans la figure et dans le manuel : un nombre différent est un BLOCKER.
204. (audit 43) Avant d'écrire « أغلب » à propos d'une carte, comparer les surfaces de chaque couleur ; si l'encadré dit autre chose, attribuer chaque information à sa source.
205. (audit 43) Un nom de ville est plus proche de son point que de tout autre : calculer la distance à tous les points de la carte.
206. (audit 43) Une ligne de tableau écartée est nommée avec sa raison ; une ligne saine ne se retire pas en silence.
207. (audit 43) Quand deux documents donnent un montant et sa part du produit, comparer les produits qu'ils impliquent avant de citer l'un ou l'autre.
208. (audit 43) Avant d'appeler « تصحيح » une phrase du livre, chercher la lecture qui la rend juste ; si elle existe, écrire « شرح منّا ».
209. (audit 43) Une cause absente du livre ne se comble pas par « لأنّ » : énoncer le fait seul.
210. (audit 43) Une définition donnée dans une autre leçon du livre se cite avec sa page : chercher le terme dans toutes les fiches avant d'écrire « شرح منّا ».
