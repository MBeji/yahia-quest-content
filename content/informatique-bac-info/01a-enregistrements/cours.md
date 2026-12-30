# ⚔️ Les enregistrements — une fiche pour des données de types différents

> 💡 «Un tableau range des choses du même genre ; une fiche range tout ce qu'on sait d'une seule chose.»

Ce chapitre regroupe des informations de types différents dans une seule variable, puis traite toute une liste de ces variables. Fil rouge : le tournoi d'échecs du lycée, où chaque joueur a sa fiche. On suppose acquis les tableaux, les fonctions et les procédures, et les boucles. Chaque fois, on écrit l'algorithme, puis le Python.

## 🗂️ Définir un enregistrement : une fiche, plusieurs types

Le tournoi accueille des joueurs. Pour chacun, le programme garde son nom (une chaîne), son année d'étude de 1 à 4 (un entier) et ses points (un réel). Un tableau ne convient pas : tous ses éléments ont le même type.
Comment fabriquer un type qui regroupe des informations de types différents ?

::: definition
Un **enregistrement** est un type défini par le programmeur. Il regroupe un nombre fixe d'éléments appelés **champs**, chacun avec son nom et son type, et ces types peuvent être différents.
:::

| Champ  | Type                 | Fiche de Sana |
| ------ | -------------------- | ------------- |
| nom    | Chaîne de caractères | Sana          |
| annee  | Entier               | 3             |
| points | Réel                 | 12.5          |

Chaque ligne du tableau est un champ : les deux premières colonnes décrivent le type, la troisième montre une fiche remplie.

::: exemple Déclarer le type Joueur et un objet j

1. On nomme le nouveau type, Joueur : c'est un modèle de fiche.
2. On liste les champs avec leur type : nom, annee, points.
3. On ferme la structure par `Fin`.
4. On déclare l'objet j de type Joueur : c'est lui qui recevra les valeurs.

:::

Tableau de déclaration des nouveaux types :

```
Joueur = Enregistrement
    nom : Chaîne de caractères
    annee : Entier
    points : Réel
Fin
```

Tableau de déclaration des objets :

| Objet | Type/Nature |
| ----- | ----------- |
| j     | Joueur      |

En Python, une fiche est un **dictionnaire** créé par `dict` :

```python
j = dict(nom = str, annee = int, points = float)
```

Cette seule ligne crée la fiche j avec ses trois champs. Chaque champ contient son type en attendant sa valeur.
La borne « de 1 à 4 » ne se déclare pas : annee est un Entier, et la borne se contrôle à la saisie (section suivante).

::: propriete
En algorithmique, on déclare d'abord le **type** (la liste des champs), puis l'**objet** de ce type. En Python, `dict(…)` crée directement la fiche.
Cas limite : déclarer le type ne crée aucune fiche. Sans la ligne « j : Joueur » dans le tableau des objets, il n'y a rien à remplir.
:::

::: verifie À toi : déclarer un livre
Un livre a un titre (chaîne), un nombre de pages (entier) et un indicateur « disponible » (booléen). Écrire le type Livre, puis la ligne Python qui crée la fiche liv.

---

`Livre = Enregistrement`, puis les champs `titre : Chaîne de caractères`, `pages : Entier`, `disponible : Booléen`, puis `Fin` : trois informations de types différents forment un enregistrement. En Python : `liv = dict(titre = str, pages = int, disponible = bool)`, un nom de champ suivi de son type.
:::

::: retenir
Un enregistrement regroupe des champs nommés de types différents ; on déclare le type puis l'objet, et en Python la fiche se crée avec `dict(champ = type, …)`.
:::

## 📍 Atteindre un champ : affecter, lire, écrire

La fiche j existe. Sana est en 3ᵉ année et a 12.5 points : il faut ranger ces valeurs dans la fiche, puis les relire.
Comment désigner le champ points de j, et pas un autre champ ?

::: definition
Le champ d'une fiche s'écrit **variable.champ** en algorithmique, et **variable['champ']** en Python. Un champ s'utilise comme une variable ordinaire de son type.
:::

| Opération        | Algorithmique   | Python                                  |
| ---------------- | --------------- | --------------------------------------- |
| Affecter         | j.points ← 12.5 | j['points'] = 12.5                      |
| Lire au clavier  | Lire (j.points) | j['points'] = float(input('Points : ')) |
| Écrire à l'écran | Ecrire (j.nom)  | print(j['nom'])                         |

Devant le champ, on met la **variable** (j), jamais le type (Joueur). Une fiche entière ne se lit pas, ne s'écrit pas et ne se compare pas en une seule instruction : `Lire (j)`, `Ecrire (j)` et `j > k` (k étant une autre fiche) sont invalides. On travaille champ par champ.

Les bornes d'un champ se contrôlent à la saisie, avec une boucle qui redemande la valeur :

```
Répéter
    Ecrire ("Année : ") ; Lire (j.annee)
Jusqu'à (j.annee ≥ 1) Et (j.annee ≤ 4)
```

```python
j = dict(nom = str, annee = int, points = float)
j['nom'] = input('Nom : ')
j['annee'] = int(input('Année : '))
while j['annee'] < 1 or j['annee'] > 4:
    j['annee'] = int(input('Année : '))
j['points'] = float(input('Points : '))
print(j['nom'], j['annee'], j['points'])
```

`Répéter` s'arrête quand la condition est vraie. `while` continue tant que sa condition est vraie : on y écrit donc le cas **refusé**.

::: exemple Saisir la fiche de Sana : Sana, puis 7, puis 3, puis 12.5

1. `j['nom']` reçoit la chaîne Sana.
2. `j['annee']` reçoit 7. Comme 7 > 4, la boucle redemande.
3. `j['annee']` reçoit 3 : la condition du `while` est fausse, on sort.
4. `j['points']` reçoit le réel 12.5.
5. L'écran affiche `Sana 3 12.5`.

:::

::: piege
**Erreur : lire un nombre sans le convertir.** `input` rend toujours une **chaîne**. Avec `j['points'] = input('Points : ')`, le champ contient la chaîne '12.5', et `j['points'] + 2` provoque une erreur. Il faut écrire `float(input('Points : '))`, ou `int(…)` pour un entier.
:::

::: propriete
En Python, le nom du champ s'écrit **entre apostrophes, entre crochets** : `j['points']`. Écrire `j.points` ou `j[points]` provoque une erreur.
Dans `dict(…)`, au contraire, le nom du champ s'écrit sans apostrophes.
Cas limite : les bornes 1 et 4 sont comprises, elles sont donc acceptées.
:::

::: verifie À toi : saisir un nombre de points positif
Écrire en Python la saisie du champ points de j, qui ne doit pas être négatif.

---

`j['points'] = float(input('Points : '))`, puis `while j['points'] < 0:` qui répète la même lecture : on convertit en réel, et le `while` porte sur le cas refusé.
:::

::: retenir
`variable.champ` s'écrit `variable['champ']` en Python ; un nombre lu se convertit, et ses bornes se contrôlent par une boucle.
:::

## 🪆 Un champ qui est lui-même un enregistrement

Pour l'inscription, on garde le nom du joueur et sa date de naissance : un jour, un mois, une année.
Comment ranger ces trois nombres dans un seul champ, puis atteindre l'année ?

::: definition
Un **enregistrement imbriqué** est un champ dont le type est lui-même un enregistrement. On atteint ses champs en enchaînant les noms : `variable.champ.champ`, soit `variable['champ']['champ']` en Python.
:::

::: exemple Déclarer Date, puis Inscrit

1. On décrit d'abord Date : jj, mm, aa, trois entiers.
2. On déclare ensuite Inscrit, dont le champ naissance est de type Date : Date doit déjà être connu.
3. Une fiche de type Inscrit contient donc un nom et, à l'intérieur, une date complète.

:::

```
Date = Enregistrement
    jj : Entier
    mm : Entier
    aa : Entier
Fin
Inscrit = Enregistrement
    nom : Chaîne de caractères
    naissance : Date
Fin
```

En Python, on écrit un `dict` dans le `dict` :

```python
ins = dict(nom = str, naissance = dict(jj = int, mm = int, aa = int))
```

::: piege
**Erreur : déclarer Inscrit avant Date.** On pense d'abord à la fiche principale, puis à ses détails. Mais à la ligne `naissance : Date`, le type Date n'existe pas encore. Il faut écrire Date en premier, puis Inscrit.
:::

Ainsi, `ins.naissance.aa ← 2008` range une année dans la date de la fiche ins. En Python :

```python
ins['naissance']['aa'] = 2008
print(ins['naissance']['aa'])
```

::: verifie À toi : lire le mois de naissance
Avec cette fiche ins, écrire en Python la saisie contrôlée du mois de naissance, de 1 à 12.

---

`ins['naissance']['mm'] = int(input('Mois : '))`, puis `while ins['naissance']['mm'] < 1 or ins['naissance']['mm'] > 12:` qui répète la même lecture : on descend dans naissance puis dans mm, on convertit en entier, et le `while` porte sur le cas refusé.
:::

::: retenir
Un champ peut être un enregistrement, déclaré avant celui qui le contient ; on enchaîne les noms, `ins['naissance']['aa']`.
:::

## 🧬 Copier une fiche et la passer en paramètre

Le comité veut essayer un bonus de 2 points sur une **copie** de la fiche de Sana, sans toucher à l'original.
Comment obtenir une deuxième fiche, indépendante de la première ?

::: propriete
En algorithmique, `k ← j` recopie **tous les champs** de j dans k (même type). En Python, `k = j` ne copie **rien** : k et j deviennent deux noms de la même fiche. Pour copier en Python, on crée k, puis on recopie **champ par champ**.
:::

```
k ← j
k.points ← k.points + 2
```

```python
j = dict(nom = 'Sana', annee = 3, points = 12.5)
k = dict(nom = str, annee = int, points = float)
k['nom'] = j['nom']
k['annee'] = j['annee']
k['points'] = j['points']
k['points'] = k['points'] + 2
print(j['points'], k['points'])
```

::: exemple Exécuter la copie à la main

1. j contient Sana, 3, 12.5.
2. `k = dict(…)` crée une **seconde** fiche, distincte de j.
3. Les trois affectations recopient les valeurs une à une.
4. `k['points']` passe de 12.5 à 14.5, dans la fiche k seulement.
5. L'écran affiche `12.5 14.5`.

:::

::: piege
**Erreur : écrire `k = j` pour copier.** L'algorithme dit `k ← j`, et on le traduit mot à mot. Mais en Python, il n'y a alors qu'une seule fiche : après `k['points'] = k['points'] + 2`, `print(j['points'], k['points'])` affiche `14.5 14.5`. La fiche originale est modifiée. Il faut recopier champ par champ.
:::

Si a et b sont deux fiches de type Inscrit, `b['naissance'] = a['naissance']` ne copie pas la date : elles la partagent. On recopie aussi jj, mm et aa un par un.

Une fiche peut aussi être un **paramètre**. La procédure Bonifier ajoute 2 points à la fiche reçue :

```
Procédure Bonifier (@j : Joueur)
DEBUT
    j.points ← j.points + 2
FIN
```

```python
def Bonifier(j):
    j['points'] = j['points'] + 2

a = dict(nom = 'Omar', annee = 2, points = 9)
Bonifier(a)
print(a['points'])
```

En algorithmique, `@` signale un paramètre que la procédure modifie chez l'appelant. Sans `@`, la fiche de l'appelant reste inchangée.
En Python, une fiche (un dictionnaire) est toujours passée **par référence** : la procédure modifie la fiche a elle-même, et l'écran affiche 11.
Mais écrire `j = dict(…)` **dans** la procédure fait désigner à j une autre fiche : la fiche de l'appelant n'est alors plus touchée par la suite.

::: verifie À toi : dire ce qui change
On appelle `Bonifier(a)` deux fois de suite, avec a['points'] égal à 9 au départ. Que vaut a['points'] ensuite ?

---

13 : la procédure reçoit la fiche a elle-même, pas une copie. Le premier appel la fait passer de 9 à 11, le second de 11 à 13.
:::

::: retenir
`k ← j` recopie tous les champs, mais en Python `k = j` ne copie pas : on recopie champ par champ, et une fiche passée en paramètre est modifiée chez l'appelant (`@` en algorithmique).
:::

## 📋 Le vecteur d'enregistrements : une fiche par case

Le tournoi compte N joueurs, avec 2 ≤ N ≤ 40. Il faut mémoriser N fiches, puis les parcourir.
Comment déclarer ce tableau, et comment atteindre un champ d'une de ses cases ?

::: definition
Un **vecteur d'enregistrements** est un tableau dont chaque élément est un enregistrement du même type. `T[i]` désigne la fiche d'indice i, et `T[i].champ` (en Python `T[i]['champ']`) l'un de ses champs. Les indices vont de 0 à N − 1.
:::

| i   | T[i].nom | T[i].annee | T[i].points |
| --- | -------- | ---------- | ----------- |
| 0   | Sana     | 3          | 12.5        |
| 1   | Omar     | 2          | 9           |
| 2   | Lina     | 3          | 14          |
| 3   | Yassine  | 4          | 11.5        |

Une ligne est une fiche `T[i]`, une colonne est un champ : `T[2].points` vaut 14.

Tableaux de déclaration :

```
Tab = Tableau de 40 Joueur
```

| Objet | Type/Nature |
| ----- | ----------- |
| T     | Tab         |
| N, nb | Entier      |
| p     | Réel        |

En Python, on crée le tableau, puis **une nouvelle fiche dans chaque case** :

```python
from numpy import array
N = 3
T = array([dict()] * N)
for i in range(N):
    T[i] = dict(nom = str, annee = int, points = float)
```

::: exemple Ranger Yassine dans la quatrième case

1. La quatrième case est T[3], car les indices commencent à 0.
2. La boucle a déjà créé une fiche dans cette case : on remplit ses champs.
3. `T[3]['nom'] = 'Yassine'` puis `T[3]['points'] = 11.5` : on choisit la case, puis le champ.
4. T[0], T[1] et T[2] sont d'autres fiches : elles ne changent pas.

:::

::: piege
**Erreur : remplir les champs juste après `array([dict()] * N)`.** On croit avoir N fiches vides. En réalité, il n'y a qu'**une seule fiche**, répétée N fois : écrire `T[0]['nom']` change aussi `T[1]['nom']`. Il faut créer la fiche de chaque case, dans la boucle, par `T[i] = dict(…)`.
:::

::: verifie À toi : préparer dix fiches de livres
Écrire les lignes Python qui créent un tableau L de 10 fiches de livres (titre, pages), une par case.

---

`L = array([dict()] * 10)`, puis, dans `for i in range(10):`, `L[i] = dict(titre = str, pages = int)` : dict est appelé à chaque tour, donc chaque case reçoit sa propre fiche.
:::

::: retenir
Dans un vecteur d'enregistrements, les indices vont de 0 à N − 1, on écrit `T[i]['champ']`, et chaque case reçoit sa propre fiche par `T[i] = dict(…)`.
:::

## 📊 Saisir toutes les fiches : une procédure

Avant le tournoi, l'arbitre doit taper le nom, l'année et les points de chacun des N joueurs.
Comment écrire une seule fois la saisie, et garder les fiches après l'appel ?

```
Procédure Saisir (@T : Tab, N : Entier)
DEBUT
    Pour i de 0 à N - 1 Faire
        Ecrire ("Nom : ") ; Lire (T[i].nom)
        Répéter
            Ecrire ("Année : ") ; Lire (T[i].annee)
        Jusqu'à (T[i].annee ≥ 1) Et (T[i].annee ≤ 4)
        Ecrire ("Points : ") ; Lire (T[i].points)
    Fin Pour
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i     | Entier      |

```python
def Saisir(T, N):
    for i in range(N):
        T[i] = dict(nom = str, annee = int, points = float)
        T[i]['nom'] = input('Nom : ')
        T[i]['annee'] = int(input('Année : '))
        while T[i]['annee'] < 1 or T[i]['annee'] > 4:
            T[i]['annee'] = int(input('Année : '))
        T[i]['points'] = float(input('Points : '))
```

::: exemple Appeler Saisir(T, 2)

1. Au tour i = 0, la procédure crée la fiche T[0], puis lit ses trois champs.
2. Au tour i = 1, elle fait de même pour T[1].
3. À la sortie, le programme principal retrouve les deux fiches dans T : le tableau est passé par référence.

:::

::: verifie À toi : ajouter un contrôle
Un nom vide doit être refusé. Quelles lignes Python ajouter dans la boucle, après la lecture du nom ?

---

`while T[i]['nom'] == '':` puis, en retrait, `T[i]['nom'] = input('Nom : ')` : on redemande tant que la valeur est refusée, pour la fiche du tour en cours.
:::

::: retenir
Saisir crée et remplit les fiches une à une ; le vecteur est modifié, d'où `@` dans l'en-tête algorithmique.
:::

## 🧮 Compter et donner un pourcentage

Les fiches sont saisies. Le comité veut la part des joueurs de 3ᵉ année. Comment compter les fiches qui vérifient un critère ?

```
Fonction Compter (T : Tab, N, a : Entier) : Entier
DEBUT
    nb ← 0
    Pour i de 0 à N - 1 Faire
        Si T[i].annee = a Alors
            nb ← nb + 1
        FinSi
    Fin Pour
    Retourner nb
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i, nb | Entier      |

L'algorithme principal :

```
Répéter
    Ecrire ("Nombre de joueurs : ") ; Lire (N)
Jusqu'à (N ≥ 2) Et (N ≤ 40)
Saisir (T, N)
nb ← Compter (T, N, 3)
p ← nb * 100 / N
```

En Python, avec la procédure Saisir de la section précédente :

```python
from numpy import array

def Compter(T, N, a):
    nb = 0
    for i in range(N):
        if T[i]['annee'] == a:
            nb = nb + 1
    return nb

N = int(input('Nombre de joueurs : '))
while N < 2 or N > 40:
    N = int(input('Nombre de joueurs : '))
T = array([dict()] * N)
Saisir(T, N)
nb = Compter(T, N, 3)
p = nb * 100 / N
print(nb, 'joueur(s) de 3ème année :', p, '%')
```

::: exemple Exécuter avec les quatre joueurs du tableau

1. L'utilisateur tape 1, puis 50, puis 4 : 1 et 50 sont refusés, N vaut 4.
2. `Saisir(T, 4)` remplit T[0] à T[3].
3. `Compter(T, 4, 3)` retourne 2 (T[0] et T[2]), et p vaut 2 × 100 / 4, soit 50.0.

:::

::: methode
**Compter :** partir de nb = 0, parcourir les indices de 0 à N − 1, ajouter 1 à chaque fiche qui vérifie le critère. Pourcentage : `nb * 100 / N`. Cas limite : un comptage peut valoir 0. Avant de diviser par nb, par exemple pour une moyenne, on teste nb ≠ 0.
:::

::: verifie À toi : changer de critère
Quelle ligne de Compter faut-il changer pour compter les joueurs qui ont au moins 10 points, et quel nombre obtient-on sur le tableau ?

---

On remplace `if T[i]['annee'] == a:` par `if T[i]['points'] >= 10:` : le critère porte sur le champ points de la fiche d'indice i. 12.5, 14 et 11.5 conviennent, 9 non : la fonction retourne 3.
:::

::: retenir
On compte en partant de 0, fiche par fiche, et le pourcentage vaut `nb * 100 / N`.
:::

## 🔎 Chercher dans un vecteur : s'arrêter au bon endroit

Le comité veut retrouver la fiche d'Omar, sans savoir s'il est inscrit.
Comment s'arrêter sur la bonne case, et savoir à la sortie si on l'a trouvé ?

```
i ← 0
Tant que (i < N) Et (T[i].nom ≠ "Omar") Faire
    i ← i + 1
Fin Tant que
Si i < N Alors
    Ecrire ("Trouvé à l'indice ", i)
Sinon
    Ecrire ("Absent")
FinSi
```

```python
i = 0
while i < N and T[i]['nom'] != 'Omar':
    i = i + 1
if i < N:
    print("Trouvé à l'indice", i)
else:
    print('Absent')
```

::: exemple Chercher Omar, puis Hedi, parmi les quatre joueurs

1. Pour Omar : T[0].nom est Sana, i passe à 1. T[1].nom est Omar : la condition devient fausse, on sort avec i = 1.
2. Comme 1 < 4, on affiche `Trouvé à l'indice 1`.
3. Pour Hedi : aucun nom ne convient, i monte jusqu'à 4. Alors `i < N` est faux et la boucle s'arrête.
4. Comme 4 n'est pas inférieur à 4, on affiche `Absent` : i = N signifie absent.

:::

::: piege
**Erreur : lire T[i] après la boucle sans tester i.** La boucle est finie, on croit que i désigne la fiche cherchée. Mais elle s'arrête aussi quand le tableau est épuisé : i vaut alors N, et `T[i]` n'existe pas. Il faut d'abord tester `i < N`.
:::

::: methode
**Recherche séquentielle d'une fiche.**

1. Partir de i ← 0.
2. Avancer tant que (i < N) Et (T[i].champ ≠ valeur cherchée). Le test `i < N` s'écrit **en premier** : Python évalue `and` de gauche à droite et ne lit pas T[i] quand `i < N` est faux.
3. À la sortie, tester i < N : vrai, la fiche cherchée est T[i] ; faux, elle est absente.

Cas limite : si la valeur est dans plusieurs fiches, la boucle s'arrête sur la première.
:::

::: verifie À toi : chercher Lina
Dans le tableau des quatre joueurs, que vaut i à la sortie quand on cherche Lina, et qu'affiche-t-on ?

---

T[0].nom (Sana) et T[1].nom (Omar) diffèrent de Lina : i passe à 1 puis à 2. T[2].nom est Lina, on sort avec i = 2. Comme 2 < 4, on affiche `Trouvé à l'indice 2`.
:::

::: retenir
La recherche s'arrête sur la première fiche trouvée, ou à i = N quand elle est absente ; on teste i < N avant de lire T[i].
:::

> 🏆 Les fiches n'ont plus de secret : tu sais les déclarer, les copier et en traiter toute une liste.
