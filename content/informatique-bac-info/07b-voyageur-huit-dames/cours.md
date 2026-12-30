# ⚔️ Le voyageur de commerce, les huit dames et le retour sur trace — optimiser et explorer

Ce chapitre est un approfondissement, hors programme du bac actuel, à lire si l'on veut aller plus loin. Les outils qu'il emploie restent au programme : tableau à deux dimensions, recherche d'un minimum, fonctions et procédures, récursivité.

> 💡 «Quand la meilleure route est trop longue à chercher, on suit une règle simple ; quand la règle ne suffit pas, on explore, et on sait revenir en arrière.»

Deux problèmes difficiles, résolus avec des tableaux et de la récursivité (chapitre 2). Le voyageur de commerce se règle par une stratégie gloutonne, puis par d'autres approches ; les huit dames s'attaquent par le retour sur trace. Huit notions, avec deux fils rouges : un circuit de cinq villes, puis un échiquier. Les programmes sont écrits en algorithme puis en Python, avec des indices à partir de 0.

## 🗺️ Le voyageur de commerce et la ville la plus proche

Un livreur doit passer une seule fois par cinq villes, puis rentrer à son point de départ, en roulant le moins possible. Les distances entre villes, en km, sont données dans un tableau (distances fictives).
Quelle règle simple lui permet de construire un itinéraire ?

::: definition
Le **problème du voyageur de commerce** consiste à visiter n villes, une et une seule fois chacune, puis à revenir à la ville de départ, en minimisant la distance totale. Le trajet obtenu s'appelle un **circuit**.
La **stratégie de la ville la plus proche** : à chaque étape, aller à la ville **non visitée** la plus proche de la **ville en cours**. C'est une stratégie **gloutonne** : on prend la meilleure décision du moment et on ne la remet jamais en cause.
:::

| Distance | 0   | 1   | 2   | 3   | 4   |
| -------- | --- | --- | --- | --- | --- |
| 0        | 0   | 27  | 13  | 14  | 9   |
| 1        | 27  | 0   | 31  | 26  | 20  |
| 2        | 13  | 31  | 0   | 6   | 19  |
| 3        | 14  | 26  | 6   | 0   | 18  |
| 4        | 9   | 20  | 19  | 18  | 0   |

::: exemple Suivre la stratégie depuis la ville 0

1. Depuis 0, les villes 1, 2, 3, 4 sont à 27, 13, 14 et 9 : on va en 4, la plus proche.
2. Depuis 4, les villes 1, 2, 3 sont à 20, 19 et 18 : on va en 3.
3. Depuis 3, les villes 1 et 2 sont à 26 et 6 : on va en 2.
4. Depuis 2, il ne reste que la ville 1, à 31.
5. Retour de 1 à 0, soit 27. Longueur : 9 + 18 + 6 + 31 + 27 = 91 ✓.

:::

::: figure Le circuit 0 → 4 → 3 → 2 → 1 puis retour en 0 : chaque flèche porte sa distance (9, 18, 6, 31, 27), soit 91 en tout ; schéma non à l'échelle
<svg viewBox="0 0 400 240">
<title>Trajet 0, 4, 3, 2, 1 puis retour en 0 ; les cinq segments mesurent 9, 18, 6, 31 et 27</title>
<line x1="215" y1="45" x2="315" y2="93" stroke="#0f172a" stroke-width="1.6"/><polygon points="315,93 305,93 308,85" fill="#0f172a"/><text x="274" y="64" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">9</text>
<line x1="323" y1="116" x2="292" y2="184" stroke="#0f172a" stroke-width="1.6"/><polygon points="292,184 292,174 300,178" fill="#0f172a"/><text x="320" y="156" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">18</text>
<line x1="268" y1="200" x2="132" y2="200" stroke="#0f172a" stroke-width="1.6"/><polygon points="132,200 141,196 141,204" fill="#0f172a"/><text x="200" y="217" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">6</text>
<line x1="108" y1="184" x2="77" y2="116" stroke="#0f172a" stroke-width="1.6"/><polygon points="77,116 85,122 77,126" fill="#0f172a"/><text x="80" y="156" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">31</text>
<line x1="85" y1="93" x2="185" y2="45" stroke="#0f172a" stroke-width="1.6"/><polygon points="185,45 178,53 175,45" fill="#0f172a"/><text x="126" y="64" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">27</text>
<circle cx="200" cy="38" r="17" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><text x="200" y="43" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">0</text>
<circle cx="330" cy="100" r="17" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="330" y="105" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">4</text>
<circle cx="285" cy="200" r="17" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="285" y="205" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">3</text>
<circle cx="115" cy="200" r="17" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="115" y="205" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">2</text>
<circle cx="70" cy="100" r="17" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="105" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">1</text>
</svg>
:::

Dans la figure, la dernière flèche (1 vers 0, longueur 27) est le retour au départ : elle fait partie du circuit.

::: piege
**Erreur : croire que la ville la plus proche à chaque étape donne le circuit le plus court.** On trouve 91 et on conclut « c'est le minimum ». L'erreur tente parce que chaque choix est le meilleur sur le moment. Mais le circuit 0, 2, 3, 1, 4 puis retour en 0 mesure 13 + 6 + 26 + 20 + 9 = 74, soit 17 de moins.
:::

::: propriete
La stratégie construit toujours un circuit valable en n − 1 choix, mais **sans garantie de minimum**.
Cas limite : le résultat dépend de la ville de départ. Depuis la ville 3, la même règle donne 3, 2, 0, 4, 1 puis retour en 3 : 74.
:::

::: verifie À toi : appliquer la règle
Quatre villes : d(0, 1) = 8, d(0, 2) = 15, d(0, 3) = 6, d(1, 2) = 10, d(1, 3) = 13, d(2, 3) = 11. Appliquer la stratégie depuis la ville 1 : quel trajet, et quelle longueur ?

---

Depuis 1, on va en 0 (8) ; depuis 0, en 3 (6) ; depuis 3, en 2 (11) ; retour de 2 à 1 (10). Trajet 1, 0, 3, 2, longueur 35.
:::

::: retenir
La ville non visitée la plus proche à chaque étape est une stratégie gloutonne, qui ne garantit pas le plus court circuit.
:::

## 🔎 Ville_proche_non_visit : un minimum sous condition

Au milieu du circuit, le livreur est en 3 et ne peut aller que vers les villes encore non visitées.
Comment écrire cette recherche d'un minimum avec une condition ?

::: definition
Les villes sont numérotées de 0 à n − 1. **D** est la matrice des distances et **Visite** un tableau de booléens : Visite[j] vaut Vrai si la ville j est déjà prise. La fonction retourne la ville **non visitée** j qui rend D[c, j] minimal, c étant la **ville en cours**.
:::

Nouveaux types : Mat = Tableau de 20 lignes * 20 colonnes Entier ; Vis = Tableau de 20 Booléen.
En Python, `D = array([[int()] * n] * n)` crée la matrice, que deux boucles remplissent ensuite ; `Visite = array([False] * n)` et `Trajet = array([int()] * n)` créent les deux tableaux.

```
Fonction Ville_proche_non_visit (c, n : Entier,
                 D : Mat, Visite : Vis) : Entier
DEBUT
    ind ← 0
    Tant que Visite[ind] Faire
        ind ← ind + 1
    Fin Tant que
    Pour j de ind + 1 à n - 1 Faire
        Si Non Visite[j] Et D[c, j] < D[c, ind] Alors
            ind ← j
        FinSi
    Fin Pour
    Retourner ind
FIN
```

| Objet  | Type/Nature |
| ------ | ----------- |
| ind, j | Entier      |

```python
from numpy import array

def Ville_proche_non_visit(c, n, D, Visite):
    ind = 0
    while Visite[ind]:
        ind = ind + 1
    for j in range(ind + 1, n):
        if not Visite[j] and D[c, j] < D[c, ind]:
            ind = j
    return ind
```

::: exemple Le deuxième choix du circuit : c = 4, Visite = (Vrai, Faux, Faux, Faux, Vrai)

1. La première ville non visitée est la ville 1 : ind = 1, avec D[4, 1] = 20.
2. j = 2 : non visitée et 19 < 20, donc ind = 2.
3. j = 3 : non visitée et 18 < 19, donc ind = 3.
4. j = 4 : déjà visitée. La fonction retourne 3 ✓.

:::

::: piege
**Erreur : mesurer les distances depuis le rang de l'étape.** On écrit D[i, j], où i est le numéro de l'étape, au lieu de D[c, j]. L'erreur tente parce que i est déjà dans la boucle qui appelle la fonction. Mais à l'étape i = 2, les villes sont mesurées depuis la ville 2 et non depuis la ville où l'on se trouve.
:::

::: verifie À toi : suivre la fonction
Avec le tableau des distances, que retourne la fonction pour c = 1 et Visite = (Vrai, Vrai, Faux, Faux, Vrai) ?

---

ind = 2, avec D[1, 2] = 31. Pour j = 3, 26 < 31 : ind = 3. La ville 4 est visitée. La fonction retourne 3.
:::

::: retenir
On cherche le minimum parmi les villes non visitées, depuis la ville en cours c, avec un test strict : à égalité, le plus petit numéro reste.
:::

## 🧱 Distance, Visite et Trajet : former le circuit

La fonction fait un choix. Le programme doit enchaîner les choix, garder l'ordre de visite, puis mesurer le circuit.
Quels tableaux remplir, et comment compter le retour au départ ?

::: definition
**Trajet** est un tableau d'entiers : Trajet[k] est la ville visitée au rang k, et Trajet[0] est le départ. Le retour au départ n'y est pas rangé. Nouveau type : Traj = Tableau de 20 Entier.
:::

```
Procédure Former_Trajet (n, depart : Entier,
      D : Mat, @Visite : Vis, @Trajet : Traj)
DEBUT
    Pour i de 0 à n - 1 Faire
        Visite[i] ← Faux
    Fin Pour
    Trajet[0] ← depart
    Visite[depart] ← Vrai
    Pour i de 1 à n - 1 Faire
        Trajet[i] ← Ville_proche_non_visit (Trajet[i - 1], n, D, Visite)
        Visite[Trajet[i]] ← Vrai
    Fin Pour
FIN

Fonction Longueur (n : Entier, D : Mat, Trajet : Traj) : Entier
DEBUT
    s ← 0
    Pour i de 0 à n - 2 Faire
        s ← s + D[Trajet[i], Trajet[i + 1]]
    Fin Pour
    Retourner s + D[Trajet[n - 1], Trajet[0]]
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i, s  | Entier      |

```python
def Former_Trajet(n, depart, D, Visite, Trajet):
    for i in range(n):
        Visite[i] = False
    Trajet[0] = depart
    Visite[depart] = True
    for i in range(1, n):
        Trajet[i] = Ville_proche_non_visit(Trajet[i - 1], n, D, Visite)
        Visite[Trajet[i]] = True

def Longueur(n, D, Trajet):
    s = 0
    for i in range(n - 1):
        s = s + D[Trajet[i], Trajet[i + 1]]
    return s + D[Trajet[n - 1], Trajet[0]]
```

::: exemple Les tableaux pour le départ 0

Visite ne contient que Faux, puis Trajet[0] = 0 et Visite[0] = Vrai. À i = 1, la ville en cours est 0 et le choix est 4 ; i = 2 donne 3, et la suite est 0, 4, 3, 2, 1.

:::

::: piege
**Erreur : oublier Visite[depart] ← Vrai.** La ville de départ reste « non visitée ». Comme D[0, 0] = 0 est plus petit que toute autre distance, la première ville choisie depuis 0 est 0 elle-même : on obtient 0, 0, 4, 3, 2 et la ville 1 n'est jamais visitée.
:::

::: verifie À toi : la longueur d'un trajet
Que retourne Longueur pour n = 5 et le trajet 1, 4, 0, 2, 3 ?

---

20 + 9 + 13 + 6 = 48, puis le retour D[3, 1] = 26 : 74.
:::

::: retenir
Visite marque les villes prises, Trajet garde l'ordre, et Longueur ajoute le retour au départ.
:::

## 🧭 Autres approches : insertion et énumération

La stratégie de la ville la plus proche a donné 91 alors qu'un circuit de 74 existe.
Comment construire un meilleur circuit, et comment être certain d'avoir le plus court ?

::: definition
**Insertion** : on part de l'itinéraire 0, 1 (aller et retour), puis on insère chaque ville suivante P (2, 3, …, n − 1) entre deux villes consécutives a et b, y compris entre la dernière et la première, à la place qui allonge le moins : coût = d(a, P) + d(P, b) − d(a, b). En cas d'égalité, on garde la dernière place trouvée en parcourant de gauche à droite.
**Énumération** : on liste tous les trajets possibles et on garde le plus court. Avec un départ fixé, il y a (n − 1) ! trajets : 24 pour 5 villes.
:::

::: exemple L'insertion sur le tableau des distances

1. Itinéraire 0, 1. Pour la ville 2, les deux places coûtent 13 + 31 − 27 = 17 : égalité, on garde la dernière, d'où 0, 1, 2.
2. Ville 3 : entre 0 et 1, 14 + 26 − 27 = 13 ; entre 1 et 2, 26 + 6 − 31 = 1 ; entre 2 et 0, 6 + 14 − 13 = 7. D'où 0, 1, 3, 2.
3. Ville 4 : les quatre places coûtent 2, 12, 31 et 15, d'où 0, 4, 1, 3, 2.
4. Longueur : 9 + 20 + 26 + 6 + 13 = 74. Ici l'insertion trouve 74, mais rien ne le garantit en général.

:::

::: piege
**Erreur : oublier de retrancher d(a, b) dans le coût d'insertion.** L'erreur tente parce qu'on ne regarde que les nouveaux segments. Mais l'ancien segment a-b disparaît : pour la ville 3, on comparerait 40, 32 et 20 et l'on obtiendrait 0, 1, 2, 3 au lieu de 0, 1, 3, 2.
:::

::: propriete
Seule l'énumération garantit le plus court circuit ; l'insertion et la ville la plus proche sont des stratégies sans garantie.
Cas limite : le nombre de trajets explose : 120 pour 6 villes, 362 880 pour 10 villes. Chaque circuit apparaît deux fois, une fois dans chaque sens.
:::

::: verifie À toi : compter les trajets
Combien de trajets partent d'une ville fixée pour 7 villes ?

---

Les 6 autres villes se visitent dans n'importe quel ordre : 6 × 5 × 4 × 3 × 2 × 1 = 720, c'est-à-dire (7 − 1) !.
:::

::: retenir
L'insertion place chaque ville là où elle allonge le moins ; seule l'énumération des (n − 1) ! trajets garantit le plus court.
:::

## 🔢 Les permutations dans l'ordre lexicographique

Pour énumérer, il faut lister tous les ordres, sans en oublier ni répéter. Pour les nombres 1, 2, 3 : 123, 132, 213, 231, 312, 321, comme dans un dictionnaire.
Comment passer d'un ordre au suivant, sans les garder tous en mémoire ?

::: definition
Une permutation des nombres 1 à n est rangée dans T[0..n − 1]. Dans l'**ordre lexicographique**, on part de (1, 2, …, n) ; la dernière est (n, …, 1). Pour passer de T à la suivante (sujet du baccalauréat 1992) :

1. i = le plus grand indice tel que T[i − 1] < T[i] (s'il n'y en a aucun, T est la dernière) ;
2. j = le plus grand indice tel que T[i − 1] < T[j] ;
3. permuter T[i − 1] et T[j] ;
4. renverser T[i], …, T[n − 1].

:::

Nouveau type : Perm = Tableau de 20 Entier. `PGI` (plus grand i) rend i, ou 0 s'il n'y en a pas ; `PGJ` (plus grand j) rend j, avec r = i. On n'appelle `PGJ` que si r > 0.

```
Fonction PGI (T : Perm, n : Entier) : Entier
DEBUT
    i ← n - 1
    Tant que i > 0 Et T[i - 1] ≥ T[i] Faire
        i ← i - 1
    Fin Tant que
    Retourner i
FIN

Fonction PGJ (T : Perm, n, r : Entier) : Entier
DEBUT
    j ← n - 1
    Tant que T[j] ≤ T[r - 1] Faire
        j ← j - 1
    Fin Tant que
    Retourner j
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| i, j  | Entier      |

```python
def PGI(T, n):
    i = n - 1
    while i > 0 and T[i - 1] >= T[i]:
        i = i - 1
    return i

def PGJ(T, n, r):
    j = n - 1
    while T[j] <= T[r - 1]:
        j = j - 1
    return j
```

::: exemple Le successeur de (1, 3, 4, 2)

1. T[1] = 3 < T[2] = 4, mais T[2] > T[3] : i = 2. Et T[1] est inférieur à T[2], pas à T[3] : j = 2.
2. On permute T[1] et T[2] : (1, 4, 3, 2), puis on renverse T[2..3] : (1, 4, 2, 3) ✓.

:::

::: piege
**Erreur : oublier de renverser la fin.** On s'arrête à (1, 4, 3, 2). L'erreur tente parce que l'échange semble avoir « fait avancer » la permutation. Mais la fin était la plus grande possible : sans la remettre croissante, on saute (1, 4, 2, 3).
:::

::: verifie À toi : un successeur
Quel est le successeur de (2, 4, 3, 1) ?

---

i = 1 ; j = 2, car T[2] = 3 > 2 mais T[3] = 1. On permute T[0] et T[2] : (3, 4, 2, 1), puis on renverse T[1..3] : (3, 1, 2, 4).
:::

::: retenir
Le successeur lexicographique se calcule en quatre étapes : i, j, permutation, renversement.
:::

## ♛ Les huit dames : la contrainte, la représentation et le test

On veut placer 8 dames sur un échiquier de 8 cases sur 8, de sorte qu'aucune ne puisse prendre une autre. Une dame menace toute sa ligne, toute sa colonne et ses deux diagonales.
Comment représenter un placement pour qu'un programme teste les menaces ?

::: definition
Le **problème des n dames** : placer n dames sur un échiquier n × n sans que deux dames soient sur la même ligne, la même colonne ou la même diagonale.
Il y a une dame par ligne : dans un tableau T, T[i] est la **colonne** de la dame de la ligne i. Lignes et colonnes sont numérotées de 0 à n − 1.
:::

::: figure Dames en ligne 0 colonne 1 et ligne 1 colonne 3 : en ligne 2, seule la case de la colonne 0 est libre (ok) ; les trois autres sont menacées (×)
<svg viewBox="0 0 280 250">
<title>Échiquier 4 par 4 : dames en ligne 0 colonne 1 et ligne 1 colonne 3 ; en ligne 2, seule la colonne 0 est libre</title>
<text x="70" y="18" font-size="13" text-anchor="middle" fill="#0f172a">0</text><text x="122" y="18" font-size="13" text-anchor="middle" fill="#0f172a">1</text><text x="174" y="18" font-size="13" text-anchor="middle" fill="#0f172a">2</text><text x="226" y="18" font-size="13" text-anchor="middle" fill="#0f172a">3</text>
<text x="30" y="57" font-size="13" text-anchor="middle" fill="#0f172a">0</text><text x="30" y="109" font-size="13" text-anchor="middle" fill="#0f172a">1</text><text x="30" y="161" font-size="13" text-anchor="middle" fill="#0f172a">2</text><text x="30" y="213" font-size="13" text-anchor="middle" fill="#0f172a">3</text>
<rect x="44" y="26" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="96" y="26" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="148" y="26" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="200" y="26" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/>
<rect x="44" y="78" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="96" y="78" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="148" y="78" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="200" y="78" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/>
<rect x="44" y="130" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="96" y="130" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="148" y="130" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="200" y="130" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/>
<rect x="44" y="182" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="96" y="182" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><rect x="148" y="182" width="52" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><rect x="200" y="182" width="52" height="52" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/>
<circle cx="122" cy="52" r="17" fill="#dc2626" stroke="#0f172a" stroke-width="1.6"/><text x="122" y="57" font-size="14" font-weight="bold" text-anchor="middle" fill="#ffffff" stroke="#0f172a" stroke-width="0.6">D</text>
<circle cx="226" cy="104" r="17" fill="#dc2626" stroke="#0f172a" stroke-width="1.6"/><text x="226" y="109" font-size="14" font-weight="bold" text-anchor="middle" fill="#ffffff" stroke="#0f172a" stroke-width="0.6">D</text>
<rect x="47" y="133" width="46" height="46" fill="#bbf7d0" stroke="#0f6e56" stroke-width="2"/><text x="70" y="161" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">ok</text>
<rect x="99" y="133" width="46" height="46" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="122" y="163" font-size="22" font-weight="bold" text-anchor="middle" fill="#7f1d1d">×</text>
<rect x="151" y="133" width="46" height="46" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="174" y="163" font-size="22" font-weight="bold" text-anchor="middle" fill="#7f1d1d">×</text>
<rect x="203" y="133" width="46" height="46" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="226" y="163" font-size="22" font-weight="bold" text-anchor="middle" fill="#7f1d1d">×</text>
</svg>
:::

Dans la figure, T[0] = 1 et T[1] = 3. Une case (lig, col) est sur la diagonale de la dame de la ligne j si l'écart de colonnes Abs (T[j] − col) égale l'écart de lignes lig − j.

::: exemple Tester les quatre cases de la ligne 2

1. Colonne 0 : Abs (1 − 0) = 1 ≠ 2 et Abs (3 − 0) = 3 ≠ 1 : libre.
2. Colonne 1 : T[0] = 1, même colonne : menacée.
3. Colonne 2 : Abs (3 − 2) = 1 = 2 − 1, diagonale de la dame de la ligne 1 : menacée.
4. Colonne 3 : T[1] = 3, même colonne : menacée.

:::

::: piege
**Erreur : ne tester que les colonnes.** On place la dame en colonne 2, qu'aucune dame n'occupe. L'erreur tente parce que la diagonale se voit moins dans un tableau. Mais la dame de la ligne 1 menace cette case en diagonale.
:::

::: propriete
La case (lig, col) est **menacée** par la dame d'une ligne j < lig si T[j] = col ou Abs (T[j] − col) = lig − j.
Cas limite : en ligne 0, aucune dame n'est placée : toutes les colonnes sont libres. Si T est une solution, T'[i] = n − 1 − T[i] (miroir gauche-droite) en est une aussi.
:::

::: verifie À toi : une diagonale
Six colonnes, avec T[0] = 4, T[1] = 1, T[2] = 5. La case (3, 3) est-elle menacée ?

---

j = 0 : Abs (4 − 3) = 1 ≠ 3. j = 1 : Abs (1 − 3) = 2 = 3 − 1. La case est menacée en diagonale par la dame de la ligne 1.
:::

::: retenir
T[i] est la colonne de la dame de la ligne i ; la case (lig, col) est menacée si T[j] = col ou Abs (T[j] − col) = lig − j.
:::

## ↩️ Le retour sur trace

On place les dames ligne après ligne, en prenant la première colonne libre. Pour quatre dames, la première en colonne 0 et la deuxième en colonne 2 mènent à une ligne sans aucune case libre.
Que faire quand on est bloqué : s'arrêter, tout recommencer, ou revenir un peu en arrière ?

::: definition
Le **retour sur trace** (en anglais **backtracking**) consiste à revenir légèrement en arrière sur des décisions prises afin de sortir d'un blocage.
Pour les dames : si une ligne n'a aucune case libre (**impasse**), on revient à la ligne précédente et on essaie la colonne libre suivante ; s'il n'y en a plus, on remonte encore.
:::

Le test d'une case devient la fonction Menace (nouveau type : Ech = Tableau de 15 Entier) :

```
Fonction Menace (T : Ech,
                 lig, col : Entier) : Booléen
DEBUT
    m ← Faux
    Pour j de 0 à lig - 1 Faire
        Si T[j] = col Ou Abs (T[j] - col) = lig - j Alors
            m ← Vrai
        FinSi
    Fin Pour
    Retourner m
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| m     | Booléen     |
| j     | Entier      |

```python
def Menace(T, lig, col):
    m = False
    for j in range(lig):
        if T[j] == col or abs(T[j] - col) == lig - j:
            m = True
    return m
```

::: exemple La recherche pour quatre dames

| T déjà placé | Colonnes libres de la ligne suivante | Décision                             |
| ------------ | ------------------------------------ | ------------------------------------ |
| (0)          | 2 et 3                               | on place 2                           |
| (0, 2)       | aucune                               | impasse : retour, on essaie 3        |
| (0, 3)       | 1                                    | on place 1                           |
| (0, 3, 1)    | aucune                               | impasse : retours, ligne 0 colonne 1 |
| (1)          | 3                                    | on place 3                           |
| (1, 3)       | 0                                    | on place 0                           |
| (1, 3, 0)    | 2                                    | solution (1, 3, 0, 2)                |

:::

La suite de la recherche (colonnes 2 puis 3 à la ligne 0) trouve la seconde solution, (2, 0, 3, 1).

::: piege
**Erreur : croire qu'une impasse prouve qu'il n'y a pas de solution.** La branche (0, 2) est bloquée et l'on conclut que la dame de la ligne 0 ne peut pas aller en colonne 0. L'erreur tente parce que le blocage est réel. Mais il ne condamne que cette branche : (0, 3) reste à essayer. On abandonne la branche, jamais la recherche.
:::

::: propriete
Le retour sur trace explore toutes les branches : une impasse n'abandonne que la dernière décision. Le problème n'a aucune solution quand toutes les branches échouent.
Cas limite : c'est le cas pour n = 2 et n = 3.
:::

::: verifie À toi : une impasse immédiate
Pour trois dames, la dame de la ligne 0 est en colonne 1. Que se passe-t-il à la ligne 1 ?

---

La colonne 1 est prise ; les colonnes 0 et 2 sont sur ses diagonales. La ligne 1 est une impasse : on passe à la colonne 2 de la ligne 0.
:::

::: retenir
Le retour sur trace revient en arrière dès qu'une impasse apparaît et essaie la décision suivante.
:::

## 🧮 Place_dame : le placement récursif et le comptage

La récursivité fait le retour en arrière toute seule : quand un appel se termine, l'appel précédent reprend et passe à la colonne suivante.
Comment compter les solutions ?

::: definition
`Place_dame (T, lig, nbd)` retourne le nombre de façons de terminer le placement, les lignes 0 à lig − 1 étant posées.
**Cas particulier** : lig = nbd, toutes les dames sont posées : 1 solution. **Cas général** : pour chaque colonne libre, on pose la dame et on appelle `Place_dame` sur la ligne suivante. `Place_dame` ne s'appelle qu'elle-même, mais dans une boucle : elle peut donc lancer plusieurs appels, l'un après l'autre.
:::

```
Fonction Place_dame (@T : Ech,
                     lig, nbd : Entier) : Entier
DEBUT
    Si lig = nbd Alors
        Retourner 1
    FinSi
    nb ← 0
    Pour col de 0 à nbd - 1 Faire
        Si Non Menace (T, lig, col) Alors
            T[lig] ← col
            nb ← nb + Place_dame (T, lig + 1, nbd)
        FinSi
    Fin Pour
    Retourner nb
FIN
```

| Objet   | Type/Nature |
| ------- | ----------- |
| nb, col | Entier      |

```python
def Place_dame(T, lig, nbd):
    if lig == nbd:
        return 1
    nb = 0
    for col in range(nbd):
        if not Menace(T, lig, col):
            T[lig] = col
            nb = nb + Place_dame(T, lig + 1, nbd)
    return nb
```

::: exemple Compter les solutions pour nbd = 4

1. L'appel Place_dame(array([0] * 4), 0, 4) parcourt les branches de la recherche : 1 appel avec lig = 0, puis 4, 6, 4 et 2 appels avec lig = 1, 2, 3 et 4.
2. Les deux appels avec lig = 4 retournent 1 : le total est 2 ✓.

:::

| n         | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| solutions | 1   | 0   | 0   | 2   | 10  | 4   | 40  | 92  |

::: piege
**Erreur : arrêter la récursion une ligne trop tôt.** On écrit « Si lig = nbd − 1 » en pensant à « la dernière ligne ». Mais cet appel n'a pas encore posé la dame de cette ligne : pour nbd = 4, on compte 4 placements de trois dames au lieu de 2 solutions.
:::

::: propriete
Le nombre de solutions ne suit pas une règle simple (4 pour n = 6 mais 40 pour n = 7) et croît très vite ensuite : 2 279 184 pour n = 15.
Cas limite : n = 1 a une solution ; n = 2 et n = 3 n'en ont aucune.
:::

::: verifie À toi : compter les appels
Pour nbd = 2, combien d'appels de Place_dame (le premier compris) et quel résultat ?

---

L'appel avec lig = 0 essaie les deux colonnes : 2 appels avec lig = 1. Dans chacun, les deux colonnes sont menacées. Total : 3 appels, résultat 0.
:::

::: retenir
Place_dame pose une dame par ligne, compte 1 quand lig = nbd, et le retour d'un appel fait le retour sur trace.
:::

> 🏆 Dernier boss franchi : tu sais choisir entre règle simple et exploration, et ramener l'exploration à une récursivité. Le chapitre est conquis.
