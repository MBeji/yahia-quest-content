# AUDIT-21 — Réfraction de la lumière (T20, p.302-312)

**Verdict : publiable après corrections. 0 BLOCKER, 6 MAJOR, 10 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés et du tableau de l'auteur : 29 accords sur 29. Calculs du cours et des explications refaits : tous justes. Clé strictement la plus longue : 0 QCM sur 16, avant et après. Difficulté maximale : 3.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-21/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre ; aucune étiquette neuve. Essayé sur une copie, pas sur le dépôt.

## MAJOR

### M1 — quiz n° 4 (réflexion totale eau-air) : une phrase du cours suffit
Le `retenir` de l'angle limite imprime « eau 48,8° » et le piège élimine les deux cas « depuis l'air ». Remplacée par une question sur la fibre optique, objectif du programme que rien ne testait (qualitatif cœur-gaine, dans les bornes). Difficulté 2, clé d :
> On veut fabriquer une fibre optique avec deux verres. Dans l’air, l’angle limite vaut 38° pour le verre A et 42° pour le verre B. Quel montage permet de guider la lumière dans le cœur ?
- a. Les deux ordres conviennent
- b. Le verre B aux deux places
- c. B au cœur et A en gaine (`phys.opt.refringence-inversee`)
- **d. A au cœur et B en gaine**

Explication : « sin i_ℓ = 1/n : le plus petit angle limite correspond à l’indice le plus grand, donc A est plus réfringent que B. La réflexion totale à la limite cœur-gaine exige que le cœur soit le plus réfringent. » (n = 1,62 et 1,49.)

### M2 — quiz n° 5 (rouge + violet) : relecture, et jumelle d'une question de bac
« Violet le plus dévié » et « le prisme ne fait que séparer » donnent la clé. Le corpus de bac a déjà « lasers rouge et bleu superposés sur un prisme ». Remplacement, qui croise incidence normale et dispersion (difficulté 2, clé b) :
> Un pinceau de lumière blanche arrive perpendiculairement à une face d’un prisme de verre et ressort dans l’air par une autre face, inclinée. Où les couleurs se séparent-elles ?
- a. À l’entrée seulement
- **b. À la sortie seulement**
- c. À l’entrée et à la sortie
- d. Nulle part : le verre les crée (`phys.opt.prisme-cree-couleurs`, exigée par `coursePitfalls`)

Explication : « Les couleurs sont déjà toutes dans la lumière blanche. Sous incidence normale, aucune n’est déviée, quel que soit son indice : elles restent ensemble dans le verre. À la sortie, l’incidence n’est plus nulle : chaque indice donne son propre angle dans l’air. »

### M3 — boss n° 1 : même calcul que pratique n° 2
60° avec la surface = 30° d'incidence dans l'eau : sin i₂ = 0,665, 41,7°, déjà imprimé dans l'explication de pratique n° 2. Il ne reste que « 90 − ». Remplacement (numérique, difficulté 3) :
> Un piquet vertical de 2,0 m est planté au fond d’un bassin où l’eau (indice 1,33) est profonde de 1,5 m. Les rayons du Soleil font 30° avec la surface. Quelle est la longueur, en m (au centième), de l’ombre du piquet sur le fond ?

Clé : **2,15 m**, tolérance 0,02. Explication : « Les rayons font 60° avec la normale. Pour les 0,5 m hors de l’eau : 0,5 × tan 60° = 0,866 m. Dans l’eau, sin i₂ = sin 60° / 1,33 donne 40,6°, puis 1,5 × tan 40,6° = 1,286 m. Total : 2,15 m. »

### M4 — boss n° 6 (quatre guides à 45°) : la clé est imprimée, et elle livre révision n° 2
Le `retenir` donne eau 48,8°, plexiglas 42,9°, verre 41,1°. L'explication dit aussi que l'eau laisse sortir la lumière à 45°, ce que demande révision n° 2. Remplacement (difficulté 3, clé d) :
> Un barreau droit de quartz (indice 1,55), placé dans l’air, sert de guide de lumière. Quatre rayons, dans un plan passant par l’axe, atteignent sa paroi. On donne l’angle de chacun avec l’axe du barreau. Lequel laisse sortir de la lumière ?
- a. Celui à 15° de l’axe · b. Celui à 30° de l’axe (`phys.opt.angle-mesure-depuis-surface`)
- c. Celui à 45° de l’axe (`phys.opt.reflexion-totale-sans-angle-critique`)
- **d. Celui à 60° de l’axe**

Explication : « sin i_ℓ = 1/1,55 donne 40,2°. La normale à la paroi est perpendiculaire à l’axe : les incidences valent 75°, 60°, 45° et 30°. Seule la dernière, celle du rayon à 60° de l’axe, est inférieure à l’angle limite. »

### M5 — révision n° 2 (équerre remplie d'eau) : même phrase imprimée
Remplacer « remplie d’eau (indice 1,33) » par « remplie d’acétone (indice 1,36) » : l'angle limite n'est pas dans le cours, il faut le calculer. Options et clé inchangées. Explication : « Pour l’acétone, sin i_ℓ = 1/1,36 donne 47,3°. Avec 45°, l’angle limite n’est pas atteint : le faisceau est en partie réfracté dans l’air, en partie réfléchi. Le verre, lui, convient. »

### M6 — figure du mirage : le rayon se courbe dans le mauvais sens
La courbe avait deux points d'inflexion : près de M et près de O elle se courbait vers le sol, contre le texte (« il s'écarte de plus en plus de la normale », « vers le haut ») et la fiche (concavité vers le haut). Figure refaite par le script : droite dans l'air froid, courbée vers le haut seulement près du sol, symétrique autour de R ; tangente en O prolongée jusqu'à M′, à la verticale de M. Légende : « (courbure exagérée) ».

## MINOR (tous dans le script)
- m1. Figure « sens inverse » : l'étiquette i₂ de droite coupait le prolongement en pointillé ; déplacée.
- m2. Figure « réflexion totale » : légende complétée, « (réflexions partielles non dessinées) » ; le cours dit que la réflexion accompagne toujours la réfraction.
- m3. Figure de l'équerre : « 45° » était sur l'arête, hors de l'angle d'incidence ; déplacé entre le rayon et la normale, avec un arc.
- m4. Figure du prisme : « lumière blanche » chevauchait l'arête ; déplacé au-dessus du rayon.
- m5. « une surface de séparation a toujours l'air d'un côté » contredit la fibre : « Ici, sauf dans la fibre optique, … ».
- m6. Après le tableau des indices : « Dans les exemples, les indices viennent de ce tableau ; les angles d’incidence sont des valeurs d’illustration. »
- m7. « un faisceau réfléchi très lumineux apparaît » : il existe déjà, faible (doute relevé par la fiche). Devient « le faisceau réfléchi, faible jusque-là, devient brusquement très lumineux… ».
- m8. Flint 1,73 puis 1,612 à 1,671 : ajout « (Le flint de ce tableau n’est pas le flint lourd du premier.) ».
- m9. Pratique n° 5, option d : « Il ne la voit pas : réflexion totale » (`phys.opt.reflexion-totale-depuis-air`), l'erreur du piège ; sans elle, M1 laisserait ce piège sans distracteur (erreur de `qa:strict`).
- m10. Registre, hors chapitre, **non traité** : deux libellés d'étiquettes vus par l'élève notent r l'angle de réfraction (« r < i », « r = i ») alors qu'ici r est l'angle de réflexion et i₂ celui de réfraction.

## Points signalés par l'auteur
1. **Pratique n° 4 / boss n° 5 (0,52)** : gardées. L'une va des mesures à l'angle limite, l'autre de l'angle limite à un angle de réfraction.
2. **Pratique n° 4 / pratique n° 6 (0,50)** : gardées. Même première étape (tirer n), mais suites différentes : angle limite, ou nouvel angle avec refus de la règle de trois.
3. **Quiz n° 2 / boss n° 1** : la paire disparaît avec M3. Le vrai doublon du boss n° 1 était pratique n° 2.
4. **Quiz n° 5** : remplacée (M2).
5. **Boss n° 2 / défi n° 3** : gardées. Même géométrie, mais l'une décide d'un cas (verre), l'autre cherche la borne de i₁ (eau) ; dans le verre, cette borne n'existerait pas (√(1,52² − 1) > 1).
6. **Fibre optique** : désormais testée (M1).
7. **« angle critique »** : gardé. Le libellé de `phys.opt.reflexion-totale-sans-angle-critique`, montré à l'élève, emploie ce terme.
8. **Figure du prisme** : gardée. Tracé refait par le calcul : n ≈ 1,44 (rouge) et 1,61 (violet) aux deux faces, ordre juste, exagération dite en légende.

## Angles refaits
- Figures : eau 50° → 35,2° ; verre 50° → 30,2° et 30° → 49,5° ; plexiglas 30° → 19,9°, 60° → 36,1°, limite 42,9°, 25° → 38,4°. Bloc de verre : 27,7° puis 62,3°. Rayons de pratique n° 2 : 22°, 30°, 41,7°. Dessins A, B, C de défi n° 6 : cohérents.
- Réflexion totale possible sans être annoncée : boss n° 2 (62,3° > 41,1° : oui) ; pratique n° 2, quiz n° 3, révisions n° 1 et 2, défis n° 2 et 4 (38,4° < 41,1°) : non. Toutes les clés en tiennent compte.

## Doublons
Rien d'identique ni de re-chiffré avec les chapitres 01 à 20, `physique-1ere-sec` (16, 17), le collège ou les énoncés de `physique-3eme-sec-*` (lentilles, instruments). Boss n° 4 inverse l'exercice 9 du manuel (rayon cherché au lieu de l'indice) : permis. Pratique n° 3 a le même cadre qu'une question de bac sur la cuve à ondes (couple d'angles faux) : autre niveau, autre domaine, gardée.

## Contrôles sur la copie corrigée
- `content:check`, `content:qa:strict` (0 erreur ; les 3 avertissements visent le ch. 22), `check-figures`, débordement (0 sur 12 figures), prettier : verts.
- `content:tranche --strict-lessons --strict-longest` : clé la plus longue 0/16, positions a 4 · b 4 · c 4 · d 4, 2 paires proches (justifiées ci-dessus), 0 gabarit.
- Figures corrigées rendues et regardées. Aucune balise HTML hors SVG.

## Contre-vérification (dépôt réel, après application par l'auteur)
**Verdict : publiable. Rien à corriger.**
- **Fidélité** : le script, rejoué sur une copie, ne donne qu'une seule différence avec le dépôt : l'option d de quiz n° 5.
- **Écart 1, quiz n° 5 d** « Dans tout le verre, qui les crée » : accepté. Elle répond mieux à « où », porte l'erreur visée, et la clé reste unique.
- **Écart 2, étiquettes notant r l'angle de réfraction** : retrait accepté, il règle m10 pour ce chapitre (le registre, lui, ne change pas). Aucun libellé restant n'emploie r.
- **`coursePitfalls`** : les quatre étiquettes ont chacune au moins un distracteur (`refringence-inversee` 5, `angle-mesure-depuis-surface` 3, `reflexion-totale-depuis-air` 1, `prisme-cree-couleurs` 1). `refringence-inversee` s'appuie sur la définition de la réfringence, pas sur un encadré « piège ».
- **Pièges sans étiquette** : « garder sin i₁ / n en sortant » a perdu la sienne avec l'écart 2. Les pièges i₁ = n · i₂, sin i_ℓ = n, enveloppe opaque et mirage n'en avaient déjà pas. Acceptable : aucun n'est déclaré dans `coursePitfalls`, et l'erreur de sens reste proposée en distracteur (quiz n° 3, pratique n° 2 et 5, défi n° 2).
- **Questions remplacées ou modifiées, re-résolues** : quiz n° 4 d, quiz n° 5 b, boss n° 1 2,15 m, boss n° 6 d, révision n° 2 a. Toutes conformes.
- **Figures** : les 9 du cours regardées ; mirage juste (rayon courbé vers le haut, symétrique autour de R, tangente en O passant par M′).
- **Contrôles** : `content:check`, `qa:strict`, `check-figures`, débordement, prettier verts ; clé la plus longue 0/16, positions 4-4-4-4 ; mêmes 2 paires proches justifiées ; aucune balise HTML.
