# Audit — 12-formules-trigonometriques (3ème Sciences techniques, fiche § 2.12)

**Verdict : ne part pas** (0 BLOCKER, 4 MAJOR, 9 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, puis contrôlées avec sympy : **0 clé fausse**, aucune double réponse juste. Chaque formule fausse des distracteurs a été évaluée numériquement en trois points sur l'énoncé donné : toutes sont bien fausses. Exemples, pièges et vérifications du cours recalculés : aucun résultat faux. 5 figures rendues dans Chrome : mathématiquement exactes, étiquettes à déplacer (m1).

Gates du chapitre : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 2/27, la plus courte 2/27 ; 0 paire proche.
Toutes les corrections ci-dessous, MINOR compris, ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict` et `content:tranche --strict-lessons` verts, clé la plus longue 1/27, 0 paire proche ; figures corrigées rendues et regardées.

## Points demandés

- **Conditions d'existence** : justes partout (addition : a, b et a ± b ; duplication : a et 2a ; t = tan(a/2) : a ≠ π + 2kπ ; 1 + tan²x : x ≠ π/2 + kπ). La coquille du manuel (α ≠ kπ, p. 213) n'est pas reprise. Une seule écriture ambiguë : m2.
- **Défi Q6** : acceptable. Elle se résout avec le cours seul (développer cos(t − π/3), puis linéariser cos²t et sin t cos t), mais l'explication passe par une somme de cosinus que le cours ne montre que pour le sinus. Une phrase suffit, incluse dans M1.
- **Équations trigonométriques** : aucune. Boss Q1 lit un point du cercle, dans l'esprit des ex. 17 et 22.
- **Cotangente** : absence acceptable. La fiche ne la donne qu'en exercices (ex. 24-25), elle est hors Résumé, déjà enseignée en 2ème, et rien ne la teste ici. Rappel facultatif d'une ligne : m9.
- **Chapitre 06** : tableau des signes identique, sin(x + π/2) = cos x cohérent. Le rappel sin(X + π) ne figure sous cette forme ni dans son cours ni dans ses explications ; rien à concilier.
- **Bac techniques, missions d'examen comprises** : pas de doublon. cos(7π/12) et tan(π/8) y sont tirés de nombres complexes. **2ème** : un doublon, M2.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md`, « Formules d'addition » : lire une formule de droite à gauche n'est jamais montré, trois questions le demandent

Quiz Q5, révision Q4 et défi Q4 contractent une expression en un seul terme ; défi Q4 demande en plus de mettre √3 en facteur. Le cours ne fait que développer (la fiche consacre l'ex. 12 à ce geste). Remplacer la phrase « En ajoutant les formules de sin(a + b) … = 2 sin a cos b. » par :

::: exemple Lire une formule à l'envers
Réduire cos t + sin t à un seul cosinus.

1. On met √2 en facteur, pour faire apparaître un cosinus et un sinus connus : √2 ((√2/2) cos t + (√2/2) sin t).
2. √2/2 = cos(π/4) = sin(π/4) : la parenthèse est cos t cos(π/4) + sin t sin(π/4).
3. C'est la formule de cos(a − b) : cos t + sin t = √2 cos(t − π/4).

:::

En ajoutant les formules de sin(a + b) et de sin(a − b), on transforme une somme en produit : sin(a + b) + sin(a − b) = 2 sin a cos b. De même, en ajoutant celles de cos(a + b) et de cos(a − b) : 2 cos a cos b = cos(a + b) + cos(a − b).

### M2 — `02-boss.json` Q1 : doublon de la 2ème, et question de lecture sur le cercle sans figure

`math-2eme-sec-sciences-info/14-trigonometrie` boss Q2 demande déjà l'angle de tangente −√3 : même valeur, même réponse 2π/3. De plus l'énoncé décrit en mots une figure à construire. Remplacer (figure vérifiée : T, O et la droite sont alignés, aucun point du cercle n'est marqué) :

```json
{
  "prompt": "Sur la figure, la droite (OM) coupe en T(1 ; √3) la tangente au cercle en A, et M est à gauche de l'axe (OB).\n<svg viewBox=\"0 0 280 270\"><title>La droite (OM) et la tangente en A au cercle trigonométrique</title><circle cx=\"130\" cy=\"155\" r=\"70\" fill=\"none\" stroke=\"#0f172a\" stroke-width=\"1.8\"/><line x1=\"35\" y1=\"155\" x2=\"245\" y2=\"155\" stroke=\"#94a3b8\" stroke-width=\"1.2\"/><line x1=\"130\" y1=\"250\" x2=\"130\" y2=\"20\" stroke=\"#94a3b8\" stroke-width=\"1.2\"/><line x1=\"200\" y1=\"250\" x2=\"200\" y2=\"15\" stroke=\"#94a3b8\" stroke-width=\"1.6\"/><line x1=\"80\" y1=\"241.6\" x2=\"207\" y2=\"21.6\" stroke=\"#0f172a\" stroke-width=\"1.4\"/><circle cx=\"200\" cy=\"33.8\" r=\"4\" fill=\"#b45309\"/><g font-size=\"13\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"4\" stroke-linejoin=\"round\"><text x=\"210\" y=\"172\" text-anchor=\"middle\">A</text><text x=\"119\" y=\"78\" text-anchor=\"middle\">B</text><text x=\"142\" y=\"171\" text-anchor=\"middle\">O</text><text x=\"209\" y=\"46\" text-anchor=\"start\" fill=\"#b45309\">T(1 ; √3)</text></g></svg>\nQuel réel de [0 ; 2π[ est associé à M ?",
  "options": [
    {
      "id": "a",
      "text": "π/3",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    },
    {
      "id": "b",
      "text": "7π/6",
      "misconceptionTag": "math.trig.quart-de-tour-echange-ou-signe-errone"
    },
    {
      "id": "c",
      "text": "2π/3",
      "misconceptionTag": "math.trig.angle-associe-signe-errone"
    },
    {
      "id": "d",
      "text": "4π/3"
    }
  ],
  "correctOption": "d",
  "explanation": "L'ordonnée de T est tan x = √3, et M est à gauche : cos x < 0, donc sin x = √3 cos x < 0. M est au troisième quart, x = π + π/3 = 4π/3. Le réel π/3 a la même tangente mais correspond au point opposé, à droite.",
  "difficulty": 2
}
```

### M3 — `quiz.json` Q2 : clé reconnaissable à sa forme

−3π/2 est la seule fraction, le seul nombre négatif et l'option la plus longue, face à trois multiples entiers de π. Remplacer les options et l'explication, énoncé inchangé :

```json
{
  "options": [
    {
      "id": "a",
      "text": "−π",
      "misconceptionTag": "math.trig.tangente-conditions-oubliees"
    },
    {
      "id": "b",
      "text": "−3π/2"
    },
    {
      "id": "c",
      "text": "3π/4"
    },
    {
      "id": "d",
      "text": "−2π/3"
    }
  ],
  "correctOption": "b",
  "explanation": "tan x n'existe pas quand cos x = 0 : c'est le cas pour −3π/2 = π/2 − 2π. En −π, c'est le sinus qui est nul, donc tan(−π) = 0. En 3π/4 et en −2π/3, le cosinus vaut −√2/2 et −1/2 : la tangente existe."
}
```

### M4 — `03-revision.json` Q6 et `04-defi.json` Q1 : distracteur éliminé à vue

61/25 pour un sinus et 4/3 pour un cosinus dépassent 1 : le cours enseigne que c'est impossible.

Révision Q6, options (clé c et explication inchangées) :

```json
{
  "options": [
    {
      "id": "a",
      "text": "11/50",
      "misconceptionTag": "math.trig.duplication-coefficient-errone"
    },
    {
      "id": "b",
      "text": "1/5",
      "misconceptionTag": "math.geo.identite-trigo-sans-carres"
    },
    {
      "id": "c",
      "text": "11/25"
    },
    {
      "id": "d",
      "text": "−11/25",
      "misconceptionTag": "math.alg.carre-somme-signe-double-produit"
    }
  ]
}
```

Défi Q1, options et explication (clé b inchangée) :

```json
{
  "options": [
    {
      "id": "a",
      "text": "12/13",
      "misconceptionTag": "math.trig.quart-de-tour-echange-ou-signe-errone"
    },
    {
      "id": "b",
      "text": "5/13"
    },
    {
      "id": "c",
      "text": "5/9"
    },
    {
      "id": "d",
      "text": "−5/13"
    }
  ],
  "explanation": "Avec t = tan(a/2) : cos a = (1 − t²)/(1 + t²) = (5/9)/(13/9) = 5/13. Le nombre 12/13 est sin a, et −5/13 vient d'un numérateur écrit t² − 1."
}
```

## MINOR

- **m1 — `cours.md`, figures 1 à 4** : l'étiquette O est barrée par un rayon, une diagonale ou la droite y = x ; dans la figure 2, le halo de M efface un morceau du cercle. Placer O en `x="182.0" y="151.0"` (figures 1 et 4), `x="152.0" y="151.0"` (figure 2), `x="182.0" y="164.0"` (figure 3), et M de la figure 2 en `x="222.0" y="106.0"`.
- **m2 — `cours.md`, « Périodicité »** : k sert à la fois dans la condition et dans la formule. Remplacer « Pour x ≠ π/2 + kπ : tan(x + kπ) = tan x. » par « Si cos x ≠ 0, alors tan(x + kπ) = tan x pour tout k ∈ ℤ. »
- **m3 — `cours.md`, « Formules d'addition »** : les formules arrivent sans dire d'où elles viennent (activité 14). Ajouter à la fin de l'ancrage : « On calcule de deux façons les coordonnées du point associé à a + b, et on obtient : »
- **m4 — `cours.md`, « Duplication »** : aucun cas limite pour tan 2a. Après « Ce sont les formules d'addition avec b = a. », ajouter : « Cas limite : pour a = π/4, tan a = 1 annule 1 − tan²a, et tan(π/2) n'existe pas. »
- **m5 — `02-boss.json` Q5** : la clé réunit les deux options « seulement ». Énoncé, clé c et explication inchangés, options :

```json
{
  "options": [
    {
      "id": "a",
      "text": "x = π/4 seulement",
      "misconceptionTag": "math.trig.tangente-conditions-oubliees"
    },
    {
      "id": "b",
      "text": "x = π/4 ou x = 3π/4",
      "misconceptionTag": "math.trig.tangente-conditions-oubliees"
    },
    {
      "id": "c",
      "text": "x = π/4 ou x = π/2"
    },
    {
      "id": "d",
      "text": "x = π/2 ou x = 3π/4",
      "misconceptionTag": "math.trig.tangente-conditions-oubliees"
    }
  ]
}
```

- **m6 — `04-defi.json` Q3** : l'intervalle de a ne sert pas, et cos a = −4/5 dans ]π/2 ; π[ est l'étape intermédiaire de boss Q4. Remplacer :

```json
{
  "prompt": "On donne cos a = −3/4. Calculer sin(2a − π/2), sous forme décimale.",
  "answerKey": {
    "value": -0.125
  },
  "explanation": "sin(2a − π/2) = −sin(π/2 − 2a) = −cos 2a. Or cos 2a = 2 × 9/16 − 1 = 1/8, donc le résultat est −1/8 = −0,125."
}
```

- **m7 — `01-pratique.json` Q4, explication** : « Les justes écritures des autres sont −sin x, sin x et −cos x » suppose l'ordre des options, qui est mélangé. Remplacer par : « π/2 − x échange sinus et cosinus sans signe : sin(π/2 − x) = cos x. Les autres égalités se corrigent ainsi : cos(π/2 + x) = −sin x, sin(π − x) = sin x et cos(π + x) = −cos x. »
- **m8 — `03-revision.json` Q5** : 5/3 est le quotient renversé, sans étiquette. Ajouter `"misconceptionTag": "math.trig.addition-signe-ou-appariement-errone"`.
- **m9 — `cours.md`, « La tangente » (facultatif)** : après le cas limite, ajouter : « La **cotangente**, vue en 2ème année, est le rapport inverse : cotan x = cos x / sin x, pour x ≠ kπ, k ∈ ℤ. »

## Revérification

**Verdict : peut partir** (0 BLOCKER, 0 MAJOR, 1 MINOR de mise en forme).

Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites.

- **Application** : les 4 MAJOR et les 9 MINOR (cotangente comprise) sont en place. Les JSON, comparés champ par champ à la version corrigée testée au premier passage, n'ont aucune différence ; `cours.md` n'en diffère que par une ligne vide avant la phrase sur la cotangente. `resume.md` et `chapter.json` sont inchangés.
- **Questions touchées** (quiz Q2 ; pratique Q4 ; boss Q1 et Q5 ; révision Q5 et Q6 ; défi Q1 et Q3) : clés justes, une seule bonne option, explications conformes à la clé. L'exemple, les cas limites et les phrases ajoutés au cours sont exacts, conditions d'existence comprises.
- **Figures** : les 4 figures retouchées du cours et celle de boss Q1 rendues dans Chrome et regardées. Étiquettes dégagées, cercle entier, droite passant bien par O et T, réponse non marquée.
- **Rejeu d'un passage du cours** : aucun. Les cas les plus proches de l'exemple « Lire une formule à l'envers » (cos t + sin t) :
  - quiz Q5 : autres coefficients, aucune mise en facteur, formule de la somme et non de la différence ;
  - révision Q4 : reconnaissance directe, sans mise en facteur ;
  - révision Q6 : même expression cos x + sin x, mais le geste est l'élévation au carré ;
  - défi Q4 : il faut d'abord développer v₂, puis mettre √3 en facteur.
  - Par ailleurs, défi Q3 utilise le résultat du `::: verifie` sin(x − π/2) = −cos x, mais y enchaîne la duplication ; défi Q2 et Q6 appliquent les formules à des angles à identifier.
- **Gates** : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 1/27 ; 0 paire proche.

### MINOR

- **m10 — les 5 fichiers JSON** : `prettier --check` les signale. Sur `quiz.json`, le seul écart est le saut de ligne final manquant. Lancer `prettier --write` sur les cinq avant le commit.

## Clôture

m10 (Prettier) appliqué ; contrôles relancés à la livraison. Verdict : **peut partir**.
