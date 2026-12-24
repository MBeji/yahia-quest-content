# Audit — `27-timer0-temporisation` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04 ; aucune mission (conforme au routage).
**30 questions re-résolues : 29 clés justes, 1 clé d'ordre non unique. 1 BLOCKER · 3 MAJOR · 9 MINOR. Verdict : à corriger avant publication.**

Limite : le type et le champ `answerKey` des questions numériques, multi, d'association et d'ordre étaient visibles à la première
lecture ; seuls les QCM ont été résolus sans voir la clé. Les autres ont été re-dérivées, pas résolues à l'aveugle.

## Points sensibles vérifiés

- **OPTION_REG** : ordre des bits, sens de T0CS, T0SE, PSA, table PS2-PS0 et 0x08 pour DIV = 1 conformes à la fiche.
- **Durées et arrondis** recalculés : 7,63 → 8 (0,524 s) ; 457,8 → 458 (30,015 s) ; 45,8 → 46 ; 15,3 → 16 ; 488,3 → 489 ; 2 s → 31 ou 123.
- **Types** : `char` 0 à 255 (non signé en MikroC), `unsigned int` pour 458 et 489 : justes. Aucun débordement dans le programme du cours.
- **Programme** tracé : 57e inversion à j = 456, voyant allumé, arrêt à j = 458. Il corrige les oublis du programme 3 du manuel (i, j et T0IF au désarmement).
- Rien d'EXCLU : ni préchargement, ni interruption T0IE, ni Timer1/2.
- Figures (5) rendues et regardées : multiplexeurs, bits et légendes justes ; deux retouches en MINOR.
- `content:tranche` : clé strictement la plus longue 0 %.

## BLOCKER

### B1 — `03-revision.json`, Q6 : deux ordres défendables
« Écrire OPTION_REG » et « Mettre TMR0, T0IF et le compteur à 0 » sont permutables : les programmes 1 et 3 du manuel écrivent `TMR0=0` **avant** `option_reg`. Un élève qui suit le manuel est compté faux. Fusionner les deux étapes :
- supprimer l'item `b` ; item `d` : « Écrire OPTION_REG et mettre TMR0, T0IF et le compteur à 0 » ;
- `answerKey.order` : `["d", "a", "c", "e"]` ;
- `explanation` : « On règle le Timer0 et on part de valeurs nulles, puis on attend le débordement ; on efface T0IF et on compte, et on n'agit qu'une fois la consigne N atteinte. »

## MAJOR

### M1 — `04-defi.json`, Q5 : rejoue un `::: verifie`
2 s, 4 MHz, DIV = 256 : le `verifie` de « Choisir le prédiviseur » donne déjà N = 31 et 2,032 s. Passer à 4 s :
- `prompt` : remplacer « au moins 2 s » par « au moins 4 s » et « dépasse-t-elle 2 s » par « dépasse-t-elle 4 s » ;
- `answerKey.value` : **63.2** (tolérance 0.1) ;
- `explanation` : « Tc = 65,536 ms ; 4 000 / 65,536 ≈ 61,04, donc 62 débordements : 62 × 65,536 = 4 063,232 ms. L'écart vaut ≈ 63,2 ms. »

### M2 — `02-boss.json`, Q1 : rejoue le piège « Déclarer j en char »
Même variable, même 458, même conclusion ; la clé est aussi l'option la plus courte. Le piège reste testé au défi Q6. Remplacer :
- `prompt` : « Fosc = 4 MHz et TMR0 part de 0. Le programme compte des débordements entiers, arrondis au-dessus. Pour laquelle de ces temporisations un compteur déclaré en char ne suffit-il pas ? »
- options : a « 8 s avec DIV = 128 » · b « 1 s avec DIV = 32 » · c « 5 s avec DIV = 64 » · d « 16 s avec DIV = 256 » ; clé **c** ; `difficulty` 3 ;
- `explanation` : « Avec DIV = 64, Tc = 16,384 ms : 5 s demandent 306 débordements, au-delà de 255. Les autres demandent 245 (8 s), 123 (1 s) et 245 (16 s) débordements. La durée la plus longue n'est pas celle qui compte le plus de cycles. »

### M3 — `02-boss.json`, Q5 : rappel classé difficulté 3
La réponse est écrite telle quelle dans le piège « Ne pas effacer T0IF » et dans la figure. Rendre la question calculatoire :
- `prompt` : « Fosc = 4 MHz, DIV = 256. TMR0, T0IF et i partent de 0. Un tour de boucle dure 20 µs (valeur d'illustration). Le programme ajoute 1 à i à chaque test vrai de T0IF, agit quand i = 8, mais n'efface jamais T0IF. Au bout de combien de temps agit-il ? »
- options : a « Environ 65,7 ms » · b « Environ 524 ms » · c « Environ 0,16 ms » · d « Environ 459 ms » ; clé **a** ;
- `explanation` : « Le premier débordement arrive à 65,536 ms. T0IF restant à 1, i gagne ensuite 1 à chaque tour : les 7 tours suivants ne prennent que 0,14 ms, soit ≈ 65,7 ms en tout. 524 ms serait la durée correcte, avec 8 cycles entiers. »

## MINOR

- **m1 — `~` et `!`.** Le cours et `03-revision` Q4 inversent le voyant avec `~`, jamais expliqué ; le chapitre 26 et le manuel emploient `!`. Écrire `!mode_veille` partout (programme du cours, options c et d de Q4, explication).
- **m2 — `03-revision.json`, Q4.** L'explication suppose T0IF « effacé juste avant », absent de l'énoncé. Ajouter au prompt : « Le programme vient d'effacer T0IF. »
- **m3 — `02-boss.json`, Q4.** Même résultat (2,1 s) que le `verifie` du programme. Prendre 48 débordements ; options a « Environ 1,57 s », b « Environ 6,3 s », c « Environ 0,79 s », d « Environ 3,1 s » (clé d). Explication : 48 × 32,768 ms ≈ 1,57 s, période ≈ 3,1 s.
- **m4 — PS = 101 / DIV = 64 quatre fois** (quiz Q4, révision Q2 et Q5, défi Q1) ; révision Q5 livre « 0x05 → 64 », qui est la fin du défi Q1. Quiz Q4 : PS = 110, réponse **128** (adapter l'explication). Révision Q5, l3 : `0x06`, et r2 : « DIV = 128 » (adapter l'explication).
- **m5 — `cours.md`, exemple « La séquence qui revient à chaque cycle ».** « if (INTCON.T0IF == 1) ; tant que… » se lit comme un `if` suivi d'un point-virgule, une vraie faute en C. Mettre le code entre accents graves et remplacer « ; » par « : ». Même traitement pour « INTCON.T0IF = 0 ; ».
- **m6 — `cours.md`, table OPTION_REG.** « Les bits 7 et 6 … on les laisse ici à 0 » : écrire 0x07 met aussi INTEDG à 0, donc le front descendant pour RB0. Ajouter : « Dans un programme qui utilise aussi l'interruption INT, le bit 6 se choisit (chapitre 26). »
- **m7 — `cours.md`, introduction.** « on ne fait que **lire** un indicateur » : le programme l'efface aussi. Écrire « on ne fait que tester et effacer un indicateur ».
- **m8 — Figures.** « Effacé / non effacé » : les deux cycles n'ont pas la même longueur (80 et 110 unités) alors que Tc est constant ; placer le 2e débordement à x = 250. « TMR0 grimpe » : l'étiquette « temps » est traversée par le pointillé du 3e débordement ; la décaler.
- **m9 — Renvoi au chapitre 32** (cours et résumé) : prévu au routage, pas encore présent dans l'arbre. À vérifier avant de publier 27 seul.

## Doublons
Aucune tâche commune avec 26, 28, 29, 31 ni `physique-bac-techniques`. Seule divergence avec 26 : `~` contre `!` (m1).

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **B1 : levé.** Révision Q6 : ordre d, a, c, e, unique.
- **M1 : levé.** Défi Q5 : 62 × 65,536 − 4 000 = 63,232, clé 63,2. **M2 : levé.** Boss Q2 (ex-Q1) : 245, 123, 306, 245 débordements, clé c. **M3 : levé.** Boss Q5 : 65,536 + 7 × 0,02 ≈ 65,7 ms, clé a.
- Autres questions réécrites (02 Q4, 03 Q4 et Q5, quiz Q4) : clés confirmées. Figures 1 et 4 regardées : justes.
- **Règle de source, reste à poser.** Le manuel emploie `char` pour i et un « entier non signé » pour j (458), mais n'imprime pas l'étendue des types, dont dépendent trois questions. La donner dans l'énoncé :
  1. `02-boss.json`, Q2 : « un compteur déclaré en char (0 à 255) ne suffit-il pas ? »
  2. `04-defi.json`, l. 76 : « Le compteur de débordements est déclaré en char (0 à 255). »
  3. `04-defi.json`, l. 146 : « Le compteur j est déclaré en char (0 à 255) » (association, r2).
  4. `cours.md`, l. 262 : retirer « (0 à 65 535) » ; `chapter.json`, 2e source : retirer « et unsigned int sur 16 bits ».
