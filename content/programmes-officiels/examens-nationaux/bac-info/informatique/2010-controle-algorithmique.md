---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2010
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2010-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2010-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: dca03a5b2bdbc85dde223956b6839adbe427bc35a5a24eedea7ffd54c02c7896
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2010 — SESSION DE CONTRÔLE — SECTION : Sciences de l'informatique — ÉPREUVE : Algorithmique et programmation — DURÉE : 3h — COEFFICIENT : 2,25 — « Le sujet comporte 3 pages numérotées de 1/3 à 3/3 ».

*(Toutes les réponses se feront sur votre feuille de copie)*

Le sujet est divisé en **Partie I (10 points)** (exercices 1 à 3) et **Partie II (10 points)** (problème).

## Exercice 1 (3 points)

Soit l'algorithme de la fonction **f** suivante :

```
0) Fonction f (n:entier ; T: TAB):..................
1) i ← 2
   f ← vrai
   Répéter
       Si T[i-1] > T[i]
       Alors
             f ← faux
       Sinon
             i ← i + 1
       Finsi
   Jusqu'à (NON (f)) ou (i = n + 1)
2) Fin f
```

Avec **TAB** un type utilisateur représentant un tableau de **20** réels et **T** un tableau de **n** éléments

**Questions :**

1) Donner le type de la fonction **f**
2) Soit le tableau U suivant :

   | U | 2 | 3.5 | …… | 19.9 | 29 |
   | --- | --- | --- | --- | --- | --- |
   | indice | 1 | 2 | 3 | 4 | 5 |

   et soit l'appel de la fonction **f** dans un programme :

```
Si f(n,U) Alors écrire ("les valeurs sont correctes")
          Sinon écrire ("les valeurs ne sont pas correctes")
FinSi
```

   Proposer une valeur à mettre dans la 3ᵉᵐᵉ case du tableau U, pour que le programme appelant affiche le message "les valeurs sont correctes".
3) Quel est le rôle de cette fonction ?

## Exercice 2 (3 points)

Un entier **n** (**n** ≥ **10**) est divisible par **25**, si le nombre formé par ses deux derniers chiffres les plus à droites [sic] est égal à **00** ou **25** ou **50** ou **75**.

**Exemple : 679775** est divisible par **25** car le nombre formé par ces deux derniers chiffres est égal à **75**.

Ecrire une analyse d'une fonction qui vérifie si un entier **n** est divisible par **25** en utilisant le principe décrit précédemment.

## Exercice 3 (4 points)

Ecrire l'algorithme d'un module permettant de calculer et d'afficher la valeur approchée de **π** à 10⁻⁴ près en utilisant la formule suivante :

π = 2/1! + ((1!)² 2²)/3! + ((2!)² 2³)/5! + ((3!)² 2⁴)/7! + … = Σ (n=0 à ∞) (2ⁿ⁺¹ (n!)²) / (2n+1)!

Avec **n!** = 1\* 2 \* 3 \* 4\* … \* n

Le calcul s'arrête lorsque la différence entre deux termes consécutifs devient inférieure ou égale à 10⁻⁴

## Problème (Partie II, 10 points)

On se propose d'écrire un programme permettant de :

- remplir une matrice carrée **M** de taille (**n x n**) selon le principe décrit ci-dessous. **n** est un entier donné (**5 ≤ n ≤10**)
- remplir, à partir de **M**, un fichier texte nommé **diagonal.txt** situé sur la racine du disque dur C:
- déterminer et afficher toutes les lignes de ce fichier qui contiennent **au moins *quatre chiffres différents***

Le remplissage de la matrice **M** et du fichier **diagonal.txt** est décrit ci-dessous :

1) le remplissage de la matrice **M**, doit tenir compte des règles suivantes :
   - La première ligne de la matrice **M** est remplie, **d'une façon aléatoire (au hasard)**, par des chiffres de 1 à 9.
   - A partir de la deuxième ligne de la matrice **M**, un élément quelconque **M[*l,c*]** est déterminé en faisant la somme des éléments de la ligne **(*l*-1)**, en commençant à partir de l'élément **M[*l*-1,*c*]**
   - Le nombre de cases remplies pour une ligne ***l*** est : ***n - l+1***.

   [Figure ci-contre : matrice 6×6, colonnes numérotées 1 à 6, lignes 1 à 6 ; la case M[3, 4] = 16 est grisée. Les cases « — » sont vides.]

   | | 1 | 2 | 3 | 4 | 5 | 6 |
   | --- | --- | --- | --- | --- | --- | --- |
   | **1** | 2 | 5 | 1 | 8 | 3 | 1 |
   | **2** | 20 | 18 | 13 | 12 | 4 | — |
   | **3** | 67 | 47 | 29 | 16 | — | — |
   | **4** | 159 | 92 | 45 | — | — | — |
   | **5** | 296 | 137 | — | — | — | — |
   | **6** | 433 | — | — | — | — | — |

   **Exemple** : (voir la figure ci-contre)
   **M [2, 1]** = 2 + 5 +1 + 8 + 3 + 1 = 20      **M [3, 4]** = 12 + 4 = 16

2) Chaque ligne du fichier **diagonal.txt** contiendra les éléments de **M** se trouvant sur une diagonale droite, en commençant par celle à gauche et de haut en bas, de telle sorte que :
   - La ligne N°1 du fichier contient M [1, 1] c'est à dire **2**
   - La ligne N°2 du fichier contient M [1, 2] suivi de M [2, 1] c'est-à-dire **520**
   - La ligne N°3 du fichier contient M [1, 3] suivi de M [2, 2] suivi de M [3, 1] c'est-à-dire **11867**
   - ………

Pour l'exemple précédant [sic], le contenu du fichier **diagonal.txt** sera comme suit :

```
2
520
11867
81347159
3122992296
141645137433
```

et les lignes qui seront affichées sont :

**11867**
**81347159**
**3122992296**
**141645137433**

En effet :

- La ligne numéro 1 n'est pas affichée car elle ne contient qu'un seul chiffre.
- La ligne numéro 2 n'est pas affichée car on ne trouve que 3 chiffres distincts.
- Les lignes numéro 3, 4, 5 et 6 seront affichées car elles contiennent chacune au moins 4 chiffres distincts.

**Travail demandé**

1. Analyser le problème en le décomposant en modules et déduire l'algorithme du programme principal qui permet de réaliser le traitement décrit précédemment.
2. Analyser chacun des modules envisagés précédemment et en déduire les algorithmes correspondants.
