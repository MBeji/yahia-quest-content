---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2020
type_session: controle
page: "https://examens.tn/fr/bac-s-2020-controle-epreuve-algorithmique-programmation-166/"
reheberge_par: examens.tn (ré-hébergeur ; en-tête officiel constaté sur le scan)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINin2YTYpdi52YTYp9mF2YrYqS/Yp9mF2KrYrdin2YbYp9iqIGFsZ29yaXRobWUgZXQgcHJvZ3JhbWF0aW9uINio2YPYp9mE2YjYsdmK2Kcg2LTYudio2Kkg2KfZhNil2LnZhNin2YXZitipLzI1NDI5LnBkZg=="
consulte_le: 2026-12-30
sha256: daea09d186d688319bc76b0d5b6ca56e53c1e0b9312a20a1e30eb2376f47546d
corrigé: aucun
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION 2020 — Session de contrôle — Section : Sciences de l'informatique — Épreuve : Algorithmique et Programmation — Durée : 3h — Coefficient de l'épreuve : 2.25 — « Le sujet comporte 4 pages numérotées de 1/4 à 4/4. »

***Important :*** *Chaque solution développée par le candidat sous forme d'un algorithme doit être accompagnée d'un tableau de déclaration des objets ayant la forme suivante :*

| Objet | Type / Nature | Rôle |
| --- | --- | --- |
|  |  |  |

## Exercice 1 (3 points)

Soit l'algorithme de la fonction **Inconnue** suivant :

```
0) Def Fn Inconnue (Var F : Fiche) : Entier
1) Ouvrir (F)
   i ← 0
   j ← Taille_fichier (F) – 1
   Lire (F, e1)
   Pointer (F, j)
   Lire (F, e2)
   Tant que (i < j) faire
          Si e1 > e2 Alors
                          j ← j – 1
                          Pointer (F, j)
                          Lire (F, e2)
          Sinon
                  i ← i+1
                  Pointer (F, i)
                  Lire (F, e1)
          FinSi
   Fin Tant que
2) Pointer (F, i)
   Lire (F, e1)
3) Inconnue ← e1
4) Fin Inconnue
```

**Travail demandé :**

1) Dresser le tableau de déclaration des objets locaux de la fonction **Inconnue**.
2) Dresser le tableau de déclaration du type **Fiche**.
3) Donner la valeur retournée par la fonction **Inconnue** pour le fichier **F** contenant les valeurs suivantes :

   F =    5    11    3    7    18    13    8

4) Parmi les quatre rôles ci-dessous, réécrire sur votre feuille de copie celui qui correspond au rôle de la fonction **Inconnue**.
   - La fonction **Inconnue** détermine le maximum parmi les éléments d'un tableau.
   - La fonction **Inconnue** détermine le minimum parmi les éléments d'un tableau.
   - La fonction **Inconnue** détermine le maximum parmi les éléments d'un fichier.
   - La fonction **Inconnue** détermine le minimum parmi les éléments d'un fichier.
5) Modifier la séquence d'instructions **2** pour que la fonction **Inconnue** retourne la position de **e1** dans **F**.

## Exercice 2 (3 points)

Soit la fonction *f(x)* = −2 \* *x*⁴ + 2. La figure ci-après représente sa courbe ***Cf*** :

[Figure : repère orthogonal (x, y), axe des abscisses gradué -2, -1, 0, 1, 2, 3, axe des ordonnées gradué -1, 1, 2. La courbe Cf, en forme de cloche à sommet aplati en (0, 2), coupe l'axe des abscisses en A (abscisse -1) et B (abscisse 1) et plonge sous l'axe au-delà. Un point P de la courbe, d'abscisse xₚ entre 0 et 1 et d'ordonnée yₚ (entre 1 et 2, reportée en pointillés sur l'axe des ordonnées), a pour projeté M sur l'axe des abscisses. Le triangle AMP est grisé.]

La courbe ***Cf*** coupe l'axe des abscisses en deux points **A** et **B** de coordonnées respectivement **(-1, 0)** et **(1, 0)**.

Soient **P** un point de la courbe ***Cf*** situé entre **A** et **B** de coordonnées (**xₚ**, **yₚ**) et **M** le point de coordonnées (**xₚ,0**). Le triangle **AMP** est un triangle rectangle en **M** (triangle grisé dans la figure).

**Travail demandé :**

Ecrire un module nommé **Aire_triang** qui permet de déterminer une valeur approchée de l'abscisse **xₚ** du point **P** à **10⁻⁵** près pour que l'aire du triangle rectangle **AMP** soit maximale.

**N.B. :** On rappelle que l'aire du triangle **AMP** est égale à **(xₚ – x_A)** \* *f*(**xₚ**)/2 = **(xₚ + 1)** \* *f*(**xₚ**)/2
Avec **xₚ** l'abscisse du point **P** et **x_A** l'abscisse du point **A**.

## Exercice 3 (4 points)

Soient **n** un entier naturel et **U** une suite arithmétique [sic : la suite définie ci-dessous n'est pas arithmétique] définie par :

```
⎧ U₀ = 1
⎨
⎪            (−2)ⁿ⁺¹
⎩ Uₙ₊₁ =  ———————
              2 * Uₙ
```

1) Quel est l'ordre de récurrence de la suite **U** ? Justifiez votre réponse.
2) Ecrire un algorithme d'un module nommé **Suite** qui permet de calculer le terme **Uₙ** pour tout entier naturel **n**.
   **N.B. :** L'entier **n** est saisi dans le programme appelant.

## Exercice N°4 (3,5 points)

Soient **M₁** une matrice de **n x m** entiers et **M₂** une matrice de **m x p** entiers (avec **n, m** et **p** trois entiers de l'intervalle **[2,50]**).

On se propose de générer une matrice **M₃** de **n x p** entiers, sachant que les éléments de cette matrice sont calculés comme suit :

M₃[i,j] = M₁[i,1] \* M₂[1,j] + M₁[i,2] \* M₂[2,j] + ……+ M₁[i,m] \* M₂[m,j]

**Exemple :**
Pour les éléments de **M₁** et **M₂** suivants :

| M₁ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 2 | 3 |
| 2 | 4 | 0 | 5 |

| M₂ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 5 | 3 |
| 2 | 3 | 0 | 2 | -2 |
| 3 | 1 | 4 | -1 | 0 |

La matrice **M₃** sera :

| M₃ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 1 | 11 | 13 | 6 | -1 |
| 2 | 13 | 24 | 15 | 12 |

En effet,

- M₃[1,1] = M₁[1,1]\*M₂[1,1]+ M₁[1,2]\*M₂[2,1]+ M₁[1,3]\*M₂[3,1]=1\*2+2\*3+3\*1=11
- M₃[2,1] = M₁[2,1]\*M₂[1,1]+ M₁[2,2]\*M₂[2,1]+ M₁[2,3]\*M₂[3,1]=4\*2+0\*3+5\*1=13
- …
- M₃[2,4] = M₁[2,1]\*M₂[1,4]+ M₁[2,2]\*M₂[2,4]+ M₁[2,3]\*M₂[3,4]=4\*3+0\*(-2)+5\*0 = 12

**Travail demandé :**

1) Dresser un tableau de déclaration d'un type pour les matrices **M₁**, **M₂** et **M₃**.
2) Ecrire un algorithme d'un module **Prod_Mat (M₁, M₂, M₃, n, m, p)** qui permet de générer une matrice **M₃** de **n x p** entiers à partir des deux matrices **M₁** et **M₂** respectivement de **n x m** et de **m x p** entiers, en appliquant le procédé décrit précédemment.
   **N.B. : M₁, M₂, n, m** et **p** sont saisis dans le programme appelant.

## Exercice 5 (6,5 points)

On se propose de nettoyer un fichier texte "**Source.txt**" pour générer un fichier "**Resultat.txt**", en respectant les règles suivantes :

- Le texte ne doit pas comporter des espaces successifs ;
- Si une ligne du texte commence par une lettre, cette dernière doit être en majuscule ;
- Avant un point ou une virgule il n'y a pas d'espace ;
- Après une virgule, il doit y avoir un espace ;
- Après un point, il doit y avoir un espace et s'il est suivi d'une lettre elle doit être en majuscule, à l'exception du point qui peut se trouver à la fin d'une ligne.

**N.B. :** Chaque ligne du fichier est composée d'au maximum 255 caractères.

**Exemple :**

Pour le fichier "**Source.txt**" suivant :

[Figure : fenêtre « Source - Bloc-notes » contenant trois lignes (le nombre d'espaces successifs est approximatif) :]

```
un fichier     est un      ensemble de     données .ces données sont stockées sur un support d'enregistrement .
l'accés à un     fichier     peut     se faire de deux façons , séquentiel ou direct.
le    contenu    d'un fichier texte    représente    une    suite de caractères
```

Après nettoyage des lignes du fichier "**Source.txt**", le fichier "**Resultat.txt**" sera :

[Figure : fenêtre « Resultat - Bloc-notes » contenant :]

```
Un fichier est un ensemble de données. Ces données sont stockées sur un support d'enregistrement.
L'accés à un fichier peut se faire de deux façons, séquentiel ou direct.
Le contenu d'un fichier texte représente une suite de caractères
```

**Travail demandé :**

1) Donner une instruction d'association pour chacun des deux fichiers "**Source.txt**" et "**Resultat.txt**" respectivement aux variables logiques **S** et **R**, sachant que les deux fichiers sont enregistrés sur la racine du disque **D**.
2) Ecrire un module nommé **Nettoi_F** qui permet à partir d'un fichier "**Source.txt**" déjà saisi dans le programme appelant, de créer et de générer un deuxième fichier "**Resultat.txt**" en respectant les règles décrites précédemment.
