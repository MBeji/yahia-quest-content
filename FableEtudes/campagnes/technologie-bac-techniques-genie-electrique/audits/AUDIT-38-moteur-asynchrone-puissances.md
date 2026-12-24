# Audit — `38-moteur-asynchrone-puissances` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 10.
**67 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 4 MAJOR · 5 MINOR. Verdict : publiable après les 4 MAJOR.**

## Points sensibles vérifiés

- **Pertes Joule** : 3/2·R·I² (R entre deux bornes, étoile et triangle), 3·r·J², 3·r·I² (étoile), r·I² (triangle), conformes à la p.200. R = 2r en étoile et 2r/3 en triangle se déduisent. La résistance employée est toujours dite.
- **Rotor** : pjr = g·Ptr partout, jamais g·Pa ; Pu = Ptr·(1 − g) − pm.
- **Deux wattmètres** : W1 (courant R, tension R-T), W2 (courant S, tension S-T), comme p.199. Le signe négatif vient du sujet 2010.
- **η = 1 − g** : l'hypothèse (seules les pertes Joule du rotor comptent) est dite dans le cours, le résumé, 04 Q6 et chaque énoncé de la mission 09.
- **Mission 06 (7 N·m et 740 tr/min)** : la question reste juste. La figure de l'énoncé porte le point exactement sur la grille, et les graduations sont dites. La lecture est confirmée par le sujet : sa partie A donne 0,55 kW et 740 tr/min, soit 7,1 N·m.
- **Données des missions** : conformes aux six transcriptions.
- **Figures** : toutes rendues et regardées ; intersections justes, aucun texte superposé.
- **Doublons** : aucun avec `physique-bac-techniques`. La mission 07 du chapitre 39 redonne 15 N·m, 950 tr/min, 1,49 kW et 2,9 A, réponses de la mission 09 : c'est la suite du même sujet, acceptable.
- **Formes** : clé strictement la plus longue 0 %, la plus courte 0 %. Chaque mission a cinq questions ou plus, un tiers au moins hors choix simple. Sept notions. `content:check` et `content:figures:check` verts. `lot-lint.mjs` : voir « Contre-contrôle ».

## MAJOR

### M1 — Missions 06, 08, 09 et 10 : même gabarit
| | 05 | 06 | 07 | 08 | 09 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Lire le point | – | Q1, Q2 | – | Q5, Q6 | Q1 | Q1 |
| ns, p ou g | – | Q3, Q4 | – | Q5 | Q2 | Q2 |
| Pu = Tu·Ω | – | Q5 | – | – | Q3 | Q3 |
| Pa | – | – | Q1 | Q3 | – | Q6 |
| Rendement | Q7 | – | Q5 | Q4 | Q4 | Q8 |

Une fonction par mission : 05 pertes séparées, 06 lecture, 07 wattmètres, 08 plaque en triangle, 09 η = 1 − g, 10 remontée depuis l'arbre. Garder 05, 06 et 07.
- **08** : supprimer Q3 (déjà posée en 37-08 et 37-09) ; Q4 demande encore Pa, sans le guider. `explanation` de Q4 : « Pa = √3 × 400 × 2,8 × 0,78 ≈ 1513 W, avec le courant de ligne en triangle. Pu = 1100 W (plaque), donc η = 1100 / 1513 ≈ 72,7 %. » Reste 5.
- **09** : supprimer Q3. `explanation` de Q5 : « Pu = 15 × 2π × 950 / 60 ≈ 1492 W et η = 0,95, donc Pa ≈ 1571 W. Puis I = Pa / (√3 × 400 × 0,77) ≈ 2,94 A. » Reste 4.
- **10** : supprimer Q2. `explanation` de Q5 : « g = (750 − 720) / 750 = 4 % et Ptr ≈ 1251 W : pjr = g × Ptr ≈ 50 W. » Remplacer Q8, d3 ; même en-tête et même figure, puis « Calculer les pertes totales du stator (pjs + pfs) au point nominal, en watts, arrondies à l'unité. » value **156**, tolerance 4, unit « W ». `explanation` : « Le stator perd ce qui n'atteint pas le rotor : pjs + pfs = Pa − Ptr = 1406,4 − 1250,6 ≈ 156 W. » Reste 7.

### M2 — Faits absents du manuel et des sujets : à retirer
- **Courants induits** : `quiz.json` Q3, r3 « Courants induits dans le rotor ». La fiche les range dans l'EXCLU et le cours n'en parle pas. r2 « Fer du stator », r3 « Échauffement du rotor ».
- **Frottements et ventilation** : le manuel dit « pertes mécaniques » et les place sur l'arbre (figure 14, p.175), sans plus.
  - `quiz.json` Q3, r4 « Partie mécanique, sur l'arbre ». `explanation` : « pjs et pjr sont des pertes par effet Joule, au stator puis au rotor ; pfs naît dans le fer du stator ; pm est prélevée sur l'arbre. »
  - `cours.md`, essai à vide : « et les **pertes mécaniques** pm. » sans la parenthèse. Exemple du bilan, étape 5 : « les pertes mécaniques sont prélevées en dernier ».
- **Entrefer** : mot absent du manuel et jamais défini. `cours.md`, bilan : « La puissance entre par le stator, passe au rotor grâce au champ tournant, puis sort par l'arbre. »
- **Rôle de Q et de S** : « entretient le champ », « ce que la ligne doit transporter ». `cours.md`, première section :
  - introduction : « Un moteur en marche appelle du courant sur les trois phases. On lui associe trois puissances, liées par un même triangle. » puis « Comment les calculer ? »
  - définition : « La puissance **active** Pa (en W) est celle que le moteur absorbe et que suit le bilan. La puissance **réactive** Q (en VAR) et la puissance **apparente** S (en VA) complètent le triangle. »

### M3 — `cours.md`, piège « Oublier le √3 » : phrase fausse
« une puissance trois fois trop faible dans le rapport √3 » n'a pas de sens.
- « Écrire Pa = U × I × cos φ donne une puissance √3 fois trop faible ; U est toujours la tension **entre phases** dans cette formule. »

### M4 — `03-revision.json` : √3 ≈ 1,73 est refusé
- Q3 : 1,73 × 650 = 1124,5 pour 1126 ± 1. Mettre tolerance **2**.
- Q5 : 1,73 × 1280 = 2214,4 pour 2217 ± 1. Mettre tolerance **3**.

Toutes les autres tolérances acceptent 1,73, 3,14 et les arrondis enchaînés.

## MINOR

### m1 — `cours.md` : cos φ à vide « souvent autour de 0,2 »
Valeur générale sans source ; à vide, le sujet 2010 donne 0,40. Le manuel permet un cas précis (p.181-183 : 681 W et 8,53 A, puis 6200 W et 16,5 A, sous 230 V).
- « À vide, le moteur ne fournit rien à l'arbre et son cos φ est faible : dans la simulation du manuel, il vaut environ 0,20 à vide et 0,94 en charge. »

### m2 — `10-examen-2018…` Q7, `explanation`
« 1406 − 1056 ≈ 351 » : la soustraction écrite donne 350. Écrire « Σ pertes = Pa − Pu = 1406,4 − 1055,6 ≈ 351 W. »

### m3 — `04-defi.json` Q3 : résultat du cours
4 % et 1440 tr/min sont ceux du bilan du cours. Prendre pjr = **72 W**, value **1455**, `explanation` : « g = pjr / Ptr = 72 / 2400 = 0,03, puis n = 1500 × (1 − 0,03) = 1455 tr/min. »

### m4 — `04-defi.json` Q4 : hypothèse à dire
Que pfs ne change pas est une hypothèse du manuel. Commencer par « Sur un moteur alimenté au réseau, dont les pertes constantes sont supposées inchangées, on augmente la charge. »

### m5 — Mission 06 : lecture à annoncer
La transcription n'imprime ni 7 ni 740. Dans les cinq énoncés, après « axe des vitesses coupé », ajouter « courbes redessinées d'après le sujet ».

## Réponses

| Fichier | Mes réponses (= clés) |
| --- | --- |
| quiz | b · 384 · r1 r2 r3 r4 · 75 · c · 2100 |
| 01 | r1 r2 r3 r4 · 1410 · d · 124 · b · 1508 |
| 02 | 3546 · 29,6 · abc · a · 153,6 · c e d a b |
| 03 | 0,76 · c · 1126 · r1 r2 r3 r4 · 2217 · d |
| 04 | 952 · 83,5 · 1440 · ace · b · 94,5 |
| 05 | a · 130 · 0,78 · 800 · 630 · 6,3 · 64,6 · b |
| 06 | 7 · 740 · 4 · 1,33 · 542 |
| 07 | 2285 · 3473 · 0,55 · 6,0 · 72,6 |
| 08 | c · 1,6 · 1513 · 72,7 · 5 · 11 |
| 09 | d · 1000 · 1492 · 95 · 2,94 |
| 10 | a · 4 · 1056 · 1251 · 50 · 1406 · 351 · 75,1 |

## Contre-contrôle (2026-12-24, après corrections)

**Verdict : les 4 MAJOR sont levés, rien ne bloque la publication.** Les 64 questions restantes ont été comparées à mes réponses : 0 clé fausse. Les questions réécrites ont été résolues sans voir la clé (le diff des corrections, affiché dans le même lot, en montrait certaines : la seconde résolution est faite par script, à partir des données).

- **M1 levé** : 08 a 5 questions, 09 en a 4, 10 en a 7. Aucun énoncé ne donne le résultat d'une autre. Les explications reprennent les étapes supprimées (Pa en 08, Pu en 09, g = 4 % en 10).
- **10 Q7 (pjs + pfs)** : Pa = √3 × 400 × 3,5 × 0,58 = 1406,4 W ; Ptr = (1055,6 + 145) / 0,96 = 1250,6 W ; écart 155,8 W. Clé 156, tolérance 4 : juste, et distincte de Q6 (somme de toutes les pertes, 351 W).
- **M2 levé** : quiz Q3 et cours ne parlent plus de frottements, de ventilation, d'entrefer ni du rôle de Q ou de S.
- **M3 levé** : le piège dit « √3 fois trop faible ».
- **M4 levé** : 03 Q3 (1125,8, tolérance 2) et Q5 (2217, tolérance 3) acceptent √3 ≈ 1,73.
- **MINOR** (tous relus) : cos φ 0,20 et 0,94 ; 04 Q3 = 1455 tr/min ; 04 Q4 avec pertes constantes supposées inchangées ; 06 « courbes redessinées » ; 10 Q6 avec décimales.
- **Outils** : `content:check` et `content:figures:check` verts. `lot-lint` (`ENGINE=/home/user/engine`) ne signale que des « ligne-formule », qui visent un rendu de droite à gauche : sans objet pour un cours en français.
