---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2011
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2011-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2011-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 96d49dabae2964d54bf93fe47ca2961bb97b36b773612429ff24db42d84fe680
lecture: mixte
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2011 — SESSION DE CONTRÔLE — SECTION : Sciences de l'Informatique — ÉPREUVE THÉORIQUE : Algorithmique et programmation — DURÉE : 3h — COEFFICIENT : 2.25 — « Le sujet comporte 3 pages numérotées de 1/3 à 3/3 ».

« Les réponses à l'exercice n°1 doivent être rédigées sur cette même page 1/3 qui doit être remise avec la feuille de copie » (la page 1 porte un cartouche d'identité détachable).

Le sujet est divisé en **Première partie (10 points)** (exercices 1 à 3) et **Deuxième partie (10 points)** (problème).

## Exercice 1 (3 points)

Soient les algorithmes suivants qui permettent de réaliser des traitements sur des chiffres d'affaires **(CA)**, saisis par l'utilisateur.

Version 1 :

```
0) DEBUT Version1
1) COMPTEUR ← X
   SOMME ← 0
   Tant Que COMPTEUR < 4 Faire
          Ecrire("Saisir le chiffre d'affaires : ")
          Lire(CA)
          COMPTEUR ← COMPTEUR +1
          SOMME ← SOMME + CA
   Fin Tant Que
2) Ecrire ("Somme des chiffres d'affaires : ", SOMME)
3) Fin Version1
```

Version 2 :

```
0) DEBUT Version2
1) SOMME ← 0
2) Pour COMPTEUR de 0 à 3 Faire
          Ecrire("Saisir le chiffre d'affaires : ")
          Lire(CA)
          SOMME ← SOMME + CA
   Fin Pour
3) Ecrire ("Somme des chiffres d'affaires : ", SOMME)
4) Fin Version2
```

Pour chacune des questions suivantes, valider les propositions par **V** si la réponse est correcte ou par **F** dans le cas contraire.

1- ***Dans la version n°1***, quelle(s) est (sont) la (les) valeur(s) de la variable **X** qui permet(tent) l'exécution de la boucle Tant Que?

   ☐ 0  ☐ 3  ☐ 4  ☐ 5

2- ***Dans la version n°1***, quelle(s) est (sont) la(les) valeur(s) de la variable **X** qui permet(tent) de saisir exactement **10** chiffres d'affaires (**CA**) ?

   ☐ – 6  ☐ – 4  ☐ 6  ☐ 10

3- ***Dans la version n°2***, que contiendra la variable **SOMME** à la fin de l'exécution de cet algorithme si l'utilisateur saisit dans l'ordre, les valeurs **0, 10, 20** puis **30** ?

   ☐ 0  ☐ 30  ☐ 40  ☐ 60

## Exercice 2 (3,5 points)

Soit la suite **U** définie par :

```
⎧ U₀ = 1 + 1/m          (avec m, un entier strictement positif)
⎩ Uₙ = 1 + 1/Uₙ₋₁       pour tout entier naturel n≥1
```

1) Ecrire **l'algorithme** d'une fonction intitulée **Calc_Suite** qui permet de calculer le **n**ⁱᵉᵐᵉ terme de cette suite pour un entier **m**. (**m** et **n** sont deux entiers saisis dans le programme appelant)
2) Quel est l'ordre de récurrence de cette fonction ? Justifier la réponse.

## Exercice 3 (3,5 points)

Si **ℓ** et **c** désignent respectivement une ligne et une colonne d'une matrice d'entiers notée **Mat**, de dimension **M** x **N**, on dit **qu'une ligne ℓ est symétrique**, si :

Pour tout élément de cette ligne : **Mat[ℓ , c] = Mat[ℓ , N – c + 1]**

Ecrire **l'analyse** d'un module intitulé **Nb_Lig_Sym** permettant de déterminer le **nombre de lignes symétriques** dans la matrice **Mat**.

## Problème (Deuxième partie, 10 points)

Dans le cadre de la réalisation d'un projet scientifique, deux chercheurs résidants [sic] dans deux pays différents, s'échangent des données sur Internet. Pour assurer la confidentialité de leur projet, les messages échangés sont cryptés.
Le message initial se compose au maximum de **50** lignes et chaque ligne contient **50** caractères au maximum. Ce message est stocké dans un fichier texte intitulé « **TxtInit.txt** » sur la racine du lecteur **C**. En supposant que ce texte est déjà saisi, on se propose de créer un deuxième fichier texte intitulé « **TxtCryp.txt** » contenant le message qui sera crypté de la manière suivante :

**1ʳᵉ étape :**
Remplir une matrice d'entiers **MC** par les codes ASCII (en base 10) des caractères du message initial. Chaque ligne de la matrice contiendra les codes ASCII des caractères d'une ligne du fichier « **TxtInit.txt** ». Le nombre de lignes de la matrice **MC** est égal au nombre de lignes du fichier « **TxtInit.txt** » et le nombre de colonnes de la matrice **MC** est égal à la longueur (**long_max**) de la plus longue ligne du fichier.
Pour les lignes ayant une longueur inférieure à **long_max**, on complète les cases restées vides par le code ASCII du caractère **espace** (qui est égal à 32).

**2ᵉ étape :**
Convertir, dans la même matrice, tous les éléments de **MC** en base **8**.

**3ᵉ étape :**
Stocker dans « **TxtCryp.txt** », les colonnes de la matrice **MC**, de la colonne la plus à gauche à la colonne la plus à droite. Chaque colonne de la matrice **MC** occupera une ligne et les éléments de cette ligne seront séparés par le caractère **espace**.

***Exemple :***

Si le fichier « **TxtInit.txt** » contient le texte suivant,

```
Bonjour
Test1
Merci
```

alors les étapes de détermination du fichier « **TxtCryp.txt** » seront les suivantes :

**1ʳᵉ étape :** A partir du fichier « **TxtInit.txt** » précédent, on obtient la matrice **MC** suivante :

| MC | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1** | 66 | 111 | 110 | 106 | 110 [sic : « o » a pour code 111] | 117 | 114 |
| **2** | 84 | 101 | 115 | 116 | 49 | 32 | 32 |
| **3** | 77 | 101 | 114 | 99 | 105 | 32 | 32 |

Où **66** est le code ASCII de « **B** », 111 celui de « **o** », … et **32** le code ASCII du caractère **espace**.

**2ᵉ étape :** Après la conversion en base 8, on obtient la matrice **MC** suivante :

| MC | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1** | 102 | 157 | 156 | 152 | 156 [sic, suite de l'étape 1] | 165 | 162 |
| **2** | 124 | 145 | 163 | 164 | 61 | 40 | 40 |
| **3** | 115 | 145 | 162 | 143 | 151 | 40 | 40 |

[La case (1,7) est entourée et fléchée :] **162** est la conversion en base 8 de **(114)₁₀**

**3ᵉ étape :** A partir de la matrice **MC** précédente, on obtient le fichier « **TxtCryp.txt** » suivant :

```
102 124 115
157 145 145
156 163 162
152 164 143
156 61 151
165 40 40
162 40 40
```

[La 4ᵉ ligne est entourée et fléchée :] La ligne n°4 du fichier « **TxtCryp.txt** » correspond à la colonne n°4 de la matrice **MC**.

**Travail demandé :**

1. Analyser le problème en le décomposant en modules et en déduire l'algorithme du programme principal.
2. Analyser chacun des modules envisagés précédemment et en déduire les algorithmes correspondants.
