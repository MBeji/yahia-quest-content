# Audit à l'aveugle — svt-2eme-sec-sciences / 01-carte-topographique

**Verdict : ne part pas** (5 MAJOR, 0 BLOCKER ; toutes les corrections sont locales).
- Questions re-résolues : 29 sur 29 (quiz 5, pratique 6, boss 6, révision 6, défi 6). **Clés fausses : 0.**
- `verifier-chapitre.sh 01` : check=0 qa=0 figures=0 patron=0 ; clé strictement la plus longue 0/23.
- 21 SVG rendus et regardés. Toutes les conversions d'échelle (cours, quiz, exercices) refaites : justes.
- Doublons avec svt-1ere-sec/07 : aucun (géologie de falaise, pas de carte topographique).
- SVG corrigés, testés au rendu : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-01/fix/{cours1,cours4,cours8,ex04q1_0,ex04q5_0}.svg` (à recoller tels quels ; remplacements exacts dans `audit-01/fix.py`).

## MAJOR

### M1 — cours.md, figure 1 (carte d'illustration) : courbes et point coté incompatibles
Maîtresse 100, puis 3 courbes normales, puis point coté 123. À 5 m il manque la courbe 120 ; à 10 m, on dépasserait 123 dès la 3ᵉ (130). Seule une équidistance entre 5,75 et 7,67 m conviendrait, alors que le cours dit 5, 10 ou 20 m.
**Correction** : `>123</text>` → `>117</text>` (équidistance 5 : 105, 110, 115, sommet 117). Aucun texte ne cite 123. SVG prêt : `fix/cours1.svg` (corrige aussi m1 et m2).

### M2 — cours.md, figure 8 (profil AB) : « B (E) » n'est pas sous B
L'étiquette est à x=270, sous le point d'altitude 120 ; B est à x=320. C'est la figure qui enseigne la correspondance carte ↔ profil. Le reste est exact (neuf points, altitudes et abscisses recalculées).
**Correction** : `B (E)` : `x="270"` → `x="320"` ; `distance` : `x="334" … text-anchor="end"` → `x="240" … text-anchor="middle"`. SVG prêt : `fix/cours8.svg`.

### M3 — 04-defi.json Q5 : le profil ne correspond à aucune des quatre cartes
Intersections en fraction de AB. Profil : 0,125 – 0,25 – 0,458 – 0,729. Carte clé : 0,089 – 0,178 – 0,511 – 0,756. L'élève qui reporte les distances, comme le cours l'exige, ne trouve aucune carte exacte ; la clé ne tient que par l'allure.
**Correction** (profil seul, les 4 cartes restent) : polyline → `40,150 61.3,110 82.7,70 112,50 162.7,70 221.3,110 280,150` ; `cx` des points 70→61.3, 100→82.7, 150→162.7, 215→221.3. Ajouter « altitude (m) » sur l'axe, absent alors que le cours demande de légender. SVG prêt : `fix/ex04q5_0.svg`.

### M4 — 04-defi.json Q4, clé b : pronom sans antécédent
« Il les a espacés également, sans suivre la carte » : « les » ne renvoie à rien (l'énoncé parle d'altitudes, et les options sont mélangées à l'affichage).
**Correction** : « Il a espacé les points également, sans suivre la carte » (54 caractères ; les autres 54, 67, 66 : pas de fuite).

### M5 — 03-revision.json Q4 (ordre) : deux ordres défendables
L'étape 1 de l'exemple du cours fait marquer les intersections sur le papier millimétré AVANT de tracer les axes. « Reporter chaque point sur le papier » peut donc être placé en premier.
**Correction** : option a → « Placer chaque point à sa distance et à son altitude » (impossible sans axes gradués). Explication, dernière phrase → « On place ensuite les points, que l'on relie en dernier. »

## MINOR

- **m1 — cours, figure 1 et exemple 1** : du sommet au village, l'angle n'est que de 18° sous l'est, donc plus proche de E que de SE dans la rose à 8 directions du cours. Correction : colline remontée de 20 unités (angle 24°, SE), dans `fix/cours1.svg`.
- **m2 — étiquettes qui effacent une courbe** : 123 (fig. 1), 167 (fig. 4), 172 (fig. 8), 252 (défi Q1 à Q4). De plus, en fig. 8 et dans le défi, le point coté est dessiné au-dessus de AB alors que le profil le compte sur AB. Correction : SVG de `fix/` ; pour le défi, triangle `M205 94 L210 103 L200 103 Z` et texte 252 à `y="90"`, dans **les quatre** cartes Q1–Q4.
- **m3 — cours, figure 3** : les tirets touchent « 10 m », « 20 m », « 30 m ». Correction : `x2="316"` → `x2="304"` sur les trois lignes vertes.
- **m4 — cours, phrase sous la figure 4** : la carte montre cinq traits fins (il y a aussi 160). Correction : « Les quatre traits fins placés entre les deux maîtresses représentent, de l'extérieur vers l'intérieur, les altitudes 110, 120, 130 et 140 m. »
- **m5 — cours, échelle, piège** : « diviser 25 000 par 8 n'a pas de sens : la distance réelle est toujours plus grande » ne prouve rien (25 000 / 8 = 3 125, plus grand que 8). Correction : « Et diviser 8 par 25 000 donnerait une distance plus petite que sur la carte, alors que le terrain est plus grand. »
- **m6 — cours, échelle, méthode** : « Dans les deux cas, […] convertis à la fin » contredit l'exemple 2 (« convertir d'abord »). Correction : « Travaille en centimètres : pour D, convertis le résultat à la fin ; pour d, convertis D au début. 100 cm = 1 m et 100 000 cm = 1 km. »
- **m7 — cours, définition 1** : « topo = surface » est l'étymologie approximative du manuel ; le grec *topos* veut dire « lieu ». Correction : « (du grec topos, lieu, et graphein, dessiner) ».
- **m8 — cours, figure 8** : le « À retenir » demande d'indiquer les échelles, la figure modèle n'en porte aucune. Correction : ajouter à la fin de la légende « ; les échelles restent à écrire sous le profil ».
- **m9 — quiz Q5** : rejoue l'exemple et le `verifie` de l'équidistance (deux maîtresses, quatre normales, diviser par 5). Remplacement : « Une carte a une équidistance de 5 m. En montant depuis la courbe maîtresse 300, quelle altitude porte la troisième courbe normale ? » 303 m / 310 m / **315 m** / 325 m ; tag `bio.carte.equidistance-mal-calculee` sur 303 et 310 ; explication : « Chaque courbe ajoute 5 m : 305, 310, puis 315 m. Compter la courbe 300 comme la première donnerait 310 m. » La clé passe de d à c (positions : c 6, d 5).
- **m10 — quiz Q4** : « 18 km » vient de 9 / 0,5 (division au lieu de multiplication). Ajouter le tag `bio.carte.echelle-mal-appliquee`.
- **m11 — 01-pratique Q1** : « Une forêt naturelle » s'élimine par son propre adjectif. Correction : « Une source » ; explication : « L'oued, la colline et la source existent sans lui. »
- **m12 — 02-boss Q4, option d** : le tag `pente-ecartement-inverse` ne dit pas l'erreur (l'élève ignore la distance, il n'inverse rien). Correction : retirer le tag.
- **m13 — 03-revision Q2** : deux distracteurs en « Toujours », seuls absolus. Corrections : c « Vers le bord nord, quelle que soit la carte » (43), d « Vers le versant où la pente est la plus raide » (45) ; la clé (35) n'est pas la plus longue.
- **m14 — 03-revision Q5** : « la manipulation du cristallisoir » n'est jamais présentée dans le cours, et « ligne de plus grande pente » n'est pas enseignée. Énoncé : « Un modèle de colline est posé dans un bac transparent. On y verse l'eau centimètre par centimètre et, à chaque niveau, on trace le bord de l'eau vu de dessus. Que représente chaque tracé ? » Option d : « Un sentier qui monte au sommet du relief ».
- **m15 — 03-revision Q6** : énoncé lourd. Correction : « Le sommet C est au nord du village. Un randonneur descend de C au village par une pente raide. Quelle direction suit-il, et comment sont les courbes qu'il traverse ? » Options : « Le nord, courbes serrées » / « Le sud, courbes serrées » / « Le nord, courbes espacées » / « Le sud, courbes espacées ».
- **m16 — 04-defi Q1** : « mesure 9,6 cm sur la carte en vraie grandeur » se lit mal. Correction : « Cette carte est au 1/25 000. Sur la feuille d'origine, le trait AB mesure 9,6 cm. Quelle distance réelle, en mètres, sépare A de B en ligne droite ? »
- **m17 — options numériques non triées** : quiz Q4 et Q5, boss Q2 (15, 30, 60, 20). Sans effet pour l'élève, l'affichage étant mélangé.

## Contrôles sans constat
Patron de notion complet, 8 notions (plafond 8), résumé en miroir (8 puces), bornes ✅/⛔ respectées, aucun `[sic]` ni valeur lue à l'œil repris en clé, rampes de difficulté croissantes.

## Revérification (commit 24903cf5)

**Verdict : ne part pas encore, 1 MAJOR** (deux coordonnées dans la figure 1 du cours). Avec cette correction, le chapitre peut partir.

### R1 — MAJOR — cours.md, figure 1 : le point coté 117 n'a pas suivi la colline
Les courbes ont été remontées de 20 unités, pas le triangle ni son étiquette : le triangle touche la courbe 115 et « 117 » est écrit entre les courbes 110 et 115.
**Correction** : dans cette figure seulement, triangle `M113 92 L118 101 L108 101 Z` → `M113 72 L118 81 L108 81 Z` ; étiquette 117 : `x="113" y="113"` → `x="113" y="93"`. À reporter dans le script de l'auteur. SVG prêt et vérifié au rendu : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-01/fix2/cours1.svg`.

### Vérifié
- M2 à M5 et m2 à m17 : appliqués et justes (m2 : fig. 4, fig. 8 et les quatre cartes du défi ; pour la fig. 1, voir R1).
- Questions réécrites ou réordonnées : clés justes, explications conformes, y compris quiz Q1 (d), quiz Q4 (b), quiz Q5 (c), boss Q2 (b), révision Q6 (d). « Une source d'eau » convient.
- Défi Q5 : intersections du profil et de la carte clé identiques (0,089 – 0,178 – 0,511 – 0,756).
- `verifier-chapitre.sh 01` : 0/0/0/0 ; clé la plus longue 0/23 ; positions a 6, b 6, c 6, d 5.
