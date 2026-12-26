# Audit à l'aveugle : 05-phosphates (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (1 BLOCKER, 9 MAJOR, 16 MINOR). 29 questions re-résolues, 0 clé fausse, 1 question à deux réponses défendables. 6 figures du cours rendues et regardées ; aucune question n'a de figure.

Fichiers prêts : dossier `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-05/` (`oued.svg`, `defi3.svg`, `defi6.svg`, `genese.svg`, tous rendus et regardés). Longueurs des options proposées mesurées : aucune clé seule plus longue ou seule plus courte.

## Contrôles demandés
- **Valeurs douteuses : rien n'est enseigné ni testé.** Rang mondial, 13 000 t, 310 000 t, numéros de la carte p.59, Mezzouna : absents.
- **Tableau des nappes : aucune unité inventée** ; l'absence d'unité est dite (formulation à revoir, m4).
- **Échantillons d'illustration : tous annoncés** (cours : échantillon à la loupe, échantillon E ; défi q2 à q6).
- **Titres et récompenses : conformes** au barème et aux ch.01-04 (50/10, 120/30, 75/15, 300/60 ; étoiles justes).
- **Ton** : questions sobres. Manquent la clôture `> 🏆` et l'annonce des notions (m1).

## BLOCKER

**B1. `03-revision.json` q1 : deux réponses défendables.** « Lequel n'était pas exploité à l'époque du manuel ? » : clé Meknassy, mais la mine de Kalaa Khasba, donnée comme exploitée, est fermée depuis octobre 1992 (https://africanmanager.com/?p=516732), alors que le manuel cite un rapport de 2001. La carte p.59 est donc périmée sur ce point. La question ne teste en outre qu'un statut appris par cœur.
Correction (d1, clé d) : « Quels gisements se trouvent au nord de Kasserine ? »
a « Nara et Meknassy » · b « Redayef, Metlaoui et M'dhilla » · c « Omm Lares et Kef Eddour » · d « Sra Ouertane et Kalaa Khasba ».
Explication : « Sra Ouertane et Kalaa Khasba sont dans la région du Kef, au nord de Kasserine. Nara et Meknassy sont à l'est ; les autres sont au sud, dans la région de Gafsa. »
Dans `cours.md`, section localisation : supprimer la colonne « Situation à l'époque du manuel » et remplacer « La carte de Tunisie montre des gisements exploités et d'autres non exploités. » par « Sur la carte de Tunisie, les gisements de phosphate ne sont pas répartis au hasard. »

## MAJOR

**M1. `cours.md`, indices du milieu : règle fausse sur le plancton.** « Organismes planctoniques → mer peu profonde » : le plancton vit aussi au large, au-dessus de grands fonds. Le manuel (doc 21) ne parle que des organismes de sa photo. Le `verifie` est de plus une tautologie : l'énoncé contient la réponse.
Correction : ligne du tableau → « Plancton marin | milieu marin ». Nouveau `verifie` « À toi : du gypse seul » : « Dans une couche, on ne trouve que du gypse. Que peux-tu dire du climat ? Peux-tu affirmer que des requins vivaient là ? » / « Le gypse se dépose quand une eau salée s'évapore : le climat était chaud et sec. Il ne dit rien des animaux : il faudrait des fossiles. »

**M2. `cours.md`, même section : l'exemple exploite « la coupe d'Oued Thelja », qui n'est pas dessinée.**
Correction : insérer avant l'exemple `::: figure La formation phosphatée est encadrée par du calcaire, du gypse et du calcaire coquiller` avec `oued.svg`, puis la phrase : « La bande orange est la formation phosphatée ; les roches qui l'accompagnent dans la formation Metlaoui renseignent sur son milieu. »

**M3. `cours.md`, âge : affirmation trop absolue, contredite par le chapitre de 1ère année.** `svt-1ere-sec/08-phosphate` enseigne que « le phosphate est d'âge éocène » est un raccourci : la série commence à la fin du Paléocène. Les études publiées le confirment (https://link.springer.com/10.1007/s12517-016-2403-0). Ici, aucune réserve.
Correction, après le bloc `propriete` : « En 1ère année, tu as vu une précision : les couches les plus basses de la série sont un peu plus anciennes (fin du Paléocène). Dans ce chapitre, on retient l'âge donné par le programme : l'Éocène. » Quiz q3 reste sûr, le Paléocène n'y est pas proposé.

**M4. `04-defi.json` q1 : le cours donne déjà la réponse.** L'étape 2 de l'exemple « Analyser, interpréter, conclure » fait les deux calculs, avec les mêmes nombres (17 fois ; 2,2 fois). Le cours de 1ère année donne aussi « plus de 17 fois ».
Correction (d2, clé c) : « Près d'un dépôt, le zinc d'une nappe vaut 15,71 contre 10 au loin, et le mercure 0,0022 contre 0,001. Un élève dit : « Le zinc est le plus enrichi. » Que lui répondre ? »
a « Il a raison : l'écart du zinc est bien plus grand » · b « Le mercure l'est plus : 22 fois contre 1,6 fois » · c « Le mercure l'est plus : 2,2 fois contre 1,6 fois » · d « Les deux le sont autant : environ 2 fois chacun ».
Explication : « On compare des rapports : 0,0022 ÷ 0,001 = 2,2 et 15,71 ÷ 10 ≈ 1,6. Le piège courant est de comparer les écarts (5,71 contre 0,0012), qui dépendent de la valeur de départ. »

**M5. `04-defi.json` q6 : rejoue l'exemple du cours** (requin + gypse → mer peu profonde, climat chaud et sec), recoupe boss q4 et 1ère sec révision q4. La profondeur n'y est pas déductible des indices cités.
Correction (d3, clé c), avec `defi6.svg` : « Voici une coupe d'illustration, non renversée. Que s'est-il passé entre le dépôt de la couche 1 et celui de la couche 2 ? »
a « Une mer s'est approfondie, sous un climat froid » (`genese-conditions-inversees`) · b « Un lac d'eau douce a remplacé une mer chaude » (`indice-mal-interprete`) · c « Une mer peu profonde s'est évaporée, au chaud » · d « Une île émergée a été recouverte par la mer » (`indice-mal-interprete`).
Explication : « La couche 1, dessous, est la plus ancienne : calcaire coquiller et dents de requin indiquent une mer peu profonde. Le gypse déposé ensuite signale l'évaporation d'une eau salée sous un climat chaud et sec. Le piège courant est de lire la coupe de haut en bas. »
À ajouter au cours, tableau des indices, ligne gypse : « eau salée qui s'évapore, climat chaud et sec ».

**M6. `02-boss.json` q2 et q6 : fuite, distracteur vrai, notion non enseignée.** (1) La clé de q2 (« êtres vivants décomposés ») donne la clé de q6 (« L'odeur d'êtres vivants décomposés »). (2) q2, option b : « Phosphate présent » est vrai, puisque la roche est un phosphate. (3) q6 suppose que l'odeur est un indice d'origine organique : la section genèse ne le dit pas.
Correction q2 (d2, clé a) : « Le phosphate de Kef Eschfaïer fait effervescence à l'acide et dégage une odeur fétide. Que révèle chaque résultat ? »
a « Effervescence : calcaire ; odeur : matière organique » · b « Effervescence : phosphate ; odeur : calcaire » · c « Effervescence : calcaire ; odeur : climat chaud et sec » · d « Effervescence : matière organique ; odeur : phosphate ». Étiquette `test-surinterprete` sur b, c, d.
Correction q6 (d3, clé b) : « Un élève affirme que le phosphate de Kef Eschfaïer vient uniquement d'une précipitation. Quelle observation à la loupe s'y opposerait ? »
a « Des grains de quartz anguleux » (`grains-confondus`) · b « Des grains cylindriques bruns » · c « Des grains soudés par un ciment » · d « Un ciment calcaire entre les grains » (c, d : `origines-phosphate-confondues`).
Explication : « Les grains cylindriques sont des coprolithes, des excréments d'organismes : la matière organique a participé à la formation de la roche. Le quartz, la cohésion et le calcaire ne disent rien de l'origine du phosphate. »
À ajouter au cours, après le tableau des origines : « Les coprolithes et l'odeur fétide de la roche sont des traces de cette matière organique. »

**M7. `02-boss.json` q3 : la clé reprend l'énoncé** (« plancton marin » → « milieu marin »), « lac » et « île émergée » s'éliminent à la lecture. Du rappel marqué d3.
Correction (d3, clé c) : « Le phosphate de Kef Eschfaïer renferme des dents de requin et du plancton. Quel milieu de dépôt ces seuls indices permettent-ils d'affirmer ? »
a « Mer profonde : seuls les requins des grands fonds fossilisent » (`genese-conditions-inversees`) · b « Lac salé : le sel conserve les dents et le plancton » · c « Mer, mais sa profondeur reste à établir par d'autres indices » · d « Mer peu profonde : les dents suffisent à l'établir » (b, d : `indice-mal-interprete`).
Explication : « Les requins et ce plancton vivent en mer : le milieu est marin. Le piège courant est d'en tirer aussi la profondeur ; ce sont les calcaires coquillers voisins qui indiquent une mer peu profonde. »
Dépend de M1.

**M8. `03-revision.json` q5 : la clé est la seule option qui parle d'un âge** alors que l'on demande de dater, et elle redonne quiz q3.
Correction (d2, clé d) : « Exemple d'illustration : un phosphate repose sur un calcaire du Crétacé et sous un grès du Miocène, dans une série non renversée. Peut-on affirmer qu'il est éocène ? »
a « Oui : un phosphate est toujours éocène » · b « Oui : l'Éocène précède juste le Miocène » · c « Non : il est postérieur au Miocène » · d « Non : une autre époque reste possible ». Étiquette `indice-mal-interprete` sur a.
Explication : « La superposition le place entre le Crétacé et le Miocène, sans plus : il pourrait dater de l'Oligocène, par exemple. Les phosphates tunisiens sont dits éocènes parce que les terrains qui les portent sont datés de l'Éocène. »

**M9. Aucune figure ni document dans les 29 questions** (ch.02 : 3 figures, ch.03 : 17, ch.04 : 7), alors que le défi doit monter vers l'exploitation de documents.
Correction minimale : `defi6.svg` (M5) et, pour défi q3, `defi3.svg` avec l'énoncé : « Exemple d'illustration : on verse quelques gouttes sur X et sur Y, et toutes deux les absorbent. On verse ensuite beaucoup d'eau : voici le résultat. Quelle conclusion est juste ? »
a « X et Y poreux, X seul perméable » · b « X et Y poreux, Y seul perméable » (clé) · c « X et Y perméables, Y seul poreux » · d « X seul poreux, X et Y perméables ». Étiquette `porosite-permeabilite-confondues` sur a, c, d.
Explication : « Les gouttes absorbées ont rempli des pores : X et Y sont poreux. Ensuite l'eau reste dans le creux de X, imperméable, et traverse Y, perméable. Le piège courant est de croire qu'une roche poreuse est toujours perméable. »

## MINOR

- **m1. `cours.md`, cadre.** Ajouter à l'introduction : « Huit notions : le minerai, les fabrications, la pollution, les grains de la roche, les tests, les gisements et leur âge, les indices du milieu, la genèse. » À la fin : « > 🏆 Chapitre franchi : tu sais suivre le phosphate de la carrière à la nappe, et lire dans la roche la mer où il est né. Prochaine étape : une autre roche à intérêt économique, le pétrole. »
- **m2. `cours.md`, patron : aucune des 6 figures n'est suivie d'une phrase qui la relie au texte** (R-11 ; ch.02 et 03 le font toujours). Ajouter, dans l'ordre : « Le broyage et le lavage se placent entre la carrière et le minerai : ce sont les deux étapes de préparation. » / « Le phosphogypse n'apparaît que sur la première ligne. » / « Le pellet est rond ou ovale, le coprolithe allongé en cylindre. » / « À gauche, l'eau reste dans les pores ; à droite, elle atteint le tube. » / « Les trois bassins orange entourent l'île verte de Kasserine ; une autre île, Jaffara, se trouve plus au sud. » / « La flèche rouge en tirets est la voie minérale, la flèche noire la voie organique. »
- **m3. `cours.md`, gisements et indices.** Le bloc `propriete` répond à la question avant l'exemple. Le placer après l'exemple (R-6), comme les `propriete` du ch.03.
- **m4. `cours.md`, tableau des nappes.** L'en-tête « Mesure (sans unité imprimée) » → « Nappe » ; lignes « Près du site » et « Loin du site ». Ajouter dessous : « Le document ne donne pas les unités : on compare les deux nappes, colonne par colonne. »
- **m5. `cours.md`, retenir de la pollution.** « on le démontre » → « on le montre » : une seule comparaison ne démontre pas la cause.
- **m6. `cours.md`, tableau des fabrications** : redit la figure mot pour mot. Supprimer le tableau et écrire « gaz ammoniacaux, » dans la figure à la place de « gaz, vapeur » (2ᵉ ligne : « vapeur d'eau »).
- **m7. `cours.md`, phrase « Ces produits servent surtout… »**, confuse. Écrire : « L'usine en tire le **triple superphosphate (TSP)**, un engrais, et l'**acide phosphorique**. Cet acide sert à fabriquer d'autres engrais (DCP, DAP, NPK), des détergents et des pesticides. »
- **m8. `cours.md`, Kasserine.** L'absence de dépôts peut aussi venir de l'érosion (ch.02). Ajouter au piège : « L'érosion pourrait aussi enlever une couche ; ici, la carte de la Tunisie à l'Éocène montre bien une île. » À l'étape 1 de l'exemple, retirer « , au fond d'une mer », que l'âge du terrain ne montre pas.
- **m9. `cours.md`, figure de la genèse.** « peu de dioxygène » flotte à mi-eau et « Kasserine » touche le bord. Remplacer par `genese.svg`. Retenir : « Dans des bassins peu profonds limités par des hauts-fonds, le phosphate vient surtout de la matière organique, et aussi d'une précipitation. »
- **m10. `resume.md`.** « mesures sur la cause » → « mesures : isoler le sol, cesser les rejets en mer, filtrer les gaz, surveiller les nappes ». Genèse : ajouter la définition, « **pièges à phosphates** (bassins marins peu profonds, proches des côtes, limités par des hauts-fonds) ».
- **m11. `quiz.json`.** q2 : l'option a « L'acide phosphorique » est le produit nommé dans l'énoncé → « Le phosphogypse » ; c → « L'ammoniac ». q4 : options maladroites (« peu creux », « très loin de toutes les côtes ») → a « Des bassins marins profonds, au large des côtes » · b « Des lagunes d'eau douce, à l'abri des courants » · c « Des bassins marins peu profonds, près des côtes » (clé) · d « Des fosses marines, au pied des hauts-fonds ». q5 : retirer « D'après le bilan, » que l'élève n'a pas.
- **m12. `01-pratique.json` q2 et q5 : proches de 1ère sec quiz q3 et q5.** q2, dont l'énoncé donne la définition (d1, clé b) : « À la loupe, on voit deux grains bruns : R, ovoïde, et S, cylindrique et long d'un centimètre. Comment les nommer ? » a « R : coprolithe ; S : pellet » · b « R : pellet ; S : coprolithe » · c « R : grain de quartz ; S : coprolithe » · d « R : dent fossile ; S : pellet » ; étiquette `grains-confondus`. q5 : « nitrate de potasse » n'est pas enseigné → « Le DAP » ; a → « Le triple superphosphate » ; explication, « de cette attaque » → « de cette fabrication ».
- **m13. `01-pratique.json` q6.** « Les carburants des moteurs » s'élimine d'office. Énoncé : « Que fabrique-t-on avec l'acide phosphorique ? Coche toutes les réponses justes. » ; a « L'engrais DAP » ; d « Le phosphogypse ». Explication : « L'acide phosphorique sert à fabriquer des engrais, des détergents et des pesticides. Le phosphogypse est un rejet de sa propre fabrication. »
- **m14. Étiquettes qui ne disent pas l'erreur commise.** À retirer : quiz q1 c, d et boss q1 c (compacité, pas porosité/perméabilité) ; défi q5 a, b (`cause-sans-temoin`) et d (`reactifs-rejets-confondus`). Pratique q4 c : → `test-surinterprete`.
- **m15. Énoncés et difficulté.** Boss q1 : nommer la roche, « Le phosphate de Kef Eschfaïer est fait de grains fins… » (le titre l'annonce, aucun énoncé ne le dit). Boss q4 : simple rappel → d2, à placer après q2 ; « Métlaoui » → « Metlaoui », comme dans le cours. Révision q3 : ajouter le contexte, « En Tunisie, entre le début des années 1960 et 2001 ». Défi q4, clé seule nuancée et la plus courte : → « L'acide ne révèle pas de calcaire dans Z ».
- **m16. Exemples du cours rejoués.** Pratique q1 (trajet du bloc) et révision q6 (voie organique) reprennent un exemple résolu étape par étape ; défi q2 reprend le piège du témoin. Acceptable en d1-d2. Explications du boss et du défi trop brèves pour ce palier : nommer le piège courant dans boss q5 (un fond oxygéné décomposerait tout) et défi q5 (déplacer un déchet n'est pas supprimer la pollution).

## Contrôle automatique
`verifier-chapitre.sh 05` : check, qa, figures et patron à 0 ; clé la plus longue 0/25 ; positions a6 b7 c6 d6 ; aucune paire proche. Un avertissement QA sans détail affiché pour ce chapitre. Les corrections proposées n'ont pas été passées au contrôle : le relancer après application.
