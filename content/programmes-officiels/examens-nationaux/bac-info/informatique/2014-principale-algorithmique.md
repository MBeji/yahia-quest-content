---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2014
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2014-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2014-principale.pdf"
consulte_le: 2026-12-23
sha256: 53f22511def6552cad017f015beb96b142f6d0749960355eb1d99678b641bdab
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2014 — SESSION PRINCIPALE — Section : Sciences de l'informatique — Épreuve : ALGORITHMIQUE ET PROGRAMMATION — Durée : 3 H — Coefficient : 2,25 — 4 pages (pagination « 1 / 4 » à « 4 / 4 »).

## Exercice 1 (2,25 points)

Soient les algorithmes et les tableaux des déclarations suivants :

```
0) Début Jeux
1) g1.balle ← vrai, g2.balle ← faux, g3.balle ← faux
2) N← aléatoire(10) + 1
3) Pour i de 1 à N Faire
        Proc jeu1(g1, g2)
        Proc jeu2(g2, g3)
        Proc jeu1(g3, g1)
    Fin Pour
4) Si (g1.balle)
             Alors Ecrire ("Balle sous gobelet 1")
    Sinon Si (g2.balle)
             Alors Ecrire ("Balle sous gobelet 2")
    Sinon Ecrire ("Balle sous gobelet 3")
    FinSi
5) Fin jeux
```

T.D.N.T

| Type |
| --- |
| Gobelet = enregistrement<br>balle : booléen<br>couleur : chaîne [10]<br>Fin |

T.D.O.G.

| Objet | Type/Nature |
| --- | --- |
| g1, g2, g3 | Gobelet |
| n, i | Entier |
| jeu1, jeu2 | procedure |

```
0) DEF PROC jeu1 (Var x, y : Gobelet)
1) b ← x.balle
    x.balle ← y.balle
    y.balle ← b
2) Fin jeu1
```

T.D.O.L. (jeu1)

| Objet | Type/Nature |
| --- | --- |
| b | booléen |

```
0) DEF PROC jeu2 (x, y : Gobelet)
1) b ← x.balle
    x.balle ← y.balle
    y.balle ← b
2) Fin jeu2
```

T.D.O.L. (jeu2)

| Objet | Type/Nature |
| --- | --- |
| b | booléen |

Valider chacune des propositions suivantes en mettant dans la case correspondante la lettre **V** si elle est correcte ou la lettre **F** si elle est fausse.

1- Après exécution du programme **Jeux** ci-dessus pour N=1, le message affiché sera :

☐ "Balle sous gobelet 1"  ☐ "Balle sous gobelet 2"  ☐ "Balle sous gobelet 3"

2- Soit **f** un fichier de booléens.

a- Pour remplir un champ de la variable **g3**, on peut utiliser l'instruction :

☐ Lire (g3.balle)  ☐ Lire (g3.couleur)  ☐ Lire (f, g3.balle)

b- Pour afficher le contenu de la variable **g1**, on peut utiliser l'instruction :

☐ Ecrire (g1)  ☐ Ecrire (g1.balle, g1.couleur)  ☐ Ecrire (f, g1.balle)

## Exercice 2 (2,75 points)

Soit la suite **U** définie par :

```
⎧ U₀ est un entier positif pris au hasard (avec 3 ≤ U₀ < 40),
⎩ Uₙ = Uₙ₋₁ Div 2, si Uₙ₋₁ est pair, sinon Uₙ = 3 * Uₙ₋₁ + 1  (pour n > 0).
```

Cette suite aboutit au cycle redondant formé par les trois termes **4**, **2** et **1** à partir d'un certain rang.

**Exemple:**
Pour U₀ = 3

U₁=10  U₂=5  U₃=16  U₄=8  **U₅=4  U₆=2  U₇=1** [ces trois termes sont grisés]  U₈=4  U₉=2  U₁₀=1  U₁₁=4  U₁₂=2  U₁₃=1 …

Donc, la suite U entre dans le cycle redondant **4**, **2** et **1** à partir du 6ᵉᵐᵉ terme (rang = 6).
[sic : d'après les valeurs données, le terme 4 qui ouvre le cycle est U₅]

**Travail demandé :**

Ecrire un algorithme d'un module récursif, permettant de déterminer le rang à partir duquel la suite **U** aboutit au cycle redondant **4**, **2** et **1**.

## Exercice 3 (4 points)

On se propose de calculer le **P**lus **G**rand **C**ommun **D**iviseur (**PGCD**) de **N** entiers positifs, déjà stockés dans la **1ᵉʳᵉ** ligne d'une matrice carrée **M**. Pour ce faire :

- remplir les cases des (**N-1**) autres lignes, de sorte que la valeur d'une case **M[L,C]** est égale au PGCD des contenus de **M[L-1,C]** et **M[L-1,C+1]**.
- la case **M[N , 1]** contiendra le PGCD des **N** entiers.

**Exemple** : pour N = 4 :

[Figure : matrice 4 × 4, lignes numérotées 1 à 4 ; la ligne 1 et la case M[4,1] sont grisées ; les cases non indiquées sont vides.]

| Ligne | C=1 | C=2 | C=3 | C=4 | Annotation (flèche) |
| --- | --- | --- | --- | --- | --- |
| 1 | 60 | 48 | 16 | 34 | La 1ᵉʳᵉ ligne déjà remplie |
| 2 | 12 | 16 | 2 |  | PGCD (16, 34) (vers M[2,3]) |
| 3 | 4 | 2 |  |  | |
| 4 | 2 |  |  |  | PGCD (60, 48, 16, 34) (vers M[4,1]) |

**Travail demandé :**

Ecrire un algorithme d'un module permettant de calculer le PGCD de N entiers positifs en utilisant le procédé décrit ci-dessus.

## Problème (11 points)

Une molécule est un regroupement d'au moins deux atomes qui sont unis par des liens chimiques et elle est représentée par une formule chimique. Exemple : H₂O.

Une formule chimique est une succession de symboles d'atomes, suivi chacun par un entier représentant le nombre d'apparitions (**nbr**) de l'atome dans la molécule.

Chaque atome est symbolisé par la première lettre de son nom en majuscule, suivie éventuellement d'une deuxième lettre en minuscule pour distinguer des atomes ayant des initiales identiques. Ainsi, le **Fluor** (F) se distingue du **Fer (Fe)**, du **Fermium (Fm)** et du **Francium (Fr)**,

Le calcul de la masse molaire moléculaire d'une molécule, notée **M(Molécule)**, sera comme suit :

- pour chaque atome de la molécule, calculer le produit (**nbr x A(atome)**) où **A(atome)** est un réel représentant la masse atomique de l'atome,
- calculer la somme des produits obtenus.

*Exemple :*
*Pour la molécule dichromate de potassium (K₂Cr₂O₇) qui est constituée de 2 atomes de potassium (K), 2 atomes de chrome (Cr) et 7 atomes d'oxygène (O), sa masse molaire moléculaire M(K₂Cr₂O₇) est égale à 2\*A(K) + 2\*A(Cr) + 7\*A(O).*

*Puisque A(K) = 39,1 g/mol, A(Cr) = 52 g/mol et A(O) = 16 g/mol,*
*alors M(K₂Cr₂O₇) sera égale à 2 \* 39,1 + 2\*52 + 7 \* 16 = 294,2 g/mol*

En disposant d'un fichier texte "**Molecules.txt**" dont chaque ligne contient le ***nom*** d'une molécule suivi de sa ***formule chimique***, séparés par le caractère astérisque "**\***", écrire un programme permettant de :

- remplir un fichier "**Atomes.dat**" par les données relatives à **N** atomes (N≤50), où chacun est représenté par son **symbole** et sa **masse atomique**,
- stocker dans un fichier "**Resultats.dat**" le ***nom*** et la ***masse molaire moléculaire*** de chaque molécule figurant dans le fichier "**Molecules.txt**".

**Travail demandé :**

1- Analyser le problème en le décomposant en modules.
2- Analyser chacun des modules envisagés.
