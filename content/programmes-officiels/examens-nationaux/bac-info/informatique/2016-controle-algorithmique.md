---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2016
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2016-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2016-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 99e91ee22565bcb2106fc02daeef689cb3a553a195c70a7220aba45b68ac9ca9
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION 2016 — SESSION DE CONTRÔLE — Section : Sciences de l'informatique — Épreuve : ALGORITHMIQUE ET PROGRAMMATION — Durée : 3H — Coefficient : 2.25 — 3 pages (« Page 1/3 » à « Page 3/3 »).

## Exercice 1 (3 points)

Soit une fonction **Symetrie** qui vérifie si le contenu d'un fichier d'entiers **F**, déjà rempli, est symétrique.
On propose ci-dessous un algorithme de cette fonction, contenant trois erreurs dans le choix des fonctions et des procédures prédéfinies utilisées :

```
0) DEF FN Symetrie (Var F : fiche_ent) : booléen
1) Recréer(F) ; S ← Vrai ; t ← taille_fichier(F)
   Pour i de 1 à fin_fichier(F) div 2 Faire
      Pointer(F,i)
      Lire_nl(F,M)
      Pointer(F,t – i + 1)
      Lire(F,N)
      S← (S et (M =N))
   Fin Pour
   Fermer(F)
2) Symetrie ← S
3) Fin Symetrie
```

**Travail à faire :**

1) Compléter le tableau ci-dessous en remplissant la première colonne par les fonctions ou les procédures prédéfinies dont l'utilisation est erronée et la deuxième colonne par les fonctions ou les procédures prédéfinies adéquates :

| Fonction ou procédure prédéfinie dont l'utilisation est erronée | Fonction ou procédure prédéfinie adéquate |
| --- | --- |
|  |  |
|  |  |
|  |  |

2) Dans le but d'améliorer l'algorithme proposé, réécrire la séquence n°1 en utilisant la structure itérative adéquate et en tenant compte des corrections apportées dans la question n°1.

## Exercice 2 (4,75 points)

Soit la suite de Perrin définie par :

```
⎧ U₀ = 3, U₁ = 0 , U₂ = 2
⎩ Uₙ = Uₙ₋₂ + Uₙ₋₃  pour n ≥ 3
```

Cette suite vérifie la proprieté [sic] suivante : "**Pour tout entier n > 2, si n divise Uₙ alors n est un nombre premier**". [sic : cette implication n'est pas vraie pour tout n ; c'est la réciproque qui est un théorème]

**Travail à faire :**

1- Ecrire une analyse d'un module intitulé "**Verif_pr**", permettant de vérifier si un entier **N** est premier et ce, en utilisant la propriété décrite précédemment.

   **NB** : **N** est déjà saisi dans le programme appelant.

2- Ecrire un algorithme d'un module récursif intitulé "**Verif_geo**", permettant de vérifier si la suite **U** est géométrique sur un intervalle [a, b] donné.

   **NB** :
   - Une suite U est dite géométrique s'il existe un réel **q** (appelé raison) tel que pour tout entier **n** de l'intervalle [a, b], **Uₙ₊₁ = q x Uₙ**.
   - **a** et **b** sont déjà saisis au niveau du programme appelant (avec b ≥ a + 2).

## Exercice 3 (3,5 points)

Un **nombre primaire**, également appelé puissance première, est une puissance à exposant entier positif non nul d'un nombre premier.

**Exemples :**

- 5, 9 et 16 sont des nombres primaires, car 5 = 5¹, 9 = 3² et 16 = 2⁴.
- 6 et 36 ne sont pas des nombres primaires, car on ne peut pas les écrire sous forme d'une puissance à exposant entier positif non nul d'un nombre premier.

**Travail à faire :**

Ecrire un algorithme d'un module intitulé "**Nb_primaire**" qui affiche les **N** premiers nombres primaires.
**NB** : **N** est déjà saisi au niveau du programme appelant.

## Exercice 4 (3,5 points)

Soit un tableau **T_DN** contenant les dates de naissance de **N** personnes. On se propose de trier le tableau **T_DN** par ordre croissant.

**Travail à faire :**

1- Donner une structure de données adéquate pour représenter une date de naissance.
2- En utilisant la structure de donnée proposée dans la question n°1, écrire un algorithme d'un module intitulé "**Tri**" qui permet de trier les **N** éléments du tableau **T_DN** par ordre croissant de la date de naissance.

**NB**: **N** est déjà saisi au niveau du programme appelant.

## Exercice 5 (5,25 points)

Soit **M** une matrice carrée d'ordre **N** (avec N ≤ 15) remplie par des lettres majuscules. On se propose de créer, sur la racine du disque C, un fichier "**Symetrie.txt**" formé par les lignes et les colonnes symétriques se trouvant dans la matrice **M** ainsi que leurs nombres. Pour cela, on procède comme suit :

- La première ligne du fichier contient les contenus des lignes symétriques de la matrice **M**, séparés par le caractère "\*".
- La deuxième ligne du fichier contient le nombre de lignes symétriques contenues dans la matrice **M**.
- La troisième ligne du fichier contient les contenus des colonnes symétriques de la matrice **M**, séparés par le caractère "\*".
- La quatrième ligne du fichier contient le nombre de colonnes symétriques contenues dans la matrice **M**.

**NB** : Une ligne ou une colonne d'une matrice est dite symétrique si la concaténation des caractères contenus dans ses cases forme une chaîne palindrome.

**Exemple :**

Pour **N** = 5 et la matrice **M** suivante :

[La ligne 4 et la colonne 2 sont grisées.]

| | | | | |
| --- | --- | --- | --- | --- |
| G | B | E | B | G |
| N | A | R | O | U |
| E | I | M | L | C |
| M | A | L | A | M |
| O | B | E | W | G |

- La ligne "MALAM" comme indiquée ci-contre est un exemple de lignes symétriques de la matrice **M**.
- La colonne "BAIAB" comme indiquée ci-contre est un exemple de colonnes symétriques de la matrice **M**.

Le fichier "**Symetrie.txt**" aura le contenu suivant :

```
GBEBG*MALAM
2
BAIAB
1
```

**Travail à faire :**

Ecrire un algorithme d'un module intitulé "**L_C_Sym**" permettant de remplir le fichier "**Symetrie.txt**" comme décrit précédemment.

**NB**: **M** et **N** sont déjà saisis au niveau du programme appelant.
