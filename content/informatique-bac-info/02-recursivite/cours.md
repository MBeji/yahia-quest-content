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

n = int(input('n = '))
print('n! =', Factorielle(n))
```

L'appel `Factorielle (n - 1)`, écrit dans le corps de `Factorielle`, est ce qui la rend récursive.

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
**Cas particulier** : un cas assez simple pour être résolu directement, sans appel récursif ; c'est la **condition d'arrêt**.
**Cas général** : un cas où le problème se ramène au même problème, en plus petit, par un **appel récursif**.
La **structure conditionnelle** (Si … Sinon) est donc obligatoire : elle choisit entre les deux.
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
**Erreur n° 1 : oublier `return` devant l'appel récursif.** En Python, on écrit seulement `m + Somme(m - 1)` dans le `else`. L'erreur tente parce que le calcul est bien écrit. Mais une fonction qui se termine sans `return` retourne `None` : `Somme(1)` vaut `None`, et `Somme(2)` s'arrête sur une erreur, car `None` ne s'additionne pas. Il faut écrire `return` devant l'appel.
:::

::: piege
**Erreur : donner au cas particulier la valeur d'une autre fonction.** On écrit `Si m = 0 Alors Retourner 1`, par habitude de 0! = 1. Mais Somme (3) vaut alors 3 + 2 + 1 + 1 = 7 au lieu de 6 : tous les résultats sont décalés de 1. Le cas particulier rend le résultat correct du plus petit problème : 0 pour une somme, 1 pour un produit.
:::

::: propriete
Un module récursif contient **au moins un cas particulier** et **au moins un cas général**. Il peut en contenir plusieurs de chaque.
Cas limite : `Palindrome` (plus bas) a deux cas particuliers, et `Puissance` a deux cas généraux (exposant négatif, exposant positif).
:::

::: verifie À toi : l'analyse par cas
Donner l'analyse par cas de la somme des carrés SC(m) = 1² + 2² + … + m².

---

Cas particulier : m = 0, la somme est vide et SC(0) = 0. Cas général : pour m ≥ 1, SC(m) = m² + SC(m − 1), car SC(m − 1) est la même somme privée de son dernier terme m².
:::

::: retenir
Un module récursif a un cas particulier (condition d'arrêt) et un cas général (appel récursif plus petit), choisis par un Si … Sinon ; une fonction retourne son résultat dans chaque cas.
:::

## 🎯 La convergence : atteindre l'arrêt

Quelqu'un tape n = −1 pour `Factorielle`. Les appels reçoivent −1, puis −2, puis −3, … : le paramètre s'éloigne de 0 et la condition n = 0 n'est jamais vraie. Python finit par arrêter le programme avec l'erreur `RecursionError`.
Qu'est-ce qui garantit que la condition d'arrêt finira par être atteinte ?

::: definition
Un appel récursif **converge** quand, d'un appel au suivant, les arguments se rapprochent d'une condition d'arrêt : la taille du problème diminue à chaque appel. Sans convergence, les appels ne se terminent pas d'eux-mêmes.
:::

::: exemple Suivre les arguments de Somme

1. Pour m = 3, les arguments successifs sont 3, 2, 1, 0 : chaque appel diminue m de 1.
2. Un entier positif qui diminue de 1 à chaque pas atteint forcément 0 : il ne peut pas sauter par-dessus.
3. L'appel de `Somme (0)` prend le cas particulier : `Somme` converge pour tout m ≥ 0.

:::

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
Pour prouver la terminaison, on montre que l'argument décroît vers la condition d'arrêt **et** que cette condition attrape tous les arguments possibles. Une inégalité est souvent plus sûre qu'une égalité : avec `Si n ≤ 1`, les appels `Prod2 (4)` et `Prod2 (5)` s'arrêtent (8 et 15).
Cas limite : un argument peut d'abord changer de signe. `Puissance (a, -3)` appelle `Puissance (a, 3)`, dont l'exposant décroît ensuite vers 0.
:::

::: verifie À toi : la condition est-elle atteinte ?
F (n) vaut 0 si n = 1, et 1 + F (n Div 2) sinon. Pour quels n ≥ 0 l'appel s'arrête-t-il ?

---

Pour n ≥ 1, les arguments n, n Div 2, … diminuent jusqu'à 1 (par exemple 5, 2, 1) : l'arrêt est atteint. Pour n = 0, 0 Div 2 vaut 0 : les arguments restent à 0 et ne valent jamais 1. La correction est `Si n ≤ 1`, qui attrape aussi 0.
:::

::: retenir
Chaque appel récursif doit rapprocher les arguments d'une condition d'arrêt qui les attrape tous, sinon Python s'arrête sur `RecursionError`.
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

La descente se lit de haut en bas (n = 4, 3, 2, 1, 0) ; la remontée de bas en haut (1, 1, 2, 6, 24) : les multiplications se font au retour.

Voici un second exemple, `Puissance` : aⁿ pour un réel a et un entier n, négatif ou non (avec a ≠ 0 si n < 0).

```
Fonction Puissance (a : Réel, n : Entier) : Réel
DEBUT
    Si n = 0 Alors
        Retourner 1
    Sinon Si n < 0 Alors
        Retourner 1 / Puissance (a, -n)
    Sinon
        Retourner a * Puissance (a, n - 1)
    FinSi
FIN
```

```python
def Puissance(a, n):
    if n == 0:
        return 1
    elif n < 0:
        return 1 / Puissance(a, -n)
    else:
        return a * Puissance(a, n - 1)
```

::: exemple Tracer Puissance (2, −3)

1. Le cas n < 0 s'applique : `Puissance (2, -3)` = 1 / `Puissance (2, 3)`, avec l'exposant changé de signe.
2. Descente : `Puissance (2, 3)` = 2 × `Puissance (2, 2)` = 2 × 2 × `Puissance (2, 1)` = 2 × 2 × 2 × `Puissance (2, 0)`.
3. Cas particulier : `Puissance (2, 0)` retourne 1, donc `Puissance (2, 3)` = 8.
4. `Puissance (2, -3)` = 1 / 8 = 0,125 ✓, après 5 appels (exposants −3, 3, 2, 1, 0).

:::

**Avant ou après l'appel ?** Une instruction placée avant l'appel récursif s'exécute pendant la descente ; placée après, elle s'exécute pendant la remontée.

```python
def Avant(n):
    if n > 0:
        print(n)
        Avant(n - 1)

def Apres(n):
    if n > 0:
        Apres(n - 1)
        print(n)
```

`Avant(3)` affiche 3, 2, 1. `Apres(3)` affiche 1, 2, 3 (une valeur par ligne).

**Deux appels dans la même ligne.** Avec `F (n - 1) + F (n - 2)`, on calcule d'abord le premier appel jusqu'au bout, puis le second, puis l'addition.

::: piege
**Erreur : compter n appels pour `Factorielle (n)`.** On écrit « `Factorielle (4)` fait 4 appels ». Mais le cas particulier est lui aussi un appel : n = 4, 3, 2, 1, 0 fait 5 appels. Pour n = 0, il y a un seul appel.
:::

Pour trouver le **rôle** d'une fonction, on la trace sur un ou deux petits exemples, puis on compare les résultats aux données.

::: verifie À toi : tracer Somme (4)
Que retourne `Somme (4)`, et combien d'appels sont lancés ?

---

Descente : `Somme (4)` appelle (3), puis (2), puis (1), puis (0), soit 5 appels. Cas particulier : `Somme (0)` retourne 0. Remontée : 1 + 0 = 1, 2 + 1 = 3, 3 + 3 = 6, 4 + 6 = 10.
:::

::: retenir
Une trace se lit en deux temps : la descente jusqu'au cas particulier, puis la remontée où les calculs en attente se font.
:::

## 📚 La pile : où attendent les appels

Dans `Factorielle (4)`, le produit 4 × … attend la valeur de `Factorielle (3)`, qui attend celle de `Factorielle (2)`, et ainsi de suite. Chaque appel en attente possède son propre n : 4, 3, 2, 1, puis 0.
Où l'ordinateur garde-t-il toutes ces valeurs de n en même temps ?

::: definition
La **pile** est la zone mémoire où chaque appel dépose ses données (paramètres, variables locales). À chaque appel, une valeur différente du même paramètre est **empilée** ; quand l'appel se termine, ses données sont **dépilées**. Si trop d'appels sont en attente, la pile **déborde**.
:::

| Étape | Pile (du plus ancien au plus récent) | Événement                                |
| ----- | ------------------------------------ | ---------------------------------------- |
| 1     | m = 2                                | appel de Somme (2)                       |
| 2     | m = 2, m = 1                         | appel de Somme (1)                       |
| 3     | m = 2, m = 1, m = 0                  | appel de Somme (0) : profondeur maximale |
| 4     | m = 2, m = 1                         | Somme (0) retourne 0 et est dépilé       |
| 5     | m = 2                                | Somme (1) retourne 1 et est dépilé       |
| 6     | vide                                 | Somme (2) retourne 3 et est dépilé       |

::: exemple Suivre la pile de Somme (2)

1. Étapes 1 à 3 : chaque appel empile un nouveau m ; la pile atteint 3 appels, c'est la profondeur maximale.
2. Étape 4 : `Somme (0)` est le cas particulier, il retourne 0, puis son m = 0 est dépilé.
3. Étape 5 : `Somme (1)` retrouve son propre m = 1 (et non 0), calcule 1 + 0 = 1, puis est dépilé.
4. Étape 6 : `Somme (2)` retrouve m = 2, calcule 2 + 1 = 3 ; la pile est vide et le résultat est 3 ✓.

:::

::: piege
**Erreur : croire que le nouvel appel écrase le paramètre de l'appelant.** On pense qu'au retour, le m de l'appelant vaut la dernière valeur vue, 0. L'erreur tente parce qu'il n'y a qu'un nom, m, dans le code. Mais chaque appel a son propre m dans la pile : au retour, `Somme (2)` retrouve 2.
:::

::: propriete
**Avantage** : un algorithme récursif est souvent plus simple et plus lisible, car il suit la définition du problème.
**Limite** : la mémoire de la pile. Python refuse environ 1 000 appels en attente et arrête le programme avec `RecursionError`.
Cas limite : même une fonction juste échoue si n est trop grand, par exemple `Somme (5000)`.
:::

::: verifie À toi : la profondeur de la pile
Combien d'appels de `Factorielle` sont en attente en même temps, au plus, pour `Factorielle (6)` ?

---

Les paramètres successifs sont 6, 5, 4, 3, 2, 1, 0. Au cas particulier, aucun appel n'est terminé : les 7 appels sont empilés ensemble, soit n + 1.
:::

::: retenir
Chaque appel empile sa propre valeur du paramètre ; la pile limite la profondeur (environ 1 000 appels en Python).
:::

## 🔤 La récursivité sur les chaînes

« radar » se lit pareil dans les deux sens. Pour le vérifier sans boucle, on compare la première et la dernière lettre : si elles sont égales, il reste à vérifier « ada », puis « d ».
Comment réduire une chaîne à une chaîne plus courte, jusqu'à un cas très simple ?

::: definition
Un **palindrome** se lit de la même façon dans les deux sens. Une chaîne de moins de 2 caractères est un palindrome ; sinon elle l'est si ses extrémités sont égales **et** si la chaîne privée de ces deux extrémités l'est aussi.
Les indices d'une chaîne partent de 0 : le dernier caractère est `ch[Long (ch) - 1]`.
`Sous_chaine (ch, d, f)` prend les caractères d'indices d à f − 1 (f est exclu) : en Python `ch[d:f]`.
`Effacer (ch, d, f)` supprime ces mêmes caractères : en Python `ch[:d] + ch[f:]`.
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

Pour inverser une chaîne, on met le dernier caractère en tête, puis on inverse le reste.

```
Fonction Inverse (ch : Chaîne de caractères) : Chaîne de caractères
DEBUT
    Si ch = "" Alors
        Retourner ""
    Sinon
        Retourner ch[Long (ch) - 1] + Inverse (Sous_chaine (ch, 0, Long (ch) - 1))
    FinSi
FIN
```

```python
def Inverse(ch):
    if ch == '':
        return ''
    else:
        return ch[len(ch) - 1] + Inverse(ch[0:len(ch) - 1])
```

::: exemple Palindrome et inversion

1. `Palindrome ('abba')` : extrémités 'a' et 'a' égales, donc on rappelle sur 'bb'.
2. `Palindrome ('bb')` : extrémités égales, on rappelle sur '' (chaîne vide).
3. `Palindrome ('')` : longueur 0, cas particulier : Vrai. Le résultat remonte : 'abba' est un palindrome ✓.
4. `Inverse ('abc')` = 'c' + `Inverse ('ab')` = 'c' + 'b' + `Inverse ('a')` = 'c' + 'b' + 'a' + '' = 'cba' ✓ : ici on retire un seul caractère à chaque appel.

:::

::: piege
**Erreur : retirer un seul caractère dans `Palindrome`.** On écrit `Sous_chaine (ch, 1, Long (ch))`, qui garde tout sauf le premier caractère. L'erreur tente parce que `Inverse` retire bien un seul caractère par appel. Mais pour 'radar' on obtient 'adar', dont les extrémités diffèrent : la réponse est Faux à tort.
:::

::: propriete
Sur une chaîne, le cas particulier est la chaîne vide ou d'un seul caractère ; le cas général retire un ou plusieurs caractères.
Cas limite : le test est `Long (ch) < 2` et non `= 1`. Avec `= 1`, `Palindrome ('aa')` rappelle sur la chaîne vide, puis lit `ch[0]` qui n'existe pas : Python signale `IndexError`.
:::

::: verifie À toi : tracer Palindrome
Que retourne `Palindrome ('tacot')` ?

---

Les extrémités 't' et 't' sont égales : on rappelle sur 'aco'. Dans 'aco', les extrémités 'a' et 'o' diffèrent : cas particulier Faux. `Palindrome ('tacot')` retourne Faux.
:::

::: retenir
Sur une chaîne, on réduit le problème avec `Sous_chaine` (en Python `ch[d:f]`, f exclu) ; `Palindrome` a deux cas d'arrêt.
:::

## 📊 La récursivité sur les tableaux

Pour trier cinq notes par ordre décroissant, on place la plus grande en tête ; il reste alors à trier quatre notes : le même problème, plus petit. Pour chercher un numéro dans un annuaire trié, on ouvre au milieu et on ne garde que la moitié utile.
Comment un sous-programme travaille-t-il sur une partie d'un tableau ?

::: definition
Sur un tableau T, le problème réduit est un **sous-tableau** T[deb..fin] dont la taille fin − deb + 1 diminue à chaque appel. Les indices partent de 0.
**Tri par sélection récursif** : on place le maximum de T[deb..fin] à l'indice deb, puis on trie T[deb + 1..fin].
**Recherche dichotomique récursive** (tableau trié croissant) : on compare m à T[milieu], avec milieu = (deb + fin) Div 2. Si deb > fin, le sous-tableau est vide : m est absent.
:::

Tableau de déclaration des nouveaux types :

| Nouveau type                |
| --------------------------- |
| Tab = Tableau de 100 Entier |

```
Fonction Pos_Max (T : Tab, deb, fin : Entier) : Entier
DEBUT
    M ← deb
    Pour i de deb + 1 à fin Faire
        Si T[i] > T[M] Alors
            M ← i
        FinSi
    Fin Pour
    Retourner M
FIN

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
def Pos_Max(T, deb, fin):
    M = deb
    for i in range(deb + 1, fin + 1):
        if T[i] > T[M]:
            M = i
    return M

def Tri_Sel_Rec(T, deb, fin):
    if deb < fin:
        M = Pos_Max(T, deb, fin)
        aux = T[deb]
        T[deb] = T[M]
        T[M] = aux
        Tri_Sel_Rec(T, deb + 1, fin)
```

Tableau de déclaration des objets locaux de `Tri_Sel_Rec` :

| Objet  | Type/Nature |
| ------ | ----------- |
| M, aux | Entier      |

Le signe `@` dit que la procédure modifie le tableau de l'appelant. En Python, un tableau numpy est modifié directement : rien à retourner.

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

::: exemple Tri et dichotomie sur de petits tableaux

1. `Tri_Sel_Rec (T, 0, 4)` avec T = [3, 8, 1, 9, 5] : le maximum 9 est à l'indice 3 ; on échange T[0] et T[3] : [9, 8, 1, 3, 5].
2. On trie ensuite T[1..4] : 8 est déjà en place, puis 5 passe à l'indice 2. On obtient [9, 8, 5, 3, 1]. À l'appel (4, 4), deb < fin est faux : on s'arrête.
3. `Dichotomique (T, 0, 6, 23)` avec T = [2, 5, 8, 12, 16, 23, 38] : milieu = 3, T[3] = 12 et 23 > 12, donc appel sur (4, 6) ; milieu = 5, T[5] = 23 : Vrai.
4. Pour m = 7 : milieu = 3, appel sur (0, 2) ; milieu = 1, T[1] = 5, appel sur (2, 2) ; milieu = 2, T[2] = 8, appel sur (2, 1). Là deb > fin : Faux.

:::

::: piege
**Erreur : attendre qu'un nombre modifié dans un appel change chez l'appelant.** Une procédure reçoit un tableau T et un compteur c, puis fait `c = c + 1`. L'erreur tente parce que le tableau, lui, garde ses modifications. Mais un nombre (type simple) reste local à l'appel : pour récupérer un résultat, la fonction doit le retourner.
:::

::: propriete
La taille du sous-tableau diminue à chaque appel. La recherche dichotomique exige un tableau **trié croissant**.
Cas limite : quand le sous-tableau n'a qu'un élément (deb = fin), milieu = deb ; si m n'est pas T[deb], l'appel suivant a deb > fin et retourne Faux.
:::

::: verifie À toi : une dichotomie
Avec T = [2, 5, 8, 12, 16, 23, 38], que retourne `Dichotomique (T, 0, 6, 38)` ?

---

milieu = 3 et T[3] = 12 ; 38 > 12, donc appel sur (4, 6) : milieu = 5, T[5] = 23 ; 38 > 23, donc appel sur (6, 6) : T[6] = 38 = m. Vrai.
:::

::: retenir
Sur un tableau, un appel traite un sous-tableau T[deb..fin] plus petit que le précédent ; un tableau est modifié chez l'appelant, pas un nombre.
:::

## 🔁 Itératif ou récursif : traduire et corriger

La somme 1 + 2 + … + m peut se calculer par une boucle qui accumule, ou par `Somme` qui se rappelle. Les deux donnent le même résultat, mais ne pensent pas de la même façon.
Comment passer de l'une à l'autre, et comment repérer l'erreur dans un sous-programme récursif ?

::: definition
Le **procédé itératif** répète une action avec une boucle ; le **procédé récursif** la répète par auto-appel. Le passage du mode récursif au mode itératif s'appelle la **dérécursification**.
:::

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

| Récursif (Somme)                | Itératif (Somme_It)           |
| ------------------------------- | ----------------------------- |
| cas particulier : m = 0 rend 0  | initialisation : S ← 0        |
| cas général : m + Somme (m − 1) | corps de boucle : S ← S + i   |
| le paramètre m décroît vers 0   | le compteur i monte de 1 à m  |

Le même passage vaut pour `Factorielle` : F ← 1 reprend le cas particulier, et la boucle de 2 à n avec F ← F * i reprend le cas général. Le PGCD a aussi sa version récursive, par exemple PGCD (a, b) = PGCD (a − b, b) si a > b : voir le chapitre d'arithmétique.

```python
def Pair(n):
    if n == 0:
        return True
    elif n == 1:
        return False
    else:
        return Pair(n - 1)
```

::: exemple Trouver l'erreur dans Pair

1. On teste les cas d'arrêt : `Pair (0)` vaut Vrai et `Pair (1)` vaut Faux, ce qui est juste.
2. On teste un cas général : `Pair (2)` appelle `Pair (1)` et vaut Faux, alors que 2 est pair. La fonction est fausse.
3. La cause : `Pair (n - 1)` recopie la réponse du nombre précédent, alors que la parité change à chaque pas.
4. Correction : un nombre a la même parité que n − 2, donc `return Pair(n - 2)` (pour n ≥ 0). Alors `Pair (2)` vaut Vrai ✓ et `Pair (3)` vaut Faux ✓.

:::

::: piege
**Erreur : juger une fonction récursive sur ses seuls cas d'arrêt.** On voit que `Pair (0)` et `Pair (1)` sont justes et l'on déclare la fonction correcte. Mais le cas général peut être faux alors que les arrêts sont justes. Il faut tester au moins un appel qui passe par le cas général.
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

```python
def Pair(n):
    if n == 0:
        return True
    else:
        return Impair(n - 1)

def Impair(n):
    if n == 0:
        return False
    else:
        return Pair(n - 1)
```

`Pair (2)` appelle `Impair (1)`, qui appelle `Pair (0)` : Vrai. La grille de correction s'applique à chacune des deux fonctions : chacune a besoin d'un cas d'arrêt que les arguments atteignent.

> 🗡️ Tout module récursif se relit avec la même question : « quel est mon cas d'arrêt, et mes arguments s'en rapprochent-ils ? »

> 🏆 Porte franchie ! Tu sais lire, tracer et corriger un sous-programme qui s'appelle lui-même. Prochaine arène : les algorithmes de tri.
