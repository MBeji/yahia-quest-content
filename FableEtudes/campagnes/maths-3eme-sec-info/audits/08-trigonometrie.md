# Audit — 08 Trigonométrie (`math-3eme-sec-info`)

34 questions re-résolues sans regarder les clés (sympy, balayage numérique des inéquations) : **34 clés justes et uniques**. `ordering` : un seul ordre valide. Fiche : § 2.8, p.193–216.

**0 BLOCKER · 6 MAJOR · 9 MINOR.** Énoncés, options et clés de M2 à M6, m2 et m3, et les textes de cours M1 et m4 à m7, ont été essayés ensemble sur une copie (pas les explications de M3 à M5, m1 à m3, ni m8 et m9) : `content:tranche --fresh --strict-lessons` donne 0 paire proche, 0 candidat gabarit, 0 clé la plus longue ; `content:check` vert ; mesure 375 px : 0 débordement.

## MAJOR

**M1 — cours, « La tangente d'un réel », piège : formule sans sa condition.** cos a / sin a n'existe pas si sin a = 0.
- ancien : `On passe par sin et cos : tg(π/2 − a) = cos a / sin a, soit 1/tg a quand tg a ≠ 0.`
- nouveau : `On passe par sin et cos. Si sin a ≠ 0, alors tg(π/2 − a) = cos a / sin a ; si de plus cos a ≠ 0, c'est 1/tg a.`

**M2 — `01-pratique` n° 4 : quasi-doublon** de `math-3eme-sec-sciences-exp/12-angles-orientes/quiz` n° 6 (mêmes couples (j⃗, −i⃗), (j⃗, i⃗), (i⃗, −j⃗)). Même type `multi`, nouveau contenu :
- énoncé : `(O, i⃗, j⃗) est un repère orthonormé direct.\nCoche tous les cas où (O, u⃗, v⃗) est aussi un repère orthonormé direct.`
- options : a `u⃗ = −i⃗ et v⃗ = −j⃗` · b `u⃗(3/5 ; 4/5) et v⃗(4/5 ; −3/5)` · c `u⃗(3/5 ; 4/5) et v⃗(−4/5 ; 3/5)` · d `u⃗(1 ; 0) et v⃗(1 ; 1)` · e `u⃗(0 ; −1) et v⃗(1 ; 0)`
- `answerKey.correct` : `["a", "c", "e"]`
- explication : `Si u⃗ a pour coordonnées (cos a ; sin a), le repère est orthonormé direct quand v⃗ correspond à a + π/2, donc quand v⃗ a pour coordonnées (−sin a ; cos a). C'est le cas de (3/5 ; 4/5) avec (−4/5 ; 3/5), de (0 ; −1) avec (1 ; 0) et de −i⃗ avec −j⃗. Avec v⃗(4/5 ; −3/5), le quart de tour est dans le sens indirect ; v⃗(1 ; 1) a pour norme √2.`

**M3 — `02-boss` n° 3 : quasi-doublon** de l'exemple « Retrouver cos α et sin α à partir de tan α = 2 » (`math-2eme-sec-sciences-info/14-trigonometrie/cours.md`, mêmes valeurs √5/5 et 2√5/5) et de l'exemple « tan θ = 3 avec cos θ < 0 » (sciences exp. ch. 13). Remplacer (difficulté 2) :
- énoncé : `Un réel x vérifie tg x = −4.\nQue vaut sin 2x ?`
- options : a `8/17` · b `−8/17` (clé) · c `−15/17` · d `−4/17` ; aucune étiquette
- explication : `cos²x = 1/(1 + tg²x) = 1/17. Comme sin x = tg x × cos x, on a sin 2x = 2 sin x cos x = 2 tg x cos²x = 2 × (−4) × 1/17 = −8/17. 8/17 oublie le signe de tg x, −4/17 oublie le facteur 2 et −15/17 est cos 2x.`

**M4 — `03-revision` n° 2 : quasi-doublon** de sciences exp. ch. 12 boss n° 2 (3π/4 et −π/3, même soustraction par Chasles ; aussi 3ᵉ math ch. 14 boss n° 4). Remplacer, Chasles reste évalué :
- énoncé : `[AC] est un diamètre d'un cercle trigonométrique et B est un point de ce cercle, avec :\nmes(AB⌢) ≡ 17π/5 [2π]\nQuelle est la mesure principale de BC⌢ ?`
- options : a `−12π/5` (étiquette `math.trig.mesure-principale-hors-intervalle`) · b `3π/5` · c `−2π/5` (clé) · d `2π/5`
- explication : `[AC] est un diamètre, donc mes(AC⌢) ≡ π [2π]. Par Chasles, mes(BC⌢) ≡ π − 17π/5 = −12π/5. On ajoute 2π : −2π/5. −12π/5 est hors de ]−π, π], 3π/5 est la mesure principale de BA⌢ et 2π/5 celle de CB⌢.`

**M5 — `04-defi` n° 7 : quasi-doublon de tâche** avec sciences exp. ch. 13 défi n° 2 (cos(3π/5) à partir de cos(π/5) : même calcul 3a = 2a + a). Remplacer (`numeric`, difficulté 3) :
- énoncé : `Un réel x vérifie sin 2x = 0,8.\nEn partant de (cos²x + sin²x)³, calcule cos⁶x + sin⁶x.`
- `answerKey.value` : `0.52`
- explication : `sin x cos x = 0,8/2 = 0,4, donc cos²x sin²x = 0,16. On développe le cube : 1 = cos⁶x + sin⁶x + 3cos²x sin²x (cos²x + sin²x). Donc cos⁶x + sin⁶x = 1 − 3 × 0,16 = 0,52.`

**M6 — cinq paires proches** (il en faut 0). Les tâches de 03#7, 04#4 et 01#7 diffèrent (encadrement de cos, second degré en sin, équation simple) : seule la phrase est commune. De même pour 01#8 et 03#4. Il suffit de reformuler :
| question | nouvel énoncé |
|---|---|
| `01-pratique` n° 8 | `Développe, puis simplifie pour x réel :\nsin(x + π/3) − sin(x − π/3)` |
| `03-revision` n° 3 | `On sait que sin x + cos x = 1/5.\nQue vaut sin 2x, en écriture décimale ?` |
| `03-revision` n° 4 | `Laquelle de ces écritures est égale à 8 sin²x cos²x, quel que soit x ?` |
| `03-revision` n° 7 | `Pour quels réels x de ]−π, π] le nombre 4cos²x − 3 est-il négatif ou nul ?` |
| `04-defi` n° 4 | `Résous dans ]−π, π], en posant s = sin x :\ncos 2x + 3 sin x − 2 ≥ 0` |

Options, clés et explications inchangées. La phrase de `01-pratique` n° 7 reste. La paire 03#3/04#7 disparaît avec M5.

## MINOR

**m1 — `03-revision` n° 5, explication confuse** (tg(5π/4) vaut 1, pas −1).
- ancien : `5π/4 a la bonne tangente avec le signe opposé et sort de ]0, π[`
- nouveau : `5π/4 a pour tangente 1 et sort de ]0, π[`

**m2 — `01-pratique` n° 1 : proche de 2ᵉ année ch. 09 pratique** (longueur d'un arc). Passer en grades, unité propre à ce chapitre et absente des exercices.
- énoncé : `80°` → `80 grades` ; `answerKey.value` : `40` → `36`
- explication : `80 grades = 80π/200 = 2π/5 radians. La longueur vaut L = 90 × 2π/5 = 36π mètres, donc k = 36. Lire 80 degrés donnerait 40.`

**m3 — `01-pratique` n° 7 : ensemble déjà donné** dans un `::: verifie` de sciences exp. ch. 13 (sin x = −1/2 pour −π/6 et −5π/6). Changer les données :
- équation : `2 sin x + 1 = 0` → `2 sin x + √3 = 0`
- options : a `{−π/3 ; π/3}` (`famille-de-solutions-oubliee`) · b `{−2π/3 ; −π/3}` (clé) · c `{−π/3 ; 4π/3}` (`bornes-hors-de-l-intervalle`) · d `{−5π/6 ; −π/6}`
- explication : `sin x = −√3/2 = sin(−π/3), donc x = −π/3 + 2kπ ou x = 4π/3 + 2kπ. Dans ]−π, π], la seconde famille donne −2π/3. {−π/3 ; 4π/3} laisse 4π/3 hors de l'intervalle, {−π/3 ; π/3} applique la règle du cosinus et {−5π/6 ; −π/6} résout sin x = −1/2.`

**m4 — cours, « Arcs orientés » : la notation AB⌢ est employée sans être introduite.**
- ancien : `L'**arc orienté** d'origine A et d'extrémité B est parcouru dans le sens direct. Si L est sa longueur, ses **mesures** sont les réels L + 2kπ, k ∈ ℤ.`
- nouveau : `L'**arc orienté** d'origine A et d'extrémité B, noté AB⌢, est parcouru dans le sens direct. Si L est sa longueur, ses **mesures**, notées mes(AB⌢), sont les réels L + 2kπ, k ∈ ℤ.`

**m5 — cours, « Inéquations » : rien sur les inégalités strictes, évaluées au boss n° 4.**
- ancien : `Pour ≥, on colorie l'autre côté de la droite.`
- nouveau : `Pour ≥, on colorie l'autre côté de la droite. Pour < ou >, les bornes sont exclues.`

**m6 — cours, « Addition » : exemple cos(π/12) identique** (mêmes étapes, même accroche) à ceux des ch. 15 (math) et 13 (sciences exp.). Passer au sinus :
- `peut-on en tirer son cosinus ?` → `peut-on en tirer son sinus ?`
- `::: exemple Calculer cos(π/12)` → `::: exemple Calculer sin(π/12)`
- `2. On prend la formule de cos(a − b), qui porte un signe +.` → `2. On prend la formule de sin(a − b), qui porte un signe −.`
- `3. cos(π/12) = (1/2)(√2/2) + (√3/2)(√2/2), soit (√2 + √6)/4.` → `3. sin(π/12) = (√3/2)(√2/2) − (1/2)(√2/2), soit (√6 − √2)/4.`

**m7 — cours, « Angles associés », `::: verifie` : cos(x + 3π) est l'exemple du ch. 15 (math).**
- `Simplifie cos(x + 3π).` → `Simplifie sin(x − 5π).`
- `On retire 2π : il reste cos(x + π), qui vaut −cos x.` → `On ajoute 6π : il reste sin(x + π), qui vaut −sin x.`

**m8 — résumé : vocabulaire du manuel.** `**Addition et double**` → `**Addition et multiplication par deux**`.

**m9 — séparateur d'intervalle.** Le chapitre écrit `]−π, π]`, mais `]−1 ; 1[` au défi n° 3 ; la consigne et le ch. 07 mettent `;`. Remplacer `, ` par ` ; ` dans tous les intervalles (cours, résumé, énoncés, options, explications, y compris les textes proposés ici), sans toucher aux virgules de phrase ni aux repères (O, i⃗, j⃗). Non essayé sur la copie : relancer les gates après.

## Points de l'auteur

1. **tg(π/2 − a)** : dans le périmètre. La fiche fait juger « tg(π/2 − x) = tg x » (auto-évaluation p.206), et la formule se déduit des angles associés ; le mot « cotangente » n'apparaît pas. Suffisant pour le boss n° 6, dont l'explication refait le passage. Seule la condition manquait (M1).
2. **Paires proches** : M5 et M6.
3. **Gabarit** : faux positif. Ch. 06 n° 3 : signe d'un polynôme ; ch. 07 n° 4 : élévation au carré ; ici, lecture d'arcs. Le candidat disparaît avec M6.
4. **Section à 61 lignes** : rien à faire. Le contrôle (`qa-lesson-checks.ts`, C-6) exclut les lignes vides et les SVG ; les 61 lignes brutes comptent aussi la clôture 🏆. Aucun avertissement sur ce chapitre.

## Contrôles

- **Figures** : les 7 regardées en PNG, angles recalculés depuis les coordonnées. M de la pratique n° 5 est à 150° ; frontières à ±60° ; N aligné avec O et M ; symétries exactes. Légendes conformes, rien de coupé, pas de fuite de clé.
- **375 px** : 0 débordement (198 éléments), et 0 sur la copie corrigée (211).
- **Cours et résumé** : exemples, tableaux, pièges et `::: verifie` refaits, justes hors M1. tg(π/6) = √3/3. Ni « tan », ni « duplication », ni angle orienté de vecteurs.
- **Conditions de tg** : « quand chaque tangente écrite existe » couvre bien a + b, a − b et 2a.
- **Quiz n° 3** : −x et π + x ont le même sinus (−sin x). Accepté : ce sont les deux erreurs naturelles, et l'équivalence demande déjà les formules évaluées.
- **Doublons** : énoncés des ch. 14-15 (3ᵉ math), 12-13 (sciences exp.), 06 (techniques), 14 (2ᵉ année) et 07 (ce sujet) lus un par un ; motifs cherchés dans tous les `content/math*`. Les questions de remplacement n'y figurent pas. Les plus proches : sin 2a depuis sin a ou cos x avec quadrant (sciences exp. ch. 13 quiz n° 4, 3ᵉ math ch. 15 boss n° 5), alors que M3 part de tg x, sans quadrant.
- **Étiquettes** : après corrections, chaque entrée de `coursePitfalls` reste portée par un distracteur.

## Verdict

**À corriger avant merge** : M1 à M6, puis m1 à m9. Contre-vérification utile sur M2 à M5, m2, m3 et m9, puis gates et 375 px.

## Contre-vérification

Portée : le diff depuis `d13d65767`, et lui seul. M1 à M6 et m1 à m9 sont tous appliqués.

- **Questions remplacées ou retouchées** : refaites par calcul, clés justes et uniques. Pratique n° 1 (36), n° 4 (a, c, e : produit scalaire nul, normes 1, sens direct), n° 7 ({−2π/3 ; −π/3}), n° 8 (√3 cos x) ; boss n° 3 (−8/17) ; révision n° 2 (−2π/5), n° 3 (−0,96), n° 4 (1 − cos 4x), n° 7 (deux arcs) ; défi n° 4 ([π/6 ; 5π/6]), n° 7 (0,52).
- **Erreurs citées** : chacune redonne son distracteur (boss n° 3 : cos 2x = −15/17, sin x cos x = −4/17 ; révision n° 2 : BA⌢ → 3π/5, CB⌢ → 2π/5 ; pratique n° 7 : sin x = −1/2 → {−5π/6 ; −π/6}). Révision n° 5 : explication corrigée.
- **Conditions de tg** : cours (définition, piège, propriétés) et résumé justes.
- **Cours** : sin(π/12), sin(x − 5π), notation AB⌢ et bornes exclues justes et cohérents avec le reste.
- **Déjà résolu dans un cours ?** Non pour les questions (cours et résumés de tous les `content/math*`). L'exemple sin(π/12) existe dans sciences exp. ch. 14, mais par les nombres complexes : autre méthode, accepté.
- **m9** : plus aucun intervalle à virgule ; repères (O, i⃗, j⃗), couples, ensembles et virgules de phrase intacts ; JSON valides, Prettier vert.
- **Gates** : `content:tranche --strict-lessons` 0 paire proche, 0 gabarit, 0 clé la plus longue ; `content:check` vert ; `content:qa:strict` sans avertissement sur ce chapitre.
- **375 px** : 215 éléments mesurés, 0 débordement.

**Verdict : PUBLIABLE.** Aucun défaut restant.
