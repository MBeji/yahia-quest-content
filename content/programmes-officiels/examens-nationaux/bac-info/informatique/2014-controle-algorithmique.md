---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2014
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2014-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2014-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 2c214569b3f6e4a62cb648589899ea388f4b0fdba213ee0b89e3ac0fe9df1a17
lecture: mixte
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2014 — SESSION DE CONTRÔLE — Section : Sciences de l'informatique — Épreuve : ALGORITHMIQUE ET PROGRAMMATION — Durée : 3 H — Coefficient : 2,25 — 3 pages (pagination « 1 / 3 » à « 3 / 3 »).

## Exercice 1 (2 points)

Soit le tableau de déclaration suivant :

| Objet | Type/Nature |
| --- | --- |
| F1 | Fichier d'entiers |
| F2 | Texte |
| x | Entier |

Dans le tableau ci-dessous, valider chacune des instructions suivantes, en complétant la deuxième colonne par **Valide** ou **Invalide** tout en justifiant la réponse, dans la troisième colonne, dans le cas où l'instruction est invalide.

| Instructions | Valide / Invalide | Justifications |
| --- | --- | --- |
| Lire (F1) |  |  |
| Ecrire_nl (F2,x) |  |  |
| Pointer (F1,x) |  |  |
| x ← Taille_fichier (F2) |  |  |

## Exercice 2 (3,5 points)

Une chaîne de caractères est dite palindrome si et seulement si on peut la lire de la même façon de droite à gauche comme de gauche à droite. Exemples : RADAR, KAYAK.

**Travail demandé :**

Ecrire un algorithme d'un module permettant de vérifier si une chaîne de caractères **CH**, est transformable en une chaîne palindrome ou non. Dans l'affirmative, afficher une transformation de CH en une chaîne palindrome sinon afficher le message "***transformation impossible***".

***N. B :*** *On suppose que la chaîne CH est déjà saisie et formée uniquement de lettres majuscules.*

**Exemples** :

- pour la chaîne "ZIAZA", le module affichera la chaîne "AZIZA" ou la chaîne "ZAIAZ".
- pour la chaîne "TOUTE", le module affichera "transformation impossible".

## Exercice 3 (3,5 points)

Afin de calculer le coût de la réalisation d'un lac artificiel, un paysagiste à [sic] besoin de déterminer sa surface, qui est représentée par l'aire **S** délimitée par les courbes de deux fonctions **f** et **g** qui se croisent en deux points **A** et **B**, ayant respectivement les abscisses **-1** et **2/3**, comme le montre la figure (**Fig. 1**) ci-dessous.
Les deux fonctions **f** et **g** sont définies par :

- f(x) = x² + 2x + 1
- g(x) = -5 x² + 5

[Fig. 1 : repère orthogonal, abscisses graduées -3, -2, -1, 0, 2/3, 2, 3, 4, 5 ; ordonnées -1, 0, 1, 2, 3, 4, 5. Courbe 𝒞f en tirets : parabole tournée vers le haut, sommet en (-1, 0), passant par (0, 1). Courbe 𝒞g en trait plein : parabole tournée vers le bas, sommet en (0, 5). Points A (abscisse -1, sur l'axe) et B (abscisse 2/3, repérée par un pointillé vertical). La région grisée est comprise entre les deux courbes, de A à B.]

**Travail demandé :**

Ecrire un algorithme d'un module permettant de déterminer une valeur approchée de l'aire **S** délimitée par les deux courbes des deux fonctions **f** et **g** définies dans l'intervalle **[A, B]**.

## Problème (11 points)

Une image représentée en niveaux de gris, est formée par des pixels codés chacun sur huit (8) bits et ayant chacun une valeur comprise entre 0 (noir) et 255 (blanc).
Le filtre médian est une technique de filtrage utilisée dans les traitements d'images bitmap.

**Exemple :**

[Figure : deux photos en niveaux de gris d'une rose, « Image à filtrer » (bruitée de points) et « Image filtrée » (nette, sans bruit).]

L'algorithme du filtre médian consiste à remplacer chaque valeur du pixel de l'image à filtrer par la valeur médiane des pixels voisins. Il s'agit d'un voisinage carré autour du pixel considéré.
Un voisinage est donc assimilable à une matrice carrée de taille impair [sic], exemple : voisinage 3x3, 5x5, 7x7, etc. (voir l'exemple ci-après)
***N. B.*** *: Lorsqu'un pixel est proche du bord de l'image, certains pixels de son voisinage n'existent pas.*

En disposant d'un fichier "**ImageInit.txt**" contenant les codes binaires correspondants aux pixels d'une image à filtrer, on se propose d'écrire un programme permettant de remplir une matrice **MF**, par les valeurs, en décimal, des pixels de l'image filtrée par le principe du filtre médian (voisinage 3x3).

Sachant que :

1. Le fichier "**ImageInit.txt**" est constitué comme suit :
   - la première ligne, contient la définition de l'image sous la forme **HxL** où **H** est le nombre de pixels en hauteur et **L** le nombre de pixels en largeur.
     Exemple : "200x180"
   - chacune des **HxL** lignes suivantes, contient une succession de huit (8) bits représentant le code binaire d'un pixel de l'image.
2. L'image filtrée sera obtenue en procédant comme suit :
   - remplir à partir du fichier "**ImageInit.txt**", une matrice **M** de **H** lignes et **L** colonnes par les conversions en décimal des blocs de huit (8) bits représentant chacun le code d'un pixel.
   - appliquer un filtre médian sur chaque élément **M[i,j]** de la matrice **M** afin de former une deuxième matrice **MF** et ce de la manière suivante :
     - placer les valeurs de la matrice **M** formant le voisinage 3x3 de **M[i,j]**, dans un tableau **T** (y compris le pixel lui-même).
       **N. B.** *: les éléments du voisinage qui sont en dehors de la matrice **M**, auront la valeur zéro dans le tableau **T**.*
     - trier par ordre croissant les éléments du tableau **T**.
     - placer la valeur située au milieu du tableau **T** trié (valeur médiane), dans la case **MF[i,j]** de la matrice **MF**.

**Exemple :**

Matrice **M** (les points de suspension indiquent que la matrice continue) :

| M | 1 | 2 | 3 | 4 | 5 | 6 | …… |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 7 | 10 | 12 | 7 | 9 | 9 | …… |
| 2 | 12 | 8 | 7 | 11 | 9 | 10 | …… |
| 3 | 9 | 9 | 10 | 8 | 7 | 12 | …… |
| 4 | 10 | 9 | 9 | 6 | 10 | 9 | …… |
| 5 | 12 | 12 | 12 | 10 | 7 | 7 | …… |
| …… | …… | …… | …… | …… | …… | …… | …… |

[Figure : les voisinages de M[2,1] et de M[3,5] sont grisés, ces deux pixels en noir. Matrice MF de même forme, toutes les cases en « …… » sauf MF[2,1] = 8 et MF[3,5] = 9, reliées par des flèches aux tableaux T ci-dessous.]

**Pour le pixel M[2,1] :**

- Placement des valeurs du voisinage 3x3 y compris le pixel à traiter

  | T | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  |  | 0 | 7 | 10 | 0 | 12 | 8 | 0 | 9 | 9 |

- Tri du tableau T pour déterminer la valeur médiane

  | T | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  |  | 0 | 0 | 0 | 7 | **8** | 9 | 9 | 10 | 12 |

- Placement de la valeur médiane dans **MF[2,1]**

**Pour le pixel M[3,5] :**

- Placement des valeurs du voisinage 3x3 y compris le pixel à traiter

  | T | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  |  | 11 | 9 | 10 | 8 | 7 | 12 | 6 | 10 | 9 |

- Tri du tableau T pour déterminer la valeur médiane

  | T | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  |  | 6 | 7 | 8 | 9 | **9** | 10 | 10 | 11 | 12 |

- Placement de la valeur médiane dans **MF[3,5]**

**Travail demandé :**

1) Analyser ce problème en le décomposant en modules.
2) Analyser chacun des modules envisagés.
