# Audit — `35-ali-comparateurs-astable` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 13.
**79 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 6 MAJOR · 10 MINOR. Verdict : publiable après les 6 MAJOR.**

## Points sensibles vérifiés

- **Figures** : toutes rendues et regardées. Entrées + et −, réaction positive sur e+, diode de roue libre (cathode au +12 V) et émetteur du NPN justes.
- **Cycles** : l'inverseur descend en Vh et remonte en Vb ; le non inverseur fait l'inverse. Les flèches sont conformes dans le cours, le boss Q4 et la mission 12. L'erreur du manuel (p.146) n'est pas reprise.
- **Convention R1/R2** : R2 va toujours de la sortie à e+, dans le cours, le résumé, les exercices et 2016 contrôle. 2010 contrôle garde R3/R4, noms du sujet, dits dans l'énoncé.
- **Astable** : bascules en Vh et Vb justes. Aucune formule de période enseignée ; celle de la mission 10 est dans l'énoncé, comme dans le sujet. P = 621,3 Ω.
- **CMCON** : 0x03, 0x23, 0x13 et 0x02 justes, TRISA = 0x0F aussi.
- **2018 contrôle** : U2 = U1 − 6,4 vient de Ur = 6,4 V. Les seuils ±0,2 V (lus à mi-graduation) redonnent exactement 310 et 330 °C : l'énoncé peut les fixer.
- **2019 principale** : à 50 °C, U2 = 10,08 V et non 10 V ; à 70 °C, 10,15 V et non 10,2 V. Aucune question ne relie seuils et températures : tout reste juste.
- **2015 contrôle** : V1 = Vc − V3 est cohérent avec la relation du sujet, θs = 10·(6 − V1). **2014 principale** : 10 mV/°C, « admis », est la seule valeur cohérente avec 0,8 et 2,4 V. **2014 contrôle** : la contradiction du sujet sur V4 est évitée.
- **EXCLU** : rien. `content:qa` : rien. Clé la plus longue : 0 %. Huit notions, à la limite.

## MAJOR

### M1 — Thermistance CTN : à retirer
Aucune page du manuel ni aucun sujet transcrit ne donne une résistance qui **baisse** avec la température. Le sujet 2015 principale donne l'inverse : R_Th = R·(1 + k·θ). La notion est au cours, dans son « À retenir », au résumé et dans `sources[]`.
- `cours.md` l. 112 : « Une **thermistance** est une résistance qui varie avec la température. Celle du bac 2015 (principale) suit R_Th = R · (1 + k · θ) : elle **augmente** quand la température monte. Placée en bas du diviseur, elle fait **monter** V avec la température ; placée en haut, elle la fait descendre. »
- Exemple, titre : « Une référence, puis une thermistance (en bas ; 10 kΩ en haut, Vcc = 10 V, R = 10 kΩ, k = 0,01 par °C) ». Étape 2 : « **À 0 °C**, elle vaut 10 kΩ : V = 10 × 10/20 = **5 V**. » Étape 3 : « **À 50 °C**, elle vaut 15 kΩ : V = 10 × 15/25 = **6 V**. »
- « À retenir » : « Diviseur : Vcc × Rb/(Rh + Rb) ; un capteur résistif placé dans le diviseur donne une tension. »
- `resume.md` : « **Diviseur** — V = Vcc · Rb/(Rh + Rb) ; une thermistance dans le diviseur donne une tension liée à la température. »
- `chapter.json` : « diviseur de tension et thermistance ». `04-defi.json` Q1 : écrire « thermistance » sans « CTN », deux fois (clé 2,5 inchangée).

### M2 — `12-examen-2018…`, Q5 : la clé se lit dans l'énoncé
« maintenue entre 310 °C et 330 °C » puis « La plaque chauffe […] à quelle température Us bascule-t-elle ? » : 330 °C sans calcul.
- Dans **toutes** les questions de la mission, remplacer la phrase par « La plaque chauffante est commandée par des A.L.I. parfaits. »
- Q6 : « La plaque a atteint 340 °C puis refroidit ; elle est maintenant à 320 °C. » (clé inchangée).

### M3 — Quatre énoncés donnent la clé d'une autre question de la même mission
Les questions se tirent au hasard dans le donjon.
- **05 Q6 → Q5 (6 V)**. Options a et d : « uS passe à +12 V quand uE atteint le seuil haut » ; « uS revient à −12 V quand uE atteint le seuil bas ».
- **06 Q2 → Q1 (20)**. « Les valeurs choisies donnent Vs = A × (V1 − V2), avec A constant et positif. »
- **07 Q5 → Q3 (10 V)**. Changer Q3 : « Le courant du moteur vaut ia = 4 A. Calculer V1, en volts. » ; `answerKey.value` **8** ; `explanation` : « ie = 10⁻³ × 4 = 4 mA, puis V1 = 2 × 1000 × 0,004 = 8 V. »
- **09 Q5, Q6, Q7 → Q4 (V3 = 10·Vt)**. Dans les trois, remplacer « la tension du capteur Vt = 0,01·θs (en volts, θs en °C), V3 = 10·Vt et le soustracteur donne V1 = Vc − V3 » par « la tension amplifiée du capteur V3 = 0,1·θs (en volts, θs en °C) et le soustracteur donne V1 = Vc − V3 ». `explanation` de Q5 : « V1 = 6 − 0,1·θs, donc θs = 10·(6 − V1). »

### M4 — État du transistor et du relais : la même question quatre fois
01 Q5, 09 Q1, 12 Q1 et 13 Q1 ont les quatre mêmes options ; trois ont la même clé. Le sujet 2018 contrôle (V) ne la pose pas.
- Garder **01 Q5** et **09 Q1** (−12 V, clé différente). Supprimer **12 Q1** (reste 5) et **13 Q1** (reste 4).

### M5 — Expression d'un pont et tableau de deux comparateurs : gabarits répétés
- **Pont** (07 Q4, 08 Q2, 10 Q1, plus 34-07 Q1 et 34-09 Q2) : garder 10 Q1. Supprimer **07 Q4** : Q5 exige la même relation (reste 4 questions).
- **08 Q2**, `difficulty` 2, à placer en troisième position. Après la description du pont : « A.L.I.2 signale la température maximale quand UT1, qui croît avec T, dépasse Uref1. On augmente R2. Que deviennent Uref1 et la température maximale signalée ? » Options : a « Uref1 plus petite, limite plus basse » · b « Uref1 plus grande, limite plus haute » · c « Uref1 plus petite, limite plus haute » · d « Uref1 plus grande, limite plus basse ». Clé **a**. `explanation` : « Uref1 = 12·R1/(R1 + R2) diminue quand R2 augmente. UT1 l'atteint donc à une température plus basse. »
- **Tableau à trois intervalles** (06 Q4, 08 Q4, 13 Q5) : garder 06 Q4 et 08 Q4 (qui demande en plus la conversion en température). Passer **13 Q5** en `ordering`, d'après la question 3.4 du sujet. Garder le contexte et la description des deux comparateurs, puis : « U2 monte de 9,9 V à 10,3 V, puis redescend à 9,9 V. Ordonne les événements. » Options : a « U4 revient de 12 V à 0 V » · b « U3 passe de 12 V à 0 V » · c « U3 revient de 0 V à 12 V » · d « U4 passe de 0 V à 12 V ». `order` : **b, d, a, c**. `explanation` : « En montée, U2 franchit 10 V (U3 tombe) puis 10,2 V (U4 monte). En descente, elle repasse par 10,2 V (U4 tombe) puis par 10 V (U3 remonte). »

### M6 — `09-examen-2015…`, Q2 et Q3 : même question, un mot changé (0,96)
Garder Q2. **Q3** reprend le paramètre k du sujet : après la description du potentiomètre, « La partie du potentiomètre située entre le curseur et la résistance du bas vaut k·R. Pour quelle valeur de k obtient-on Vc = 7 V ? » ; `answerKey.value` **0.75**, sans unité ; `explanation` : « Vc = 12 × (R + k·R)/(3·R) = 4·(1 + k). Pour 7 V, 1 + k = 1,75 et k = 0,75. »

## MINOR

- **m1 — Titres qui livrent une clé.** 06 : « soustraire puis comparer » (Q2, Q3) → « exploiter la tension des cellules ». 07 : « convertir, amplifier, comparer » (Q1) → « de l'image du courant au seuil de coupure ».
- **m2 — `07-examen-2014-controle…`, Q1** : appariement de mots (« reçoit le courant […] fournit une tension » / « Convertir un courant en tension »). Écrire : « CI1 : ie arrive sur e−, R0 en réaction, e+ à la masse. CI2 : une tension arrive sur e− par R1, R2 en réaction, e+ à la masse. CI3 : une tension sur chaque entrée, aucune réaction. » Dans Q2 et Q3 : « CI1 donne V0 = −R0·ie (R0 = 1 kΩ) ; CI2 reçoit V0 par R1 = 1 kΩ sur e−, avec R2 = 2 kΩ en réaction et e+ à la masse, et donne V1. »
- **m3 — `12-examen-2018…`, Q2** : gain 10 déjà calculé en 08 Q1 et 09 Q4, et U1 = 0,02·θ est donné ailleurs dans la mission. Poser l'inverse : « On mesure U1 = 6,3 V. Quelle est la température θ, en °C ? » ; clé **315** ; « Le gain vaut 1 + 9 = 10 : U0 = 0,63 V, puis θ = 0,63/0,002 = 315 °C. »
- **m4 — `11-examen-2017…`, Q5** refait Q4 à 23 V. Poser : « Quelle tension Vbat faut-il dépasser pour que les cinq LED soient allumées, en volts ? » ; clé **25** ; « H1 s'allume en dernier, quand V− dépasse V1 = 5 V : Vbat × 3/15 = 5 donne Vbat = 25 V. »
- **m5 — `02-boss.json`, Q1** rejoue le `::: verifie` : même rapport 0,2, même ±15 V, même 3 V. Prendre R1 = 6 kΩ et R2 = 9 kΩ ; clé **6** ; « Vh = Vsat × R1/(R1 + R2) = 15 × 6/15 = 6 V. »
- **m6 — `04-defi.json`, Q5** a les données de la mission 10 (±9 V, ±6 V, R1 = 2·R2). Prendre ±12 V et une oscillation entre −3 V et +3 V. Options : a « R1 vaut le triple de R2 » · b « R2 vaut le triple de R1 » · c « Quand la sortie vaut +12 V, le potentiel de e+ vaut +3 V » · d « Pendant la charge, Vc monte jusqu'à +12 V » · e inchangée. Clés **b, c, e**. « Vh = 12 × R1/(R1 + R2) = 3 donne R1/(R1 + R2) = 1/4, donc R2 = 3·R1. e+ suit alors ±3 V, et la charge s'arrête à 3 V, avant 12 V. »
- **m7 — `01-pratique.json`, Q2** rejoue le premier `::: verifie` (asymétrique 9 V, réponse 0). Prendre +12 V et la masse, Ve = 7 V, Vref = 6 V ; clé **12** ; « Vd = 7 − 6 = 1 V > 0 : la sortie prend la limite haute, +12 V. »
- **m8 — `cours.md` l. 201** : « symétriques par rapport à zéro » n'est vrai qu'en alimentation symétrique. Écrire « Avec une alimentation symétrique, les deux seuils sont **symétriques** par rapport à zéro. »
- **m9 — `cours.md` l. 374** : aucun sujet transcrit n'emploie CMCON. Écrire « En MikroPascal, le langage des sujets d'examen, la même configuration s'écrit : … ».
- **m10 — `04-defi.json`, Q6** reprend le piège du cours (mode 010 sans broche) : `difficulty` 2, en première position.

## Doublons et paires proches
- **Gardées** : 05 Q1/Q2, 08 Q4/Q5, 09 Q6/Q7, 10 Q3/Q4 et 12 Q5/Q6 sont des étapes différentes d'un même montage. 04 Q3 et 12 Q6 testent la même mémoire du cycle, l'une en exercice, l'autre en examen.
- **Variété** : avec M4 à M6, les quatorze missions des deux chapitres ne partagent plus que des calculs élémentaires.
- `physique-bac-techniques` : aucun recoupement (l'A.O.P. n'y sert qu'aux filtres). Les astables de `physique-bac-info` relèvent d'une autre section.

## Résultat par fichier
| Fichier | Questions | Clés fausses | À reprendre |
|---|---|---|---|
| quiz | 6 | 0 | — |
| 01 · 02 · 03 · 04 | 6 · 6 · 6 · 6 | 0 | 01 Q2 ; 02 Q1 ; 04 Q1, Q5, Q6 |
| 05 (2010 c) | 6 | 0 | Q6 |
| 06 (2012 p) | 5 | 0 | titre, Q2 |
| 07 (2014 c) | 5 | 0 | titre, Q1 à Q4 |
| 08 (2014 p) | 5 | 0 | Q2 |
| 09 (2015 c) | 7 | 0 | Q3, Q5 à Q7 |
| 10 (2016 c) | 5 | 0 | — |
| 11 (2017 p) | 5 | 0 | Q5 |
| 12 (2018 c) | 6 | 0 | Q1, Q2, Q5, Q6 (contexte partout) |
| 13 (2019 p) | 5 | 0 | Q1, Q5 |

## Contre-contrôle (2026-12-24, état du commit 7336cfed)
- **M1, M2, M4, M5, M6 : levés.** Plus de CTN dans le chapitre ; 5 V et 6 V de l'exemple recalculés. **M3 : levé** pour les quatre fuites citées.
- Questions réécrites, remplacées ou converties re-résolues clés masquées (01 Q2, 02 Q1, 04 Q1, Q2 et Q6, 05 Q6, 06 Q2, 07 Q1 à Q3, 08 Q3, 09 Q3 et Q5 à Q7, 12 Q1 à Q5, 13 Q4) : toutes conformes.
- **Nouveau constat MAJOR, oublié par mon audit : mission 12, Q4 donne la clé de Q3.** Q3 demande Us quand la plaque est très froide (clé +Vcc) ; Q4 écrit « La plaque chauffe, Us = +Vcc ». Dans Q4, remplacer la fin de l'énoncé par : « La plaque part de froid et chauffe. À quelle température Us change-t-elle d'état ? » Clé c (330 °C) et explication inchangées.
- **MINOR, mission 12 Q5, option d** : « car la température est sous 330 °C » souffle la clé de Q4. Écrire : « +Vcc, car U2 est sous le seuil haut ». Clé b inchangée.
- **MINOR, mission 07 Q4** : « CI3 la compare à V3 » donne une paire de Q1. Écrire : « et V3 est appliquée à l'autre entrée de CI3 ». Clé 180 inchangée.
- Missions 05 à 13 : 6, 5, 4, 5, 7, 5, 5, 5 et 4 questions ; hors choix simple 4, 3, 3, 4, 4, 4, 4, 2 et 3.
- **m4 : non posé.** Mission 11 Q5 demande toujours le nombre de LED à 23 V, comme Q4 à 24 V (paire la plus proche des quatre chapitres, 0,84). Clé 3 juste. Remplacer « La batterie est à 23 V. Combien de LED sont allumées ? » par la question de m4 (clé **25**, unité V, explication donnée en m4). Les autres MINOR sont posés.
- **Avant publication : corriger mission 12 Q4.** Le reste ne bloque pas.
