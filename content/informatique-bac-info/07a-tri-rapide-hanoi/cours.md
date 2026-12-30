# ⚔️ Le tri rapide et les tours de Hanoï — diviser pour mieux régner

Ce chapitre est un approfondissement : le tri rapide et les tours de Hanoï sont hors programme du bac actuel. Seul le tri comptage, à la fin, reste possible au programme.

> 💡 «Un grand problème se découpe en deux plus petits, et le découpage se résout en s'appelant lui-même.»

Huit notions : le tri rapide (principe, trace d'une partition, écriture de `Partition`, récursion et choix du pivot), les tours de Hanoï (règle, procédure, nombre de déplacements) et le tri comptage, qui reste, lui, possible au programme. Chaque programme est écrit en algorithme puis en Python. Les tableaux ont des indices qui commencent à 0 et sont triés en ordre croissant.

## 🎯 Le tri rapide : pivot, partition, récursion

Pour ranger un tas de copies par note, tu en tires une et tu fais deux tas : les notes inférieures ou égales d'un côté, les notes supérieures de l'autre. Cette copie est alors à sa place définitive, et il reste deux tas plus petits à ranger de la même façon.
Sur un tableau, où l'on ne sait qu'échanger des cases, comment faire ce découpage, et pourquoi suffit-il de le répéter ?

::: definition
Le **tri rapide** (QuickSort, ou tri de Hoare) est un tri **récursif**. On choisit un élément, le **pivot** (ici le premier élément du sous-tableau), et l'on réorganise le sous-tableau par échanges : les valeurs inférieures ou égales au pivot vont à sa gauche, les valeurs supérieures à sa droite. Cette opération est la **partition**. Le pivot est alors à sa **place définitive**, et l'on recommence sur chacun des deux côtés tant qu'il contient au moins deux éléments.
:::

Le tri rapide s'appelle **deux fois** : les deux appels se font l'un après l'autre, comme dans le chapitre sur la récursivité. C'est le tri rapide qui est hors programme, pas la récursivité. L'idée de la partition peut d'ailleurs tomber : au bac 2025 (session principale, exercice 3), le sujet la définissait sous le nom de « segmentation » et la faisait programmer.

::: exemple Une partition de [14, 5, 20, 9, 3, 17, 11]

1. Le pivot est T[0] = 14. Parmi les six autres valeurs, 5, 9, 3 et 11 sont inférieures ou égales à 14 : il y en a 4.
2. Ces 4 valeurs occupent les cases 0 à 3 et le pivot la case 0 + 4 = 4, car il se place juste après elles : T = [3, 5, 11, 9, 14, 17, 20].
3. Le pivot est à sa place définitive : à sa gauche 3, 5, 11, 9 sont inférieurs ou égaux à 14, à sa droite 17 et 20 sont supérieurs.
4. Il reste deux appels récursifs, sur les cases 0 à 3 et sur les cases 5 à 6, chacun plus petit que le tableau de départ ✓.

:::

::: piege
**Erreur : croire que la partition trie les deux côtés.** On regarde [3, 5, 11, 9, 14, 17, 20], on voit le pivot bien placé et l'on conclut « le tableau est trié ». L'erreur tente parce que cet exemple est presque rangé. Mais la partition ne garantit que la place du pivot et la séparation entre « inférieur ou égal » et « supérieur » : à gauche, 11 est encore avant 9. Les deux côtés restent à trier.
:::

::: propriete
Après la partition de T[g..d], le pivot est en case m. T[g..m − 1] ne contient que des valeurs ≤ pivot, T[m + 1..d] que des valeurs > pivot, et m = g + (nombre de valeurs ≤ pivot parmi T[g + 1..d]).
Cas limites : si aucune valeur n'est ≤ pivot, m = g et le côté gauche est vide ; un sous-tableau d'un seul élément est déjà trié, et c'est ce qui arrête la récursivité.
:::

::: verifie À toi : placer le pivot
Pour T = [9, 14, 4, 12, 2, 16, 7], le pivot est 9. Dans quelle case se place-t-il, et quelles valeurs sont à sa gauche ?

---

Parmi les six autres valeurs, 4, 2 et 7 sont inférieures ou égales à 9 : il y en a 3, donc le pivot va en case 0 + 3 = 3. À sa gauche se trouvent 4, 2 et 7 (dans un ordre que la partition ne trie pas), à sa droite 14, 12 et 16, tous supérieurs à 9.
:::

::: retenir
Le tri rapide place un pivot à sa place définitive par une partition (≤ à gauche, > à droite), puis recommence sur chaque côté.
:::

## 🔍 Suivre une partition pas à pas

La partition travaille avec deux indices : **i** avance depuis la gauche à la recherche d'une valeur trop grande pour rester à gauche du pivot, **j** recule depuis la droite à la recherche d'une valeur trop petite pour rester à droite.
Prenons T = [10, 6, 13, 8, 19, 2, 1, 31, 3, 11] avec le pivot 10 : comment les indices avancent-ils, et quand s'arrêtent-ils ?

::: figure État de départ : le pivot est en case 0, i commence en case 1 et j en case 9
<svg viewBox="0 0 400 130">
<title>Tableau [10, 6, 13, 8, 19, 2, 1, 31, 3, 11] aux indices 0 à 9 : pivot 10 en case 0, indice i sous la case 1, indice j au-dessus de la case 9</title>
<text x="38" y="16" font-size="12" text-anchor="middle" fill="#0f172a">pivot</text><text x="362" y="16" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">j</text><polygon points="362,38 355,24 369,24" fill="#dc2626" stroke="#0f172a" stroke-width="1.2"/>
<rect x="20" y="40" width="36" height="36" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><text x="38" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">10</text><rect x="56" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="74" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">6</text>
<rect x="92" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="110" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">13</text><rect x="128" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">8</text>
<rect x="164" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="182" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">19</text><rect x="200" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="218" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">2</text>
<rect x="236" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="254" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">1</text><rect x="272" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="290" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">31</text>
<rect x="308" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="326" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">3</text><rect x="344" y="40" width="36" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="362" y="63" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">11</text>
<text x="38" y="92" font-size="10" text-anchor="middle" fill="#0f172a">0</text><text x="74" y="92" font-size="10" text-anchor="middle" fill="#0f172a">1</text><text x="110" y="92" font-size="10" text-anchor="middle" fill="#0f172a">2</text><text x="146" y="92" font-size="10" text-anchor="middle" fill="#0f172a">3</text><text x="182" y="92" font-size="10" text-anchor="middle" fill="#0f172a">4</text>
<text x="218" y="92" font-size="10" text-anchor="middle" fill="#0f172a">5</text><text x="254" y="92" font-size="10" text-anchor="middle" fill="#0f172a">6</text><text x="290" y="92" font-size="10" text-anchor="middle" fill="#0f172a">7</text><text x="326" y="92" font-size="10" text-anchor="middle" fill="#0f172a">8</text><text x="362" y="92" font-size="10" text-anchor="middle" fill="#0f172a">9</text>
<polygon points="74,98 67,112 81,112" fill="#0f6e56" stroke="#0f172a" stroke-width="1.2"/><text x="74" y="126" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">i</text>
</svg>
:::

Dans la figure, i part de la case 1 vers la droite et j de la case 9 vers la gauche : ils vont se croiser, et c'est là que le pivot se range.

::: exemple La partition de [10, 6, 13, 8, 19, 2, 1, 31, 3, 11]

1. i part de 1 : 6 ≤ 10, i avance en 2, où 13 > 10 l'arrête. j part de 9 : 11 > 10, j recule en 8, où 3 ≤ 10 l'arrête. On échange 13 et 3 : T = [10, 6, 3, 8, 19, 2, 1, 31, 13, 11], puis i = 3 et j = 7.
2. 8 ≤ 10 : i avance en 4, où 19 > 10 l'arrête. 31 > 10 : j recule en 6, où 1 ≤ 10 l'arrête. On échange 19 et 1 : T = [10, 6, 3, 8, 1, 2, 19, 31, 13, 11], puis i = 5 et j = 5.
3. 2 ≤ 10 : i avance en 6 et dépasse j = 5. Les indices se sont croisés, la recherche est finie, et les cases 1 à 5 contiennent toutes des valeurs ≤ 10.
4. On échange le pivot T[0] avec T[j] = T[5], la dernière case des valeurs ≤ 10 : T = [2, 6, 3, 8, 1, 10, 19, 31, 13, 11] ✓. Le pivot est en case 5, avec 5 valeurs à sa gauche et 4 à sa droite.

:::

::: piege
**Erreur : échanger le pivot avec T[i] à la fin.** À la sortie, i vaut 6 et T[6] = 19 : on échange T[0] et T[6] et l'on obtient [19, 6, 3, 8, 1, 2, 10, 31, 13, 11]. L'erreur tente parce que i a travaillé en dernier. Mais i a dépassé la zone des valeurs ≤ 10 : une valeur supérieure au pivot se retrouve à sa gauche. C'est T[j] qu'il faut échanger avec le pivot.
:::

L'échange de deux cases se fait avec une variable aux. Nouveau type : Tab = Tableau de 100 Entier ; objet local : aux, Entier.

```
Procédure Permuter (@T : Tab,
                    i : Entier, j : Entier)
DEBUT
    aux ← T[i]
    T[i] ← T[j]
    T[j] ← aux
FIN
```

```python
from numpy import array

def Permuter(T, i, j):
    aux = T[i]
    T[i] = T[j]
    T[j] = aux
```

::: methode
Partition de T[g..d] avec le pivot T[g] :

1. i ← g + 1 et j ← d.
2. Tant que i ≤ j : si T[i] ≤ pivot, i avance ; sinon, si T[j] > pivot, j recule ; sinon on échange T[i] et T[j], puis i avance et j recule.
3. Quand i > j, on échange T[g] et T[j] ; le pivot est en case m = j.

Cas limite : si toutes les valeurs sont > pivot, j recule jusqu'en g et le pivot reste en place (T = [4, 9, 7, 8] : m = 0).
:::

::: verifie À toi : une partition complète
Fais la partition de T = [9, 4, 12, 2, 15, 7] avec le pivot 9 : quel est le premier échange, et quel tableau obtient-on à la fin ?

---

i avance sur 4 (≤ 9) et s'arrête en case 2 sur 12 ; j s'arrête tout de suite en case 5 sur 7 (≤ 9). On échange 12 et 7 : [9, 4, 7, 2, 15, 12], puis i = 3, j = 4. 2 ≤ 9 : i avance en 4 ; 15 > 9 : j recule en 3, et i > j. On échange le pivot avec T[3] = 2 : T = [2, 4, 7, 9, 15, 12], le pivot est en case 3.
:::

::: retenir
La partition avance i tant que T[i] ≤ pivot, recule j tant que T[j] > pivot, échange les valeurs mal placées, puis échange le pivot avec T[j].
:::

## 💻 Écrire Partition en algorithme et en Python

Tu sais partitionner à la main ; un programme doit le faire sur tout sous-tableau T[g..d] et dire où le pivot est arrivé.
Quels modules écrire, et que doivent-ils rendre ?

::: definition
`Partition (T, g, d)` range le pivot T[g] dans le sous-tableau T[g..d], avec `Permuter` pour les échanges, et **retourne** sa case m. Le tableau, modifié, est passé par référence (@).
:::

```
Fonction Partition (@T : Tab, g, d : Entier) : Entier
DEBUT
    pivot ← T[g]
    i ← g + 1 ; j ← d
    Tant que i ≤ j Faire
        Si T[i] ≤ pivot Alors
            i ← i + 1
        Sinon Si T[j] > pivot Alors
            j ← j - 1
        Sinon
            Permuter (T, i, j)
            i ← i + 1
            j ← j - 1
        FinSi
    Fin Tant que
    Permuter (T, g, j)
    Retourner j
FIN
```

| Objet       | Type/Nature |
| ----------- | ----------- |
| pivot, i, j | Entier      |

```python
def Partition(T, g, d):
    pivot = T[g]
    i = g + 1
    j = d
    while i <= j:
        if T[i] <= pivot:
            i = i + 1
        elif T[j] > pivot:
            j = j - 1
        else:
            Permuter(T, i, j)
            i = i + 1
            j = j - 1
    Permuter(T, g, j)
    return j
```

::: exemple Appeler Partition

1. Avec T = array([8, 12, 3, 20, 5]), l'appel m = Partition(T, 0, 4) travaille avec le pivot 8. Le seul échange de la boucle porte sur 12 et 5 : [8, 5, 3, 20, 12].
2. L'échange final met 8 après les deux petites valeurs : T = [3, 5, 8, 20, 12] et m vaut 2 ✓.

:::

::: piege
**Erreur : écrire Partition(T, 0, 4) sans garder le résultat.** Le tableau est bien modifié, car un tableau numpy est passé par référence. Mais la case du pivot, rendue par `return`, est perdue. Il faut écrire m = Partition(T, 0, 4).
:::

::: verifie À toi : lire le résultat
T = array([6, 1, 9]). Que valent m et T après m = Partition(T, 0, 2) ?

---

i passe sur 1 et s'arrête sur 9 ; j recule de la case 2 à la case 1 et les indices se croisent. L'échange final du pivot avec T[1] donne T = [1, 6, 9] et m vaut 1.
:::

::: retenir
`Partition` modifie T entre les cases g et d et retourne la case du pivot.
:::

## ⚖️ Tri_Rapide : récursion, choix du pivot et pire cas

Le pivot est placé. Il reste à trier ses deux côtés, de la même façon.
Quand s'arrête-t-on, et un tableau déjà classé est-il facile à trier ?

::: definition
`Tri_Rapide (T, g, d)` trie T[g..d] ; pour trier les n cases 0 à n − 1, on appelle `Tri_Rapide (T, 0, n - 1)`. Il ne fait quelque chose que si g < d : le **cas particulier** est un sous-tableau de zéro ou un élément.
On mesure le travail par le **nombre de partitions**. Le **pire cas** est celui où chaque partition ne retire que le pivot.
:::

```
Procédure Tri_Rapide (@T : Tab,
                      g : Entier, d : Entier)
DEBUT
    Si g < d Alors
        m ← Partition (T, g, d)
        Tri_Rapide (T, g, m - 1)
        Tri_Rapide (T, m + 1, d)
    FinSi
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| m     | Entier      |

```python
def Tri_Rapide(T, g, d):
    if g < d:
        m = Partition(T, g, d)
        Tri_Rapide(T, g, m - 1)
        Tri_Rapide(T, m + 1, d)
```

::: exemple Deux tableaux de 7 valeurs distinctes

1. T = [1, 2, 3, 4, 5, 6, 7] : le pivot 1 est le plus petit, donc il reste en case 0. Il faut partitionner 7, puis 6, 5, 4, 3 et 2 éléments : 6 partitions, le maximum.
2. T = [4, 1, 3, 2, 6, 5, 7] : le pivot 4 coupe en deux côtés de 3 éléments, T devient [2, 1, 3, 4, 6, 5, 7].
3. Chaque côté demande ensuite une seule partition : 3 partitions en tout ✓. Un tableau mélangé au hasard est en général bien mieux coupé qu'un tableau déjà rangé, dans un sens ou dans l'autre.

:::

::: piege
**Erreur : oublier le test g < d.** On écrit directement la partition puis les deux appels. L'erreur tente parce que la partition « sait » ne rien faire. Mais sans cas particulier, des appels sur des sous-tableaux vides s'enchaînent jusqu'à sortir du tableau : Python s'arrête sur une erreur au lieu de trier.
:::

::: propriete
Le **pivot du milieu** limite le pire cas : on échange T[(g + d) Div 2] avec T[g] avant la partition. Pour [1, 2, 3, 4, 5, 6, 7], il y a alors 3 partitions au lieu de 6.
Cas limite : si toutes les valeurs sont égales, il y en a 6 avec les deux choix, car « ≤ pivot » envoie tout à gauche. Sur un très grand tableau, le pire cas empile trop d'appels (`RecursionError`).
:::

::: verifie À toi : un tableau décroissant
Combien de partitions le tri rapide, avec le premier élément pour pivot, fait-il sur [8, 7, 6, 5, 4, 3, 2, 1] ?

---

Le pivot 8 va en dernière case et T = [1, 7, 6, 5, 4, 3, 2, 8]. Puis le pivot 1 reste en tête. Chaque partition ne retire que son pivot : sous-tableaux de 8, 7, 6, 5, 4, 3, 2 éléments, soit 7 partitions. C'est aussi un pire cas.
:::

::: retenir
`Tri_Rapide` partitionne si g < d, puis s'appelle des deux côtés ; avec le premier pivot, un tableau déjà trié est le pire cas.
:::

## 🗼 Les tours de Hanoï : la règle et l'idée récursive

Trois piquets portent n disques de diamètres tous différents, empilés du plus grand en bas au plus petit en haut. Il faut transporter la pile sur un autre piquet, un disque à la fois, sans jamais poser un disque sur un plus petit. Mais le grand disque est coincé sous tous les autres.
Par où commencer ?

::: definition
Les **tours de Hanoï** (jeu imaginé par le mathématicien français Édouard Lucas) : trois piquets A, B et C, numérotés 1, 2 et 3 dans le programme, et n disques empilés sur le **piquet de départ**. Il faut les amener sur le **piquet cible** en s'aidant du **piquet intermédiaire**, avec deux règles : un seul disque à la fois, et jamais sur un disque plus petit. On cherche le **minimum de déplacements**.
:::

::: figure Pour n = 3, de A vers B : les deux petits disques sont garés sur C, le grand disque 3 peut enfin passer de A vers B
<svg viewBox="0 0 400 190">
<title>Trois piquets A, B, C : le disque 3 seul sur A, B vide, les disques 2 puis 1 empilés sur C, flèche du disque 3 vers B</title>
<line x1="10" y1="150" x2="390" y2="150" stroke="#0f172a" stroke-width="2"/>
<rect x="67" y="50" width="6" height="100" fill="#94a3b8" stroke="#0f172a" stroke-width="1"/><rect x="197" y="50" width="6" height="100" fill="#94a3b8" stroke="#0f172a" stroke-width="1"/><rect x="327" y="50" width="6" height="100" fill="#94a3b8" stroke="#0f172a" stroke-width="1"/>
<rect x="20" y="132" width="100" height="18" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="146" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">3</text>
<rect x="295" y="132" width="70" height="18" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/><text x="330" y="146" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">2</text>
<rect x="310" y="114" width="40" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><text x="330" y="128" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">1</text>
<line x1="80" y1="100" x2="184" y2="100" stroke="#0f6e56" stroke-width="2.5"/><polygon points="194,100 182,93 182,107" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/>
<text x="70" y="174" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">A</text><text x="200" y="174" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">B</text><text x="330" y="174" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">C</text>
</svg>
:::

Dans la figure, C est le piquet intermédiaire : il garde les n − 1 = 2 petits disques le temps que le disque 3 passe de A à B.

::: exemple Hanoï pour n = 2, de A vers B

1. Le disque 2 est coincé sous le disque 1. On gare d'abord le disque 1 sur l'intermédiaire : de A vers C.
2. A ne porte plus que le disque 2 et B est vide : le disque 2 va de A vers B.
3. On repose le disque 1 sur le disque 2 : de C vers B ✓. En tout 3 déplacements.

:::

::: piege
**Erreur : envoyer les petits disques directement sur la cible.** Pour n = 2, on commence par poser le disque 1 sur B, « puisque c'est là que la pile doit finir ». L'erreur tente parce qu'on veut avancer vers le but. Mais B porte alors le disque 1 et le disque 2 ne peut plus s'y poser. Les petits disques se garent sur l'intermédiaire.
:::

::: propriete
Pour amener n disques du départ à la cible : (1) déplacer les n − 1 disques du dessus vers l'intermédiaire ; (2) déplacer le plus grand disque vers la cible ; (3) déplacer les n − 1 disques de l'intermédiaire vers la cible. Les étapes (1) et (3) sont le même problème avec un disque de moins et des rôles de piquets échangés.
Cas limite : pour n = 1, un seul déplacement, car les étapes (1) et (3), de 0 disque, ne font rien.
:::

::: verifie À toi : même problème, autres piquets
Pour n = 2, le piquet de départ est B, la cible est C et l'intermédiaire est A. Quels sont les déplacements ?

---

Le disque 1 se gare sur l'intermédiaire, de B vers A. Le disque 2 va de B vers la cible C. Le disque 1 revient de A vers C. Les déplacements sont B vers A, B vers C, A vers C.
:::

::: retenir
Hanoï se résout en trois temps : n − 1 disques vers l'intermédiaire, le grand disque vers la cible, n − 1 disques vers la cible.
:::

## 🔁 Hanoï : la procédure récursive

Pour n = 3, la méthode demande de résoudre deux fois le cas n = 2, avec les rôles des piquets échangés. À la main c'est lourd.
Et si une procédure s'appelait elle-même pour les deux sous-problèmes ?

::: definition
La procédure `Hanoi (n, depart, cible, inter)` affiche les déplacements qui amènent n disques du piquet `depart` vers le piquet `cible` en s'aidant de `inter`. L'appel `Hanoi (3, 1, 2, 3)` règle le cas de 3 disques du piquet 1 vers le piquet 2. Elle s'appelle deux fois : le second appel ne commence que lorsque le premier est entièrement terminé.
:::

```
Procédure Hanoi (n : Entier, depart : Entier,
                 cible : Entier, inter : Entier)
DEBUT
    Si n > 0 Alors
        Hanoi (n - 1, depart, inter, cible)
        Ecrire_nl ("Disque du piquet ", depart,
                   " vers le piquet ", cible)
        Hanoi (n - 1, inter, cible, depart)
    FinSi
FIN
```

```python
def Hanoi(n, depart, cible, inter):
    if n > 0:
        Hanoi(n - 1, depart, inter, cible)
        print("Disque du piquet", depart,
              "vers le piquet", cible)
        Hanoi(n - 1, inter, cible, depart)
```

::: exemple Hanoï pour n = 3, de A vers B par C

1. `Hanoi (3, A, B, C)` appelle d'abord `Hanoi (2, A, C, B)` : les deux petits disques vont de A vers C. Cet appel affiche A vers B, A vers C, B vers C.
2. Le disque 3 est libre : la procédure affiche A vers B.
3. `Hanoi (2, C, B, A)` amène les deux petits disques de C vers B : C vers A, C vers B, A vers B ✓.
4. La séquence complète compte 7 déplacements.

:::

::: piege
**Erreur : garder les mêmes rôles dans le premier appel récursif.** On écrit `Hanoi (n - 1, depart, cible, inter)`. L'erreur tente parce que les deux appels ressemblent à l'appel d'origine. Mais pour n = 2, de A vers B, on lit alors A vers B, A vers B, C vers B : le grand disque est posé sur le petit disque déjà arrivé en B.
:::

::: propriete
Dans `Hanoi`, le deuxième paramètre est toujours le départ et le troisième la cible. Le premier appel échange cible et intermédiaire, le second échange départ et intermédiaire. La procédure se termine pour tout n entier ≥ 0, car n diminue de 1 à chaque appel.
Cas limite : `Hanoi (1, 1, 2, 3)` n'affiche qu'une ligne.
:::

::: verifie À toi : lire un appel
Quelles lignes `Hanoi (2, 3, 1, 2)` affiche-t-il ? Les paramètres sont n, depart, cible, inter.

---

Le premier appel `Hanoi (1, 3, 2, 1)` affiche 3 vers 2. La procédure affiche ensuite 3 vers 1 pour le grand disque, puis `Hanoi (1, 2, 1, 3)` affiche 2 vers 1.
:::

::: retenir
`Hanoi (n, depart, cible, inter)` appelle `Hanoi (n − 1, depart, inter, cible)`, affiche le déplacement du grand disque, puis appelle `Hanoi (n − 1, inter, cible, depart)`.
:::

## 🔢 Combien de déplacements ? 2ⁿ − 1 et la légende

Selon une légende, des moines déplacent 64 disques sacrés, un par seconde, et le monde finira quand le dernier sera en place. Avant de les croire, il faut compter : n = 1 demande 1 déplacement, n = 2 en demande 3, n = 3 en demande 7.
Y a-t-il une loi, et que donne-t-elle pour 64 disques ?

| Disques n         | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   |
| ----------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| Déplacements u(n) | 1   | 3   | 7   | 15  | 31  | 63  | 127 | 255 |

Chaque valeur est le double de la précédente plus 1, comme le dit la méthode : u(n) = u(n − 1) + 1 + u(n − 1). Une fonction à **un seul** appel récursif suffit pour compter :

```
Fonction Nb_Hanoi (n : Entier) : Entier
DEBUT
    Si n = 0 Alors
        Retourner 0
    Sinon
        Retourner 2 * Nb_Hanoi (n - 1) + 1
    FinSi
FIN
```

```python
def Nb_Hanoi(n):
    if n == 0:
        return 0
    else:
        return 2 * Nb_Hanoi(n - 1) + 1
```

::: exemple Du tableau à la formule, puis à la légende

1. Pour n = 4 : 7 + 1 + 7 = 15 déplacements, et 15 = 2⁴ − 1.
2. Pour n = 9, à partir de u(8) = 255 : u(9) = 2 × 255 + 1 = 511 = 2⁹ − 1.
3. Pour n = 64, la formule donne 2⁶⁴ − 1, environ 1,8 × 10¹⁹ déplacements.
4. À un déplacement par seconde, avec 31 536 000 secondes par an (365 jours), cela fait environ 585 milliards d'années, plus de quarante fois l'âge de l'Univers ✓.

:::

::: piege
**Erreur : croire qu'un disque de plus ajoute un nombre fixe de déplacements.** On lit 1, 3, 7 et l'on prévoit 11 pour n = 4. L'erreur tente parce que les premières valeurs paraissent régulières. Mais un disque de plus double le travail : u(4) = 2 × 7 + 1 = 15, et de n à n + 1 on ajoute 2ⁿ déplacements.
:::

::: propriete
La méthode récursive fait u(n) = 2ⁿ − 1 déplacements, et l'on admet que c'est le minimum.
Cas limites : pour n = 0, 0 déplacement ; un entier Python n'a pas de borne, donc `Nb_Hanoi(64)` donne la valeur exacte.
:::

::: verifie À toi : n = 11
Sachant que 10 disques demandent 1023 déplacements, combien en faut-il pour 11 disques ?

---

On gare les 10 petits disques (1023), on déplace le grand (1) et on les remet (1023) : 2047, soit 2¹¹ − 1.
:::

::: retenir
Hanoï demande 2ⁿ − 1 déplacements : un disque de plus double le travail.
:::

## 🧮 Le tri comptage

Un professeur a noté 8 élèves sur 20 : [12, 15, 12, 9, 15, 15, 18, 9]. Plutôt que de comparer les notes, il peut compter combien d'élèves ont chacune.
Comment un simple décompte permet-il de reconstruire la liste triée ?

::: definition
Le **tri comptage** (ou tri casier) s'applique à des **entiers de 0 à vmax**, valeur connue (ici la constante vmax = 20 ; nouveau type : Occ_Type = Tableau de 21 Entier). Le tableau `occ`, indicé de 0 à vmax, compte les occurrences : `occ[v]` est le nombre de v. On écrit ensuite dans T, pour v croissant, la valeur v exactement `occ[v]` fois. Ce tri reste possible au programme.
:::

```
Procédure Tri_Comptage (@T : Tab, n : Entier)
DEBUT
    Pour v de 0 à vmax Faire
        occ[v] ← 0
    Fin Pour
    Pour i de 0 à n - 1 Faire
        occ[T[i]] ← occ[T[i]] + 1
    Fin Pour
    k ← 0
    Pour v de 0 à vmax Faire
        Pour i de 1 à occ[v] Faire
            T[k] ← v
            k ← k + 1
        Fin Pour
    Fin Pour
FIN
```

| Objet   | Type/Nature |
| ------- | ----------- |
| occ     | Occ_Type    |
| v, i, k | Entier      |

```python
vmax = 20

def Tri_Comptage(T, n):
    occ = array([0] * (vmax + 1))
    for i in range(n):
        occ[T[i]] = occ[T[i]] + 1
    k = 0
    for v in range(vmax + 1):
        for i in range(occ[v]):
            T[k] = v
            k = k + 1
```

::: exemple Trier [12, 15, 12, 9, 15, 15, 18, 9]

1. Après le décompte, `occ[9]` = 2, `occ[12]` = 2, `occ[15]` = 3, `occ[18]` = 1, les autres cases valent 0 : total 8, comme n.
2. La reconstruction écrit 9 deux fois, 12 deux fois, 15 trois fois, puis 18 : T = [9, 9, 12, 12, 15, 15, 15, 18] ✓.

:::

::: piege
**Erreur : écrire le nombre d'occurrences au lieu de la valeur.** On écrit T[k] ← occ[v]. L'erreur tente parce que `occ[v]` est le nombre que l'on vient de manipuler. Mais la valeur à ranger est v : on obtiendrait [2, 2, 2, 2, 3, 3, 3, 1].
:::

::: propriete
La taille de `occ` dépend de vmax, pas de n ; les doublons sont acceptés. Ne pas confondre avec le « tri par comptage » du chapitre sur les tris, qui place chaque élément selon le nombre de valeurs strictement inférieures.
Cas limites : une valeur supérieure à vmax sort de `occ` ; pour des valeurs allant jusqu'à un million, `occ` aurait un million de cases.
:::

::: verifie À toi : décompter
Trie [5, 2, 5, 17, 2, 5, 11] par tri comptage. Quelles cases de `occ` sont non nulles, et que devient T ?

---

`occ[2]` = 2, `occ[5]` = 3, `occ[11]` = 1 et `occ[17]` = 1. La reconstruction donne [2, 2, 5, 5, 5, 11, 17].
:::

::: retenir
Le tri comptage compte chaque valeur dans `occ`, puis écrit chaque valeur v exactement `occ[v]` fois.
:::

> 🗡️ Pour reconnaître une trace de partition, cherche le pivot : valeurs ≤ pivot à gauche, valeurs > pivot à droite. Pour Hanoï, vérifie qu'aucun déplacement ne pose un grand disque sur un petit.

> 🏆 Porte franchie ! Tu sais couper un tableau autour d'un pivot, déplacer une tour de disques par récursion et trier par décompte. Prochaine arène : l'optimisation gloutonne et le retour sur trace.
