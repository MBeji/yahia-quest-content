# AUDIT-22 : Produit scalaire – Produit vectoriel dans l'espace

**Verdict : bon chapitre, livrable après 1 MAJOR.** 0 BLOCKER, 1 MAJOR, 8 MINOR. Aucune clé fausse.

## Vérifié

- 30 questions (quiz et 4 exercices) résolues avant lecture des clés : 30/30 concordent. Calculs vectoriels refaits par sympy, le reste à la main.
- Toutes les options des QCM et des `multi` testées : une seule juste par QCM, `multi` exacts. Défi Q4 : AB⃗ ∧ CD⃗ = s⃗ imposerait (AC⃗ ∧ AD⃗).AB⃗ = 0, exclu par « non coplanaires ».
- Exemples et `::: verifie` du cours recalculés : signes, sens, aires, volumes (7/6 et 5), distance √105/5 justes.
- Forme : sur 10 QCM, clé la plus longue 0 fois, la plus courte 0 fois.
- Énoncés faux du manuel : associativité rectifiée dans le cours ; ex. 9 (4.b) et ex. 12 absents. « Produit mixte » absent ; aucune équation de plan, de droite ou de sphère.
- Doublons : énoncés comparés à 13, 21, 23, au 18 de 2ème et au 15 du bac, annales comprises. Un seul cas (MAJOR 1).

## Les trois questions signalées : tâches différentes

- Boss Q2 : cos α puis sin α, ou l'identité ‖u⃗ ∧ v⃗‖² + (u⃗.v⃗)² = ‖u⃗‖² × ‖v⃗‖². Révision Q2 : bilinéarité et antisymétrie. Défi Q5 : cas d'égalité de Minkowski.
- 13, révision Q2 demande u⃗.v⃗ à partir de ‖u⃗ − v⃗‖ : pas un doublon de boss Q2. C'est défi Q5 qui s'en approche (MINOR 2).

## MAJOR

1. **`exercices/01-pratique.json` Q1, doublon du quiz Q1 du chapitre 13.** Tétraèdre régulier d'arête 6, AB⃗.CA⃗ = −18 ; au 13 : triangle équilatéral de côté 6, AB⃗.BC⃗ = −18. Même calcul dans une face, mêmes nombres, même réponse ; rien n'y est spatial.
   - Énoncé : « ABCD est un tétraèdre régulier d'arête 6 et I est le milieu de [BC]. Calculer AB⃗.DI⃗. » Clé : **9**.
   - Explication : « DI⃗ = (1/2)(DB⃗ + DC⃗). Dans la face ABD, AB⃗.DB⃗ = BA⃗.BD⃗ = 18. Les arêtes opposées sont orthogonales : AB⃗.DC⃗ = AB⃗.AC⃗ − AB⃗.AD⃗ = 18 − 18 = 0. Donc AB⃗.DI⃗ = 9. »
   - Clé contrôlée par coordonnées.

## MINOR

1. **`quiz.json` Q4, étiquette mal placée.** `produit-vectoriel-sinus-cosinus` est sur a (« π/3 ou 2π/3 »). Avec le cosinus, 20 cos α = 10 donne π/3 seul : déplacer l'étiquette sur **d** (« π/3 seulement »).
2. **`04-defi.json` Q5, résoluble avec le seul chapitre 13** (u⃗.v⃗ = 15, puis développer ; voisin de 13, révision Q2 et boss Q6). Pour l'ancrer dans l'espace : « Dans l'espace orienté, ‖u⃗‖ = 3, ‖v⃗‖ = 5 et ‖u⃗ + v⃗‖ = 8. Un vecteur w⃗ de norme 4 est orthogonal à u⃗. Calculer ‖(2u⃗ − v⃗) ∧ w⃗‖. » Clé : **4**. Garder l'explication et ajouter : « Ce vecteur est orthogonal à w⃗, donc la norme cherchée vaut 1 × 4 = 4. »
3. **`02-boss.json` Q2, difficulté 3 surévaluée** : l'identité est écrite dans le cours. Mettre 2.
4. **`quiz.json` Q1, Q3, Q5, « ABCD est la base »** : dans Q3 et Q5, « base » désigne aussi (AB⃗, AD⃗, AE⃗). Écrire « ABCD est la face du bas », comme au 21.
5. **`quiz.json` Q6, espaces** : « n⃗ . n'⃗ » dans les options, « n⃗.n'⃗ » partout ailleurs. Écrire « n⃗.n'⃗ ».
6. **`cours.md`, `retenir` d'« Orthogonalité »** : « Elles n'ont pas besoin de se couper » suit « Plans perpendiculaires » et se lit pour les plans, ce qui est faux. Écrire : « Deux droites orthogonales n'ont pas besoin de se couper. »
7. **`cours.md`, figure du vecteur normal** : P, u⃗ et v⃗ sont barrés par les bords du plan. Positions testées au rendu, lisibles :
   - P : `x="75.0" y="155.0"` ;
   - u : texte `x="203.0" y="149.0"`, flèche `M 198 137 L 208 137 M 205 134.5 L 208 137 L 205 139.5` ;
   - v : texte `x="166.4" y="118.0"`, flèche `M 161.4 106 L 171.4 106 M 168.4 103.5 L 171.4 106 L 168.4 108.5`.
8. **`cours.md`, deux étiquettes traversées** : D du cube par la diagonale [AG] (mettre `x="110.0" y="152.0"`) ; H du tétraèdre par l'arête [BD] (mettre `x="163.0" y="174.0"`). Positions testées au rendu.

## Figures (5 rendues avec Chrome)

Géométrie juste. Bases : à gauche directe, à droite indirecte. u⃗ ∧ v⃗ vers le haut, dans le bon sens. Arêtes cachées en pointillés dans le cube et le tétraèdre ; [BG] en trait plein, car la face BCGF est visible. H est bien dans la face BCD. Seules les étiquettes des MINOR 7 et 8 gênent.

## Notations

Définitions, propriétés, ‖u⃗‖, ⊥, 𝒲, base et repère : concordent avec 13 et 21. Seul écart : 21 écrit (x ; y ; z) ; 13, 22 et 23 écrivent (x, y, z), comme le manuel. À trancher côté 21, rien à changer ici.

## Contre-vérification

**Verdict : CONFORME.** Le MAJOR et les 8 MINOR sont corrigés dans les fichiers ; aucune retouche de l'auditeur.

- **Pratique Q1** : AB⃗.DI⃗ = 9 par coordonnées ; explication juste. **Défi Q5** : ‖u⃗ + v⃗‖ = 8 et norme cherchée 4 par coordonnées ; explication juste. Réponses numériques : ni options, ni étiquettes, ni indices. Pas de doublon avec 13, 21, 23 ou le 15 du bac.
- **Quiz** : Q4, étiquette passée sur d ; Q1, Q3, Q5, « face du bas » ; Q6, « n⃗.n'⃗ ». Boss Q2 en difficulté 2. `retenir` d'« Orthogonalité » reformulé.
- **Figures** : 5 rendues, plus aucune étiquette barrée ; orientation et pointillés intacts.
- **Notation** : (x, y, z) partout, aucun triplet à points-virgules.
- **Gates** : `content:check` et `content:figures:check` verts. `content:qa:strict` sort en 1 : 13 erreurs, toutes au chapitre 23 (étiquettes `math.esp.*` non déclarées) ; aucune ligne sur le 22. `content:tranche` (chapitre 22) vert : clé la plus longue 0/10. Il compte 13 paires proches et en affiche 12 : cadre commun du cube, ou données de normes suivies de calculs différents ; aucune à réécrire.
