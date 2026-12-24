# Audit — `36-reseau-triphase` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, mission 05.
**36 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 1 MAJOR · 3 MINOR. Verdict : publiable après le MAJOR.**

## Points sensibles vérifiés

- **Tension simple ou composée** : toujours dite, ou à trouver (quiz Q1).
- **Déphasages** : u12 à +π/6, u23 à −π/2, u31 à −7π/6, conformes à la p.166. u12 est en avance de π/6 sur v1 partout.
- **J et I** : I = J en étoile, I = √3·J en triangle, dans le cours, les exercices et la mission.
- **Tolérances** : √3 ≈ 1,73 et √2 ≈ 1,41 passent sur toutes les questions numériques.
- **Figures** : toutes rendues et regardées. Sinusoïdes nulles et croissantes en 0, 2π/3 et 4π/3. Fresnel juste : U12 à +30°. Boss Q5 : C, vertical vers le bas, est bien U23. Mission 05 : A1 en ligne, A2 dans une branche, V entre L1 et L2, comme dans le sujet.
- **Partage égal des deux wattmètres** : appuyé par Q = √3·(P1 − P2) (p.199), nul pour des résistances, et par le sujet 2018 (Pa = 2400 W, PT = 4800 W).
- **Erreurs du manuel** : 4π/3 imprimé deux fois (p.166) non repris ; Japon et Russie (p.165) absents.
- **Doublons** : aucun avec `physique-bac-techniques` (pas de triphasé ; Fresnel y porte sur RLC et la mécanique).
- **Formes** : clé strictement la plus longue 0 %. Mission 05 : 6 questions, toutes hors choix simple. Six notions. `content:check` et `content:figures:check` verts.

## MAJOR

### M1 — `05-examen-2018…` : l'énoncé de Q2 donne deux des trois paires de Q1
Q2 écrit « L'ampèremètre A2, placé dans une branche du triangle, indique J » et « le courant I dans un fil de ligne (lu par A1) ». C'est l'objet de Q1.
- Q2, `prompt` : « Extrudeuse (bac 2018, contrôle). La plaque chauffante est formée de 3 résistances identiques R1, R2, R3 couplées en triangle sur un réseau triphasé. Chaque résistance est parcourue par un courant J = 4 A. Calculer le courant I dans un fil de ligne, en ampères, arrondi au dixième. » Retirer la figure de Q2 (elle reste en Q1). Clé 6,9 inchangée.

## MINOR

### m1 — `05-examen-2018…`, Q6 (Pb)
L'**énoncé** ne donne la réponse d'aucune autre question. L'**explication** redonne PT = 4800 W, réponse de Q5. De plus la clé, 2400, est le nombre de l'énoncé : une copie suffit. C'est la donnée officielle, à garder.
- `explanation` : « Avec deux wattmètres, PT = Pa + Pb. PT est la somme des puissances des trois résistances (U × J chacune) ; en retirant Pa, il reste Pb = 2400 W. Les deux wattmètres se partagent également une charge résistive équilibrée. »

### m2 — `cours.md`, dernière section
« il est étudié aux chapitres 37 et 38, à venir » sera périmé dès la publication.
- « Le moteur asynchrone triphasé, avec ses trois enroulements, reprend ces deux couplages : il est étudié à partir du chapitre 37. »

### m3 — `cours.md`, exemple « Trois résistances de 46 Ω », étape 4
Le partage égal est affirmé sans raison.
- « 4. **Wattmètres** (sans neutre) : le manuel donne Q = √3 (P1 − P2) ; des résistances n'ont pas de puissance réactive, donc P1 = P2 ≈ 1 725 W. »

## Réponses

| Fichier | Mes réponses (= clés) |
| --- | --- |
| quiz | b · 120 · d · 179,6 · a · abc |
| 01 | c · v1-Q, v2-S, v3-P · b · 208 · a · 398 |
| 02 | 127 · 283 · abc · −150 · c · a |
| 03 | s2 s4 s1 s3 · b · 6,7 · r2 r4 r1 r3 · 19,1 · d |
| 04 | −90 · 11,7 · b · 3 · 2771 · abc |
| 05 | V-U, A1-I, A2-J · 6,9 · 1600 · 100 · 4800 · 2400 |

## Contre-contrôle (2026-12-24, état du commit 7336cfed)
- **M1 : levé.** Mission 05 Q2 : J = 4 A, I = √3 × 4 ≈ 6,9 A, sans figure ni A1/A2 ; elle ne donne plus les paires de Q1. Q6 re-résolue : 2400 W.
- m1 à m3 : levés dans les fichiers. Mission 05 : 6 questions, toutes hors choix simple. **Rien ne bloque.**
