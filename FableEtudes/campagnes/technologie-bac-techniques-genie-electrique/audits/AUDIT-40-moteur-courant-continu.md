# Audit — `40-moteur-courant-continu` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 10.
**64 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 2 MAJOR · 6 MINOR. Verdict : publiable après les 2 MAJOR.**

## Points sensibles vérifiés

- **Formules** : E' = N·φ·n (n en tr/s), U = E' + R·I, pc = E'0·I0, Pem = E'·I, Pu = Pem − pc, conformes aux p.234-235. L'unité de K est dite dans chaque question.
- **Tem = K·I/(2π)** : absent du résumé du manuel, appuyé par le sujet 2011. Avec R = 6/π, on retrouve a = 1 et b = 12 du sujet.
- **Mission 07 (Tp = 0,01 N·m)** : la question reste juste. Les trois valeurs sont dans l'énoncé et une seule voie mène au résultat. Voir m1 pour l'arrondi.
- **Mission 06 (930 tr/min)** : « valeur d'illustration » est annoncé et la clé est juste. Une vitesse du sujet convient mieux, voir m2.
- **Collecteur et balais** : le manuel les dessine sans les nommer (figure 3, p.207) ; le sujet 2012 contrôle et le manuel de physique de 3e Techniques les nomment. Gardés.
- **Tolérances** : π ≈ 3,14 et les arrondis enchaînés passent partout.
- **Données des missions** : conformes aux six transcriptions.
- **Gabarit** : les six missions n'ont pas le même bilan. Le rendement n'y est jamais demandé, pc l'est deux fois. K revient dans cinq missions, voir m3.
- **Figures** : toutes rendues et regardées, voir m6.
- **Doublons** : aucun avec `physique-bac-techniques` ni avec les missions des chapitres 36 et 37.
- **Formes** : clé strictement la plus longue 0 sur 19, la plus courte 2 sur 19. Chaque mission a cinq questions ou plus, un tiers au moins hors choix simple. Sept notions. `content:check` et `content:figures:check` verts. `lot-lint.mjs` : voir « Contre-contrôle ».

## MAJOR

### M1 — Faits absents du manuel et des sujets : à retirer
Le manuel définit pc par l'essai à vide et par Pu = Pem − pc ; il n'en donne pas la composition.
- **`quiz.json` Q4** (« Frottements, ventilation et pertes dans le fer ») : remplacer, d1, `correctOption` **a**.
  - `prompt` : « Quel essai sert à déterminer les pertes collectives pc d'un moteur à courant continu ? »
  - a « L'essai à vide, sans charge sur l'arbre » · b « L'essai à rotor bloqué, sous tension réduite » · c « L'essai en charge nominale, au courant In » · d « La mesure de R, moteur hors tension »
  - `explanation` : « À vide, la puissance utile est nulle : E'0 × I0 ne couvre que les pertes collectives, d'où pc = E'0 × I0. L'essai à rotor bloqué donne la résistance R. »
- **`cours.md`, essai à vide** : « Les **pertes constantes** (ou collectives) pc sont les pertes du moteur autres que les pertes Joule. On les mesure à vide et on les suppose inchangées en charge. » Dernier texte de la figure : « toutes les pertes hors effet Joule ».
- **`cours.md`, f.c.é.m** : « ses conducteurs coupent les lignes de champ ». Écrire « Quand l'induit tourne dans le champ, une tension apparaît dans ses conducteurs. Elle s'oppose à celle de la source. »

### M2 — `02-boss.json` : Q3 et Q4 donnent la clé de Q1
Même moteur (1,5 Ω, 180 V), et leurs énoncés écrivent « pertes constantes 178,5 W ». Les questions se tirent au hasard dans le donjon.
- **Q1** : I0 = **1,2 A**, value **213.8**, tolerance 0.6. `explanation` : « E'0 = U − R × I0 = 180 − 1,8 = 178,2 V, puis pc = E'0 × I0 = 178,2 × 1,2 ≈ 213,8 W. » Ajouter à l'énoncé « arrondies au dixième ».

## MINOR

### m1 — `07-examen-2012…` Q5 : précision de façade
pc vient d'un écart de 0,01 N·m entre deux lectures ; le centième de watt n'a pas de sens. Écrire « arrondies au dixième », value **3.1**, tolerance **0.1**. Ajouter à l'`explanation` : « L'écart entre les deux lectures est petit : ce résultat est un ordre de grandeur. »

### m2 — `06-examen-2011…` Q5 : employer une vitesse du sujet
Le sujet demande Cem à 960 tr/min. Remplacer la fin par « À 960 tr/min, vitesse choisie par le sujet, quelle puissance électromagnétique développe-t-il, en watts, arrondie à l'unité ? », value **804**, tolerance 3. `explanation` : « Cem = 200 − 0,2 × 960 = 8 N·m et Ω = 2π × 960 / 60 ≈ 100,53 rad/s, donc Pem = 8 × 100,53 ≈ 804 W. »

### m3 — `10-examen-2016…` Q1 : étape déjà contenue dans Q3
E' = U − R·I est demandé seul en 05 Q2, 07 Q2, 09 Q1 et 10 Q1. Supprimer 10 Q1 : Q3 refait ce calcul. Reste 6.

### m4 — `03-revision.json` Q2 : résultat du cours
1500 tr/min est déjà la réponse de l'exemple « Trouver le point P ». Prendre Tr = **0,002 × n**, value **1800**, `explanation` : « Au point de fonctionnement Tu = Tr : 18 − 0,008 n = 0,002 n, donc n = 18 / 0,010 = 1800 tr/min. »

### m5 — `10-examen-2016…` Q7 : appariement par les mots
r4 reprend « couple utile » et « couple résistant », et la question est classée d3. r4 « Le croisement de deux des droites tracées », `difficulty` 2.

### m6 — `cours.md`, figure « Coupe de principe »
Les lettres N et S touchent le bord des pôles. N : `y="56"` ; S : `y="153"`.

## Réserve

Le sujet 2015 principale est incohérent : 42 W à 1500 tr/min donnent 0,27 N·m, alors que sa courbe passe par environ 0,20 N·m à cette vitesse. Aucune question ne relie ces valeurs ; ne pas en ajouter.

## Réponses

| Fichier | Mes réponses (= clés) |
| --- | --- |
| quiz | b · c · a · d · 18 · abc |
| 01 | r1 r2 r3 r4 · 1,5 · 3,6 · 780 · d · c |
| 02 | 178,5 · b a c e d · 76,2 · 6,18 · abc · a |
| 03 | b · 1500 · 3,82 · d · 603 · r1 r2 r3 r4 |
| 04 | 78,5 · 2 · 720 · 6 · abc · c |
| 05 | 70,2 · 41,4 · c · 480 · abc |
| 06 | 12 · a · d · b · 1363 |
| 07 | c · 35,1 · 59,7 · abc · 3,14 |
| 08 | b · 0,008 · 1,6 · d · 200 · a |
| 09 | 22,5 · 0,015 · b · 39,1 · 2,75 · abc |
| 10 | 20,8 · 96 · 0,0662 · 317 · 0,251 · 63 · r1 r2 r3 r4 |

## Contre-contrôle (2026-12-24, après corrections)

**Verdict : les 2 MAJOR sont levés, rien ne bloque la publication.** Les 63 questions restantes ont été comparées à mes réponses : 0 clé fausse. Les questions réécrites ont été résolues sans voir la clé (le diff des corrections, affiché dans le même lot, en montrait certaines : la seconde résolution est faite par script, à partir des données).

- **M1 levé** : quiz Q4 porte sur l'essai qui donne pc ; seule la réponse « à vide » convient (rotor bloqué et ohmmètre donnent R). Le cours définit pc par « autres que les pertes Joule », la figure dit « toutes les pertes hors effet Joule », et les lignes de champ ont disparu.
- **M2 levé** : 02 Q1, avec I0 = 1,2 A : (180 − 1,8) × 1,2 = 213,84 W. Clé 213,8, tolérance 0,6 : juste. Les 178,5 W donnés en Q3 et Q4 ne répondent plus à Q1.
- **MINOR** (tous relus) : 03 Q2 = 1800 tr/min ; 06 Q5 = 8 × 100,53 = 804 W (960 tr/min figure bien dans le sujet) ; 07 Q5 au dixième ; 10 à 6 questions, avec r4 neutre ; lettres N et S dans leurs pôles.
- **Outils** : `content:check` et `content:figures:check` verts. `lot-lint` (`ENGINE=/home/user/engine`) ne signale que des « ligne-formule », qui visent un rendu de droite à gauche : sans objet pour un cours en français.
