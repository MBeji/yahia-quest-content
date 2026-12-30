# ⚔️ Les bases de numération — un même nombre, plusieurs écritures

> 💡 «Un nombre ne change pas quand on le réécrit dans une autre base : seule son écriture change.»

Un ordinateur compte avec deux chiffres, un humain avec dix. Ce chapitre apprend à lire un nombre dans une base et à passer d'une base à une autre, en algorithme puis en Python. Le chemin : les chiffres d'une base, les conversions par puissances et par divisions, puis les raccourcis entre les bases 2, 8 et 16. Le calcul de `Div` (`//` en Python) et de `Mod` (`%`) est supposé connu. En Python, les chaînes se numérotent à partir de 0.

## 🔢 Les systèmes de numération : base et chiffres

L'écriture 1011 se lit-elle « mille onze » ? En binaire, elle désigne le nombre onze.
Quels chiffres a-t-on le droit d'écrire dans une base donnée ?

::: definition
Un **système de numération** est une méthode de comptage fondée sur une **base** N, entier au moins égal à 2. Il a exactement N **chiffres**, de 0 à N − 1. On note la base en indice : (1011)₂. Au-delà de 9, les chiffres sont des lettres : A, B, C, D, E, F valent 10, 11, 12, 13, 14, 15.
:::

| base | nom         | chiffres     |
| ---- | ----------- | ------------ |
| 2    | binaire     | 0 et 1       |
| 8    | octal       | 0 à 7        |
| 10   | décimal     | 0 à 9        |
| 16   | hexadécimal | 0 à 9, A à F |

::: exemple Quelles bases acceptent l'écriture 4075 ?

1. Le plus grand chiffre de 4075 est 7.
2. Il faut N − 1 ≥ 7, donc N ≥ 8.
3. Les bases 8, 10 et 16 conviennent ; la base 2 non.

:::

::: piege
**Erreur : lire 1011 comme du décimal.** (1011)₂ vaut onze. La base fait partie de l'écriture.
:::

::: verifie À toi : la plus petite base
Quelle est la plus petite base dans laquelle on peut écrire 1C ?

---

C vaut 12, donc N − 1 ≥ 12 : la plus petite base est 13.
:::

::: retenir
Base N : les chiffres vont de 0 à N − 1 ; A à F valent 10 à 15.
:::

## 🔣 Du caractère à la valeur, et retour

Un programme lit « 2AF » : ce sont trois caractères. Pour calculer, il lui faut les nombres 2, 10 et 15.
Comment passer d'un caractère à sa valeur, puis revenir ?

```
Fonction Valeur_Chiffre (c : Caractère) : Entier
DEBUT
    Si Estnum (c) Alors
        Retourner Valeur (c)
    Sinon
        Retourner Ord (Majus (c)) - 55
    FinSi
FIN
Fonction Convert (v : Entier) : Chaîne de caractères
DEBUT
    Si v < 10 Alors
        Retourner Convch (v)
    Sinon
        Retourner Chr (55 + v)
    FinSi
FIN
```

```python
def Valeur_Chiffre(c):
    if c.isdecimal():
        return int(c)
    else:
        return ord(c.upper()) - 55

def Convert(v):
    if v < 10:
        return str(v)
    else:
        return chr(55 + v)
```

Le code de « A » est 65 : `ord("A") - 55` donne bien 10. La mise en majuscule accepte aussi « a ».

::: verifie À toi : d'une lettre à sa valeur
Que valent `Valeur_Chiffre("C")` et `Convert(11)` ?

---

67 − 55 = 12, et chr(55 + 11) donne « B ».
:::

::: retenir
Chiffre : sa valeur. Lettre : code de la majuscule − 55.
:::

## ⚖️ Base B vers décimal : la somme des puissances

Dans 307, le 3 vaut 3 × 10². Le poids d'un chiffre dépend de sa place.
En base 8, combien vaut la troisième place ?

::: definition
Le chiffre de **rang** i pèse Bⁱ. Le rang 0 est le chiffre de **droite**. La valeur de (cₖ … c₁ c₀) en base B est cₖ × Bᵏ + … + c₁ × B¹ + c₀ × B⁰.
:::

::: propriete
Avec n chiffres en base B, le plus grand nombre vaut Bⁿ − 1 : (FF)₁₆ = 16² − 1 = 255. Pour n ≥ 2, le plus petit, sans zéro au début, vaut Bⁿ⁻¹ : (10)₁₆ = 16.
:::

::: exemple Convertir (2AF)₁₆

1. Rangs : F au rang 0, A au rang 1, 2 au rang 2 ; d'où 2 × 16² + 10 × 16 + 15 = 687.

:::

```
Fonction Conv_10 (ch : Chaîne de caractères,
                  b : Entier) : Entier
DEBUT
    total ← 0
    p ← 1
    Pour i de Long (ch) - 1 à 0 [Pas = -1] Faire
        total ← total + Valeur_Chiffre (ch[i]) * p
        p ← p * b
    Fin Pour
    Retourner total
FIN
```

| Objet       | Type/Nature |
| ----------- | ----------- |
| i, p, total | Entier      |

```python
def Conv_10(ch, b):
    total = 0
    p = 1
    for i in range(len(ch) - 1, -1, -1):
        total = total + Valeur_Chiffre(ch[i]) * p
        p = p * b
    return total
```

::: piege
**Erreur : compter les rangs depuis la gauche.** Pour (14)₈, on trouve alors 1 + 4 × 8 = 33. La bonne valeur est 1 × 8 + 4 = 12.
:::

::: verifie À toi : base B vers décimal
Quelle est la valeur de (305)₇ ?

---

3 × 49 + 0 × 7 + 5 = 152.
:::

::: retenir
Rang 0 à droite ; on additionne chiffre × B^rang.
:::

## ➗ Décimal vers base B : les divisions successives

Une élève veut écrire 37 en binaire : elle divise par 2, puis recommence.
Dans quel ordre doit-elle lire les restes ?

::: definition
On divise n par B, puis le quotient par B, jusqu'à un **quotient nul**. Les **restes**, lus **du dernier au premier**, sont les chiffres.
:::

::: exemple Convertir 750 en hexadécimal

1. 750 donne le quotient 46 et le reste 14 (E) ; 46 donne 2 et 14 (E).
2. 2 donne le quotient 0 et le reste 2 : on s'arrête.
3. Du dernier au premier : (2EE)₁₆.

:::

```
Fonction Conv_B2 (n, b : Entier) : Chaîne de caractères
DEBUT
    ch ← ""
    Répéter
        ch ← Convert (n Mod b) + ch
        n ← n Div b
    Jusqu'à n = 0
    Retourner ch
FIN
```

| Objet | Type/Nature          |
| ----- | -------------------- |
| ch    | Chaîne de caractères |

```python
def Conv_B2(n, b):
    ch = ""
    fin = False
    while not fin:
        ch = Convert(n % b) + ch
        n = n // b
        fin = n == 0
    return ch
```

::: piege
**Erreur : écrire `n / b` en Python.** `/` donne un réel. Avec n = 5 et b = 2, le premier reste est juste, mais le suivant n'est plus un chiffre entier. Le quotient entier est `//`.
:::

::: verifie À toi : décimal vers base B
Écrire 90 en base 4.

---

Les restes sont 2, 2, 1, 1. Du dernier au premier : (1122)₄.
:::

::: retenir
Diviser jusqu'au quotient 0 ; lire les restes du dernier au premier.
:::

## 🔗 De la base B1 à la base B2

On veut écrire en base 5 un nombre donné en base 7.
Peut-on enchaîner les deux méthodes précédentes ?

::: definition
**B1 vers B2** : on convertit d'abord vers le **décimal** (puissances de B1), puis du décimal vers B2 (**divisions** par B2).
:::

::: exemple Convertir (54)₇ en base 5

1. Vers le décimal : 5 × 7 + 4 = 39.
2. Divisions par 5 : restes 4, 2, 1.
3. Résultat : (124)₅. Contrôle : 25 + 2 × 5 + 4 = 39.

:::

```
Fonction Conversion (ch : Chaîne de caractères,
                     b1, b2 : Entier) : Chaîne de caractères
DEBUT
    Retourner Conv_B2 (Conv_10 (ch, b1), b2)
FIN
```

```python
def Conversion(ch, b1, b2):
    return Conv_B2(Conv_10(ch, b1), b2)
```

::: piege
**Erreur : sauter le décimal.** Pour (54)₇, diviser 54 par 5 donne 204. Or (204)₅ vaut 54, pas 39.
:::

::: verifie À toi : de B1 à B2
Convertir (1F)₁₆ en base 8.

---

1 × 16 + 15 = 31, puis les restes 7 et 3 : (37)₈.
:::

::: retenir
B1 → décimal → B2.
:::

## 🔡 Vers le binaire : un paquet de bits par chiffre

Comme 16 = 2⁴ et 8 = 2³, un chiffre tient dans 4 ou 3 bits.
Peut-on convertir chiffre par chiffre ?

::: definition
Chaque chiffre **hexadécimal** devient **4 bits** ; chaque chiffre **octal** devient **3 bits**. Dans `Vers_Bin`, k vaut 4 ou 3. On met les paquets bout à bout, puis on supprime les zéros **du début**.
:::

::: exemple Convertir (3C5)₁₆

1. 3 donne 0011, C (12) donne 1100, 5 donne 0101 : on obtient 1111000101.

:::

```
Fonction Vers_Bin (n : Chaîne, k : Entier) : Chaîne
DEBUT
    res ← ""
    Pour i de 0 à Long (n) - 1 Faire
        bits ← "000" + Conv_B2 (Valeur_Chiffre (n[i]), 2)
        res ← res + Sous_chaine (bits, Long (bits) - k, Long (bits))
    Fin Pour
    Tant que (Long (res) > 1) Et (res[0] = "0") Faire
        res ← Sous_chaine (res, 1, Long (res))
    Fin Tant que
    Retourner res
FIN
```

| Objet     | Type/Nature          |
| --------- | -------------------- |
| i         | Entier               |
| res, bits | Chaîne de caractères |

```python
def Vers_Bin(n, k):
    res = ""
    for i in range(len(n)):
        bits = "000" + Conv_B2(Valeur_Chiffre(n[i]), 2)
        res = res + bits[len(bits) - k:len(bits)]
    while len(res) > 1 and res[0] == "0":
        res = res[1:len(res)]
    return res
```

On ajoute « 000 » devant les bits, puis on garde les k derniers.

::: verifie À toi : vers le binaire
Convertir (36)₈ en binaire.

---

011 puis 110 ; sans le zéro du début : 11110.
:::

::: retenir
4 bits par chiffre hexadécimal, 3 par chiffre octal ; seuls les zéros du début tombent.
:::

## 🧩 Depuis le binaire : des groupes à partir de la droite

Un capteur envoie la suite de bits 1011011, à écrire en octal.
Par quel bout faut-il la découper ?

::: definition
Vers l'**octal** : groupes de **3 bits en partant de la droite**. Vers l'**hexadécimal** : groupes de **4 bits**. On **complète à gauche par des 0** le groupe incomplet. Chaque groupe donne un chiffre.
:::

::: exemple Convertir (1011011)₂

1. Par 3 : 001, 011, 011, soit (133)₈ ; par 4 : 0101, 1011, soit (5B)₁₆.

:::

```
Fonction Grouper (b : Chaîne, k : Entier) : Chaîne
DEBUT
    Tant que Long (b) Mod k ≠ 0 Faire
        b ← "0" + b
    Fin Tant que
    ch ← ""
    Pour i de 0 à Long (b) - 1 [Pas = k] Faire
        ch ← ch + Convert (Conv_10 (Sous_chaine (b, i, i + k), 2))
    Fin Pour
    Retourner ch
FIN
```

| Objet | Type/Nature          |
| ----- | -------------------- |
| i     | Entier               |
| ch    | Chaîne de caractères |

```python
def Grouper(b, k):
    while len(b) % k != 0:
        b = "0" + b
    ch = ""
    for i in range(0, len(b), k):
        ch = ch + Convert(Conv_10(b[i:i + k], 2))
    return ch
```

::: piege
**Erreur : découper depuis la gauche.** 1011011 coupé en 101, 101, 1 donne (551)₈, soit 361. Or ce nombre vaut 91.
:::

::: verifie À toi : depuis le binaire
Convertir (110101)₂ en octal.

---

110 donne 6 et 101 donne 5 : (65)₈.
:::

::: retenir
Groupes de 3 ou 4 bits depuis la droite, complétés à gauche.
:::

## 🔄 Entre octal et hexadécimal : passer par le binaire

8 et 16 sont des puissances de 2, mais 16 n'est pas une puissance de 8.
Comment aller de l'une à l'autre ?

::: definition
**Octal ↔ hexadécimal** : on convertit d'abord en binaire, puis on regroupe selon la base d'arrivée.
:::

::: exemple Convertir (751)₈ en hexadécimal

1. 111, 101, 001 : le binaire est 111101001.
2. Par 4 depuis la droite : 0001, 1110, 1001, soit (1E9)₁₆.

:::

```
Fonction Oct_Hex (n : Chaîne de caractères)
                 : Chaîne de caractères
DEBUT
    Retourner Grouper (Vers_Bin (n, 3), 4)
FIN
```

```python
def Oct_Hex(n):
    return Grouper(Vers_Bin(n, 3), 4)
```

::: piege
**Erreur : recopier les chiffres.** (751)₈ vaut 489, mais (751)₁₆ vaut 1873.
:::

::: verifie À toi : hexadécimal vers octal
Convertir (2B)₁₆ en octal.

---

0010 1011 donne 101011. Par 3 : 101 et 011, soit (53)₈.
:::

::: retenir
Entre octal et hexadécimal, le binaire sert de pont.
:::

> 🗡️ Devant une conversion, demande-toi : les deux bases sont-elles 2, 8 ou 16 ? Si oui, travaille avec les bits ; sinon, passe par le décimal.

> 🏆 Porte franchie ! Tu sais lire un nombre dans une base et le convertir, par le décimal ou par les bits. Prochaine arène : les algorithmes d'approximation.
