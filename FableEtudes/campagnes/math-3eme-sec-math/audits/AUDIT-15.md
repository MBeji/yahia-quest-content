# AUDIT-15 : `15-trigonometrie` (math-3eme-sec-math)

**Verdict : à corriger, sans clé fausse.** 0 BLOCKER, 3 MAJOR, 8 MINOR. Les 30 clés sont justes : résolues sans la clé, puis recalculées
par script. Tous les exemples et `::: verifie` du cours le sont aussi.

## MAJOR

- **M1. `01-pratique.json` Q2, options b et c : le même ensemble.** 4π/5 = −π/5 + π, donc « −π/5 + kπ » et « 4π/5 + kπ » décrivent les
  mêmes réels. L'élève qui le voit élimine les deux. Remplacer c par « x = π/5 + 2kπ ou x = 4π/5 + 2kπ, k ∈ ℤ » (règle du sinus
  appliquée à la tangente ; faux car tan(4π/5) < 0), étiquette `math.trig.periode-des-solutions-fausse`.
- **M2. `03-revision.json` Q3 : question re-chiffrée.** `math-2eme-sec-sciences-info/15-geometrie-analytique/exercices/04-defi.json`
  demande déjà l'aire d'un triangle ABC par les coordonnées de ses sommets, avec d'autres nombres. Poser la question à l'envers :
  - énoncé : « Dans un repère orthonormé direct (O, i⃗, j⃗), on donne A(1, 2), B(5, 3) et C(2, t), avec t > 3. L'aire du triangle ABC
    vaut 9,5 unités d'aire. Calcule t. »
  - clé : 7 ;
  - explication : « AB⃗(4, 1) et AC⃗(1, t − 2), donc dét(AB⃗, AC⃗) = 4(t − 2) − 1 = 4t − 9, positif car t > 3. L'aire vaut la moitié :
    4t − 9 = 19, donc t = 7. »
- **M3. `cours.md`, « Tangente », `::: verifie` : donne une réponse du quiz.** tan(5π/6) = −√3/3 est la ligne l3 du quiz Q4. Remplacer par
  « Calcule tan(10π/3). », réponse « tan(10π/3) = tan(π/3 + 3π) = tan(π/3) = √3. », titre inchangé.

## MINOR

- **m1. `cours.md`, « Formules de transformation » : aucune preuve.** La boîte à outils du chapitre 08 annonce que sin(a + b) « est démontré au
  chapitre de trigonométrie ». Après le bloc `propriete`, ajouter : « Pourquoi ? Prends OA⃗(cos a, sin a) et OB⃗(cos b, sin b), de norme 1. L'angle
  (OA⃗, OB⃗) vaut b − a. Le produit scalaire donne cos(b − a) = cos(a − b). Le déterminant donne sin(b − a), l'opposé de sin(a − b).
  Remplace ensuite b par −b, puis b par a. »
- **m2. `cours.md`, « Tangente », accroche ambiguë.** « La droite (OM) coupe la tangente au cercle au point I(1, 0). Quelle est l'ordonnée du
  point d'intersection ? » peut se lire comme une intersection en I, d'ordonnée 0. Écrire : « On trace la tangente au cercle en I(1, 0). La
  droite (OM), si elle n'est pas verticale, la coupe en un point T. Quelle est l'ordonnée de T ? C'est sin θ / cos θ. » Une petite figure
  (cercle, M, I, T) aiderait : c'est la seule notion du cercle sans dessin.
- **m3. `cours.md`, « Angle orienté » : u′⃗ non défini ici.** Il l'est au chapitre 14. Écrire : « … dét(u⃗, v⃗) = v⃗.u′⃗, où u′⃗ est u⃗ tourné
  d'un quart de tour direct : … ».
- **m4. `cours.md`, « Inéquations », règle en absolu.** « quand l'arc traverse π, il faut une réunion » contredit l'exemple voisin, où
  [2π/3, 4π/3] traverse π dans [0, 2π[. Écrire : « dans ]−π, π], quand l'arc traverse π, il faut une réunion ».
- **m5. `cours.md`, deux étiquettes de figure.** Polaires : « r » touche le segment [OM] ; le placer en `x="106" y="118"`.
  Inéquation : « −1/2 » est posé sur le pointillé ; mettre `x="116"`.
- **m6. `cours.md`, « Formules » : cos²a en fonction de cos 2a.** La révision Q2 (cos(π/8)) en dépend, et seule son explication le dit.
  Ajouter au `::: retenir` : « Avec cos²a + sin²a = 1, tu peux déduire cos²a ou sin²a de cos 2a. » (reste dans la fiche : « à déduire »).
- **m7. `02-boss.json` Q4, explication sans calcul.** Ajouter : « Pour (−1 ; √3), on divise par √(1 + 3) = 2 : le cosinus vaut −1/2, le
  sinus √3/2, donc l'angle est 2π/3. »
- **m8. `01-pratique.json` Q3 : mêmes nombres qu'au bac.** M(−√3, 1) → (2, 5π/6) est la paire « −√3 + i ; 2e^(i5π/6) » de
  `math-bac-math/10-nombres-complexes/exercices/05-mission-interactive.json` Q4. Prendre M(−2√3, 2) ; r = √(12 + 4) = 4 ; options
  (4, π/6), (4, 5π/6), (4, −π/6), (4, −5π/6) ; clé et étiquettes inchangées.

## Points demandés

- **Doublons.** 08 : sa boîte à outils rappelle angles associés, sin(a + b) et sin 2x pour dériver ; le 15 les énonce toutes et les emploie
  autrement. Aucune question commune. 14 : aucune (mesures d'angles et déterminant par les normes d'un côté, coordonnées de l'autre).
  2ᵉ/14 : aucune (angles de [0, π]). Bac 01 et 03 : aucune. Bac 10 : seulement m8. Voir M2 pour 2ᵉ/15.
- **Équations et inéquations.** Boss Q1 : 4 solutions. Boss Q2 : {π/6 ; π/2}. Boss Q6 : ]−π, −π/6[ ∪ ]π/2, π], bornes justes (−π hors de
  l'intervalle, π dedans). Révision Q4 : −π est exclu et ramené à π. Défi Q4 : 5 solutions distinctes, π/2 comptée une fois, somme π/2.
  Défi Q6 : deux solutions si −2 < m < 2, une seule en ±2. k ∈ ℤ est écrit partout où il sert.
- **Énoncés faux du manuel.** Les deux sont corrigés : dét(u⃗, v⃗) = xy′ − yx′ (cours et résumé), et cos(x + a) = α rattachée à cos x = α.
  La condition incomplète p.60 (cos c = cos d) est aussi donnée complète.
- **Quiz Q3 et pratique Q3.** Pas un doublon : sens inverses, autres nombres, autre quadrant, erreurs visées différentes. À garder.
  Autres paires proches de `content:tranche`, lues et gardées : pratique Q1 et boss Q5 (cos 2x sans signe à choisir, puis sin 2x avec le
  signe du sinus) ; les trois paires avec le 08 ne partagent que des tournures.
- **Figures.** Les 3 SVG ont été rendus : angles, symétries, arc et légendes justes. Seul m5 est à reprendre.
- **Périmètre.** Aucune anticipation du 16 ni du 17. Ni tan(a ± b), ni linéarisation, ni arccos. Le losange (défi Q3) et le triangle
  équilatéral (défi Q5) viennent du manuel, p.66 et p.58-59.
- **Forme.** Clé la plus longue 0/14, la plus courte 2/14. Étiquettes présentes dans `misconceptions.json` et conformes aux distracteurs.

## Contre-vérification

**Verdict : CONFORME.** Les 3 MAJOR et les 8 MINOR sont traités, contrôlés sur les fichiers. Reste : 0 BLOCKER, 0 MAJOR, 0 MINOR. Une
correction de l'auditeur (preuve des formules, ci-dessous).

- **M1** : pratique Q2 c remplacée, étiquette juste ; seul d est exact et complet. Options recalculées comme ensembles et deux à deux
  différentes pour pratique Q2, boss Q2 et Q6, révision Q4, défi Q6.
- **M2** : révision Q3, 4t − 9 = 19 donne t = 7 ; l'autre racine, −5/2, est exclue par t > 3. Explication juste, plus de doublon avec la 2ᵉ.
- **M3** : tan(10π/3) = √3, et le quiz Q4 n'est plus donné.
- **m1, preuve** : produit scalaire et déterminant refaits en calcul formel, justes ; les cinq lignes de formules sont couvertes. La dernière phrase,
  « puis b par a », ne disait pas dans quelle formule : l'auditeur l'a précisée (b par −b pour a + b, puis b = a dans ces formules).
- **m2, figure de la tangente** (rendue) : cercle centré en O, tangente verticale en I, M sur le cercle et sur [OT], tan θ = 0,7 à l'échelle.
  Étiquettes lisibles, rien ne se touche, légende conforme.
- **m3, m4, m6, m7** : textes posés et justes. **m5** (rendu) : « r » et « −1/2 » sont dégagés.
- **m8** : pratique Q3, M(−2√3, 2) donne r = 4 et θ = 5π/6 ; chaque distracteur redonne un autre point, étiquettes justes.
- **Gates** : `content:check` et `content:figures:check` passent. `content:qa:strict` sort en 1 pour 14 erreurs, toutes dans le chapitre 17
  (étiquettes `math.cplx.*` non déclarées) ; aucune ligne sur le 15. `content:tranche` : clé la plus longue 0/14 ;
  mêmes six paires proches qu'à l'audit, déjà lues et justifiées.
