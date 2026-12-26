# Audit, chapitre 09 : Suites réelles (`content/math-3eme-sec-math/09-suites-reelles`)

Auditeur en contexte vierge. Fiche : `parts/09.md`. Rendu des figures : `/tmp/claude-0/s/076569942386/scratchpad/audit-09/q.png`.

**Bilan : 0 BLOCKER, 3 MAJOR, 11 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales, rédigées
ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 résolues avant lecture des clés, puis comparées : 30 identiques (une seule clé, celle de
  `01-pratique.json` Q1, avait été entrevue avant). Résolution à la main ; le bassin, le seuil 3,99, l'encadrement de √26 et la suite de π
  refaits en Python. Aucun distracteur n'est vrai.
- **Clé la plus longue** : 0 QCM sur 11 ; la plus courte : 1 (boss Q2). Positions : a 2, b 4, c 3, d 2.
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 7 notions ; les trois encadrés du manuel sont présents.
- **Figures** : les 4 SVG rendues dans chromium et regardées. Tracés justes, pas de chevauchement, clé non donnée.
- **Gates** : `content:check` passe ; `content:qa:strict` et `content:figures:check` ne signalent rien sur ce chapitre.

## Points à juger

- **Coquille « minorée »** : confirmée par la fiche (p.161, « u_n ≤ m [sic] »). L'énoncé du cours (uₙ ≥ m) est juste. La remarque est
  utile, mais elle ne dit ni la page ni ce qui est imprimé (m1).
- **Rappels de 2ᵉ** : justes et courts. Il manque uₙ = u₀ + nr et uₙ₊₁ = q × uₙ, et la somme arithmétique est mal rangée (m2).
- **Rectangles** (boss Q3) : hauteurs non définies (M1). **Polygones** (défi Q6) : le calcul est possible, mais rₙ et r′ₙ ne sont pas
  définis (m3). L'aire de la révision Q1 est définie en entier.
- **Doublons** : aucun avec `10-suites-arithmetiques`, `11-suites-geometriques` ni `math-bac-math/02-suites-reelles` (énoncés comparés,
  hors la même fonction x/2 + 3, voir m11). **Deux avec le chapitre 10** (M2, M3).
- **Anticipation du chapitre 10** : aucune. Ni limite, ni convergence, ni « tend vers » dans le chapitre.

## MAJOR

**M1. `02-boss.json` Q3 : énoncé incomplet.** Les hauteurs des rectangles ne sont données que dans l'explication, et le cours n'en parle
pas. Sans elles, Sₙ − sₙ n'est pas déterminé. Remplacer l'énoncé par (clé 800 et explication inchangées) :
« Soit f(x) = 4 − x², décroissante sur [0, 2]. On découpe [0, 2] en n intervalles de longueur 2/n. Sur chacun, on construit deux
rectangles : leurs hauteurs sont les valeurs de f aux deux bouts de l'intervalle. sₙ est la somme des aires des petits rectangles, Sₙ celle
des grands, et l'aire A sous la courbe vérifie sₙ ≤ A ≤ Sₙ. Quel est le plus petit n tel que Sₙ − sₙ ≤ 0,01 ? »

**M2. `02-boss.json` Q1 : même question que `10-limites-suites-reelles/exercices/02-boss.json` Q1.** Même geste (quotient homographique,
écart à l'asymptote inférieur à 0,01, plus petit rang). De plus, quatre questions du chapitre demandent un « plus petit n ». Le chapitre 10
en a besoin pour la définition de la limite ; remplacer ici par (`numeric`, d3) :
- énoncé : « On pose uₙ = (3n + a)/(n + 2) pour tout entier naturel n, où a est un entier. Quelle est la plus grande valeur de a pour
  laquelle la suite (uₙ) est croissante ? » ; réponse : 6 ;
- explication : « uₙ₊₁ − uₙ = (6 − a)/((n + 2)(n + 3)). Le dénominateur est positif, donc la suite est croissante si a ≤ 6. Pour a = 6, elle
  est constante, donc croissante au sens de la définition. »

**M3. `02-boss.json` Q5 : même question que `10-limites-suites-reelles/exercices/02-boss.json` Q5.** Même suite d'étapes
(uₙ₊₁ = auₙ + b, suite auxiliaire, premier rang sous un seuil). La méthode est enseignée ici : garder celle-ci et changer celle du
chapitre 10. À transmettre à son auteur ; rien à poser dans le chapitre 09.

## MINOR

**m1. `cours.md`, remarque sur la coquille.** Écrire : « Si tu as le manuel : page 161, la définition de « minorée » est imprimée avec
uₙ ≤ m. C'est une coquille, il faut lire uₙ ≥ m. »

**m2. `cours.md`, rappels de 2ᵉ.** Sortir la somme arithmétique de l'encadré « Trois méthodes » et la placer dans l'introduction : « Rappel
de deuxième année : si (uₙ) est arithmétique de raison r, uₙ₊₁ = uₙ + r et uₙ = u₀ + nr. La somme de termes consécutifs vaut (nombre de
termes) × (premier + dernier)/2. » Dans le rappel géométrique, commencer par : « Si uₙ₊₁ = q × uₙ pour tout n, (uₙ) est géométrique de
raison q et uₙ = u₀ × qⁿ. » La méthode de la suite auxiliaire s'appuie sur cette définition.

**m3. `04-defi.json` Q6 : rₙ et r′ₙ non définis, et simple application numérique des données du manuel (ex. 19).** Remplacer par :
- énoncé : « Un polygone régulier à n côtés a pour périmètre 2. rₙ est le rayon du cercle qui passe par ses sommets, r′ₙ celui du cercle
  tangent à ses côtés. On admet que 1/rₙ < π < 1/r′ₙ, r′₂ₙ = (rₙ + r′ₙ)/2 et r₂ₙ = √(rₙ × r′₂ₙ). On donne r₄ = √2/4 et r′₄ = 1/4. Parmi
  n = 4, 8, 16, 32, quel est le premier pour lequel 1/r′ₙ − 1/rₙ < 0,1 ? » ; réponse : 16, sans tolérance ;
- explication : « Pour n = 4, l'écart est 4 − 2√2 ≈ 1,17. Pour n = 8, r′₈ ≈ 0,3018 et r₈ ≈ 0,3266 : 3,314 − 3,061 ≈ 0,25. Pour n = 16,
  r′₁₆ ≈ 0,3142 et r₁₆ ≈ 0,3204 : 3,183 − 3,121 ≈ 0,06. Donc n = 16. »

**m4. `quiz.json` Q4 d : distracteur absurde.** « Elle croît dès le rang 0 » est contredit par u₁ = −7 dans l'énoncé. Remplacer par « Elle
décroît jusqu'au rang 3, puis croît », étiquette `variations-jugees-sur-les-premiers-termes` (faux : u₄ = −16 < u₃).

**m5. `quiz.json` Q6 et `04-defi.json` Q4 : même récurrence 3uₙ − 8.** Changer le quiz : u₀ = 4 et uₙ₊₁ = 2uₙ − 3, réponse 11. Explication :
« u₁ = 2 × 4 − 3 = 5, puis u₂ = 2 × 5 − 3 = 7, puis u₃ = 2 × 7 − 3 = 11. »

**m6. `01-pratique.json` Q3, étiquettes de a et d.** 5²ⁿ⁺³ vient justement de « remplacer n par n + 1 », ce que l'étiquette
`indice-et-terme-confondus` recommande ; 5²ⁿ⁺² vient d'un + 1 posé sur l'exposant. Retirer l'étiquette de ces deux options.

**m7. `cours.md`, définition de « Suite récurrente ».** Trop étroite : la suite des droites du manuel (dₙ = dₙ₋₁ + n − 1) et celle du défi Q2
dépendent aussi de n. Ajouter : « La relation peut aussi contenir n, par exemple uₙ₊₁ = uₙ + n. »

**m8. `cours.md`, `retenir` de « Suites récurrentes ».** Il encadre le principe de récurrence, que le manuel emploie sans l'encadrer (⛔ de la
fiche), et ne résume pas la notion. Écrire : « Suite récurrente : chaque terme se calcule à partir du précédent. Pour prouver une
propriété, vérifie le premier terme, puis le passage d'un terme au suivant. »

**m9. `cours.md`, premier exemple, étape 2.** Phrase bancale. Écrire : « Pour n = 5, le terme n'existe pas. La suite est donc définie à partir
du rang 6. »

**m10. `02-boss.json` Q4, explication.** 4 + (−5)ⁿ/6ⁿ n'est pas géométrique. Ajouter après « 2/3 » : « ajouter 4 ne change pas le fait d'être
bornée ».

**m11. `cours.md`, exemple et figure de récurrence.** uₙ₊₁ = uₙ/2 + 3 est aussi la suite des six épisodes de
`math-bac-math/02-suites-reelles` (mission histoire), avec u₀ = 0, et le même majorant 6. Ce n'est pas une question en double ; facultatif : ne rien
changer, ou prendre f(x) = x/2 + 2 (majorant 4) en recalculant la figure.

## Après correction

Les réponses proposées (6, 16, 11) ont été recalculées. Les remplacements n'ont pas été posés sur une copie : relancer les gates.

## Contre-vérification

**Verdict : NON CONFORME. 1 MAJOR nouveau, une seule ligne à corriger ; conforme dès qu'elle est posée.** 0 BLOCKER.

**MAJOR (introduit par la correction m11). `cours.md`, exemple « Prouver une propriété pour tout n », étape 2 (ligne 216).** Il reste
l'ancien majorant : « Si uₙ ≤ 6 pour un entier n, alors uₙ₊₁ ≤ 4/2 + 2 = 4 ». La déduction est fausse (uₙ = 6 donne uₙ₊₁ = 5) et la preuve ne
tient plus. Écrire : « 2. Si uₙ ≤ 4 pour un entier n, alors uₙ₊₁ ≤ 4/2 + 2 = 4. » Laissé en l'état : la consigne limite l'auditeur aux MINOR.

- **M1, M2, m1 à m10** : relus sur les fichiers, tous traités. **m11** : étapes 1, 3 et 4 justes, résumé non concerné ; reste l'étape 2.
- **M3** : ouvert côté chapitre 10. Au moment de cette lecture, son boss Q5 est inchangé (0,4uₙ + 9, plus petit n).
- **Clés refaites** : boss Q1 = 6 (test des entiers a par script), boss Q3 = 800 (799 ne suffit pas), défi Q6 = 16 (écarts 1,17 ; 0,25 ; 0,06),
  quiz Q6 = 11, quiz Q4 = c. Explications et étiquettes justes.
- **Figure** : coordonnées recalculées (u₁ = 2,5 ; u₂ = 3,25 ; point fixe 4) et rendue, juste. MINOR corrigé par l'auditeur : le « x » touchait le
  bout de l'axe, décalé de 5 unités.
- **Doublons des questions nouvelles** : aucun trouvé (recherche par mots-clés dans les chapitres 01 à 08 et 10, la 2ᵉ et le Bac). Les
  encadrements par rectangles du Bac (chapitres 06 et 07) demandent un encadrement pour deux intervalles, pas un nombre d'intervalles.
- **Gates** : `content:check`, `content:figures:check`, `content:qa:strict` et `content:tranche` rendent 0 ; clé la plus longue 0.

**Levée du MAJOR (session de campagne, 2026-12-25)** : `cours.md` ligne 216 corrigée comme rédigé (« Si uₙ ≤ 4 pour un entier n, alors
uₙ₊₁ ≤ 4/2 + 2 = 4 »), exemple relu en entier : les quatre étapes sont justes. M3 se règle dans le chapitre 10. **Chapitre CONFORME.**
