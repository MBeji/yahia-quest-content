# Audit à l'aveugle — 03-carte-geologique (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 3 MAJOR). 29 questions re-résolues, 0 clé fausse. 24 figures rendues et regardées (7 cours, 17 questions).

## Point à trancher : « compartiment soulevé = couche plus ancienne à l'affleurement »
**Dans les bornes, à garder.** La fiche inclut « lecture d'une coupe fournie » ; la coupe II du manuel (p.32) montre elle-même une faille verticale fléchée et la répétition 5-4 ; p.33 demande de « décrire les structures représentées (failles, plis) ». « Compartiment soulevé / abaissé » et la superposition viennent du ch.02. Ni construction, ni calcul de rejet, ni notion neuve.
Condition : la règle ne vaut que **contre la faille, au même niveau, série non renversée**. Le cours ne le dit pas en toutes lettres alors que boss q3 le teste (voir m1). La règle générale « là où affleure la couche la plus ancienne » serait fausse ; boss q3 la traite bien en distracteur.

## MAJOR

**M1 — `exercices/04-defi.json` q2, figure : la bonne coupe ne tombe pas sous la carte.** « Une seule coupe correspond à la carte », et le cours apprend à projeter les limites. Sur la carte, elles sont à 30 % et 70 % de la largeur ; sur la coupe 3 (clé) à environ 9 % et 91 % ; sur la coupe 1 (distracteur) à environ 26 % et 74 %. L'élève qui projette élimine la clé et garde la coupe 1. De plus le terrain N porte le nom du nord, à côté de la flèche N.
Correction : remplacer le SVG par `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-03/defi-q2-corrige.svg` (limites à 20 % et 80 % sur la carte et les coupes 1 et 3 ; terrain N renommé K). Explication : « Les signes montrent des couches qui s'enfoncent vers K de chaque côté, et K occupe le milieu en surface. La coupe 3 le respecte : K repose dans le creux formé par M, c'est un synclinal. La coupe 1 fait plonger les flancs vers l'extérieur, la 2 est horizontale et la 4 penche d'un seul côté. » Clé c inchangée. Retirer l'étiquette `limites-courbes-inversees` de la coupe 2 : ce n'est pas l'erreur commise.

**M2 — `exercices/02-boss.json` q2 : doublon du ch.01 et hors bornes.** 1,2 cm au 1/25 000 → 300 m : même tâche que ch.01 défi q1 (9,6 cm au 1/25 000), pratique q6 et quiz q4. La fiche renvoie l'échelle au ch.01.
Correction : garder `numeric`, d2, `answerKey: {"value": 2}` sans unité.
Énoncé : « Dans une région plissée, sans faille et à couches non renversées, on lit d'ouest en est les terrains A, B, C, B, A, B, C, B, A. A est le plus ancien et C le plus récent. Combien de synclinaux la carte montre-t-elle ? »
Explication : « Un synclinal a en son cœur la couche la plus récente. C, le plus récent, est encadré deux fois par B : il y a 2 synclinaux. Le A du milieu, le plus ancien, est le cœur d'un anticlinal ; il ne se compte pas ici. »

**M3 — `exercices/02-boss.json` q5 : doublon du ch.02.** Dépôts, plissement, érosion : même remise en ordre que ch.02 défi q2 (dépôt A, dépôt B, plissement en anticlinal, érosion), et proche de 1ère sec ch.07 révision q2.
Correction : garder `ordering`, d3, `order: ["d","c","a","b"]`.
Énoncé : « Dans une région aux couches horizontales, trois limites d'affleurement suivent les courbes 300, 340 et 380. Range ces quatre affleurements du terrain le plus ancien au plus récent. »
a « Un replat situé à 360 m » · b « Un sommet coté 412 m » · c « Un versant, à 320 m » · d « Le lit d'un oued, à 270 m »
Explication : « Les couches horizontales sont empilées dans leur ordre de dépôt : la plus basse est la plus ancienne. L'oued (270 m) est sous la limite 300, le versant (320 m) entre 300 et 340, le replat (360 m) entre 340 et 380, le sommet (412 m) au-dessus de 380 : quatre terrains, du plus ancien au plus récent. »

## MINOR

- **m1 — `cours.md`, coupe et failles.** Ajouter à la `methode` : « Pour savoir quel compartiment est soulevé, compare les couches **contre la faille, au même niveau** : la plus ancienne est du côté soulevé, si la série n'est pas renversée. »
- **m2 — `cours.md`, plis.** Règle sans condition, contrairement au ch.02. Ajouter après la définition : « Ces règles valent quand les couches ne sont pas renversées. »
- **m3 — `cours.md`, piège de la faille.** « Il ressemble à une limite, mais il la dépasse » est obscur. Écrire : « Il ressemble à une limite, mais de part et d'autre les couches sont décalées et l'ordre des âges est rompu : c'est une faille. »
- **m4 — `03-revision.json` q6.** L'option c recopie l'énoncé (« F plus ancien que E »). La remplacer par « L'érosion a enlevé E au-dessus de F » (vraie, clé inchangée) et ajouter à l'explication : « E s'est déposé par-dessus F : s'il manque au centre, c'est que l'érosion l'a enlevé. »
- **m5 — `03-revision.json` q5.** Les options décrivent la carte (« à l'écart des deux failles ») : on répond sans la lire ; « étudier en priorité » peut viser le site le plus risqué. Énoncé : « Lequel retenir pour y prévoir l'ouvrage, avant les études de terrain ? » ; options « Le site P », « Le site Q », « Le site R », « Le site S ».
- **m6 — `quiz.json` q5.** Terrain « N » à côté de la flèche du nord « N ». Renommer le terrain N en K dans l'énoncé, le titre et les deux textes de bandes du SVG (pas la flèche). La question est aussi le miroir du `verifie` « trois bandes » : acceptable, le raisonnement va ici de l'âge aux pendages.
- **m7 — `01-pratique.json` q5.** Seule la clé commence par « Elles » ; c porte seul « forcément ». Clé d : « Les couches sont inclinées : la limite change d'altitude » (56) ; c : « Les couches penchent dans le même sens que les versants » (55). L'option b (57) reste la plus longue.
- **m8 — `03-revision.json` q1 (c, d) et q2 (a).** L'étiquette `bio.carte.carte-contenu-confondu` parle de la carte topographique, or l'élève confond ici carte géologique, coupe et notice. Créer `bio.carte.carte-coupe-notice-confondues` : « Tu confonds la carte géologique, la coupe géologique et la notice. » La garder sur q1 a.
- **m9 — `04-defi.json`, rampe.** Difficultés 2-3-2-3-3-2 : le compilateur réordonne. Écrire dans l'ordre q1, q3, q6, q2, q4, q5.
- **m10 — `02-boss.json` q3.** Reprend en miroir l'exemple et le `verifie` du cours, et recoupe ch.02 boss q4 (repérer le bloc soulevé). Pas un doublon : couches inclinées, comparaison à faire contre la faille, type de faille non demandé. À garder.
- **m11 — figures, cosmétique.** `04-defi.json` q6 : le « 45 » de l'est touche le rond Z → texte à `y="84"`, signe déplacé de 20 vers le bas, ou rond Z à `cy="30"` (texte Z à `y="34"`). `02-boss.json` q6 : la lettre S chevauche la courbe 540 → la descendre de quelques unités.

## Contrôle automatique
`verifier-chapitre.sh 03` : rien à signaler sur le ch.03 ; clé la plus longue 0/20 ; clés a5 b5 c6 d4. Une erreur QA vue une fois sur la matière, sans ligne ch.03, absente à la relance (un autre chapitre était en écriture) ; il ne reste que l’avertissement « même domain ».

## Revérification (commit 41ae60f2)
**Verdict : PEUT PARTIR.** 0 BLOCKER, 0 MAJOR. M1 à M3 et m1 à m9, m11 appliqués correctement (m10 : rien à faire). Portée : points corrigés, questions réécrites, figures modifiées.

- Boss q2 re-résolue : 2. Boss q5 : d, c, a, b. Défi q4 (ex-q2) : coupe 3, limites alignées à 20 % et 80 %. Révision q5 : P. Révision q6 : a, c, d. Clés justes.
- Traits prolongés jusqu'à la surface (cours pli, cours faille, boss q3) : justes ; ils rejoignent les limites de la carte, pendages et décalage de faille inchangés.
- Défi : rampe 2-2-2-3-3-3. Étiquette neuve présente et bien posée. `verifier-chapitre.sh 03` : 0 erreur, clé la plus longue 0/20.

Reste, facultatif (MINOR) :
- `04-defi.json` q3 : « Les traits épais sont des failles. » alors qu'une seule est dessinée → « Le trait épais est une faille. »
- `cours.md`, figure carte + coupe avec faille : le « 3 » du compartiment est touche le bord supérieur → `<text x="306" y="158"` devient `<text x="306" y="160"`.
