# Audit — 09 Produit scalaire dans le plan (`math-3eme-sec-info`)

33 questions re-résolues sans regarder les clés, puis contrôlées par sympy : **33 clés justes et uniques**. `ordering` : un seul ordre valide (chaque étape dépend de la précédente). Toutes les configurations existent. Fiche : § 2.9, p.217–240.

**0 BLOCKER · 8 MAJOR · 13 MINOR.** Toutes les corrections ci-dessous (sauf m13) ont été appliquées ensemble sur une copie hors dépôt : `content:check` vert, `content:figures:check` vert, `content:qa:strict` sans remarque sur le 09, `content:tranche --fresh --strict-lessons` : 0 clé la plus longue, 0 paire proche, clés a 4 · b 7 · c 8 · d 4 ; mesure 375 px : 0 débordement. Script appliqué : `/tmp/claude-0/s/999222231708/scratchpad/audit-09-produit-scalaire/apply.py`.

## MAJOR — quasi-doublons (données ET tâche)

**M1 — `quiz` n° 4** : 4, 6 et 120° ; déjà dans `math-2eme-sec-sciences-info/14-trigonometrie/03-revision` (4, 6, 60°, avec les mêmes valeurs 28 et 76 = (2√19)²). Remplacer l'objet entier :
```json
{
  "prompt": "Dans un triangle ABC, AB = 3, BC = 7 et l'angle ABC mesure 120°.\nQue vaut AC² ?",
  "options": [
    {
      "id": "a",
      "text": "37",
      "misconceptionTag": "math.vec.alkashi-double-produit"
    },
    {
      "id": "b",
      "text": "58",
      "misconceptionTag": "math.vec.alkashi-double-produit"
    },
    {
      "id": "c",
      "text": "79"
    },
    {
      "id": "d",
      "text": "100"
    }
  ],
  "correctOption": "c",
  "explanation": "Alkashi : AC² = 9 + 49 − 2 × 3 × 7 × cos 120° = 58 + 21 = 79, car cos 120° = −0,5. Trouver 37, c'est se tromper de signe sur le double produit ; 58 le supprime ; 100 = (3 + 7)².",
  "difficulty": 2
}
```

**M2 — `01-pratique` n° 4** : ‖u⃗‖ = 2, produit égal à −‖u⃗‖ ‖v⃗‖, « sens contraires » : c'est l'exemple « Un cas d'égalité » de 3ᵉ math ch. 13 (2 ; 5 ; −10) et celui de sciences exp. ch. 11 (4 ; 7 ; −28). Remplacer (tâche du manuel, auto-évaluation 4 p.223) :
```json
{
  "prompt": "Trois vecteurs u⃗, v⃗, w⃗ vérifient\nu⃗.v⃗ = u⃗.w⃗\nQue peut-on affirmer à coup sûr ?",
  "options": [
    {
      "id": "a",
      "text": "u⃗ est orthogonal au vecteur v⃗ − w⃗"
    },
    {
      "id": "b",
      "text": "u⃗ est nul, ou bien v⃗ est égal à w⃗"
    },
    {
      "id": "c",
      "text": "u⃗ est orthogonal à v⃗ et aussi à w⃗"
    },
    {
      "id": "d",
      "text": "v⃗ et w⃗ sont deux vecteurs colinéaires"
    }
  ],
  "correctOption": "a",
  "explanation": "u⃗.v⃗ = u⃗.w⃗ équivaut à u⃗.v⃗ − u⃗.w⃗ = 0, soit u⃗.(v⃗ − w⃗) = 0 : u⃗ est orthogonal à v⃗ − w⃗. On ne simplifie pas par u⃗ : avec u⃗(1 ; 0), v⃗(2 ; 1) et w⃗(2 ; 5), les deux produits valent 2, et pourtant v⃗ ≠ w⃗, v⃗ et w⃗ ne sont pas colinéaires et aucun n'est orthogonal à u⃗.",
  "difficulty": 2
}
```

**M3 — `01-pratique` n° 7** : 3, 5, 60° → 7 ; c'est l'exemple « Les deux diagonales » de sciences exp. ch. 11 (‖u⃗ + v⃗‖² = 25 + 9 + 15 = 49). Remplacer par un sens inverse :
```json
{
  "type": "numeric",
  "prompt": "Deux forces de même intensité F, en newtons, s'exercent au même point. L'angle θ de leurs directions vérifie cos θ = 0,28 et leur résultante (la somme des deux vecteurs) a pour intensité 24 N.\nCalcule F.",
  "answerKey": {
    "value": 15
  },
  "explanation": "‖u⃗ + v⃗‖² = u⃗² + 2u⃗.v⃗ + v⃗² = F² + 2F² × 0,28 + F² = 2,56 F². Donc 2,56 F² = 24² = 576, F² = 225 et F = 15 N. Prendre 24/2 = 12 suppose les deux forces de même direction et de même sens.",
  "difficulty": 2
}
```

**M4 — `02-boss` n° 4** : AB = 8 et k = −16 → le point I ; c'est mot pour mot le `::: verifie` « niveau nul » de 3ᵉ math ch. 13 (AB = 8, MA⃗.MB⃗ = −16), et la même idée que sciences exp. ch. 11 révision n° 5. Remplacer (tâche de l'auto-évaluation 10 p.227) :
```json
{
  "type": "numeric",
  "prompt": "𝒞 est un cercle de centre I et de rayon 5. C est un point tel que IC = 13. Une droite passant par C est tangente à 𝒞 au point E.\nCalcule CE⃗.CI⃗.",
  "answerKey": {
    "value": 144
  },
  "explanation": "La tangente (CE) est perpendiculaire au rayon [IE] : E est donc le projeté orthogonal de I sur (CE), et CE⃗.CI⃗ = CE⃗.CE⃗ = CE². Par Pythagore dans CEI rectangle en E, CE² = 13² − 5² = 169 − 25 = 144. Le produit CE × CI = 12 × 13 = 156 oublie le cosinus.",
  "difficulty": 3
}
```

**M5 — `03-revision` n° 5** : AB = 6, différence des carrés 24, IH = 2 vers B ; c'est l'exemple « Un cercle et une droite, avec AB = 6 » de sciences exp. ch. 11 (MA² − MB² = 24, IH = 12/6 = 2). Remplacer par la question inverse :
```json
{
  "prompt": "Dans le triangle ABC, AB = 10 et AC = 9. I est le milieu de [AB] et H le projeté orthogonal de C sur (AB). On sait que H est entre I et B, avec IH = 1,6.\nQue vaut BC² ?",
  "options": [
    {
      "id": "a",
      "text": "49"
    },
    {
      "id": "b",
      "text": "65"
    },
    {
      "id": "c",
      "text": "97"
    },
    {
      "id": "d",
      "text": "113"
    }
  ],
  "correctOption": "a",
  "explanation": "AC² − BC² = 2 AB⃗.IH⃗. H est entre I et B, donc IH⃗ et AB⃗ ont le même sens : AB⃗.IH⃗ = 10 × 1,6 = 16. Ainsi 81 − BC² = 32 et BC² = 49. 65 = 81 − 16 oublie le facteur 2 ; 113 = 81 + 32 inverse le signe ; 97 = 81 + 16 fait les deux erreurs.",
  "difficulty": 2
}
```

**M6 — `03-revision` n° 2** : 2x − 3y + 1, 4x − 6y + 7, −2x + 3y − 1 ; mêmes droites que `math-2eme-sec-sciences-info/15-geometrie-analytique/04-defi` n° 1 (2x − 3y + 5, 4x − 6y − 1, −2x + 3y + 8). La tâche (classer en quatre positions) reste, les données changent ; l'appariement est inchangé :
```json
{
  "type": "matching",
  "prompt": "Dans un repère orthonormé, on donne\nD : 5x + 2y − 3 = 0\nAssocie chaque droite à sa position par rapport à D. « Autre sécante » désigne une droite qui coupe D sans lui être perpendiculaire.",
  "options": [
    {
      "id": "l1",
      "text": "10x + 4y + 1 = 0"
    },
    {
      "id": "l2",
      "text": "2x − 5y = 0"
    },
    {
      "id": "l3",
      "text": "−5x − 2y + 3 = 0"
    },
    {
      "id": "l4",
      "text": "x − y = 0"
    },
    {
      "id": "r1",
      "text": "confondue"
    },
    {
      "id": "r2",
      "text": "parallèle stricte"
    },
    {
      "id": "r3",
      "text": "autre sécante"
    },
    {
      "id": "r4",
      "text": "perpendiculaire"
    }
  ],
  "answerKey": {
    "pairs": [
      [
        "l1",
        "r2"
      ],
      [
        "l2",
        "r4"
      ],
      [
        "l3",
        "r1"
      ],
      [
        "l4",
        "r3"
      ]
    ]
  },
  "explanation": "Un vecteur normal de D est (5 ; 2). (10 ; 4) lui est colinéaire et l'équation n'est pas proportionnelle : parallèles strictes. (2 ; −5) lui est orthogonal : perpendiculaires. −5x − 2y + 3 = 0 est l'équation de D multipliée par −1. (1 ; −1) n'est ni colinéaire ni orthogonal à (5 ; 2).",
  "difficulty": 2
}
```

**M7 — cours, « Formules d'Alkashi »** : 8, 5, 60° → 7 est déjà le `::: verifie` de `math-2eme-sec-sciences-info/20-geometrie-du-triangle/cours.md` (et le triangle 5, 8, 7 du boss n° 5 du ch. 14).
- `connaît AB = 8, AC = 5 et` → `connaît AB = 21, AC = 16 et`
- `BC² = 64 + 25 − 2 × 8 × 5 × 0,5.` → `BC² = 441 + 256 − 2 × 21 × 16 × 0,5.`
- `BC² = 89 − 40 = 49, donc BC = 7.` → `BC² = 697 − 336 = 361, donc BC = 19.`
- `BC² = 64 + 25 + 40 = 129.` → `BC² = 441 + 256 + 336 = 1033.`
- figure « Triangle ABC avec AB = 8, AC = 5… » → (à l'échelle, rendu regardé)
```html
<svg viewBox="0 0 300 239"><title>Triangle ABC avec AB = 21, AC = 16 et un angle de 60 degrés en A</title><polygon points="42.8,196 257.2,196 124.5,54.5" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/><polyline points="69.6,196.0 69.5,194.0 69.3,192.0 68.9,190.1 68.4,188.1 67.7,186.2 66.9,184.4 66,182.6 64.9,180.9 63.8,179.3 62.4,177.8 61,176.4 59.5,175.1 57.9,173.9 56.2,172.8" fill="none" stroke="#b45309" stroke-width="2"/><text x="84.3" y="179.9" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text><circle cx="42.8" cy="196" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="35.8" y="208.0" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="257.2" cy="196" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="264.2" y="208.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="124.5" cy="54.5" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="122.5" y="45.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="150" y="209.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">21</text><text x="69.6" y="119.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="204.8" y="119.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BC</text></svg>
```

**M8 — cours, « Théorème de la médiane »** : AB = 6, CI = 5 → 16 est `math-3eme-sec-sciences-exp/11/quiz` n° 7 (AI = 5, BC = 6 → 16) et 68 est `math-3eme-sec-math/13/02-boss` n° 1 (AB = 6, 68 → 5). De plus la figure n'est pas à l'échelle de 6 et 5 (médiane/côté ≈ 0,75) ; elle l'est avec 8 et 6, donc elle ne change pas.
- `de longueur 6, on connaît la médiane CI = 5.` → `de longueur 8, on connaît la médiane CI = 6.`
- `::: exemple AB = 6 et CI = 5` → `::: exemple AB = 8 et CI = 6`
- `MI = CI = 5 et AB² = 36.` → `MI = CI = 6 et AB² = 64.`
- `CA⃗.CB⃗ = 25 − 36/4 = 16.` → `CA⃗.CB⃗ = 36 − 64/4 = 20.`
- `CA² + CB² = 2 × 25 + 36/2 = 68.` → `CA² + CB² = 2 × 36 + 64/2 = 104.`

## MINOR

**m1 — `quiz` n° 1, explication** : −25 remplace AH, pas AB. `−25 = −AC² remplace AB par AC` → `−25 = −AC² remplace AH par AC`

**m2 — `quiz` n° 5, distracteur absurde** : −9 ne peut pas être une somme de carrés. Remplacer (options triées, clé b → c) :
```json
{
  "prompt": "I est le milieu de [AB], avec AB = 10 et CI = 4.\nQue vaut CA² + CB² ?",
  "options": [
    {
      "id": "a",
      "text": "57"
    },
    {
      "id": "b",
      "text": "66"
    },
    {
      "id": "c",
      "text": "82"
    },
    {
      "id": "d",
      "text": "132"
    }
  ],
  "correctOption": "c",
  "explanation": "Théorème de la médiane : CA² + CB² = 2 × 4² + 10²/2 = 32 + 50 = 82. La valeur 57 divise AB² par 4, comme dans la formule de CA⃗.CB⃗ ; 66 oublie le 2 devant CI² ; 132 ne divise pas AB² par 2.",
  "difficulty": 2
}
```

**m3 — `01-pratique` n° 1, étiquette** : −64 ajoute un signe, il n'en oublie pas. Retirer `misconceptionTag` `math.vec.projete-signe-oublie` de l'option b (l'étiquette reste portée par `quiz` n° 1).

**m4 — `03-revision` n° 8, option d** : « c'est fini » désigne la dernière étape. `Ainsi H est aussi sur la hauteur issue de C : c'est fini` → `Ainsi H est aussi sur la hauteur issue du sommet C`

**m5 — cours, exemple des forces** : 3, 4, 6 → √37, très proche de sciences exp. ch. 11 pratique n° 2 (3, 4, −6 → √13, avec √37 en distracteur).
- `Deux forces de 3 N et 4 N s'exercent au même point et leur produit scalaire vaut 6.` → `Deux forces de 4 N et 6 N s'exercent au même point et leur produit scalaire vaut 10.`
- `avec ‖u⃗‖ = 3, ‖v⃗‖ = 4, u⃗.v⃗ = 6` → `avec ‖u⃗‖ = 4, ‖v⃗‖ = 6, u⃗.v⃗ = 10`
- `On développe : 9 + 2 × 6 + 16 = 37.` → `On développe : 16 + 2 × 10 + 36 = 72.`
- `‖u⃗ + v⃗‖ = √37 ≈ 6,08 N.` → `‖u⃗ + v⃗‖ = √72 ≈ 8,49 N.`
- `Ici |6| ≤ 12 :` → `Ici |10| ≤ 24 :`
- `‖u⃗ + v⃗‖² = 9 + 16 = 25.**` → `‖u⃗ + v⃗‖² = 16 + 36 = 52.**`

**m6 — cours, trois `::: verifie` aux données d'un voisin** (sciences exp. quiz n° 1 ; 3ᵉ math « un angle droit ? » ; `math/09-triangle-rectangle-trigo` : 15, 20 → 12).
- `‖u⃗‖ = 4, ‖v⃗‖ = 5 et les vecteurs, ramenés` → `‖u⃗‖ = 6, ‖v⃗‖ = 7 et les vecteurs, ramenés` ; `u⃗.v⃗ = 4 × 5 × 0,5 = 10. L'angle` → `u⃗.v⃗ = 6 × 7 × 0,5 = 21. L'angle`
- `Les vecteurs u⃗(5 ; −2) et v⃗(4 ; 10) sont-ils` → `Les vecteurs u⃗(7 ; −3) et v⃗(6 ; 14) sont-ils` ; `u⃗.v⃗ = 5 × 4 + (−2) × 10 = 20 − 20 = 0` → `u⃗.v⃗ = 7 × 6 + (−3) × 14 = 42 − 42 = 0`
- `AB = 15 et AC = 20. Que vaut AH ?` → `AB = 2√3 et AC = 2. Que vaut AH ?` ; `1/AH² = 1/225 + 1/400 = 25/3600 = 1/144, donc AH² = 144 et AH = 12.` → `1/AH² = 1/12 + 1/4 = 4/12 = 1/3, donc AH² = 3 et AH = √3.`

**m7 — cours, épigraphe** presque identique à celle de 3ᵉ math ch. 13. `«Un seul nombre, et l'on sait si deux directions se coupent à angle droit.»` → `«Projeter, multiplier, lire le signe : un réel suffit à trahir l'angle.»`

**m8 — cours, figure « Distance du point A à la droite D »** : le nom H recouvre la marque d'angle droit et une partie de [AH]. `<text x="159.6" y="154.2" text-anchor="start"` → `<text x="149.6" y="175.2" text-anchor="end"` (rendu regardé).

**m9 — cours, « Droites »** : le théorème du manuel est une équivalence. `- deux droites sont **parallèles** si leurs vecteurs normaux sont colinéaires, **perpendiculaires** s'ils sont orthogonaux ;` → `- deux droites sont **parallèles** si et seulement si leurs vecteurs normaux sont colinéaires, **perpendiculaires** si et seulement s'ils sont orthogonaux ;`

**m10 — cours, `::: methode`** : `04-defi` n° 3 passe par un point G autre que le milieu, ce que le cours ne dit pas. `on trouve une droite perpendiculaire à (AB).` → `on trouve une droite perpendiculaire à (AB). Avec un autre point G, on écrit MA⃗ = MG⃗ + GA⃗ et MB⃗ = MG⃗ + GB⃗, puis on développe.`

**m11 — cours, tableur** : la section promet les longueurs, le tableau s'arrête aux coordonnées. Après la ligne `A8, B8, C8`, ajouter `| A10        | =A6*A6+A8*A8                   |` et `| A12        | =RACINE(A10)                   |` ; puis `donnent donc AB⃗, AC⃗ et BC⃗. Pour` → `donnent donc AB⃗, AC⃗ et BC⃗ ; A10 contient AB² et A12 la longueur AB. Pour`

**m12 — résumé** : « − sinon » est faux si H = A, et θ n'est pas défini.
- `signe + si AH⃗ et AC⃗ ont le même sens, − sinon.` → `signe + si AH⃗ et AC⃗ ont le même sens, − s'ils sont de sens contraires, 0 si H = A.`
- `‖v⃗‖ cos θ ; u⃗ et` → `‖v⃗‖ cos θ, où θ est leur angle à la même origine ; u⃗ et`

**m13 — `cours.md` ne passe pas `prettier --check`** (déjà le cas avant correction) : largeur des trois tableaux et espace en tête de `− 2 × AB × AC × cos(BÂC)`. À corriger à la main.

## Points signalés par l'auteur

- **Médiane** : `quiz` n° 5 (données 10 et 4) et `02-boss` n° 6 (deux médianes, triangle rectangle) n'ont pas de jumeau ; seul l'exemple du cours en a un (M8).
- **MA⃗.MB⃗** : `02-boss` n° 4 est un doublon (M4). `03-revision` n° 6 (points de Δ) est propre.
- **Distance point-droite** : `02-boss` n° 3, `04-defi` n° 5 et n° 6 sont propres. La droite 3x + 4y − 12 = 0 du cours sert aussi en 2ᵉ année (ch. 15), avec un autre point : acceptable.
- **Tableur** : la feuille reprend la rubrique 1 de la p.233 et `03-revision` n° 1 l'évalue ; cela suffit, avec m11.
- **`03-revision` n° 8** : la preuve figure dans le cours des deux voisins, mais c'est l'auto-évaluation 6 du manuel et la tâche (ordonner) n'existe nulle part ailleurs : gardée.
- **`03-revision` n° 3** (5, 7, 10 → −13) : même calcul que 3ᵉ math révision n° 2 (5, 6, 9 → −10), autres données et autre cadre : gardée.
- Vocabulaire : « Alkashi » partout ; aucun terme ⛔ ; les données impossibles de l'Ex. 4 ne sont pas reprises.

## Figures

Les 10 figures ont été recalculées depuis leurs coordonnées et regardées en PNG : vraies et sans fuite de clé, hors M8 (échelle) et m8 (nom H).

## Verdict

**À corriger avant merge** : M1 à M8. Aucune clé ni formule fausse ; le défaut du chapitre est la reprise de données des voisins.

## Contre-vérification

Portée : le diff depuis `bdb030be1`, par un agent qui n'a ni écrit ni audité le chapitre. Les 10 questions modifiées ont été résolues à l'aveugle : **10 clés sur 10 confirmées, une seule option juste à chaque fois**. Toutes les explications sont justes et chaque erreur citée redonne son distracteur.

### À corriger

**CV1 (MAJOR) — cours, tableur, ligne A10 : la formule affichée est fausse.** Défaut introduit par m11. Les astérisques sont lus comme de l'italique : `renderLesson` du moteur produit `=A6<em>A6+A8</em>A8`, donc l'élève lit « =A6A6+A8A8 », sans aucun signe de multiplication. La mesure à 375 px ne voit que les débordements. Les questions ne sont pas touchées (`03-revision` n° 1 affiche bien `=A6*A6+A8*A8`). Correction, essayée avec le moteur :
- `=A6*A6+A8*A8` → `=A6\*A6+A8\*A8` (dans `cours.md` seulement)

**CV2 (MINOR) — `01-pratique` n° 7 : une seconde lecture existe.** Une direction est celle d'une droite ; « l'angle de leurs directions » peut donc être l'angle aigu des deux droites alors que les vecteurs font π − θ. On aurait 576 = 1,44 F² et F = 20, valeur ronde elle aussi, dans une question à saisie numérique.
- `L'angle θ de leurs directions vérifie cos θ = 0,28` → `L'angle θ entre les deux vecteurs vérifie cos θ = 0,28`

### Corrections contrôlées

| Correction | Ancien → nouveau | Constat |
| --- | --- | --- |
| M1 quiz 4 | 4, 6, 120° → 3, 7, 120° | 79 ; 37, 58 et 100 redonnés : juste |
| M2 pratique 4 | 2, 7, −14 → u⃗.v⃗ = u⃗.w⃗ | a seule certaine ; le contre-exemple écarte b, c et d : juste |
| M3 pratique 7 | 3, 5, 60° → F, 0,28, 24 N | 15 ; voir CV2 |
| M4 boss 4 | AB = 8, k → tangente 5, 13 | 144 ; 156 redonné : juste |
| M5 révision 5 | 6, 7, 5 → 10, 9, IH = 1,6 | 49 ; 65, 97 et 113 redonnés ; le triangle existe : juste |
| M6 révision 2 | 2x − 3y + 1 → 5x + 2y − 3 | appariement unique : juste |
| M7 Alkashi | 8, 5 → 21, 16 (60°) | 361, BC = 19, piège 1033 : juste |
| M8 médiane | 6, 5 → 8, 6 | 20 et 104 : juste |
| m1 quiz 1 | « AB par AC » → « AH par AC » | juste |
| m2 quiz 5 | −9 → 57, clé b → c | 57 = 32 + 25, 66 = 16 + 50, 132 = 32 + 100 : juste |
| m3 pratique 1 | étiquette de −64 retirée | juste ; l'étiquette reste portée par le quiz 1 |
| m4 révision 8 | « c'est fini » retiré | ordre a, b, c, d unique : juste |
| m5 forces | 3, 4, 6 → 4, 6, 10 | √72 ≈ 8,49 ; 10 ≤ 24 ; piège 52 : juste |
| m6 `::: verifie` | trois jeux de données | 21 ; 42 − 42 = 0 ; AH = √3 : justes |
| m7 épigraphe | remplacée | sans objection |
| m8 figure distance | nom H déplacé | lisible, ne recouvre plus l'angle droit |
| m9 droites | « si » → « si et seulement si » | juste |
| m10 méthode | point G ajouté | juste |
| m11 tableur | A10 et A12 ajoutées | formules justes dans le source, **A10 mal affichée : CV1** |
| m12 résumé | signe si H = A, θ défini | juste |
| m13 tableaux | largeurs, espace en tête | sans effet sur le sens |

**Figures** (regardées en PNG, recalculées) : Alkashi à 10,21 px par unité, AC = 16,0, BC = 19,0, angle 60° ; médiane, rapport CI/AB = 0,746 pour 6/8 = 0,75 ; distance, H(3,2 ; 0,6) sur D et AH = 3.

**Doublons** : recherche par motifs (données et tâche) dans les questions, cours et résumés de tout `content/math-*` : aucun doublon des données nouvelles. Les deux proximités signalées sont **acceptées** :
- `math-2eme-sec-sciences-info/14-trigonometrie/04-defi` n° 4 : AC = 16 et BC = 19, mais AB = 5, Â = 2π/3, et on demande le rayon du cercle circonscrit ;
- `math-bac-sciences-exp/13-…/02-boss` n° 1 : la fausse simplification y est une affirmation sur cinq, dans l'espace ; ici on cherche la conséquence vraie, u⃗ ⊥ v⃗ − w⃗.

**Vocabulaire** : aucun des quatre termes interdits ; « Alkashi » partout. **Mesure 375 px** : 0 débordement (33 questions, 2 textes).

### Verdict

**Non publiable en l'état, à cause de CV1.** Publiable dès que CV1 est corrigé ; CV2 est à prendre dans le même passage. Aucune clé à changer.
