# Audit du chapitre 13 : Produit scalaire dans le plan (`math-3eme-sec-math`)

Audit du 2026-12-25, contexte vierge. 30 questions (quiz 6, pratique 6, boss 6, révision 6, défi 6), 8 notions, 8 figures.

**Bilan : 0 BLOCKER · 5 MAJOR · 10 MINOR. Aucune clé fausse. Verdict : à corriger (M1 à M5), puis bon à livrer.**

## Méthode

- Énoncés lus sans clé, réponses écrites, puis comparées : 30/30 identiques.
- Recalcul par coordonnées (sympy, fractions exactes), script hors dépôt.
- Figures rendues par chromium et regardées une par une.
- `content:check` passe ; `content:qa:strict` et `content:figures:check` : aucune ligne sur le chapitre 13. Clé strictement la plus
  longue : 0/12 ; strictement la plus courte : 1/12 (boss Q3).

## Points demandés

1. **Défi Q1 : pas un doublon du cours.** L'exemple du carré prouve (AI) ⊥ (DJ) avec des milieux ; ici les points sont au tiers,
   l'énoncé ne dit pas que les droites sont perpendiculaires, et il faut ensuite projeter B sur (AE) (AK × AE = AB²). La première
   étape réemploie la méthode du cours, la seconde est nouvelle. Difficulté 3 justifiée. À garder.
2. **Puissance d'un point** : formule et preuve présentes, suffisantes pour le défi Q2, sauf le signe, que la question utilise (m1).
   **MA = kMB** : insuffisant pour le défi Q4, le cours ne dit ni comment chaque facteur se réduit ni où sont G et G' (M4).
3. **Clés** : toutes justes. **Figures** : toutes justes (détail plus bas).
4. **Doublons** : un avec la 2ᵉ, chapitre **14** (hors de la liste donnée), M1. Rien dans 05, 06, 15, 20 ni dans le Bac 15 : la question 1
   du quiz du Bac 15 (vecteur orthogonal, dans l'espace) est la voisine la plus proche de la pratique Q5, geste élémentaire, accepté.
5. **Anticipation** : aucune. Angles géométriques seulement (rien du 14), rien de l'espace (rien du 22) ; « Al-Kashi » n'est pas nommé.

## MAJOR

### M1. `exercices/02-boss.json` Q4 : doublon re-chiffré de la 2ᵉ
`math-2eme-sec-sciences-info/14-trigonometrie`, boss Q6 : AB = 5, AC = 8, BC = 7, angle Â (π/3). Ici AB = 4, AC = 5, BC = √21, angle
BÂC (π/3) : même geste, même réponse, difficulté 2 dans un boss. Changer la tâche :

- énoncé : « u⃗ et v⃗ sont deux vecteurs de norme 1 tels que u⃗ + 2v⃗ et 5u⃗ − 4v⃗ sont orthogonaux. Quelle est la mesure de l'angle
  géométrique entre u⃗ et v⃗ ? »
- options : π/3 (clé) ; π/6 ; 2π/3 ; π/2. `difficulty` : 3.
- explication : « (u⃗ + 2v⃗).(5u⃗ − 4v⃗) = 5‖u⃗‖² + 6 u⃗.v⃗ − 8‖v⃗‖² = 6 u⃗.v⃗ − 3. Ce réel est nul, donc u⃗.v⃗ = 1/2. Les normes valent 1 :
  cos θ = 1/2 et θ = π/3. »

### M2. `exercices/03-revision.json` Q2 : rejoue un `::: verifie` avec les mêmes nombres
Le `::: verifie` « une longueur » (Normes) porte le triangle 3, 5, 7 et affiche « AB⃗.AC⃗ = −7,5 » : c'est la réponse demandée.
La révision Q4 emploie elle aussi 3, 5 et 7. Correction :

- énoncé : « u⃗ et v⃗ vérifient ‖u⃗‖ = 5, ‖v⃗‖ = 6 et ‖u⃗ − v⃗‖ = 9. Calculer u⃗.v⃗. » ; clé **−10** ;
- explication : « 81 = 25 + 36 − 2 u⃗.v⃗, donc u⃗.v⃗ = (61 − 81)/2 = −10. »

### M3. `exercices/03-revision.json` Q6 : mêmes étapes que le `::: verifie` « retrouver le projeté »
Le `::: verifie` : produit −10, OA = 5, donc H à 2, du côté opposé. La question : produit −8, AB = 4, donc H à 2, du côté opposé. Garder la
figure et changer la tâche (idée du manuel, ex. 14, 2) :

- énoncé : « Les points R, P, A, Q et B sont placés sur la droite (AB) comme sur la figure, avec AB = 4. Quel est l'ensemble des points M
  du plan tels que −8 ≤ AM⃗.AB⃗ ≤ 8 ? » (SVG inchangé) ;
- options : « La bande limitée par les perpendiculaires à (AB) en P et en Q » (clé) ; « La bande limitée par les perpendiculaires à (AB)
  en A et en Q » ; « La bande limitée par les perpendiculaires à (AB) en R et en B » ; « Le disque de diamètre [PQ], c'est-à-dire de centre
  A et de rayon 2 ». Sans étiquette (`projete-signe-oublie` reste portée par la pratique Q3) ;
- explication : « Soit H le projeté de M sur (AB) : AM⃗.AB⃗ = AH⃗.AB⃗. La valeur 8 donne AH = 8/4 = 2 du côté de B, donc H en Q. La valeur −8
  donne H en P. Entre les deux, H décrit [PQ] : M décrit la bande limitée par les perpendiculaires à (AB) en P et en Q. »

### M4. `cours.md`, « Aller plus loin » : méthode MA = kMB trop elliptique pour le défi Q4
« Chaque facteur se réduit avec un barycentre » ne donne ni la réduction, ni la place de G et G', que la question exige. Remplacer le
paragraphe par :

> **Aller plus loin.** Soit k > 0 et k ≠ 1. On factorise : MA² − k²MB² = (MA⃗ − kMB⃗).(MA⃗ + kMB⃗). Soit G le barycentre de (A, 1), (B, −k)
> et G' celui de (A, 1), (B, k). Alors MA⃗ − kMB⃗ = (1 − k) MG⃗ et MA⃗ + kMB⃗ = (1 + k) MG'⃗, donc MA² − k²MB² = (1 − k²) MG⃗.MG'⃗. Ainsi
> MA = kMB équivaut à MG⃗.MG'⃗ = 0 : M décrit le cercle de diamètre [GG']. On place les deux points sur (AB) avec
> AG⃗ = (k/(k − 1)) AB⃗ et AG'⃗ = (k/(k + 1)) AB⃗.

(À poser en paragraphe ordinaire, sans citation.) Ne pas ajouter d'exemple chiffré : il rejouerait le défi Q4. Dans l'explication du défi
Q4, remplacer « Or AG = 12 et AG' = 4 » par « Or AG⃗ = 2AB⃗ et AG'⃗ = (2/3)AB⃗, soit AG = 12 et AG' = 4 ».

### M5. `quiz.json` Q6 : explication qui cite les options par leur rang
« Les trois premières sont des propriétés du cours » : les options sont mélangées à l'affichage, la phrase devient fausse. Remplacer par :
« La symétrie, (αu⃗).(βv⃗) = αβ(u⃗.v⃗) et u⃗.u⃗ = ‖u⃗‖² sont des propriétés du cours. » (suite inchangée).

## MINOR

- **m1. `cours.md`, puissance d'un point** : signe absent, alors que le défi Q2 en dépend. Ajouter à la fin du paragraphe : « Ce réel est
  positif si M est à l'extérieur du cercle, négatif si M est à l'intérieur (M est alors entre A et B), nul si M est sur le cercle. » Et
  justifier l'étape : « L'angle en B est droit, donc E se projette en B sur (AB) et MA⃗.MB⃗ = MA⃗.ME⃗. »
- **m2. `04-defi.json` Q2** : MO = 3, R = 5 et MA = 2 = R − MO : la droite est forcément le diamètre, donc MB = 10 − 2 sans la puissance.
  Prendre R = 7, MO = 5, MA = 3 ; clé **8** inchangée. Explication : « MA⃗.MB⃗ = MO² − R² = 25 − 49 = −24. M est à l'intérieur du cercle,
  entre A et B : −3 × MB = −24 et MB = 8. »
- **m3. `01-pratique.json` Q3** : l'étiquette `produit-scalaire-sans-cosinus` est sur « −30 » ; l'erreur décrite mène à 5 × 6 = « 30 ».
  La déplacer sur l'option « 30 ».
- **m4. `01-pratique.json` Q5** : « Les trois autres donnent −13, 12 et 5 » suit l'ordre du fichier. Écrire « (−3, 2) donne −13, (2, −3)
  donne 12 et (3, 2) donne 5 ».
- **m5. Clés mal réparties** : les 12 QCM ont la clé `a`, et les deux `multi` ont a, b, c. Sans effet pour l'élève (mélange à
  l'affichage), mais contraire au brief. Proposition : b pour quiz Q1, pratique Q3, révision Q3 ; c pour quiz Q3, pratique Q5, boss Q3 ;
  d pour pratique Q1, boss Q6, révision Q6 ; a pour les trois autres ; quiz Q6 en a, c, e ; défi Q5 en b, c, e.
- **m6. `cours.md`, orthogonalité** : « Ce calcul donne aussi un résultat utile » est faux, l'égalité des quatre points ne vient pas du carré.
  Écrire : « En développant, on obtient un autre résultat utile. »
- **m7. `cours.md`, verifie de Cauchy-Schwarz** : le titre « avec des composantes connues » ne correspond pas, aucune composante n'est donnée.
  Écrire « À toi : reconnaître un cas d'égalité ».
- **m8. `cours.md`, retenir des lignes de niveau** : « conduisent à un cercle » est en absolu. Écrire « conduisent à un cercle de centre I
  (ou à I seul, ou à l'ensemble vide) ».
- **m9. `02-boss.json` Q3** : difficulté 2 dans un boss, seule clé strictement la plus courte. Passer à 3 (développer, puis résoudre une
  équation du second degré).
- **m10. `resume.md`** : MA = kMB, testé au défi, n'y est pas. Ajouter : « **MA = kMB** (k > 0, k ≠ 1) : cercle de diamètre [GG'], G
  barycentre de (A, 1), (B, −k) et G' de (A, 1), (B, k). »

## Clés recalculées

| Fichier  | Q1   | Q2   | Q3              | Q4                  | Q5                     | Q6                |
| -------- | ---- | ---- | --------------- | ------------------- | ---------------------- | ----------------- |
| quiz     | −18  | −150 | ]π/2, π]        | −7                  | l1-r1 … l4-r4          | a, b, c           |
| pratique | 25   | −12  | −12             | 29                  | (4, 6)                 | 12 ; 6 ; 0 ; −6   |
| boss     | 5    | 4    | m = 2 ou m = 3  | π/3                 | 18                     | 0                 |
| révision | 8    | −7,5 | 13              | 19                  | −16                    | perpendiculaire en P |
| défi     | 32,4 | 8    | 8               | AC = 8 et r = 4     | a, b, c                | 18                |

Aucun distracteur n'est vrai. Les valeurs proposées en M1, M2, M3 et m2 ont été recalculées.

## Cours et figures

- Tous les encadrés du manuel sont là avec leurs hypothèses ; la distributivité est annoncée admise. Exemples et `::: verifie` justes.
- Figures : 60° et le rapport 4/3 exacts ; parallélogramme 3/2 à 60° ; angle droit du carré au bon point ; H à la verticale de B dans les deux
  cas ; AH = 2 pour AB = 5 ; cercle de rayon 3 pour AB = 4 ; pratique Q3 à l'échelle (6, 2, 5) ; graduation de la révision Q6 exacte.
  Aucune étiquette superposée, aucune clé révélée.

## Contre-vérification (2026-12-25)

**Verdict : CONFORME.** Les 5 MAJOR et les 10 MINOR sont corrigés, constaté sur les fichiers. Aucune retouche faite par l'auditeur.

- **Clés et étiquettes** : les 12 QCM et les 2 `multi` relus un par un après déplacement des options ; chaque clé désigne la bonne valeur,
  chaque étiquette (quiz Q1, pratique Q1 et Q3, boss Q6, révision Q5) est sur le distracteur que l'erreur produit. Répartition : 3 a, 3 b,
  3 c, 3 d ; quiz Q6 = a, c, e ; défi Q5 = b, c, e. Aucune explication ne cite une option par son rang. Les cinq `coursePitfalls` sont
  toutes portées.
- **Recalcul par coordonnées** : boss Q4 (seul π/3 annule le produit) ; révision Q2 = −10 ; révision Q6, abscisse de H entre −2 et 2, donc
  de P à Q ; défi Q2, MB = 8 sur une corde qui n'est plus un diamètre. Explications justes ; aucun distracteur vrai.
- **M4** : (MA⃗ − kMB⃗) = (1 − k) MG⃗, (MA⃗ + kMB⃗) = (1 + k) MG'⃗ et les places de G et G' vérifiées en calcul littéral. Pour k = 2 et AB = 6 :
  AG = 12, AG' = 4, d'où AC = 8 et r = 4. L'élève peut faire le défi Q4 avec le seul cours.
- **Cours et résumé** : m1, m6, m7, m8, m10 posés, cohérents entre eux. Les 8 figures sont identiques à celles de l'audit.
- **Clé strictement la plus longue** : 0/12 ; la plus courte : 1/12 (boss Q3, un caractère d'écart, sans portée).
- **Gates** : `content:check`, `content:figures:check` et `content:tranche` passent. `content:qa:strict` sort en 1 (26 erreurs), aucune ligne
  sur le chapitre 13.
