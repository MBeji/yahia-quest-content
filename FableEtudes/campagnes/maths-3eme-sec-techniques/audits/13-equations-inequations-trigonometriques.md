# Audit — 13-equations-inequations-trigonometriques (3ème Sciences techniques, fiche § 2.13)

**Verdict : ne part pas** (0 BLOCKER, 7 MAJOR, 9 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, puis comparées : **0 clé fausse**, aucune double réponse juste, explications conformes aux clés. Ensembles de solutions du cours et des questions contrôlés numériquement (pas de π/720 sur tout l'intervalle, bornes et valeurs interdites comprises ; comptages à part) : aucun résultat faux. 5 figures du cours recalculées en coordonnées et rendues dans Chrome : exactes (deux étiquettes à déplacer, m8).

Contrôles du chapitre en place : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 3/27 ; 0 paire proche ; Prettier vert.

**Corrections contrôlées sur une copie hors dépôt.** Chacune des corrections ci-dessous, M1 à M7 et m1 à m9, y a été appliquée, toutes ensemble : `content:check`, `content:qa:strict`, `content:figures:check` et `content:tranche --strict-lessons` verts, clé la plus longue 3/27, 0 paire proche, clés réparties a 7, b 7, c 6, d 7 ; nouvelles clés recalculées, figures modifiées rendues et regardées. Prettier `--write` a été passé sur la copie : le repasser après collage. `content:overflow:check` n'a pas pu tourner (navigateur attendu absent du poste) : débordements contrôlés à l'œil seulement, aucun vu.

## Points demandés

- **Bornes et valeurs interdites** : justes partout, boss Q1 (π/2 + kπ rejeté), boss Q6 (3π/2 retiré) et défi Q3 (π/2 exclu, 3π/2 gardé) compris.
- **Ensemble de résolution** : dit dans toutes les questions ; il manque dans un `::: verifie` du cours (m7).
- **Quiz Q6** rejoue le `::: verifie` : M1. **Division par cos x** : c'est la question 4 du fichier boss, pas la 2 ; elle rejoue le piège : M2. **Révision Q6** rejoue aussi un `::: verifie` : M3.
- **Défi Q4** : gardée. Son équation réduite est celle du n° 19 du manuel, reprise permise et citée ; il faut d'abord passer par cos 2x, ce que le `::: verifie` ne demande pas. L'énoncé est à corriger (M6).
- **Révision Q4** : c'est l'activité 21 prise à l'envers. Reprise permise, donc pas un défaut ; m1 propose mieux.
- **Notions testées sans exemple** : deux, M4 et M5.
- **Doublons** : aucun avec `math-bac-techniques/`, missions d'examen comprises. Un avec la 2ème : M7. Aucun avec les chapitres 01 à 12.
- **Boss Q2 et pratique Q6** comptent toutes deux des solutions ; gardées, car le coefficient 5 et le demi-tour final changent le raisonnement.

## BLOCKER

Aucun.

## MAJOR

### M1 — `quiz.json` Q6 : rejoue le `::: verifie` de « Se ramener »

2sin²x − 7 sin x + 3 = 0 donne les mêmes familles π/6 et 5π/6 que 2sin²x + sin x − 1 = 0, par la même démarche. Remplacer la question :

```json
{
  "prompt": "En posant t = cos x dans une équation du second degré, on trouve les racines t = −1 et t = 5/2. Quelles sont les solutions de l'équation dans ℝ ?",
  "options": [
    {
      "id": "a",
      "text": "x = π + 2kπ"
    },
    {
      "id": "b",
      "text": "x = 2kπ",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    },
    {
      "id": "c",
      "text": "x = −π/2 + 2kπ",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    },
    {
      "id": "d",
      "text": "x = kπ",
      "misconceptionTag": "math.trig.periode-des-solutions-errone"
    }
  ],
  "correctOption": "a",
  "explanation": "5/2 est hors de [−1 ; 1] : cette racine ne donne aucun x. Reste cos x = −1, un seul point du cercle, A' : x = π + 2kπ.",
  "difficulty": 2
}
```

### M2 — `exercices/02-boss.json` Q4 : rejoue le piège de la division

Le cours montre déjà la division fautive et les solutions perdues ; il reste à résoudre cos x = 0, loin d'une difficulté 3. De plus « aucune solution » contredit l'énoncé, qui dit que des solutions sont perdues. Remplacer (l'option a garde l'erreur de division, donc le piège reste testé) :

```json
{
  "prompt": "Le produit cos x sin 3x est égal à cos x pour certains réels d'un tour, [0 ; 2π[. Lesquels ?",
  "options": [
    {
      "id": "a",
      "text": "{π/6 ; 5π/6 ; 3π/2}",
      "misconceptionTag": "math.trig.division-par-facteur-perd-solutions"
    },
    {
      "id": "b",
      "text": "{π/6 ; π/2 ; 5π/6 ; 3π/2}"
    },
    {
      "id": "c",
      "text": "{π/2 ; 7π/6 ; 3π/2 ; 11π/6}",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    },
    {
      "id": "d",
      "text": "{0 ; π/6 ; 5π/6 ; π ; 3π/2}",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "cos x (sin 3x − 1) = 0. cos x = 0 donne π/2 et 3π/2. sin 3x = 1 donne x = π/6 + 2kπ/3, soit π/6, 5π/6 et 3π/2. Diviser par cos x ferait perdre π/2.",
  "difficulty": 3
}
```

### M3 — `exercices/03-revision.json` Q6 : rejoue le `::: verifie` « un produit »

(2cos x + 1) sin x au lieu de sin x (2cos x − 1), même étude de signes. Remplacer :

```json
{
  "prompt": "Pour quels x de ]π/2 ; 3π/2[ a-t-on sin 2x + cos x > 0 ?",
  "options": [
    {
      "id": "a",
      "text": "]π/2 ; 7π/6[",
      "misconceptionTag": "math.alg.inequation-sens-non-inverse"
    },
    {
      "id": "b",
      "text": "]7π/6 ; 3π/2["
    },
    {
      "id": "c",
      "text": "]4π/3 ; 3π/2[",
      "misconceptionTag": "math.geo.valeurs-remarquables-confondues"
    },
    {
      "id": "d",
      "text": "]5π/6 ; 3π/2[",
      "misconceptionTag": "math.alg.produit-nul-racine-signe-non-oppose"
    }
  ],
  "correctOption": "b",
  "explanation": "sin 2x + cos x = cos x (2 sin x + 1). Sur cet intervalle cos x < 0 : il faut 2 sin x + 1 < 0, soit sin x < −1/2, donc x ∈ ]7π/6 ; 3π/2[.",
  "difficulty": 2
}
```

### M4 — `cours.md`, « Comparer deux angles » : rejeter une valeur trouvée n'est jamais montré, boss Q1 le demande

Dans les deux exemples avec tangente, aucune valeur n'est interdite. Remplacer :

```md
Cas limite : avec une tangente, on vérifie en plus que chaque valeur trouvée est autorisée.
```

par :

```md
Cas limite : avec une tangente, une valeur trouvée peut être interdite. Dans cos x (tan x − 1) = 0, on rejette cos x = 0, car tan x n'y existe pas. Il reste tan x = 1, donc x = π/4 + kπ.
```

### M5 — `cours.md`, « Se ramener » : aucun polynôme en tan x, boss Q5 en demande un

La méthode ne parle que de cos x et sin x, et fait rejeter toute racine hors de [−1 ; 1] : un élève qui l'applique rejette √3, qui est juste. La section n'a pas non plus de cas limite. Remplacer :

```md
Mais on perd les solutions où sin x = 0, ici 0 et π : on factorise au lieu de diviser.
:::
```

par :

```md
Mais on perd les solutions où sin x = 0, ici 0 et π : on factorise au lieu de diviser.
:::

Cas limite : avec t = tan x, aucune racine n'est rejetée, car une tangente prend toutes les valeurs réelles. Ainsi tan²x = 3 donne tan x = √3 ou tan x = −√3, donc x = π/3 + kπ ou x = −π/3 + kπ.
```

### M6 — `exercices/04-defi.json` Q4 : un distracteur éliminé par l'énoncé

« Admet trois solutions » écarte {7π/6 ; 11π/6} à vue. Changer l'énoncé seul ; options, clé a et explication inchangées :

```json
{
  "prompt": "Quels angles de [0 ; 2π[ donnent à cos 2x et à sin x des valeurs opposées ?"
}
```

### M7 — `exercices/03-revision.json` Q1 : même équation que la 2ème

`math-2eme-sec-sciences-info/14-trigonometrie` révision Q3 résout déjà 2 cos x + √3 = 0, dans [0 ; π]. Remplacer :

```json
{
  "prompt": "Une glissière a pour position x(θ) = 4 sin θ + 9 (en cm), avec θ ∈ [0 ; 2π[. Pour quels θ a-t-on x = 9 − 2√2 ?",
  "options": [
    {
      "id": "a",
      "text": "π/4 et 3π/4",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    },
    {
      "id": "b",
      "text": "5π/4 et 7π/4"
    },
    {
      "id": "c",
      "text": "3π/4 et 5π/4",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    },
    {
      "id": "d",
      "text": "7π/6 et 11π/6",
      "misconceptionTag": "math.geo.valeurs-remarquables-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "4 sin θ + 9 = 9 − 2√2 donne sin θ = −√2/2, soit θ = 5π/4 ou 7π/4 dans [0 ; 2π[.",
  "difficulty": 2
}
```

## MINOR

- **m1 — `exercices/03-revision.json` Q4** : le chapitre porte sur la lecture du cercle et aucune question n'a de figure. Lire un arc est l'activité 25 du manuel. Remplacer par (arc et extrémités calculés, réponse non marquée) :

```json
{
  "prompt": "Les images des solutions d'une inéquation forment l'arc orange, extrémités comprises. Quelle est cette inéquation ?\n<svg viewBox=\"0 0 300 260\"><title>Arc du cercle trigonométrique en orange</title><circle cx=\"150\" cy=\"130\" r=\"90\" fill=\"none\" stroke=\"#0f172a\" stroke-width=\"1.8\"/><line x1=\"35\" y1=\"130\" x2=\"265\" y2=\"130\" stroke=\"#94a3b8\" stroke-width=\"1.2\"/><line x1=\"150\" y1=\"245\" x2=\"150\" y2=\"15\" stroke=\"#94a3b8\" stroke-width=\"1.2\"/><path d=\"M195.0 52.1 A90 90 0 1 0 195.0 207.9\" fill=\"none\" stroke=\"#b45309\" stroke-width=\"5\"/><circle cx=\"195.0\" cy=\"52.1\" r=\"5\" fill=\"#b45309\"/><circle cx=\"195.0\" cy=\"207.9\" r=\"5\" fill=\"#b45309\"/><g font-size=\"13\" font-weight=\"700\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"4\" stroke-linejoin=\"round\"><text x=\"252\" y=\"147\" text-anchor=\"middle\" fill=\"#0f172a\">A</text><text x=\"138\" y=\"32\" text-anchor=\"middle\" fill=\"#0f172a\">B</text><text x=\"162\" y=\"147\" text-anchor=\"middle\" fill=\"#0f172a\">O</text><text x=\"213\" y=\"46\" text-anchor=\"middle\" fill=\"#b45309\">π/3</text><text x=\"217\" y=\"226\" text-anchor=\"middle\" fill=\"#b45309\">5π/3</text></g></svg>",
  "options": [
    {
      "id": "a",
      "text": "cos x ≤ 1/2"
    },
    {
      "id": "b",
      "text": "cos x ≥ 1/2",
      "misconceptionTag": "math.trig.inequation-arc-errone"
    },
    {
      "id": "c",
      "text": "sin x ≤ 1/2",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    },
    {
      "id": "d",
      "text": "sin x ≥ 1/2",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "Les points d'angles π/3 et 5π/3 ont la même abscisse 1/2. L'arc orange passe à gauche, du côté des abscisses plus petites : c'est cos x ≤ 1/2.",
  "difficulty": 2
}
```

- **m2 — `exercices/01-pratique.json` Q2** : reprend la phrase du cours « symétriques par rapport à (OB) ». Remplacer par :

```json
{
  "prompt": "Un réel α vérifie sin α = −0,4. Lequel de ces réels vérifie lui aussi sin x = −0,4 ?",
  "options": [
    {
      "id": "a",
      "text": "−α",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    },
    {
      "id": "b",
      "text": "π/2 − α",
      "misconceptionTag": "math.trig.quart-de-tour-echange-ou-signe-errone"
    },
    {
      "id": "c",
      "text": "π − α"
    },
    {
      "id": "d",
      "text": "π + α",
      "misconceptionTag": "math.trig.angle-associe-signe-errone"
    }
  ],
  "correctOption": "c",
  "explanation": "Deux points de même ordonnée sont symétriques par rapport à (OB) : l'autre angle est π − α. Pour −α et π + α, le sinus vaut 0,4 ; pour π/2 − α, il vaut cos α.",
  "difficulty": 1
}
```

- **m3 — trois distracteurs hors de l'intervalle de l'énoncé**, donc éliminés à vue. Remplacer l'option seule :
  - `quiz.json` Q4, option d ([−π/6 ; π/6] dans [0 ; 2π[) :

```json
{
  "id": "d",
  "text": "[0 ; π/6]",
  "misconceptionTag": "math.trig.solutions-intervalle-mal-comptees"
}
```

  - `exercices/01-pratique.json` Q5, option a (−π n'est pas dans ]−π ; π]) :

```json
{
  "id": "a",
  "text": "]−π ; 0]",
  "misconceptionTag": "math.num.intervalle-borne-mal-incluse"
}
```

  - `exercices/02-boss.json` Q3, option b (4π/3 dépasse π) :

```json
{
  "id": "b",
  "text": "[2π/3 ; π]",
  "misconceptionTag": "math.trig.coefficient-interne-oublie"
}
```

- **m4 — deux étiquettes qui ne disent pas l'erreur exécutée**. `exercices/04-defi.json` Q2, option d : 4π = π/3 + 11π/3 vient de la règle du cosinus. `exercices/03-revision.json` Q3, option c : π/3 + kπ vient de la période de la tangente.

```json
{
  "id": "d",
  "text": "4π",
  "misconceptionTag": "math.trig.famille-cos-sin-confondues"
}
```

```json
{
  "id": "c",
  "text": "x = π/3 + kπ",
  "misconceptionTag": "math.trig.periode-des-solutions-errone"
}
```

- **m5 — `cours.md`, « Les solutions dans un intervalle »** : la méthode dit d'encadrer, l'exemple ne le fait jamais. Remplacer :

```md
3. Pour −π/12 + kπ : k = 0 et k = 1 conviennent, soit −π/12 et 11π/12.
```

par :

```md
3. Pour −π/12 + kπ : −π < −π/12 + kπ ≤ π donne −11/12 < k ≤ 13/12, donc k = 0 ou k = 1, soit −π/12 et 11π/12.
```

  Révision Q5 partirait alors de la même famille que l'exemple (π/12, même intervalle). Changer son énoncé et son explication, réponse 4 inchangée :

```json
{
  "prompt": "Une résolution donne la famille x = −π/9 + 2kπ/3, k ∈ ℤ. Combien de ces réels appartiennent à [0 ; 3π] ? Saisir un nombre.",
  "explanation": "0 ≤ −π/9 + 2kπ/3 ≤ 3π donne 1/6 ≤ k ≤ 14/3, donc k = 1, 2, 3 ou 4 : 4 réels."
}
```

- **m6 — `cours.md`, « Les inéquations », méthode** : « la droite x = a » emploie x pour une abscisse alors que x est l'angle. Remplacer :

```md
à droite de la droite x = a pour cos x > a, au-dessus de y = a pour sin x > a.
```

par :

```md
les points d'abscisse supérieure à a pour cos x > a, d'ordonnée supérieure à a pour sin x > a.
```

- **m7 — `cours.md`, `::: verifie` « tan x = −1 »** : l'ensemble de résolution manque. Remplacer :

```md
Donner les valeurs interdites puis résoudre.
```

par :

```md
Donner les valeurs interdites, puis résoudre dans ℝ.
```

- **m8 — `cours.md`, figure de la tangente** : le fond blanc des étiquettes O et π/3 coupe la droite et le cercle. Remplacer `<text x="139.0" y="185.0"` par `<text x="163.0" y="187.0"`, et `<text x="174.0" y="98.7"` par `<text x="213.0" y="104.0"`.
- **m9 — les fichiers modifiés** : passer `prettier --write` avant la livraison.

## Revérification

**Verdict : ne part pas** (0 BLOCKER, 3 MAJOR, 0 MINOR). Les trois viennent des corrections proposées au premier passage, pas de leur application.

Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites.

- **Application** : M1 à M7 et m1 à m9 sont en place. Les sept fichiers sont identiques à la copie corrigée testée au premier passage.
- **Clés** : questions réécrites re-calculées, clés justes, une seule bonne réponse chacune. Les ajouts au cours sont mathématiquement exacts. Chaque piège de `coursePitfalls` reste exécuté par un distracteur.
- **Figures** : celle de la tangente et celle de révision Q4 rendues et regardées ; exactes, étiquettes dégagées, réponse non marquée.
- **Contrôles** : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier verts ; clé la plus longue 3/27 ; 0 paire proche.
- **Rejeu, questions sans défaut** : boss Q1 (le cas limite de M4 rejette aussi cos x = 0, mais dans un produit, pas entre deux tangentes) ; boss Q5 (trinôme à résoudre) ; révision Q1, Q4, Q5 et Q6 ; défi Q4 ; pratique Q2, qui applique la règle π − α sans reprendre d'exemple.

### R1 — MAJOR — `cours.md`, cas limite ajouté par M5 : donne la réponse de quiz Q3

« tan x = −√3, donc x = −π/3 + kπ » est la résolution demandée par quiz Q3. Garder le quiz et remplacer dans le cours :

```md
Ainsi tan²x = 3 donne tan x = √3 ou tan x = −√3, donc x = π/3 + kπ ou x = −π/3 + kπ.
```

par :

```md
Ainsi tan²x = √3 tan x donne tan x (tan x − √3) = 0, donc x = kπ ou x = π/3 + kπ.
```

### R2 — MAJOR — `exercices/02-boss.json` Q4 : reprend le calcul d'un piège

sin 3x = 1 mène à 3x = π/2 + 2kπ, donc x = π/6 + 2kπ/3 : c'est mot pour mot le piège de « Comparer deux angles ». Remplacer la question :

```json
{
  "prompt": "Le produit cos x cos 3x est égal à cos x pour certains réels de ]0 ; 2π[. Lesquels ?",
  "options": [
    {
      "id": "a",
      "text": "{2π/3 ; 4π/3}",
      "misconceptionTag": "math.trig.division-par-facteur-perd-solutions"
    },
    {
      "id": "b",
      "text": "{π/2 ; 2π/3 ; 4π/3 ; 3π/2}"
    },
    {
      "id": "c",
      "text": "{2π/3 ; π ; 4π/3}",
      "misconceptionTag": "math.trig.famille-cos-sin-confondues"
    },
    {
      "id": "d",
      "text": "{π/3 ; π/2 ; π ; 3π/2 ; 5π/3}",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    }
  ],
  "correctOption": "b",
  "explanation": "cos x (cos 3x − 1) = 0. cos x = 0 donne π/2 et 3π/2. cos 3x = 1 donne x = 2kπ/3, soit 2π/3 et 4π/3 dans ]0 ; 2π[. Diviser par cos x ferait perdre π/2 et 3π/2.",
  "difficulty": 3
}
```

### R3 — MAJOR — `quiz.json` Q6 : la réponse est une phrase du cours

Une fois 5/2 rejeté, il reste cos x = −1, dont le cours écrit la solution « x = π + 2kπ » dans ses cas particuliers. De plus aucun distracteur ne teste l'oubli du rejet. Remplacer la question :

```json
{
  "prompt": "On pose t = cos x dans une équation du second degré. Quelles racines en t donnent exactement une solution x dans [0 ; 2π[ ?",
  "options": [
    {
      "id": "a",
      "text": "t = −1 et t = 2"
    },
    {
      "id": "b",
      "text": "t = 0 et t = 3",
      "misconceptionTag": "math.trig.solutions-seconde-famille-oubliee"
    },
    {
      "id": "c",
      "text": "t = −1 et t = 1",
      "misconceptionTag": "math.trig.solutions-intervalle-mal-comptees"
    },
    {
      "id": "d",
      "text": "t = 1/2 et t = −2",
      "misconceptionTag": "math.trig.solutions-seconde-famille-oubliee"
    }
  ],
  "correctOption": "a",
  "explanation": "Une racine hors de [−1 ; 1] ne donne aucun x : 2, 3 et −2 sont rejetées. Sur un tour, cos x = −1 n'a que la solution π. Les racines 0 et 1/2 donnent chacune deux solutions ; −1 et 1 en donnent deux ensemble, π et 0.",
  "difficulty": 2
}
```

**Contrôle de R1 à R3** : appliquées ensemble sur une copie hors dépôt, passées à Prettier ; `content:check`, `content:qa:strict`, `content:figures:check` et `content:tranche --strict-lessons` verts, clé la plus longue 3/27, 0 paire proche. Clés recalculées, et textes relus face aux exemples, pièges, cas limites et `::: verifie` du cours : aucun rejeu.

## Clôture

R1 à R3 reprises de la copie corrigée, clés recalculées numériquement à part ; fichiers identiques à la copie. Verdict : **peut partir**.
