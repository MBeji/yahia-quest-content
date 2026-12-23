---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2009
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2009-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2009-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 635600fd227a1c595c2895f2cc46a761c5ec38a35eb4cca4c4172735481cbf39
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION ET DE LA FORMATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2009 — SESSION DE CONTRÔLE — SECTION : SCIENCES DE L'INFORMATIQUE — ÉPREUVE : ALGORITHMIQUE ET PROGRAMMATION — DURÉE : 3 h — COEF. : 2,25 — 2 pages.

## Exercice 1 (4 points)

Soient T un vecteur de n entiers, m un autre entier et f une fonction définie de la façon suivante :

```
⎧ f(m, n, T) = VRAI si (T[n]=m)
⎨            = f(m, n-1, T) sinon      pour tout n ≠ 0.
⎩ f(m, 0, T) = FAUX
```

1. Donner la trace d'exécution de la fonction f pour les cas suivants :
   - T = [5, 7, 6, 3] (indices 1 à 4) ; m = 6 et n = 4
   - T = [5, 7, 6, 3] (indices 1 à 4) ; m = 1 et n = 4
2. En déduire le rôle de la fonction f.
3. Ecrire un algorithme récursif de la fonction f.
4. Donner sous forme d'un algorithme la version itérative de la fonction f.

## Exercice 2 (4 points)

On veut réaliser une pièce métallique ayant la forme de la figure ci-contre, composée d'un rectangle et de deux triangles équilatéraux (x et y sont exprimés en mètres)

[Figure : un rectangle horizontal avec un triangle équilatéral accolé à gauche et un autre à droite (pointes vers l'extérieur) ; une double flèche « x » longe le côté oblique supérieur du triangle de gauche ; une double flèche « y » sous le rectangle indique sa longueur.]

En déterminant le périmètre P de la pièce en fonction de x et y et en choisissant P=2m, nous aurons y = 1- 2\*x ce qui donne 0<x<1/2.
On peut conclure donc que l'aire S de la pièce est égale à S = ((√3 - 4) / 2)\*x² + x.

**Question :**

On se propose de calculer une valeur approchée de x pour laquelle S est maximal.
Analyser et déduire l'algorithme d'un module qui permet de déterminer une valeur approchée de x à 10⁻² près.

[hors programme en vigueur : recherche approchée d'un extremum (balayage)]

## Problème (12 points)

Le but du problème est de déterminer une valeur approchée de l'intégrale I = ∫₁² e^(−x²) dx

On se propose d'utiliser deux méthodes et d'en dégager la différence entre les deux valeurs approchées trouvées.
On choisit dans les deux cas, un entier n tel que 100 < n < 1000. n sera le nombre de subdivisions qu'on va utiliser dans les deux méthodes.

1) **Méthode des trapèzes.**
   On utilise la méthode des trapèzes pour déterminer une première valeur approchée I₁ de I.
2) **Méthode d'une subdivision aléatoire.**
   On remplit un tableau V par n-1 réels distincts générés au hasard de l'intervalle [1,2]. On utilisera la fonction prédéfinie RANDOM qui génère au hasard un réel entre 0 et 1 au sens strict. Ensuite, on trie le tableau V par ordre croissant en utilisant le tri par insertion. On aura formé ainsi une suite (xᵢ) pour 0 ≤ i ≤ n où x₀ = 1, xᵢ = V[i] et xₙ = 2.
   On définit les sommes S₁ et S₂ par :

   S₁ = Σ (i=0 à n−1) (xᵢ₊₁ − xᵢ).f(xᵢ) ;  S₂ = Σ (i=0 à n−1) (xᵢ₊₁ − xᵢ).f(xᵢ₊₁)  avec f(x) = e^(−x²)

   Une valeur approchée de I = ∫₁² e^(−x²) dx est : I₂ = (S₁+S₂) / 2

On se propose d'écrire un programme qui calcule ∫₁² e^(−x²) dx par les deux méthodes et affiche les deux valeurs approchées ainsi que la valeur absolue de leur différence.

**Questions :**

1. Analyser le problème en le décomposant en modules et déduire l'algorithme du programme principal qui permet de réaliser le traitement décrit précédemment.
2. Analyser chacun des modules envisagés précédemment et en déduire les algorithmes correspondants.
