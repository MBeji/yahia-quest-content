# Audit — `28-convertisseur-analogique-numerique` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 07.
**52 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 3 MAJOR · 10 MINOR. Verdict : publiable après les 3 MAJOR.**

## Points sensibles vérifiés

- **Conversions et tolérances** recalculées par script : 204, 286, 409, 511, 695, 716 ; 3,998 → 4,00 V ; 83,96 → 84,0 ; 39,96 → 40,0 ; 444 (N = 443 donne 30,99 °C). La valeur non arrondie reste dans la tolérance partout.
- **ADFM, ADRESH/ADRESL** : 695, 613, 786, 328, 32704 et la figure sont justes. La ligne fausse du manuel (440 à 3,4 V) n'est pas reprise.
- **Canaux** : AN4 = RA5, AN5 à AN7 = RE0 à RE2, cinq canaux sur le 16F876A : justes.
- **Dépassements d'entiers** : rien de faux. Mission 06 : `Uc` et `Ue` sont des `real` dans le sujet. Mission 07 : `Tension` est un `word`, et 77 × 500 = 38 500 tient sur 16 bits. Cours : 30 × 1023 = 30 690 aussi.
- **Fidélité** : données des trois missions conformes aux transcriptions ; `Tcd + Tcu*16` (unités en haut) est bien l'ordre du sujet 2015 contrôle.
- **EXCLU** : ni quantum, ni ADCON0, ni temps de conversion. `$8E` (hors des codes du manuel) est expliqué dans l'énoncé, ce qui convient.
- Sept figures rendues et regardées : valeurs, échelles et bits justes.
- `content:tranche` : clé strictement la plus longue 0 %. `content:qa` : aucun avertissement sur ce chapitre.

## La mission 05 (2015 principale, question 3) a-t-elle sa place ici ? Oui, la garder

Elle ne lit pas le C.A.N, mais son cœur est l'afficheur LCD (Q2, Q4, Q8) et `ADCON1 := $87` (Q1). Parmi tous les cours de la matière déjà écrits, seul le 28 enseigne le LCD ; les chapitres 26 et 27 emploient ADCON1 sans l'expliquer. La placer plus tôt testerait donc des notions non vues. Q3, Q5, Q6 et Q7 (TRIS, `sbit`, compteur borné) sont des acquis du chapitre 26 ou de la logique de programme. Le titre annonce honnêtement « ports, afficheur LCD et boutons ». Seul manque : `bytetostr` (m1).

## MAJOR

### M1 — `07-examen-2016…`, Q7 donne la clé de Q6
Q7 écrit « La température entière vaut 37 °C » ; Q6 demande cette même valeur (37). Les deux se tirent au hasard dans le donjon.
- Q7 `prompt` : remplacer « 37 °C » par « 42 °C » ; `answerKey.value` : **66** ;
- `explanation` : « Dec2Bcd(42) rend $42 : 0100 dans les 4 bits hauts et 0010 dans les 4 bits bas. En décimal, 4 × 16 + 2 = 66, et non 42. »

### M2 — `07-examen-2016…`, Q3 double `06-examen-2015-controle…`, Q1
Mêmes quatre options ($FF, $0F, $00, $F0), même clé, même raisonnement. Et la vraie question du sujet (compléter `adcon1`) n'est pas posée : Q4 en donne la réponse. Deux gestes à faire ensemble.
- **Q3**, `difficulty` 2. `prompt` : garder la première phrase commune, puis « Le document constructeur donne pour ADCON1 : bit 7 (ADFM) à 1, résultat justifié à droite ; bits 3 à 0 à 0000, AN0 à AN4 analogiques ; 011x, toutes numériques ; 1110, seule AN0 analogique. Les bits 6 à 4 restent à 0. On veut RA0/AN0 seule en analogique et un résultat justifié à droite. Quelle instruction convient ? »
  Options : a « adcon1 := $0E; » · b « adcon1 := $80; » · c « adcon1 := $86; » · d « adcon1 := $8E; ». Clé **d**.
  `explanation` : « ADFM = 1 et PCFG = 1110 donnent 1000 1110, soit $8E. $0E justifierait à gauche, $80 laisserait les cinq entrées en analogique et $86 rendrait tout le port numérique. »
- **Q4** : supprimer « La ligne adcon1 := $8E; ne garde que RA0 en analogique, résultat justifié à droite. » (voir aussi m2).

### M3 — `04-defi.json`, Q5 rejoue l'exemple et la figure du cours
Le cours écrit le texte de 25 en colonne 3 et dit que le premier chiffre tombe en colonne 7. La question prend 75 en colonne 3 : même réponse, 7.
- `prompt` : `lcd_out(2, 5, txt);` et « Pour N = 640, en quelle colonne apparaît le chiffre 6 ? » ; `answerKey.value` : **8** ;
- `explanation` : « Le texte de 640 est « 3 espaces puis 640 ». Il commence en colonne 5 : les espaces occupent les colonnes 5 à 7, le 6 tombe en colonne 8. »

## MINOR

- **m1 — `cours.md`, section LCD** : `bytetostr` (mission 05, Q8) n'est pas enseigné. Ajouter après la phrase sur `IntToStr` : « Pour un octet, `ByteToStr(C, txt)` fait de même sur **3 caractères** : 5 devient deux espaces puis 5. » (`txt` : `char txt[4];` en MikroC, `string[3]` en MikroPascal.)
- **m2 — `07-examen-2016…`, Q4** : la formule est donnée puis recopiée, donc rien à résoudre en d2. Remplacer « Le mot N lu sur 10 bits vérifie Température = N × 500/1023, et Tension := adc_read(0); . » par « Le programme lit Tension := adc_read(0); (de 0 à 1023). La température est proportionnelle à ce mot et vaudrait 500 °C pour 1023. » `explanation` : « Le coefficient est la plage divisée par le plus grand mot : 500/1023, donc (Tension*500)/1023. Le rapport inversé n'a pas de sens, et (Tension*5)/1023 donne la tension en volts. »
- **m3 — `07-examen-2016…`, Q5** : « BCD » figure dans l'énoncé (`Dec2Bcd`) et dans la seule clé. Option d : « Envoyer la température en BCD au capteur LM35 ».
- **m4 — `03-revision.json`, Q5** : même plage 60/1023 et mêmes erreurs que la mission 06, Q4. Passer à « de 5 °C (N = 0) à 45 °C (N = 1023) » ; options : a `(45.0 / 1023.0) * N + 5` · b `(40.0 / 1023.0) * N - 5` · c `(1023.0 / 40.0) * N + 5` · d `(40.0 / 1023.0) * N + 5` (forme complète `Tc = …;`, clé d). `explanation` : « b est la valeur pour N = 0, soit 5, et a est la plage divisée par 1023 : (45 − 5)/1023, que le code écrit 40.0 / 1023.0. Avec 45 au numérateur, on atteindrait 50 °C ; le rapport inversé donne des valeurs énormes. »
- **m5 — `05-examen-2015-principale…`, Q4** : deux libellés « Direction » pour deux TRISB, l'association se coupe en deux paires. Remplacer l1 par « LCD_D6_Direction » et r1 par « TRISB4_bit » (autre blanc du sujet). Début de l'`explanation` : « D4 est sur RB2, D6 sur RB4. »
- **m6 — `05-examen-2015-principale…`, Q5** : l'énoncé donne « Menu (RA2) », simple lecture : `difficulty` 1, et la placer en 3e position.
- **m7 — `04-defi.json`, Q4** : la ligne « unsigned int N, déclaré avant main ; » coupe le code. L'ôter du bloc et écrire avant : « N est déclaré en unsigned int avant main. »
- **m8 — `chapter.json`, `sources[]`** : deux entrées disent « notions seulement, sans reprise de données » pour 2015 contrôle et 2016 principale, dont les données sont reprises en missions 06 et 07. Les supprimer : la 4e entrée couvre les trois sessions.
- **m9 — Figure 1** : « Convertir / traiter, agir » flotte sous la première case, sans lien. Retirer ces deux `<text>` (x = 53, y = 112 et 126).
- **m10 — Longueur** : 374 lignes de cours pour un repère de 240 (le chapitre 27 en a 383). Sept notions, sous la limite de 8 : rien à couper d'urgence.

## Doublons
Dans la matière : M2, M3, m4. TRISC de la mission 05 (58) et de la mission 06 (244) : même tâche, mais deux blancs officiels et deux câblages ; à garder. Aucun recoupement avec `physique-bac-techniques`.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **M1 : levé.** Mission 07 Q7 : 42 → $42 = 66. **M2 : levé.** Q3 : 1000 1110 = $8E, clé d ; Q4 ne donne plus $8E. **M3 : levé.** Défi Q5 : colonne 8.
- Mission 05, association LCD (aujourd'hui Q5) : clé confirmée, noms présents dans le sujet 2015. Révision Q5, défi Q4, mission 05 Q3, mission 07 Q4 à Q6 : clés confirmées.
- `ByteToStr` : `char ktxt[4]` est au manuel (p. 232), `string[3]` au sujet 2015. Sourcé.
- **Nouveau constat, oublié par l'audit : la mission 07 n'a que 2 questions sur 7 hors choix simple** (règle : un tiers ; classée MAJOR au rapport 31). Correction : Q3 en `numeric`, même énoncé, fin remplacée par « Quelle valeur, en décimal, écrit-on dans ADCON1 ? » ; `value` 142. `explanation` : « ADFM = 1 et PCFG = 1110 donnent 1000 1110, soit $8E = 142. »
