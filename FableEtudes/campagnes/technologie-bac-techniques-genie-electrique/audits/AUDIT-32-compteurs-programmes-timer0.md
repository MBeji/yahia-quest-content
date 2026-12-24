# Audit — `32-compteurs-programmes-timer0` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 et 06.
**44 questions re-résolues, clés masquées : 30 du chapitre et 14 d'examen. Une clé est incomplète (05 Q1, `multi`), les 43 autres sont confirmées.**
**1 BLOCKER · 3 MAJOR · 7 MINOR. Verdict : à corriger avant publication (B1, puis M1 à M3).**

`content:check`, `content:qa:strict`, `content:figures:check` et `lot-lint` : rien sur ce chapitre. Clé la plus longue : 0. Figures rendues et regardées. Programmes tracés à la main (et le GRAFCET de 2018 par script) ; **aucun n'a été compilé**.

## Points sensibles vérifiés

- **Ordre du test et du calcul du décompteur** : juste. `if (TMR0 == 30) TMR0 = 0;` avant `Nr = 29 - TMR0;` évite le 255 parasite. Le manuel (p.99) imprime l'ordre inverse, avec `Nr=29` dans le test ; le cours ne prétend pas le citer.
- **OPTION_REG** : 0xE8, 0xF8, 0xE7, 0xE6, 0xF3 et tous les distracteurs recalculés, conformes à la table PS2-PS0 du manuel (p.32-33). $E8 est imprimé dans les sujets 2018 et 2019.
- **Dec2Bcd** : imprimée au manuel p.99. **byteToStr sur 3 caractères, lcd_out(ligne, colonne, texte)** : sujet 2019. **`unsigned short`, `signed int`** : manuel p.99-100.
- **Équations d'étape de 2018** : tracées dans l'ordre du programme (X40, X41, X42, N, remise à zéro, MR). Le cycle 40 → 41 → 42 → 40 est correct et le compte s'arrête bien à 20. Appariement unique.
- **ADCON1** : les lignes 011X et 0110 du sujet se recouvrent. La clé $87 (PCFG = 0111) ne tombe que dans 011X : certaine. $86 n'est pas proposé, à ne pas ajouter.

## BLOCKER

### B1 — `05-examen-2018…`, Q1 : l'option e est juste aussi
« MR barré des deux circuits relié à X41 » : une seule des étapes 40, 41, 42 est active, donc X41 = 0 équivaut à X40 + X42 = 1. Ce câblage compte en 41 et remet à zéro en 40 et 42, exactement ce que demande le sujet. L'explication actuelle se contredit.
- option e : « MR barré des deux circuits relié au niveau 0 » ;
- dernière phrase de l'`explanation` : « MR barré maintenu à 0 garderait les compteurs à zéro. »

Clé a, b, c inchangée.

## MAJOR

### M1 — `cours.md`, dernier `verifie` : affirmation fausse
« Pourquoi le Timer0 seul ne conviendrait pas » pour 200 impulsions par kilomètre : 200 = 8 × 25. Avec DIV = 8 et une remise à zéro à TMR0 == 25, le Timer0 convient, par la méthode même de la notion « Dépasser 256 ».
- question : « Que modifier pour 200 impulsions par kilomètre, et pourquoi aucun réglage du prédiviseur ne suffit-il à lui seul ? »
- réponse : « Dans la routine, on teste **j == 200**. Le prédiviseur ne propose que des puissances de 2 : aucun réglage ne fait avancer TMR0 d'une unité tous les 200 fronts. »

La `propriete` et la question 03 Q3 restent justes.

### M2 — `cours.md` et `chapter.json` : valeurs « à la mise sous tension », à retirer
Trois faits ne figurent ni dans la fiche ni dans les sujets : /RBPU et INTEDG à 1 à la mise sous tension, front INT montant par défaut, RB0 en entrée par défaut.
- exemple « Construire OPTION_REG », point 1 : « **Bits 7 et 6** : /RBPU = 1 et INTEDG = 1, les valeurs des tableaux du manuel ; on n'utilise ici ni les résistances de rappel ni l'interruption INT. »
- programme par interruption : remplacer `TRISC = 0;` par `TRISC = 0;  TRISB = 0x01;      // RB0 en entrée` et ajouter la ligne `OPTION_REG = 0xFF;          // INTEDG = 1 : front montant` ;
- remplacer le paragraphe « Le front actif de INT… » par : « INTEDG = 1 choisit le front montant ; le bit 0 de TRISB à 1 met RB0 en entrée. Les autres bits d'OPTION_REG sont sans effet ici, car le Timer0 n'est pas utilisé. »
- `chapter.json`, `sources[1]` : retirer « valeur d'OPTION_REG à la mise sous tension, » et « fonctions MikroC Dec2Bcd et MikroPascal, » (sourcées).

Le chapitre 26 (`cours.md`, ligne 183) porte la même mention pour INTEDG.

### M3 — `quiz.json`, Q1 : « T1OSO » n'est dans aucune source
Et les fonctions accolées aux broches donnent la réponse (« T0CKI »). Options : a « RB0 » · b « RA4 » · c « RA0 » · d « RC0 ». Clé b.

## MINOR

- **m1 — récompenses** : `03-revision.json` porte 80/20 et `04-defi.json` 200/50. Mettre **75/15** et **300/60**, comme aux chapitres 26 à 31.
- **m2 — `cours.md`, compteur supérieur à 256** : RAZ est sur RA0, mais l'extrait ne règle pas ADCON1, que le programme du manuel configure (p.97). Remplacer `// …` par `ADCON1 = 0x86;   // RA0 en entrée logique (chapitre 26)`.
- **m3 — `quiz.json`, Q6** rejoue le `verifie` du multiplexage (centaines, 0b1011). Énoncé avec `0b0111` ; options « Les centaines », « Les dizaines », « Les unités », « Les milliers » ; clé **d** ; explication : « Dans 0b0111, seul le bit 3 (RC3) est à 0 : le transistor des milliers conduit, les trois autres restent bloqués. »
- **m4 — `06-examen-2019…`, Q7** donne « FDF vaut 47 », la réponse de Q3. Écrire « FDF vaut 38 » ; `value` **137** ; explication « NFTF = 38 + 99 = 137 ».
- **m5 — `cours.md`, figure « Le prédiviseur regroupe… »** : « impulsions » touche le cadre ÷ DIV. `<text x="68" y="20"` → `<text x="62" y="50"`. Rendu vérifié.
- **m6 — `01-pratique.json`, Q5** : d et e sont les contraires de c et b, la clé se lit par paires. d « PSA = 0 dans OPTION_REG » ; e « RB4 à RB7 configurées en sorties ». Énoncé : « compter chaque passage, sans prédivision ». Fin de l'explication : « PSA = 0 activerait la prédivision, et RB4 à RB7 ne servent pas. »
- **m7 — `06-examen-2019…`** : le long préambule (FNF, FDF, FTF, LCD) est répété dans Q2 et Q5 où il ne sert pas. Garder « Unité de fabrication de fûts (bac 2019, principale), PIC16F876A, MikroPascal. »

## Fidélité et doublons

Données des deux missions conformes aux transcriptions ; `then begin … end` ajouté autour du bloc `if tmr0 < 100` (omission du sujet) : correct. Aucun doublon avec les chapitres 26 à 31 ni avec `physique-bac-techniques`. Les deux missions ont des tâches distinctes.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **B1 : levé.** Mission 05 Q1 : MR barré à 0 maintient à zéro, e est fausse ; clé a, b, c.
- **M1 : levé.** Le `verifie` ne dit plus que le Timer0 ne convient pas. **M2 : levé.** « Mise sous tension » retiré ; TRISB et OPTION_REG sont écrits dans le programme ; /RBPU = 1 et INTEDG = 1 figurent bien au tableau du manuel. **M3 : levé.** Quiz Q1 : clé b, options RB0, RA4, RA0, RC0.
- 01 Q5, 06 Q2, Q5 et Q7, quiz Q6 re-résolus : a, b, c ; 255 ; b ; 137 ; d. Confirmés. Rien à corriger.
