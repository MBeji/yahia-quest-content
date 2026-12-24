# Audit — `33-grafcet-synchronise` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 13.
**87 questions re-résolues, clés masquées : 30 du chapitre et 57 d'examen. Aucune clé fausse, aucune question à deux réponses.**
**0 BLOCKER · 5 MAJOR · 7 MINOR. Verdict : publiable après M1 à M5 (réponses écrites dans l'énoncé et doublons entre missions).**

`content:check`, `content:qa:strict`, `content:figures:check` et `lot-lint` : rien sur ce chapitre. Clé la plus longue : 0. Figures rendues et regardées. Programmes tracés pas à pas (temporisation et compteur du cours, défi Q5 et le remplacement de M1 par script) ; **aucun n'a été compilé**.

## Points sensibles vérifiés

- **BS** : `02-boss` Q4 écrit « BS vaut 1 quand le capot est ouvert », donc 0→1 sur /BS et 1→0 sur BS. Conforme à la réserve de R7-C. Clé certaine.
- **Mission 10, Q3 (13→14 = X2) : clé certaine, à garder.** La case est vide au sujet, mais le GRAFCET du dossier technique place l'étape 14 après la convergence des trois attentes 13, 22 et 32 ; la coordination imprimée franchit X13·X22·X32 vers son étape 2 ; et la tâche 3, imprimée, quitte son attente 32 sur X2. X13, X0 et X22 sont fausses.
- **`sbit at`** : `var YV1 : sbit at RB0_bit;` est la forme des sujets 2015 à 2018. `RB0_bit` est au manuel p.118.
- **`vdelay_ms`** : sujets 2009 et 2010. `vdelay_ms(300000)` est imprimé en 2009 principale : clé 300000 fondée. Je n'ai pas de source sur la valeur maximale admise par la fonction ; ne rien affirmer à ce sujet.
- **Divergences** : OU et ET justes (figure, équations, compte des étapes). D(X) en produit après une divergence en ET : confirmé par le sujet 2009 principale (`if (x1=1) and (x3=1) then x0:=0`).
- **Forçage** : après les transitions, toutes les autres étapes à 0 : juste. Hiérarchie conforme au résumé p.120-121.
- **Compteur** : `C++` au franchissement, 3 passages et 24 s : tracé exact.
- **TRIS** : 0xF0, 0xFC, $03, $E0, $F8 et $07 recalculés, brochages conformes aux sujets.

## MAJOR

### M1 — Défi Q6 et `08-examen-2011…` Q4 : même question
Deux lignes « si … alors 1 sinon 0 » sur la même sortie, même piège que le cours, même réponse. Garder le défi ; remplacer **08 Q4** (d3), à partir de la ligne imprimée du sujet :
- `prompt` : « Machine de débitage de ceintures (bac 2011, contrôle), PIC 16F84 : marche → RA0, bmin → RA2, d → RA3, bmax → RA4. L'étape 1 est activée depuis l'étape 0 (marche et bmin) ou depuis l'étape 2 (bmin) par la ligne : if (((X0=1) and (PortA.0=1) and (PortA.2=1)) or ((X2=1) and (PortA.2=1))) then begin X1:=1; X0:=0; X2:=0; end; . Un élève supprime X2:=0; . L'étape 2 est active et bmin passe à 1, bmax et d restant à 0. Quelle est la situation après cette ligne ? »
- options : a « X1 et X2 valent 1 ensemble » · b « X1 vaut 1 et X2 vaut 0 » · c « X2 vaut 1 et X1 vaut 0 » · d « X0 et X1 valent 1 ensemble » ; clé **a** ;
- `explanation` : « La condition est vraie par X2 et bmin : X1 passe à 1, mais plus rien ne remet X2 à 0. Une ligne qui sert deux transitions doit désactiver les deux étapes amont possibles. »

### M2 — `10-examen-2016…` Q6 et `13-examen-2019…` Q7 : même gabarit
Activation après une convergence de trois réponses, mêmes quatre options aux numéros près. Garder 2016 ; remplacer **13 Q7** par une question `numeric` (d3) :
- `prompt` : « Poste d'assemblage et de sertissage de fûts (bac 2019, principale). Conduite : l'étape 1 lance la tâche 1, l'étape 2 la tâche 2, l'étape 3 la tâche 3. Tâche 1 : descente de C1, 5 s d'attente, puis 20 s de rotation, et l'étape 2 est activée. Tâche 2 : sortie de C2, 5 s d'attente, puis 20 s de collage, et l'étape 3 est activée. Tâche 3 : sortie de C3, puis 30 s, et l'étape 4 est activée. On néglige la durée des mouvements des vérins. Combien de secondes séparent l'activation de l'étape 1 de celle de l'étape 4 ? »
- `answerKey` : `{"value": 80, "unit": "s"}` ;
- `explanation` : « Les tâches s'enchaînent : (5 + 20) + (5 + 20) + 30 = 80 s. »

### M3 — `12-examen-2018…`, Q5 : la réponse est dans l'énoncé
« Jusqu'à ce que 5 pas soient comptés… quelle valeur a C ? ». Q7 l'écrit aussi (« C = 5 »). Remplacer par :
- `prompt` : « Palettisation de bobines (bac 2018, contrôle). Une palette reçoit deux couches de 12 bobines, chacune en 2 rangées de 6. À chaque position du plateau, on pose une bobine dans chaque rangée ; tant que la couche n'est pas complète, la tâche 2 recule ensuite le plateau d'un pas. Couche complète, la tâche 3 ramène le plateau en position initiale. Combien de fois la tâche 2 est-elle exécutée pour une palette ? »
- `value` **10** ; d3 ; `explanation` : « Une couche occupe 6 positions, donc 5 reculs entre la première et la dernière. Pour deux couches : 2 × 5 = 10. »

### M4 — `06-examen-2009-principale…`, Q3 : l'énoncé écrit « (étape 5) »
Il ne reste qu'à recopier x5=1. Remplacer la deuxième phrase par : « Étapes : 1 remplir, 2 attendre, 3 doser l'acide, 4 attendre, 5 malaxer pendant 300 s, 6 vider. Le moteur du malaxeur (KM2, RB2) tourne pendant le remplissage, le malaxage temporisé et la vidange. »
Dans l'explication, « Aux étapes 2, 3 et 4, le malaxeur est à l'arrêt ou attend l'acide » est inexact : la branche 3-4 évolue en même temps que l'étape 1, où KM2 tourne. Écrire : « Les étapes 2, 3 et 4 ne commandent pas KM2. »

### M5 — Variété : « quelle valeur donner à TRISB ? » et « quelle ligne franchit la transition ? » reviennent trop
- TRISB : quiz Q6, 05 Q2, 07 Q5, 08 Q2, 09 Q3, plus l'exemple du cours. **07 Q5** est l'exemple du cours avec les mêmes nombres (RB0 et RB1 en sorties, 0xFC). **Supprimer 07 Q5 et 09 Q3** : il reste 5 et 6 questions.
- Transition en MikroPascal : 05 Q4 et Q5, 07 Q1 et Q2, 08 Q3, 09 Q4, 11 Q5. Remplacer **11 Q5** par une réceptivité d'appel multiple, propre à ce sujet et non testée ailleurs dans les missions :
  - `prompt` : « Encaisseuse de coffrets d'extincteurs (bac 2017, contrôle). Coordination : les étapes 1, 3 et 5 enclenchent la tâche 1 (former et pousser une couche), les étapes 2 et 4 descendent le plateau, l'étape 6 le monte, l'étape 7 enclenche la tâche 2. La tâche 1 a 10 pour étape initiale. Quelle réceptivité lui fait quitter l'étape 10 (« · » : et ; « + » : ou) ? »
  - options : a « X1 + X3 + X5 » · b « X1 · X3 · X5 » · c « X2 + X4 + X6 » · d « X1 + X3 + X7 » ; clé **a** ; d2 ;
  - `explanation` : « La tâche est appelée trois fois par cycle, par une étape à la fois : on relie les trois variables par un OU. Leur produit ne serait jamais vrai. X2 + X4 + X6 sert au retour de la tâche à l'étape 10. »

## MINOR

- **m1 — `09-examen-2014…`, Q4 et Q6** : le GRAFCET écrit « 2 [KMY, KML, T] … 3 [KML, KMD] », la réponse de Q5. Dans les deux énoncés, retirer les crochets d'actions (garder « T » dans Q6).
- **m2 — `11-examen-2017…`, Q2, Q3 et Q6** : la liste complète des capteurs et préactionneurs est répétée sans servir. Q6 : « Un carton reçoit 3 couches de 5 coffrets. Chaque coffret est poussé par une sortie de C1 (14M1). Combien de fois la tige de C1 sort-elle pour remplir un carton ? », difficulté 1. Q3 : garder N0, N1, N2 et KA2. Q2 : garder C1, L10, L11 et P1.
- **m3 — `12-examen-2018…`, Q4 et Q7** : même remède, garder KM31 et KM32 et retirer le mandrin et 14M.
- **m4 — `cours.md`, `verifie` des divergences** : « 5 ne l'est plus encore : elle n'a jamais été atteinte » ne se lit pas. Écrire : « Dans le dessin de droite, juste après la divergence, peut-on avoir l'étape 4 active et l'étape 5 inactive ? »
- **m5 — `cours.md`, figure du GS** : un petit trait noir isolé traverse l'espace entre GC {10} et GCT {20}. Supprimer `<path d="M145 68V78" …/>`. Rendu vérifié.
- **m6 — `06-examen-2009-principale…` Q5 et `09-examen-2014…` Q6** : deux conversions secondes → millisecondes. Supprimer 09 Q6 (la mission garde 5 questions après M5).
- **m7 — clés les plus courtes** : quiz Q1, 01 Q4, 13 Q6. Quiz Q1, b : « Rien ne change, la transition n'est pas validée » (47 caractères ; a en compte 48, la clé n'est ni la plus longue ni la plus courte).

## Paires proches gardées par l'auteur
La plupart sont dues au préambule commun d'une même mission : acceptables. 07 Q1 et Q2 (0,91) portent sur deux réceptivités différentes (Sp·X20, puis /Sp) : acceptable. À reprendre : seulement M1, M2 et M5, que la mesure de texte ne signale pas en tête.

## Fidélité
Affectations, GRAFCET et réceptivités conformes aux neuf transcriptions. Réceptivités déduites de cases vides et re-déduites ici : 10 Q3 (ci-dessus), 11 Q3 (N1, imprimé dans le GRAFCET système), 12 Q7 (p·/N, complément de p·N imprimé), 13 Q1 (X14, écrit au § XII). Les règles ajoutées au résumé (divergences, temporisation, compteur, équations) sont annoncées comme telles dans le cours et présentes dans les sujets. **Aucun fait à retirer.**

## Doublons avec les autres chapitres
Aucun autre exercice du sujet ne porte sur les GRAFCET, hors la mission 2018 du chapitre 32 (équations d'étape, autre tâche). Rien dans `physique-bac-techniques`.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- **M1 : levé.** Mission 08, aujourd'hui Q6 : X1 et X2 à 1, clé a. **M2 : levé.** Mission 13 Q7 : 25 + 25 + 30 = 80 s.
- **M3 : levé.** Mission 12, aujourd'hui Q6 : 6 positions, 5 reculs, deux couches, 10. **M4 : levé.** Mission 06 Q3 : clé c, sans « (étape 5) ».
- **M5 : levé.** Missions 07 et 09 à 5 questions, un tiers hors choix simple gardé ; mission 11, aujourd'hui Q6 : X1 + X3 + X5, clé a.
- Mission 11 Q2 à Q4, mission 12 Q7, mission 09 Q3, mission 13 Q6, 01 Q4, quiz Q1 : clés confirmées.
- **Nouveau constat, oublié par mon audit : mission 12 Q4, l'option d « p · X51 » se défend.** L'énoncé ne dit pas que l'étape 51 est quittée avant la fin de la tâche ; si elle reste active, p · X51 équivaut à p. Remplacer d par « /p · X51 ». Clé b inchangée.
