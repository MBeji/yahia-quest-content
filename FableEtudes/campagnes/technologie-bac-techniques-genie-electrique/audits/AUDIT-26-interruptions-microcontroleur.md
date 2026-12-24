# Audit — `26-interruptions-microcontroleur` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04 ; aucune mission (conforme au routage).
**30 questions re-résolues, 0 clé fausse. 0 BLOCKER · 1 MAJOR · 8 MINOR. Verdict : publiable après la correction M1.**

Limite : le type et le champ `answerKey` des questions numériques, multi, d'association et d'ordre étaient visibles à la première
lecture ; seuls les QCM ont été résolus sans voir la clé. Les autres ont été re-dérivées, pas résolues à l'aveugle.

## Points sensibles vérifiés

- **Table MikroC ↔ MikroPascal** : les 10 lignes sont justes. `byte`, `:=`, `=`, `begin … end`, `$FF`, `while true do`,
  `PortB.0`, `procedure` sont attestés dans les transcriptions officielles. `PortB.B0` n'y apparaît jamais (voir m6) ;
  `procedure interrupt;` vient du langage, ce que `sources[]` dit.
- **INTCON** : ordre des 8 bits conforme à la fiche ; 0x90, 0x88, 0x98 justes. Pendant la routine INT : 0001 0010 = **0x12**, juste
  (GIE à 0 par le matériel, INTF à 1). Cas RBI du boss (0x98 → 0001 1001) et du défi (0000 1001) justes.
- **INTEDG** : bit 6 d'OPTION_REG, 0 descendant, 1 montant, 1 à la mise sous tension : juste.
- Programme du cours tracé : conforme au programme 1 du manuel, commentaires `/* */` parasites retirés.
- Figures (6 dans le cours, 2 dans les questions) rendues et regardées : fronts, portes, broches et légendes justes.
- `content:tranche` : clé strictement la plus longue 0 %, positions équilibrées. Rien d'EXCLU ; MikroPascal, absent du manuel, est
  introduit par le brief et sourcé.

## MAJOR

### M1 — `03-revision.json`, Q4 : rejoue l'exemple résolu
Le détecteur « à 1 au repos, passe à 0 à l'intrusion » est mot pour mot celui de l'exemple « Choisir le front », avec la même réponse.
La clé (`b`) reste juste avec l'énoncé suivant ; options inchangées.
- `prompt` : « La sortie d'un détecteur relié à RB0 reste à 1 pendant toute la présence de l'intrus et vaut 0 le reste du temps. On veut que l'interruption parte au moment où l'intrus s'en va. Quelle instruction convient ? »
- `explanation` : « Le départ de l'intrus fait passer RB0 de 1 à 0 : c'est un front descendant, choisi par INTEDG = 0. Avec 1, la routine partirait dès l'arrivée ; INTF = 0 ne choisit aucun front et TRISB.B0 = 0 mettrait RB0 en sortie. »

## MINOR

- **m1 — `04-defi.json`, Q3.** « Aucune ligne du programme n'a remis GIE à 0 » n'exclut pas un GIE jamais mis à 1 : on lirait alors aussi 0000 1001 dans le programme principal. `prompt` : « Au début de main, le programme écrit INTCON = 0x88;. Plus tard, des témoins recopient INTCON et affichent 0000 1001, sans qu'aucune ligne du programme ait remis GIE à 0. Que se passe-t-il à cet instant ? »
- **m2 — `02-boss.json`, Q4.** `Delay_ms` n'est pas enseigné. Écrire « contient Delay_ms(4000); (attente de 4 s) à chaque tour de boucle ».
- **m3 — `quiz.json`, Q1.** Clé strictement la plus courte (57 caractères contre 61, 61 et 64). Option c : « Il reprend le programme principal au point où il s'était arrêté » (63, toujours moins que d).
- **m4 — `cours.md`, figure « Déroulement ».** L'étiquette rouge « évènement » touche la boîte « Instruction 1 » et semble s'y rattacher, alors que l'évènement survient pendant l'instruction n. La déplacer sous la flèche rouge, à hauteur de la boîte « Instruction n ».
- **m5 — `cours.md`, section RBI.** Sur le circuit réel, effacer RBIF ne tient que si PORTB a été relu depuis le changement. Le programme le fait déjà, car `voyant_flash = !voyant_flash` lit PORTB. Ajout facultatif après l'exemple « Préparer les quatre zones » : « Sur le circuit réel, la routine doit aussi lire PORTB avant d'effacer RBIF ; ici, l'inversion du voyant s'en charge. » (règle au-delà du manuel, à ajouter à `sources[]`).
- **m6 — `cours.md`, table.** Dernière forme « `PORTB.0` ou `PortB.B0` » : les sujets n'emploient que la première. Écrire « `PORTB.0` (sujets d'examen) ou `PORTB.B0` ».
- **m7 — `cours.md`, table.** Il manque le piège de syntaxe utile aux missions : ajouter sous la table « En MikroPascal, on ne met pas de `;` juste avant `else`. »
- **m8 — `!` et `~`.** Ce chapitre inverse un voyant avec `!` (comme le manuel), le 27 avec `~`. Correction côté 27 (voir son rapport, m1).

## Doublons
Aucun avec 27, 28, 29, 31 ni `physique-bac-techniques` : T0IF n'est ici qu'une source citée.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **M1 : levé.** Révision Q4 re-résolue à l'aveugle : clé b (INTEDG = 0), unique, plus de reprise de l'exemple.
- Questions réécrites re-résolues (02 Q4, 04 Q2 avec sa figure, 04 Q3, quiz Q1) : clés confirmées. m1 à m7 posés.
- **Non levé, règle de source : trois faits sans page, sujet ni énoncé, à retirer.** Le premier vient de l'ajout « facultatif » m5 de ce rapport : ne pas le garder.
  1. `cours.md`, l. 208 : supprimer « Sur le circuit réel, la routine doit aussi lire PORTB avant d'effacer RBIF ; ici, l'inversion du voyant s'en charge. »
  2. `cours.md`, l. 270 : remplacer « INTF et INTE valent encore 1 et le microcontrôleur remet GIE à 1 de lui-même : la routine » par « INTF et INTE valent encore 1 : la routine ». La conséquence, elle, s'appuie sur le manuel p. 17 (sans l'instruction ③, le programme principal n'est pas repris).
  3. `cours.md`, l. 37 : écrire « | Désigner le bit 0 du port B | `PORTB.B0` | `PORTB.0` | ». `PORTB.F0` n'est nulle part ; `PORTB.B0` n'est attesté qu'en MikroC.
  - `chapter.json`, 2e source : « Règle au-delà du résumé du manuel : GIE à 0 pendant la routine, déduit de sa remise à 1 en fin de routine (p. 23) ».
- « À la mise sous tension » (INTEDG) : bien retiré partout.
