# 🧮 Dénombrement : compter sans énumérer

> 💡 « Bien compter, c'est d'abord savoir ce qu'on compte. »

Tu vas compter des choix sans écrire toutes les possibilités. Devant chaque problème, pose-toi deux questions : l'**ordre** compte-t-il ? La **répétition** est-elle permise ?

## 🔵 Cardinal d'un ensemble fini

Dans une classe de 30 élèves, 18 font de la natation et 13 jouent aux échecs. 5 font les deux.
Combien d'élèves ne font aucune de ces deux activités ?

::: definition
Un ensemble qui a un nombre fini d'éléments est **fini**. Son **cardinal**, noté card E, est le nombre de ses éléments. L'ensemble **vide**, noté ∅, n'a aucun élément.
A ∩ B (« A inter B ») contient les éléments qui sont à la fois dans A et dans B. Si A ∩ B = ∅, A et B sont **disjoints**.
A ∪ B (« A union B ») contient les éléments qui sont dans A ou dans B.
Si A est une partie de E, son **complémentaire** Ā contient les éléments de E qui ne sont pas dans A.
:::

::: propriete
Soit A et B deux ensembles finis.
- Si A et B sont disjoints : card(A ∪ B) = card A + card B.
- Dans tous les cas : card(A ∪ B) = card A + card B − card(A ∩ B).

Soit E un ensemble fini et A une partie de E : card Ā = card E − card A.
:::

::: figure La zone commune, 5 élèves, est dans les deux disques : en faisant 18 + 13 on la compte deux fois
<svg viewBox="0 0 340 220"><title>Diagramme de deux ensembles : 13, 5 et 8 élèves dans les zones des disques, 4 à l’extérieur</title><rect x="10" y="10" width="320" height="200" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="132" cy="112" r="72" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="212" cy="112" r="72" fill="none" stroke="#b45309" stroke-width="2.6"/><text x="94" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">natation : 18</text><text x="262" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">échecs : 13</text><text x="98" y="117" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">13</text><text x="172" y="117" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="246" y="117" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><text x="302" y="196" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="24" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text></svg>
:::

Au moins une activité : 18 + 13 − 5 = 26 élèves. Aucune des deux : 30 − 26 = 4.

::: exemple Les multiples de 3 ou de 4

Combien d'entiers de 1 à 60 sont multiples de 3 ou de 4 ?
1. Multiples de 3 : 60/3 = 20. Multiples de 4 : 60/4 = 15.
2. Multiples des deux, donc de 12 : 60/12 = 5.
3. Réunion : 20 + 15 − 5 = **30**.

:::

> ⚠️ Piège classique : additionner card A et card B sans retrancher card(A ∩ B). Les éléments communs sont alors comptés deux fois.

::: retenir
Réunion : on ajoute, puis on retire la partie commune. Complémentaire : le total moins la partie.
:::

::: verifie À toi : une autre réunion
Combien d'entiers de 1 à 90 sont multiples de 6 ou de 9 ?

---

Il y a 15 multiples de 6, 10 multiples de 9 et 5 multiples de 18. La réponse est 15 + 10 − 5 = 20.
:::

## 🌳 Produit cartésien et p-uplets

Une cantine propose 2 entrées et 3 plats.
Combien de repas « une entrée puis un plat » peut-on composer ?

::: definition
Le **produit cartésien** E × F (« E croix F ») est l'ensemble des couples (x, y) avec x dans E et y dans F.
Eᵖ désigne E × E × … × E (p fois) : ses éléments sont les **p-uplets** d'éléments de E. L'ordre compte et la répétition est permise.
:::

::: propriete
Pour des ensembles finis : card(E × F) = card E × card F.
Si E est non vide : card(Eᵖ) = (card E)ᵖ.
:::

::: figure Chaque chemin de gauche à droite donne un couple (entrée, plat) : 2 fois 3 chemins
<svg viewBox="0 0 340 222"><title>Arbre de choix : 2 entrées, puis 3 plats pour chacune, soit 6 menus</title><circle cx="30" cy="115" r="3.5" fill="#0f172a"/><line x1="30" y1="115" x2="120" y2="60" stroke="#0f172a" stroke-width="1.6"/><circle cx="120" cy="60" r="3.5" fill="#0f172a"/><text x="120" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">salade</text><line x1="120" y1="60" x2="220" y2="28" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="28" r="3.5" fill="#b45309"/><text x="232" y="32" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(salade, pâtes)</text><line x1="120" y1="60" x2="220" y2="60" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="60" r="3.5" fill="#b45309"/><text x="232" y="64" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(salade, riz)</text><line x1="120" y1="60" x2="220" y2="92" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="92" r="3.5" fill="#b45309"/><text x="232" y="96" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(salade, poisson)</text><line x1="30" y1="115" x2="120" y2="170" stroke="#0f172a" stroke-width="1.6"/><circle cx="120" cy="170" r="3.5" fill="#0f172a"/><text x="112" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">soupe</text><line x1="120" y1="170" x2="220" y2="138" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="138" r="3.5" fill="#b45309"/><text x="232" y="142" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(soupe, pâtes)</text><line x1="120" y1="170" x2="220" y2="170" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="170" r="3.5" fill="#b45309"/><text x="232" y="174" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(soupe, riz)</text><line x1="120" y1="170" x2="220" y2="202" stroke="#94a3b8" stroke-width="1.6"/><circle cx="220" cy="202" r="3.5" fill="#b45309"/><text x="232" y="206" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(soupe, poisson)</text></svg>
:::

::: exemple Un code en deux parties

Un code est formé de 2 lettres prises parmi A, B, C, D, puis de 2 chiffres de 0 à 9. La répétition est permise.
1. Les lettres forment un couple : 4² = 16 possibilités.
2. Les chiffres forment un couple : 10² = 100 possibilités.
3. Au total : 16 × 100 = **1600** codes.

:::

> ⚠️ Piège classique : additionner les choix quand les étapes se succèdent. Ici il y a 2 × 3 repas, pas 2 + 3.

::: retenir
Des étapes qui se suivent se multiplient. p choix successifs parmi n éléments, avec répétition : nᵖ.
:::

::: verifie À toi : couples et triplets
E a 4 éléments et F en a 3. Calcule card(E × F), puis card(F³).

---

card(E × F) = 4 × 3 = 12 et card(F³) = 3³ = 27.
:::

## 🔀 Permutations et factorielle

Cinq élèves passent à l'oral l'un après l'autre.
Combien d'ordres de passage sont possibles ?

::: definition
Soit E un ensemble fini non vide de cardinal n. Une **permutation** des n éléments de E est un n-uplet d'éléments **distincts** de E.
Pour n non nul, **factorielle n** est l'entier n! = 1 × 2 × … × n. On convient que 0! = 1.
:::

::: propriete
Le nombre de permutations des n éléments de E est n!.
:::

On a n choix pour le premier rang, puis n − 1 pour le deuxième, et ainsi de suite jusqu'à 1. Les cinq élèves ont donc 5! = 120 ordres de passage.

Une **anagramme** est un mot, avec ou sans sens, formé de toutes les lettres d'un mot. Quand des lettres se répètent, échanger deux lettres identiques ne change pas le mot : on divise par le nombre de ces échanges.

::: exemple Les anagrammes de MAMAN

1. Si les 5 lettres étaient différentes, il y aurait 5! = 120 mots.
2. Les deux M s'échangent de 2! façons, les deux A aussi.
3. Il y a 120/(2! × 2!) = **30** anagrammes.

:::

> ⚠️ Piège classique : compter 4! = 24 anagrammes pour PAPA. Les lettres répétées donnent 4!/(2! × 2!) = 6 mots seulement.

::: retenir
n! = n × (n − 1)!. Pour simplifier un quotient de factorielles, développe la plus grande jusqu'à la plus petite.
:::

::: verifie À toi : un quotient et un mot
Simplifie 8!/6!. Puis compte les anagrammes de LILAS.

---

8!/6! = 8 × 7 = 56. LILAS a 5 lettres dont deux L : 5!/2! = 60.
:::

## 🏅 Arrangements et applications injectives

Un code secret a 4 chiffres différents, pris parmi 1, 2, 3, 4, 5, 6, 7.
Combien de codes existe-t-il ?

::: definition
Soit E un ensemble fini non vide de cardinal n et p un entier tel que 1 ≤ p ≤ n. Un **arrangement** de p éléments de E est un p-uplet d'éléments **distincts** de E. L'ordre compte.
Une application f de E vers F est **injective** si, pour tous x et x′ de E tels que x ≠ x′, on a f(x) ≠ f(x′).
:::

::: propriete
Le nombre d'arrangements de p éléments parmi n (1 ≤ p ≤ n) est noté Aₙᵖ :
Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n!/(n − p)!
On convient que Aₙ⁰ = 1.
:::

Une application injective d'un ensemble à p éléments vers un ensemble à n éléments (p ≤ n) choisit p images distinctes, dans l'ordre des éléments de départ. Il y en a donc Aₙᵖ.

::: figure Deux éléments différents de E arrivent sur deux éléments différents de F ; un élément de F reste libre
<svg viewBox="0 0 310 228"><title>Une application injective de E = {a, b, c} vers F = {1, 2, 3, 4}</title><ellipse cx="70" cy="110" rx="42" ry="92" fill="none" stroke="#0f6e56" stroke-width="2.4"/><ellipse cx="240" cy="110" rx="42" ry="92" fill="none" stroke="#b45309" stroke-width="2.4"/><line x1="80" y1="60" x2="225.085" y2="87.0825" stroke="#0f172a" stroke-width="1.6"/><polygon points="225.1,87.1 217.6,82.1 216.3,89.0" fill="#0f172a"/><line x1="80" y1="110" x2="225.423" y2="173.986" stroke="#0f172a" stroke-width="1.6"/><polygon points="225.4,174.0 219.2,167.4 216.4,173.9" fill="#0f172a"/><line x1="80" y1="160" x2="226.045" y2="47.0587" stroke="#0f172a" stroke-width="1.6"/><polygon points="226.0,47.1 217.3,49.4 221.6,54.9" fill="#0f172a"/><circle cx="80" cy="60" r="3.5" fill="#0f6e56"/><text x="62" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">a</text><circle cx="80" cy="110" r="3.5" fill="#0f6e56"/><text x="62" y="114" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">b</text><circle cx="80" cy="160" r="3.5" fill="#0f6e56"/><text x="62" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">c</text><circle cx="230" cy="44" r="3.5" fill="#b45309"/><text x="248" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><circle cx="230" cy="88" r="3.5" fill="#b45309"/><text x="248" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><circle cx="230" cy="132" r="3.5" fill="#b45309"/><text x="248" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><circle cx="230" cy="176" r="3.5" fill="#b45309"/><text x="248" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="70" y="218" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="240" y="218" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text></svg>
:::

::: exemple Le code secret

1. L'ordre des chiffres compte et ils sont différents : c'est un arrangement de 4 parmi 7.
2. A₇⁴ = 7 × 6 × 5 × 4 = **840** codes.

:::

> ⚠️ Piège classique : répondre 7⁴ quand les chiffres doivent être différents. À chaque rang, il reste un chiffre de moins.

::: retenir
Aₙᵖ a p facteurs qui descendent à partir de n.
:::

::: verifie À toi : retrouver n
Trouve l'entier n ≥ 2 tel que Aₙ² = 72.

---

Aₙ² = n(n − 1) et 72 = 9 × 8, donc n = 9.
:::

## 🤝 Combinaisons

On forme un comité de 4 personnes, sans rôle, parmi 5 filles et 7 garçons.
L'ordre dans lequel on cite les membres change-t-il le comité ?

::: definition
Soit E un ensemble fini non vide de cardinal n et p un entier tel que 0 ≤ p ≤ n. Une **combinaison** de p éléments de E est une partie de E à p éléments. L'ordre ne compte pas et il n'y a pas de répétition.
:::

::: propriete
Le nombre de combinaisons de p éléments parmi n est noté Cₙᵖ :
Cₙᵖ = Aₙᵖ/p! = n!/((n − p)! p!)
En particulier Cₙ⁰ = 1, Cₙ¹ = n et Cₙⁿ = 1.
:::

Chaque partie à p éléments se range de p! façons : elle donne p! arrangements. D'où la division par p!.

| Choix de p objets parmi n                | Ordre   | Répétition | Nombre |
| ---------------------------------------- | ------- | ---------- | ------ |
| tirages successifs avec remise           | compte  | permise    | nᵖ     |
| tirages successifs sans remise           | compte  | interdite  | Aₙᵖ    |
| tirage simultané                         | ignoré  | interdite  | Cₙᵖ    |

::: exemple Le comité

1. Tous les comités : C₁₂⁴ = 495.
2. Exactement 2 filles : C₅² × C₇² = 10 × 21 = **210**.
3. Au moins une fille : on retire les comités sans fille, 495 − C₇⁴ = 495 − 35 = **460**.

:::

::: exemple Groupes sans nom, chemins

1. Partager A, B, C, D en deux groupes de 2 : avec un groupe 1 et un groupe 2, C₄² = 6 choix. Sans numéro, « AB puis CD » et « CD puis AB » sont le même partage. On divise par 2! : **3** partages.
2. Avec trois groupes de même taille, on diviserait par 3!, le nombre de façons de permuter les groupes.
3. Aller 3 fois à droite (D) et 2 fois en haut (H), c'est écrire un mot comme DHDDH. On choisit les 2 places des H parmi 5 : C₅² = **10** chemins.

:::

> ⚠️ Piège classique : pour « au moins une fille », choisir d'abord une fille puis 3 personnes parmi les 11 restantes. On trouve 825 comités, plus que les 495 possibles : les comités à plusieurs filles sont comptés plusieurs fois.

::: retenir
Ordre sans importance : Cₙᵖ. « Au moins un » : total moins « aucun ».
:::

::: verifie À toi : sans garçon, avec garçon
Avec les mêmes 5 filles et 7 garçons, combien de comités de 4 n'ont que des filles ? Combien ont au moins un garçon ?

---

Que des filles : C₅⁴ = 5. Au moins un garçon : 495 − 5 = 490.
:::

## 🔺 Symétrie, relation de Pascal

Un professeur veut envoyer 8 élèves sur 10 au musée.
Choisir les 8 qui partent ou les 2 qui restent : est-ce le même travail ?

::: propriete
Pour 0 ≤ p ≤ n : Cₙⁿ⁻ᵖ = Cₙᵖ.
Pour 1 ≤ p ≤ n − 1 : Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ.
:::

Pour la seconde relation, fixe un élément e de E. Les parties à p éléments qui contiennent e sont au nombre de Cₙ₋₁ᵖ⁻¹. Celles qui ne le contiennent pas sont au nombre de Cₙ₋₁ᵖ.

On range les Cₙᵖ en **triangle de Pascal** : la ligne n contient Cₙ⁰, Cₙ¹, …, Cₙⁿ.

::: figure Les nombres entourés 4 et 6 de la ligne n = 4 s'ajoutent pour donner le 10 encadré de la ligne n = 5
<svg viewBox="0 0 340 230"><title>Triangle de Pascal jusqu’à n = 6 : les deux 4 et 6 entourés donnent le 10 encadré</title><text x="24" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 0</text><text x="190" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 1</text><text x="170" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="210" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 2</text><text x="150" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="190" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="230" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 3</text><text x="130" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="170" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="210" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="250" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 4</text><text x="110" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="150" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="190" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="230" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="270" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 5</text><text x="90" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="130" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="170" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><text x="210" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><text x="250" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="290" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="24" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 6</text><text x="70" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="110" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="150" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><text x="190" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><text x="230" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><text x="270" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="310" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><circle cx="150" cy="152" r="11" fill="none" stroke="#0f6e56" stroke-width="1.8"/><circle cx="190" cy="152" r="11" fill="none" stroke="#0f6e56" stroke-width="1.8"/><rect x="158" y="168" width="24" height="23" fill="none" stroke="#b45309" stroke-width="1.8"/><text x="190" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">p augmente de gauche à droite</text></svg>
:::

::: exemple Deux calculs rapides

1. C₁₀⁸ = C₁₀² = (10 × 9)/2 = **45**.
2. C₇³ = C₆² + C₆³ = 15 + 20 = **35**.

:::

> ⚠️ Piège classique : ajouter deux nombres de la même ligne que le résultat. La relation de Pascal utilise deux voisins de la ligne **précédente**.

::: retenir
Chaque nombre intérieur du triangle est la somme des deux nombres placés au-dessus de lui.
:::

::: verifie À toi : la ligne suivante
La ligne n = 6 est 1, 6, 15, 20, 15, 6, 1. Écris la ligne n = 7.

---

1, 7, 21, 35, 35, 21, 7, 1.
:::

## ✨ Le binôme de Newton

Tu connais (a + b)² et tu peux développer (a + b)³.
Comment obtenir (a + b)⁶ sans multiplier six facteurs ?

::: propriete
**Binôme de Newton** (admis). Soit a et b deux réels et n un entier naturel non nul :
(a + b)ⁿ = Cₙ⁰aⁿ + Cₙ¹aⁿ⁻¹b + Cₙ²aⁿ⁻²b² + … + Cₙⁿbⁿ
:::

Les coefficients se lisent sur la ligne n du triangle de Pascal. Les puissances de a descendent, celles de b montent, et leur somme vaut toujours n.
Avec la ligne 6 : (a + b)⁶ = a⁶ + 6a⁵b + 15a⁴b² + 20a³b³ + 15a²b⁴ + 6ab⁵ + b⁶.

::: exemple Développer (x − 2)⁴

1. Ici a = x, b = −2, et la ligne 4 est 1, 4, 6, 4, 1.
2. x⁴ + 4x³(−2) + 6x²(−2)² + 4x(−2)³ + (−2)⁴.
3. On obtient **x⁴ − 8x³ + 24x² − 32x + 16**.

:::

> ⚠️ Piège classique : écrire 3x² pour (3x)². La puissance porte sur le terme entier : (3x)² = 9x². Il en va de même pour le signe.

::: retenir
Terme général : Cₙᵏ aⁿ⁻ᵏ bᵏ, pour k allant de 0 à n.
:::

::: verifie À toi : un développement
Développe (1 + x)⁵.

---

1 + 5x + 10x² + 10x³ + 5x⁴ + x⁵.
:::

## ➕ Sommes de coefficients et parties d'un ensemble

Une pizzeria propose plusieurs garnitures, et chacune peut être prise ou non.
Combien de pizzas différentes cela fait-il ?

::: propriete
Un ensemble E de cardinal n possède 2ⁿ parties, ∅ et E compris :
Cₙ⁰ + Cₙ¹ + … + Cₙⁿ = 2ⁿ
:::

C'est le binôme avec a = 1 et b = 1. À gauche, on compte les parties par taille. En choisissant d'autres valeurs de a et b, on obtient d'autres sommes.

::: exemple Deux autres sommes

1. Avec a = 1, b = −1 et n non nul : Cₙ⁰ − Cₙ¹ + Cₙ² − … = 0. Les parties de taille paire sont donc aussi nombreuses que celles de taille impaire : 2ⁿ⁻¹ de chaque.
2. On pose f(x) = (1 + x)ⁿ avec n ≥ 2. La dérivée est f′(x) = n(1 + x)ⁿ⁻¹.
3. En dérivant terme à terme : f′(x) = Cₙ¹ + 2Cₙ²x + … + nCₙⁿxⁿ⁻¹.
4. Pour x = 1 : Cₙ¹ + 2Cₙ² + … + nCₙⁿ = **n × 2ⁿ⁻¹**.

:::

> ⚠️ Piège classique : oublier le terme Cₙ⁰ = 1. La somme Cₙ¹ + Cₙ² + … + Cₙⁿ vaut 2ⁿ − 1, et non 2ⁿ.

::: retenir
2ⁿ parties en tout. Pour une somme de coefficients, essaie une valeur de x dans (1 + x)ⁿ ou dans sa dérivée.
:::

::: verifie À toi : retrouver le cardinal
Un ensemble a 128 parties. Quel est son cardinal, et combien a-t-il de parties à 2 éléments ?

---

2⁷ = 128, donc le cardinal est 7. Il y a C₇² = 21 parties à 2 éléments.
:::
