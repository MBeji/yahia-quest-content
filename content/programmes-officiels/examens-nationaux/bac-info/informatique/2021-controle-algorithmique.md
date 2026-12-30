---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2021
type_session: controle
page: "https://examens.tn/fr/bac-2021-s-examen-algorithme-programmation-180/"
reheberge_par: examens.tn (ré-hébergeur ; en-tête officiel constaté sur le scan)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINin2YTYpdi52YTYp9mF2YrYqS/Yp9mF2KrYrdin2YbYp9iqIGFsZ29yaXRobWUgZXQgcHJvZ3JhbWF0aW9uINio2YPYp9mE2YjYsdmK2Kcg2LTYudio2Kkg2KfZhNil2LnZhNin2YXZitipLzI1NDI2LnBkZg=="
consulte_le: 2026-12-30
sha256: 06e9a99c8e96e0216c7f74bec32b7a99e87d4da88c56248f820eb6f76907bd16
corrigé: aucun
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent, page 3/4) — EXAMEN DU BACCALAURÉAT, SESSION 2021 — Session de contrôle — Section : Sciences de l'informatique — Épreuve : Algorithmique et Programmation — Durée : 3h — Coefficient de l'épreuve : 2.25 — « Le sujet comporte 4 pages numérotées de 1/4 à 4/4. Les pages 1/4 et 2/4 sont à remplir par le candidat et à rendre avec sa copie »

## Exercice 1 (4,5 points)

Soit l'algorithme de la procédure **Traitement** suivant :

```
0) DEF PROC Traitement (Struct1 : X ; n, m : Entier ; Var Struct2 : X)
1) Pour i de 1 à n Faire
        Pour j de 1 à m Faire
               Struct2[j,i] ← Struct1[i,j]
        Fin Pour
     Fin Pour
2) Fin Traitement
```

**N.B. : n** et **m** sont deux entiers de l'intervalle [1,10].

1. En se basant sur l'algorithme du module **Traitement** et pour chacune des questions suivantes, valider chaque réponse par la lettre "**V**" si elle est correcte ou par la lettre "**F**" dans le cas contraire.

| Question | Réponse |
| --- | --- |
| **a)** Quelle est la nature de X ? | ☐ Type de données<br>☐ Variable<br>☐ Constante |
| **b)** Quelle est la déclaration valide de X ? | ☐ Tableau [1..10, 1..10] d'entiers<br>☐ Tableau [1..10] d'entiers<br>☐ Entier |
| **c)** Quel sera le type de données le plus adéquat de **n** et **m** afin d'optimiser l'espace mémoire utilisé ? | ☐ Entier<br>☐ Octet<br>☐ Entier long |
| **d)** Dans un programme appelant le module **Traitement** a été appelé comme suit : **Traitement (S1, p, q, S2)**<br>Qu'appelle-t-on l'objet **p** ? | ☐ Paramètre effectif<br>☐ Paramètre formel<br>☐ Variable locale du module Traitement |
| **e)** Soit l'appel suivant : **Traitement (S2, p, q, S1)**<br>Quel est l'objet qui contient le résultat obtenu par l'appel du module ? | ☐ S1<br>☐ S2<br>☐ p |

2. Quel est le rôle de la procédure **Traitement** ?

## Exercice 2 (3 points)

Afin d'automatiser la gestion des rendez-vous d'un personnel administratif, on se propose d'utiliser un tableau **T** contenant les informations de **N** (2≤N≤50) rendez-vous. Chaque rendez-vous est un enregistrement formé de trois champs : le numéro du jour **NJ**, le numéro du mois **NM** et la description **Desc** du rendez-vous.

**Travail demandé :**

1. Compléter le tableau de déclaration des nouveaux types suivant par une déclaration d'un type pour le tableau **T** ainsi que les types nécessaires à sa déclaration.

   [Tableau à une colonne « Types », à compléter.]

2. Ecrire un algorithme d'une procédure **Tri_RDV(T, N)** qui permet de trier les rendez-vous contenus dans le tableau **T** dans l'ordre croissant du numéro du mois **NM** et en cas d'égalité le tri sera effectué dans l'ordre croissant du numéro du jour **NJ**.
   **N.B. :** Le candidat n'est pas appelé à saisir **T** et **N**.

**Exemple :** Pour **N = 5** et le tableau **T** suivant :

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| NJ | 12 | 25 | 4 | 12 | 10 |
| NM | 5 | 3 | 5 | 3 | 5 |
| Desc | Atelier | Réunion | Entretien | Réunion | Atelier |

Le tableau **T** sera trié comme suit :

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| NJ | 12 | 25 | 4 | 10 | 12 |
| NM | 3 | 3 | 5 | 5 | 5 |
| Desc | Réunion | Réunion | Entretien | Atelier | Atelier |

***Important :*** *Chaque solution développée par le candidat sous forme d'un algorithme doit être accompagnée d'un tableau de déclaration des objets ayant la forme suivante :*

| Objet | Type/Nature | Rôle |
| --- | --- | --- |
|  |  |  |

## Exercice 3 (5,5 points)

Un entier naturel non nul **Nbre** est dit **nombre triangulaire**, s'il existe un entier naturel **n** tel que :
**Nbre = 1 + 2 + 3 + … + n = n \* (n+1) / 2**

Un entier naturel non nul **Nbre** est dit **nombre triangulaire carré** lorsqu'il est un nombre triangulaire et il existe un entier **m** tel que **Nbre = m²**.

**Exemples :**

- 5 n'est pas un nombre triangulaire car 1 + 2 = 3 et 1+2+3 = 6, donc il n'existe pas un entier n tel que 5 = n \* (n+1)/2
- 6 est un nombre triangulaire car 6 = 1 + 2 + 3 = (3\*4)/2 mais il n'est pas le carré d'un autre entier, donc **6** n'est pas un nombre triangulaire carré.
- 36 est un nombre triangulaire car 36 = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 = (8\*9)/2 et il est égal au carré de 6 (36 = 6²), donc **36** est un nombre triangulaire carré.

**Travail demandé**

1. Ecrire un algorithme d'une fonction **Triangulaire (Nbre)** qui permet de retourner la valeur de l'entier **n** si un entier **Nbre** est un nombre triangulaire et **0** dans le cas contraire.
2. En utilisant la fonction **Triangulaire**, écrire un algorithme d'une fonction **Triangulaire_carré (Nbre)** qui permet de retourner l'entier **m** si un entier **Nbre** est un nombre triangulaire carré et **0** dans le cas contraire.
3. En faisant appel aux deux fonctions précédentes, écrire un algorithme d'une procédure **Remplir (T, k)** qui permet de remplir un tableau **T** d'enregistrements par les **k** premiers nombres triangulaires carrés où chaque enregistrement est formé de trois champs contenant respectivement le nombre **Nbre**, l'entier **n** et l'entier **m**.
   **N.B. :**
   - Le candidat n'est pas appelé à saisir **k**.
   - **T** est de type **Tab**.

## Exercice 4 (7 points)

Parmi les méthodes qui ont été développées pour trouver les termes de la suite de **Thue Morse**, on cite les deux méthodes suivantes :

**1ᵉʳᵉ méthode :**
On suppose que le premier terme de la suite est **U₀ = 0**.
Pour calculer le terme **Uₙ** il suffit de concaténer les **nb** bits **t₀, t₁, …, t_{nb-1}** avec **nb = 2ⁿ**. On obtient ainsi : **Uₙ = t₀ t₁ … t_{nb-1}**, sachant que :

- **t₀ = 0**
- [formule à accolade :]

```
       ⎧ t(i div 2)      si i est pair
 tᵢ =  ⎨ ou
       ⎩ 1-t(i div 2)    si i est impair
```

(« i div 2 » est en indice de t.)

**Exemple :**
Pour le terme **U₃** le programme affichera **U₃ = 01101001**
En effet :

- Le nombre de bits nb de U₃ est 8 car nb = 2ⁿ = 2³ = 8
- Le terme U₃ est obtenu par la concaténation des 8 premiers bits t₀, t₁, ..., t₇, avec :
  t₀ = 0, t₁ = 1-t₀ = 1, t₂ = t₁= 1, t₃ = 1-t₁ = 0, t₄ =t₂= 1, t₅ =1-t₂= 0, t₆ =t₃= 0, t₇ =1-t₃= 1

**2ème méthode :**
On suppose que le premier terme de la suite est **U₀ = 0**.
Le nombre de bits du terme Uₙ de la suite est égal à **2ⁿ**. Pour le calculer on procède comme suit :

- Pour chaque indice **i** allant de **0** à **2ⁿ-1** :
  - ✓ Convertir **i** en binaire.
  - ✓ Déterminer la somme **S** des chiffres de l'équivalent binaire de **i**.
  - ✓ Le bit d'indice **i** reçoit le reste de la division entière de **S** par **2**.
- Le terme Uₙ de la suite est la concaténation des restes obtenus.

**Exemple :**
Pour le terme **U₃** le nombre de bits est **2³ = 8**.

| i = Indice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ib = Indice en binaire | 0 | 1 | 10 | 11 | 100 | 101 | 110 | 111 |
| S = Somme des chiffres de ib | 0 | 1 | 1 | 2 | 1 | 2 | 2 | 3 |
| S mod 2 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

Le terme **U₃** de la suite est alors **U₃ = 01101001**

**Travail demandé :**

1. Ecrire un algorithme d'une fonction intitulée **Methode1** qui permet de déterminer le terme **Uₙ** de la suite de Thue Morse en utilisant le principe de la première méthode décrit précédemment avec **n** est un entier positif saisi dans le programme appelant.
2. Ecrire un algorithme d'une fonction intitulée **Methode2** qui permet de déterminer le terme **Uₙ** de la suite de Thue Morse en utilisant le principe de la deuxième méthode décrit précédemment avec **n** est un entier positif saisi dans le programme appelant.
3. En faisant appel à l'une des deux fonctions précédentes, écrire un algorithme d'une procédure intitulée **Remplir** qui permet de remplir un fichier texte **F_T** par les **k** (2 ≤ k ≤ 10) premiers termes de la suite de Thue Morse à raison d'un terme par ligne.
   **N.B. :** Prévoir la saisie de **k** dans le module **Remplir**.
   **Exemple :**
   Pour **k = 4**, le contenu du fichier **F_T** sera :

```
0
01
0110
01101001
```
