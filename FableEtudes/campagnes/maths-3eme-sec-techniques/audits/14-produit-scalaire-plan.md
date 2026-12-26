# Audit — 14-produit-scalaire-plan (3ème Sciences techniques, fiche § 2.14)

**Verdict : ne part pas** (0 BLOCKER, 7 MAJOR, 9 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, calculs refaits en Python : **0 clé fausse**, aucune double réponse juste. Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 6 figures rendues dans Chromium et contrôlées en coordonnées : exactes, sans chevauchement.

Gates sur le chapitre tel quel : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 1/29, la plus courte 3/29 ; 0 paire proche.

**Contrôle des corrections.** Les 16 corrections ci-dessous, MINOR compris, ont été appliquées **ensemble sur une copie hors dépôt** (`/tmp/claude-0/s/353442659350/scratchpad/audit-14-produit-scalaire-plan/copie/`). Sur cette copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 1/29, 0 paire proche. Les deux figures neuves ont été rendues et regardées. Aucune n'a été contrôlée isolément.

## Points demandés

- **Ensembles de points.** MA⃗.MB⃗ = k : trois cas justes (vide, point O, cercle), au cours et au résumé. MA/MB : juste, k = 1 exclu mais sans dire ce qu'il donne (m8). Sommes de carrés : la formule est juste, mais les cas point et vide ne sont pas traités alors que deux questions les testent (M6).
- **Erreurs du manuel** : absentes toutes les trois. La figure p. 239 n'est pas reprise (autre rapport, figure exacte), la formule de l'ex. 2 b) est écrite avec les carrés, l'équivalence fausse de l'ex. 11 3) b) n'apparaît pas. L'erreur du Résumé p. 240 (AC⃗ pour AH⃗) n'est pas reprise non plus.
- **Figures** : aucun U+20D7 dans un SVG ; les flèches sont tracées.
- **Rejeu du cours** : M2, M3, M4, et m1, m2 plus légers.
- **Sinus par le déterminant** : exemple au cours, aucune question ; M4 le teste. **Distance d'un point à une droite** : exemple au cours (sans la formule générale, conforme aux bornes) ; OH = |k|/‖u⃗‖ n'est jamais calculé (m7).
- **Doublons, 2ème** : M1, m3, m5. **Bac techniques, missions d'examen comprises** : pas de doublon. Ses produits scalaires sont dans l'espace, ses cercles viennent d'affixes.

## BLOCKER

Aucun.

## MAJOR

### M1 — `04-defi.json` Q6 : doublon de la 2ème

`math-2eme-sec-sciences-info/15-geometrie-analytique` boss Q5 demande déjà c pour que 3x + 4y + c = 0 soit tangente à un cercle de centre O : même droite, même tâche, seul le rayon est à trouver ici. Remplacer par une question qui enchaîne ligne de niveau et somme de carrés :

```json
{
  "prompt": "On donne AB = 10. Pour quel réel k les conditions MA⃗.MB⃗ = k et MA² + MB² = 122 définissent-elles le même cercle ?",
  "options": [
    {
      "id": "a",
      "text": "−11",
      "misconceptionTag": "math.alg.carre-somme-signe-double-produit"
    },
    {
      "id": "b",
      "text": "11"
    },
    {
      "id": "c",
      "text": "36",
      "misconceptionTag": "math.vec.lieu-cercle-rayon-mal-lu"
    },
    {
      "id": "d",
      "text": "22",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    }
  ],
  "correctOption": "b",
  "explanation": "Avec O milieu de [AB], MA² + MB² = 2MO² + 25 + 25 = 122 donne MO² = 36 : cercle de centre O et de rayon 6. Alors k = MO² − 5² = 36 − 25 = 11. La valeur 36 est MO², et non MA⃗.MB⃗.",
  "difficulty": 3
}
```

L'étiquette `math.vec.projection-norme-oubliee`, employée seulement par cette question, n'a alors plus d'usage dans le corpus ; elle peut rester au registre.

### M2 — `03-revision.json` Q2 : rejoue l'exemple du cours

La clé (0,6 ; 0,8), (−0,8 ; 0,6) reprend la base (0,8 ; 0,6), (−0,6 ; 0,8) de l'exemple « Un angle, puis une nouvelle base », coordonnées échangées. Remplacer :

```json
{
  "prompt": "Dans une base orthonormée, e₁⃗(5/13 ; −12/13). Pour quel vecteur e₂⃗ le couple (e₁⃗, e₂⃗) est-il une base orthonormée ?",
  "options": [
    {
      "id": "a",
      "text": "(12 ; 5)",
      "misconceptionTag": "math.vec.base-orthonormee-une-seule-condition"
    },
    {
      "id": "b",
      "text": "(12/13 ; −5/13)",
      "misconceptionTag": "math.vec.base-orthonormee-une-seule-condition"
    },
    {
      "id": "c",
      "text": "(12/13 ; 5/13)"
    },
    {
      "id": "d",
      "text": "(5/13 ; 12/13)",
      "misconceptionTag": "math.vec.base-orthonormee-une-seule-condition"
    }
  ],
  "correctOption": "c",
  "explanation": "e₁⃗ est de norme 1. Il faut ‖e₂⃗‖ = 1 et e₁⃗.e₂⃗ = 0 : (12/13 ; 5/13) convient, car 60/169 − 60/169 = 0. Le vecteur (12 ; 5) est orthogonal à e₁⃗, mais de norme 13.",
  "difficulty": 2
}
```

### M3 — `04-defi.json` Q4 : la réponse est écrite dans un piège du cours

Le piège « perdre le signe du cosinus » dit qu'avec Â = 2π/3 le terme devient + bc : c'est l'énoncé et la clé. L'exemple 3 trouve aussi 2π/3. Remplacer :

```json
{
  "prompt": "Les côtés d'un triangle ABC vérifient (b + c)² − a² = (2 + √3)bc, avec a = BC, b = AC et c = AB. Que vaut l'angle Â ?",
  "options": [
    {
      "id": "a",
      "text": "π/3",
      "misconceptionTag": "math.geo.valeurs-remarquables-confondues"
    },
    {
      "id": "b",
      "text": "π/6"
    },
    {
      "id": "c",
      "text": "5π/6",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "d",
      "text": "2π/3"
    }
  ],
  "correctOption": "b",
  "explanation": "On développe : b² + c² + 2bc − a² = (2 + √3)bc, donc b² + c² − a² = √3 bc. Or b² + c² − a² = 2bc cos Â : cos Â = √3/2 et Â = π/6.",
  "difficulty": 3
}
```

### M4 — `04-defi.json` Q5 : rejoue un `::: verifie`, en défi

« À toi : l'angle droit » tire déjà u⃗.v⃗ de ‖u⃗‖, ‖v⃗‖ et ‖u⃗ + v⃗‖ ; il ne reste qu'une valeur remarquable à lire. Remplacer par une question sur le sinus, enseigné et jamais testé :

```json
{
  "prompt": "Dans une base orthonormée directe, ‖u⃗‖ = 2, ‖v⃗‖ = 3, u⃗.v⃗ = −3 et dét(u⃗, v⃗) = −3√3. Quelle est la mesure principale de (u⃗, v⃗) ?",
  "options": [
    {
      "id": "a",
      "text": "2π/3",
      "misconceptionTag": "math.trig.signe-du-quadrant-ignore"
    },
    {
      "id": "b",
      "text": "−π/3",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "c",
      "text": "−5π/6",
      "misconceptionTag": "math.geo.cosinus-sinus-confondus"
    },
    {
      "id": "d",
      "text": "−2π/3"
    }
  ],
  "correctOption": "d",
  "explanation": "cos (u⃗, v⃗)^ = −3/6 = −1/2 et sin (u⃗, v⃗)^ = −3√3/6 = −√3/2 : la mesure principale est −2π/3. Le cosinus seul laisse le choix entre 2π/3 et −2π/3 ; le signe du déterminant tranche.",
  "difficulty": 3
}
```

### M5 — `01-pratique.json` Q5 et `quiz.json` Q1 : distracteurs équivalents entre eux

Pratique Q5 : (−5 ; 3) et (5 ; −3) sont opposés, donc orthogonaux ou non ensemble, et la clé (10 ; 6) est la seule option sans 3 ni 5. Quiz Q1 : π/2 et −π/2 ont le même cosinus nul. Remplacer :

```json
{
  "prompt": "Dans une base orthonormée, lequel de ces vecteurs est orthogonal à u⃗(3 ; −5) ?",
  "options": [
    {
      "id": "a",
      "text": "(−10 ; 6)"
    },
    {
      "id": "b",
      "text": "(10 ; 6)"
    },
    {
      "id": "c",
      "text": "(6 ; 10)",
      "misconceptionTag": "math.vec.ps-coordonnees-croisees"
    },
    {
      "id": "d",
      "text": "(6 ; −10)"
    }
  ],
  "correctOption": "b",
  "explanation": "3 × 10 + (−5) × 6 = 0. Le vecteur (6 ; −10) vaut 2u⃗ : il est colinéaire à u⃗. Pour (−10 ; 6), le produit vaut −60 ; pour (6 ; 10), il vaut −32.",
  "difficulty": 1
}
```

```json
{
  "prompt": "u⃗ et v⃗ sont non nuls et u⃗.v⃗ = −‖u⃗‖ × ‖v⃗‖. Quelle est la mesure principale de (u⃗, v⃗) ?",
  "options": [
    {
      "id": "a",
      "text": "0",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "b",
      "text": "π/2"
    },
    {
      "id": "c",
      "text": "π"
    },
    {
      "id": "d",
      "text": "2π/3"
    }
  ],
  "correctOption": "c",
  "explanation": "L'égalité impose cos (u⃗, v⃗)^ = −1 : les vecteurs sont colinéaires et de sens contraires, la mesure principale est π. La valeur 0 donnerait +‖u⃗‖ × ‖v⃗‖, et 2π/3 seulement −(1/2)‖u⃗‖ × ‖v⃗‖.",
  "difficulty": 1
}
```

### M6 — `cours.md`, « Sommes de carrés » : cas point et cas vide testés sans être enseignés

Révision Q5 (réduit à G) et défi Q2 (vide) reposent sur la discussion de αMA² + βMB² = m, absente de la propriété et des exemples ; seul le `::: retenir` nomme les cas. Trois ajouts :

1. À la fin de la propriété, après « … = (α + β)MG² + αGA² + βGB². » :

```markdown

Pour αMA² + βMB² = m, on isole MG² = (m − αGA² − βGB²)/(α + β). Si ce nombre est strictement positif, c'est un cercle de centre G ; s'il est nul, le seul point G ; s'il est strictement négatif, l'ensemble est vide.
```

2. Après l'étape 3 de l'exemple :

```markdown
4. Avec 18 au lieu de 36, 3MG² = 18 − 24 = −6 : impossible, l'ensemble est vide.
```

3. `resume.md`, dernière puce, remplacer « αMA² + βMB² se réduit par le barycentre si α + β ≠ 0 ; MA = kMB donne MA² = k²MB² » par « si α + β ≠ 0 et G est le barycentre de (A, α) et (B, β), αMA² + βMB² = m donne la valeur de MG² : cercle si elle est positive, point G si elle est nulle, vide si elle est négative ; pour k > 0, MA = kMB donne MA² = k²MB² ».

### M7 — `02-boss.json` Q5 : l'explication cite le rang des options

« Les deux premiers points sont… » : les options sont mélangées à l'affichage. Remplacer l'explication :

```json
{
  "explanation": "La hauteur issue de C est x = 1. Celle issue de A vérifie AM⃗.BC⃗ = 0, soit −4(x + 1) + 4y = 0, donc y = x + 1. Elles se coupent en (1 ; 2). Le point (5/3 ; 4/3) est le centre de gravité, et (2 ; 1) le centre du cercle circonscrit."
}
```

## MINOR

- **m1 — `01-pratique.json` Q1** : même déplacement (15 m), même formule et même angle π/3 que l'exemple du chariot et sa figure. Remplacer :

```json
{
  "prompt": "Une force constante de 40 N, qui déplace une caisse de 15 m, fournit un travail de 300√2 J. Quel angle géométrique fait-elle avec le déplacement ?",
  "options": [
    {
      "id": "a",
      "text": "π/6",
      "misconceptionTag": "math.geo.valeurs-remarquables-confondues"
    },
    {
      "id": "b",
      "text": "π/4"
    },
    {
      "id": "c",
      "text": "3π/4",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "d",
      "text": "π/3",
      "misconceptionTag": "math.geo.valeurs-remarquables-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "300√2 = 40 × 15 × cos θ donne cos θ = √2/2, donc θ = π/4. L'angle 3π/4 donnerait un travail négatif.",
  "difficulty": 1
}
```

- **m2 — `01-pratique.json` Q2** : mêmes valeurs (côté 4, π/3, résultat ±8) que le piège du triangle équilatéral. Remplacer :

```json
{
  "prompt": "ABCD est un losange de côté 6 avec BAD^ = π/3. Que vaut AB⃗.BC⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "−18",
      "misconceptionTag": "math.vec.ps-origines-differentes"
    },
    {
      "id": "b",
      "text": "36",
      "misconceptionTag": "math.vec.ps-cosinus-oublie"
    },
    {
      "id": "c",
      "text": "18√3",
      "misconceptionTag": "math.geo.cosinus-sinus-confondus"
    },
    {
      "id": "d",
      "text": "18"
    }
  ],
  "correctOption": "d",
  "explanation": "Dans le losange, BC⃗ = AD⃗. Donc AB⃗.BC⃗ = AB⃗.AD⃗ = 6 × 6 × cos (π/3) = 18. L'angle ABC^ du losange n'est pas l'angle des deux vecteurs.",
  "difficulty": 1
}
```

- **m3 — `03-revision.json` Q1** : AB = 4, AC = 6 et BC² = 28 sont ceux de `math-2eme-sec-sciences-info/14-trigonometrie` révision Q5. De plus, l'étiquette « cosinus oublié » du distracteur 100 ne donne pas 100. Remplacer :

```json
{
  "prompt": "Dans ABC, AB = 4, AC = 10 et Â = 2π/3. Une copie écrit : « BC² = 16 + 100 − 2 × 4 × 10 × 1/2 = 76 ». Quel jugement est juste ?",
  "options": [
    {
      "id": "a",
      "text": "La copie est juste : BC² = 76",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "b",
      "text": "cos Â vaut −1/2, donc BC² = 156"
    },
    {
      "id": "c",
      "text": "Le facteur 2 est en trop : BC² = 96",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    },
    {
      "id": "d",
      "text": "Il faut ajouter 2 × 40 : BC² = 196"
    }
  ],
  "correctOption": "b",
  "explanation": "cos (2π/3) = −1/2, donc BC² = 16 + 100 + 40 = 156. La copie a pris le cosinus de π/3.",
  "difficulty": 2
}
```

- **m4 — `03-revision.json` Q6** : u⃗ = v⃗ entraîne deux autres options et contredit l'énoncé (u⃗ − v⃗ serait nul) : éliminé à vue. Remplacer :

```json
{
  "prompt": "Deux vecteurs non nuls vérifient ‖u⃗ + v⃗‖ = ‖u⃗ − v⃗‖. Que peut-on en déduire ?",
  "options": [
    {
      "id": "a",
      "text": "‖u⃗‖ = ‖v⃗‖",
      "misconceptionTag": "math.alg.difference-carres-confondue"
    },
    {
      "id": "b",
      "text": "u⃗ et v⃗ forment un angle aigu"
    },
    {
      "id": "c",
      "text": "u⃗ et v⃗ sont colinéaires"
    },
    {
      "id": "d",
      "text": "u⃗ et v⃗ sont orthogonaux"
    }
  ],
  "correctOption": "d",
  "explanation": "Les carrés scalaires donnent u⃗² + 2u⃗.v⃗ + v⃗² = u⃗² − 2u⃗.v⃗ + v⃗², donc u⃗.v⃗ = 0. L'égalité des normes traduirait, elle, (u⃗ + v⃗).(u⃗ − v⃗) = 0.",
  "difficulty": 2
}
```

- **m5 — `cours.md`, « Le troisième côté »** : la grue (5, 8, 60°, 7) est le triangle de `14-trigonometrie` boss Q6 en 2ème. Ancrage : « Une grue a un mât AB de 7 m et une flèche AC de 15 m ». Étape 2 : « BC² = 225 + 49 − 2 × 15 × 7 × 1/2 = 169 : le câble mesure 13 m. » Figure :

````markdown
::: figure Le mât de 7 m et la flèche de 15 m enferment l'angle de 60° : le câble [BC] mesure 13 m
<svg viewBox="0 0 320 250"><title>Grue : mât AB de 7 m, flèche AC de 15 m faisant 60 degrés avec le mât, câble BC</title><line x1="10" y1="225" x2="310" y2="225" stroke="#94a3b8" stroke-width="2"/><line x1="50" y1="225" x2="50" y2="106" stroke="#0f172a" stroke-width="4"/><line x1="50" y1="225" x2="270.8" y2="97.5" stroke="#d97706" stroke-width="4"/><line x1="50" y1="106" x2="270.8" y2="97.5" stroke="#0f6e56" stroke-width="2"/><polyline points="81.2,207.0 80.2,205.4 79.1,203.8 78.0,202.3 76.8,200.9 75.5,199.5 74.1,198.2 72.7,197.0 71.2,195.9 69.6,194.8 68.0,193.8 66.3,192.9 64.6,192.1 62.9,191.4 61.1,190.8 59.3,190.2 57.5,189.8 55.6,189.4 53.8,189.2 51.9,189.0 50.0,189.0" fill="none" stroke="#0f172a" stroke-width="2.2"/><circle cx="50" cy="225" r="3.8" fill="#0f172a"/><circle cx="50" cy="106" r="3.8" fill="#0f172a"/><circle cx="270.8" cy="97.5" r="3.8" fill="#0f172a"/><text x="36" y="242" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="36" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="284.8" y="101.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="28" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7 m</text><text x="176" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15 m</text><text x="162" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13 m</text><text x="86" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text></svg>
:::
````

- **m6 — `cours.md`, « Dans un repère orthonormé »** : seule section d'angle sans figure. Insérer avant `::: exemple Un angle, puis une nouvelle base` :

````markdown
::: figure Les vecteurs de coordonnées (√3 ; 1) et (1 ; √3) sont lus dans le repère ; l'angle de u⃗ vers v⃗ reste à calculer
<svg viewBox="0 0 250 225"><title>Deux vecteurs de même origine O dans un repère orthonormé</title><line x1="15" y1="190" x2="235" y2="190" stroke="#94a3b8" stroke-width="1.5"/><line x1="50" y1="215" x2="50" y2="30" stroke="#94a3b8" stroke-width="1.5"/><line x1="171.2" y1="120" x2="171.2" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="120" y1="68.8" x2="50" y2="68.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="120" y1="186" x2="120" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="46" y1="120" x2="54" y2="120" stroke="#0f172a" stroke-width="1.6"/><line x1="50" y1="190" x2="171.2" y2="120" stroke="#d97706" stroke-width="2.4"/><path d="M171.2 120 L164.5 128.5 L160.5 121.5 z" fill="#d97706"/><line x1="50" y1="190" x2="120" y2="68.8" stroke="#0f6e56" stroke-width="2.4"/><path d="M120 68.8 L118.5 79.5 L111.5 75.5 z" fill="#0f6e56"/><polyline points="91.6,166.0 90.7,164.6 89.8,163.2 88.8,161.8 87.8,160.4 86.8,159.1 85.7,157.9 84.5,156.7 83.3,155.5 82.1,154.3 80.9,153.2 79.6,152.2 78.2,151.2 76.8,150.2 75.4,149.3 74.0,148.4" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="50" cy="190" r="3.8" fill="#0f172a"/><text x="37" y="206" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="120" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="37" y="125" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="171.2" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">√3</text><text x="33" y="73.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">√3</text><text x="97" y="147" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">?</text><text x="188" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M182 108 H193 M190 105 L194 108 L190 111" fill="none" stroke="#d97706" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="136" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M130 52 H141 M138 49 L142 52 L138 55" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::
````

- **m7 — `cours.md`, « Vecteur normal »** : la question de l'ancrage (valeur 10) ne reçoit de réponse que dans la légende. Ajouter en étape 1 de l'exemple, et décaler les suivantes : « 1. Sur le tapis, ‖u⃗‖ = √5 et k = 10 : OH = 10/√5 = 2√5. Comme 10 > 0, H est sur [OA) ; toutes les pièces cherchées sont sur la perpendiculaire à (OA) en H. » Dans `resume.md` : « droite de vecteur normal u⃗, à la distance |k|/‖u⃗‖ de O ; ax + by + c = 0 a… ».
- **m8 — `cours.md`, conditions et cas limites manquants** :
  - Projeté, fin de la propriété : « Cas limite : si H = A, alors AB⃗.AC⃗ = 0. »
  - Vecteur normal, propriété : « la droite ax + by + c = 0, avec (a ; b) ≠ (0 ; 0), admet n⃗(a ; b) pour vecteur normal » ; `::: retenir` : « Pour u⃗ ≠ 0⃗, u⃗.OM⃗ = k décrit une droite de vecteur normal u⃗. »
  - Rapport MA/MB, fin de la méthode, après une ligne vide : « Cas limite : pour k = 1, MA = MB donne la médiatrice de [AB]. »
- **m9 — `02-boss.json` Q6** : « m = 2 ou m = −3 » vient de racines lues avec le mauvais signe, pas d'un angle obtus. Étiquette : `math.alg.produit-nul-racine-signe-non-oppose`.

## Revérification

**Verdict : ne part pas encore** (0 BLOCKER, 1 MAJOR, 1 MINOR). Les 16 corrections sont en place et justes. Les deux constats sont des rejeux du cours que le premier passage avait manqués ; pour R1, ma correction m3 avait changé les longueurs sans changer l'angle.

- **Fichiers.** Comparés à la copie contrôlée : identiques, à une étiquette près (ci-dessous). 0 clé fausse parmi les questions réécrites.
- **Défi Q6, option −11 : l'auteur a raison.** AB⃗ = MB⃗ − MA⃗, donc AB² = MA² + MB² − 2MA⃗.MB⃗. L'erreur est un signe faux dans le carré d'une différence : `math.alg.carre-difference-signes` convient, mon étiquette parlait du carré d'une somme. On garde celle de l'auteur.
- **`math.vec.projection-norme-oubliee`** : retirée du registre, plus aucune occurrence dans `content/`. Toutes les étiquettes du chapitre existent au registre ; chaque piège de `coursePitfalls` est exécuté par au moins un distracteur.
- **Gates sur les fichiers en place** : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 1/29, 0 paire proche.
- **Rejeu.** Les 30 questions ont été relues face aux exemples, pièges et `::: verifie`, ajouts compris. Les ajouts n'en révèlent aucune : OH est calculé sans donner l'équation que demande quiz Q5, et l'ensemble vide de l'étape 4 a des coefficients positifs, là où défi Q2 demande toutes les valeurs de k avec une somme négative. Restent R1 et R2.

Les deux corrections ci-dessous ont été appliquées ensemble sur la copie hors dépôt : les mêmes contrôles sont verts, clé la plus longue 0/29, 0 paire proche.

### R1 (MAJOR) — `03-revision.json` Q1 rejoue un piège du cours

Le piège « perdre le signe du cosinus d'un angle obtus » prend le même angle, 2π/3, et écrit « cos Â = −1/2 » : c'est mot pour mot le début de la clé. Même motif que M3. L'erreur reste à repérer, avec un autre angle :

```json
{
  "prompt": "Dans ABC, AB = 5, AC = 2√3 et Â = 5π/6. Une copie écrit : « BC² = 25 + 12 − 2 × 5 × 2√3 × √3/2 = 7 ». Quel jugement est juste ?",
  "options": [
    {
      "id": "a",
      "text": "La copie est juste : BC² = 7",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "b",
      "text": "cos Â vaut −√3/2, donc BC² = 67"
    },
    {
      "id": "c",
      "text": "Le facteur 2 est en trop : BC² = 22",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    },
    {
      "id": "d",
      "text": "Il faut ajouter 15 : BC² = 52",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    }
  ],
  "correctOption": "b",
  "explanation": "cos (5π/6) = −√3/2, donc BC² = 25 + 12 + 30 = 67. La copie a pris le cosinus de π/6. Ajouter 15 corrige le signe mais perd le facteur 2.",
  "difficulty": 2
}
```

### R2 (MINOR) — `01-pratique.json` Q4 rejoue l'étape 2 de « Développer comme en algèbre »

Développer, puis remplacer ‖u⃗‖ et u⃗.v⃗ par leurs valeurs : même démarche, autres nombres. Sens inverse :

```json
{
  "prompt": "On a ‖u⃗‖ = 3 et u⃗.(4v⃗ − 2u⃗) = −10. Que vaut u⃗.v⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "−7"
    },
    {
      "id": "b",
      "text": "−1",
      "misconceptionTag": "math.vec.ps-norme-non-elevee-au-carre"
    },
    {
      "id": "c",
      "text": "2"
    },
    {
      "id": "d",
      "text": "8"
    }
  ],
  "correctOption": "c",
  "explanation": "u⃗.(4v⃗ − 2u⃗) = 4u⃗.v⃗ − 2u⃗² = 4u⃗.v⃗ − 18, car u⃗² = ‖u⃗‖² = 9. Donc 4u⃗.v⃗ = −10 + 18 = 8 et u⃗.v⃗ = 2.",
  "difficulty": 1
}
```

## Clôture

R1 et R2 reprises de la copie corrigée ; fichiers identiques à la copie. Verdict : **peut partir**.
