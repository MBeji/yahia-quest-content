# Audit — `29-additionneur-soustracteur-comparateur` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, mission 05.
**35 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 4 MAJOR · 4 MINOR. Verdict : publiable après les 4 MAJOR.**

## Points sensibles vérifiés

- **Correction BCD** : CR = C4 + S3 · (S2 + S1), ajout de 0110, CR (et non la retenue du second circuit) comme retenue décimale : justes, y compris pour 16 à 19.
- **Complément à 2** : 35, −35 (1101 1101), 218, −26, 236 justes ; domaine −128 à +127 et opérandes de 0 à 127 bien annoncés.
- **Cascade du 7485** : étage faible A=B à Vcc, A>B et A<B à la masse, conforme au manuel (p.75). Défi Q2 vérifié sur les 65 536 couples : seule l'égalité des deux mots est fausse.
- **4585** : « à câbler d'après sa propre fiche » est la bonne prudence, aucun niveau n'est affirmé.
- **Programmes** : `Nt = Na; Nt = Nt + Nc;` évite la perte de retenue ; comparaison en `char` non signé cohérente avec le défi Q6.
- **Brochage** du 74283 conforme à la fiche. Rien d'EXCLU.
- **Mission 05** : données, équation et niveaux conformes au sujet 2019 ; les mots des dizaines viennent de la figure 8 du sujet.
- Cinq figures du cours et trois de la mission rendues et regardées : seul défaut, M2.
- `content:tranche` : clé strictement la plus longue 0 %. `content:qa` : aucun avertissement sur ce chapitre.

## MAJOR

### M1 — `cours.md`, table du 7485 à mots égaux incomplète, et règle en absolu
Le cours dit que le circuit « active **une** sortie ». Le manuel (p.62, lignes 2 et 4) fait relever deux cas où c'est faux, absents du cours. À mots égaux avec A=B à 0 :
- définition : « … compare les mots A et B de 4 bits et, **en câblage normal**, active une sortie : … » ;
- table, deux lignes à ajouter : `| A = B | A>B et A<B à 1, A=B à 0 | aucune |` et `| A = B | les trois à 0 | QA>B et QA<B |` ;
- sous la table : « Les deux dernières lignes sont des câblages anormaux : on les reconnaît à zéro ou deux sorties actives. » ;
- `resume.md`, puce 7485 : ajouter « QA=B exige l'entrée A=B à 1. »

### M2 — `05-examen-2019…`, figure de Q2, Q4 et Q5 : les quatre sorties sont court-circuitées
Les fils S11 à S14 aboutissent à un même trait horizontal, avec un point de connexion sur chacun : lu comme un schéma, S11 = S12 = S13 = S14. De plus « CR1out » recouvre la porte OU et un fil traverse « B2, B3 ». Dans les **trois** SVG (identiques) :
- supprimer la polyligne `100 222 180 222` et les trois cercles `cy="222"` (x = 100, 128, 154) ;
- prolonger les fils jusqu'au second circuit : `100 88 100 270` → `100 88 100 250` ; `128 121 128 222` → `128 121 128 250` ; `154 135 154 222` → `154 135 154 250` ; `180 166 180 222` → `180 166 180 250` ;
- supprimer le texte « A = S11…S14 » (x = 106, y = 240) ; remplacer « C0 à la masse » par « A = S11…S14, C0 = 0 » ;
- « CR1out » : x = 230, y = 224 ; « B2, B3 = CR1out » et « B1, B4 à la masse » : x = 231.

Correctif rendu en image : quatre fils séparés, aucun texte recouvert.

### M3 — `01-pratique.json`, Q5 rejoue un exemple du cours
7 + 8 : l'exemple « 58 + 67 » dit déjà « 8 + 7 = 15, donc le premier 4560 donne 5 et CO = 1 ».
- `prompt` : « les chiffres BCD 9 et 3 » ; `answerKey.value` : **2** ;
- `explanation` : « 9 + 3 = 12 : la retenue décimale CO vaut 1 et le chiffre des unités est 2. Un additionneur binaire donnerait 12, qui n'est pas un chiffre. »

### M4 — `02-boss.json`, Q6 rejoue le dernier `::: verifie`
« Les LED gardent leur dernier état quand EV passe à 0 » est la réponse écrite dans le cours. Faire tracer une séquence :
- fin du `prompt`, à partir de « Avec EV = 1 » : « Avec EV = 1, Nr = 40 et Nm = 55. EV passe à 0 et Nr devient 90. EV repasse à 1, puis revient à 0, et Nm devient 120. Quel est l'état final des LED ? »
- options : a « H1 est la seule allumée » · b « H2 est la seule allumée » · c « H3 est la seule allumée » · d « Les trois LED sont éteintes » ; clé **a** ;
- `explanation` : « D'abord 40 < 55 allume H3. Quand EV repasse à 1, la comparaison reprend avec 90 > 55 : H1 seule. EV revenu à 0, plus aucune ligne ne modifie les LED, et le passage de Nm à 120 n'est pas pris en compte. »

## MINOR

- **m1 — `03-revision.json`** : `xpReward` 80 ; tous les exercices de révision de la matière sauf deux portent 75. Mettre **75**.
- **m2 — `04-defi.json`, Q4, option d** : « C0 laissée à Vcc » est le câblage normal, pas un défaut ; elle s'élimine à vue. Remplacer par « L'inverseur du bit b1 de B est court-circuité ». Fin de l'`explanation` : « Sans l'inverseur de b0, on trouverait 56 ; sans celui de b1, 53 ; la retenue entre les étages est ici nulle. »
- **m3 — `cours.md`, section du 7485** : brochage absent, alors que le manuel le fait compléter (p.62). Ajouter : « Broches : A0 à A3 en 10, 12, 13, 15 ; B0 à B3 en 9, 11, 14, 1 ; entrées de cascade A<B 2, A=B 3, A>B 4 ; sorties QA<B 7, QA=B 6, QA>B 5. »
- **m4 — `05-examen-2019…`, Q1** : le sujet (2.2 a) ne demande que les mots des unités ; les dizaines sont un ajout exact, à signaler dans l'`explanation` : « (Le sujet ne demandait que les unités.) »

## Doublons
Dans le chapitre : M3, M4. Chapitre 30 : la soustraction par l'U.A.L. reprend le « + 1 » du complément à 2, sur un autre circuit. Chapitre 31, mission 2013 : deux 7485 en cascade, autre système. Aucun recoupement avec `physique-bac-techniques`.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **M1 : levé.** Table du 7485 complétée, « en câblage normal », résumé corrigé. **M2 : levé.** Figure rendue et regardée : les quatre sorties sont séparées, identique dans Q2, Q4 et Q5.
- **M3 : levé.** Pratique Q5 : 9 + 3 = 12, chiffre 2. **M4 : levé.** Boss Q6 : H1 seule, clé a.
- Mission 05 Q2, Q4, Q5 et défi Q4 re-résolus : b, 6, d, c. Confirmés. m1 à m4 posés.
- Sources : 4008 retiré, 4585 rattaché au dossier 2014 principale, brochage du 7485 conforme au manuel. Rien à corriger.
