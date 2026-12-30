# ⚔️ La récursivité — le sous-programme qui s'appelle lui-même

> 💡 «Pour venir à bout d'un grand problème, confie-le à un problème plus petit, jusqu'à ce qu'il tienne dans la main.»

Une boucle répète une action ; un sous-programme récursif la répète en se rappelant lui-même. Ce chapitre apprend à écrire, lire et vérifier de tels sous-programmes, d'abord en algorithmique, puis en Python. Huit notions, avec un fil rouge : la factorielle n! = 1 × 2 × … × n, puis des chaînes et des tableaux.

## 🪆 Un sous-programme qui s'appelle lui-même

Pour calculer 5!, inutile de refaire tout le produit : 5! = 5 × 4!, puis 4! = 4 × 3!, et ainsi de suite jusqu'à 0! = 1. Chaque calcul se ramène au même calcul sur un nombre plus petit.
Un sous-programme peut-il exploiter cette idée en s'appelant lui-même ?

::: definition
Un sous-programme (fonction ou procédure) est **récursif** s'il s'appelle lui-même, dans son propre corps. Cette méthode s'appelle la **récursivité**. Le programme de 4ᵉ année étudie ce cas simple : **P appelle P**.
:::

Voici la factorielle récursive d'un entier n ≥ 0, en algorithme puis en Python.

```
Fonction Factorielle (n : Entier) : Entier
DEBUT
    Si n = 0 Alors
        Retourner 1
    Sinon
        Retourner n * Factorielle (n - 1)
    FinSi
FIN
```

```python
def Factorielle(n):
    if n == 0:
        return 1
    else:
        return n * Factorielle(n - 1)
```

L'appel `Factorielle (n - 1)`, écrit dans le corps de `Factorielle`, est ce qui la rend récursive. Même idée pour la puissance aⁿ d'un réel a, avec n ≥ 0 :

```
Fonction Puissance (a : Réel, n : Entier) : Réel
DEBUT
    Si n = 0 Alors
        Retourner 1
    Sinon
        Retourner a * Puissance (a, n - 1)
    FinSi
FIN
```

```python
def Puissance(a, n):
    if n == 0:
        return 1
    else:
        return a * Puissance(a, n - 1)
```

Pour n < 0 (et a ≠ 0), un autre cas général retourne 1 / Puissance (a, −n).

::: exemple Reconnaître un sous-programme récursif

1. `Factorielle` contient l'appel `Factorielle (n - 1)` dans son propre corps : elle est récursive.
2. `Carre (x)` retourne x * x. `Cube (x)` retourne x * `Carre (x)` : `Cube` appelle un autre sous-programme, pas lui-même.
3. `Carre` n'appelle personne. Donc ni `Cube` ni `Carre` n'est récursif.

:::

::: piege
**Erreur : prendre tout sous-programme qui en appelle un autre pour un sous-programme récursif.** On lit « `Cube` appelle `Carre` » et l'on écrit « `Cube` est récursif ». L'erreur tente parce qu'un appel dans le corps ressemble à un appel récursif. Mais il faut que le nom appelé soit celui du sous-programme lui-même.
:::

::: verifie À toi : qui est récursif ?
`Moyenne` appelle `Total` pour obtenir une somme. `Total` appelle `Total` sur une liste de notes plus courte. Lesquels sont récursifs ?

---

`Total` est récursif : il s'appelle lui-même. `Moyenne` ne l'est pas : elle appelle `Total`, mais jamais `Moyenne`. Utiliser un sous-programme récursif ne rend pas récursif.
:::

::: retenir
Un sous-programme est récursif s'il s'appelle lui-même dans son corps.
:::

## 🧩 Cas particulier, cas général : l'analyse par cas

On veut la somme S(m) = 1 + 2 + … + m. On sait que S(4) = 10 et S(3) = 6, donc S(4) = 4 + S(3). La même idée vaut pour tout m, sauf pour le plus petit.
Comment écrire S(m) pour tous les m sans jamais réécrire la somme entière ?

::: definition
Un module récursif se construit par une **analyse par cas**.
**Cas particulier** : un cas assez simple pour être résolu directement, sans appel récursif. Le test qui le reconnaît est la **condition d'arrêt**.
**Cas général** : un cas où le problème se ramène au même problème, en plus petit, par un **appel récursif**.
Une **structure conditionnelle** est donc obligatoire ; dans une procédure, le cas particulier peut être de ne rien faire.
:::

```
Fonction Somme (m : Entier) : Entier
DEBUT
    Si m = 0 Alors
        Retourner 0
    Sinon
        Retourner m + Somme (m - 1)
    FinSi
FIN
```

```python
def Somme(m):
    if m == 0:
        return 0
    else:
        return m + Somme(m - 1)
```

::: exemple Écrire Somme par cas

1. Cas particulier : pour m = 0, la somme est vide et vaut 0. C'est le plus petit problème, résolu sans appel.
2. Cas général : pour m ≥ 1, S(m) = m + S(m − 1), car S(m − 1) est la même somme sans son dernier terme m.
3. On assemble les deux dans un `Si … Sinon` : la condition m = 0 choisit le cas particulier.
4. Contrôle : Somme (3) = 3 + Somme (2) = 3 + 2 + Somme (1) = 3 + 2 + 1 + Somme (0) = 3 + 2 + 1 + 0 = 6 ✓.

:::

::: piege
**Erreur : oublier `return` devant l'appel récursif.** En Python, on écrit seulement `m + Somme(m - 1)` dans le `else`. L'erreur tente parce que le calcul est bien écrit. Mais une fonction qui se termine sans `return` retourne `None` : `Somme(1)` vaut `None`, et `Somme(2)` s'arrête sur une erreur, car `None` ne s'additionne pas. Il faut écrire `return` devant l'appel.
:::

::: piege
**Erreur : donner au cas particulier la valeur d'une autre fonction.** On écrit `Si m = 0 Alors Retourner 1`, par habitude de 0! = 1. Mais Somme (3) vaut alors 3 + 2 + 1 + 1 = 7 au lieu de 6 : tous les résultats sont décalés de 1. Le cas particulier rend le résultat correct du plus petit problème : 0 pour une somme, 1 pour un produit.
:::

::: propriete
Un module récursif contient **au moins un cas particulier** et **au moins un cas général**. Il peut en contenir plusieurs de chaque.
Cas limite : `Palindrome` (plus bas) a deux cas particuliers, et `Puissance` étendue aux exposants négatifs a deux cas généraux.
:::

::: verifie À toi : l'analyse par cas
Donner l'analyse par cas de la somme des carrés SC(m) = 1² + 2² + … + m².

---

Cas particulier : m = 0, la somme est vide et SC(0) = 0. Cas général : pour m ≥ 1, SC(m) = m² + SC(m − 1), car SC(m − 1) est la même somme privée de son dernier terme m².
:::

::: retenir
Un module récursif a un cas particulier (sans appel) et un cas général (appel récursif plus petit), choisis par une condition ; une fonction retourne son résultat dans chaque cas.
:::

## 🔍 La trace d'exécution

Que retourne `Factorielle (4)`, et dans quel ordre se font les multiplications ? Le résultat n'est connu qu'à la fin, alors que `Factorielle (4)` est lancé en premier.
Comment suivre une exécution récursive sans s'y perdre ?

::: definition
La **trace d'exécution** d'un appel récursif liste les appels dans l'ordre : la **descente** (chaque appel lance le suivant, jusqu'au cas particulier), puis la **remontée** (chaque appel reçoit la valeur de celui qu'il a lancé et retourne la sienne).
:::

| Appel           | Paramètre n | Calcul en attente       | Valeur retournée |
| --------------- | ----------- | ----------------------- | ---------------- |
| Factorielle (4) | 4           | 4 × Factorielle (3)     | 24               |
| Factorielle (3) | 3           | 3 × Factorielle (2)     | 6                |
| Factorielle (2) | 2           | 2 × Factorielle (1)     | 2                |
| Factorielle (1) | 1           | 1 × Factorielle (0)     | 1                |
| Factorielle (0) | 0           | aucun (cas particulier) | 1                |

La descente se lit de haut en bas (n = 4, 3, 2, 1, 0) ; la remontée de bas en haut (1, 1, 2, 6, 24) : les multiplications se font au retour. `Factorielle (n)` lance ainsi n + 1 appels, le cas particulier compris.

**Avant ou après l'appel ?** Une instruction placée avant l'appel récursif s'exécute pendant la descente. Placée après, elle s'exécute pendant la remontée.

```
Procédure Apres (n : Entier)
DEBUT
    Si n > 0 Alors
        Apres (n - 1)
        Ecrire_nl (n)
    FinSi
FIN
```

```python
def Apres(n):
    if n > 0:
        Apres(n - 1)
        print(n)
```

`Apres (3)` affiche 1, 2, 3 (une valeur par ligne). Avec l'affichage avant l'appel, on aurait 3, 2, 1.

::: exemple Deux appels, puis le rôle

1. H (n) vaut 1 si n ≤ 1, et H (n − 2) + H (n − 3) sinon.
2. Pour H (4), on calcule d'abord H (2) jusqu'au bout : H (0) + H (−1) = 1 + 1 = 2.
3. Puis on calcule H (1) = 1, et enfin H (4) = 2 + 1 = 3, avec 5 appels : H (4), H (2), H (0), H (−1), H (1).
4. Pour trouver un **rôle**, on trace plusieurs petites valeurs : `Somme` donne 1, 3, 6 pour m = 1, 2, 3, soit la somme 1 + … + m.

:::

::: verifie À toi : tracer, compter, nommer
P (n) vaut 1 si n = 0, et P (n − 1) + P (n − 1) sinon. Calculer P (2), compter les appels, puis donner le rôle de P.

---

P (1) = P (0) + P (0) = 2, et P (2) = P (1) + P (1) = 4. P (1) est calculé deux fois : 1 + 3 + 3 = 7 appels. P (0), P (1), P (2) valent 1, 2, 4 : P calcule 2ⁿ.
:::

::: retenir
Une trace se lit en deux temps : la descente jusqu'au cas particulier, puis la remontée où les calculs en attente se font. Deux appels se calculent l'un après l'autre.
:::

## 🎯 La convergence et la pile

Quelqu'un tape n = −1 pour `Factorielle`. Les appels reçoivent −1, puis −2, puis −3, … : le paramètre s'éloigne de 0 et la condition n = 0 n'est jamais vraie. Python finit par arrêter le programme avec l'erreur `RecursionError`.
Qu'est-ce qui garantit que la condition d'arrêt finira par être atteinte ?

::: definition
Un appel récursif **converge** quand, d'un appel au suivant, les arguments se rapprochent d'une condition d'arrêt : en général, la taille du problème diminue. Sans convergence, les appels ne se terminent pas d'eux-mêmes.
:::

::: exemple Suivre les arguments de Somme

1. Pour m = 3, les arguments successifs sont 3, 2, 1, 0 : chaque appel diminue m de 1.
2. Un entier positif qui diminue de 1 atteint forcément 0 : il ne peut pas sauter par-dessus.
3. `Somme (0)` prend le cas particulier : `Somme` converge pour tout m ≥ 0.

:::

Voici la fonction `Prod2`, qui contient un défaut :

```
Fonction Prod2 (n : Entier) : Entier
DEBUT
    Si n = 0 Alors
        Retourner 1
    Sinon
        Retourner n * Prod2 (n - 2)
    FinSi
FIN
```

```python
def Prod2(n):
    if n == 0:
        return 1
    else:
        return n * Prod2(n - 2)
```

::: piege
**Erreur : valider une fonction récursive avec une seule valeur.** On teste `Prod2 (4)` : les arguments 4, 2, 0 atteignent l'arrêt et le résultat 4 × 2 × 1 = 8 est juste, donc on conclut « la fonction marche ». Mais pour `Prod2 (5)`, les arguments 5, 3, 1, −1, −3, … sautent par-dessus 0 : l'arrêt n'arrive jamais (`RecursionError`).
:::

::: propriete
Pour prouver la terminaison, on montre que l'argument se rapproche de la condition d'arrêt **et** que cette condition attrape tous les arguments possibles. Une inégalité est souvent plus sûre qu'une égalité : avec `Si n ≤ 1`, les appels `Prod2 (4)` et `Prod2 (5)` s'arrêtent (8 et 15).
Cas limite : un argument peut d'abord changer de signe. Avec le cas n < 0 ajouté à `Puissance`, l'appel `Puissance (a, -3)` lance `Puissance (a, 3)`, dont l'exposant décroît ensuite vers 0. Sans ce cas, l'exposant s'éloigne de 0.
:::

**La pile.** Chaque appel en attente possède son propre paramètre. La **pile** est la zone mémoire où chaque appel dépose ses données : elles sont **empilées** à l'appel, puis **dépilées** quand il se termine. Python refuse environ 1 000 appels en attente et signale `RecursionError`, même pour une fonction juste comme `Somme (5000)`.

| Pile pendant Somme (2) | Événement                       |
| ---------------------- | ------------------------------- |
| m = 2, m = 1, m = 0    | Somme (0) retourne 0, puis part |
| m = 2, m = 1           | Somme (1) retrouve m = 1        |
| m = 2                  | Somme (2) retrouve m = 2        |

::: piege
**Erreur : croire que le nouvel appel écrase le paramètre de l'appelant.** Il n'y a qu'un nom, m, dans le code, mais chaque appel a son propre m dans la pile.
:::

::: verifie À toi : arrêt et profondeur
F (n) vaut 0 si n = 1, et 1 + F (n Div 2) sinon. Pour quels n ≥ 0 l'appel s'arrête-t-il ? Combien d'appels sont empilés au plus pour F (8) ?

---

Pour n ≥ 1, les arguments diminuent jusqu'à 1. Pour n = 0, ils restent à 0 : il faut le test n ≤ 1. F (8) empile les appels 8, 4, 2, 1, soit 4.
:::

::: retenir
Les arguments doivent se rapprocher d'un arrêt qui les attrape tous ; la pile limite le nombre d'appels en attente.
:::

## 🔤 La récursivité sur les chaînes

« radar » se lit pareil dans les deux sens. Pour le vérifier sans boucle, on compare la première et la dernière lettre : si elles sont égales, il reste à vérifier « ada », puis « d ».
Comment réduire une chaîne à une chaîne plus courte, jusqu'à un cas très simple ?

::: definition
Un **palindrome** se lit de la même façon dans les deux sens. Une chaîne de moins de 2 caractères est un palindrome ; sinon elle l'est si ses extrémités sont égales **et** si la chaîne privée de ces deux extrémités l'est aussi.
Les indices partent de 0 (dernier caractère : `ch[Long (ch) - 1]`). `Sous_chaine (ch, d, f)` prend les caractères d'indices d à f − 1 (f est exclu) : en Python `ch[d:f]`. `Effacer (ch, d, f)` supprime ces mêmes caractères : en Python `ch[:d] + ch[f:]`.
:::

```
Fonction Palindrome (ch : Chaîne de caractères) : Booléen
DEBUT
    Si Long (ch) < 2 Alors
        Retourner Vrai
    Sinon Si ch[0] = ch[Long (ch) - 1] Alors
        Retourner Palindrome (Sous_chaine (ch, 1, Long (ch) - 1))
    Sinon
        Retourner Faux
    FinSi
FIN
```

```python
def Palindrome(ch):
    if len(ch) < 2:
        return True
    elif ch[0] == ch[len(ch) - 1]:
        return Palindrome(ch[1:len(ch) - 1])
    else:
        return False
```

::: exemple Suivre Palindrome

1. `Palindrome ('abba')` : extrémités 'a' et 'a' égales, donc on rappelle sur 'bb'.
2. `Palindrome ('bb')` : extrémités égales, on rappelle sur '' (chaîne vide).
3. `Palindrome ('')` : longueur 0, cas particulier : Vrai. Le résultat remonte : 'abba' est un palindrome ✓.

:::

::: piege
**Erreur : retirer un seul caractère dans `Palindrome`.** On écrit `Sous_chaine (ch, 1, Long (ch))`, qui garde tout sauf le premier caractère. L'erreur tente parce que beaucoup de traitements retirent un seul caractère par appel. Mais pour 'radar' on obtient 'adar', dont les extrémités diffèrent : la réponse est Faux à tort.
:::

::: propriete
Sur une chaîne, le cas particulier est la chaîne vide ou d'un seul caractère, ou une réponse déjà connue (extrémités différentes) ; le cas général retire un ou plusieurs caractères.
Cas limite : le test est `Long (ch) < 2` et non `= 1`. Avec `= 1`, `Palindrome ('aa')` rappelle sur la chaîne vide, puis lit `ch[0]` qui n'existe pas : Python signale `IndexError`.
:::

::: verifie À toi : inverser une chaîne
Écrire l'algorithme récursif de `Inverse (ch)`, qui retourne ch écrite à l'envers.

---

On met le dernier caractère en tête, puis on inverse le reste.

```
Fonction Inverse (ch : Chaîne de caractères) : Chaîne de caractères
DEBUT
    Si ch = "" Alors
        Retourner ""
    Sinon
        d ← Long (ch) - 1
        r ← Sous_chaine (ch, 0, d)
        Retourner ch[d] + Inverse (r)
    FinSi
FIN
```

Objets locaux : d est un entier, r une chaîne de caractères. En Python, `Sous_chaine (ch, 0, d)` s'écrit `ch[0:d]`.
:::

::: retenir
Sur une chaîne, on réduit le problème avec `Sous_chaine` (en Python `ch[d:f]`, f exclu) ; `Palindrome` a deux cas d'arrêt.
:::

## 📊 Trier un tableau par récursivité

Pour trier cinq notes par ordre décroissant, on place la plus grande en tête ; il reste alors à trier quatre notes : le même problème, plus petit. Comment un sous-programme travaille-t-il sur une partie d'un tableau ?

::: definition
Le problème réduit est un **sous-tableau** T[deb..fin], de plus en plus petit. Les indices partent de 0. **Tri par sélection récursif** : on place le maximum de T[deb..fin] à l'indice deb, puis on trie T[deb + 1..fin].
:::

`Pos_Max (T, deb, fin)` retourne l'indice du maximum de T[deb..fin], trouvé par une boucle. Tableaux de déclaration (nouveau type, puis objets locaux) :

| Nouveau type                |
| --------------------------- |
| Tab = Tableau de 100 Entier |

| Objet   | Type/Nature |
| ------- | ----------- |
| M, aux  | Entier      |
| Pos_Max | Fonction    |

```
Procédure Tri_Sel_Rec (@T : Tab, deb, fin : Entier)
DEBUT
    Si deb < fin Alors
        M ← Pos_Max (T, deb, fin)
        aux ← T[deb]
        T[deb] ← T[M]
        T[M] ← aux
        Tri_Sel_Rec (T, deb + 1, fin)
    FinSi
FIN
```

```python
def Tri_Sel_Rec(T, deb, fin):
    if deb < fin:
        M = Pos_Max(T, deb, fin)
        aux = T[deb]
        T[deb] = T[M]
        T[M] = aux
        Tri_Sel_Rec(T, deb + 1, fin)
```

Le signe `@` dit que la procédure modifie le tableau de l'appelant. En Python, un tableau numpy est modifié directement. On le crée puis on appelle :

```python
from numpy import array

def Pos_Max(T, deb, fin):
    M = deb
    for i in range(deb + 1, fin + 1):
        if T[i] > T[M]:
            M = i
    return M

T = array([3, 8, 1, 9, 5])
Tri_Sel_Rec(T, 0, 4)
```

::: exemple Trier cinq valeurs

1. Avec T = [3, 8, 1, 9, 5], le maximum 9 est à l'indice 3 : on échange T[0] et T[3], ce qui donne [9, 8, 1, 3, 5].
2. On trie T[1..4] : 8 est en place, puis 5 passe à l'indice 2. On obtient [9, 8, 5, 3, 1]. À l'appel (4, 4), deb < fin est faux.

:::

::: piege
**Erreur : attendre qu'un nombre modifié dans un appel change chez l'appelant.** Une procédure reçoit un tableau T et un compteur c, puis fait `c = c + 1`. Le tableau garde ses modifications, mais le nombre reste local : la fonction doit le retourner.
:::

::: verifie À toi : le premier échange
Quel est T = [4, 2, 7] après le premier échange de `Tri_Sel_Rec (T, 0, 2)` ?

---

Le maximum 7 est à l'indice 2 : on échange T[0] et T[2], ce qui donne [7, 2, 4].
:::

::: retenir
Un appel trie un sous-tableau plus petit ; un tableau est modifié chez l'appelant, pas un nombre.
:::

## 🔎 La recherche dichotomique récursive

Pour chercher un numéro dans un annuaire trié, on ouvre au milieu et on ne garde que la moitié utile.
Comment écrire cette idée avec des appels récursifs ?

::: definition
Dans un tableau **trié croissant**, on compare m à T[milieu], avec milieu = (deb + fin) Div 2, puis on cherche dans une moitié. Si deb > fin, le sous-tableau est vide : m est absent.
:::

| Objet  | Type/Nature |
| ------ | ----------- |
| milieu | Entier      |

```
Fonction Dichotomique (T : Tab, deb, fin, m : Entier) : Booléen
DEBUT
    Si deb > fin Alors
        Retourner Faux
    Sinon
        milieu ← (deb + fin) Div 2
        Si m = T[milieu] Alors
            Retourner Vrai
        Sinon Si m < T[milieu] Alors
            Retourner Dichotomique (T, deb, milieu - 1, m)
        Sinon
            Retourner Dichotomique (T, milieu + 1, fin, m)
        FinSi
    FinSi
FIN
```

```python
def Dichotomique(T, deb, fin, m):
    if deb > fin:
        return False
    else:
        milieu = (deb + fin) // 2
        if m == T[milieu]:
            return True
        elif m < T[milieu]:
            return Dichotomique(T, deb, milieu - 1, m)
        else:
            return Dichotomique(T, milieu + 1, fin, m)
```

::: exemple Chercher 23

1. T = [2, 5, 8, 12, 16, 23, 38] et on appelle `Dichotomique (T, 0, 6, 23)` : milieu = 3, T[3] = 12 et 23 > 12, donc appel sur (4, 6).
2. milieu = 5 et T[5] = 23 : Vrai.

:::

::: propriete
La taille du sous-tableau diminue à chaque appel.
Cas limite : quand deb = fin, milieu = deb ; si m n'est pas T[deb], l'appel suivant a deb > fin et retourne Faux.
:::

::: verifie À toi : une valeur absente
Avec le même tableau, que retourne `Dichotomique (T, 0, 6, 7)` ?

---

milieu = 3, puis appel sur (0, 2) : milieu = 1, T[1] = 5, appel sur (2, 2) : T[2] = 8, appel sur (2, 1). Là deb > fin : Faux.
:::

::: retenir
La dichotomie compare au milieu d'un tableau trié croissant et s'arrête si m est trouvé ou si deb > fin.
:::

## 🔁 Itératif ou récursif : traduire et corriger

La somme 1 + 2 + … + m peut se calculer par une boucle qui accumule, ou par `Somme` qui se rappelle. Les deux donnent le même résultat, mais ne pensent pas de la même façon.
Comment passer de l'une à l'autre, et comment repérer l'erreur dans un sous-programme récursif ?

::: definition
Le **procédé itératif** répète une action avec une boucle ; le **procédé récursif** la répète par auto-appel. Le passage du mode récursif au mode itératif s'appelle la **dérécursification**.
:::

| Objet | Type/Nature |
| ----- | ----------- |
| S, i  | Entier      |

```
Fonction Somme_It (m : Entier) : Entier
DEBUT
    S ← 0
    Pour i de 1 à m Faire
        S ← S + i
    Fin Pour
    Retourner S
FIN
```

```python
def Somme_It(m):
    S = 0
    for i in range(1, m + 1):
        S = S + i
    return S
```

| Récursif (Somme)                | Itératif (Somme_It)          |
| ------------------------------- | ---------------------------- |
| cas particulier : m = 0 rend 0  | initialisation : S ← 0       |
| cas général : m + Somme (m − 1) | corps de boucle : S ← S + i  |
| le paramètre m décroît vers 0   | le compteur i monte de 1 à m |

Le même passage vaut pour `Factorielle` : F ← 1 reprend le cas particulier, et la boucle de 2 à n avec F ← F * i reprend le cas général. Le PGCD a aussi sa version récursive, par exemple PGCD (a, b) = PGCD (a − b, b) si a > b : voir le chapitre d'arithmétique.

::: exemple Trouver l'erreur dans Pair

1. Voici une fonction `Pair` qui contient une erreur : Pair (n) vaut Vrai si n = 0, Faux si n = 1, et Pair (n − 1) sinon.
2. Les cas d'arrêt sont justes. Mais le cas général donne Pair (2) = Pair (1) = Faux, alors que 2 est pair.
3. La cause : Pair (n − 1) recopie la réponse du nombre précédent, alors que la parité change à chaque pas.
4. Correction : un nombre a la même parité que n − 2, donc on rappelle Pair (n − 2), pour n ≥ 0. Alors Pair (2) est Vrai ✓ et Pair (3) est Faux ✓.

:::

::: propriete
Pour détecter une erreur, on vérifie dans l'ordre : le cas particulier est juste et couvre tous les cas atteints ; la relation de récurrence est juste ; l'argument converge ; chaque branche d'une fonction a son `return`.
Cas limite : même corrigée, `Pair` suppose n ≥ 0 ; pour n = −1, les arguments −1, −3, −5, … s'éloignent de 0 et de 1.
:::

::: verifie À toi : trouver la faute
`Longueur (ch)` vaut 0 si ch est vide, sinon 1 + `Longueur (ch)`. Quelle est la faute, et comment la corriger ?

---

L'argument ne change pas : les appels ne convergent jamais vers la chaîne vide (`RecursionError`). Il faut rappeler sur une chaîne plus courte : 1 + `Longueur (Sous_chaine (ch, 1, Long (ch)))`.
:::

::: retenir
Un module récursif devient itératif avec une initialisation et une boucle ; pour le corriger, on teste aussi le cas général et on vérifie la convergence.
:::

## 🧭 Pour aller plus loin — la récursivité indirecte et croisée

Hors programme actuel : cette partie n'est pas exigible au bac.

La récursivité est **indirecte** quand P appelle P1, qui appelle P2, …, qui finit par rappeler P. Elle est **croisée** quand des sous-programmes s'appellent mutuellement.

Par exemple, pour n ≥ 0 : Pair (n) vaut Vrai si n = 0, et Impair (n − 1) sinon ; Impair (n) vaut Faux si n = 0, et Pair (n − 1) sinon. Pair (2) appelle Impair (1), qui appelle Pair (0) : Vrai. La grille de correction s'applique à chacune des deux fonctions.

> 🗡️ Tout module récursif se relit avec la même question : « quel est mon cas d'arrêt, et mes arguments s'en rapprochent-ils ? »

> 🏆 Porte franchie ! Tu sais lire, tracer et corriger un sous-programme qui s'appelle lui-même. Prochaine arène : les algorithmes de tri.
