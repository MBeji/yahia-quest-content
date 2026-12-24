# Audit — `31-compteurs-integres-synchrones` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 12.
**72 questions re-résolues, clés masquées : 30 du chapitre et 42 d'examen. Aucune clé ne diffère, mais une question a deux réponses justes.**
**1 BLOCKER · 6 MAJOR · 8 MINOR. Verdict : à corriger avant publication (B1, puis M1 à M6).**

Modulos, états et équations recalculés par simulation (script jetable) ; figures rendues et regardées ; `lot-lint` : 0 point. `content:qa` n'a pas pu tourner (le chapitre 33, en cours d'écriture, fait échouer le chargement : `manuel.items` de plus de 40 caractères) : à relancer.

## Points sensibles vérifiés

- **Niveaux et modes** (table du cours) : 4510, 4516, 74192, 74193, 74160, 74163 tous justes. 74160 : /CLR asynchrone, /LOAD synchrone ; 74163 : les deux synchrones.
- **État fugitif et modulo** : M en asynchrone, M − 1 en synchrone, partout cohérent.
- **Cascades** : /TC → /CE ou CP, RCO → ENT, RCO inversé → CLK, CO → UP, BO → DOWN : justes.
- **2015, sens du 4516** : la table du sujet donne U/D = H compteur. Clé certaine.
- **2018, ligne fautive du 4029** : le sujet imprime « Comptage décimal » pour U/D = 0 ; l'énoncé corrige en décomptage, conforme aux autres lignes et au sujet 2011. Clé certaine.
- **2017 contrôle, « N1 = Q0 »** : clé certaine, à garder. Le sujet dit N0 = position haute initiale, descente à N1, à N2, puis montée à N0 ; une impulsion Nc par 8 cm, dans les deux sens ; modulo 4. L'état 3 est donc bien le passage en N1 à la montée. L'énoncé donne ces prémisses.
- **2017 principale, autre horloge du 74193** : doute fondé, voir M4.

## BLOCKER

### B1 — `04-defi.json`, Q1 : deux réponses justes (c et d)
`UP = S1 + (QD·QC)` arrête aussi le comptage à 12 : avant 12, UP = S1 ; à 12, UP reste à 1 et ne donne plus de front montant. Simulation : c et d s'arrêtent toutes deux à 12.
- option c : `UP = S1 + /(QD·QC)` (UP reste à 1 dès le départ, le compteur ne quitte pas 0) ;
- fin de l'`explanation` : « Avec S1 + /(QD·QC), UP resterait à 1 : aucun front, donc aucun comptage. »

Clé d inchangée, pas la plus longue. La question jumelle de 2017 principale (Q2) n'a pas ce défaut : seule d y est juste.

## MAJOR

### M1 — `05-examen-2011…`, Q2 : figure fausse, alors qu'elle sert à trouver PL
Le fil QC1 arrive sur le côté arrondi (la sortie) de la première porte ET et croise son fil de sortie. La flèche « /TC → CP » pointe de CI2 vers CI1, à l'envers de la cascade.
- polyligne `210 110 210 143 140 143` → `210 110 210 116 125 116 125 143 140 143` ;
- texte « /TC → CP » → « CP ← /TC ».

Correctif rendu en image : les deux entrées arrivent à gauche, rien ne se recouvre.

### M2 — `12-examen-2019…`, Q3, Q4 et Q5 : l'énoncé écrit la clé de Q4
« /RCO est à 0 en fin de cycle **(00 en décomptage)** » donne « 0000 ; 0000 ». Dans les trois énoncés : « la sortie /RCO d'un circuit est à 0 quand il est en fin de cycle ». L'élève doit alors savoir que la fin de cycle d'un décompteur est 0, et l'option « 1001 ; 1001 » redevient un vrai piège.

### M3 — `06-examen-2013…`, Q1 : la réponse est dans l'énoncé
« /LOAD = 0 charge A B C D, CLR = 1 remet à zéro », puis on demande le rôle de CLR et /LOAD. Faire lire le chronogramme du sujet (CLEAR, puis PRESET à 7) :
- `prompt`, après « capteur de sortie Sv. » : « Sur le chronogramme du 74192, avec D C B A = 0111 et sans aucun front sur UP ni DOWN, une impulsion à 1 sur CLR donne 0000, puis une impulsion à 0 sur /LOAD donne 0111. Que peut-on en déduire ? »
- options : a « CLR efface à 1, /LOAD charge à 0, tous deux asynchrones » · b « CLR efface à 1, /LOAD charge à 0, tous deux synchrones » · c « CLR efface à 0, /LOAD charge à 1, tous deux asynchrones » · d « CLR charge à 1, /LOAD efface à 0, tous deux asynchrones » ; clé **a** ;
- `explanation` : « CLR à 1 met les sorties à 0 ; /LOAD à 0 y recopie 0111. Aucune horloge n'a bougé : les deux commandes sont asynchrones. » ; difficulté 2.

### M4 — `10-examen-2017-principale…`, Q5 : contredit par le cours si l'on applique Q2
Le cours dit qu'un 74193 ne décompte que si UP reste à 1. Or l'équation officielle de Q2 (CPUP = S1·/QD) laisse CPUP à 0 dès N = 8 : S2 serait alors sans effet et la vitesse resterait à 6 km/h, pas 4,5. La clé 4,5 ne vaut que pour le cahier des charges. Le dire dans l'énoncé :
- remplacer « S1 n'agit plus à N = 8 et S2 n'agit plus à N = 1. » par « Le cahier des charges impose : S1 sans effet à N = 8, S2 sans effet à N = 1, et tout autre appui change N d'une unité. » ;
- Q2, fin de l'`explanation` : « C'est l'équation demandée par le sujet ; elle ne traite que le blocage de S1. »

### M5 — Missions 2016 (Q4) et 2018 (Q4) : même question
« Où relier la retenue des unités en cascade asynchrone ? », même réponse (CLK des dizaines). 2011 Q3 en est proche mais demande de reconnaître le type. Garder 2016 ; remplacer **2018 Q4** par une question `numeric` :
- `prompt`, après la table : « Les unités reçoivent MD3 sur CLK ; leur retenue CO, reliée à CLK des dizaines, passe à 0 quand elles atteignent 0 et remonte au front suivant. Le stock est initialisé à 75. Combien de fronts montants les dizaines reçoivent-elles pendant la pose des 40 premiers intercalaires ? »
- `answerKey.value` : **4** ;
- `explanation` : « CO remonte à chaque passage des unités de 0 à 9 : 70 → 69, 60 → 59, 50 → 49 et 40 → 39, soit 4 fronts. Les dizaines passent de 7 à 3, et l'affichage est 35. » ; difficulté 3.

### M6 — Une question sur trois hors choix simple : règle non tenue par quatre autres missions
Le brief demande au moins une sur trois en `numeric`, `multi`, `matching` ou `ordering`. Compte : 2011 1/5, 2015 1/6, 2017 contrôle 1/6, 2019 1/5 (2018 : 1/5, réglé par M5). Conversions qui remplacent aussi des lectures directes de table :
- **2011 Q1 → `multi`** : énoncé jusqu'à « reliées à +Vcc », puis « et A, B, C, D à la masse. Quelles affirmations sont justes ? » Options : a « Chaque circuit peut compter de 0 à 15 » · b « Chaque circuit peut compter de 0 à 9 » · c « Une impulsion de S5 fait passer le nombre de 5 à 6 » · d « Un chargement met les sorties à 1111 ». Justes : **a, c**. Explication : « B/D = 1 : binaire, de 0 à 15. U/D = 1 : comptage. Un chargement recopie les entrées à la masse, donc 0000. »
- **2015 Q1 → `numeric`** : garder l'énoncé jusqu'à « relié à MR. », puis « Le programme 6 est sélectionné. On appuie sur Stop, on le relâche, puis on appuie 3 fois sur Menu. Quel est le numéro du programme ? » (U/D réglé en comptage, à écrire dans l'énoncé.) Valeur : **3**. Explication : « MR = 1 remet à zéro ; trois impulsions mènent ensuite de 0 à 3. »
- **2017 contrôle Q4 → `matching`** : fin de l'énoncé « Associe chaque niveau à son équation. » Gauche : l1 N0, l2 N1, l3 N2. Droite : r1 « Q0 », r2 « Q1·/Q0 », r3 « /Q1·/Q0 ». Paires : l1-r3, l2-r1, l3-r2. Explication inchangée. Dans Q6, retirer alors « , niveaux dans l'ordre N0, N1, N2, N1 » et écrire « (états 0 à 3 ; le plateau descend de N0 à N1 puis N2, puis remonte) » : la parenthèse actuelle donne la clé de Q4.
- **2019 Q1 → `multi`** : fin de l'énoncé « Entrées des unités : D1 C1 B1 A1, des dizaines : D2 C2 B2 A2 (A de poids 1). Quelles entrées faut-il relier à 1 pour 24 ans et 68 kg ? » Options : a « A1 » · b « B1 » · c « C1 » · d « D1 » · e « A2 » · f « B2 ». Justes : **a, d, e**. Explication : « 19 min : unités 9 = 1001, donc D1 et A1 ; dizaines 1 = 0001, donc A2. »

## MINOR

- **m1 — récompenses** : `03-revision.json` porte 80/20 et `04-defi.json` 200/50 ; les chapitres 26 à 30 portent **75/15** et **300/60**.
- **m2 — `02-boss.json`, Q5, option d** : Q12 n'existe pas (« Q0 à Q11 » dans l'énoncé), elle s'élimine à vue. Mettre `MR = Q10·Q8·Q5·Q3` (1320). Fin de l'`explanation` : « sans Q2 on détecterait 1312, et avec Q3 à la place de Q2, 1320. »
- **m3 — `02-boss.json`, Q2** : « modulo 4 (MR = Q2) » donne la clé de 2017 contrôle Q5. Mettre « modulo 8 (MR = Q3) … à l'état 7 », option d « Les sorties passent à 1000 » ; explication : « 7 à 8 = 1000 », « Q3 retombe », « L'état 8 ». Ordre inchangé.
- **m4 — `06-examen-2013…`, Q3** : « Reliée » et « Reliées » désignent la paire par l'accord. r1 « À la masse », r3 « À Vcc ».
- **m5 — `07-examen-2015…`, Q2** : « À L, le circuit compte » et « À H, le circuit décompte » contredisent la table de l'énoncé ; il ne reste qu'un choix sur deux. À fondre dans Q3, ou à supprimer (la mission garde 5 questions).
- **m6 — `11-examen-2018…`, Q3** : options « CE à VSS » alors que l'énoncé dit « CE barré ». Écrire « CE barré » dans les quatre.
- **m7 — `cours.md`, figure « Remise à zéro asynchrone et synchrone »** : deux pointillés traversent la légende (a), dont le « 1 » de « MR = 1 ». Couper chaque trait (x = 80, 140, 200, 260) en `x 20 x 135` et `x 150 x 185`. Rendu vérifié.
- **m8 — `cours.md`, décompteurs en cascade** : le manuel en fait câbler deux (modulo 100, p.87 ; modulo 24, p.91) et les missions 2018 et 2019 en utilisent ; le cours s'arrête à un étage. Ajouter à la `propriete` « Modulo d'une cascade » : « En décomptage, après 00 vient 99 (deux étages BCD) ou 255 (deux étages binaires) : c'est cet état que l'on détecte pour recharger. »

## Variété des huit missions
Huit systèmes et des tâches centrales distinctes : équation de PL (2011), comptage dans les deux sens et comparaison (2013), préchargement à 1 (2015), durée (2016), modulo à trois étages et niveaux (2017 contrôle), butées (2017 principale), stock (2018), conditionneur d'horloge (2019). Aucune mission n'est le gabarit d'une autre. Le point faible est la lecture directe d'une table donnée dans l'énoncé (2011 Q1, 2013 Q1, 2015 Q1-Q2, 2016 Q2-Q3, 2018 Q3 et Q5, 2019 Q2) : M3, M6 et m5 en retirent quatre.
Défi Q1 et 2017 principale Q2 partagent la butée haute d'un 74193 ; les équations diffèrent, acceptable.

## Fidélité
Données conformes aux transcriptions. Valeurs ajoutées par l'auteur : 28 intercalaires (2018 Q2), 12 appuis (2015 Q6), 10 et 2 appuis (2017 principale Q5). Table 2019 Q2 : le sujet imprime X pour /LOAD sur la ligne de blocage, la mission met 1, ce qui est exact puisque le chargement l'emporte.

## Doublons
Aucun avec `physique-bac-techniques` ni avec les chapitres 26 à 30. Les chapitres 32 et suivants étaient en cours d'écriture : non comparés.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **B1 : levé.** Défi Q1 : avec S1 + /(QD·QC), UP reste à 1, aucun front ; d est la seule réponse juste.
- **M1 : levé.** Figure 2011 rendue : QB2 et QC1 vers la première porte ET, QC2 vers la seconde. **M2 : levé.** 2019 Q3 à Q5 : l'énoncé ne donne plus l'état 00 ; clés d, b, c.
- **M3 : levé** (mission 06, aujourd'hui Q2) : clé a, à déduire du chronogramme. **M4 : levé.** 2017 principale Q5 : 4,5 km/h, sans contradiction avec Q2.
- **M5 : levé.** 2018, aujourd'hui Q5 : 70, 60, 50 et 40 franchis, 4 fronts. **M6 : levé.** Conversions re-résolues : 2011 Q1 a, c ; 2015 Q1 3 ; 2017 contrôle Q4 l1-r3, l2-r1, l3-r2 ; 2019 Q1 a, d, e. Un tiers atteint dans les huit missions.
- Mission 06 Q3 et Q5, 2017 contrôle Q6, 2018 Q3, boss Q2 et Q5 : clés confirmées. Rien à corriger.
