# ⚔️ L'arithmétique — PGCD, dénombrement et règles de divisibilité

> 💡 «Avant de calculer, regarde le nombre : il te dit déjà presque tout.»

Ce chapitre fait des mathématiques avec des algorithmes : diviseurs et multiples communs, nombres premiers, comptage de choix et règles de divisibilité. Huit notions, écrites en algorithme et en Python ; la récursivité du chapitre 2 est supposée connue. En Python, le quotient entier s'écrit `//` (Div) et le reste `%` (Mod).

## 🧮 Le PGCD par différences

Un couloir de 22 dm sur 6 dm doit être couvert de dalles carrées entières, les plus grandes possible. Leur côté divise 22 et 6.
Comment trouver le plus grand ?

::: definition
Le **PGCD** de deux entiers strictement positifs a et b est leur **P**lus **G**rand **C**ommun **D**iviseur. **Méthode des différences** : tant que a ≠ b, on remplace le plus grand des deux par leur différence. La valeur commune finale est le PGCD.
:::

Un diviseur commun de a et b divise aussi leur différence : le PGCD ne change donc pas d'une ligne à l'autre.

::: exemple Dérouler sur 22 et 6

1. 22 > 6 : on retranche 6, d'où (16, 6), (10, 6), (4, 6).
2. 6 > 4 : on obtient (4, 2), puis (2, 2). Le PGCD vaut 2.

:::

```
Fonction PGCD (a, b : Entier) : Entier
DEBUT
    Tant que a ≠ b Faire
        Si a > b Alors
            a ← a - b
        Sinon
            b ← b - a
        FinSi
    Fin Tant que
    Retourner a
FIN
```

```python
def PGCD(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a
```

En récursif, le cas particulier est a = b :

```
Fonction PGCD_Rec (a, b : Entier) : Entier
DEBUT
    Si a = b Alors
        Retourner a
    Sinon Si a > b Alors
        Retourner PGCD_Rec (a - b, b)
    Sinon
        Retourner PGCD_Rec (a, b - a)
    FinSi
FIN
```

::: piege
**Erreur : retrancher toujours b de a, sans comparer.** Pour a = 6 et b = 22, a devient −16, puis −38 : la boucle ne s'arrête jamais. On retranche le plus petit du plus grand. La méthode exige aussi a et b non nuls : avec b = 0, a ne change plus.
:::

::: verifie À toi : les différences
Donne la suite des couples pour (18, 12).

---

(18, 12), (6, 12), (6, 6) : le PGCD vaut 6.
:::

::: retenir
Différences : tant que a ≠ b, le plus grand perd le plus petit.
:::

## ➗ Le PGCD par l'algorithme d'Euclide

Pour 1 000 et 3, on retranche 3 des centaines de fois.
Comment faire toutes ces soustractions d'un coup ?

::: definition
**Algorithme d'Euclide** : PGCD (a, b) = PGCD (b, a Mod b), et PGCD (a, 0) = a.
:::

::: exemple Dérouler Euclide sur 22 et 6

1. 22 Mod 6 = 4 : le couple devient (6, 4), car 22 = 3 × 6 + 4.
2. 6 Mod 4 = 2 : le couple devient (4, 2).
3. 4 Mod 2 = 0 : le couple devient (2, 0).
4. b = 0 : le PGCD est a = 2. Trois divisions au lieu de cinq soustractions.

:::

```
Fonction Euclide (a, b : Entier) : Entier
DEBUT
    Tant que b ≠ 0 Faire
        r ← a Mod b
        a ← b
        b ← r
    Fin Tant que
    Retourner a
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| r     | Entier      |

```python
def Euclide(a, b):
    while b != 0:
        r = a % b
        a = b
        b = r
    return a
```

`r` garde le reste avant de changer `a`. En récursif :

```
Fonction Euclide_Rec (a, b : Entier) : Entier
DEBUT
    Si b = 0 Alors
        Retourner a
    Sinon
        Retourner Euclide_Rec (b, a Mod b)
    FinSi
FIN
```

::: verifie À toi : Euclide
Calcule PGCD (45, 12) avec Euclide.

---

(12, 9), puis (9, 3), puis (3, 0) : le PGCD vaut 3.
:::

::: retenir
Euclide : (a, b) devient (b, a Mod b) jusqu'à b = 0 ; le résultat est a.
:::

## 🔗 Le PPCM

Deux bus partent ensemble à 8 h. L'un repart toutes les 12 minutes, l'autre toutes les 18.
Quand repartiront-ils ensemble ?

::: definition
Le **PPCM** de a et b est leur **P**lus **P**etit **C**ommun **M**ultiple strictement positif.
$$ PPCM (a, b) = (a × b) Div PGCD (a, b) $$
:::

::: exemple Les deux bus

1. Multiples de 12 : 12, 24, 36… ; multiples de 18 : 18, 36… Le premier commun est 36.
2. Par la formule : PGCD (12, 18) = 6, puis 12 × 18 Div 6 = 216 Div 6 = 36.
3. Les bus repartent ensemble à 8 h 36.

:::

```
Fonction PPCM (a, b : Entier) : Entier
DEBUT
    Retourner (a * b) Div Euclide (a, b)
FIN
```

```python
def PPCM(a, b):
    return a * b // Euclide(a, b)
```

::: piege
**Erreur : prendre a × b pour le PPCM.** 12 × 18 = 216 est bien un multiple commun, mais pas le plus petit. Autre erreur en Python : `a * b / Euclide(a, b)` rend le réel 36.0. Le quotient entier s'écrit `//`.
:::

::: propriete
Le PPCM est au moins égal au plus grand des deux nombres. Si b divise a, le PPCM vaut a et le PGCD vaut b.
Si le PGCD vaut 1, on dit que a et b sont **premiers entre eux** : leur PPCM vaut a × b.
:::

::: verifie À toi : un PPCM
Calcule le PPCM de 8 et 20.

---

PGCD (8, 20) = 4, donc PPCM = 8 × 20 Div 4 = 40.
:::

::: retenir
PPCM = (a × b) Div PGCD.
:::

## 🔎 Les nombres premiers

12 carreaux forment 1 × 12, 2 × 6 ou 3 × 4 ; 13 carreaux, seulement 1 × 13.
Qu'a 13 de particulier ?

::: definition
Un entier n ≥ 2 est **premier** s'il a exactement deux diviseurs : 1 et lui-même. Il suffit de chercher d tant que d × d ≤ n : si n = d × q avec d ≤ q, alors d × d ≤ n.
:::

::: exemple Tester 37

1. Les restes par 2, 3, 4, 5 et 6 sont 1, 1, 1, 2 et 1 : aucun diviseur.
2. d = 7 : 7 × 7 = 49 dépasse 37, donc 37 est premier.

:::

```
Fonction Premier (n : Entier) : Booléen
DEBUT
    Si n < 2 Alors
        Retourner Faux
    FinSi
    d ← 2
    Tant que (d * d ≤ n) Et (n Mod d ≠ 0) Faire
        d ← d + 1
    Fin Tant que
    Retourner d * d > n
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| d     | Entier      |

```python
def Premier(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n and n % d != 0:
        d = d + 1
    return d * d > n
```

::: piege
**Erreur : croire que 1 est premier, ou que tout nombre impair l'est.** 1 n'a qu'un seul diviseur. 9 est impair et vaut 3 × 3. Et 2 est le seul nombre premier pair.
:::

::: verifie À toi : premier ou non ?
Teste 49.

---

Pour d = 7, 49 Mod 7 = 0 : 49 n'est pas premier. D'où d × d ≤ n, avec l'égalité.
:::

::: retenir
Premier : deux diviseurs exactement ; on cherche d tant que d × d ≤ n.
:::

## 🧱 La décomposition en facteurs premiers

60 vaut 6 × 10, mais 6 et 10 se découpent encore.
Jusqu'où peut-on découper un nombre ?

::: definition
**Décomposer** un entier n ≥ 2, c'est l'écrire comme un produit de nombres premiers : 60 = 2² × 3 × 5. L'**exposant** compte les répétitions d'un facteur.
:::

```
Procédure Decomposer (n : Entier)
DEBUT
    d ← 2
    Tant que n > 1 Faire
        Tant que n Mod d = 0 Faire
            Ecrire (d, " ")
            n ← n Div d
        Fin Tant que
        d ← d + 1
    Fin Tant que
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| d     | Entier      |

```python
def Decomposer(n):
    d = 2
    while n > 1:
        while n % d == 0:
            print(d, end=" ")
            n = n // d
        d = d + 1
```

::: exemple Dérouler sur 60

1. d = 2 : on note 2 (n = 30), puis encore 2 (n = 15).
2. d = 3 : on note 3 (n = 5). Puis d = 4, et d = 5 : on note 5 (n = 1).

:::

::: propriete
Avec les décompositions, le **PGCD** garde les facteurs **communs**, avec le plus petit exposant. Le **PPCM** garde **tous** les facteurs, avec le plus grand exposant. Exemple : 60 = 2² × 3 × 5 et 18 = 2 × 3² : PGCD = 2 × 3 = 6 ; PPCM = 2² × 3² × 5 = 180.
:::

::: verifie À toi : décomposer
Décompose 84.

---

84 = 2 × 2 × 3 × 7, soit 2² × 3 × 7.
:::

::: retenir
On divise par d tant que c'est possible, puis on passe à d + 1, jusqu'à n = 1.
:::

## 🎖️ Les arrangements Aₙᵖ

Un club de 5 élèves désigne un président, un secrétaire et un trésorier, tous différents.
Combien de listes différentes peut-il former ?

::: definition
Un **arrangement** de p éléments parmi n est une liste **ordonnée** de p éléments **différents**, avec 1 ≤ p ≤ n.
$$ Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n! / (n − p)! $$
:::

::: exemple Le club

1. 5 choix de président, puis 4 de secrétaire, puis 3 de trésorier.
2. Donc A₅³ = 5 × 4 × 3 = 60 : exactement p = 3 facteurs.

:::

```
Fonction Arrange (n, p : Entier) : Entier
DEBUT
    ar ← 1
    Pour i de n à n - p + 1 [Pas = -1] Faire
        ar ← ar * i
    Fin Pour
    Retourner ar
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i, ar | Entier      |

```python
def Arrange(n, p):
    ar = 1
    for i in range(n, n - p, -1):
        ar = ar * i
    return ar
```

`range` exclut sa borne de fin : on écrit `n - p` pour s'arrêter à n − p + 1.

::: propriete
Aₙ¹ = n. Aₙⁿ = n! : c'est le nombre de façons de ranger n objets différents, par exemple les anagrammes d'un mot sans lettre répétée.
:::

::: verifie À toi : un arrangement
Combien de façons de classer 1er et 2e parmi 6 coureurs ?

---

L'ordre compte : A₆² = 6 × 5 = 30.
:::

::: retenir
Aₙᵖ : l'ordre compte ; p facteurs décroissants à partir de n.
:::

## 🤝 Les combinaisons Cₙᵖ

Dans le même club de 5 élèves, on forme maintenant une équipe de 3, sans postes.
Combien d'équipes différentes sont possibles ?

::: definition
Une **combinaison** de p éléments parmi n est un groupe de p éléments **sans ordre**, avec 0 ≤ p ≤ n.
$$ Cₙᵖ = Aₙᵖ / p! = n! / (p! × (n − p)!) $$
:::

Les 60 listes comptent chaque équipe 3! = 6 fois : C₅³ = 60 Div 6 = 10. En Python, `Arrange(n, p) // Fact(p)` donne ce calcul, où `Fact(p)` rend p!.

On peut aussi compter sans multiplier. Isolons une élève, Sana. Une équipe se passe d'elle (p élèves parmi n − 1) ou la contient (p − 1 parmi n − 1).

```
Fonction Comb (n, p : Entier) : Entier
DEBUT
    Si (p = 0) Ou (p = n) Alors
        Retourner 1
    Sinon
        Retourner Comb (n - 1, p) + Comb (n - 1, p - 1)
    FinSi
FIN
```

```python
def Comb(n, p):
    if p == 0 or p == n:
        return 1
    else:
        return Comb(n - 1, p) + Comb(n - 1, p - 1)
```

C'est la relation du triangle de Pascal, vue au chapitre 04.

::: exemple Évaluer C₄² par la relation

1. C₄² = C₃² + C₃¹, car p n'est ni 0 ni 4.
2. C₃² = C₂² + C₂¹ = 1 + 2 = 3.
3. C₃¹ = C₂¹ + C₂⁰ = 2 + 1 = 3.
4. C₄² = 3 + 3 = 6.

:::

::: piege
**Erreur : ne tester que p = 0.** L'appel `Comb(n - 1, p)` garde p et fait baisser n. On arrive à n = p puis en dessous, sans fin. Il faut les deux cas : p = 0 et p = n.
:::

::: verifie À toi : arrangement ou combinaison ?
Combien de comités de 2 personnes parmi 6 ?

---

L'ordre ne compte pas : C₆² = 30 Div 2 = 15.
:::

::: retenir
Cₙᵖ : pas d'ordre ; Aₙᵖ / p!, ou Cₙ₋₁ᵖ + Cₙ₋₁ᵖ⁻¹ avec 1 pour p = 0 et p = n.
:::

## ✂️ Les règles de divisibilité

Tu as 4 725 dinars à partager.
Comment savoir, sans diviser, si 3 parts égales sont possibles ?

::: definition
n est **divisible** par m si n Mod m = 0.
:::

| diviseur   | ce que l'on regarde                           | condition                      |
| ---------- | --------------------------------------------- | ------------------------------ |
| 2, 5 et 10 | chiffre des unités                            | 2 : pair ; 5 : 0 ou 5 ; 10 : 0 |
| 4 et 25    | nombre des deux derniers chiffres (n Mod 100) | multiple de 4, ou de 25        |
| 3 et 9     | somme de tous les chiffres                    | multiple de 3, ou de 9         |

::: exemple Tester 4 725

1. La somme des chiffres vaut 18 : multiple de 3 et de 9.
2. Les deux derniers chiffres font 25 : divisible par 25, pas par 4.

:::

Le nombre est donné en chaîne `ch` : on additionne ses chiffres.

```
Fonction Div_3 (ch : Chaîne de caractères) : Booléen
DEBUT
    s ← 0
    Pour i de 0 à Long (ch) - 1 Faire
        s ← s + Valeur (ch[i])
    Fin Pour
    Retourner s Mod 3 = 0
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i, s  | Entier      |

```python
def Div_3(ch):
    s = 0
    for i in range(len(ch)):
        s = s + int(ch[i])
    return s % 3 == 0
```

Pour un **chiffre inconnu** u, on essaie les dix valeurs de 0 à 9. Pour les nombres 571u divisibles par 4, ce code affiche 5712 et 5716 :

```
Pour u de 0 à 9 Faire
    Si (5710 + u) Mod 4 = 0 Alors
        Ecrire (5710 + u)
    FinSi
Fin Pour
```

```python
for u in range(10):
    if (5710 + u) % 4 == 0:
        print(5710 + u)
```

::: piege
**Erreur : juger 3 ou 4 sur le seul dernier chiffre.** 4 725 finit par 5 et se divise par 3. 3 114 finit par 4, mais 14 n'est pas un multiple de 4.
:::

::: verifie À toi : 3 et 9
2 586 est-il divisible par 3 ? par 9 ?

---

La somme vaut 21 : divisible par 3, pas par 9.
:::

::: retenir
Unités pour 2, 5 et 10 ; deux derniers chiffres pour 4 et 25 ; somme des chiffres pour 3 et 9.
:::

> 🏆 Porte franchie ! Tu sais chercher un PGCD et un PPCM, reconnaître un nombre premier, décomposer, compter des choix et lire la divisibilité. Prochaine arène : les bases de numération.
