# Audit — 19-produit-vectoriel-mixte (3ème Sciences techniques, fiche § 2.19)

**Verdict : ne part pas** (0 BLOCKER, 7 MAJOR, 12 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, puis comparées : **0 clé fausse**, aucune double réponse juste. Exemples, pièges et `::: verifie` recalculés (sympy) : aucun résultat numérique faux. Une règle écrite trop largement (M1).

Contrôles sur le chapitre tel quel : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` verts ; clé strictement la plus longue 6/30, la plus courte 5/30, 0 paire proche (l'outil ne voit ni M2, ni M3, ni M4, ni M5).

**Contrôle des corrections.** M1 à M7 et m1 à m12 ont toutes été passées dans les contrôles sur une copie hors dépôt, appliquées **ensemble**, aucune isolément. Copie corrigée : `/tmp/claude-0/s/353442659350/scratchpad/audit-19-produit-vectoriel-mixte/copie/engine/content/math-3eme-sec-techniques/19-produit-vectoriel-mixte/` ; `/tmp/claude-0/s/353442659350/scratchpad/audit-19-produit-vectoriel-mixte/fix.py` y applique tout. Sur cette copie : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier (JSON) verts ; clé la plus longue **3/30** ; clés a 8 · b 8 · c 7 · d 7 ; 0 paire proche. Les questions réécrites ont été recalculées et relues face au cours corrigé et aux autres questions. Aucune étiquette à créer ni à retirer de `misconceptions.json`.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md` (deux `::: retenir`) et `resume.md` : « hauteur = aire / base » écrit sans dire de quelle figure

« Triangle : la moitié. Hauteur : aire divisée par la base. » : juste pour le parallélogramme, faux pour le triangle qu'on vient de nommer (h = 2 × aire / base). Même défaut avec « Tétraèdre : |m|/6. Hauteur : volume divisé par l'aire de la base » (pour le tétraèdre, 3V / aire). Le doute de l'auteur était fondé.

- retenir des aires : « Parallélogramme : la norme. Triangle : la moitié. Hauteur du parallélogramme : son aire divisée par la base. »
- retenir des volumes : « Parallélépipède : |m|. Tétraèdre : |m|/6. Hauteur du parallélépipède : son volume divisé par l'aire de la base. »
- `resume.md`, Aires : « hauteur = aire/base » → « hauteur du parallélogramme = son aire/base ».

Révision Q3 reste juste : son explication parle bien du parallélogramme.

### M2 — `02-boss.json` Q5 : même tâche que 17 boss Q2, données de l'exemple du Bac

Le 17 (figé) demande déjà pour quel paramètre deux droites « point + vecteur » sont sécantes. De plus A(1, 0, 0), u⃗(1, 1, 0), v⃗(0, 1, 1) sont les données de l'exemple « La distance de deux câbles » du chapitre 13 du Bac. Remplacement (côté d'un plan ; garde le piège « point pris pour vecteur ») :

```json
{
  "prompt": "Repère orthonormé direct. P est le plan passant par A(2, 1, 0), de vecteurs directeurs u⃗(1, 0, 1) et v⃗(0, 1, 2). Pour quels réels t le point B(3, 1, t) est-il du même côté de P que O ?",
  "options": [
    {
      "id": "a",
      "text": "t < 1"
    },
    {
      "id": "b",
      "text": "t > 5",
      "misconceptionTag": "math.esp.point-pris-pour-vecteur"
    },
    {
      "id": "c",
      "text": "t < 5",
      "misconceptionTag": "math.esp.point-pris-pour-vecteur"
    },
    {
      "id": "d",
      "text": "t > 1"
    }
  ],
  "correctOption": "d",
  "explanation": "u⃗ ∧ v⃗ = (−1, −2, 1). Avec AO⃗(−2, −1, 0), le produit (u⃗ ∧ v⃗).AO⃗ vaut 2 + 2 = 4, positif. Avec AB⃗(1, 0, t), il vaut t − 1, qui doit être positif aussi : t > 1.",
  "difficulty": 3
}
```

### M3 — `02-boss.json` Q4 : même produit que Q5, même tâche que le Bac

Q4 et Q5 calculent (1, 1, 0) ∧ (0, 1, 1) : l'explication de Q4 donne la moitié de Q5. Et « pour quel réel ces trois vecteurs sont-ils coplanaires ? » est le quiz Q2 du chapitre 12 du Bac. Remplacement, dans le domaine technique (somme de deux moments) :

```json
{
  "prompt": "Repère orthonormé direct. Un levier tourne autour de O. En A, avec OA⃗(2, 1, 0), agit F⃗(0, 0, 3) ; en B, avec OB⃗(−4, −2, 0), agit F′⃗(0, 0, m). Pour quel réel m la somme des deux moments en O est-elle nulle ?",
  "options": [
    {
      "id": "a",
      "text": "m = −3/2"
    },
    {
      "id": "b",
      "text": "m = 6"
    },
    {
      "id": "c",
      "text": "m = 3/2"
    },
    {
      "id": "d",
      "text": "m = 3"
    }
  ],
  "correctOption": "c",
  "explanation": "OA⃗ ∧ F⃗ = (3, −6, 0) et OB⃗ ∧ F′⃗ = (−2m, 4m, 0). La somme (3 − 2m, −6 + 4m, 0) est nulle pour m = 3/2 : deux fois plus loin de O, il faut une force deux fois plus petite.",
  "difficulty": 2
}
```

### M4 — `03-revision.json` Q5 : déjà posée au Bac

« Les M tels que AM⃗ ∧ AB⃗ = 0⃗ forment la droite (AB) » est une affirmation de 13 défi Q1 (Bac). L'option « plan passant par O » cite aussi un point absent de l'énoncé, et la clé est la plus longue. Remplacement (fiche, ex. 15) :

```json
{
  "prompt": "A, B, C et D ne sont pas coplanaires. Quel est l'ensemble des points M tels que (AB⃗ ∧ AC⃗).AM⃗ = (AB⃗ ∧ AC⃗).AD⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "Le plan (ABC)"
    },
    {
      "id": "b",
      "text": "Le point D, et aucun autre point"
    },
    {
      "id": "c",
      "text": "Le plan parallèle à (ABC) passant par D"
    },
    {
      "id": "d",
      "text": "La droite perpendiculaire à (ABC) passant par D"
    }
  ],
  "correctOption": "c",
  "explanation": "L'égalité s'écrit (AB⃗ ∧ AC⃗).(AM⃗ − AD⃗) = 0, soit (AB⃗ ∧ AC⃗).DM⃗ = 0. C'est le plan passant par D de vecteurs directeurs AB⃗ et AC⃗, parallèle à (ABC).",
  "difficulty": 2
}
```

### M5 — `04-defi.json` Q6 : même tâche que 18 révision Q5 (symétrique d'un point par rapport à un plan)

Tranché : oui, c'est la même tâche. Seule l'équation du plan reste à trouver en plus ; la fin (normale, projeté, symétrique) est identique et relève du chapitre 18. Le 18 garde la sienne. Remplacement, qui enchaîne coordonnées, aire et minimum d'un trinôme (chapitre 05) :

```json
{
  "prompt": "Repère orthonormé direct : A(3, 0, 0), B(4, 2, 2) et M(0, t, 4), où t est un réel. Quelle est la plus petite aire possible du triangle ABM ?",
  "options": [
    {
      "id": "a",
      "text": "3√5"
    },
    {
      "id": "b",
      "text": "6√5",
      "misconceptionTag": "math.mes.aire-triangle-sans-moitie"
    },
    {
      "id": "c",
      "text": "5√2"
    },
    {
      "id": "d",
      "text": "5"
    }
  ],
  "correctOption": "a",
  "explanation": "AB⃗(1, 2, 2) et AM⃗(−3, t, 4) donnent AB⃗ ∧ AM⃗ = (8 − 2t, −10, t + 6). Le carré de la norme vaut 5t² − 20t + 200 = 5(t − 2)² + 180 : son minimum, 180, est atteint pour t = 2. L'aire vaut alors √180/2 = 3√5.",
  "difficulty": 3
}
```

L'option 5 vient d'une norme minimale prise égale à 10 (les deux autres coordonnées annulées ensemble) ; 5√2 est l'aire pour t = 0.

### M6 — repère orthonormé direct non dit là où le signe en dépend

- `03-revision.json` Q2 : sans base directe, u⃗ ∧ v⃗ peut valoir (−5, 1, 3) et la clé change. Énoncé : « Pour u⃗(2, 1, 3) et v⃗(1, −1, 2), dans une base orthonormée directe, une copie donne u⃗ ∧ v⃗ = (5, 1, −3). Quelle coordonnée est fausse ? »
- `cours.md` : le foret, « Deux rails parallèles », « Le plan du laser », l'exemple du produit mixte, « Deux câbles » et cinq `::: verifie` donnent des coordonnées sans repère. Ajouter une fois, après la propriété des coordonnées (avant `::: methode`) :

> Dans toute la suite du chapitre, les coordonnées sont données dans un repère orthonormé **direct** (O, i⃗, j⃗, k⃗) : dans un repère orthonormé indirect, ces trois formules donneraient l'opposé de u⃗ ∧ v⃗.

Partout ailleurs, soit la mention y est, soit le résultat n'en dépend pas.

### M7 — `quiz.json` Q5 : rejoue le piège du produit mixte, et ce piège n'est exécuté nulle part

Le cours écrit déjà que u⃗, v⃗ et u⃗ + v⃗ sont coplanaires ; la question reprend l'idée avec 3u⃗ − 2v⃗. Ses deux étiquettes ne décrivent pas l'erreur (croire ∧ commutatif donnerait un carré de norme, pas 0). Et le piège « m = 0 donc deux vecteurs colinéaires » n'a aucun distracteur dans le chapitre. Remplacement :

```json
{
  "prompt": "u⃗ et v⃗ ne sont pas colinéaires et (u⃗ ∧ v⃗).w⃗ = 0. Que peut-on affirmer dans tous les cas ?",
  "options": [
    {
      "id": "a",
      "text": "w⃗ s'écrit αu⃗ + βv⃗, avec α et β réels"
    },
    {
      "id": "b",
      "text": "w⃗ est colinéaire à u⃗ ou colinéaire à v⃗",
      "misconceptionTag": "math.vec.coplanaires-exige-deux-colineaires"
    },
    {
      "id": "c",
      "text": "w⃗ est orthogonal à u⃗ et orthogonal à v⃗",
      "misconceptionTag": "math.vec.vectoriel-nul-orthogonalite-confondue"
    },
    {
      "id": "d",
      "text": "w⃗ est forcément le vecteur nul 0⃗"
    }
  ],
  "correctOption": "a",
  "explanation": "Le produit mixte est nul : les trois vecteurs sont coplanaires. Comme u⃗ et v⃗ ne sont pas colinéaires, w⃗ est une combinaison linéaire des deux. Par exemple 3u⃗ − 2v⃗ convient, sans être nul ni colinéaire à u⃗ ou à v⃗.",
  "difficulty": 1
}
```

Dans `chapter.json`, `coursePitfalls` : remplacer `math.vec.determinant-nul-mal-interprete` par `math.vec.coplanaires-exige-deux-colineaires` (étiquette existante, qui dit exactement ce piège).

## MINOR

### m1 — `quiz.json` Q1 : l'option (j⃗, i⃗, k⃗) est dite indirecte mot pour mot dans le piège du cours ; clé la plus longue

```json
{
  "prompt": "La base (i⃗, j⃗, k⃗) est directe. Laquelle de ces bases est directe elle aussi ?",
  "options": [
    {
      "id": "a",
      "text": "(−i⃗, −j⃗, −k⃗)",
      "misconceptionTag": "math.vec.orientation-base-mal-jugee"
    },
    {
      "id": "b",
      "text": "(j⃗, −i⃗, −k⃗)",
      "misconceptionTag": "math.vec.orientation-base-mal-jugee"
    },
    {
      "id": "c",
      "text": "(−i⃗, −j⃗, k⃗)"
    },
    {
      "id": "d",
      "text": "(k⃗, j⃗, i⃗)",
      "misconceptionTag": "math.vec.orientation-base-mal-jugee"
    }
  ],
  "correctOption": "c",
  "explanation": "On compte les renversements depuis (i⃗, j⃗, k⃗). Pour (−i⃗, −j⃗, k⃗), deux signes changés : l'orientation est conservée. Les autres bases en comptent un ou trois, un nombre impair : elles sont indirectes.",
  "difficulty": 1
}
```

### m2 — `01-pratique.json` Q3 : OA = 0,25 m est la donnée de l'exemple « Le moment sur la clé »

```json
{
  "prompt": "Sur une clé, OA = 0,3 m et la force, qui fait un angle de π/6 avec OA⃗, doit donner un moment de norme 18 N·m. Quelle est sa valeur F ?",
  "options": [
    {
      "id": "a",
      "text": "120 N"
    },
    {
      "id": "b",
      "text": "60 N",
      "misconceptionTag": "math.vec.vectoriel-sinus-oublie"
    },
    {
      "id": "c",
      "text": "40√3 N",
      "misconceptionTag": "math.vec.vectoriel-sinus-cosinus-confondus"
    },
    {
      "id": "d",
      "text": "36 N"
    }
  ],
  "correctOption": "a",
  "explanation": "‖OA⃗ ∧ F⃗‖ = OA × F × sin(π/6) donne 18 = 0,3 × F × 0,5, donc F = 120 N.",
  "difficulty": 1
}
```

### m3 — `01-pratique.json` Q5 : la clé (u⃗ ∧ v⃗).w⃗ est recopiée de la définition du cours

```json
{
  "prompt": "u⃗, v⃗ et w⃗ sont trois vecteurs quelconques. Laquelle de ces écritures désigne un réel ?",
  "options": [
    {
      "id": "a",
      "text": "(u⃗ ∧ v⃗) ∧ (v⃗ ∧ w⃗)",
      "misconceptionTag": "math.vec.produit-mixte-reel-ou-vecteur-confondus"
    },
    {
      "id": "b",
      "text": "(u⃗ ∧ v⃗).(v⃗ ∧ w⃗)"
    },
    {
      "id": "c",
      "text": "(u⃗.v⃗) w⃗",
      "misconceptionTag": "math.vec.produit-mixte-reel-ou-vecteur-confondus"
    },
    {
      "id": "d",
      "text": "u⃗ ∧ (v⃗ ∧ w⃗)",
      "misconceptionTag": "math.vec.produit-mixte-reel-ou-vecteur-confondus"
    }
  ],
  "correctOption": "b",
  "explanation": "Un produit vectoriel est un vecteur. Le produit scalaire des deux vecteurs u⃗ ∧ v⃗ et v⃗ ∧ w⃗ est donc un réel.",
  "difficulty": 1
}
```

### m4 — `01-pratique.json` Q4 : clé la plus longue
Option a : « M et M′ sont tous les deux du même côté de P ».

### m5 — étiquettes qui ne disent pas l'erreur exécutée
- quiz Q6, option c (−15 ou 15) : V = |m|/3 oublie la moitié de l'aire du triangle, pas le tiers → `math.mes.aire-triangle-sans-moitie`.
- défi Q1, option b (h = 3) : annuler le produit mixte n'est pas mal l'interpréter → retirer l'étiquette.
- défi Q3, option d (√41) : c'est Pythagore appliqué à tort ; « cosinus oublié » donnerait 41 − 40 = 1 → retirer.
- défi Q4, option b (0) : la commutativité ne donne pas 0 → retirer.

### m6 — `04-defi.json` Q1 : « la distance entre D et D′ » n'est pas définie au cours pour des droites non coplanaires
Énoncé : « Repère orthonormé direct : D passe par A(1, 0, 2), dirigée par u⃗(1, 1, 0) ; D′ passe par B(3, 1, h), dirigée par v⃗(1, −1, 2). Pour quels réels h leur perpendiculaire commune (HH′) donne-t-elle HH′ = √3 ? »

### m7 — `cours.md`, « Calculer avec ∧ » : w⃗ y est u⃗ ∧ v⃗, puis un troisième vecteur dans la propriété
Troisième ligne, avec l'écriture du manuel : « u⃗ ∧ (v₁⃗ + v₂⃗) = u⃗ ∧ v₁⃗ + u⃗ ∧ v₂⃗ ; (u₁⃗ + u₂⃗) ∧ v⃗ = u₁⃗ ∧ v⃗ + u₂⃗ ∧ v⃗. »

### m8 — `cours.md`, « Plan et côté d'un plan » : P est un plan, puis un point dans le `::: verifie`
« E(0, 1, 0), F(1, 1, 2), G(2, 0, 0). Équation du plan (EFG). » ; réponse : « EF⃗(1, 0, 2), EG⃗(2, −1, 0), EF⃗ ∧ EG⃗(2, 4, −1). » (la suite ne change pas).

### m9 — figure manquante : « Plan et côté d'un plan »
C'est la seule des quatre notions sans figure où elle est utile (le manuel en a une, activité 10). À placer après la propriété, calculée par `fix.py`, sans U+20D7 dans un `<text>` :

```
::: figure AN⃗ = u⃗ ∧ v⃗ et H est le projeté de M sur (AN) : ici H est du côté de N, donc (u⃗ ∧ v⃗).AM⃗ = AN × AH est positif
<svg viewBox="0 0 340 190"><title>Plan P passant par A, dirigé par u et v ; N est au-dessus de P avec AN égal à u vectoriel v, et M se projette en H sur la droite (AN), du côté de N</title><path d="M108.8 97.4 L9.8 173.9 L226.8 173.9 L325.8 97.4 Z" fill="#0f6e56" fill-opacity="0.12" stroke="#64748b" stroke-width="1.3"/><line x1="125" y1="128" x2="89.5" y2="155.4" stroke="#0f6e56" stroke-width="2.4"/><path d="M83.2 160.3 L89.2 150.0 L94.7 157.1 z" fill="#0f6e56"/><line x1="125" y1="128" x2="185.2" y2="128.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M193.2 128 L182.2 132.5 L182.2 123.5 z" fill="#0f6e56"/><line x1="125" y1="128" x2="125.0" y2="31.0" stroke="#b45309" stroke-width="2.4"/><path d="M125 23.0 L129.5 34.0 L120.5 34.0 z" fill="#b45309"/><line x1="125" y1="62.0" x2="251.6" y2="55.2" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="125" y1="128" x2="251.6" y2="55.2" stroke="#0f172a" stroke-width="1.6"/><line x1="125" y1="72.2" x2="136.3" y2="71.6" stroke="#0f172a" stroke-width="1.2"/><line x1="136.3" y1="71.6" x2="136.3" y2="61.4" stroke="#0f172a" stroke-width="1.2"/><circle cx="125" cy="128" r="3.2" fill="#0f172a"/><circle cx="251.6" cy="55.2" r="3.2" fill="#0f172a"/><circle cx="125" cy="62.0" r="3.2" fill="#0f172a"/><circle cx="125" cy="23.0" r="3.2" fill="#b45309"/><text x="113" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="112" y="29.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="112" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="264.6" y="60.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="69.2" y="164.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M63.2 150.3 H74.2 M71.2 147.3 L75.2 150.3 L71.2 153.3" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="206.2" y="134" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M200.2 120 H211.2 M208.2 117 L212.2 120 L208.2 123" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="214.8" y="166.9" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::
```

### m10 — figure du parallélépipède : la lettre « h » recouvre l'arête [CG]
Remplacer `<text x="127.2" y="117.8"` par `<text x="128" y="72"`.

### m11 — figure des deux repères : rien ne dit que i⃗ vient vers le lecteur, ce dont dépend l'orientation
Légende : « À gauche un repère direct ; à droite un repère indirect, où j⃗ est passé de l'autre côté ; i⃗ vient vers toi ».

### m12 — `resume.md` et deux ancrages repris du Bac
- `resume.md`, Plan : « M est dans le plan passant par A si et seulement si (u⃗ ∧ v⃗).AM⃗ = 0 ».
- Le « panneau triangulaire » et les « deux câbles » sont aussi les ancrages du chapitre 13 du Bac (autres données). « Une plaque triangulaire ABC doit être découpée », exemples « La plaque » et « Deux tiges ».

## Points demandés

- **Signes et orientation** : tous justes. Mention du repère : M6.
- **Aires, volumes, valeur absolue** : justes partout ; seule la règle de hauteur est trop large (M1).
- **Clé la plus longue** : 6/30 → 3/30 (pratique Q2, révision Q1, défi Q2 : un signe « − » de plus, sans correction utile).
- **Bornes** : la distance point-droite n'est énoncée nulle part comme formule ; elle n'apparaît que par la hauteur (révision Q3). « Deux rails parallèles » et la perpendiculaire commune sont traitées en exemple, sans formule dans une propriété. Admis. `resume.md` écrit le quotient de la perpendiculaire commune : à la limite de « en exercice », gardé.
- **9 étiquettes neuves** : libellés justes, toutes employées, aucune en double. Poses à corriger : m5 et M7. Après correction, toutes restent employées.
- **Rejeu** : quiz Q1 (m1), quiz Q5 (M7), pratique Q3 et Q5 (m2, m3). Révision Q3 applique la règle de la hauteur sans coordonnées : gardée. Quiz Q2 part du même cube que deux exemples mais demande une somme : gardée.
- **Figures** : les 4 rendues dans Chromium ; droites, angles droits et traits cachés exacts, aucun U+20D7 dans un `<text>`. Défauts : m10, m11 ; manque : m9.
- **Doublons 16, 17, 18** : M2 (17), M5 (18) ; rien avec le 16.
- **Doublons Bac** : questions, quiz et missions d'examen des chapitres 12 et 13 lus (24 missions, toutes au 13) ; dans les autres chapitres, recherche du signe ∧ et du produit mixte, sans résultat. Cours du 13 lu jusqu'à la sphère, qui est hors programme ici ; cours du 12 non relu. Doublons : M2, M3, M4. Gardés : défi Q1 / 13 défi Q4 (là-bas la distance, ici le paramètre) ; boss Q3 et quiz Q6 / 13 boss Q5. **2ème Sciences de l'informatique** : aucun produit vectoriel.

## Revérification

**Verdict : ne part pas en l'état** (0 BLOCKER, 2 MAJOR, 2 MINOR) ; **peut partir dès que R1 à R4 sont posées.** Numéros ci-dessous : ceux des fichiers en place, après le tri.

Comparaison avec la copie corrigée du premier passage : cours (figures comprises), résumé et `chapter.json` identiques ; les 30 questions sont celles de la copie, seul l'ordre change dans le quiz et la révision. M1 à M7 et m1 à m12 sont donc toutes en place. **M1** contrôlé dans les deux `::: retenir` et dans le résumé : « du parallélogramme » et « du parallélépipède » sont écrits ; la hauteur de la perpendiculaire commune est bien celle d'un parallélépipède. Contrôles verts sur les fichiers en place.

Mon premier passage avait lui-même laissé ou créé des rejeux : R1 vient de ma question, R2 et R3 étaient jugés recevables à tort.

### R1 — MAJOR — `quiz.json` Q2 : rejoue le piège du produit mixte

Constat de l'auteur confirmé. Sa proposition est juste (produits mixtes 0, −10, 75), mais elle refait le `::: verifie` « coplanaires ? » avec d'autres nombres, et sa quatrième option n'est pas un vecteur. Autre remplacement : un paramètre annule le produit de deux façons, et la réponse « t = 2 seulement » exécute exactement le piège.

```json
{
  "prompt": "Base orthonormée directe : u⃗(1, 2, 1), v⃗(t, 4, 2) et w⃗(3, t, 2), où t est un réel. Pour quels réels t ces trois vecteurs sont-ils coplanaires ?",
  "options": [
    {
      "id": "a",
      "text": "t = 2 ou t = 4"
    },
    {
      "id": "b",
      "text": "t = 2 seulement",
      "misconceptionTag": "math.vec.coplanaires-exige-deux-colineaires"
    },
    {
      "id": "c",
      "text": "t = −4 ou t = 2",
      "misconceptionTag": "math.vec.vectoriel-deuxieme-coordonnee-signe"
    },
    {
      "id": "d",
      "text": "t = 4 seulement"
    }
  ],
  "correctOption": "a",
  "explanation": "u⃗ ∧ v⃗ = (0, t − 2, 4 − 2t), donc (u⃗ ∧ v⃗).w⃗ = t(t − 2) + 2(4 − 2t) = (t − 2)(t − 4), nul pour t = 2 ou t = 4. Pour t = 2, u⃗ et v⃗ sont colinéaires ; pour t = 4, aucun couple ne l'est, et les trois vecteurs sont pourtant coplanaires.",
  "difficulty": 2
}
```

### R2 — MAJOR — `03-revision.json` Q1 : rejoue le piège « deuxième coordonnée »

Proposition de l'auteur retenue, avec deux retouches : la clé reste en b (positions équilibrées), et l'option « L'abscisse et l'ordonnée » porte l'étiquette du piège (l'élève qui inverse la deuxième coordonnée croit l'ordonnée fausse aussi).

```json
{
  "prompt": "Pour u⃗(2, 1, 3) et v⃗(1, −1, 2), dans une base orthonormée directe, une copie donne u⃗ ∧ v⃗ = (−1, −1, −3). Qu'est-ce qui est faux ?",
  "options": [
    {
      "id": "a",
      "text": "L'ordonnée seulement"
    },
    {
      "id": "b",
      "text": "L'abscisse seulement"
    },
    {
      "id": "c",
      "text": "La cote seulement"
    },
    {
      "id": "d",
      "text": "L'abscisse et l'ordonnée",
      "misconceptionTag": "math.vec.vectoriel-deuxieme-coordonnee-signe"
    }
  ],
  "correctOption": "b",
  "explanation": "L'abscisse vaut 1 × 2 − 3 × (−1) = 5 : la copie a perdu un signe. L'ordonnée 3 × 1 − 2 × 2 = −1 et la cote 2 × (−1) − 1 × 1 = −3 sont justes.",
  "difficulty": 1
}
```

### R3 — MINOR — `03-revision.json` Q3 : refait la dernière étape de « Deux rails parallèles » (aire divisée par la base)

Il faut maintenant choisir la bonne base :

```json
{
  "prompt": "Dans le triangle ABC, AB = 6, AC = 10 et ‖AB⃗ ∧ AC⃗‖ = 30. Quelle est la distance de B à la droite (AC) ?",
  "options": [
    {
      "id": "a",
      "text": "3"
    },
    {
      "id": "b",
      "text": "6",
      "misconceptionTag": "math.mes.aire-triangle-sans-moitie"
    },
    {
      "id": "c",
      "text": "5",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "d",
      "text": "30",
      "misconceptionTag": "math.vec.distance-droite-sans-diviser-par-la-norme"
    }
  ],
  "correctOption": "a",
  "explanation": "30 est l'aire du parallélogramme construit sur AB⃗ et AC⃗. On cherche la hauteur issue de B : la base est AC = 10, et la hauteur vaut 30/10 = 3. Diviser par AB = 6 donnerait la distance de C à (AB).",
  "difficulty": 2
}
```

### R4 — MINOR — `04-defi.json` Q3 : trois des quatre options (√61, √21, √41) sont celles de 18 boss Q3, version figée

La tâche diffère (ici l'aire donne l'angle) ; seules les données changent :

```json
{
  "prompt": "Dans le triangle ABC, AB = 3, AC = 8, l'aire vaut 6√3 et l'angle en A est obtus. Que vaut BC ?",
  "options": [
    {
      "id": "a",
      "text": "√97"
    },
    {
      "id": "b",
      "text": "7",
      "misconceptionTag": "math.vec.ps-signe-oublie"
    },
    {
      "id": "c",
      "text": "√85",
      "misconceptionTag": "math.alg.double-produit-sans-facteur-2"
    },
    {
      "id": "d",
      "text": "√73"
    }
  ],
  "correctOption": "a",
  "explanation": "6√3 = (1/2) × 3 × 8 × sin Â donne sin Â = √3/2, donc Â = 2π/3. Alors BC² = 9 + 64 − 2 × 3 × 8 × (−1/2) = 97.",
  "difficulty": 3
}
```

### Points tranchés

- **Défi Q6 / 18 défi Q4** : gardée. Même idée de minimum, mais une aire par produit vectoriel d'un côté, une somme de carrés de distances de l'autre.
- **Pratique Q3** : gardée. Sens inverse de l'exemple du moment, autres données, inconnue différente.
- **Rejeu** : les 30 questions relues une par une face aux exemples, pièges, cas limites et `::: verifie` du cours. Après R1 à R3, aucune n'en rejoue un. Quiz Q6, boss Q3, révision Q4 et défi Q1 partent du résultat pour trouver la donnée ; quiz Q1 et Q3 demandent un choix ou une somme que le cours ne fait pas.
- **Chapitre 18, version actuelle** : boss Q3 → R4 ; révision Q3 (point d'une droite) sans rapport avec le 19. Aucun autre doublon.

**Contrôle des corrections.** R1 à R4 ont été appliquées ensemble sur une copie hors dépôt refaite à partir des fichiers en place, tris compris : `/tmp/claude-0/s/353442659350/scratchpad/audit-19-produit-vectoriel-mixte/copie/engine/content/math-3eme-sec-techniques/19-produit-vectoriel-mixte/` (script `/tmp/claude-0/s/353442659350/scratchpad/audit-19-produit-vectoriel-mixte/fix2.py`). `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier verts ; clé la plus longue 3/30, la plus courte 5/30 ; clés a 8 · b 8 · c 7 · d 7 ; 0 paire proche. Clés et distracteurs étiquetés recalculés ; les huit pièges de `coursePitfalls` ont chacun au moins un distracteur. Les quatre questions ont été relues face au cours et aux 26 autres. Seuls `quiz.json`, `03-revision.json` et `04-defi.json` changent.

## Clôture

R1 à R4 reprises de la copie corrigée, calculs refaits à part ; fichiers identiques à la copie. Verdict : **peut partir**.
