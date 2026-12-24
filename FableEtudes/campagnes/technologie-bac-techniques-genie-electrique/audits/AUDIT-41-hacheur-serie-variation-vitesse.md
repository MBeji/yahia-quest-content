# Audit — `41-hacheur-serie-variation-vitesse` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 08.
**55 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 2 MAJOR · 5 MINOR. Verdict : publiable après les 2 MAJOR.**

## Points sensibles vérifiés

- **Intervalles** : 0 ≤ t < αT puis αT ≤ t < T partout. L'erreur de la p.229 (« 0 ≤ t < T ») n'est pas reprise.
- **Umoy = αU** : p.228, 229 et 235, « aux bornes du moteur ».
- **Diode de roue libre, 2019 Q1** : clé certaine. En parallèle avec l'anode côté +, la diode court-circuiterait l'alimentation dès que le transistor conduit. Le manuel la dessine cathode côté + (p.230, 235) et la figure 5 décrite place T en série avec MT2.
- **α = (Vref − Vmin) / (Vmax − Vmin)** : absente du manuel, qui fait lire α sur le graphique (p.231). Elle se déduit de ce graphique et l'exemple du cours refait la déduction. Gardée, voir m1.
- **α = K / 255** : appuyée par la p.232 (k de 0 à 255) et par le sujet 2019 (`PWM1_Set_Duty(255*alpha)`).
- **2017, question 2.6** : « (N)10/8 » est N en base dix divisé par 8. Le même sujet écrit « (8)10 = (1000)2 » en 3.1 et compte huit vitesses limites. Vx = 5 V et N = 8 donnent α = 1. Lecture certaine.
- **2018, « clac4 = 48*clac2 »** : coquille du commentaire pour calc4 et calc2. L'écran du sujet (34 V, 70 %) est compatible avec 48 V : 34 / 48 ≈ 0,708. Clé certaine.
- **2019, α = 0,75** : le tableau du § 8.2 le confirme (82,5 V pour 696 tr/min), voir m2. α = 0,6 est annoncé comme valeur d'illustration : gardé.
- **Troncature** : `byte()` garde la partie entière, dit par le sujet 2018. Clés 203, 178, 180 et 28 justes.
- **H transistor** : conforme aux p.227 et 235. Le symbole de thyristor de la p.226 n'est pas repris.
- **2016** : UF = 450,2 V, cohérent avec les 450 V de la question 3-1 ; Pje = 420 W vient du dossier technique.
- **Doublons** : aucun avec `physique-bac-techniques`, qui ne traite pas le hacheur, ni avec les chapitres 32 et 40. Le chapitre 28 calcule aussi des parties entières à partir de N, sur d'autres grandeurs.
- **Formes** : clé strictement la plus longue 0 sur 17, la plus courte 1 sur 17. Les missions ont 5, 6, 6 et 8 questions, avec 4, 4, 4 et 5 hors choix simple. Sept notions.
- **Outils** : `lot-lint`, `content:check` et `content:figures:check` verts. `content:overflow:check` n'a pas pu lancer son navigateur ; les 7 figures ont été rendues et regardées autrement.

## MAJOR

### M1 — Faits sans appui dans le manuel ni dans les sujets : à retirer
- **`cours.md`, « Vitesse du moteur alimenté par un hacheur »** : « (la bobine idéale n'a pas de chute de tension moyenne) ». Écrire : « En régime établi, la loi de l'induit s'applique aux valeurs moyennes, et la tension moyenne aux bornes du moteur est Vmoy = α × U. »
- **`chapter.json`, `sources[]`, 2e entrée** : retirer « moyenne de la tension aux bornes d'une bobine idéale nulle en régime établi, ».
- **`cours.md`, exemple « Suivre un essuie-glace », étape 3** : « le moteur, trop lent à réagir à chaque coupure, répond à la **moyenne** ». Écrire : « **Effet** : la vitesse du moteur se règle par la **moyenne** de la tension reçue. » Section vitesse, « Le moteur ne suit pas chaque créneau : il répond à la tension moyenne. » : écrire « La vitesse du moteur varie avec la tension moyenne. »
- **`cours.md`, piège « Ranger un résultat à virgule… »** : le type `float` et le calcul en millivolts ne figurent ni au manuel, ni dans les sujets, ni dans un autre chapitre. Remplacer la dernière phrase par « L'écran affiche alors 3 au lieu de 3,75. »
- **`04-defi.json` Q3** : l'option d (`float`) a le même défaut, et la question rejoue le « 3,75 devient 3 » du cours. Remplacer, clé **a, c** :
  - `prompt` : « Dans un programme MikroC, unsigned int Vref; puis Vref = N * 5.0 / 1023.0; avec N = 560. Coche les affirmations exactes. »
  - a « Vref contient 2 » · b « Vref contient 2,74 » · c « La partie décimale est perdue » · d « Vref contient 3, l'entier le plus proche » · e inchangée
  - `explanation` : « 560 × 5 / 1023 ≈ 2,74, mais un entier ne garde que la partie entière, 2, sans arrondir. Le CAN a fourni le bon N : seule la variable qui reçoit le résultat est en cause. »

### M2 — `07-examen-2018…` Q3 : réponse lisible dans l'énoncé
Chaque besoin contient le texte et les nombres de son instruction : les cinq paires se font sans rien savoir. Remplacer par un `multi`, d2, `answerKey` `{"correct": ["a", "c", "e"]}` :
- `prompt` : « Chariot d'une ligne de films plastiques : un PIC 16F876A commande le hacheur du moteur M1 en MikroPascal. L'écran doit porter 'Umoy=' au début de la ligne 1 et l'unité 'V' en colonne 9 de cette ligne ; sur la ligne 2, 'Alpha=' au début, la chaîne Aff_Alpha en colonne 7 et '%' en colonne 10. Coche les instructions exactes. »
- a `lcd_out(1,1,'Umoy=');` · b `lcd_out(9,1,'V');` · c `lcd_out(2,1,'Alpha=');` · d `lcd_chr(10,2,'%');` · e `lcd_out(2,7,Aff_Alpha);`
- `explanation` : « Le premier nombre est la ligne, le second la colonne. L'unité s'écrit donc lcd_out(1,9,'V'); et le pourcentage lcd_chr(2,10,'%');. »

## MINOR

### m1 — `chapter.json`, `sources[]` : « règles au-delà du résumé » mal décrites
Après M1, réécrire l'entrée : « Au-delà du résumé : rapport cyclique d'une comparaison à un signal triangulaire, déduit de la lecture graphique demandée p.231 ; rapport cyclique α = K / 255, d'après la p.232 et le sujet 2019 contrôle ; partie entière conservée par un type entier, d'après le sujet 2018 contrôle ».

### m2 — `08-examen-2019…` Q4 : même calcul que 06 Q5, avec une valeur d'illustration
Les deux missions demandent n = α × nN. Le sujet fournit une vitesse de consigne, 696 tr/min. Remplacer la fin de l'énoncé par « À quelle tension moyenne tourne-t-il à 696 tr/min, vitesse de consigne du sujet, en volts ? », value **82.5**, tolerance 0.2, unit V. `explanation` : « Avec R nulle, la vitesse est proportionnelle à la tension moyenne : 110 × 696 / 928 = 82,5 V. »

### m3 — `04-defi.json` Q2 : calcul déjà fait trois fois
K = partie entière de N × 255 / 1023 est l'objet d'un exemple, d'un `::: verifie` et de 07 Q5. Inverser la question :
- `prompt` : « Le programme MikroC calcule K = N * 255.0 / 1023.0 ; dans un octet K, qui ne garde que la partie entière. Quel est le plus petit nombre N du CAN qui donne K = 128 ? »
- value **514**, tolerance 0. `explanation` : « Il faut N × 255 / 1023 ≥ 128, soit N ≥ 513,5. Avec 513, K vaut 127 ; avec 514, K vaut 128. »

### m4 — `06-examen-2017…` Q4 : une option porte une marque
Seule l4 finit par « (illustration) ». Écrire l4 « Vx = 1,5 V et N = 8 » et ajouter à l'énoncé « Les trois premiers réglages sont ceux du sujet. »

### m5 — `cours.md`, figures : textes trop serrés
- « La boucle du courant » : « D bloquée » touche la boucle en tirets. Passer ce texte à `font-size="9"` et `x="97"`.
- « Deux périodes de 4 ms » : « bloqué » touche les deux fronts. Passer à `font-size="8"`.
- Schéma du hacheur : « v » touche le cadre « commande ». Passer à `y="122"`.

## Réserve

07 Q5 et Q6 citent des lignes que 07 Q4 demande d'ordonner. L'ordre reste à trouver par l'enchaînement des variables : rien à changer.
