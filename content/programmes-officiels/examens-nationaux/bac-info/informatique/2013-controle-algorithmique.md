---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2013
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2013-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2013-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: f0f980a3dfd8eb97d1038d5c2a56ae227f6a5d4f50e565f43f57ae5f10da7d20
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2013 — SESSION DE CONTRÔLE — Section : Sciences de l'Informatique — Épreuve : ALGORITHMIQUE ET PROGRAMMATION — Durée : 3 H — Coefficient : 2.25 — « Le sujet comporte 3 pages numérotées de 1/3 à 3/3 ».

## Exercice 1 (2,5 points)

Soit l'algorithme de la fonction **Inconnue** suivante :

```
0) DEF FN Inconnue (A, B : Entier) : ......................
1) Si  A = B Alors Inconnue ← A
   Sinon Si A > B Alors Inconnue ← FN Inconnue (A-B, B) * A  DIV (A-B)
   Sinon Inconnue ← FN Inconnue (A, B-A) * B DIV (B-A)
   FinSi
2) Fin Inconnue
```

**Travail demandé :**

1- Déterminer le type de retour de la fonction **Inconnue**.
2- Donner la trace d'exécution ainsi que les résultats retournés par la fonction **Inconnue** pour les valeurs de A et B suivantes :
   - A = 6 et B = 15
   - A = 8 et B = 3
3- Déduire le rôle de la fonction **Inconnue**.

## Exercice 2 (4 points)

Tout entier strictement positif peut s'écrire sous la forme d'une somme de puissances de **2**, où les exposants sont distincts.

**Exemples :**

9 = 2⁰ + 2³
15 = 2⁰ + 2¹ + 2² + 2³
156 = 2² + 2³ + 2⁴ + 2⁷

**Travail demandé :**

1- Donner la décomposition en une somme de puissances de **2** distinctes pour les nombres **31** et **56**.
2- Ecrire un algorithme d'un module qui permet d'afficher la décomposition d'un entier **N**, en une somme de puissances de **2** distinctes.

## Exercice 3 (3,5 points)

Etant donnés **n** un entier strictement positif et Cₙᵖ définie comme suit :

```
       ⎡ Cₙ⁰ = 1
Cₙᵖ    ⎨ Cₙⁿ = 1
       ⎣ Cₙᵖ = Cₙ₋₁ᵖ + Cₙ₋₁ᵖ⁻¹
```

On se propose d'approcher la valeur de **S** définie par la formule suivante :

S = 1 + 2 · 1/(3 C₂¹) + 2² · 1/(5 C₄²) + 2³ · 1/(7 C₆³) + …

**Travail demandé :**

1- En utilisant la définition donnée ci-dessus, écrire un algorithme d'une fonction nommée **Combinaison** permettant de calculer Cₙᵖ.
2- Utiliser la fonction **Combinaison** afin d'écrire un algorithme d'un module qui permet de déterminer une valeur approchée de **S** à **epsilon** près.

## Problème (10 points)

Pour permettre la diffusion d'une émission payante, une chaîne télévisée transmet périodiquement aux récepteurs des abonnés, un fichier texte nommé "**F_Code.txt**", généré selon le procédé suivant :

1- On remplit aléatoirement une matrice carrée **M** de dimension **NxN** par des lettres majuscules.
2- A partir de la matrice **M**, on génère un fichier texte nommé "**F_Inter.txt**" en parcourant la matrice **M** sous une forme circulaire où chaque ligne du fichier contient la concaténation des valeurs des cases du même niveau en commençant de la case du coin haut à gauche, comme le montre l'exemple ci-après.
3- On remplit le fichier "**F_Code.txt**" de la manière suivante :
   a- La première ligne contient l'équivalent de **N** en binaire.
   b- Chacune des autres lignes contient les conversions en hexadécimal des codes ASCII des caractères d'une ligne du fichier "**F_Inter.txt**", séparés par le caractère "**#**".

**Exemple :**

A partir de la matrice **M** de dimension **5x5** suivante :

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| **1** | B | B | A | K | G |
| **2** | F | G | M | E | R |
| **3** | X | V | G | T | E |
| **4** | A | Z | E | R | D |
| **5** | A | S | S | E | K |

Le fichier "**F_Inter.txt**" aura le contenu suivant :

```
BBAKGREDKESSAAXF
GMETREZV
G
```

Le fichier "**F_Code.txt**" généré sera représenté comme suit :

```
101
42#42#41#4B#47#52#45#44#4B#45#53#53#41#41#58#46#
47#4D#45#54#52#45#5A#56#
47#
```

**Travail demandé :**

1- Analyser le problème en le décomposant en modules.
2- Analyser chacun des modules envisagés.
