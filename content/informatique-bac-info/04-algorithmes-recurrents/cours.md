# ⚔️ Les algorithmes récurrents — chaque résultat s'appuie sur les précédents

> 💡 «Une suite se construit pas à pas : pour écrire le terme suivant, il suffit de relire ceux qui le précèdent.»

Additionner des cases, bâtir une chaîne, remplir un triangle, calculer les termes d'une suite : tous ces traitements réutilisent ce qu'ils viennent de produire. Huit notions : le cumul, Thue-Morse, le triangle de Pascal (itératif puis récursif), Fibonacci, le nombre d'or, les suites convergentes et la taille d'une case entière. Les indices des tableaux et des chaînes commencent à 0.

## 🔗 Récurrence, ordre et cumul

Pour additionner les cases d'une matrice, on garde un total et on lui ajoute chaque case.
Comment classer les calculs qui réutilisent des résultats déjà obtenus ?

::: definition
Un traitement est **récurrent d'ordre p** quand chaque résultat peut dépendre des p résultats précédents.
Un **cumul** range le total courant dans une variable, initialisée avant la boucle.
:::

```
Fonction Somme_Mat (M : Mat, n : Entier) : Entier
DEBUT
    S ← 0
    Pour i de 0 à n - 1 Faire
        Pour j de 0 à n - 1 Faire
            S ← S + M[i, j]
        Fin Pour
    Fin Pour
    Retourner S
FIN
```

Nouveau type : Mat = Tableau de 20 lignes * 20 colonnes Entier.

| Objet | Type/Nature |
| ----- | ----------- |
| S     | Entier      |
| i, j  | Entier      |

```python
def Somme_Mat(M, n):
    S = 0
    for i in range(n):
        for j in range(n):
            S = S + M[i, j]
    return S
```

::: exemple Suivre le cumul sur M = [[1, 2], [3, 4]]

1. Avant toute case, S = 0.
2. Ligne 0 : S vaut 1, puis 1 + 2 = 3.
3. Ligne 1 : S vaut 6, puis 10. Chaque S ne dépend que de l'ancien S : ordre 1.

:::

::: piege
**Erreur : lire l'ordre dans le nombre de boucles.** Deux boucles imbriquées ne font pas un ordre 2 : ici S ne dépend que de l'ancien S, donc l'ordre est 1. Une constante ne compte pas non plus : S ← S + 5 est d'ordre 1.
:::

::: verifie À toi : trouver l'ordre
Donner l'ordre de P(n) = P(n−1) × n, puis de Q(n) = 3 × Q(n−1) − Q(n−2).

---

P(n) ne dépend que de P(n−1) : ordre 1. Q(n) a besoin de Q(n−1) et de Q(n−2) : ordre 2.
:::

::: retenir
L'ordre est le nombre de résultats précédents nécessaires, pas le nombre de boucles.
:::

## 🔤 La suite de Thue-Morse : récurrence sur les chaînes

On part de `0`, puis chaque `0` devient `01` et chaque `1` devient `10`.
Comment passer d'un terme au suivant ?

::: definition
**Suite de Thue-Morse** : U0 est `0` ou `1`, et U(n) s'obtient par substitution dans U(n−1) (ordre 1). Pour obtenir U(n), on part de U0 et l'on répète n fois ch ← Suivant(ch).
:::

```
Fonction Suivant (ch : Chaîne de caractères) : Chaîne de caractères
DEBUT
    r ← ""
    Pour j de 0 à Long(ch) - 1 Faire
        Si ch[j] = "0" Alors
            r ← r + "01"
        Sinon
            r ← r + "10"
        FinSi
    Fin Pour
    Retourner r
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| r     | Chaîne      |
| j     | Entier      |

```python
def Suivant(ch):
    r = ""
    for j in range(len(ch)):
        if ch[j] == "0":
            r = r + "01"
        else:
            r = r + "10"
    return r
```

::: exemple Passer de U1 à U2

1. j = 0 : ch = `01` et ch[0] est `0`, donc r reçoit `01`.
2. j = 1 : ch[1] est `1`, donc r devient `0110`, soit U2.

:::

En Python, ch[j] = "01" est refusé : une chaîne ne se modifie pas, on en construit une nouvelle avec `+`.

::: verifie À toi : compter les 1
Depuis `0`, U3 = `01101001`. Combien de `1` contient-il ?

---

Les `1` sont aux indices 1, 2, 4 et 7 : il y en a 4.
:::

::: retenir
Chaque caractère en donne deux : la longueur double, donc U(n) a 2ⁿ caractères.
:::

## 🔺 Le triangle de Pascal : version itérative

`1` / `1 1` / `1 2 1` / `1 3 3 1` : chaque ligne se déduit de la précédente.
Comment remplir une matrice avec les n premières lignes ?

::: definition
La ligne d'indice i a i + 1 valeurs. Les bords (j = 0 et j = i) valent 1. Ailleurs, `M[i, j] = M[i-1, j] + M[i-1, j-1]` (ordre 2).
:::

```
Procédure Remplir_Mat (@M : Mat, n : Entier)
DEBUT
    Pour i de 0 à n - 1 Faire
        M[i, 0] ← 1
        M[i, i] ← 1
        Pour j de 1 à i - 1 Faire
            M[i, j] ← M[i-1, j] + M[i-1, j-1]
        Fin Pour
    Fin Pour
FIN
```

En Python, la matrice se crée par `M = array([[int()] * 20] * 20)`.

| Objet | Type/Nature |
| ----- | ----------- |
| i, j  | Entier      |

M et n, écrits dans l'en-tête, sont des **paramètres formels**. Dans l'appel Remplir_Mat (A, 6), A et 6 sont des **paramètres effectifs** : ils correspondent à M et à n par leur position.

```python
def Remplir_Mat(M, n):
    for i in range(n):
        M[i, 0] = 1
        M[i, i] = 1
        for j in range(1, i):
            M[i, j] = M[i - 1, j] + M[i - 1, j - 1]
```

::: exemple Construire la ligne d'indice 4 à partir de 1 3 3 1

1. Les bords : M[4, 0] = 1 et M[4, 4] = 1.
2. M[4, 1] = 3 + 1 = 4, M[4, 2] = 3 + 3 = 6 et M[4, 3] = 1 + 3 = 4 : la ligne est 1 4 6 4 1.

:::

::: piege
**Erreur : prendre la case du dessus à droite.** M[3, 1] + M[3, 2] donne 6 au lieu de 4. La voisine est celle de **gauche**, colonne j − 1.
:::

::: verifie À toi : la ligne suivante
Calculer la ligne d'indice 5.

---

1 5 10 10 5 1.
:::

::: retenir
Bords à 1 ; chaque case intérieure = case du dessus + sa voisine de gauche.
:::

## 🪜 Le triangle de Pascal : version récursive

La case (4, 2) est la somme de deux cases de la ligne 3, calculées de la même façon.
Comment obtenir une case sans matrice ?

::: definition
`Val_Triangle (i, j)` rend la case de la ligne i et de la colonne j.
**Cas particulier** : j = 0 ou j = i, la valeur est 1.
**Cas général** : deux appels sur la ligne i − 1.
:::

```
Fonction Val_Triangle (i, j : Entier) : Entier
DEBUT
    Si j = 0 Ou j = i Alors
        Retourner 1
    Sinon
        Retourner Val_Triangle(i-1, j) + Val_Triangle(i-1, j-1)
    FinSi
FIN
```

```python
def Val_Triangle(i, j):
    if j == 0 or j == i:
        return 1
    else:
        return Val_Triangle(i - 1, j) + Val_Triangle(i - 1, j - 1)
```

::: exemple Calculer Val_Triangle (4, 2)

1. (4, 2) = (3, 2) + (3, 1).
2. (3, 2) = (2, 2) + (2, 1) = 1 + 2 = 3.
3. De même (3, 1) = 3, donc (4, 2) = 6.

:::

::: piege
**Erreur : n'écrire qu'un seul cas d'arrêt.** Avec le seul test j = 0, l'appel (1, 1) lance (0, 1), puis (−1, 1)… Python s'arrête avec `RecursionError`.
:::

::: propriete
La fonction s'arrête pour 0 ≤ j ≤ i. Hors du triangle, comme en (2, 3), aucun bord n'est atteint.
:::

::: verifie À toi : compter les appels
Combien d'appels lance `Val_Triangle (3, 1)`, le premier compris ?

---

(3, 1) appelle (2, 1) et (2, 0) ; (2, 1) appelle (1, 1) et (1, 0) : 5 appels.
:::

::: retenir
Deux cas particuliers (les bords) et un cas général à deux appels.
:::

## 🐇 La suite de Fibonacci en trois versions

Le nombre de couples de lapins suit 1, 1, 2, 3, 5, 8, 13…
Comment calculer le n-ième terme ?

::: definition
**Fibonacci** : U1 = U2 = 1 et U(n) = U(n−1) + U(n−2), d'ordre 2.
:::

Avec deux variables u1 et u2, les deux derniers termes :

```
Fonction Fibo_It1 (n : Entier) : Entier
DEBUT
    u1 ← 1
    u2 ← 1
    Pour i de 3 à n Faire
        F ← u1 + u2
        u1 ← u2
        u2 ← F
    Fin Pour
    Retourner u2
FIN
```

| Objet        | Type/Nature |
| ------------ | ----------- |
| u1, u2, F, i | Entier      |

```python
def Fibo_It1(n):
    u1 = 1
    u2 = 1
    for i in range(3, n + 1):
        F = u1 + u2
        u1 = u2
        u2 = F
    return u2
```

Version Fibo_It2, avec un tableau `T = array([1] * n)` : la case T[i] reçoit T[i - 1] + T[i - 2] pour i de 2 à n − 1. Version récursive :

```
Fonction Fibo_Rec (n : Entier) : Entier
DEBUT
    Si n ≤ 2 Alors
        Retourner 1
    Sinon
        Retourner Fibo_Rec(n-1) + Fibo_Rec(n-2)
    FinSi
FIN
```

::: exemple Suivre Fibo_It1 (5)

1. i = 3 : F = 2, puis u1 = 1 et u2 = 2.
2. i = 4 : F = 3, puis u1 = 2 et u2 = 3.
3. i = 5 : F = 5, puis u1 = 3 et u2 = 5.

:::

::: piege
**Erreur : compter n passes.** `range(3, n + 1)` en fait n − 2 : deux termes sont déjà posés. `range(3, n)` oublie la dernière.
:::

::: verifie À toi : un terme
Que rend `Fibo_Rec (7)` ?

---

13.

:::

::: retenir
Deux variables, un tableau ou la récursivité donnent le même terme.
:::

## 🌟 Le nombre d'or

Dans 1, 1, 2, 3, 5, 8, 13…, on divise chaque terme par le précédent.
Vers quoi vont les quotients, et quand s'arrêter ?

::: definition
Le quotient V(n) = U(n+1) / U(n) tend vers le **nombre d'or** (1 + √5) / 2 ≈ 1,618, solution positive de x² − x − 1 = 0. On s'arrête à la **précision e** dès que |V(n) − V(n−1)| < e : on compare deux quotients consécutifs.
:::

```
Fonction Nombre_Or (e : Réel) : Réel
DEBUT
    u1 ← 1
    u2 ← 1
    v ← u2 / u1
    Répéter
        w ← u1 + u2
        u1 ← u2
        u2 ← w
        ancien ← v
        v ← u2 / u1
    Jusqu'à Abs(v - ancien) < e
    Retourner v
FIN
```

| Objet     | Type/Nature |
| --------- | ----------- |
| u1, u2, w | Entier      |
| v, ancien | Réel        |

`Répéter … Jusqu'à` s'écrit avec `while` et la condition **contraire** : on continue tant que l'écart est ≥ e. La valeur de départ de `ancien` fait entrer dans la boucle.

```python
def Nombre_Or(e):
    u1 = 1
    u2 = 1
    v = u2 / u1
    ancien = v + 2 * e
    while abs(v - ancien) >= e:
        w = u1 + u2
        u1 = u2
        u2 = w
        ancien = v
        v = u2 / u1
    return v
```

::: exemple Suivre la précision e = 0,1

1. Départ : v = 1. Puis v = 2 (écart 1), 1,5 (écart 0,5), 1,6667 (écart 0,167).
2. Ensuite v = 1,6 : l'écart 0,067 est inférieur à 0,1.
3. La fonction rend 1,6.

:::

::: piege
**Erreur : inverser le rapport.** U(n) / U(n+1) tend vers 0,618. C'est le terme suivant divisé par le courant qui tend vers 1,618.
:::

::: verifie À toi : un quotient
Calculer V(8) à 10⁻⁴ près.

---

34 / 21 ≈ 1,6190.
:::

::: retenir
U(n+1) / U(n) tend vers 1,618 ; on s'arrête quand deux quotients sont à moins de e.
:::

## 🎯 Suites convergentes et condition d'arrêt

Pour calculer √N, la suite de Héron part de U0 = N / 2 et répète U(n+1) = (U(n) + N / U(n)) / 2.
Quand s'arrêter ?

::: definition
Une suite **converge** quand ses termes se rapprochent d'une limite. On continue **tant que** l'écart entre deux termes consécutifs dépasse la précision e. Une suite qui ne converge pas se calcule sur un nombre de termes donné. `Racine` suppose N ≥ 1.
:::

```
Fonction Racine (N : Entier) : Réel
DEBUT
    U ← N / 2
    V ← (U + N / U) / 2
    Tant que Abs(V - U) > 0.000001 Faire
        U ← V
        V ← (U + N / U) / 2
    Fin Tant que
    Retourner V
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| U, V  | Réel        |

```python
def Racine(N):
    U = N / 2
    V = (U + N / U) / 2
    while abs(V - U) > 0.000001:
        U = V
        V = (U + N / U) / 2
    return V
```

::: exemple Racine de 2

1. U0 = 1, U1 = 1,5 et U2 ≈ 1,416667.
2. L'écart passe sous 10⁻⁶ au terme U5 : le résultat est ≈ 1,414214.

:::

::: piege
**Erreur : oublier la valeur absolue.** Avec `while V - U > 0.000001`, l'écart U2 − U1 est négatif et la boucle s'arrête trop tôt.
:::

::: verifie À toi : deux termes
Pour N = 9, calculer U0 et U1.

---

U0 = 4,5 et U1 = (4,5 + 2) / 2 = 3,25.
:::

::: retenir
On calcule jusqu'à ce que deux termes diffèrent de moins de e, avec une valeur absolue.
:::

## 💥 Débordement : une case de tableau a une taille

Ce n'est pas une notion à réciter : c'est un piège de Python à connaître pour l'épreuve pratique.
Un entier Python peut être aussi grand que l'on veut. Une case d'un tableau numpy, non.
Que se passe-t-il quand une suite grandit trop ?

::: definition
Une case entière numpy occupe **64 bits** : au plus 9223372036854775807, soit environ 9,2 × 10¹⁸ (et autant en négatif). Avec un ancien numpy sous Windows, elle n'a que 32 bits : la limite est alors 2147483647.
Un **débordement** a lieu quand un calcul sur des cases dépasse cette limite : le résultat est faux, avec un simple avertissement (`RuntimeWarning`).
:::

```python
from numpy import array

T = array([int()] * 22)
T[0] = 1
for i in range(1, 22):
    T[i] = T[i - 1] * i
print(T[20])
print(T[21])
```

::: exemple Lire l'affichage

1. T[i] reçoit i factorielle.
2. T[20] = 2432902008176640000 est juste.
3. T[21] affiche −4249290049419214848 : 21 factorielle dépasse la limite.

:::

::: piege
**Erreur : croire juste un nombre parce qu'il s'affiche.** Un résultat négatif pour un produit de positifs signale un débordement. Mais un résultat positif peut être faux aussi : c'est l'avertissement qu'il faut lire.
:::

::: propriete
Avant de calculer T[i - 1] * i, avec des valeurs positives, on peut tester `T[i - 1] <= Limite // i`, où Limite = 9223372036854775807.
Ranger directement dans une case un entier trop grand, comme 10 ** 19, arrête le programme avec `OverflowError`.
:::

::: verifie À toi : case ou variable ?
On part de F = 1, une variable ordinaire. F = F * i pour i de 1 à 21 donne-t-il un résultat juste ?

---

Oui : F ne contient que des entiers Python, sans borne. Mais une valeur lue dans une case garde la limite de 64 bits : après F = T[20], le calcul F * 21 déborde. On écrit F = int(T[20]).
:::

::: retenir
Une case entière numpy tient sur 64 bits : au-delà, le résultat est faux sans que le programme s'arrête.
:::

> 🗡️ Devant une suite, pose trois questions : de quels résultats précédents dépend-elle, comment démarre-t-elle, et quand s'arrête-t-on ?

> 🏆 Porte franchie ! Tu sais lire, écrire et arrêter un algorithme récurrent. Prochaine arène : les algorithmes d'arithmétique.
