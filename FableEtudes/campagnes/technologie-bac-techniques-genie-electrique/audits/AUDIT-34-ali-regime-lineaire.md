# Audit — `34-ali-regime-lineaire` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 09.
**58 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 2 MAJOR · 9 MINOR. Verdict : publiable après les 2 MAJOR.**

## Points sensibles vérifiés

- **Figures** : toutes rendues et regardées. Entrées + et −, réaction sur e−, masses, brochage du µA741 et sens de Vd justes. Un seul défaut de tracé (m1).
- **Saturation** : contrôlée partout. Elle est atteinte, et dite, dans 02 Q3 (−12 V), 05 Q5 (13,26 → 12 V) et 07 Q7 (18,6 → 12 V). Dans 03 Q4, l'inverseur et le soustracteur saturent. Nulle part ailleurs.
- **2012 contrôle, source 0,5 V : la clé est certaine.** Les options de Q2 écrivent le potentiel de e− (−0,5 V, +0,5 V, masse), donc rien ne dépend du sens de la flèche. L'attribution au montage 5 se démontre aussi : Vs va de 0 à +Vcc, ce qui impose l'alimentation +Vcc / masse (montages 2 et 5), et le seuil de 0,5 V écarte le montage 2.
- **2012 contrôle, sommateur** : coefficients 1,6 ; 2 ; 2,4 ; 2,8 et sorties −8 à −14 V justes. L'énoncé suppose l'alimentation suffisante, ce qui convient puisque le sujet ne chiffre pas ±Vcc.
- **2013 contrôle** : U1 = 7,8 / 8,4 / 9 / 9,6 V ; U3 = 12 (saturé) / 9,3 / 0 / −9,3 V. KA à 650 et 700 °C seulement. 650 °C → 26 mV est bien dans le sujet (3-1-12).
- **2015 principale** : Vs1 = −α·E/2 et Vs2 = +α·E/2 retrouvés par la loi des nœuds. E et k sont annoncés comme valeurs d'illustration.
- **Questions de comparateur (06 Q2 ; 09 Q1, Q4, Q5) : acceptables.** La règle « Vd > 0 ⟹ +V » est enseignée dans la première section du cours, et rappelée dans les énoncés de 06 Q2, 09 Q1 et 09 Q4.
- **EXCLU** : rien d'exclu enseigné ni testé. `content:qa` et `lot-lint` : rien sur ce chapitre. Clé la plus longue : 0 %.

## MAJOR

### M1 — `09-examen-2017…`, Q5 : la réponse est écrite dans l'énoncé
« Vp présente deux impulsions […] Combien d'impulsions […] ? » : on répond 2 sans comparer à Vr.
- `prompt` : garder le contexte jusqu'à « L'A.L.I. est idéal. », puis « Valeurs d'illustration : pendant un essai, Vp présente quatre impulsions, qui partent de 0 et culminent à 125 mV, 40 mV, 60 mV et 75 mV. Vcp vaut 0 ou 5 V. Combien d'impulsions de 5 V compte-t-on sur Vcp ? »
- `answerKey.value` : **3**
- `explanation` : « Vr = 5 × 0,1/10,1 = 49,5 mV. Les crêtes de 125, 60 et 75 mV dépassent Vr, celle de 40 mV non : 3 impulsions sur Vcp. »

### M2 — `09-examen-2017…`, Q2 : même question que `07-examen-2013…`, Q1
Expression d'un pont diviseur avec les quatre mêmes erreurs (autre résistance, rapport simple, rapport inversé). Le gabarit revient encore dans le chapitre 35 (missions 07 Q4, 08 Q2 et 10 Q1).
- Supprimer **09 Q2** : Q3 demande la même relation, en valeur. La mission garde 4 questions. Garder 07 Q1.

## MINOR

- **m1 — figure de la mission 08 (cinq exemplaires) : circuit ouvert.** Le fil de Vs1 s'arrête à x = 245 et la résistance suivante commence à x = 250. Remplacer `points="210 110 245 110"` par `points="210 110 250 110"`.
- **m2 — `cours.md` l. 294 et `02-boss.json` Q6, « photodiode » : à retirer.** Le composant n'est ni dans le manuel ni dans un sujet transcrit. Cours : « Certains montages fournissent un **courant** et non une tension : c'est le cas du capteur de courant d'un disjoncteur électronique (bac 2014, contrôle). La suite du circuit, elle, attend une tension. » Boss Q6 : « Un capteur injecte un courant Ie = 40 µA… ».
- **m3 — `06-examen-2012-controle…`, étage** : cinq questions d2 sous un en-tête d3. Passer à `difficulty` 2, `mode` `practice`, 75/15, et deux étoiles dans le titre.
- **m4 — `06-examen-2012-controle…`, Q1** : le repère 0,5 est tracé et coté sur la figure. Lecture directe : `difficulty` 1.
- **m5 — `09-examen-2017…`, Q1** : la règle rappelée (« tension haute si V(e+) > V(e−) ») désigne « Comparateur ». La supprimer de Q1 seulement : le cours l'enseigne.
- **m6 — `07-examen-2013…`, Q3** : seule la clé porte une parenthèse et un terme technique. Option b : « La résistance R2 relie la sortie à e− ».
- **m7 — `resume.md`** : le sommateur à résistances différentes (04 Q5, mission 06) manque. Ajouter à la puce Sommateurs : « résistances d'entrée différentes : Vs = −(R2/Ra)·Ve1 − (R2/Rb)·Ve2 ».
- **m8 — `quiz.json` Q4** rejoue le `::: verifie` de la première section (9 V devenu 10 V). Énoncé : « La sortie d'un A.L.I. idéal peut aller de 0 V à 10 V, sans jamais devenir négative. Comment est-il alimenté ? » Options : a « Par deux sources de 10 V, point milieu à la masse » · b « Par deux sources de 5 V, point milieu à la masse » · c « Par une source de 20 V, borne −V à la masse » · d « Par une source de 10 V, borne −V à la masse ». Clé d. `explanation` : « La limite basse 0 V impose −V à la masse, et la limite haute 10 V impose +V = 10 V. Deux sources avec point milieu donneraient aussi des sorties négatives. »
- **m9 — `01-pratique.json` Q6** rejoue le `::: verifie` de la deuxième section (courant qui continue dans la réaction). Demander la tension : « … Un courant de 0,5 mA traverse R1, de la source vers le nœud de e−. e+ est à la masse et R2 = 6 kΩ. Que vaut Vs ? » Options : a « −12 V » · b « −3 V » · c « 0 V » · d « +3 V ». Clé b. `explanation` : « i− = 0 : les 0,5 mA traversent R2. V(e−) = 0, donc Vs = −6 kΩ × 0,5 mA = −3 V. »

## Doublons et paires proches
- **Gardées** : 05 Q4/Q5 (calcul de R2, puis saturation), 08 Q4/Q5 (directe, puis inverse), 05 Q3 et 01 Q1 (même figure ; l'une demande la relation, l'autre le nom), missions 05 (non inverseur, 99 kΩ) et 35-05 (inverseur, 47 kΩ).
- Candidat gabarit avec `33-grafcet-synchronise` (encaisseuse) : même système, autre tâche. Aucun recoupement avec `physique-bac-techniques`, où l'A.O.P. ne sert qu'aux filtres.

## Résultat par fichier
| Fichier | Questions | Clés fausses | À reprendre |
|---|---|---|---|
| quiz | 6 | 0 | Q4 |
| 01 · 02 · 03 · 04 | 6 · 6 · 6 · 6 | 0 | 01 Q6 ; 02 Q6 |
| 05 (2010 p) | 5 | 0 | — |
| 06 (2012 c) | 5 | 0 | en-tête, Q1 |
| 07 (2013 c) | 8 | 0 | Q3 |
| 08 (2015 p) | 5 | 0 | figure |
| 09 (2017 c) | 5 | 0 | Q1, Q2, Q5 |

## Contre-contrôle (2026-12-24, état du commit 7336cfed)
- **M1 : levé.** Mission 09, aujourd'hui Q4 : crêtes 125, 40, 60 et 75 mV contre 49,5 mV, clé 3. **M2 : levé.** Question supprimée, reste 4 questions dont 2 hors choix simple.
- Questions réécrites re-résolues clés masquées (quiz Q4, 01 Q6, 02 Q6, 06 Q1, 07 Q3, 08 Q1 à Q5, 09 Q1 et Q4) : toutes conformes, aucune seconde réponse juste.
- Figure de la mission 08 : même tracé dans les 5 questions, rendu vérifié, le fil de E rejoint le nœud.
- Missions 05 à 09 : 5, 5, 8, 5 et 4 questions ; hors choix simple 3, 2, 5, 2 et 2. **Rien ne bloque.**
