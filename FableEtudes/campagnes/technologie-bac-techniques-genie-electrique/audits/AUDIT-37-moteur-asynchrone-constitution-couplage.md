# Audit — `37-moteur-asynchrone-constitution-couplage` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 09.
**57 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 3 MAJOR · 4 MINOR. Verdict : publiable après les 3 MAJOR.**

## Points sensibles vérifiés

- **Couplage** : déduit chaque fois de la plus petite tension de la plaque et du réseau, simple ou composé dit. Triangle pour 2009 (380/660 sur 220/380), étoile pour les quatre autres sujets.
- **ns, p, glissement** : justes. ns = f/p en tr/s, facteur 60 dit. 720 → 750 (p = 4) ; 1400, 1428 et 1440 → 1500 (p = 2).
- **Bornes** : W2, U2, V2 en bas, barrettes U1-W2, V1-U2, W1-V2 (p.199). L'erreur du manuel p.202 n'est pas reprise. Mission 05 : Z, X, Y comme dans le sujet.
- **Tolérances** : √3 ≈ 1,73 passe partout.
- **Données des missions** : conformes aux cinq transcriptions.
- **Figures** : toutes rendues ; permutation L2-L3 et barrettes justes.
- **Décalage des trois fils** : absent du manuel mais déductible (deux permutations de suite, p.198) ; gardé, voir m1.
- **EXCLU** : rotor bobiné absent. La cage est décrite, voir M3.
- **Doublons** : aucun avec `physique-bac-techniques`.
- **Formes** : clé strictement la plus longue 0 %. Chaque mission a quatre questions ou plus et un tiers au moins hors choix simple. Sept notions. `content:check` et `content:figures:check` verts.

## MAJOR

### M1 — Missions 05 à 09 : même gabarit
| | 05 | 06 | 07 | 08 | 09 |
| --- | --- | --- | --- | --- | --- |
| Couplage | Q2 (triangle) | Q1 | Q3 | Q1 | Q2 |
| Glissement | Q4 | Q3 | Q4 | Q3 | – |
| Pôles ou ns | Q5 | Q2 | – | Q2 | – |
| Pa | Q6 | Q5 | – | Q4 | Q3 |
| Rendement | Q7 | Q6 | – | Q5 | Q4 |

06 Q1, 07 Q3, 08 Q1 et 09 Q2 ont la même réponse : moteur 230/400 V, réseau 230/400 V, étoile. Les deux questions ajoutées en 07 au-delà du sujet (Q3, Q4) sont des doublons. Les nombres changent, pas la tâche. Correction, une fonction par mission :

- **05** : supprimer Q7 (reste 6 : plaque, triangle, barrettes, glissement, p, Pa).
- **06** : supprimer Q5. Remplacer **Q3** par une question qui emploie les trois lignes de la plaque officielle. Reste 5.
  - `prompt` : « Découpage d'une membrane (bac 2011, principale). La plaque du moteur Mt2 du poinçon porte trois lignes, à 50 Hz : Δ 220 / Y 380 V, 1390 tr/min ; Δ 230 / Y 400 V, 1400 tr/min ; Δ 240 / Y 415 V, 1415 tr/min. On suppose le moteur couplé en étoile sur un réseau de 415 V entre phases. Calculer son glissement nominal en pourcentage, arrondi au centième. »
  - `answerKey` : value 5.67, tolerance 0.02, unit « % ». `explanation` : « En étoile sous 415 V, on lit la troisième ligne : 1415 tr/min. ns = 1500 tr/min, donc g = 85 / 1500 ≈ 5,67 %. »
- **07** : remplacer Q3 et Q4. Reste 4.
  - **Q3**, `multi`, d2. Même en-tête de plaque, puis « Quelles affirmations sont vraies pour ce moteur au régime nominal ? (choisir toutes les bonnes réponses) ». a « Son champ magnétique tourne à 1500 tr/min » · b « Son stator possède 4 pôles » · c « Un enroulement est prévu pour 400 V » · d « En étoile, un enroulement est parcouru par 3,84 A » · e « Il absorbe 1,5 kW sur le réseau ». Clé **a, b, d**. `explanation` : « ns est juste au-dessus de 1440 : 1500 tr/min, soit p = 2 et 4 pôles. Un enroulement est prévu pour la plus petite tension, 230 V. En étoile, J = I = 3,84 A. 1,5 kW est la puissance utile, pas la puissance absorbée. »
  - **Q4**, `numeric`, d2. Même en-tête, puis « Calculer la vitesse angulaire nominale Ω du rotor, en rad/s, arrondie au dixième. » value 150.8, tolerance 0.2, unit « rad/s ». `explanation` : « n = 1440 / 60 = 24 tr/s, puis Ω = 2πn = 2π × 24 ≈ 150,8 rad/s. »
- **08** : supprimer Q1 et Q5. Reste 4 (ns, glissement, Pa, inversion) ; Pa exige encore le couplage. Titre : « … ⭐⭐⭐ : vitesse, puissance, inversion ».
- **09** : garder tel quel.

### M2 — Trois énoncés donnent la clé d'une autre question de la même mission
Les questions se tirent au hasard dans le donjon.
- **06 Q6 → Q4** : « le courant de ligne vaut 1,9 A » est la réponse de Q4. Remplacer la fin par : « Au régime nominal sur le réseau 230/400 V (tension simple / composée), avec le couplage qui convient, calculer le rendement (puissance utile / puissance absorbée) en pourcentage, arrondi au dixième. On rappelle que Pa = √3 × U × I × cos φ. » Clé 68,6 inchangée.
- **05 Q7 → Q6** : « sous U = 380 V, il absorbe en ligne 274 A » donne les deux choix à faire en Q6. Réglé par la suppression de Q7 (M1).
- **08 Q5 → Q4** : « 3,4 A sous U = 400 V ». Réglé par la suppression de Q5 (M1).

### M3 — Faits absents du manuel et des sujets : à retirer
Le manuel nomme la cage (p.203) sans la décrire, et nomme le ventilateur (p.169) sans dire son rôle. Aucun sujet transcrit ne le fait.
- **Barres de la cage** : `cours.md`, figure « Coupe d'un moteur asynchrone », retirer les huit petits cercles gris (`r="5"`). Sous la figure : « Sur la figure, les repères U, V, W marquent les trois enroulements du stator. Autour : la carcasse, … » (suite inchangée).
- **« on dit aussi rotor en court-circuit »** : aucune source ne dit l'équivalence ; le sujet 2013 emploie seulement l'expression. Écrire : « Le moteur étudié est dit **à cage** : aucun fil du réseau n'arrive sur le rotor. »
- **Refroidissement par le ventilateur** : testé en `01-pratique.json` Q1 et jamais enseigné. l2 « Stator », r4 « Crée le champ magnétique tournant ». `explanation` : « Les roulements portent l'arbre du rotor, le stator et ses trois enroulements créent le champ tournant, la boîte à bornes reçoit l'alimentation et l'arbre transmet le mouvement. »

## MINOR

### m1 — `cours.md`, piège « Faire tourner les trois fils »
Affirmé sans raison. Ajouter : « C'est comme permuter deux fils, puis deux autres : le sens s'inverse deux fois. »

### m2 — `02-boss.json` Q1 : nombres du cours
6 pôles et 955 tr/min sont ceux du `::: verifie` de la plaque. Écrire « un glissement de 3,5 % », value **965**, `explanation` : « ns = 50 × 60 / 3 = 1000 tr/min, puis n = 1000 × (1 − 0,035) = 965 tr/min. »

### m3 — `04-defi.json` Q5 : énoncé qui ne se lit pas seul
« Le même moteur » renvoie à une autre question, et 1425 tr/min avec g = 5 % est déjà au boss Q4. Écrire : « Un moteur à 4 pôles (50 Hz) tourne à 1495 tr/min à vide, puis à 1430 tr/min en charge. Par combien son glissement a-t-il été multiplié ? », value **14**, `explanation` : « À vide g0 = 5 / 1500 ; en charge g = 70 / 1500. Le rapport est 70 / 5 = 14, alors que la vitesse n'a baissé que de 65 tr/min sur 1495. »

### m4 — `cours.md`, piège du choix du couplage
« détruit les enroulements » est plus fort que ce que dit le manuel. Écrire : « soumet chaque enroulement à 400 V, alors qu'il est prévu pour 230 V ».

## Réserve

La plaque de 2011 contrôle est incohérente dans le sujet : 1,5 kW, 3,84 A et cos φ = 0,78 donnent un rendement de 72,3 %, pas 76 %. Aucune question ne doit relier ces valeurs ; les remplacements proposés l'évitent.

## Réponses

| Fichier | Mes réponses (= clés) |
| --- | --- |
| quiz | a · 750 · c · b · r2 r4 r3 r1 · d |
| 01 | r2 r4 r3 r1 · 3 · a · 1000 · b · c |
| 02 | 955 · b d c a e · 10 · a · abd · c |
| 03 | 3 · r4 r3 r2 r1 · a · 25 · abc · c |
| 04 | 10 · 7,85 · ab · b · 15 · b |
| 05 | r4 r2 r1 r3 · c · b · 4 · 4 · 155,1 · 85,1 |
| 06 | d · 4 · 6,67 · 1,9 · 1093 · 68,6 |
| 07 | r3 r1 r4 r2 · r4 r3 r1 r2 · a · 4 |
| 08 | c · 1500 · 4,8 · 1932 · 77,7 · d |
| 09 | 231 · a · 224,3 · 89,2 |

## Contre-contrôle (2026-12-24, état du commit 7336cfed)
- **M1 : levé.** 05 Q7, 06 Q5, 08 Q1 et Q5 supprimées. Re-résolues clés masquées : 06 Q3 = 5,67 % ; 07 Q3 = a, b, d ; 07 Q4 = 150,8 rad/s. L'énoncé de 06 Q3 dit « couplé comme il convient » au lieu d'« en étoile » : il ne donne pas la clé de Q1.
- **M2 : levé.** 06, aujourd'hui Q5 : 1,9 A n'est plus attribué à la ligne, 68,6 % confirmé.
- **M3 : levé.** Barres de la cage retirées (rendu vérifié), équivalence « rotor en court-circuit » retirée du cours, 01 Q1 sans ventilateur. L'expression reste dans la mission 08, où elle vient du sujet 2013.
- MINOR : 02 Q1 = 965 et 04 Q5 = 14 confirmés ; m1 et m4 posés. **Coquille nouvelle, `cours.md` l. 21** : « enroulements du stator . Autour » → « enroulements du stator. Autour ».
- Missions 05 à 09 : 6, 5, 4, 4 et 4 questions ; hors choix simple 4, 4, 4, 3 et 3. **Rien ne bloque.**
