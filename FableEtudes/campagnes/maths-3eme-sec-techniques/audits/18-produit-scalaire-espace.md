# Audit — 18-produit-scalaire-espace (3ème Sciences techniques, fiche § 2.18)

**Verdict : ne part pas** (0 BLOCKER, 6 MAJOR, 7 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues d'après un extrait sans clés, puis comparées ; les résultats calculables refaits avec sympy : **0 clé fausse**, aucune double réponse juste, explications justes. Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 5 figures (toutes au cours) rendues dans Chromium et regardées.

Contrôles sur le chapitre tel quel : `content:qa:strict` sans signalement et `content:tranche --strict-lessons` vert ; clé strictement la plus longue 2/30 ; clés a 7 · b 8 · c 7 · d 8 ; 0 paire proche.

**Contrôle des corrections.** M1 à M6 et m1 à m7 ont toutes été passées dans les contrôles sur une copie hors dépôt, appliquées **ensemble**, aucune isolément. Copie corrigée : `/tmp/claude-0/s/353442659350/scratchpad/audit-18-produit-scalaire-espace/copie/engine/content/math-3eme-sec-techniques/18-produit-scalaire-espace/` (6 fichiers changés, `chapter.json` et `resume.md` inchangés) ; `/tmp/claude-0/s/353442659350/scratchpad/audit-18-produit-scalaire-espace/fix.py` y applique tout. Sur cette copie : `content:check`, `content:qa:strict` (rien sur ce chapitre), `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON du chapitre) verts ; clé la plus longue 1/30, la plus courte 5/30 ; clés a 7 · b 8 · c 7 · d 8 ; 0 paire proche. Les questions neuves à calcul et le nouvel exemple ont été recalculés avec sympy (quiz Q3, sans calcul, vérifiée par raisonnement), puis les six questions neuves relues face aux exemples, pièges, cas limites et `::: verifie` du cours corrigé, et aux autres questions.

## Points demandés

- **Signes et valeurs absolues** : justes partout. Boss Q4 garde les deux solutions ; pratique Q6 compare bien des valeurs absolues (7, 3, 2, 4) ; la distance point–droite est juste par les deux voies.
- **Ensembles de points** : hypothèses présentes (u⃗ ≠ 0⃗, A ≠ B, (a, b, c) ≠ 0). L'exemple MA² − MB² = 4 est juste.
- **Repère orthonormé** : manque dans 14 énoncés (M6).
- **Questions réécrites** : quiz Q4, pratique Q6, révision Q4 et Q6 ont chacune une clé juste et unique. Révision Q4 est trop proche d'une question du Bac et de pratique Q5 (m1).
- **Rejeu signalé par l'auteur** : pratique Q1 (M1), quiz Q1 (M3), quiz Q3 (M4) sont confirmées. M2 et M5 n'étaient pas signalées.
- **Défi Q1** : la méthode suffit. « Décomposer par Chasles sur des arêtes de même origine » donne AB⃗.CD⃗ + AC⃗.DB⃗ = −AD⃗.BC⃗ en deux lignes. Le cours ne montrait pourtant aucune décomposition sur deux arêtes opposées : m2 l'ajoute sans donner l'identité.
- **Figures** : points refaits en coordonnées (perspective commune, profondeur (0,394 ; −0,3075) par unité). Tétraèdre régulier exact, angles droits exacts. Traits cachés justes : [DA], [DC], [DH] et [AG] du pavé ; [BD] et [BI] du tétraèdre ; la partie de D derrière Q. Aucun U+20D7 dans un `<text>`. Deux défauts d'étiquettes (m6).
- **Chapitre 14** : M1, M2, M3, M5.
- **Chapitre 17** : pas de doublon.
- **Bac, chapitres 12 et 13, missions d'examen et cours compris** (énoncés et réponses lus ; pour les questions à figure, l'énoncé et non la réponse) : seul m1 est à changer. Parallèles gardés : boss Q4 / 13 défi Q6 (là-bas plan tangent à une sphère, paramètre dans le plan) ; révision Q5 / 13 boss Q3 (là-bas le projeté, sur un autre plan) ; pratique Q4 / 13 quiz Q2 (ici un coefficient nul et un terme à transposer) ; boss Q3 / 13 principale 2017 Q7 (là-bas deux plans et un point). Le cours suit le même plan que le chapitre 13 du Bac, avec d'autres données.
- **2ème** : l'exemple « Deux arêtes opposées » y figure déjà, avec les mêmes lettres (m2). Quiz Q6 est l'écart de deux droites parallèles (15, défi Q6) porté à l'espace : gardé.
- **Chapitre 19 (en cours d'écriture)** : son défi Q6 demande aussi un symétrique par rapport à un plan, comme révision Q5 ici. À signaler à son auteur.

## BLOCKER

Aucun.

## MAJOR

### M1 — `01-pratique.json` Q1 : rejoue l'exemple du renfort et double le chapitre 14

L'étape 1 de l'exemple calcule déjà AB⃗.AC⃗ dans un tétraèdre régulier. Côté 6, angle π/3 et valeur 18 sont ceux du losange de 14 pratique Q2, et le piège de 14 fait le même changement de signe (AB⃗.CA⃗ = −8). Remplacer :

```json
{
  "prompt": "OABC est un tétraèdre dont les arêtes [OA], [OB] et [OC] sont deux à deux perpendiculaires, avec OA = 4 et OB = OC = 3. Que vaut AB⃗.AC⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "25",
      "misconceptionTag": "math.vec.ps-cosinus-oublie"
    },
    {
      "id": "b",
      "text": "0",
      "misconceptionTag": "math.geo.angle-droit-mauvais-sommet"
    },
    {
      "id": "c",
      "text": "16"
    },
    {
      "id": "d",
      "text": "−16",
      "misconceptionTag": "math.vec.chasles-sens-inverse"
    }
  ],
  "correctOption": "c",
  "explanation": "AB⃗ = OB⃗ − OA⃗ et AC⃗ = OC⃗ − OA⃗. Les produits OB⃗.OC⃗, OB⃗.OA⃗ et OA⃗.OC⃗ sont nuls : il reste AB⃗.AC⃗ = OA² = 16. L'angle droit est en O, pas en A, et 25 serait AB × AC.",
  "difficulty": 1
}
```

### M2 — `01-pratique.json` Q2 : même calcul, mêmes nombres que le cours du chapitre 14

14, « Le troisième côté », étape 3 : a = 7, b = 5, c = 3, (25 + 9 − 49)/2. C'est exactement ‖u⃗‖ = 5, ‖v⃗‖ = 3, ‖u⃗ − v⃗‖ = 7. Remplacer (l'identité (u⃗ + v⃗).(u⃗ − v⃗), au cours, n'était testée nulle part) :

```json
{
  "prompt": "Deux vecteurs u⃗ et v⃗ de l'espace vérifient ‖u⃗‖ = 5 et (u⃗ + v⃗).(u⃗ − v⃗) = 16. Que vaut ‖v⃗‖ ?",
  "options": [
    {
      "id": "a",
      "text": "√41",
      "misconceptionTag": "math.alg.transposition-sans-changer-signe"
    },
    {
      "id": "b",
      "text": "9",
      "misconceptionTag": "math.vec.ps-norme-non-elevee-au-carre"
    },
    {
      "id": "c",
      "text": "1",
      "misconceptionTag": "math.alg.difference-carres-confondue"
    },
    {
      "id": "d",
      "text": "3"
    }
  ],
  "correctOption": "d",
  "explanation": "(u⃗ + v⃗).(u⃗ − v⃗) = u⃗² − v⃗² = 25 − ‖v⃗‖². Donc ‖v⃗‖² = 25 − 16 = 9 et ‖v⃗‖ = 3.",
  "difficulty": 1
}
```

### M3 — `quiz.json` Q1 : rejoue l'exemple de la grande diagonale

Le cours donne AB⃗.AG⃗ = AB², puis CD⃗.AG⃗ = −AB². La question redemande −AB² dans un pavé ; le `::: verifie` du chapitre 14 (CD⃗.AC⃗ = −49) aussi. Remplacer :

```json
{
  "prompt": "SABCD est une pyramide dont la base ABCD est un carré et dont les huit arêtes mesurent 10. Que vaut SA⃗.SC⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "50",
      "misconceptionTag": "math.geo.segment-mal-choisi"
    },
    {
      "id": "b",
      "text": "0"
    },
    {
      "id": "c",
      "text": "100",
      "misconceptionTag": "math.vec.ps-cosinus-oublie"
    },
    {
      "id": "d",
      "text": "−50"
    }
  ],
  "correctOption": "b",
  "explanation": "AC = 10√2 est une diagonale du carré, et SA² + SC² = 200 = AC² : le triangle SAC est rectangle en S, donc SA⃗.SC⃗ = 0. La valeur 50 est celle de SA⃗.SB⃗, car SAB est équilatéral.",
  "difficulty": 2
}
```

### M4 — `quiz.json` Q3 : redemande la conclusion de l'exemple « Deux arêtes opposées »

Même théorème, même conclusion « (AB) et (CD) orthogonales », dans un tétraèdre aux mêmes lettres. Remplacer :

```json
{
  "prompt": "Les plans P et Q sont perpendiculaires, et la droite D est perpendiculaire à P. Que peut-on affirmer ?",
  "options": [
    {
      "id": "a",
      "text": "D est perpendiculaire à Q",
      "misconceptionTag": "math.geo.regle-perpendiculaire-parallele-inversee"
    },
    {
      "id": "b",
      "text": "D est contenue dans Q",
      "misconceptionTag": "math.esp.parallele-au-plan-cru-inclus"
    },
    {
      "id": "c",
      "text": "D est parallèle à la droite P ∩ Q"
    },
    {
      "id": "d",
      "text": "D est parallèle à Q"
    }
  ],
  "correctOption": "d",
  "explanation": "Un vecteur directeur u⃗ de D est normal à P. Comme P ⊥ Q, u⃗ est orthogonal à un vecteur normal à Q, donc D // Q : D peut être contenue dans Q ou strictement parallèle à Q. Elle est orthogonale à la droite P ∩ Q, qui est dans P.",
  "difficulty": 2
}
```

### M5 — `04-defi.json` Q3 : même démarche que le `::: verifie` « une différence » du chapitre 14

Là-bas AB = 4 et MA² − MB² = 8 donnent « H de [IB] tel que IH = 1 » ; ici AB = 10 et 40 donnent IH = 2, puis une addition. Trop peu pour un défi. Remplacer :

```json
{
  "prompt": "ABCDEFGH est un cube d'arête 4. Quel est l'ensemble des points M tels que MG² − MA² = 16 ?",
  "options": [
    {
      "id": "a",
      "text": "Le plan (BDE)"
    },
    {
      "id": "b",
      "text": "Le plan (CFH)",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "c",
      "text": "Le plan (BDG)"
    },
    {
      "id": "d",
      "text": "Le plan médiateur de [AG]"
    }
  ],
  "correctOption": "a",
  "explanation": "MA² − MG² = −16 : l'ensemble est un plan de vecteur normal AG⃗. B en fait partie, car BG² − BA² = 32 − 16 = 16 ; D et E aussi, pour la même raison. C'est donc le plan (BDE). Pour C, F et H, la différence vaut −16.",
  "difficulty": 3
}
```

### M6 — Quatorze énoncés sans repère orthonormé

La phrase « Dans toute la suite du chapitre » ne vaut que pour le cours ; un exercice s'ouvre seul. Sans cette hypothèse, ni normale lue sur l'équation, ni distance, ni produit xx′ + yy′ + zz′. Ajouter « Dans un repère orthonormé, » en tête (puis minuscule) :

- `quiz.json` Q5, Q6 ;
- `01-pratique.json` Q4, Q5, Q6 ;
- `02-boss.json` Q3, Q4 ;
- `03-revision.json` Q2, Q4 (déjà fait dans m1), Q5 ; Q6 : « Dans une base orthonormée, » ;
- `04-defi.json` Q4, Q6.

`03-revision.json` Q3, reformulée pour ne pas créer de paire proche avec 14 boss Q4 : « A(1, 3, 1) et u⃗(2, −1, 2) sont donnés dans un repère orthonormé. Par quelle équation se traduit la condition u⃗.AM⃗ = −6 ? »

## MINOR

### m1 — `03-revision.json` Q4 : trop proche du Bac et de pratique Q5

Au Bac (12 pratique Q1), (2, −6, 4) et (m, 3, −2) sont colinéaires de rapport −2 ; ici (6, −4, 2) et (m, 2, −1), même rapport, même inconnue en abscisse. Pratique Q5 a aussi le rapport −2. De plus l'étiquette `math.vec.rapport-recopie-sans-calcul` parle de coplanarité. Autres données :

```json
{
  "prompt": "Dans un repère orthonormé, la droite D, dirigée par u⃗(4, m, −6), est perpendiculaire au plan P d'équation 2x + 5y − 3z = 1. Que vaut m ?",
  "options": [
    {
      "id": "a",
      "text": "−10"
    },
    {
      "id": "b",
      "text": "10"
    },
    {
      "id": "c",
      "text": "−26/5",
      "misconceptionTag": "math.geo.regle-perpendiculaire-parallele-inversee"
    },
    {
      "id": "d",
      "text": "5"
    }
  ],
  "correctOption": "b",
  "explanation": "D ⊥ P quand u⃗ et n⃗(2, 5, −3) sont colinéaires. Les abscisses 4 et 2, puis les cotes −6 et −3, donnent u⃗ = 2n⃗, donc m = 2 × 5 = 10. L'égalité n⃗.u⃗ = 0 traduirait au contraire D // P.",
  "difficulty": 2
}
```

### m2 — `cours.md`, exemple « Deux arêtes opposées » : preuve déjà faite en 2ème

Il n'utilise pas le produit scalaire. Étape 3 : « (AB) est dans ce plan : (AB) et (CD) sont orthogonales. Le calcul le confirme : AB⃗.CD⃗ = AB⃗.(AD⃗ − AC⃗) = 8 − 8 = 0. »

### m3 — `cours.md`, « Positions relatives » : méthode sans exemple, testée en boss Q3

La `::: methode` écrit aussi « n_P⃗ », notation absente du manuel. Remplacer la méthode et ajouter l'exemple :

```
::: methode
Plan perpendiculaire à deux plans sécants P et Q : chercher n⃗(a, b, c) non nul, orthogonal à un vecteur normal à P et à un vecteur normal à Q, puis écrire le plan avec le point imposé.
:::

::: exemple Une cloison perpendiculaire à deux autres
P : x + y + z − 1 = 0, Q : x + 2y + 4z − 3 = 0 et A(1, 0, 1). On cherche le plan R passant par A et perpendiculaire à P et à Q.

1. n⃗(a, b, c) vérifie a + b + c = 0 et a + 2b + 4c = 0.
2. Par soustraction, b + 3c = 0 : b = −3c, puis a = 2c.
3. Pour c = 1, n⃗(2, −3, 1), et R : 2(x − 1) − 3y + (z − 1) = 0, soit 2x − 3y + z − 3 = 0.

:::
```

### m4 — `cours.md`, « Distance d'un point à un plan » : symétrique jamais défini

Révision Q5 le demande. À la fin de la `::: propriete` : « Le **symétrique** de A par rapport à P est le point A′ tel que H soit le milieu de [AA′]. »

### m5 — Étiquettes qui ne disent pas l'erreur

- Quiz Q4 : « z = 11 seulement » → `math.num.racine-carree-negative-oubliee` ; « z = −2 ou z = 12 » (écarts en x et y oubliés) → retirer l'étiquette.
- Révision Q6 : « k = √6 seulement » → `math.num.racine-carree-negative-oubliee`.
- Pratique Q3, « 1 » ; boss Q6, « (0, 0, −2) » ; révision Q3, « 2x − y + 2z − 7 = 0 » → `math.alg.transposition-sans-changer-signe`.
- Révision Q3, « x + 3y + z + 6 = 0 » (coordonnées de A prises pour la normale) → `math.esp.point-pris-pour-vecteur`.
- Défi Q4, « 40 » (valeur en O, sans plan ni oblique) → retirer l'étiquette.

### m6 — `cours.md`, figures 1 et 5 : deux lettres sur un trait, une collée au bord

- Figure 1, F est posé sur la diagonale [AG] : `<text x="271.0" y="53.0"` → `<text x="292.0" y="77.0"`.
- Figure 5, A touche le bord de Q : `<text x="172.5" y="44.6"` → `<text x="187.5" y="58.0"`. Q touche le bord droit : `<text x="206.4" y="25.7"` → `<text x="201.0" y="34.0"`.

### m7 — `quiz.json` Q5 : difficulté 2 pour une lecture directe de la définition

Mettre `"difficulty": 1`. Le quiz garde ainsi une question facile, la nouvelle Q1 étant de difficulté 2.

## Revérification

**Verdict : ne part pas en l'état** (0 BLOCKER, 2 MAJOR : R1 et R2). **Peut partir dès que les deux questions ci-dessous sont remplacées** ; aucune autre correction n'est demandée.

Contrôle fait sur les fichiers en place, comparés à la première copie corrigée. M1 à M6 et m1 à m7 y sont toutes, au caractère près dans le cours ; les 30 questions n'ont changé que d'ordre (quiz et boss triés par difficulté). Contrôles verts, clé la plus longue 1/30, 0 paire proche. Numéros ci-dessous : ceux d'après le tri.

Les 30 questions ont été remises face à chaque exemple, piège, cas limite et `::: verifie` du cours corrigé. Deux rejouent le cours : R1, et R2 que le premier passage avait manquée.

### R1 (MAJOR) — `02-boss.json` Q3 (longueur IJ) : refait l'exemple du renfort

L'auteur a raison : même solide, même décomposition sur les arêtes issues de A, même carré multiplié par 1/4. **Sa proposition n'est pas retenue** : clé et leurres sont exacts, mais elle rejoue le même exemple de plus près. Celui-ci calcule déjà un produit arête–médiane (étape 2), puis la longueur d'une médiane (étape 3), les deux étapes qui donnent −16 et 4√3 ; et CB⃗.AD⃗ = 0 est la conclusion de l'exemple des arêtes opposées. Remplacer par une question qui part de l'orthogonalité de deux arêtes pour trouver une longueur, et garde le piège du double produit oublié, testé nulle part ailleurs :

```json
{
  "prompt": "Dans un tétraèdre ABCD, les droites (AB) et (CD) sont orthogonales. On donne AB = 5, AC = 8, AD = 6 et BAC^ = π/3. Que vaut BD ?",
  "options": [
    {
      "id": "a",
      "text": "√61",
      "misconceptionTag": "math.alg.carre-somme-sans-double-produit"
    },
    {
      "id": "b",
      "text": "√21"
    },
    {
      "id": "c",
      "text": "√31",
      "misconceptionTag": "math.geo.segment-mal-choisi"
    },
    {
      "id": "d",
      "text": "√41",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    }
  ],
  "correctOption": "b",
  "explanation": "AB⃗.CD⃗ = AB⃗.AD⃗ − AB⃗.AC⃗ = 0, donc AB⃗.AD⃗ = AB⃗.AC⃗ = 5 × 8 × 1/2 = 20. Or BD⃗ = AD⃗ − AB⃗, donc BD² = 36 − 2 × 20 + 25 = 21 et BD = √21. La valeur √31 suppose à tort que BAD^ vaut aussi π/3.",
  "difficulty": 3
}
```

Le tétraèdre existe : A(0, 0, 0), B(5, 0, 0), C(4, 4√3, 0), D(4, 0, 2√5).

### R2 (MAJOR) — `03-revision.json` Q3 (u⃗.AM⃗ = −6) : refait l'exemple du panneau

Même vecteur (2, −1, 2) que la normale de l'exemple et même développement 2(x − …) − (y − …) + 2(z − …) ; seule la constante change. Remplacer :

```json
{
  "prompt": "Dans un repère orthonormé, on donne A(1, 3, 1) et u⃗(1, −2, 2). Quel point M de la droite D(A, u⃗) vérifie u⃗.AM⃗ = 18 ?",
  "options": [
    {
      "id": "a",
      "text": "(7, −9, 13)",
      "misconceptionTag": "math.vec.ps-norme-non-elevee-au-carre"
    },
    {
      "id": "b",
      "text": "(−1, 7, −3)",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "c",
      "text": "(2, −4, 4)",
      "misconceptionTag": "math.vec.repere-origine-oubliee"
    },
    {
      "id": "d",
      "text": "(3, −1, 5)"
    }
  ],
  "correctOption": "d",
  "explanation": "M est sur D(A, u⃗) : AM⃗ = αu⃗, donc u⃗.AM⃗ = α‖u⃗‖² = 9α. L'égalité 9α = 18 donne α = 2, et M(1 + 2, 3 − 4, 1 + 4) = (3, −1, 5).",
  "difficulty": 2
}
```

### Boss Q5 (perpendiculaire à P, parallèle à D) : gardée

L'exemple « cloison » part de deux plans, résout un système et impose un point. Ici l'une des données est une droite : il faut traduire « parallèle à D » par n⃗.u⃗ = 0, et deux leurres exécutent la confusion entre les critères. On teste quatre plans, on ne résout pas.

### Autres voisinages examinés et gardés

- Quiz Q1 applique la définition du vecteur normal et exécute le piège « n⃗ vecteur du plan » : question d'entrée, difficulté 1.
- Révision Q5 prolonge la méthode de la caméra jusqu'au symétrique ; H y est un leurre, pas la réponse.
- Boss Q1 et révision Q6 prennent un exemple à l'envers ; défi Q6 calcule les deux distances que l'exemple donne.
- Pratique Q5 et révision Q4 emploient le critère D ⊥ P : la première choisit un plan, la seconde cherche un paramètre.
- Révision Q2 exécute le piège des deux sécantes sur un autre cas : deux vecteurs colinéaires.

### Contrôle

Copie refaite à partir des fichiers en place, tris compris : `/tmp/claude-0/s/353442659350/scratchpad/audit-18-produit-scalaire-espace/copie/engine/content/math-3eme-sec-techniques/18-produit-scalaire-espace/`. Seuls `exercices/02-boss.json` et `exercices/03-revision.json` y diffèrent ; `/tmp/claude-0/s/353442659350/scratchpad/audit-18-produit-scalaire-espace/fix2.py` applique R1 et R2, contrôlées **ensemble**. `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 1/30, la plus courte 5/30 ; clés a 7 · b 8 · c 7 · d 8 ; 0 paire proche. Clés et leurres des deux questions recalculés avec sympy, puis relus face au cours et aux 28 autres questions. Le cours n'est pas modifié.

## Clôture

R1 et R2 reprises de la copie corrigée, calculs refaits à part ; fichiers identiques à la copie. Verdict : **peut partir**.
