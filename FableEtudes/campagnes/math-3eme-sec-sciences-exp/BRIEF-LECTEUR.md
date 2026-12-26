# Consigne commune — lecteur du manuel de mathématiques, 3ème secondaire Sciences expérimentales

Tu lis un manuel officiel du CNP (Tunisie) et tu écris une fiche de programme **à profondeur de
génération**. Des auteurs écriront ensuite cours et exercices **uniquement** à partir de ta fiche,
sans rouvrir le manuel.

Fidélité : rien d'inventé ; `[?]` pour l'illisible ; encadrés verbatim ; tout ajout de ta part est
marqué « (complément du lecteur) » ; toute erreur imprimée est signalée `[sic]` avec la version juste.

## Source
`~/.cache/yqa-manuels/222333P00/` (tome 1, 192 p.) et `222334P00/` (tome 2, 203 p.) :
`txt/NNN.txt` (couche texte, une page par fichier) et `png/p-NNN.png` (image de la page).
Page du PDF = page imprimée. Si un détail est trop petit :
`pdftoppm -r 180 -png -f N -l N ~/.cache/yqa-manuels/<code>.pdf <scratchpad>/z`.
Ne copie jamais ces fichiers dans le dépôt.

## Méthode : une seule lecture par page
La couche texte a perdu **toutes** les formules et les figures. Lis donc l'IMAGE de chaque page de ta
plage (Read, plusieurs pages par appel en parallèle) ; le texte sert à recopier la prose. Formules en
Unicode lisible (√, ≤, ℝ, ∈, x², lim_{x→a}, AB⃗, (AB⃗, AC⃗), z̄, C(n, p) ou la notation exacte du manuel,
que tu décris une fois dans « Notations »). Une figure se décrit assez pour être refaite : points,
coordonnées lues, codages, courbes. Une valeur lue à l'œil est marquée « (lu sur la figure) ».
Écris au fil de l'eau, **chapitre par chapitre** : un agent coupé perd ce qu'il n'a pas écrit.

## Modèle de forme
`content/programmes-officiels/programme/bac-sciences-exp/mathematiques.md`, § 2.1 (lignes 64 à 440) :
même collection. Reprends ses rubriques et son niveau de détail, sauf « Écart avec la référence ».

## Pour chaque chapitre : `## 2.N Chapitre N — <Titre exact> (manuel <code>, p.X–Y)`
- **Plan** du chapitre (titres numérotés, exacts).
- **Pour commencer** et **Cours — Activités** : chacune avec énoncé, données, demande.
- **Cours — Encadrés (VERBATIM)** : définitions, théorèmes, propriétés, conséquences, vocabulaire,
  notations, exemples et exercices résolus avec leur solution (refais les calculs).
- **QCM – Vrai ou faux** : chaque question, ses options, et la réponse (complément du lecteur).
- **Mobiliser ses compétences** ; **Exercices et problèmes** : un par un, données complètes ;
  « Avec l'ordinateur » et « Math-culture » en quelques lignes.
- **Notations et vocabulaire officiel**.
- **Bornes de scope** : ✅ INCLUS / ⛔ EXCLU (ce que le manuel n'aborde pas et qu'un auteur serait
  tenté d'ajouter, par exemple parce que c'est du Bac).
- **Notions pour le chapitre** : 8 au plus, dans l'ordre du manuel.
- **Lecture** : pages lues à l'image, erreurs de la source `[sic]`, doutes.
Numérotation continue : tome 1 = chapitres 1 à 10, tome 2 = chapitres 11 à 20.

## Fichiers
Un fichier par chapitre, nulle part ailleurs :
`FableEtudes/campagnes/math-3eme-sec-sciences-exp/lots/ch-NN.md`. Aucun commit, aucun autre fichier.

## Réponse finale (courte)
Par chapitre : plage confirmée, nombre d'encadrés, slug proposé (`NN-mots-cles`, ascii), notion en une
ligne, erreurs `[sic]`, doutes.
