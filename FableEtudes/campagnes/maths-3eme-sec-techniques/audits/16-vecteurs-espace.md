# Audit — 16-vecteurs-espace (3ème Sciences techniques, fiche § 2.16)

**Verdict : ne part pas** (0 BLOCKER, 10 MAJOR, 11 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues d'après un extrait sans clés, puis contrôlées avec sympy : **0 clé fausse**, aucune double réponse juste. Une explication est mal raisonnée (m1). Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 13 figures (6 au cours, 7 dans les questions) rendues dans Chromium, regardées, et refaites en coordonnées : tous les points sont à leur place ; une figure donne la réponse (M9), une a deux traits cachés dessinés pleins (m3).

Gates sur le chapitre tel quel : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 1/30 ; clés a 8 · b 7 · c 9 · d 6 ; 0 paire proche, 0 candidat gabarit.

**Contrôle des corrections.** Toutes les corrections ci-dessous (M1 à M10, m1 à m10 ; m11 n'en demande pas) ont été passées dans les contrôles sur une copie hors dépôt, `/tmp/claude-0/s/353442659350/scratchpad/audit-16-vecteurs-espace/copie/`, appliquées **ensemble**, aucune isolément. Sur cette copie : `content:check`, `content:qa:strict` (0 signalement), `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 1/30, clés a 8 · b 7 · c 9 · d 6, 0 paire proche. Les réponses et les distracteurs des 6 questions neuves ont été recalculés avec sympy, les figures modifiées rendues et regardées. Chaque question neuve a été relue face aux exemples, pièges, cas limites et `::: verifie` du cours **corrigé**. `fix.py`, dans le dossier parent, applique le tout à la copie ; les fichiers corrigés y sont donc aussi à copier directement (`copie/engine/content/math-3eme-sec-techniques/16-vecteurs-espace/`).

## Points demandés

- **Sarrus et interprétation** : la formule à primes, le schéma et ses six diagonales sont justes ; D = 0 ⇔ coplanaires, D ≠ 0 ⇔ base, sans propriété générale du déterminant. La notation « det(…) » n'est pas celle du manuel : m2.
- **Colinéarité analytique** : trois déterminants partout ; l'écriture en quotients porte bien la condition a′, b′, c′ non nuls.
- **Changement de repère** : sens et origine justes dans la méthode, l'exemple et pratique Q6. Le piège du cours (anciennes coordonnées prises pour coefficients) n'était exécuté par aucun distracteur : M6.
- **SVG** : aucun U+20D7 dans un `<text>` (contrôle par script).
- **Les 14 étiquettes neuves, option par option** : neuf sont toujours bien employées (`coplanaires-exige-deux-colineaires`, `base-colinearite-deux-a-deux-suffit`, `colinearite-un-seul-determinant`, `repere-origine-oubliee`, `centre-gravite-tetraedre-coefficient`, `determinant-nul-mal-interprete`, `rapport-recopie-sans-calcul`, `coplanarite-jugee-sur-l-ecriture`, `plan-de-coordonnees-confondu`). `produit-reel-signe-ignore` est juste dans les questions gardées. Quatre sont parfois mal posées : `rapport-segment-mal-pris`, `sarrus-signes-confondus`, `changement-base-sens-inverse`, `coordonnees-lues-dans-un-autre-repere` (m4). Le libellé de `sarrus-signes-confondus` est à préciser (m5). Les libellés EN et AR sont plus courts que les FR, mais justes.
- **Rejeu du cours** : M2, M3, M4, M5, M6, M8.
- **Notion testée sans exemple** : centre de gravité d'un tétraèdre (révision Q6, défi Q4) : m6. À l'inverse, le centre de gravité d'un triangle avait un `::: verifie` mais aucune question : M7 le teste.
- **Bornes** : ni norme, ni orthogonalité, ni équation de droite ou de plan.
- **Bac techniques, chapitres 12 et 13, missions d'examen comprises** : M1. Le reste est du parallèle léger (m11).
- **2ème** : m7 ; m11 pour défi Q1. **3ème, chapitres 1 à 15, 17 et 18** : pas de doublon.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md` : deux ancrages reprennent les données du cours de Bac

`math-bac-techniques/12-droites-plans-espace/cours.md` ouvre sur une plaque fixée en A(1, 0, 2), B(3, 1, 1), C(0, 2, 3), D(2, 3, 4) : ici, un panneau fixé en A(1, 0, 2), B(3, 1, 2), C(0, 3, 3), D(6, −1, 1), avec la même question. Son exemple de colinéarité (2, −4, 6) et (−1, 2, −3), et son quiz Q1 (1, −2, 3) et (−2, 4, −6), sont proportionnels à (3, −6, 9) et (−2, 4, −6).

**Section « Condition analytique de colinéarité »** — remplacer l'ancrage, l'exemple et le piège (la propriété ne change pas) :

````markdown
Deux barres d'une charpente ont pour directions u⃗(4, 6, −2) et v⃗(−6, −9, 3).
Comment savoir, par le calcul, si elles sont parallèles ?

::: propriete
Dans une base, u⃗(a, b, c) et v⃗(a′, b′, c′) sont colinéaires si et seulement si les **trois** déterminants extraits sont nuls :
ab′ − a′b = 0, ac′ − a′c = 0, bc′ − b′c = 0.
Si a′, b′, c′ sont tous non nuls, cela revient à a/a′ = b/b′ = c/c′.
:::

::: exemple Les deux barres

1. 4 × (−9) − (−6) × 6 = −36 + 36 = 0 : premier déterminant (abscisse, ordonnée).
2. 4 × 3 − (−6) × (−2) = 12 − 12 = 0 : deuxième (abscisse, cote).
3. 6 × 3 − (−9) × (−2) = 18 − 18 = 0 : troisième (ordonnée, cote).
4. Les trois sont nuls : u⃗ et v⃗ sont colinéaires, ici u⃗ = −(2/3)v⃗.

:::

::: piege
**Erreur : conclure dès qu'un seul déterminant est nul.** Avec u⃗(4, 6, −2) et w⃗(−6, −9, 5) : 4 × (−9) − (−6) × 6 = 0, mais 4 × 5 − (−6) × (−2) = 8. Ils ne sont pas colinéaires.
:::
````

**Section « Déterminant d'ordre 3 »** — ancrage : « Un panneau solaire est fixé en A(0, 1, 3), B(1, 3, 2), C(3, 1, 4) et D(−1, 5, 0). » Exemple :

````markdown
::: exemple Les quatre fixations

1. AB⃗(1, 2, −1), AC⃗(3, 0, 1), AD⃗(−1, 4, −3) : coplanarité des points = coplanarité de ces vecteurs.
2. Signe + : 1×0×(−3) + 2×1×(−1) + (−1)×3×4 = −14.
3. Signe − : (−1)×0×(−1) + 4×1×1 + (−3)×3×2 = −14.
4. D = −14 − (−14) = 0 : les quatre points sont coplanaires.

:::
````

### M2 — `quiz.json` Q1 : rejoue le piège ABDC, et deux options sont équivalentes

La question est la définition et le piège du cours, lettres changées. « EFGH est un parallélogramme » et « [EG] et [FH] ont même milieu » disent la même chose : les deux tombent ensemble. Remplacer :

```json
{
  "prompt": "A, B et C ne sont pas alignés et D est le point tel que AD⃗ = AB⃗ + AC⃗. Laquelle de ces égalités est vraie ?",
  "options": [
    {
      "id": "a",
      "text": "BC⃗ = AD⃗",
      "misconceptionTag": "math.vec.parallelogramme-sommets-mal-ordonnes"
    },
    {
      "id": "b",
      "text": "CD⃗ = BA⃗",
      "misconceptionTag": "math.vec.chasles-sens-inverse"
    },
    {
      "id": "c",
      "text": "BD⃗ = AC⃗"
    },
    {
      "id": "d",
      "text": "BD⃗ = DC⃗",
      "misconceptionTag": "math.vec.milieu-sans-moitie"
    }
  ],
  "correctOption": "c",
  "explanation": "BD⃗ = BA⃗ + AD⃗ = BA⃗ + AB⃗ + AC⃗ = AC⃗. De même CD⃗ = AB⃗, et non BA⃗. Les segments [AD] et [BC] ne sont que les diagonales du parallélogramme obtenu.",
  "difficulty": 1
}
```

### M3 — `quiz.json` Q6 : même méthode que le `::: verifie` « trois points », même format que révision Q3

Remplacer par le parallélisme de deux droites, énoncé au cours et jamais testé en coordonnées :

```json
{
  "prompt": "A(2, 0, 1), B(5, −1, 3) et C(0, 4, −2). Pour lequel de ces points D la droite (CD) est-elle parallèle à (AB) ?",
  "options": [
    {
      "id": "a",
      "text": "D(−6, 6, −6)"
    },
    {
      "id": "b",
      "text": "D(−6, 2, −4)",
      "misconceptionTag": "math.vec.chasles-relais-incomplet"
    },
    {
      "id": "c",
      "text": "D(3, 3, 1)",
      "misconceptionTag": "math.vec.colinearite-un-seul-determinant"
    },
    {
      "id": "d",
      "text": "D(3, −5, 4)",
      "misconceptionTag": "math.vec.coordonnees-vecteur-somme-au-lieu-de-difference"
    }
  ],
  "correctOption": "a",
  "explanation": "AB⃗(3, −1, 2). Avec D(−6, 6, −6), CD⃗ = (−6, 2, −4) = −2AB⃗. Le triplet (−6, 2, −4) est −2AB⃗, sans repartir de C. Pour (3, 3, 1), CD⃗ = (3, −1, 3) : la cote ne suit pas.",
  "difficulty": 2
}
```

### M4 — `01-pratique.json` Q3 : 3u⃗ − 2v⃗ rejoue l'étape 3 de l'exemple des capteurs (2u⃗ − v⃗)

```json
{
  "prompt": "Dans une base, u⃗(1, −2, 0) et v⃗(2, 1, −3). Quel vecteur w⃗ vérifie 2w⃗ + u⃗ = v⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "w⃗(1/2, 3/2, −3/2)"
    },
    {
      "id": "b",
      "text": "w⃗(0, 5/2, −3/2)",
      "misconceptionTag": "math.alg.distribution-partielle"
    },
    {
      "id": "c",
      "text": "w⃗(3/2, −1/2, −3/2)",
      "misconceptionTag": "math.alg.transposition-sans-changer-signe"
    },
    {
      "id": "d",
      "text": "w⃗(−1/2, −3/2, 3/2)"
    }
  ],
  "correctOption": "a",
  "explanation": "2w⃗ = v⃗ − u⃗ = (2 − 1, 1 + 2, −3 − 0) = (1, 3, −3), puis on multiplie les trois coordonnées par 1/2. En faisant passer u⃗ sans changer son signe, on trouverait (3/2, −1/2, −3/2).",
  "difficulty": 1
}
```

### M5 — `01-pratique.json` Q4 : la réponse « y = 0 » est une phrase du cours, mot pour mot

```json
{
  "prompt": "A(4, −3, 5) dans le repère (O, i⃗, j⃗, k⃗). Le point A′ est dans le plan (O, i⃗, k⃗) et AA′⃗ est colinéaire à j⃗. Quelles sont les coordonnées de A′ ?",
  "options": [
    {
      "id": "a",
      "text": "(4, −3, 0)",
      "misconceptionTag": "math.vec.plan-de-coordonnees-confondu"
    },
    {
      "id": "b",
      "text": "(0, −3, 5)",
      "misconceptionTag": "math.vec.plan-de-coordonnees-confondu"
    },
    {
      "id": "c",
      "text": "(4, 0, 5)"
    },
    {
      "id": "d",
      "text": "(0, −3, 0)",
      "misconceptionTag": "math.vec.plan-de-coordonnees-confondu"
    }
  ],
  "correctOption": "c",
  "explanation": "AA′⃗ colinéaire à j⃗ : l'abscisse 4 et la cote 5 ne changent pas. A′ est dans le plan (O, i⃗, k⃗), donc son ordonnée est nulle : A′(4, 0, 5). Annuler la cote placerait A′ dans le plan (O, i⃗, j⃗).",
  "difficulty": 1
}
```

### M6 — `03-revision.json` Q4 : BK⃗ dans la base du parallélépipède rejoue BD′⃗ (exemple, étape 3)

Le créneau sert au changement de base oblique, dont le piège n'était exécuté nulle part :

```json
{
  "prompt": "e₁⃗(1, 2, 0), e₂⃗(0, 1, 3) et e₃⃗(−1, 0, 1) forment une base. Quel système donne les coordonnées (X, Y, Z) de M(5, 4, −1) dans le repère (A, e₁⃗, e₂⃗, e₃⃗), avec A(2, 0, 1) ?",
  "options": [
    {
      "id": "a",
      "text": "X − Z = 5 ; 2X + Y = 4 ; 3Y + Z = −1",
      "misconceptionTag": "math.vec.repere-origine-oubliee"
    },
    {
      "id": "b",
      "text": "X = 3 + 2 ; Y = 6 + 4 ; Z = 12 − 2",
      "misconceptionTag": "math.vec.changement-base-sens-inverse"
    },
    {
      "id": "c",
      "text": "X + 2Y = 3 ; Y + 3Z = 4 ; Z − X = −2"
    },
    {
      "id": "d",
      "text": "X − Z = 3 ; 2X + Y = 4 ; 3Y + Z = −2"
    }
  ],
  "correctOption": "d",
  "explanation": "AM⃗(3, 4, −2) = Xe₁⃗ + Ye₂⃗ + Ze₃⃗. On lit les abscisses, les ordonnées puis les cotes : X − Z = 3, 2X + Y = 4, 3Y + Z = −2. Écrire 3e₁⃗ + 4e₂⃗ − 2e₃⃗ prendrait les anciennes coordonnées pour coefficients.",
  "difficulty": 2
}
```

### M7 — `02-boss.json` Q6 et `04-defi.json` Q2 : la même tâche deux fois

Dans les deux, on cherche le paramètre d'un point pour qu'une droite soit parallèle à un plan, par la même combinaison. Garder défi Q2 et remplacer boss Q6 :

```json
{
  "prompt": "ABCD est un tétraèdre. G est le centre de gravité du triangle ABC et H celui du triangle ACD. Quelle égalité est vraie ?",
  "options": [
    {
      "id": "a",
      "text": "GH⃗ = (2/3)BD⃗",
      "misconceptionTag": "math.geo.centre-gravite-tiers-inverse"
    },
    {
      "id": "b",
      "text": "GH⃗ = −(1/3)BD⃗",
      "misconceptionTag": "math.vec.chasles-sens-inverse"
    },
    {
      "id": "c",
      "text": "GH⃗ = (1/2)BD⃗",
      "misconceptionTag": "math.geo.centre-gravite-milieu-mediane"
    },
    {
      "id": "d",
      "text": "GH⃗ = (1/3)BD⃗"
    }
  ],
  "correctOption": "d",
  "explanation": "GA⃗ + GB⃗ + GC⃗ = 0⃗ donne 3AG⃗ = AB⃗ + AC⃗. De même 3AH⃗ = AC⃗ + AD⃗. Par différence, 3GH⃗ = AD⃗ − AB⃗ = BD⃗, donc GH⃗ = (1/3)BD⃗ : (GH) est parallèle à (BD).",
  "difficulty": 3
}
```

### M8 — `04-defi.json` Q4 : la clé 3/4 est écrite dans le piège du cours

Le piège conclut « AM⃗ = 3MB⃗ … donc AM⃗ = (3/4)AB⃗ » : c'est la dernière étape de la question (AG⃗ = 3GA′⃗). La question reste ; changer les nombres du piège dans `cours.md` :

````markdown
::: piege
**Erreur : traduire AM⃗ = 5MB⃗ par AM⃗ = 5AB⃗.** Elle tente parce que le nombre 5 reste. Or AB⃗ = AM⃗ + MB⃗ = 6MB⃗ : AM⃗ vaut 5 parts sur 6, donc AM⃗ = (5/6)AB⃗.
:::
````

### M9 — `04-defi.json` Q6 : la figure donne la réponse

Q est dessiné à sa vraie place (232 ; 165,6), soit t = 0,6. Il est visiblement au-delà du milieu de [CD] en venant de C, et 3/5 est la seule option supérieure à 1/2. Dans le SVG, supprimer le point et son étiquette :

```
<circle cx="232" cy="165.6" r="3.2" fill="#b45309"/><text x="241" y="179.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
```

et finir le `<title>` par « K sur [BC] et J sur [AD] ».

### M10 — `02-boss.json` Q4 : une option contredite par l'énoncé

« Aucune erreur : le déterminant vaut 21 » s'élimine à la lecture de « Où est son erreur ? ». Remplacer le texte par « Le produit xy′z″ vaut 3 et non 1 » et retirer son étiquette.

## MINOR

- **m1 — `quiz.json` Q3, explication** : « même si leurs vecteurs ne sont pas deux à deux colinéaires » n'est pas une concession logique, et l'option a⃗, b⃗, a⃗ + c⃗ n'est pas traitée. Écrire : « 2a⃗ = 2 × a⃗ + 0 × b⃗ : le triplet est coplanaire quels que soient a⃗ et b⃗. Dans un tétraèdre, A, B, C et D ne sont pas coplanaires, donc AB⃗, AC⃗, AD⃗ ne le sont pas, ni AB⃗, BC⃗, CD⃗. Le triplet a⃗, b⃗, a⃗ + c⃗ ne l'est que dans des cas particuliers. »
- **m2 — `03-revision.json` Q5** : notation det(·) absente du cours et du manuel. Énoncé : « Pour les points A, B, C, D, E d'un atelier, avec A, B, C non alignés, le déterminant de AB⃗, AC⃗, AD⃗ est nul et celui de AB⃗, AC⃗, AE⃗ vaut 5. Quelle affirmation est juste ? »
- **m3 — `cours.md`, figures** :
  - « Vecteurs coplanaires » : AD⃗ (arête cachée) et AC⃗ (dans la face du dessous) sont pleins. Ajouter `stroke-dasharray="6 4"` aux deux `<line>` ocre qui finissent en (98.6 ; 146.8) et (247.2 ; 143.7). Légende : « AB⃗, AD⃗ et AC⃗ sont dans la face colorée ; AA′⃗ en sort. Pointillés : ce que le solide cache ».
  - « Repère cartésien » : la lettre O mord sur la flèche de k⃗. Remplacer `<text x="91" y="140"` par `<text x="83" y="147"`.
- **m4 — étiquettes qui ne disent pas l'erreur exécutée** :
  - `quiz.json` Q5, (8, −6, 9) (c'est 2A − I) → `math.vec.coordonnees-vecteur-inversees` ; (−3, 3, −5) (c'est AI⃗) → `math.vec.chasles-relais-incomplet` ;
  - `01-pratique.json` Q2, les deux options « AM = AB/2 » → `math.frac.numerateur-denominateur-inverses` ;
  - `03-revision.json` Q1, 2/3 (c'est BG/AB) → `math.alg.reponse-a-l-autre-inconnue` ;
  - `03-revision.json` Q2, « aucun réel m » → retirer (aucun calcul de Sarrus) ;
  - `03-revision.json` Q6, (3/2, 7/4, 1) (moyenne de A, B, C et G) → retirer ;
  - `04-defi.json` Q3, « β = 2 et α = 1 » (valeurs échangées) → `math.alg.reponse-a-l-autre-inconnue` ;
  - `04-defi.json` Q4, 1/4 (c'est GA′/AA′) → `math.alg.reponse-a-l-autre-inconnue` ; 2/3 (formule du triangle) → `math.vec.centre-gravite-tetraedre-coefficient` ;
  - `04-defi.json` Q5, « colinéaires à i⃗ » et « seulement 0⃗ » → retirer les deux.
- **m5 — `content/misconceptions.json`, `math.vec.sarrus-signes-confondus`** : « les trois diagonales retour » n'est pas un mot du cours. Écrire : « … les trois produits précédés de − se soustraient, chacun avec son signe ».
- **m6 — `cours.md`, « Calculer avec les coordonnées »** : le centre de gravité d'un tétraèdre est testé deux fois sans exemple, et MA⃗ + MB⃗ = 2MI⃗ sert (défi Q1) sans être rappelé. Ajouter après « on fait la moyenne des quatre sommets. » :

````markdown
De même, si I est le milieu de [AB], alors IA⃗ + IB⃗ = 0⃗ et, pour tout point M, MA⃗ + MB⃗ = 2MI⃗.

::: exemple Le centre de gravité d'un tétraèdre
S(1, 0, 2), T(3, 4, 0), U(−1, 2, 5) et V(5, −2, 1).

1. Quatre sommets : on divise chaque somme par 4, et non par 3.
2. G((1 + 3 − 1 + 5)/4, (0 + 4 + 2 − 2)/4, (2 + 0 + 5 + 1)/4) = (2, 1, 2).
3. Contrôle : GS⃗(−1, −1, 0), GT⃗(1, 3, −2), GU⃗(−3, 1, 3), GV⃗(3, −3, −1) ont bien pour somme 0⃗.

:::
````

- **m7 — `cours.md`, deux échos de la 2ème** :
  - l'exemple du tétraèdre reprend le rapport 3/4 d'un exemple du cours de 2ème (chapitre 5), et 3/4 est la clé de défi Q4. Passer à 5/8 (2/5 est pris par 2ème boss Q3). Figure et exemple :

````markdown
::: figure Sur les arêtes issues de A, I et J sont aux cinq huitièmes : la flèche IJ⃗ a la direction de BC⃗
<svg viewBox="0 0 300 225"><title>Tétraèdre ABCD avec I aux cinq huitièmes de [AB] et J aux cinq huitièmes de [AC] : (IJ) est parallèle à (BC)</title><line x1="150" y1="28" x2="36" y2="160" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="28" x2="178" y2="204" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="28" x2="268" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="160" x2="178" y2="204" stroke="#0f172a" stroke-width="1.6"/><line x1="178" y1="204" x2="268" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="160" x2="268" y2="140" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="78.8" y1="110.5" x2="159.9" y2="135.6" stroke="#b45309" stroke-width="2.4"/><path d="M167.5 138.0 L158.3 130.4 L155.7 139.0 z" fill="#b45309"/><line x1="36" y1="160" x2="170.4" y2="201.6" stroke="#0f6e56" stroke-width="2.4"/><path d="M178 204 L168.8 196.4 L166.2 205 z" fill="#0f6e56"/><circle cx="150" cy="28" r="3.2" fill="#0f172a"/><circle cx="36" cy="160" r="3.2" fill="#0f172a"/><circle cx="178" cy="204" r="3.2" fill="#0f172a"/><circle cx="268" cy="140" r="3.2" fill="#0f172a"/><circle cx="78.8" cy="110.5" r="3.2" fill="#0f172a"/><circle cx="167.5" cy="138.0" r="3.2" fill="#0f172a"/><text x="150" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="24" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="180" y="221" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="282" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="65.8" y="112.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="180.5" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text></svg>
:::

::: exemple Deux points sur les arêtes d'un tétraèdre

ABCD est un tétraèdre, AI⃗ = (5/8)AB⃗ et AJ⃗ = (5/8)AC⃗.
1. IJ⃗ = IA⃗ + AJ⃗, par Chasles : on passe par le sommet commun A.
2. IJ⃗ = −(5/8)AB⃗ + (5/8)AC⃗ = (5/8)(AC⃗ − AB⃗), par distribution.
3. AC⃗ − AB⃗ = BC⃗, donc IJ⃗ = (5/8)BC⃗ : (IJ) est parallèle à (BC).

:::
````

  - le `::: verifie` AB⃗ + CD⃗ − CB⃗ est l'exemple AB⃗ + CD⃗ + BC⃗ = AD⃗ de 2ème :

````markdown
::: verifie À toi : une somme sans figure
E, F et G sont trois points. Simplifier EF⃗ − GF⃗ + GE⃗.

---

−GF⃗ = FG⃗. Donc la somme vaut EF⃗ + FG⃗ + GE⃗, et Chasles deux fois donne EE⃗ = 0⃗ : on est revenu au départ.
:::
````

- **m8 — `cours.md`, ancrage du treuil** : avec AD⃗ = (−1)AB⃗, D n'est pas sur le câble [AB]. Écrire : « Un chariot roule sur un rail droit qui passe par A et B. Il est en C quand AC⃗ = (1/2)AB⃗ ; s'il recule au-delà de A, il est en D avec AD⃗ = (−1)AB⃗. »
- **m9 — `03-revision.json`** : la difficulté commence à 3 puis redescend à 2. Déplacer Q1 (point fixe G) en dernière position.
- **m10 — deux précisions** :
  - `01-pratique.json` Q1 : l'option AB′⃗ exécute « même longueur donc égaux », ce qui suppose des faces rectangulaires. Écrire « est un parallélépipède rectangle. »
  - `resume.md` : le parallélisme manque. Deuxième puce, finir par « alignement : AB⃗ et AC⃗ colinéaires ; (AB) et (CD) parallèles ou confondues : AB⃗ et CD⃗ colinéaires. » ; septième puce, finir par « D ≠ 0 à une base ; (MN) est parallèle au plan (PQR), ou contenue dedans, si MN⃗, PQ⃗, PR⃗ sont coplanaires. »
- **m11 — parallèles acceptés, rien à faire** : défi Q1 (MA⃗ + MB⃗ − 2MC⃗, M disparaît) est proche d'un exemple de 2ème (MA⃗ + 4MB⃗ − 5MC⃗), sans barycentre ici ; c'est le plus discutable. Défi Q6 et Bac 12 défi Q6 coupent tous deux un tétraèdre par un plan, avec d'autres données et une autre inconnue. Pratique Q5 et le `::: verifie` « base ou non » : ici on compare quatre triplets, sans Sarrus. Pratique Q6 est l'inverse du `::: verifie` « nouvelle origine ».

## Revérification

**Verdict : peut partir, une fois V1 et V2 appliqués.** Tel quel, il reste 2 MAJOR, tous deux dans des questions ou un ajout de cet audit.

**Points corrigés, contrôlés sur les fichiers en place.** Comparés octet par octet à la copie corrigée : les 7 fichiers du chapitre et le libellé FR de `math.vec.sarrus-signes-confondus` sont identiques. M1 à M10 et m1 à m10 sont donc en place, avec les clés et les figures déjà contrôlées sur cette copie.

**Rejeu : les 30 questions relues face au cours corrigé.** Deux rejouent le cours : révision Q3 et défi Q1. Les autres changent la méthode, la donnée de départ ou la notion.

1. **Révision Q3 : rejeu, à changer (V1).** Écrire AM⃗ puis le système, c'est faire les étapes 2 et 3 du « repère du bras » avec d'autres nombres. M6 l'avait laissé passer à tort. Le sens inverse proposé est bon : on calcule une combinaison, sans système. Seul le triplet change, (−1, 1, −1) au lieu de (2, −1, 1), pour que l'erreur « résoudre quand même un système » tombe sur des entiers et serve de troisième distracteur. Pratique Q6 reste : même sens, mais axes inchangés, donc sans combinaison.
2. **Défi Q1 : à changer (V2).** Avec MA⃗ + MB⃗ = 2MI⃗ au cours (ajout m6), il ne reste qu'un pas. La question proposée (K milieu de [IC]) est refusée : c'est 2ème, chapitre 6, révision Q2, où le barycentre de (A, 1), (B, 2), (C, 1) est le milieu de la médiane [BJ]. Remplacée par un ensemble de points de l'espace, qui enchaîne la formule et la colinéarité.
3. **Boss Q1 : gardée.** Dans l'exemple 5/8, I et J sont sur deux arêtes issues de A et l'on factorise. Ici, J est sur [CD] : il faut d'abord écrire AJ⃗ avec deux vecteurs, et le résultat en compte trois.
4. **Révision Q5 : gardée.** L'exemple fait une moyenne ; la question donne G et cherche un sommet, donc une équation à résoudre. Même rapport qu'entre quiz Q5 et la formule du milieu.

### V1 — `03-revision.json` Q3, et un libellé

```json
{
  "prompt": "Dans (O, i⃗, j⃗, k⃗), on donne A(2, 0, 1) et la base e₁⃗(1, 2, 0), e₂⃗(0, 1, 3), e₃⃗(−1, 0, 1). M a pour coordonnées (−1, 1, −1) dans (A, e₁⃗, e₂⃗, e₃⃗). Quelles sont ses coordonnées dans (O, i⃗, j⃗, k⃗) ?",
  "options": [
    {
      "id": "a",
      "text": "(0, −1, 2)",
      "misconceptionTag": "math.vec.repere-origine-oubliee"
    },
    {
      "id": "b",
      "text": "(3, −1, 3)",
      "misconceptionTag": "math.vec.changement-base-sens-inverse"
    },
    {
      "id": "c",
      "text": "(1, 1, 0)",
      "misconceptionTag": "math.vec.coordonnees-lues-dans-un-autre-repere"
    },
    {
      "id": "d",
      "text": "(2, −1, 3)"
    }
  ],
  "correctOption": "d",
  "explanation": "AM⃗ = −e₁⃗ + e₂⃗ − e₃⃗ = (0, −1, 2) : les nouvelles coordonnées sont connues, aucun système à résoudre. Puis OM⃗ = OA⃗ + AM⃗ = (2, −1, 3). Le point (1, 1, 0) ajoute (−1, 1, −1) à A sans tenir compte des nouveaux axes.",
  "difficulty": 2
}
```

`content/misconceptions.json`, `math.vec.changement-base-sens-inverse`, libellé FR : l'actuel (« les nouvelles coordonnées sont les inconnues du système ») serait un mauvais conseil quand elles sont connues. Écrire : « Tu prends le changement de repère à l'envers : les coefficients de e₁⃗, e₂⃗, e₃⃗ sont les nouvelles coordonnées, jamais les anciennes ». Il reste juste pour pratique Q6. EN et AR inchangés.

### V2 — `04-defi.json` Q1

```json
{
  "prompt": "ABCD est un tétraèdre et I est le milieu de [AB]. Quel est l'ensemble des points M de l'espace tels que MA⃗ + MB⃗ soit colinéaire à CD⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "La parallèle à (CD) passant par I"
    },
    {
      "id": "b",
      "text": "La parallèle à (CD) passant par A",
      "misconceptionTag": "math.vec.chasles-relais-incomplet"
    },
    {
      "id": "c",
      "text": "La droite (IJ), où J est le milieu de [CD]"
    },
    {
      "id": "d",
      "text": "Le plan passant par I et par (CD)"
    }
  ],
  "correctOption": "a",
  "explanation": "MA⃗ + MB⃗ = 2MI⃗, donc la condition revient à : MI⃗ colinéaire à CD⃗. M est en I, ou bien (MI) est parallèle à (CD) : on obtient la parallèle à (CD) passant par I. Garder MA⃗ seul donnerait celle qui passe par A.",
  "difficulty": 2
}
```

**Contrôles.** V1 et V2 sont dans la copie hors dépôt (`/tmp/claude-0/s/353442659350/scratchpad/audit-16-vecteurs-espace/copie/`), refaite à partir des fichiers en place, appliqués ensemble ; `fix2.py`, dans le dossier parent, les applique. `content:check`, `content:qa:strict` (rien sur ce chapitre), `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 1/30, clés a 8 · b 7 · c 9 · d 6, 0 paire proche. Clés recalculées avec sympy, ainsi que les trois distracteurs de V1. Les deux questions ont été relues face aux exemples, pièges, cas limites et `::: verifie` du cours, et aux 28 autres questions : aucun rejeu, aucune tâche en double.

## Clôture

V1 et V2 reprises de la copie corrigée, libellé reporté au registre, calculs refaits à part ; fichiers identiques à la copie. Verdict : **peut partir**.
