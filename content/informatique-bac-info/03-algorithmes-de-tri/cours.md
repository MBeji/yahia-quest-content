# ⚔️ Les algorithmes de tri — mettre de l'ordre dans les données

> 💡 «Trier, c'est payer une fois pour que chaque recherche, ensuite, coûte beaucoup moins.»

Un tableau en désordre cache ses plus petites valeurs au hasard des cases ; un tableau trié les livre à la première case. Ce chapitre présente huit notions : ce qu'est un tri, les méthodes par sélection et à bulles (des rappels), par insertion et de Shell, le comptage et la création, puis le tri de fiches selon un champ et selon deux champs. Chaque méthode est écrite en algorithme puis en Python, et les tableaux ont des indices qui commencent à 0.

## 📊 Trier : un ordre, deux familles

Le classement d'une classe, les contacts d'un téléphone rangés de A à Z, les prix du moins cher au plus cher : à chaque fois, une suite d'éléments est rangée selon un ordre.
Mais un tableau de 40 moyennes en mémoire et un fichier de 10 millions de lignes se trient-ils de la même façon ?

::: definition
**Trier**, c'est ranger une suite d'éléments dans un ordre donné : croissant, décroissant ou alphabétique. C'est possible dès que l'ensemble est muni d'un **ordre total** : deux éléments quelconques sont toujours comparables.
**Tri interne** : méthode pour une masse de données limitée, stockée en mémoire centrale (un tableau).
**Tri externe** : méthode pour de grandes masses de données, stockées dans des fichiers.
:::

Le tableau trié contient les mêmes valeurs que le tableau de départ. Les tris de ce chapitre ont en commun le type Tab, la procédure Permuter, qui échange les cases i et j, et un import.

| Nouveau type                |
| --------------------------- |
| Tab = Tableau de 100 Entier |

```
Procédure Permuter (@T : Tab, i, j : Entier)
DEBUT
    aux ← T[i]
    T[i] ← T[j]
    T[j] ← aux
FIN
```

| Objet local | Type/Nature |
| ----------- | ----------- |
| aux         | Entier      |

```python
from numpy import array

def Permuter(T, i, j):
    aux = T[i]
    T[i] = T[j]
    T[j] = aux
```

En Python, un tableau passé à une procédure est modifié directement : pas besoin de le rendre.

::: exemple Classer trois situations

1. Trente prénoms lus dans un tableau sont rangés de A à Z : les données sont en mémoire centrale, dans un tableau, donc **tri interne**, ordre alphabétique.
2. Un fichier de 10 millions d'opérations ne tient pas en mémoire : **tri externe**, que ce chapitre ne traite pas.
3. Pour [12, 7, 9], l'ordre croissant donne [7, 9, 12] et l'ordre décroissant [12, 9, 7] : ce sont les mêmes trois valeurs, donc le tri n'ajoute ni ne retire rien ✓.

:::

::: piege
**Erreur : déclarer « non trié » un tableau décroissant.** On lit [12, 9, 7] et l'on dit « il n'est pas trié, 12 passe avant 9 ». L'erreur tente parce que l'ordre croissant est celui auquel on pense par défaut. Mais « trié » se juge par rapport à l'ordre demandé : [12, 9, 7] est trié décroissant, et c'est le tableau [7, 9, 12] qui serait « à l'envers » pour ce tri.
:::

::: propriete
Un tri conserve les valeurs : le tableau obtenu est le tableau de départ réarrangé. Le sens du tri est fixé par le test de comparaison utilisé.
Au bac, pour trier un fichier, on passe par la mémoire centrale : on le charge dans un tableau, on trie le tableau, puis on réécrit le fichier.
Cas limite : des valeurs égales ne gênent pas, [3, 5, 5, 8] est trié croissant ; un tableau d'un seul élément est trié d'office.
:::

::: verifie À toi : la famille du tri
Un programme trie les 25 prénoms d'une classe lus dans un tableau, un autre trie les 8 millions d'enregistrements d'un fichier. Quelle famille pour chacun ?

---

Les 25 prénoms sont triés dans un tableau, en mémoire centrale : tri interne. Les 8 millions d'enregistrements restent dans un fichier pendant le tri : tri externe. L'endroit où sont les données **pendant le tri** décide de la famille.
:::

::: retenir
Trier, c'est ranger les mêmes valeurs dans un ordre donné ; le tri interne travaille sur un tableau en mémoire centrale, le tri externe sur de grands fichiers.
:::

## 🎯 Le tri par sélection

Pour ranger six élèves par taille, on cherche le plus petit, on le place en tête, puis on recommence avec ceux qui restent.
Sur un tableau, où l'on ne sait qu'échanger deux cases, comment faire ?

::: definition
Le **tri par sélection** : au tour i, on cherche la position du plus petit élément de T[i..n − 1] et on l'échange avec T[i]. Après n − 1 tours (i de 0 à n − 2), le tableau est trié, car le dernier élément est alors forcément le plus grand. La fonction Pos_Min (T, p, n) rend l'**indice** du plus petit élément de T[p..n − 1].
:::

```
Fonction Pos_Min (T : Tab, p, n : Entier) : Entier
DEBUT
    m ← p
    Pour i de p + 1 à n - 1 Faire
        Si T[i] < T[m] Alors
            m ← i
        FinSi
    Fin Pour
    Retourner m
FIN

Procédure Tri_Selection (@T : Tab, n : Entier)
DEBUT
    Pour i de 0 à n - 2 Faire
        m ← Pos_Min (T, i, n)
        Si m ≠ i Alors
            Permuter (T, i, m)
        FinSi
    Fin Pour
FIN
```

Au bac, chaque module est accompagné du tableau de ses objets locaux :

| Module        | Objets locaux | Type/Nature |
| ------------- | ------------- | ----------- |
| Pos_Min       | m, i          | Entier      |
| Tri_Selection | i, m          | Entier      |

```python
def Pos_Min(T, p, n):
    m = p
    for i in range(p + 1, n):
        if T[i] < T[m]:
            m = i
    return m

def Tri_Selection(T, n):
    for i in range(0, n - 1):
        m = Pos_Min(T, i, n)
        if m != i:
            Permuter(T, i, m)
```

::: exemple Suivre le tri de [27, 9, 34, 5, 18, 12]

1. Tour 0 (`range(0, n - 1)` va de 0 à n − 2) : le plus petit de T[0..5] est 5, à l'indice 3 ; on l'échange avec T[0] : [5, 9, 34, 27, 18, 12].
2. Tour 1 : le plus petit de T[1..5] est 9, déjà à l'indice 1 ; m = i, aucun échange. Tour 2 : 12 (indice 5) prend l'indice 2 : [5, 9, 12, 27, 18, 34]. Tour 3 : 18 (indice 4) prend l'indice 3 : [5, 9, 12, 18, 27, 34].
3. Tour 4 : 27 est déjà à l'indice 4 : le tableau est trié après n − 1 = 5 tours ✓.

:::

::: propriete
Il y a n − 1 tours et au plus un échange par tour ; après le tour i, les i + 1 plus petits éléments sont à leur place définitive. Cas limite : un tableau déjà trié fait quand même les n − 1 recherches.
:::

::: verifie À toi : deux tours de sélection
Que contient T = [6, 9, 2, 5, 3] après les tours i = 0 et i = 1 du tri par sélection ?

---

Tour 0 : le plus petit de T[0..4] est 2, à l'indice 2 ; on l'échange avec T[0] et T devient [2, 9, 6, 5, 3]. Tour 1 : le plus petit de T[1..4] est 3, à l'indice 4 ; on l'échange avec T[1] et T devient [2, 3, 6, 5, 9]. La recherche du tour 1 commence à l'indice 1 et ignore la case 0.
:::

::: retenir
Le tri par sélection place au tour i le minimum de T[i..n − 1] à l'indice i par un échange ; il fait n − 1 tours.
:::

## 🫧 Le tri à bulles

Dans une file d'élèves, deux voisins mal rangés (le plus grand devant le plus petit) échangent leur place.
En parcourant la file plusieurs fois de cette façon, que garantit un parcours, et quand peut-on s'arrêter ?

::: definition
Le **tri à bulles** compare les valeurs **voisines** T[j] et T[j + 1] et les **permute** si elles ne sont pas dans le bon ordre. Après un passage, la plus grande valeur est dans la dernière case examinée : le passage suivant porte sur les cases restantes. L'algorithme s'arrête quand un passage ne fait aucune permutation.
Au pire des cas, il faut n passages : n − 1 qui permutent, puis un n-ième passage vide qui constate qu'il n'y a plus de permutation. La variable fin est l'indice de la dernière case examinée par le passage.
:::

```
Procédure Tri_Bulles (@T : Tab, n : Entier)
DEBUT
    fin ← n - 1
    Répéter
        echange ← Faux
        Pour j de 0 à fin - 1 Faire
            Si T[j] > T[j + 1] Alors
                Permuter (T, j, j + 1)
                echange ← Vrai
            FinSi
        Fin Pour
        fin ← fin - 1
    Jusqu'à Non echange
FIN
```

```python
def Tri_Bulles(T, n):
    fin = n - 1
    echange = True
    while echange:
        echange = False
        for j in range(0, fin):
            if T[j] > T[j + 1]:
                Permuter(T, j, j + 1)
                echange = True
        fin = fin - 1
```

| Objets locaux | Type/Nature |
| ------------- | ----------- |
| fin, j        | Entier      |
| echange       | Booléen     |

Python n'a pas de boucle Répéter. La condition du `while` est une condition de **continuation** : « Jusqu'à Non echange » devient `while echange`, et l'on met echange à True avant la boucle pour y entrer.

::: exemple Suivre le tri de [6, 4, 9, 2, 7]

1. Passage 1 (fin = 4) : 6 > 4 permute, 6 < 9 non, 9 > 2 permute, 9 > 7 permute. T = [4, 6, 2, 7, 9] et le 9 est à sa place.
2. Passage 2 (fin = 3) : 4 < 6 non, 6 > 2 permute, 6 < 7 non. T = [4, 2, 6, 7, 9].
3. Passage 3 (fin = 2) : 4 > 2 permute, 4 < 6 non. T = [2, 4, 6, 7, 9].
4. Passage 4 (fin = 1) : aucune permutation, donc echange reste faux et la boucle s'arrête : 4 passages ✓.

:::

::: piege
**Erreur : croire que la plus petite valeur remonte aussi vite que la plus grande.** On pense qu'après un passage, la plus petite valeur est en tête. L'erreur tente par symétrie avec la plus grande. Mais les comparaisons avancent dans un seul sens : la plus grande voyage jusqu'au bout en un passage, la plus petite n'avance que d'une case vers le début par passage. Pour [2, 3, 4, 5, 1], un passage donne [2, 3, 4, 1, 5] : le 1 n'a avancé que d'une case, et il faut 5 passages au total.
:::

::: propriete
L'ordre dépend du test : permuter quand T[j] > T[j + 1] trie en ordre croissant, permuter quand T[j] < T[j + 1] trie en ordre décroissant. Après k passages, les k plus grandes valeurs (en ordre croissant) sont en fin de tableau.
Cas limite : un tableau déjà trié se termine en un seul passage.
:::

::: verifie À toi : compter les passages
Combien de passages (le dernier, sans permutation, compris) le tri à bulles fait-il sur T = [5, 1, 4, 2, 3] ?

---

Passage 1 : T = [1, 4, 2, 3, 5]. Passage 2 : 4 > 2 puis 4 > 3 permutent, T = [1, 2, 3, 4, 5]. Passage 3 : aucune permutation, la boucle s'arrête. Il y a donc 3 passages, dont le dernier ne sert qu'à vérifier.
:::

::: retenir
Le tri à bulles permute les voisins mal rangés ; chaque passage fixe la plus grande valeur restante, et il s'arrête au premier passage sans permutation.
:::

## 🃏 Le tri par insertion

Tu tiens une main de cartes : tu prends la carte suivante et tu la glisses à sa place parmi celles déjà triées, en poussant les plus grandes vers la droite.
Comment faire la même chose dans un tableau ?

::: definition
Le **tri par insertion** insère, au tour i (i de 1 à n − 1), l'élément T[i] à sa place dans T[0..i − 1], qui est déjà trié. L'insertion comprend trois actions : (1) sauvegarder T[i] dans une variable **Tmp** ; (2) **décaler** d'une case vers la droite les éléments T[i − 1], T[i − 2], … tant qu'ils sont supérieurs à Tmp ; (3) ranger Tmp dans la case libérée, T[j + 1].
:::

```
Procédure Tri_Insertion (@T : Tab, n : Entier)
DEBUT
    Pour i de 1 à n - 1 Faire
        Tmp ← T[i]
        j ← i - 1
        Tant que (j ≥ 0) Et (T[j] > Tmp) Faire
            T[j + 1] ← T[j]
            j ← j - 1
        Fin Tant que
        T[j + 1] ← Tmp
    Fin Pour
FIN
```

```python
def Tri_Insertion(T, n):
    for i in range(1, n):
        Tmp = T[i]
        j = i - 1
        while j >= 0 and T[j] > Tmp:
            T[j + 1] = T[j]
            j = j - 1
        T[j + 1] = Tmp
```

| Objets locaux | Type/Nature |
| ------------- | ----------- |
| i, j, Tmp     | Entier      |

| i      | Tmp | Éléments décalés | Tableau après le tour |
| ------ | --- | ---------------- | --------------------- |
| départ |     |                  | [14, 6, 21, 3, 9]     |
| 1      | 6   | 14               | [6, 14, 21, 3, 9]     |
| 2      | 21  | aucun            | [6, 14, 21, 3, 9]     |
| 3      | 3   | 21, 14, 6        | [3, 6, 14, 21, 9]     |
| 4      | 9   | 21, 14           | [3, 6, 9, 14, 21]     |

::: exemple Suivre le tour i = 3

1. Au début, T[0..2] = [6, 14, 21] est trié. On sauvegarde Tmp ← T[3], donc Tmp = 3, car la case 3 va être recouverte.
2. j part de 2 : 21 > 3, on le copie en case 3 ; 14 > 3, on le copie en case 2 ; 6 > 3, on le copie en case 1. Alors j vaut −1 : j ≥ 0 est faux et la boucle s'arrête. Sans ce test `j >= 0`, Python lirait T[−1], la **dernière** case, sans signaler d'erreur. Règle sûre : l'écrire en premier, car en algorithmique T[−1] n'existe pas.
3. On range T[j + 1] ← Tmp, soit T[0] ← 3 : T = [3, 6, 14, 21, 9] ✓.

:::

::: piege
**Erreur : décaler sans avoir sauvegardé T[i].** On décale tout de suite les éléments pour faire de la place à T[i]. L'erreur tente parce que le décalage semble suffire. Mais la première recopie écrase T[i] : pour [14, 6], elle donne [14, 14] et le 6 est perdu, il n'y a plus rien à ranger. Tmp garde la valeur à l'abri jusqu'à l'action 3.
:::

::: propriete
Si le tableau est presque trié, très peu d'éléments sont décalés et l'insertion est efficace. En moyenne, elle est d'ordre n² (deux boucles imbriquées) : chaque recopie ne déplace une valeur que d'une case.
Cas limite : un tableau déjà trié ne décale rien ; un tableau en ordre strictement décroissant décale i éléments au tour i, le pire des cas.
:::

::: verifie À toi : des tours d'insertion
Pour T = [18, 7, 25, 11], que contient T après le tour i = 2, et combien d'éléments décale le tour i = 3 ?

---

Tour 1 : Tmp = 7, on décale 18, T = [7, 18, 25, 11]. Tour 2 : Tmp = 25, 18 < 25 donc rien ne bouge, T = [7, 18, 25, 11]. Tour 3 : Tmp = 11, on décale 25 puis 18 (7 < 11 arrête la boucle), soit 2 éléments, et T devient [7, 11, 18, 25].
:::

::: retenir
Le tri par insertion sauvegarde T[i] dans Tmp, décale vers la droite les éléments plus grands, puis range Tmp dans la case libérée.
:::

## 🐚 Le tri Shell

Avec l'insertion, une petite valeur située au bout d'un tableau de 1 000 cases avance d'une case à la fois : jusqu'à 999 décalages pour elle seule.
Peut-on la faire sauter plus loin d'un coup ?

::: definition
Le **tri Shell** (Donald Shell, 1959) est une variante du tri par insertion : on trie séparément, par insertion, les **sous-vecteurs** formés des éléments distants de p cases, où p est le **pas**, puis on diminue p jusqu'à 1. Le dernier passage (p = 1) est l'insertion simple, sur un tableau déjà dégrossi. **Suite des pas** : p ← 3p + 1 donne 1, 4, 13, 40, 121, … On monte tant que p < n, puis on redescend par p ← p Div 3.
:::

```
Procédure Tri_Shell (@T : Tab, n : Entier)
DEBUT
    p ← 0
    Tant que p < n Faire
        p ← 3 * p + 1
    Fin Tant que
    Tant que p > 1 Faire
        p ← p Div 3
        Pour i de p à n - 1 Faire
            valeur ← T[i]
            j ← i
            Tant que (j ≥ p) Et (T[j - p] > valeur) Faire
                T[j] ← T[j - p]
                j ← j - p
            Fin Tant que
            T[j] ← valeur
        Fin Pour
    Fin Tant que
FIN
```

```python
def Tri_Shell(T, n):
    p = 0
    while p < n:
        p = 3 * p + 1
    while p > 1:
        p = p // 3
        for i in range(p, n):
            valeur = T[i]
            j = i
            while j >= p and T[j - p] > valeur:
                T[j] = T[j - p]
                j = j - p
            T[j] = valeur
```

| Objets locaux   | Type/Nature |
| --------------- | ----------- |
| p, i, j, valeur | Entier      |

::: exemple Un passage de pas 4 sur 10 éléments

1. Les pas (Div s'écrit `//` ; avec `/`, p serait un réel et `range(p, n)` une erreur) : p vaut 0, 1, 4, 13 ; 13 n'est pas inférieur à n = 10, la montée s'arrête. La descente donne 13 Div 3 = 4, puis 4 Div 3 = 1 : on utilise les pas 4 puis 1.
2. T = [23, 8, 41, 15, 4, 30, 12, 27, 6, 19]. Pas 4, sous-vecteurs : indices {0, 4, 8} = (23, 4, 6), {1, 5, 9} = (8, 30, 19), {2, 6} = (41, 12), {3, 7} = (15, 27). Chacun est trié par insertion : (4, 6, 23), (8, 19, 30), (12, 41), et (15, 27) ne change pas. T = [4, 8, 12, 15, 6, 19, 41, 27, 23, 30].
3. Pas 1 : insertion simple, 7 décalages seulement ; T = [4, 6, 8, 12, 15, 19, 23, 27, 30, 41] ✓. Avec 4 décalages au pas 4, le total est 11, contre 25 pour l'insertion seule.

:::

::: piege
**Erreur : s'arrêter après le pas 4.** On voit que les plus grandes valeurs sont allées vers la fin et l'on juge le tableau trié. L'erreur tente parce que le désordre a beaucoup diminué. Mais le pas 4 ne compare que des cases distantes de 4 : dans [4, 8, 12, 15, 6, 19, …], le 6 est derrière 15, 12 et 8 sans jamais avoir été comparé à eux. Seul le pas 1, qui compare les voisins, garantit un tableau trié.
:::

::: verifie À toi : la suite des pas
Quels pas le tri Shell utilise-t-il, dans l'ordre, pour n = 13 ? Et pour n = 14 ?

---

Pour n = 13, la montée s'arrête sur 13, qui n'est pas inférieur à 13 : les pas sont 4, 1. Pour n = 14, la montée continue jusqu'à 40 : les pas sont 13, 4, 1. Le premier pas est le plus grand terme de la suite **strictement** inférieur à n.
:::

::: retenir
Le tri Shell applique l'insertion à des sous-vecteurs de pas p décroissant (3p + 1 vers le haut, Div 3 vers le bas) et finit toujours par le pas 1.
:::

## 🏅 Rang, comptage et création

Un professeur veut le classement de sa classe sans toucher à la liste d'origine : ni échange, ni décalage.
Peut-on construire un second tableau, trié, à côté du premier ?

::: definition
Le **rang** d'une valeur, dans un classement du plus grand au plus petit, vaut 1 plus le nombre de valeurs **strictement supérieures**. Deux valeurs égales ont le même rang (ex æquo).
Le **tri par comptage** range chaque élément de T, dans un tableau résultat R, à l'indice égal au nombre d'éléments **strictement inférieurs** (valeurs distinctes). Il est différent du tri comptage du chapitre facultatif.
Le **tri par création** remplit R case après case : à chaque fois, il cherche le plus petit élément de T pas encore pris, le recopie, puis le marque comme pris.
:::

```
Procédure Tri_Comptage (T : Tab, @R : Tab, n : Entier)
DEBUT
    Pour i de 0 à n - 1 Faire
        nb ← 0
        Pour j de 0 à n - 1 Faire
            Si T[j] < T[i] Alors
                nb ← nb + 1
            FinSi
        Fin Pour
        R[nb] ← T[i]
    Fin Pour
FIN
```

| Module       | Objets locaux | Type/Nature |
| ------------ | ------------- | ----------- |
| Tri_Comptage | i, j, nb      | Entier      |

```python
def Tri_Comptage(T, R, n):
    for i in range(0, n):
        nb = 0
        for j in range(0, n):
            if T[j] < T[i]:
                nb = nb + 1
        R[nb] = T[i]
```

::: exemple Calculer des rangs, puis trier sans déplacer

1. Moyennes : Amel 14,5 ; Bilel 12 ; Chaima 16 ; Dali 14,5 ; Emna 9,75. Chaima n'a personne au-dessus : rang 1 ; Amel et Dali n'ont que Chaima au-dessus : rang 2 (ex æquo). Bilel a trois élèves au-dessus : rang 4. Il n'y a pas de rang 3, et Emna a le rang 5.
2. Comptage de T = [17, 4, 12, 9, 25, 1] : 17 a 4 valeurs inférieures, donc il va à l'indice 4 de R ; 4 à l'indice 1 ; 12 à l'indice 3 ; 9 à l'indice 2 ; 25 à l'indice 5 ; 1 à l'indice 0.
3. R = [1, 4, 9, 12, 17, 25] ✓. T n'a pas changé : on a seulement compté.
4. Création sur le même T : le premier minimum est 1 (indice 5), recopié en R[0] et marqué pris ; le suivant est 4, recopié en R[1] ; et ainsi de suite jusqu'à 25.

:::

::: piege
**Erreur : compter avec ≥ au lieu de > pour un rang.** On compte les élèves « au moins aussi bons ». L'erreur tente parce que cela semble équitable. Mais l'élève se compte lui-même : Chaima obtient 2 au lieu de 1. De plus Amel et Dali se comptent mutuellement et reçoivent le rang 4 au lieu de 2. Le rang compte seulement ceux qui sont strictement meilleurs.
:::

::: propriete
Comptage et création laissent T intact mais utilisent un second tableau de même taille. La création accepte les valeurs égales ; le comptage, sous cette forme, les exige distinctes.
Cas limite : pour [5, 5, 2], les deux 5 ont une seule valeur inférieure et visent la même case R[1] ; la case R[2] n'est jamais remplie.
:::

::: verifie À toi : une position par comptage
Pour T = [30, 11, 45, 8, 27], à quel indice de R le comptage range-t-il 27, et quel est le rang de 27 dans un classement du plus grand au plus petit ?

---

Deux valeurs sont strictement inférieures à 27 (11 et 8) : indice 2 de R. Deux valeurs lui sont strictement supérieures (30 et 45) : rang 1 + 2 = 3. L'indice part de 0, le rang part de 1.
:::

::: retenir
Le comptage range T[i] à l'indice « nombre de valeurs strictement inférieures » ; la création recopie à chaque tour le plus petit élément pas encore pris ; le rang vaut 1 plus le nombre de valeurs strictement supérieures.
:::

## 📇 Trier des fiches selon un champ

Le lycée a une fiche par élève : un nom et une moyenne. Il veut la liste de la meilleure moyenne à la plus faible.
Que compare-t-on, et que déplace-t-on ?

::: definition
Pour trier un tableau d'enregistrements selon un champ, appelé **clé** du tri, on **compare la clé** (T[j].moy) et on **déplace la fiche entière** (T[j]). N'importe quelle méthode de tri convient.
:::

| Nouveaux types                        |
| ------------------------------------- |
| Eleve = Enregistrement                |
| nom : Chaîne de caractères            |
| moy : Réel                            |
| Fin                                   |
| Tab_El = Tableau de 40 Eleve          |

| Objet    | Type/Nature |
| -------- | ----------- |
| i, j     | Entier      |
| Tmp      | Eleve       |

Voici le tri par insertion, par moyennes **décroissantes**. Tri_Moyenne reprend Tri_Insertion ; voici les deux seules lignes qui changent, l'en-tête et la condition de la boucle :

```
Procédure Tri_Moyenne (@T : Tab_El, n : Entier)
Tant que (j ≥ 0) Et (T[j].moy < Tmp.moy) Faire
```

```python
def Tri_Moyenne(T, n):
    for i in range(1, n):
        Tmp = T[i]
        j = i - 1
        while j >= 0 and T[j]['moy'] < Tmp['moy']:
            T[j + 1] = T[j]
            j = j - 1
        T[j + 1] = Tmp

E = array([dict()] * 5)
E[0] = dict(nom="Rim", moy=11.5)
E[1] = dict(nom="Sami", moy=16.0)
E[2] = dict(nom="Nour", moy=9.0)
E[3] = dict(nom="Walid", moy=16.0)
E[4] = dict(nom="Ines", moy=13.0)
Tri_Moyenne(E, 5)
for i in range(0, 5):
    print(E[i]['nom'], E[i]['moy'])
```

::: exemple Suivre le tri des cinq fiches

1. Au départ : Rim 11,5 ; Sami 16 ; Nour 9 ; Walid 16 ; Ines 13. Tour 1 : Rim a une moyenne plus petite que Sami, on la décale : Sami, Rim.
2. Tour 2 : Nour reste à sa place, car 11,5 n'est pas inférieur à 9. Tour 3 : Walid (16) fait décaler Nour et Rim, puis s'arrête derrière Sami, car 16 n'est pas inférieur à 16.
3. Tour 4 : Ines (13) fait décaler Nour et Rim. Résultat : Sami, Walid, Ines, Rim, Nour ✓. À égalité, Sami reste devant Walid, comme au départ.

:::

Pour permuter deux fiches, la procédure Permuter (T, i, j) convient telle quelle en Python ; en algorithmique, on change seulement les types : @T : Tab_El et aux : Eleve. En Python, `aux = T[i]` ne fabrique pas une copie de la fiche : c'est un second nom de la même fiche. Cela ne gêne pas ici : `T[i] = T[j]` puis `T[j] = aux` changent seulement la fiche que désigne chaque case, sans modifier aucune fiche. Pour les mêmes raisons, `Tmp = T[i]` et `T[j + 1] = T[j]` sont sans danger ; en algorithmique, chaque ← recopie tous les champs.

::: piege
**Erreur : permuter seulement le champ qui sert à comparer.** On échange T[i].moy et T[j].moy, puisque c'est la moyenne qu'on trie. L'erreur tente parce que le test ne lit que ce champ. Mais les noms restent en place : Rim recevrait la moyenne de Sami. Une fiche se déplace en entier. De même, on ne compare pas deux fiches entières : `T[i] < T[j]` n'a pas de sens et Python le refuse.
:::

::: propriete
L'insertion et les bulles, avec un test strict, laissent deux fiches de même clé dans leur ordre de départ. Cas limite : la sélection, qui échange des cases éloignées, peut changer cet ordre.
:::

::: verifie À toi : changer de clé
Que faut-il changer dans Tri_Moyenne pour ranger les fiches par nom, de A à Z ?

---

Seul le test change : on décale tant que T[j].nom > Tmp.nom, soit en Python `T[j]['nom'] > Tmp['nom']`. La clé devient nom, l'ordre devient croissant, et les fiches entières continuent de se déplacer. Deux chaînes se comparent caractère par caractère.
:::

::: retenir
Trier des fiches : on compare la clé, on déplace la fiche entière.
:::

## 🥇 Trier selon deux champs

Au tournoi de handball, les équipes sont classées par points ; à égalité de points, c'est la différence de buts qui départage.
Comment faire tenir cette règle dans un seul tri ?

::: definition
Un tri à **deux clés** compare d'abord la **clé principale** ; la **clé secondaire** ne sert que si les deux clés principales sont égales. Deux voisins a puis b sont mal rangés si a est mal rangé sur la clé principale, **ou** si les clés principales sont égales **et** a est mal rangé sur la clé secondaire. En ordre décroissant, mal rangé veut dire a < b ; en ordre croissant, a > b. On peut aussi trier d'abord selon la clé secondaire, puis selon la clé principale avec un tri qui garde l'ordre des égaux.
:::

| Nouveaux types                 |
| ------------------------------ |
| Equipe = Enregistrement        |
| nom : Chaîne de caractères     |
| pts, dif : Entier              |
| Fin                            |
| Tab_Eq = Tableau de 16 Equipe  |

```
Fonction Mal_Places (a, b : Equipe) : Booléen
DEBUT
    Retourner (a.pts < b.pts) Ou ((a.pts = b.pts) Et (a.dif < b.dif))
FIN
```

Classer est Tri_Bulles, où le test devient Mal_Places (T[j], T[j + 1]) ; mêmes objets locaux.

```python
def Mal_Places(a, b):
    return a['pts'] < b['pts'] or (a['pts'] == b['pts'] and a['dif'] < b['dif'])

def Classer(T, n):
    fin = n - 1
    echange = True
    while echange:
        echange = False
        for j in range(0, fin):
            if Mal_Places(T[j], T[j + 1]):
                Permuter(T, j, j + 1)
                echange = True
        fin = fin - 1

Q = array([dict()] * 4)
Q[0] = dict(nom="Aigles", pts=7, dif=2)
Q[1] = dict(nom="Lynx", pts=9, dif=-1)
Q[2] = dict(nom="Cerfs", pts=7, dif=5)
Q[3] = dict(nom="Ours", pts=9, dif=4)
Classer(Q, 4)
for i in range(0, 4):
    print(Q[i]['nom'], Q[i]['pts'], Q[i]['dif'])
```

::: exemple Classer les quatre équipes

1. Passage 1 : Aigles a moins de points que Lynx, on permute. Aigles et Cerfs ont 7 points et 2 < 5, on permute. Aigles a moins de points que Ours, on permute. Ordre : Lynx, Cerfs, Ours, Aigles.
2. Passage 2 : Lynx devant Cerfs, rien. Cerfs a moins de points que Ours, on permute. Ordre : Lynx, Ours, Cerfs, Aigles.
3. Passage 3 : Lynx et Ours ont 9 points et −1 < 4, on permute. Ordre : Ours, Lynx, Cerfs, Aigles.
4. Passage 4 : aucune permutation, arrêt ✓. Les Cerfs, malgré la meilleure différence, restent derrière les Lynx : les points passent d'abord.

:::

::: piege
**Erreur : relier les deux clés par un seul Ou.** On écrit (a.pts < b.pts) Ou (a.dif < b.dif). L'erreur tente parce que la règle parle des points « ou » de la différence. Mais pour Lynx (9 ; −1) suivi de Cerfs (7 ; 5), la différence fait permuter : les quatre équipes finissent dans l'ordre Ours, Cerfs, Lynx, Aigles, et Cerfs (7 points) passe devant Lynx (9 points). La clé secondaire ne doit être lue que si les points sont égaux.
:::

::: verifie À toi : appliquer le test
Avec les équipes de l'exemple, que rend Mal_Places (a, b) pour a = Lynx et b = Ours ? Et pour a = Ours et b = Cerfs ?

---

Lynx et Ours ont 9 points chacun : la différence départage, et −1 < 4, donc le résultat est Vrai : on permute. Pour Ours puis Cerfs, 9 < 7 est faux et les points ne sont pas égaux : le résultat est Faux, même si les Cerfs ont la meilleure différence.
:::

::: retenir
À deux clés : la clé secondaire ne départage que les fiches de même clé principale ; chaque clé a son propre sens.
:::

> 🗡️ Pour reconnaître un tri sur une trace, regarde l'état intermédiaire : minimum placé en tête (sélection), plus grande valeur en fin (bulles), début trié mais incomplet (insertion), éléments éloignés comparés (Shell), second tableau rempli sans toucher au premier (comptage ou création).

> 🏆 Porte franchie ! Tu sais ranger des nombres et des fiches, avec une ou deux clés. Prochaine arène : les algorithmes récurrents.

## 🧭 Pour aller plus loin — la fusion et le tri par fusion

Hors programme actuel : cette partie n'est pas exigible au bac.

Deux listes d'élèves, une par classe, sont déjà triées. Pour obtenir la liste de l'année, inutile de tout retrier : on compare les deux premiers de chaque liste, le plus petit passe devant, et l'on continue.
La **fusion** construit ainsi, à partir de deux tableaux triés T1 (n1 éléments) et T2 (n2 éléments), un tableau trié T de n1 + n2 éléments. Quand un tableau est épuisé, on recopie le **reste** de l'autre.

```
Procédure Fusionner (T1 : Tab, n1 : Entier, T2 : Tab, n2 : Entier, @T : Tab)
DEBUT
    c1 ← 0
    c2 ← 0
    Pour c de 0 à n1 + n2 - 1 Faire
        Si (c2 = n2) Ou ((c1 < n1) Et (T1[c1] < T2[c2])) Alors
            T[c] ← T1[c1]
            c1 ← c1 + 1
        Sinon
            T[c] ← T2[c2]
            c2 ← c2 + 1
        FinSi
    Fin Pour
FIN
```

```python
def Fusionner(T1, n1, T2, n2, T):
    c1 = 0
    c2 = 0
    for c in range(0, n1 + n2):
        if c2 == n2 or (c1 < n1 and T1[c1] < T2[c2]):
            T[c] = T1[c1]
            c1 = c1 + 1
        else:
            T[c] = T2[c2]
            c2 = c2 + 1

T1 = array([4, 9, 15, 22])
T2 = array([6, 7, 18])
T = array([0] * 7)
Fusionner(T1, 4, T2, 3, T)
print(T)
```

Avec ces tableaux, T reçoit 4, 6, 7, 9, 15, 18, puis T2 est épuisé et 22 est recopié sans comparaison. Le **tri par fusion** coupe un tableau en deux, trie chaque moitié de la même façon (récursivement), puis fusionne. Il demande un tableau intermédiaire aussi grand que le tableau à trier.
