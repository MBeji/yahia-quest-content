---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2025
type_session: controle
page: "https://examens.tn/fr/examen-algorithme-bac-s-2025-session-controle-165/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINin2YTYpdi52YTYp9mF2YrYqS/Yp9mF2KrYrdin2YbYp9iqIGFsZ29yaXRobWUgZXQgcHJvZ3JhbWF0aW9uINio2YPYp9mE2YjYsdmK2Kcg2LTYudio2Kkg2KfZhNil2LnZhNin2YXZitipLzI1NDE2LnBkZg=="
consulte_le: 2026-12-30
sha256: 7e630fd24c9c87a59dbde02d451abeffaf8b07b42698b749282cc9bc7bdfa313
lecture: vision
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent, page 3) — EXAMEN DU BACCALAURÉAT, Session de contrôle 2025 — Section : Sciences de l'informatique — Épreuve : Algorithmique et Programmation — Durée : 3h — Coefficient de l'épreuve : 2 — « Le sujet comporte 5 pages numérotées de 1/5 à 5/5. » — « Les réponses aux questions de l'exercice 1 doivent être rédigées sur les pages 1/5 et 2/5 qui doivent être remises à la fin de l'épreuve. »

## Exercice 1 (3 points)

[Colonne de droite : « ......./3,00 » en tête, puis des pointillés sans valeur en face de chaque proposition et de la question 2. La page 2/5 porte « Ne rien écrire ici » et des lignes de réponse pour la question 2.]

Soit l'algorithme suivant de la fonction **Inconnue** :

```
Fonction Inconnue (N, B : Entier) : Chaine de caractères
DEBUT
      Si N=0 Alors
                  Retourner "0"
      Sinon
              CH ← ""
              Répéter
                      K ← N Mod B + 48 + ((N Mod B) Div 10) * 7
                      CH ← Chr (K) + CH
                      N ← N Div B
              Jusqu'à N = 0
              Retourner CH
      FinSi
FIN
```

**NB : Chr(65)** retourne le caractère **"A"**, **Chr(97)** retourne le caractère **"a"** et **Chr(48)** retourne le caractère **"0"**.

**Travail demandé**

1) Valider chacune des propositions suivantes en mettant dans la case correspondante la lettre « **V** » si elle est correcte ou la lettre « **F** » dans le cas contraire.

   a) Le résultat retourné par l'appel **Inconnue(5, 2)** est :

   ☐ 100
   ☐ 31
   ☐ 101

   b) Le résultat retourné par l'appel **Inconnue(31, 16)** est :

   ☐ 1F
   ☐ 31
   ☐ F1

   c) La fonction **Inconnue** permet de :

   ☐ convertir un nombre hexadécimal en décimal.
   ☐ convertir un nombre décimal vers une base donnée.
   ☐ convertir un nombre d'une base donnée vers la base 10.

2) Proposer un algorithme récursif pour la fonction **Inconnue**.

## Exercice 2 (3,5 points)

Soit **K** un entier de **d** chiffres (avec d ≥ 2) ayant la forme **C₁C₂ … C_d**. A partir de ce nombre on définit une suite **U** telle que les **d** premiers termes sont les **d** chiffres du nombre **K**. Ensuite chaque terme suivant est calculé en additionnant les **d** termes précédents.

```
    ⎧ U₁ = C₁
    ⎪ U₂ = C₂
U   ⎨ ……
    ⎪ U_d = C_d
    ⎩ Uₙ = Uₙ₋₁ + Uₙ₋₂ + ⋯ + Uₙ₋_d   pour n > d
```

Le nombre **K** est appelé **nombre de Keith**, si à un moment donné, un terme de la suite **U** est égal au nombre **K**.

**Exemples :**

- Pour **K = 197**, le nombre de chiffres qui le forment est égal à **3**, donc **d = 3** et la suite **U** est définie par :

```
    ⎧ U₁ = 1   ← Le 1ᵉʳ chiffre de K
U   ⎨ U₂ = 9   ← Le 2ᵉᵐᵉ chiffre de K
    ⎪ U₃ = 7   ← Le 3ᵉᵐᵉ chiffre de K
    ⎩ Uₙ = Uₙ₋₁ + Uₙ₋₂ + Uₙ₋₃   pour n > 3
```

  Les termes de la suite sont : U₁=1, U₂=9, U₃=7, U₄=17, U₅=33, U₆=57, U₇=107, U₈=<u>197</u>, ...
  **U₈ = 197 = K**, **K** est un terme de la suite donc **K est un nombre de Keith**.

- Pour **k** [sic] **= 24**, le nombre de chiffres qui le forment est égal à **2**, donc **d = 2** et la suite **U** est définie par :

```
    ⎧ U₁ = 2   ← Le 1ᵉʳ chiffre de K
U   ⎨ U₂ = 4   ← Le 2ᵉᵐᵉ chiffre de K
    ⎩ Uₙ = Uₙ₋₁ + Uₙ₋₂   pour n > 2
```

  Les termes de la suite sont : U₁=2, U₂=4, U₃=6, U₄=10, U₅=16, U₆=26, … . Comme **U₆=26>K** donc **K** n'est pas un terme de la suite et par conséquent **K n'est pas un nombre de Keith**.

**Travail demandé :**

1) Ecrire un algorithme d'une fonction **Verif(K)** qui permet de retourner :
   - La valeur de **n** telle que **Uₙ=K**, si **K** est un **nombre de Keith**
   - La valeur **-1** dans le cas contraire.

   **Exemples : Verif(197)** retourne **8 et Verif(24)** retourne **-1**
2) En utilisant la fonction **Verif**, écrire un algorithme d'un programme qui permet de remplir un tableau d'enregistrements **NK** par les nombres de **Keith** qui sont inférieurs à **100000**, sachant que chaque enregistrement du tableau **NK** contient les champs suivants :
   - **Nbre** : le nombre de **Keith**.
   - **Num** : le numéro du terme de la suite **U** qui est égal au nombre de **Keith** contenu dans le champ **Nbre**.

## Exercice 3 (3,5 points)

Une matrice carrée **M1** de taille **d\*d** est dite **Matrice multiple d'un premier** si le plus grand commun diviseur (**PGCD**) de ses éléments est un nombre premier.
Pour calculer le **PGCD** des éléments de la matrice **M1**, on suit les étapes suivantes :

- **Etape 1** : Stocker tous les éléments de la matrice **M1** dans la première ligne d'une matrice **M2** de taille **d² \* d²**.
- **Etape 2** : Remplir les autres lignes de la matrice **M2** comme suit :
  **M2[L,C] = PGCD(M2[L-1,C], M2[L-1,C+1])**

Dans ce cas, le **PGCD** des éléments de **M1** est le contenu de la case **M2[d² - 1,0]**

**Exemple :** Pour **d = 2** et la matrice **M1** suivante :

| M1 | 0 | 1 |
| --- | --- | --- |
| 0 | 20 | 10 |
| 1 | 4 | 8 |

On génère la matrice **M2** suivante :

| M2 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 0 | 20 | 10 | 4 | 8 |
| 1 | 10 | 2 | 4 |  |
| 2 | 2 | 2 |  |  |
| 3 | 2 |  |  |  |

En effet :
- On remplit la ligne d'indice **0** par les éléments de M1.
- On remplit les autres lignes comme suit :

```
La ligne d'indice 1 :
      M2[1,0] = PGCD(20,10) = 10
      M2[1,1] = PGCD(10,4) = 2
      M2[1,2] = PGCD(4,8) = 4
La ligne d'indice 2 :
      M2[2,0] = PGCD(10,2) = 2
      M2[2,1] = PGCD(2,4) = 2
La ligne d'indice 3 :
      M2[3,0] = PGCD(2,2) = 2
```

Le **PGCD** des éléments de **M1** est égal à **M2[3,0]** qui est égal à **2**. Comme **2** est un nombre premier, donc **M1** est dite **Matrice multiple d'un premier**.

**Travail demandé**

1) Ecrire un algorithme d'une fonction **PGCD(a, b)** qui permet de calculer le **PGCD** de deux entiers **a** et **b.**
2) En appliquant les étapes définies précédemment et en utilisant la fonction **PGCD** de la question **1)**, écrire un algorithme d'une fonction **Verif(M1, d)** qui permet de vérifier si la matrice **M1** de taille **d\*d** est dite **Matrice multiple d'un premier**.

   **NB :**
   - **M1** est de type **Mat1**.
   - **M2** est de type **Mat2**.
   - Le candidat n'est pas appelé à dresser le tableau de déclaration pour définir les types **Mat1** et **Mat2**.

## Exercice 4 (10 points)

Soient les deux fonctions *f* et *g* suivantes :

- *f(x) = Ln (1/(x+1)) + 1*, définie et continue sur l'intervalle ]−1,+∞[ (*Ln* désigne le logarithme népérien).
- *g(x) = x*, définie et continue sur ℝ.

Ci-après les représentations graphiques des deux fonctions :

[Figure : repère avec graduations 0, 1, 2, 3, 4 sur l'axe des abscisses (aucune graduation chiffrée en ordonnée). Légende : trait plein « f(x) = ln (1/(x+1)) + 1 », trait tireté « g(x) = x ». La courbe de f est décroissante, la droite g passe par l'origine. Deux croix sur l'axe des abscisses : *a* (entre 0 et 1, abscisse du point d'intersection des deux courbes) et *b* (entre 1 et 2, là où la courbe de f coupe l'axe). La partie noircie est comprise entre la verticale x = a, l'axe des abscisses et la courbe de f, de a à b.]

Avec *a* et *b* sont :
- *a* : Le point fixe de la fonction *f*, *f*(a) = a.
- *b* : Le point zéro de la fonction *f*, *f*(b) = 0 *dans l'intervalle [1, 2]*.

Soit A = ∫ₐᵇ *f(x).dx* l'aire de la partie grisée. Afin d'étudier la convergence des approximations de cette aire par les méthodes "**rectangles à gauche**" et "**rectangles à droite**" vers celle des "**rectangles du point milieu**", on se propose d'écrire un programme permettant de réaliser les tâches suivantes :

- La saisie d'un réel **epsilon** positif et inférieur ou égal à **10⁻⁴**.
- La recherche du point fixe de *f* (le point a) à **epsilon** près.
- La recherche du point zéro de *f* (le point b) à **epsilon** près.
- La génération d'un fichier d'enregistrements "**Calcul.dat**" sur la racine du disque **C** où chaque enregistrement est formé par les champs suivants :
  - **n** : le nombre des subdivisions dans l'intervalle [a, b].
  - **rd** : l'aire A calculée par la méthode des rectangles à droite avec **n** subdivisions.
  - **rg** : l'aire A calculée par la méthode des rectangles à gauche avec **n** subdivisions.
  - **rm** : l'aire A calculée par la méthode des rectangles du point milieu avec **n** subdivisions.

  **NB :**
  - Le traitement s'arrête lorsque la moyenne des aires calculées par les deux méthodes rectangles à droite et rectangles à gauche converge vers l'aire calculée par la méthode des rectangles du point milieu à epsilon près, c'est à dire :
    | (rd+rg)/2 − rm | < *epsilon*
  - **n** est initialisé à **1** et s'incrémente jusqu'à la condition d'arrêt.
  - Le candidat peut utiliser la fonction **Ln(*x*)**, sans la développer, pour calculer le logarithme népérien de *x*.

**Travail demandé :**

1) Ecrire un algorithme du programme principal en le décomposant en modules permettant de réaliser les tâches décrites précédemment.
2) Ecrire un algorithme pour chaque module envisagé.
