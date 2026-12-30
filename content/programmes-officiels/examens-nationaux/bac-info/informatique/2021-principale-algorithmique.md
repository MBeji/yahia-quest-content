---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2021
type_session: principale
page: "https://examens.tn/fr/bac-2021-examen-algo-prog-s-principale-325/"
reheberge_par: examens.tn (ré-hébergeur ; en-tête officiel constaté sur le scan)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINin2YTYpdi52YTYp9mF2YrYqS/Yp9mF2KrYrdin2YbYp9iqIGFsZ29yaXRobWUgZXQgcHJvZ3JhbWF0aW9uINio2YPYp9mE2YjYsdmK2Kcg2LTYudio2Kkg2KfZhNil2LnZhNin2YXZitipLzI1NDIzLnBkZg=="
consulte_le: 2026-12-30
sha256: 4195ec2edb32b2799c297e78d917b7f99121fc7cfd56a4b54874d6defd02f23b
corrigé: aucun
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent, page 3/5) — EXAMEN DU BACCALAURÉAT, SESSION 2021 — Session principale — Section : Sciences de l'informatique — Épreuve : Algorithmique et Programmation — Durée : 3h — Coefficient de l'épreuve : 2.25 — « Le sujet comporte 5 pages numérotées de 1/5 à 5/5. Les pages 1/5 et 2/5 sont à remplir par le candidat et à rendre avec sa copie »

## Exercice 1 (2,5 points)

Soient **e** un type enregistrement formé des deux champs ***v1*** et ***v2*** respectivement de type caractère et réel, et **T** un tableau contenant deux enregistrements de type **e**.

1. Compléter le tableau de déclaration des nouveaux types suivant par une déclaration du type **e**.

   [Tableau à une colonne « Type », à compléter.]

2. Compléter le tableau ci-dessous par une déclaration de l'objet **T**.

   [Tableau à deux colonnes « Objet » et « Type/Nature » ; ligne « T », type à compléter.]

3. Valider chacune des propositions suivantes par la lettre "**V**" si elle est correcte ou par la lettre "**F**" dans le cas contraire.

   a) Soient **e1** et **e2** deux enregistrements de type **e**.
   L'instruction **e1** ← **e2**

   ☐ Permet de recopier la valeur de chaque champ de la variable **e2** dans le champ correspondant de la variable **e1**

   ☐ Permet de recopier uniquement la valeur du 1ᵉʳ champ de la variable **e2** dans le 1ᵉʳ champ de la variable **e1**

   ☐ Est incorrecte

   b) L'instruction qui permet de trier dans l'ordre croissant, selon le champ ***v1***, un tableau **T** formé de deux cases contenant chacune un enregistrement de type **e** est :

   ☐ (première proposition)

```
Si T[1] > T[2] Alors
      x ← T[1]
      T[1] ← T[2]
      T[2] ← x
FinSi
```

   ☐ (deuxième proposition)

```
Si T[1].v1 > T[2].v1 Alors
   x ← T[1]
   T[1] ← T[2]
   T[2] ← x
FinSi
```

   ☐ (troisième proposition)

```
Si T[1].v1 > T[2].v1 Alors
   x ← T[1].v1
   T[1].v1 ← T[2].v1
   T[2].v1 ← x
FinSi
```

4. Selon votre choix dans la question **3.b)**, donner le type de l'objet **x**.

***Important :*** *Chaque solution développée par le candidat sous forme d'un algorithme doit être accompagnée d'un tableau de déclaration des objets ayant la forme suivante :*

| Objet | Type/Nature | Rôle |
| --- | --- | --- |
|  |  |  |

## Exercice 2 (4,75 points)

Les points cols d'une matrice **M** d'entiers sont les éléments qui sont minimum sur leur ligne et maximum sur leur colonne.

**Exemple :** Pour la matrice **M** suivante :

| M | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 1 | 9 | 5 | 7 | 5 |
| 2 | 4 | 2 | 2 | 3 |
| 3 | 4 | 3 | 3 | 2 |
| 4 | 8 | 5 | 6 | 5 |
| 5 | 7 | 4 | 10 | 4 |

Les points cols sont : **M[1,2], M[1,4], M[4,2]** et **M[4,4]**
En effet,
M[1,2] = 5 est le minimum de la 1ᵉʳᵉ ligne et le maximum de la 2ᵉᵐᵉ colonne.
M[1,4] = 5 est le minimum de la 1ᵉʳᵉ ligne et le maximum de la 4ᵉᵐᵉ colonne.
M[4,2] = 5 est le minimum de la 4ᵉᵐᵉ ligne et le maximum de la 2ᵉᵐᵉ colonne.
M[4,4] = 5 est le minimum de la 4ᵉᵐᵉ ligne et le maximum de la 4ᵉᵐᵉ colonne.

On présente ci-après une méthode pour déterminer les points cols d'une matrice **M** de **L x C** entiers :

1. Remplir deux matrices **M_min** et **M_max** de mêmes dimensions que **M** de sorte que :
   - **M_min** contiendra des uns (1) aux positions des minimums des lignes dans **M** et des zéros dans le reste des cases.
   - **M_max** contiendra des uns (1) aux positions des maximums des colonnes dans **M** et des zéros dans le reste des cases.
2. Remplir un fichier texte **F_col** par les valeurs de **M** dont les cases de mêmes coordonnées, dans les deux matrices **M_min** et **M_max**, contiennent à la fois la valeur **1**. Chaque ligne du fichier contiendra la valeur du point col et le couple de ses coordonnées dans la matrice **M** séparés par un espace.

**Exemple :** Pour la matrice **M** de l'exemple précédent, les matrices **M_min** et **M_max** seront :

| M-Min [sic] | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 0 | 1 |
| 2 | 0 | 1 | 1 | 0 |
| 3 | 0 | 0 | 0 | 1 |
| 4 | 0 | 1 | 0 | 1 |
| 5 | 0 | 1 | 0 | 1 |

| M_Max | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 0 | 1 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1 | 0 | 1 |
| 5 | 0 | 0 | 1 | 0 |

Le contenu du fichier **F_col** sera :

```
5 (1,2)
5 (1,4)
5 (4,2)
5 (4,4)
```

En effet :

- Les cases M_min[1,2] et M_max[1,2] contiennent à la fois la valeur 1
- Les cases M_min[1,4] et M_max[1,4] contiennent à la fois la valeur 1
- Les cases M_min[4,2] et M_max[4,2] contiennent à la fois la valeur 1
- Les cases M_min[4,4] et M_max[4,4] contiennent à la fois la valeur 1

**Travail demandé :**

En utilisant le principe décrit précédemment, écrire un algorithme d'une procédure **Points_cols(M, L, C, F_col)** qui permet de remplir un fichier texte **F_col** par le(s) point(s) col(s) d'une matrice **M** de **L x C** entiers s'ils existent, sachant que **M, L** et **C** sont déjà saisis dans le programme appelant et **M** est de type **Mat**.

## Exercice 3 (4,75 points)

Soit **oct** une chaîne de caractères représentant un nombre octal. Afin de convertir ce nombre en binaire, on propose le principe suivant :

- Remplir chaque case d'un tableau **T** par une chaîne de 3 chiffres représentant l'équivalent de son indice en binaire, sachant que **T** est un tableau de chaînes contenant **8** cases numérotées du caractère "**0**" au caractère "**7**".
- Déterminer l'équivalent binaire en remplaçant chaque chiffre **c** de la chaîne **oct** par son équivalent binaire dans le tableau **T** (**T[c]**).

**Exemple :**
L'équivalent binaire du nombre octal représenté par la chaîne "**524**" est "**101010100**". En effet, "**101010100**" est obtenu en remplaçant chacun des chiffres du nombre octal "**524**" par son équivalent binaire à partir du tableau **T** suivant :

| "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" |
| --- | --- | --- | --- | --- | --- | --- | --- |
| "000" | "001" | **"010"** | "011" | **"100"** | **"101"** | "110" | "111" |

"**5**" est remplacé par **T["5"]** qui est égal à "**101**", "**2**" est remplacé par **T["2"]** qui est égal à "**010**" et "**4**" est remplacé par **T["4"]** qui est égal à "**100**". D'où l'équivalent binaire de "**524**" est "**101010100**"

**Travail demandé :**

1. Ecrire un algorithme d'une fonction **Décimal_Binaire(N)** qui permet de retourner une chaîne représentant l'équivalent binaire d'un entier décimal **N**.
2. En utilisant la fonction **Décimal_Binaire** et le principe décrit précédemment, écrire un algorithme d'une fonction **Octal_Binaire(Oct)** qui permet de :
   - Remplir le tableau **T** par les équivalents binaires des chiffres représentant les indices des cases du tableau. Chaque équivalent binaire doit être sous forme d'une chaîne de trois chiffres.
   - Retourner une chaîne représentant l'équivalent binaire de la chaîne octale **Oct**.

## Exercice 4 (4,5 points)

Un quadruplet de nombres premiers jumeaux est une suite constituée de quatre nombres premiers consécutifs de la forme : (p , p + 2 , p + 6 , p + 8 )

**Exemple :**
(5, 7, 11, 13), (11, 13, 17, 19), (101, 103, 107, 109) sont des quadruplets de nombres premiers jumeaux.

La somme de la série des inverses des quadruplets de nombres premiers jumeaux converge vers une constante **B** :

B = (1/5 + 1/7 + 1/11 + 1/13) + (1/11 + 1/13 + 1/17 + 1/19) + (1/101 + 1/103 + 1/107 + 1/109) + ⋯

**Travail demandé :**

1. Ecrire un algorithme d'une fonction **Premier(p)** qui permet de vérifier si un nombre **p** est premier ou non. On rappelle qu'un nombre premier est un entier naturel non nul qui admet exactement deux diviseurs distincts (1 et lui-même).
2. En utilisant la fonction **Premier** précédente, écrire un algorithme d'une procédure **Quadruplets(T)** qui permet de remplir un tableau **T** d'enregistrements par les **200** premiers quadruplets de nombres premiers jumeaux. Chaque élément du tableau **T** est formé de quatre champs contenant respectivement **p, p+2, p+6, p+8**.
3. En utilisant la procédure **Quadruplets** précédente, écrire un algorithme d'une fonction **Calcul_B** qui permet de retourner une valeur de la constante **B** en appliquant la formule précédente sur les **200** quadruplets de nombres premiers jumeaux du tableau **T**.

## Exercice 5 (3,5 points)

On se propose de crypter le contenu d'un fichier texte **F** contenant des mots composés d'au maximum **20** lettres majuscules et de sauvegarder le résultat dans un deuxième fichier texte **FC**.
Le cryptage de chaque mot se fait en trois étapes décrites comme suit :

**Etape 1 :**
Remplacer chaque lettre du mot par un entier comme indiqué dans le tableau de correspondance suivant :

| A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |

On obtient ainsi un ensemble de **n** entiers **{X₁, X₂, …, Xₙ}** où **X₁** correspond à la première lettre du mot, **X₂** correspond à la deuxième lettre du mot et **Xₙ** correspond à la nⁱᵉᵐᵉ lettre du mot.

**Exemple :** Pour le mot "**BAC**", on obtient l'ensemble de trois entiers **{1, 0, 2}**

**Etape 2 :**
Transformer l'ensemble **{X₁, X₂, ….., Xₙ}** en un ensemble **{Y₁, Y₂, ……, Yₙ}** tel que :
**Yᵢ = ( 22 \* Xᵢ ) MOD 26**

**Exemple :** Pour l'ensemble **{1, 0, 2}**, on obtient le nouvel ensemble **{22, 0, 18}**, en effet :

- Y₁= (22 x X₁) MOD 26 = (22 x 1) MOD 26 = 22
- Y₂= (22 x X₂) MOD 26 = (22 x 0) MOD 26 = 0
- Y₃= (22 x X₃) MOD 26 = (22 x 2) MOD 26 = 18

**Etape 3 :**
Déterminer le mot relatif à l'ensemble **{Y₁, Y₂, ….., Yn}** en concaténant les lettres correspondantes à chaque **Yᵢ** selon le tableau de correspondance précédent.

**Exemple :** Pour l'ensemble **{22, 0, 18}**, on obtient la chaîne "**WAS**". En effet, **22** correspond à "**W**", **0** correspond à "**A**" et **18** correspond à "**S**". D'où le cryptage du mot "**BAC**" donne le mot "**WAS**".

**Travail demandé :**

Ecrire un algorithme d'une procédure **Codage** qui permet de coder le contenu d'un fichier texte **F** et de sauvegarder le résultat dans un deuxième fichier texte **FC** en appliquant les étapes décrites précédemment.

**N.B. :**

- **F** est un fichier texte où chaque ligne contient un mot constitué d'au maximum **20** lettres majuscules.
- Le candidat n'est pas appelé à remplir le fichier **F**.
