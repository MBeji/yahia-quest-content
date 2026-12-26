# Mesure à 375 px — `math-3eme-sec-info` (2026-12-26)

**À conseiller aux auteurs : 32 caractères au plus par ligne de pure notation (énoncé) et par ligne de code du cours, espaces comprises.** Au-delà, couper par un `\n`. Dans une question `ordering` ou `matching`, la place est bien plus étroite : 15 caractères d'affilée par formule, sinon couper la formule par des mots.

D'où viennent ces seuils : 309 px disponibles dans un énoncé, et jusqu'à 9 px par caractère sur les lignes longues, soit 34 caractères (32 par prudence ; des lignes de 36 à 38 caractères étroits passent encore). Code : 8,2 px par caractère pour 272 px dans un bloc `:::`, soit 33. `ordering` : 131 px. `matching` : 92 à 114 px selon le côté.

**Chapitres mesurés** : 01, 02, 03, 04, 11, 12, 13, 14, 15 (les chapitres 05 à 10 n'existent pas encore). 304 questions (énoncé, options, explication) et 18 textes (cours, résumé), 1 700 formules, codes et tableaux.

**Résultat : 16 débordements, dont 6 cachent une partie d'un énoncé.** Aucun dans une explication, une option de QCM ou un résumé. Avec les corrections ci-dessous appliquées en mémoire : **0 débordement**. Chapitre 15 : C1 est bien corrigé dans les questions ; il restait une ligne de code dans le cours, que mes deux passages n'avaient pas mesurée.

Format : largeur du texte / largeur disponible, avant → après.

## 1. Énoncés : la fin de la formule est hors écran (6)

### E1 — `02-generalites-fonctions/exercices/02-boss.json` n° 2, énoncé : 323/309 → 191/309
- ancien : `f(x) = (2x + 1)/(x + 4) = 2 − 7/(x + 4)\n`
- nouveau : `f(x) = (2x + 1)/(x + 4)\nc'est-à-dire f(x) = 2 − 7/(x + 4).\n`

### E2 — `04-derivabilite/exercices/02-boss.json` n° 1, énoncé : 352/309 → 178/309
- ancien : `f(x) = x² si x ≤ 1, et f(x) = 2x + 3 si x > 1`
- nouveau : `f(x) = x² si x ≤ 1\nf(x) = 2x + 3 si x > 1`

### E3 — `11-logique-mathematique/exercices/02-boss.json` n° 5, énoncé : 338/309 → 155/309
- ancien : `(x − 2)(y − 1) ≠ 0 ou (x − 4)(y − 5) ≠ 0`
- nouveau : `(x − 2)(y − 1) ≠ 0\nou (x − 4)(y − 5) ≠ 0`

### E4 — `11-logique-mathematique/exercices/04-defi.json` n° 4, énoncé : 364/309 → 220/309
- ancien : `1_A(x) + 1_B(x) − 2 × 1_A(x) × 1_B(x) = 1`
- nouveau : `1_A(x) + 1_B(x)\n− 2 × 1_A(x) × 1_B(x) = 1`

### E5 — `11-logique-mathematique/exercices/04-defi.json` n° 6, énoncé : 326/309 → 200/309
- ancien : `A ∩ B = {2} et A ∪ B = {1 ; 2 ; 3 ; 5 ; 7}`
- nouveau : `A ∩ B = {2}\nA ∪ B = {1 ; 2 ; 3 ; 5 ; 7}`

### E6 — `12-arithmetique/exercices/01-pratique.json` n° 1, énoncé : 354/309 → 186/309
- ancien : `1/(1×3) + 1/(3×5) + … + 1/((2n−1)(2n+1))`
- nouveau : `1/(1×3) + 1/(3×5) + …\n+ 1/((2n−1)(2n+1))`

## 2. Options d'exercices `ordering` : la formule dépasse sa case vers les flèches (5)

Le contenu et l'ordre attendu ne changent pas. Les formulations d'une même question restent de même forme.

### O1 — `02-generalites-fonctions/exercices/02-boss.json` n° 2, option b : 137/131 → 118/131
- ancien : `On ajoute 4 : 0 < x₁ + 4 < x₂ + 4`
- nouveau : `On ajoute 4 et on obtient 0 < x₁ + 4 < x₂ + 4`

### O2 — `02-generalites-fonctions/exercices/02-boss.json` n° 2, option c : 143/131 → 66/131
- ancien : `On prend les inverses : 1/(x₁ + 4) > 1/(x₂ + 4)`
- nouveau : `On prend les inverses : 1/(x₁ + 4) est plus grand que 1/(x₂ + 4)`

### O3 — `02-generalites-fonctions/exercices/02-boss.json` n° 2, option d : 185/131 → 97/131
- ancien : `On multiplie par −7 : −7/(x₁ + 4) < −7/(x₂ + 4)`
- nouveau : `On multiplie par −7 : −7/(x₁ + 4) est plus petit que −7/(x₂ + 4)`

### O4 — `03-limites-continuite-branches-infinies/exercices/03-revision.json` n° 7, option a : 142/131 → 101/131
- ancien : `On écrit f(x) = x − 1 + 4/(x − 1) pour x ≠ 1`
- nouveau : `Pour x ≠ 1, on écrit f(x) sous la forme x − 1 + 4/(x − 1)`

### O5 — `03-limites-continuite-branches-infinies/exercices/03-revision.json` n° 7, option b : 152/131 → 82/131
- ancien : `On en tire f(x) − (x − 1) = 4/(x − 1)`
- nouveau : `On en tire que f(x) − (x − 1) est égal à 4/(x − 1)`

## 3. Cours : code et tableaux qui défilent (5)

Gêne moindre : un bloc de code ou un tableau se fait défiler dans son cadre. Pour le chapitre 14, la colonne « pour 2 parmi 5 » devient une phrase ; les valeurs 10, 20 et 25 sont conservées.

### C1 — `01-suites-reelles/cours.md`, texte : 353/343 → 342/343
ancien :
````text
| année n        | 0    | 1    | 2       | 3       |
| -------------- | ---- | ---- | ------- | ------- |
| capital cₙ (D) |
````
nouveau :
````text
| n      | 0    | 1    | 2       | 3       |
| ------ | ---- | ---- | ------- | ------- |
| cₙ (D) |
````

### C2 — `12-arithmetique/cours.md`, texte : 327/272 → 140/272
ancien :
````text
begin a := b; b := r; r := a mod b; end;
````
nouveau :
````text
begin
  a := b; b := r;
  r := a mod b;
end;
````

### C3 — `13-systemes-de-numeration/cours.md`, texte : 385/311 → 230/311
ancien :
````text
  if r = 0 then s := '0' + s else s := '1' + s;
````
nouveau :
````text
  if r = 0 then s := '0' + s
  else s := '1' + s;
````

### C4 — `15-probabilite/cours.md`, texte : 336/311 → 213/311
ancien :
````text
for i := 1 to 1000 do s := s + random(2);
````
nouveau :
````text
for i := 1 to 1000 do
  s := s + random(2);
````

### C5 — `14-denombrement/cours.md`, texte : 393/343 → 342/343
ancien :
````text
| tirage de p objets parmi n | ordre | répétition | nombre | pour 2 parmi 5 |
| -------------------------- | ----- | ---------- | ------ | -------------- |
| simultané                  | non   | non        | Cₙᵖ    | 10             |
| successif sans remise      | oui   | non        | Aₙᵖ    | 20             |
| successif avec remise      | oui   | oui        | nᵖ     | 25             |
````
nouveau :
````text
| tirage                | ordre | répétition | nombre |
| --------------------- | ----- | ---------- | ------ |
| simultané             | non   | non        | Cₙᵖ    |
| successif sans remise | oui   | non        | Aₙᵖ    |
| successif avec remise | oui   | oui        | nᵖ     |

Ici on tire p objets parmi n. Pour 2 jetons parmi 5, les trois nombres sont, dans l'ordre du tableau, 10, 20 et 25.
````

## 4. Vu en passant : un tableau qui ne s'affiche pas en tableau (1)

Le lecteur d'exercices ne rend pas les tableaux markdown : l'élève voit les barres `|` et la ligne `| --- | --- |` telles quelles. Ce n'est pas un débordement, mais l'énoncé est à corriger.

### T1 — `04-derivabilite/exercices/01-pratique.json` n° 2, énoncé : 291/309 → 160/309
- ancien : `| h | −0,01 | −0,001 | 0,001 | 0,01 |\n| --- | --- | --- | --- | --- |\n| t(h) | 6,97 | 6,997 | 7,003 | 7,03 |`
- nouveau : `t(−0,01) = 6,97\nt(−0,001) = 6,997\nt(0,001) = 7,003\nt(0,01) = 7,03`

Et dans l'explication de la même question (il n'y a plus de tableau) :
- ancien : `Le tableau ne donne pas f(1)`
- nouveau : `Ces valeurs ne donnent pas f(1)`

## Refaire la mesure

Depuis la racine du corpus, le moteur étant dans `../engine` avec ses dépendances installées :

```bash
node FableEtudes/campagnes/maths-3eme-sec-info/audits/mesure-375px.mjs
```

- `--chapitres 05,06` : seulement ces chapitres ; `--sujet math-bac-info` : une autre matière.
- `--corrections <fichier>` : applique des corrections en mémoire avant de mesurer ; celles de ce rapport sont dans `mesure-375px.corrections.json`. Une fois appliquées au corpus, ne plus passer ce fichier : le script s'arrête si un « ancien » est introuvable.
- `--json <fichier>` : toutes les lignes mesurées ; `--png <dossier>` : capture des questions en défaut.

Tout est mesuré dans une seule page (quelques secondes), avec les vrais composants, la vraie feuille de style et la vraie police du moteur. Limites : largeur de 375 px seulement, textes hors figures SVG, et cadre de l'exercice normal (le lecteur de donjon et l'examen blanc ont le leur).
