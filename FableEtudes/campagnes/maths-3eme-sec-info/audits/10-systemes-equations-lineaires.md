# Audit — 10 Systèmes d'équations linéaires (`math-3eme-sec-info`)

33 questions re-résolues sans regarder les clés (sympy ; report de chaque solution dans chaque équation ; énumération pour `04-defi` n° 5) : **33 clés justes et uniques**. `ordering` : un seul ordre valide (b, e, a, c, d). Fiche : § 2.10, p.241–264.

**0 BLOCKER · 9 MAJOR · 9 MINOR.** Les calculs du cours et du résumé sont justes. Le défaut dominant est le quasi-doublon (7 cas, dont la situation d'ouverture du cours).

Toutes les corrections ci-dessous ont été appliquées ensemble sur une copie : `content:tranche --fresh --strict-lessons` vert (0 clé la plus longue, 0 paire proche, clés a 5 · b 4 · c 4 · d 6), `content:qa:strict` et `content:check` verts, `mesure-375px` 0 débordement, `prettier --check` vert sur `cours.md`. Chaque « ancien » a été trouvé une seule fois.

## Points demandés

- **Méthode des déterminants** : la formule du cours, x = (αd − βb)/Δ, est la bonne ; l'erreur imprimée p.248 n'est pas reprise. Conditions présentes (Δ non nul ou nul, chaque équation ayant un coefficient non nul, λ ≠ 0). « Cramer », « échelonné », déterminant d'ordre 3 : absents.
- **Programme Pascal** : les trois lignes sont justes. La signification de a, b, e, c, d, f n'est pas écrite, ni dans le cours ni dans la question (m1). Aucune question n'exige une ligne non montrée.
- **Mises en équation** : chacune suffit et n'a qu'une lecture. Le cours, lui, n'en résout aucune (M9).
- **Tâches parallèles, tranché** : `math-bac-info/11` et `math-bac-eco-gestion/07` donnent M3 (quiz n° 5), M5 (révision n° 1) et m2 (cours). Acceptés, car la tâche ou la conclusion diffère : boss n° 5 (séparer « aucune » d'« une infinité », contre « pas de Cramer » dans bac-info quiz n° 8) ; boss n° 4 (écrire l'ensemble, contre reconnaître l'infinité dans bac-info défi n° 6) ; boss n° 3 (proche du Bardo, eco-gestion examen 2017 : autre section, autres relations).
- **Sections longues** : la plus longue tient dans la limite de 60 lignes. Seule la dernière est à couper, parce qu'elle mêle deux notions (M9). Le chapitre passe alors à 9 sections, pour 5 à 8 conseillées : écart accepté.
- **Figures** : les 2 PNG regardés. Droites et points justes ; une étiquette traversée (m8).
- **375 px** : 279 éléments mesurés, 0 débordement.

## MAJOR

**M1 — cours, 1ʳᵉ section : même situation, mêmes données et même figure que `content/math/05-systemes/cours.md`** (1 cahier + 2 stylos = 7 ; 3 cahiers = 7 + 1 stylo ; droites x + 2y = 7 et 3x − y = 7, exemple (3 ; 2)). Le même système est aussi le `::: verifie` de `math-bac-info/11` (cours, dernière section). De plus, x et y ne sont jamais reliés aux prix. Nouvelles données, même solution, mêmes axes :

- ancien : `À la buvette, un café et deux thés coûtent 7 dinars. Trois cafés coûtent 7 dinars de plus qu'un thé.`
- nouveau : `À la buvette, un café et quatre thés coûtent 11 dinars. Deux cafés coûtent 4 dinars de plus qu'un thé.`
- ancien :

````text
Chaque équation est celle d'une droite. Pour x + 2y = 7 (droite D) et 3x − y = 7 (droite D′), la solution est le point commun I.
````

- nouveau :

````text
Soit x le prix d'un café et y celui d'un thé, en dinars. L'énoncé donne x + 4y = 11, puis 2x = y + 4, soit 2x − y = 4.

Chaque équation est celle d'une droite, D pour la première et D′ pour la seconde. La solution est le couple de coordonnées de leur point commun I.
````

- ancien : `::: exemple Résoudre x + 2y = 7 et 3x − y = 7`
- nouveau : `::: exemple Résoudre x + 4y = 11 et 2x − y = 4`
- ancien : `1. La première équation donne x = 7 − 2y, car le coefficient de x y vaut 1.`
- nouveau : `1. La première équation donne x = 11 − 4y, car le coefficient de x y vaut 1.`
- ancien : `pour n'avoir qu'une inconnue : 3(7 − 2y) − y = 7.`
- nouveau : `pour n'avoir qu'une inconnue : 2(11 − 4y) − y = 4.`
- ancien :

````text
3. 21 − 7y = 7, donc y = 2, puis x = 7 − 4 = 3.
4. Contrôle : 3 + 4 = 7 et 9 − 2 = 7. S = {(3 ; 2)}.
````

- nouveau :

````text
3. 22 − 9y = 4, donc y = 2, puis x = 11 − 8 = 3.
4. Contrôle : 3 + 8 = 11 et 6 − 2 = 4. S = {(3 ; 2)} : un café coûte 3 dinars, un thé 2 dinars.
````

- ancien : `**Erreur : « (1 ; 3) vérifie x + 2y = 7, c'est la solution ».** Or 3 × 1 − 3 = 0, et non 7.`
- nouveau : `**Erreur : « (7 ; 1) vérifie x + 4y = 11, c'est la solution ».** Or 2 × 7 − 1 = 13, et non 4.`

Figure de cette section (six remplacements dans le SVG) :

- ancien : `x1="16" y1="45.7" x2="284" y2="179.4"`
- nouveau : `x1="45.8" y1="82.9" x2="284" y2="142.3"`
- ancien : `x1="95.4" y1="224" x2="164.9" y2="16"`
- nouveau : `x1="75.6" y1="224" x2="179.8" y2="16"`
- ancien : `x="242.3" y="146.6"`
- nouveau : `x="242.3" y="122"`
- ancien : `x="170.9" y="33.8"`
- nouveau : `x="192" y="33.8"`
- ancien : `x="144.1" y="98.1"`
- nouveau : `x="150" y="127"`
- ancien : `x="105.3" y="178.6"`
- nouveau : `x="113" y="178.6"`

**M2 — `01-pratique` n° 8 : quasi-doublon** de `math/06-fonctions-lineaires-affines/03-revision` n° 6 (taxi : 5 km → 9, 10 km → 14, prix de 20 km ; ici 5 Go → 19, 12 Go → 33, prix de 20 Go). Remplacer toute la question :

```json
{
  "type": "numeric",
  "prompt": "Sami et Lina ont chacun des jetons.\nSi Sami donne 4 jetons à Lina, ils en ont autant l'un que l'autre.\nSi Lina donne 4 jetons à Sami, Sami en a deux fois plus que Lina.\nCombien de jetons Sami a-t-il au départ ?",
  "answerKey": {
    "value": 28
  },
  "explanation": "Soit x les jetons de Sami et y ceux de Lina. Le premier échange donne x − 4 = y + 4, soit x = y + 8. Le second donne x + 4 = 2(y − 4), soit y + 12 = 2y − 8. Donc y = 20 et x = 28. Contrôle : 24 et 24, puis 32 et 16. Répondre 20 donne les jetons de Lina.",
  "difficulty": 2
}
```

**M3 — `quiz` n° 5 : quasi-doublon** de `math-bac-info/11/quiz` n° 3 (|3 −2 ; 5 4|, ici |5 −2 / 3 4| : mêmes nombres, deux échangés). Remplacer par le sens inverse :

```json
{
  "prompt": "Le déterminant Δ du système suivant vaut 9.\nax + 6y = 1\n2x + 3y = 5\nQuelle est la valeur du réel a ?",
  "options": [
    {
      "id": "a",
      "text": "a = −1",
      "misconceptionTag": "math.alg.determinant-signe-ou-ordre"
    },
    {
      "id": "b",
      "text": "a = 1",
      "misconceptionTag": "math.alg.determinant-signe-ou-ordre"
    },
    {
      "id": "c",
      "text": "a = 4"
    },
    {
      "id": "d",
      "text": "a = 7"
    }
  ],
  "correctOption": "d",
  "explanation": "Δ = 3a − 6 × 2 = 3a − 12. L'égalité 3a − 12 = 9 donne a = 7. La valeur −1 vient de 3a + 12 = 9, qui additionne les produits en croix ; 1 vient de 12 − 3a = 9, où l'ordre est inversé ; pour a = 4, Δ est nul.",
  "difficulty": 2
}
```

**M4 — `04-defi` n° 3 : quasi-doublon** de `math-bac-info/05-etude-de-fonctions/04-defi` n° 3 (ax + b + c/(x − 1), trois points d'abscisses 0, 2, 3 ; ici ax + b + c/(x − 2), abscisses 0, 3, 4 : même système à résoudre). La même forme est déjà au boss n° 1 du chapitre 5 de ce sujet. Remplacer par la tâche de l'Ex. 23 du manuel, absente du corpus :

```json
{
  "type": "numeric",
  "prompt": "La route de A à B compte 40 km : du plat, de la montée et de la descente. Au retour, les montées deviennent des descentes, et inversement.\nUn cycliste roule à 20 km/h sur le plat, à 10 km/h en montée et à 30 km/h en descente. L'aller dure 2 h et le retour 2 h 40 min.\nQuelle longueur de montée, en km, y a-t-il à l'aller ?",
  "answerKey": {
    "value": 5
  },
  "explanation": "Soit x, y, z les longueurs de plat, de montée et de descente à l'aller, en km. Un kilomètre prend 3 min sur le plat, 6 min en montée et 2 min en descente. Donc x + y + z = 40, 3x + 6y + 2z = 120 et 3x + 2y + 6z = 160. La différence des deux dernières donne z = y + 10. Alors x = 30 − 2y, et 90 − 6y + 6y + 2y + 20 = 120 donne y = 5. Contrôle : x = 20 et z = 15, soit 60 + 30 + 30 = 120 min.",
  "difficulty": 3
}
```

**M5 — `03-revision` n° 1 : rejoue l'exemple du cours et `math-bac-info/11`.** Même opération L₂ ← 2L₂ − 5L₁ que l'exemple résolu, avec presque les mêmes coefficients ; même tâche que `math-bac-info/11/quiz` n° 6 et `03-revision` n° 3. Remplacer par « retrouver l'opération » (Act. 2, p.252) :

```json
{
  "prompt": "Une seule opération fait passer de la première matrice complète à la seconde.\n(1 3 | 2 / 4 −1 | 5)\n(1 3 | 2 / 0 −13 | −3)\nQuelle est cette opération ?",
  "options": [
    {
      "id": "a",
      "text": "L₂ ← L₂ − 3L₁"
    },
    {
      "id": "b",
      "text": "L₂ ← L₂ − 4L₁"
    },
    {
      "id": "c",
      "text": "L₂ ← L₂ + 4L₁"
    },
    {
      "id": "d",
      "text": "L₂ ← 4L₁ − L₂"
    }
  ],
  "correctOption": "b",
  "explanation": "On cherche à annuler le 4 : 4 − 4 × 1 = 0, puis −1 − 4 × 3 = −13 et 5 − 4 × 2 = −3. L'opération L₂ − 3L₁ donne (1 −10 | −1) ; L₂ + 4L₁ donne (8 11 | 13) ; 4L₁ − L₂ annule bien le 4, mais donne (0 13 | 3), de signes contraires.",
  "difficulty": 1
}
```

**M6 — `03-revision` n° 7 : non enseignée et quasi-doublon.** L'identification des numérateurs n'est ni dans ce cours, ni dans ceux des chapitres 5 à 7. Même décomposition à deux pôles que `math-bac-info/05/02-boss` n° 1 et `math-3eme-sec-sciences-exp/07/02-boss` n° 2. Remplacer :

```json
{
  "type": "numeric",
  "prompt": "Le système suivant a une infinité de solutions (x ; y ; z).\nx + 2y − z = 4\n2x − y + 3z = 3\nUne seule de ces solutions vérifie aussi x + y + z = 5. Que vaut y dans cette solution ?",
  "answerKey": {
    "value": 3
  },
  "explanation": "L₂ − 2L₁ donne −5y + 5z = −5, donc y = 1 + z, puis x = 4 − 2y + z = 2 − z. La somme x + y + z vaut alors 3 + z : elle est égale à 5 pour z = 2. On obtient y = 3 et x = 0. Contrôle : 0 + 6 − 2 = 4 et 0 − 3 + 6 = 3.",
  "difficulty": 2
}
```

**M7 — `02-boss` n° 7 : deux distracteurs contredits par l'énoncé.** Il écrit x ≥ 0, et deux couples ont x = −2 et x = −4 : ils s'éliminent sans calcul. Clé inchangée (b) :

```json
{
  "prompt": "Résoudre dans IR² le système suivant, avec x ≥ 0.\n√x + 2y = 4\n3√x + y = −3",
  "options": [
    {
      "id": "a",
      "text": "S = {(4 ; 3)}"
    },
    {
      "id": "b",
      "text": "S = ∅"
    },
    {
      "id": "c",
      "text": "S = {(2 ; 3)}"
    },
    {
      "id": "d",
      "text": "S = {(4 ; 1)}"
    }
  ],
  "correctOption": "b",
  "explanation": "Avec X = √x : X + 2y = 4 et 3X + y = −3 donnent X = −2 et y = 3. Une racine carrée n'est jamais négative, donc aucun réel x ne convient. Le couple (4 ; 3) élève −2 au carré sans contrôler le signe ; (2 ; 3) perd le signe de −2 ; (4 ; 1) vérifie la première équation, mais pas la seconde : 3 × 2 + 1 = 7.",
  "difficulty": 3
}
```

**M8 — cours, « Le pivot de Gauss à trois inconnues », méthode : condition manquante.** L'étape 3 est impossible si le coefficient de y est nul dans la deuxième ligne.

- ancien : `3. Éliminer y de la troisième avec la deuxième.`
- nouveau : `3. Éliminer y de la troisième avec la deuxième, après L₂ ↔ L₃ si le coefficient de y y est nul.`

**M9 — cours, « Mettre en système » : aucun problème n'y est traduit**, alors que cinq questions le demandent (pratique n° 8, boss n° 3, défi n° 4, 5, 6). La méthode est donnée sans exemple, et la section mêle mise en équation et changement d'inconnue. Le tableau dit aussi d'« exprimer en fonction d'une inconnue » un système 2 × 3 qui peut n'avoir aucune solution (fiche, p.256, S₃). Remplacer tout le bloc, de `## 🧮 Mettre en système` jusqu'à la ligne vide avant `> 🏆`, par :

````markdown
## 🧮 Mettre un problème en système

Dans une classe, si 5 élèves gagnent 2 points chacun, la moyenne devient 10. Si 10 élèves gagnent 3 points chacun, elle devient 11.
Combien y a-t-il d'élèves, et quelle est la moyenne actuelle ?

::: exemple Traduire, résoudre, répondre

1. On nomme n le nombre d'élèves et T le total actuel des points, car la moyenne vaut T/n.
2. Chaque renseignement donne une équation : T + 10 = 10n, puis T + 30 = 11n.
3. Par différence, 20 = n, puis T = 10 × 20 − 10 = 190.
4. Contrôle : 200/20 = 10 et 220/20 = 11.
5. La moyenne actuelle est 190/20 = 9,5.

:::

::: piege Répondre avec un résultat intermédiaire
**Erreur : « la moyenne est 190 ».** Le nombre 190 est le total T. On relit la question avant de répondre.
:::

::: methode

1. Nommer les inconnues et leurs unités.
2. Traduire chaque renseignement par une équation.
3. Résoudre, puis vérifier les conditions (nombre entier, longueur positive).
4. Répondre avec la grandeur demandée.

Pour une fonction à coefficients inconnus, chaque point de sa courbe fournit une équation.

:::

| Forme du système         | Démarche                              |
| ------------------------ | ------------------------------------- |
| 3 équations, 2 inconnues | en résoudre deux, tester la troisième |
| 2 équations, 3 inconnues | éliminer une inconnue, puis conclure  |

::: exemple Deux cas inégaux

1. x + y = 5, 2x − y = 1, x + 3y = 11 : les deux premières donnent (2 ; 3), et 2 + 9 = 11. S = {(2 ; 3)}.
2. x + y + z = 6 et x + y − z = 2 : par différence z = 2, puis x = 4 − y. S = {(4 − y ; y ; 2), y ∈ IR}.

:::

::: verifie
La courbe de f(x) = ax² + bx passe par (1 ; 5) et (2 ; 14). Que valent a et b ?

---

Les deux points donnent a + b = 5 et 4a + 2b = 14, soit 2a + b = 7. Par différence a = 2, puis b = 3.
:::

::: retenir
Nommer, traduire, résoudre, contrôler, puis répondre à la question posée.
:::

## 🔁 Changer d'inconnue

Le système √x + y = 5 et 2√x − y = 1 n'est pas linéaire en x et y.
Les méthodes du chapitre peuvent-elles quand même servir ?

::: exemple Résoudre √x + y = 5 et 2√x − y = 1

1. On pose X = √x, avec X ≥ 0 : X + y = 5 et 2X − y = 1.
2. On trouve X = 2 et y = 3.
3. On revient à x = X² = 4. S = {(4 ; 3)}.

:::

::: piege S'arrêter à X
**Erreur : répondre (2 ; 3).** Le 2 est la valeur de √x, pas celle de x.
:::

::: propriete
Un **changement d'inconnue** rend linéaire un système : X = x² (avec X ≥ 0), X = √x (avec x ≥ 0 et X ≥ 0) ou X = 1/x (avec x ≠ 0 et X ≠ 0).

:::

::: verifie
Avec X = x², un système donne X = −4 et y = 1. Que vaut S ?

---

Un carré n'est jamais négatif : aucun réel x ne convient, donc S = ∅.
:::

::: retenir
Poser X, résoudre, contrôler la condition sur X, puis revenir à x.
:::
````

## MINOR

**m1 — Pascal : le système n'est pas écrit.** Cours, « Programmer la résolution » :

- ancien : `En Pascal, après avoir lu a, b, e (première équation) et c, d, f (seconde) :`
- nouveau : `Le système s'écrit ax + by = e et cx + dy = f. En Pascal, une fois ces six nombres lus :`
- ancien : `On teste ensuite delta, puis dx et dy.`
- nouveau : `On teste ensuite delta. S'il est non nul, x vaut dx/delta et y vaut dy/delta ; sinon, dx et dy disent s'il y a une infinité de solutions ou aucune.`

`03-revision` n° 4, énoncé seul (options, clé et explication inchangées) :

- nouveau : `Ce programme Pascal résout le système :\nax + by = e\ncx + dy = f\nIl calcule d'abord :\ndelta := a*d - b*c;\ndx := ......;\ndy := a*f - c*e;\nQuelle expression complète la ligne de dx ?`

**m2 — cours, déterminants : exemple et `::: verifie` proches de voisins** (mx + y = 2, x + my = 2 dans le cours de `math-bac-info/11` ; mx + 4y, 9x + my dans `math-bac-eco-gestion/07/02-boss` n° 3).

- ancien :

````text
::: exemple Discuter mx + y = 2 et 4x + my = 4

1. Δ = m² − 4, Δx = 2m − 4 et Δy = 4m − 8.
2. Pour m ≠ 2 et m ≠ −2 : x = 2/(m + 2) et y = 4/(m + 2).
3. Pour m = 2 : Δx = Δy = 0, donc S = {(x ; 2 − 2x), x ∈ IR}.
4. Pour m = −2 : Δx = −8 ≠ 0, donc S = ∅.
````

- nouveau :

````text
::: exemple Discuter mx + 3y = 6 et 2x + (m − 1)y = 4

1. Δ = m(m − 1) − 6 = (m − 3)(m + 2), Δx = 6(m − 3) et Δy = 4(m − 3).
2. Pour m ≠ 3 et m ≠ −2 : x = 6/(m + 2) et y = 4/(m + 2).
3. Pour m = 3 : Δx = Δy = 0, et il reste x + y = 2, donc S = {(x ; 2 − x), x ∈ IR}.
4. Pour m = −2 : Δ = 0 et Δx = −30 ≠ 0, donc S = ∅.
````

- ancien :

````text
Pour quels réels m le système mx + 9y = 1 et x + my = 2 a-t-il une seule solution ?

---

Δ = m² − 9 doit être non nul : tous les réels m sauf 3 et −3.
````

- nouveau :

````text
Pour quels réels m le système mx + 2y = 1 et 5x + y = 3 a-t-il une seule solution ?

---

Δ = m × 1 − 2 × 5 = m − 10 doit être non nul : tous les réels m sauf 10.
````


**m3 — cours, déterminants, situation : « avant tout calcul »**, alors que Δ est un calcul.

- ancien : `Un logiciel doit dire, avant tout calcul, si un système a une seule solution.`
- nouveau : `Un logiciel doit dire, avant de résoudre, si un système a une seule solution.`

**m4 — cours, « Aucune solution ou une infinité », piège : « Ici » renvoie au cas à deux inconnues libres**, placé juste avant, où x et y ne sont pas fixés par z.

- ancien : `**Erreur : « z est libre, donc tout triplet convient ».** Ici x et y sont fixés par z : (0 ; 0 ; 0) ne vérifie pas x − y + z = 1.`
- nouveau : `**Erreur : « z est libre, donc tout triplet convient ».** Dans l'exemple résolu, x et y sont fixés par z : (0 ; 0 ; 0) ne vérifie pas x − y + z = 1.`

**m5 — même section, `::: retenir` : « une inconnue libre de plus » est faux en général** (3 équations à 2 inconnues, ou une autre ligne 0 = 2).

- ancien : `0 = k avec k ≠ 0 : S = ∅. 0 = 0 : une équation de moins, une inconnue libre de plus.`
- nouveau : `0 = k avec k ≠ 0 : S = ∅. 0 = 0 : on supprime la ligne, puis on conclut avec celles qui restent.`

**m6 — `03-revision` n° 5** : la matrice complète fait 38 caractères sur une ligne (32 conseillés). Elle passe à la mesure : facultatif.

**m7 — cours, déterminants : la règle précède l'exemple discuté.** Accepté : la règle porte son propre exemple chiffré et l'exemple en a besoin. Aucune correction.

**m8 — `01-pratique` n° 6, figure : D′ traverse l'étiquette « −2 »** de l'axe des abscisses. Commencer D′ plus à droite (même droite) :

- ancien : `x1="16" y1="227.6" x2="284" y2="95.3"`
- nouveau : `x1="58.9" y1="206.4" x2="284" y2="95.3"`

**m9 — `coursePitfalls`** : rien à changer. Les trois étiquettes restent portées par des distracteurs après M3 et M7.

## Recherche des doublons

Données et tâches cherchées dans tous les `content/math*` (questions, cours, résumés). Les chapitres de 3ᵉ math, sciences expérimentales et techniques n'ont aucun chapitre de systèmes ; la 2ᵉ année n'en parle qu'en géométrie analytique. Questions, exemple et données de remplacement cherchés de la même façon : aucun équivalent trouvé.

## Verdict

**À corriger avant merge** : M1 à M9, puis m1 à m5 et m8. Aucune clé fausse. Après correction, contre-vérifier les questions remplacées et les deux dernières sections du cours.

## Contre-vérification

Portée : le diff depuis `0f9ab2fd4`. L'extrait sans clés attendu n'existait pas : il a été refait depuis le diff, sans afficher clés ni explications. Les 8 questions modifiées ont été résolues avant l'ouverture des clés, chaque solution reportée dans chaque équation : **8 réponses sur 8 conformes aux clés**, une seule lecture, une seule option juste, aucun distracteur éliminable sans calcul.

### Constats

**CV1 (MAJOR) — cours, ouverture (M1) : le remplacement retombe sur un autre exercice de `content/math/05-systemes/cours.md`.** Son `::: verifie` des l. 266-272 porte aussi sur deux prix (1 cahier + 4 stylos = 11 ; 3 cahiers + 2 stylos = 13) : même équation x + 4y = 11, même isolement x = 11 − 4y, même solution (3 ; 2). Seule la seconde équation diffère. L'affirmation « aucun équivalent trouvé » ci-dessus est donc inexacte. Données proposées, solution (5 ; 2), sans équivalent trouvé dans `content/math*` :

- `un café et quatre thés coûtent 11 dinars. Deux cafés coûtent 4 dinars de plus` → `un café et quatre thés coûtent 13 dinars. Deux cafés coûtent 8 dinars de plus`
- `L'énoncé donne x + 4y = 11, puis 2x = y + 4, soit 2x − y = 4.` → `L'énoncé donne x + 4y = 13, puis 2x = y + 8, soit 2x − y = 8.`
- `::: exemple Résoudre x + 4y = 11 et 2x − y = 4` → `::: exemple Résoudre x + 4y = 13 et 2x − y = 8`
- `La première équation donne x = 11 − 4y, car le coefficient de x y vaut 1.` → `La première équation donne x = 13 − 4y, car x a pour coefficient 1.` (corrige aussi CV2)
- `2(11 − 4y) − y = 4.` → `2(13 − 4y) − y = 8.`
- `3. 22 − 9y = 4, donc y = 2, puis x = 11 − 8 = 3.` → `3. 26 − 9y = 8, donc y = 2, puis x = 13 − 8 = 5.`
- `4. Contrôle : 3 + 8 = 11 et 6 − 2 = 4. S = {(3 ; 2)} : un café coûte 3 dinars, un thé 2 dinars.` → `4. Contrôle : 5 + 8 = 13 et 10 − 2 = 8. S = {(5 ; 2)} : un café coûte 5 dinars, un thé 2 dinars.`
- `« (7 ; 1) vérifie x + 4y = 11, c'est la solution ».** Or 2 × 7 − 1 = 13, et non 4.` → `« (9 ; 1) vérifie x + 4y = 13, c'est la solution ».** Or 2 × 9 − 1 = 17, et non 8.`

Figure (dix remplacements, chacun trouvé une fois ; résultat regardé en PNG, I en (5 ; 2)) :

- `x1="45.8" y1="82.9" x2="284" y2="142.3"` → `x1="45.8" y1="68" x2="284" y2="127.4"`
- `x1="75.6" y1="224" x2="179.8" y2="16"` → `x1="135.1" y1="224" x2="239.4" y2="16"`
- `x1="135.1" y1="164.6" x2="135.1" y2="105.1"` → `x1="194.7" y1="164.6" x2="194.7" y2="105.1"`
- `x1="45.8" y1="105.1" x2="135.1" y2="105.1"` → `x1="45.8" y1="105.1" x2="194.7" y2="105.1"`
- `cx="135.1" cy="105.1"` → `cx="194.7" cy="105.1"`
- `x="113" y="178.6"` → `x="105.3" y="178.6"`
- `x="164.9" y="178.6"` → `x="173" y="178.6"`
- `x="150" y="127"` → `x="209.6" y="129"`
- `x="242.3" y="122"` → `x="254.2" y="110"`
- `x="192" y="33.8"` → `x="251.6" y="33.8"`

**CV2 (MINOR) — cours : le pronom « y » se lit comme l'inconnue y**, dans « le coefficient de x y vaut 1 » (ouverture, réglé par CV1) et dans « le coefficient de y y est nul » (ajout de M8).

- `après L₂ ↔ L₃ si le coefficient de y y est nul.` → `après L₂ ↔ L₃ si la deuxième ne contient pas y.`

### Corrections contrôlées

| Correction | Ancien → nouveau | Constat |
| --- | --- | --- |
| M1 ouverture | x + 2y = 7, 3x − y = 7 → x + 4y = 11, 2x − y = 4 | calculs et figure justes, I(3 ; 2) ; **doublon : CV1** |
| M2 pratique 8 | abonnement, 49 → jetons, 28 | 24 et 24, puis 32 et 16 ; 20 = jetons de Lina : juste |
| M3 quiz 5 | calculer Δ, 26 → trouver a, 7 | −1, 1 et 4 redonnés : juste |
| M4 défi 3 | f(10) = 9,5 → montée, 5 km | 20, 5 et 15 km ; 2 h et 2 h 40 : juste |
| M5 révision 1 | L₂ ← 2L₂ − 5L₁ → retrouver L₂ − 4L₁ | (1 −10 ; −1), (8 11 ; 13) et (0 13 ; 3) redonnés : juste |
| M6 révision 7 | identification (3 ; 2) → y = 3 | (0 ; 3 ; 2) vérifie les trois équations : juste |
| M7 boss 7 | (−2 ; 3), (−4 ; 3) → (2 ; 3), (4 ; 1) | S = ∅ ; les trois erreurs redonnent leur couple : juste |
| M8 pivot à 3 | condition L₂ ↔ L₃ ajoutée | juste ; formulation : CV2 |
| M9 mise en équation | section sans problème → classe, n = 20, moyenne 9,5 | 200/20 = 10 et 220/20 = 11 ; `::: verifie` a = 2, b = 3 ; tableau 2 × 3 : justes |
| M9 changer d'inconnue | propriété isolée → section propre | (4 ; 3) vérifie les deux équations ; conditions sur X justes |
| m1 Pascal | système écrit, cours et révision 4 | dx = e*d − f*b ; erreurs citées justes |
| m2 discussion | mx + y = 2 → mx + 3y = 6 | Δ, Δx, Δy, m = 3 et m = −2 : justes ; `::: verifie` : m ≠ 10, juste |
| m3, m4, m5 | trois phrases | justes |
| m8 figure pratique 6 | D′ raccourcie | x + y = 5 et x − 2y = −1 ; l'étiquette « −2 » est dégagée |

**Résumé** : inchangé depuis `0f9ab2fd4` ; relu, règles et conditions justes. **Affichage** : cours et résumé rendus avec `renderLesson` : aucune italique ni aucun soulignement créés, les trois lignes Pascal gardent leurs astérisques ; de même pour l'énoncé, les options et l'explication de la révision 4. **375 px** : 0 débordement (33 questions, 2 textes). **Vocabulaire** : « méthode des déterminants » ; ni « Cramer », ni déterminant d'ordre 3. **Doublons** : recherche par motifs (données et tâche) dans `content/math*` ; aucun autre que CV1.

### Verdict

**Non publiable en l'état, à cause de CV1.** Publiable dès que CV1 et CV2 sont appliqués ; aucune clé à changer.

### Application de CV1 et CV2

Les 19 remplacements sont appliqués (un seul endroit chacun). Système refait (5 ; 2), figure regardée en PNG, aucune trace des anciennes données, aucun équivalent dans `content/math*`, 375 px : 0 débordement, Prettier vert. **Le chapitre est publiable.**
