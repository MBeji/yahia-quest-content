# 🔗 Systèmes linéaires — l'art de croiser les indices

> 💡 «Un indice laisse mille suspects ; deux indices croisés en laissent souvent un seul.»

## 🧩 Deux inconnues : la substitution

À la buvette, un café et quatre thés coûtent 11 dinars. Deux cafés coûtent 4 dinars de plus qu'un thé.
Deux prix sont inconnus : peut-on les retrouver avec ces deux seuls renseignements ?

::: definition
Un **système de deux équations linéaires à deux inconnues** est de la forme :

ax + by = α
cx + dy = β

avec (a ; b) ≠ (0 ; 0) et (c ; d) ≠ (0 ; 0). Une **solution** est un couple (x ; y) qui vérifie les **deux** équations. Résoudre dans IR × IR, c'est trouver tous ces couples ; on note S leur ensemble.

:::

Soit x le prix d'un café et y celui d'un thé, en dinars. L'énoncé donne x + 4y = 11, puis 2x = y + 4, soit 2x − y = 4.

Chaque équation est celle d'une droite, D pour la première et D′ pour la seconde. La solution est le couple de coordonnées de leur point commun I.

<svg viewBox="0 0 300 240"><title>Deux droites sécantes en un point I</title><line x1="16" y1="164.6" x2="284" y2="164.6" stroke="#0f172a" stroke-width="1.6"/><line x1="45.8" y1="224" x2="45.8" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,164.6 277,161.1 277,168.1" fill="#0f172a"/><polygon points="45.8,16 42.3,23 49.3,23" fill="#0f172a"/><line x1="16" y1="161.6" x2="16" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="75.6" y1="161.6" x2="75.6" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="75.6" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="105.3" y1="161.6" x2="105.3" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="113" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="135.1" y1="161.6" x2="135.1" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="135.1" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="164.9" y1="161.6" x2="164.9" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="164.9" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="194.7" y1="161.6" x2="194.7" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="224.4" y1="161.6" x2="224.4" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="224.4" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="254.2" y1="161.6" x2="254.2" y2="167.6" stroke="#0f172a" stroke-width="1.3"/><text x="254.2" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="42.8" y1="224" x2="48.8" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="42.8" y1="194.3" x2="48.8" y2="194.3" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="198.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="42.8" y1="134.9" x2="48.8" y2="134.9" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="138.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="42.8" y1="105.1" x2="48.8" y2="105.1" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="109.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="42.8" y1="75.4" x2="48.8" y2="75.4" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="79.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="42.8" y1="45.7" x2="48.8" y2="45.7" stroke="#0f172a" stroke-width="1.3"/><text x="39.8" y="49.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="157.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="53.8" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="45.8" y1="82.9" x2="284" y2="142.3" stroke="#1d4ed8" stroke-width="1.8"/><line x1="75.6" y1="224" x2="179.8" y2="16" stroke="#b45309" stroke-width="1.8"/><line x1="135.1" y1="164.6" x2="135.1" y2="105.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="45.8" y1="105.1" x2="135.1" y2="105.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="135.1" cy="105.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="150" y="127" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="242.3" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="192" y="33.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text></svg>

::: exemple Résoudre x + 4y = 11 et 2x − y = 4

1. La première équation donne x = 11 − 4y, car le coefficient de x y vaut 1.
2. On remplace x dans la seconde, pour n'avoir qu'une inconnue : 2(11 − 4y) − y = 4.
3. 22 − 9y = 4, donc y = 2, puis x = 11 − 8 = 3.
4. Contrôle : 3 + 8 = 11 et 6 − 2 = 4. S = {(3 ; 2)} : un café coûte 3 dinars, un thé 2 dinars.

:::

::: piege Contrôler une seule équation
**Erreur : « (7 ; 1) vérifie x + 4y = 11, c'est la solution ».** Or 2 × 7 − 1 = 13, et non 4. Une équation seule a une infinité de solutions.
:::

::: propriete
La substitution peut finir de trois façons :

- une valeur pour chaque inconnue : une seule solution ;
- une égalité fausse comme 0 = 5 : S = ∅ ;
- une égalité toujours vraie comme 0 = 0 : une infinité de couples, ceux qui vérifient l'équation restante.

:::

::: verifie
Que donne la substitution pour y = 2x + 1 et 4x − 2y = 6 ?

---

4x − 2(2x + 1) = 6 s'écrit −2 = 6, qui est faux quel que soit x : S = ∅.
:::

::: retenir
Substitution : isoler une inconnue, remplacer, résoudre, revenir, contrôler dans les deux équations.
:::

## 🗂️ Matrices et systèmes équivalents

Deux élèves transforment le même système, chacun à sa façon.
Comment savoir qu'ils n'ont ni perdu ni ajouté de solution ?

::: definition
Pour le système ax + by = α, cx + dy = β, le tableau (a b / c d), lu ligne par ligne, est la **matrice** du système : c'est une matrice carrée d'ordre deux. La **matrice complète** (a b | α / c d | β) ajoute les seconds membres.

Deux systèmes sont **équivalents** s'ils ont le même ensemble de solutions.

:::

On note L₁ et L₂ les deux équations. Voici les **opérations élémentaires**, qui donnent un système équivalent :

| Opération     | Ce qu'on fait               |
| ------------- | --------------------------- |
| L₁ ↔ L₂       | échanger les deux équations |
| L₁ ← λL₁      | multiplier par λ ≠ 0        |
| L₂ ← L₂ + λL₁ | ajouter λ fois L₁, λ ≠ 0    |

On peut aussi supprimer une équation qui est le produit de l'autre par un réel non nul.

::: exemple Écrire la matrice complète de 2y = 6 − x et 4x = y

1. On range d'abord chaque équation sous la forme ax + by = α : x + 2y = 6.
2. La seconde s'écrit 4x − y = 0, car un terme qui change de côté change de signe.
3. Matrice complète : (1 2 | 6 / 4 −1 | 0).

:::

::: piege Oublier le second membre
**Erreur : passer de x + y = 3 à 2x + 2y = 3.** L'opération L ← 2L double les **deux** membres : 2x + 2y = 6.
:::

::: propriete
La condition λ ≠ 0 est indispensable : multiplier L₂ par 0 donne 0 = 0, et l'information de cette équation est perdue.

:::

::: verifie
Les systèmes (x + y = 3 et 2x − y = 0) et (x + y = 3 et 3x = 3) sont-ils équivalents ?

---

Oui : la seconde équation du deuxième système s'obtient par L₂ ← L₂ + L₁, une opération élémentaire.
:::

::: retenir
Équivalents = mêmes solutions ; on les obtient par les opérations élémentaires, avec λ ≠ 0.
:::

## ⛏️ Le pivot de Gauss à deux inconnues

Le système 2x + 3y = 4 et 5x − 4y = 33 n'a aucun coefficient égal à 1.
Comment éliminer une inconnue sans écrire de fractions trop tôt ?

::: definition
Une matrice **triangulaire** d'ordre deux est de la forme (a b / 0 d) ou (a 0 / c d). La **méthode du pivot de Gauss** remplace le système par un système équivalent dont la matrice est triangulaire.

:::

::: exemple Résoudre 2x + 3y = 4 et 5x − 4y = 33

1. Pour faire disparaître x de L₂, on calcule L₂ ← 2L₂ − 5L₁, c'est-à-dire L₂ ← 2L₂ puis L₂ ← L₂ − 5L₁.
2. 2L₂ s'écrit 10x − 8y = 66 et 5L₁ s'écrit 10x + 15y = 20.
3. La différence donne −23y = 46 : la matrice (2 3 / 0 −23) est triangulaire.
4. On remonte : y = −2, puis 2x − 6 = 4, donc x = 5. S = {(5 ; −2)}.

:::

::: piege Transformer seulement les coefficients
**Erreur : écrire −23y = 33.** Le second membre subit la même opération que le premier : 2 × 33 − 5 × 4 = 46.
:::

::: methode

1. Choisir un premier coefficient non nul, au besoin par L₁ ↔ L₂.
2. Éliminer x de L₂.
3. Résoudre de bas en haut.

Cas limite : si L₂ devient 0x + 0y = k, alors S = ∅ lorsque k ≠ 0 ; lorsque k = 0, il reste une seule équation et une infinité de solutions.

:::

::: verifie
Après le pivot, on lit x − 2y = 4 et 0x + 0y = 0. Que vaut S ?

---

La seconde égalité est toujours vraie. Il reste x = 4 + 2y : S = {(4 + 2y ; y), y ∈ IR}.
:::

::: retenir
Gauss : rendre la matrice triangulaire, puis remonter.
:::

## 🎯 La méthode des déterminants

Un logiciel doit dire, avant de résoudre, si un système a une seule solution.
Quel nombre doit-il examiner ?

::: definition
Le **déterminant** du système ax + by = α, cx + dy = β est le réel Δ = ad − bc, noté |a b / c d| : ce sont les produits en croix, dans cet ordre. On pose aussi, chaque équation ayant un coefficient non nul :

Δx = |α b / β d| = αd − βb
Δy = |a α / c β| = aβ − cα

:::

::: propriete

- Si Δ ≠ 0, une seule solution : x = Δx/Δ = (αd − βb)/Δ et y = Δy/Δ.
- Si Δ = 0 et Δx = Δy = 0, une infinité de solutions.
- Si Δ = 0 et (Δx ≠ 0 ou Δy ≠ 0), S = ∅.

Pour 3x + 2y = 7 et x + 4y = 9 : Δ = 10, x = (7 × 4 − 9 × 2)/10 = 1, puis y = 2. Contrôle : 3 + 4 = 7 et 1 + 8 = 9.

:::

::: exemple Discuter mx + 3y = 6 et 2x + (m − 1)y = 4

1. Δ = m(m − 1) − 6 = (m − 3)(m + 2), Δx = 6(m − 3) et Δy = 4(m − 3).
2. Pour m ≠ 3 et m ≠ −2 : x = 6/(m + 2) et y = 4/(m + 2).
3. Pour m = 3 : Δx = Δy = 0, et il reste x + y = 2, donc S = {(x ; 2 − x), x ∈ IR}.
4. Pour m = −2 : Δ = 0 et Δx = −30 ≠ 0, donc S = ∅.

:::

::: piege Conclure dès que Δ = 0
**Erreur : « Δ = 0, donc pas de solution ».** Il faut encore calculer Δx et Δy.
:::

::: methode Programmer la résolution
Le système s'écrit ax + by = e et cx + dy = f. En Pascal, une fois ces six nombres lus :

```
delta := a*d - b*c;
dx := e*d - f*b;
dy := a*f - c*e;
```

On teste ensuite delta. S'il est non nul, x vaut dx/delta et y vaut dy/delta ; sinon, dx et dy disent s'il y a une infinité de solutions ou aucune.

:::

::: verifie
Pour quels réels m le système mx + 2y = 1 et 5x + y = 3 a-t-il une seule solution ?

---

Δ = m × 1 − 2 × 5 = m − 10 doit être non nul : tous les réels m sauf 10.
:::

::: retenir
Δ ≠ 0 : un seul couple. Δ = 0 : regarder Δx et Δy.
:::

## 🧊 Trois inconnues : la substitution

Trois articles, trois tickets de caisse différents.
Comment ramener ce problème à un système à deux inconnues ?

::: definition
Un **système de trois équations à trois inconnues** x, y, z comporte trois équations de la forme ax + by + cz = k, chacune avec au moins un coefficient non nul. Une solution est un **triplet** (x ; y ; z) qui vérifie les trois. On résout dans IR³.

:::

On considère le système :

x + 2y + z = 8
2x − y + z = 3
3x + y − z = 2

::: exemple Le résoudre par substitution

1. La première équation donne x = 8 − 2y − z.
2. Dans la deuxième : 2(8 − 2y − z) − y + z = 3, soit 5y + z = 13.
3. Dans la troisième : 3(8 − 2y − z) + y − z = 2, soit 5y + 4z = 22.
4. Par différence, 3z = 9 : z = 3, y = 2, puis x = 1.
5. S = {(1 ; 2 ; 3)}.

:::

::: piege Remplacer dans l'équation de départ
**Erreur : reporter x = 8 − 2y − z dans la première équation.** On obtient 8 = 8, qui n'apprend rien : il faut remplacer dans les **deux autres**.
:::

::: methode

1. Isoler une inconnue dans une équation, de préférence une de coefficient 1 ou −1.
2. La remplacer dans les deux autres.
3. Résoudre le système à deux inconnues obtenu.
4. Retrouver la troisième.

:::

::: verifie
Le triplet (1 ; 1 ; 5) est-il solution du système ci-dessus ?

---

Non. Il vérifie la première équation (1 + 2 + 5 = 8), mais la deuxième donne 2 − 1 + 5 = 6, et non 3.
:::

::: retenir
Trois équations : isoler, remplacer deux fois, résoudre, revenir.
:::

## ⛓️ Le pivot de Gauss à trois inconnues

Pour de gros systèmes, les substitutions s'enchaînent et les erreurs aussi.
Comment organiser le calcul ligne après ligne ?

::: definition
Une matrice carrée d'ordre trois est **triangulaire** si elle est de la forme (a b c / 0 d e / 0 0 f) ou (a 0 0 / b d 0 / c e f). Gauss cherche un système équivalent de matrice triangulaire.

Aux opérations élémentaires s'ajoute celle-ci : échanger l'ordre des inconnues, chacune gardant ses coefficients.

:::

On considère le système :

x + y + z = 4
2x + 3y − z = 1
3x − y + 2z = 14

::: exemple Le résoudre par le pivot

1. L₂ ← L₂ − 2L₁ : y − 3z = −7, ce qui élimine x.
2. L₃ ← L₃ − 3L₁ : −4y − z = 2.
3. L₃ ← L₃ + 4L₂ : −13z = −26, ce qui élimine y.
4. On remonte : z = 2, puis y = −1, puis x = 3.
5. S = {(3 ; −1 ; 2)}.

:::

::: piege Réintroduire une inconnue éliminée
**Erreur : éliminer y de la troisième équation avec L₁.** Comme L₁ contient x, cette inconnue revient. On utilise L₂, qui ne contient plus x.
:::

::: methode

1. Placer en tête une équation où le coefficient de x n'est pas nul.
2. Éliminer x des deux autres avec L₁.
3. Éliminer y de la troisième avec la deuxième, après L₂ ↔ L₃ si le coefficient de y y est nul.
4. Résoudre de bas en haut.

:::

::: verifie
Comment commencer si la première équation est 2y + z = 1 et que la deuxième contient x ?

---

Le coefficient de x dans L₁ est nul : on applique d'abord L₁ ↔ L₂.
:::

::: retenir
D'abord x, ensuite y, puis on remonte : z, y, x.
:::

## 🌀 Aucune solution ou une infinité

Il arrive qu'une ligne entière disparaisse pendant le pivot.
Que faut-il alors conclure ?

::: definition
Quand le premier membre d'une équation s'annule, il reste 0 = k. Si k ≠ 0, le système n'a pas de solution. Si k = 0, l'équation est toujours vraie : on la supprime.

:::

On considère le système :

x − y + z = 1
2x − y + 3z = 4
3x − 2y + 4z = 5

::: exemple Le résoudre par le pivot

1. L₂ ← L₂ − 2L₁ donne y + z = 2.
2. L₃ ← L₃ − 3L₁ donne aussi y + z = 2.
3. L₃ ← L₃ − L₂ donne 0 = 0 : deux équations restent pour trois inconnues.
4. z reste libre : y = 2 − z, puis x = 1 + y − z = 3 − 2z.
5. S = {(3 − 2z ; 2 − z ; z), z ∈ IR}.

Avec 7 au lieu de 5 dans la troisième équation, l'étape 3 donne 0 = 2 : S = ∅.

:::

::: propriete
Si les trois équations sont proportionnelles, seconds membres compris, il n'en reste qu'une : **deux** inconnues sont libres. Pour x − y + 2z = 1 :

S = {(1 + y − 2z ; y ; z), (y ; z) ∈ IR²}

:::

::: piege Une infinité n'est pas « tout »
**Erreur : « z est libre, donc tout triplet convient ».** Dans l'exemple résolu, x et y sont fixés par z : (0 ; 0 ; 0) ne vérifie pas x − y + z = 1.
:::

::: verifie
Que vaut S si le pivot laisse x + y = 3, z = 2 et 0 = 0 ?

---

x = 3 − y avec y libre et z fixé : S = {(3 − y ; y ; 2), y ∈ IR}.
:::

::: retenir
0 = k avec k ≠ 0 : S = ∅. 0 = 0 : on supprime la ligne, puis on conclut avec celles qui restent.
:::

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

> 🏆 Indices croisés, affaire classée : tu sais dire si la solution est unique, absente ou multiple.
