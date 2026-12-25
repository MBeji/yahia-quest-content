# AUDIT-06 — 06-dipole-generateur (physique 2ᵉ sec. Sciences, §T6)

**Bilan : 0 BLOCKER · 7 MAJOR · 7 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 7 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (18 QCM, 11 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Calculs des exemples et des `::: verifie` du cours refaits : justes. Une explication est fausse (M6).
- **Forme** : clé strictement la plus longue 2/18 (quiz n° 2, pratique n° 1), jamais la plus courte ; positions a4 b5 c5 d4.
- **Figures** : 9 rendues en PNG et regardées (8 cours, 1 révision). Polarités, sens de I et de U_PN, points (0 ; 4,5), (2 ; 2,1), I_cc = 3,75 A, montage de charge : justes, rien ne se chevauche. `check-figures` et `overflow` verts.
- **Balises** : après le remplacement des `<sub>`, aucune balise ne reste hors des SVG dans `cours.md`, `resume.md`, `chapter.json` ni dans les exercices ; formules relues, aucune cassée.
- **Fidélité** : rien de ⛔, aucun `[sic]` repris.
- **Corrections ci-dessous** : appliquées ensemble sur une copie hors dépôt (le chapitre n'est pas touché). `content:check` vert, `content:qa:strict` 0 erreur, `content:tranche` vert : clé la plus longue 0/19, positions a5 b5 c5 d4. ⚠️ M7 (étiquettes, `coursePitfalls`, boss n° 4) s'applique en bloc : `qa:strict` refuse un `coursePitfalls` qu'aucun distracteur n'emploie.

## Points signalés par l'auteur
1. **Générateur + moteur** : l'**exemple** est l'exercice résolu du manuel (p.88), dans §T6 : à garder. **Boss n° 2** : pas une jumelle du quiz n° 2 du ch.05, où U est donnée ; ici il faut passer par le générateur : à garder. **Défi n° 1** : à remplacer, mais parce qu'il rejoue l'exemple de CE chapitre (M5).
2. **Défi n° 4** : compare deux générateurs à même I, sans récepteur ni point de fonctionnement ; c'est l'esprit de l'ex.7 du manuel. Rien de ⛔, à garder.
3. **Courbe NH et I_max** : la légende annonce « valeurs d'illustration », c'est suffisant. Mais I_max a deux sens dans le cours (m1).
4. **Étiquettes** : sur 13, une double des étiquettes existantes, une recouvre en partie une autre, une n'est employée nulle part (M7, m2). Aucun doublon avec `phys.rec.*` ni `phys.ohm.*`.

## MAJOR

### M1 — 03-revision n° 1 : doublon de la 3ᵉ info
Même question que `physique-3eme-sec-info/13/quiz` n° 1 (« La figure donne la caractéristique d'un générateur. Que vaut sa résistance interne ? »), autres nombres ; rejoue aussi l'exemple de la figure du cours.
- prompt : « La figure donne la caractéristique d'un générateur. Que vaut son rendement quand il débite 0,50 A ? ⟨garder la figure actuelle, inchangée⟩ »
- a « 75 % » (`phys.gen.pente-prise-pour-quotient`)
- b « 92 % » (`phys.gen.pente-prise-pour-quotient`)
- c « 17 % » (`phys.gen.rendement-mal-defini`)
- d **« 83 % »** (clé)
- explication : « À I = 0, la droite donne E = 6,0 V ; à 0,50 A, elle donne U = 5,0 V. Donc ρ = U / E = 5,0 / 6,0 ≈ 83 %. 17 % est la part perdue. 92 % et 75 % viennent d'une résistance interne calculée par U / I en un seul point (1,0 Ω ou 3,0 Ω) au lieu de la pente, 2,0 Ω. »
- difficulty 2

### M2 — quiz n° 5 : rejoue l'exemple « La pile plate »
Trois éléments de 1,5 V en série, comme dans le cours : seul r change. Poser le problème inverse.
- prompt : « On associe en série, dans le même sens, des piles identiques (1,5 V ; 0,60 Ω) pour obtenir une f.é.m. de 6,0 V. Quelle est la résistance interne de l'ensemble ? »
- a « 0,60 Ω » (`phys.gen.association-resistances-inversee`)
- b « 0,15 Ω » (`phys.gen.association-resistances-inversee`)
- c **« 2,4 Ω »** (clé)
- d « 3,6 Ω »
- explication : « En série, les f.é.m. s'ajoutent : il faut 6,0 / 1,5 = 4 piles. Les résistances internes s'ajoutent aussi : r = 4 × 0,60 = 2,4 Ω. 0,60 Ω est celle d'une seule pile, 0,15 Ω celle de quatre piles en parallèle, et 3,6 Ω prend 6,0 pour le nombre de piles. »
- difficulty 2

### M3 — quiz n° 3 : rejoue l'exemple « Comparer les deux »
Même démarche que les étapes 3 et 4 (I₀ constant, U = R·I₀). Tester la limite U_max, enseignée et non évaluée.
- prompt : « Un générateur de courant idéal (I₀ = 0,50 A) n'est utilisable que si la tension à ses bornes reste inférieure à 24 V. À partir de quelle résistance branchée à ses bornes n'est-il plus utilisable ? »
- a « 12 Ω » (`phys.ohm.relation-inversee`)
- b **« 48 Ω »** (clé)
- c « 0,021 Ω » (`phys.ohm.relation-inversee`)
- d « aucune, car I₀ est imposé »
- explication : « Le générateur impose I₀ = 0,50 A, donc U = R·I₀ croît avec R. U atteint 24 V pour R = 24 / 0,50 = 48 Ω. 12 Ω multiplie 24 par 0,50 et 0,021 Ω inverse le quotient ; l'intensité est bien imposée, mais seulement tant que U reste sous sa limite. »
- difficulty 2

### M4 — 02-boss n° 5 : rejoue l'exemple « Recharger un accumulateur »
Même calcul E·I·Δt, nombres changés, en une étape pour une difficulté 3.
- prompt : « Un accumulateur (f.é.m. 6,0 V ; résistance interne 0,20 Ω) est chargé sous une tension constante de 6,5 V à ses bornes. Au bout de combien d'heures 324 kJ ont-ils été transformés en énergie chimique ? »
- `type: numeric`, `answerKey`: `{"value": 6, "tolerance": 0.05, "unit": "h"}`
- explication : « En charge, U = E + r·I, donc I = (6,5 − 6,0) / 0,20 = 2,5 A. La puissance transformée en énergie chimique est E·I = 6,0 × 2,5 = 15 W. Δt = 324 000 / 15 = 21 600 s = 6 h. La puissance r·I² part en chaleur et n'est pas stockée. »
- difficulty 3

### M5 — 04-defi n° 1 : rejoue l'exemple du moteur et le `::: verifie` qui le suit
Mêmes étapes (I, puis U, puis ρ = U / E). Demander la part qui devient mécanique (esprit de l'ex.14.4 du manuel).
- prompt : « Un générateur (24 V ; 1,0 Ω) alimente seul un moteur (f.c.é.m. 18 V ; résistance interne 2,0 Ω). Quel pourcentage de la puissance totale E·I engendrée par le générateur le moteur transforme-t-il en puissance mécanique ? »
- `type: numeric`, `answerKey`: `{"value": 75, "tolerance": 0.5, "unit": "%"}`
- explication : « I = (24 − 18) / (1,0 + 2,0) = 2,0 A. Le générateur engendre E·I = 48 W ; il perd 1,0 × 2,0² = 4 W, et le moteur perd 2,0 × 2,0² = 8 W par effet Joule. La puissance mécanique est donc 48 − 4 − 8 = 36 W, soit E′·I = 18 × 2,0. Le rapport vaut 36 / 48 = 75 %. Le rendement du seul générateur, 22 / 24 ≈ 92 %, oublie les pertes du moteur. »
- difficulty 3

### M6 — 04-defi n° 6 : explication fausse
« 108 % reviendrait à retrancher r·I à E » : cette erreur donne 12 / 11 ≈ 109 %. 108 % est le rapport inversé 13 / 12. De plus, une part supérieure à 100 % s'élimine sans calcul.
- prompt : « Un accumulateur (12 V ; 0,50 Ω) est chargé avec un courant de 2,0 A. Quelle part de la puissance électrique qu'il reçoit est transformée en énergie chimique ? »
- a « environ 8 % » (`phys.gen.bilan-pertes-mal-place`)
- b **« environ 92 % »** (clé)
- c « environ 100 % » (`phys.gen.resistance-interne-oubliee`)
- d « environ 96 % » (`phys.gen.chute-ohmique-mal-appliquee`)
- explication : « La tension en charge vaut U = 12 + 0,50 × 2,0 = 13 V. La part chimique est E·I / (U·I) = 12 / 13 ≈ 92 % ; les 8 % restants sont perdus en chaleur. 100 % oublie cette perte, et 96 % (12 / 12,5) ajoute r à E au lieu de r·I. »
- difficulty 3

### M7 — étiquettes en double dans le registre
**a) `phys.gen.association-mal-composee`** double la paire existante `phys.gen.association-resistances-inversee` + `phys.gen.fem-association-mal-composee` (3ᵉ info). La supprimer de `etiquettes/06.json` **et** de `content/misconceptions.json` (le script ajoute, il ne retire pas).
- Le libellé de `fem-association-mal-composee` ne parle en parallèle que des courants E/r, hors programme ici. L'élargir en l'ajoutant à `etiquettes/06.json` (le script écrase le registre) ; il reste juste pour la 3ᵉ info :
  - fr : « Tu composes mal les f.é.m. : en série elles s'additionnent ; en parallèle, des f.é.m. égales donnent la même f.é.m., sinon ce sont les courants E/r qui s'additionnent »
  - en : « You combine e.m.f.s wrongly: in series they add; in parallel, equal e.m.f.s give that same e.m.f., otherwise the currents E/r add »
  - ar : « تخطئ في تركيب القوى المحرّكة: على التوالي تُجمع، وعلى التوازي تعطي القوى المتساوية القوّة نفسها، وإلّا تُجمع التيّارات E/r »
- `chapter.json`, `coursePitfalls` : remplacer l'étiquette par ces deux-là.
- Quiz n° 5 : réglé par M2. **02-boss n° 4**, qui doit porter l'erreur sur la f.é.m. (l'option d actuelle devient aussi une vraie erreur de calcul, et la clé n'est plus la seule à augmenter) :
- prompt : « Une pile (4,5 V ; 1,5 Ω) débite 1,0 A. On lui associe en parallèle une pile identique ; l'ensemble débite toujours 1,0 A. Comment varie le rendement du générateur ? »
- a **« il passe d'environ 67 % à 83 % »** (clé)
- b « il reste voisin de 67 % dans les deux cas » (`phys.gen.resistance-interne-oubliee`)
- c « il passe d'environ 67 % à 33 % » (`phys.gen.association-resistances-inversee`)
- d « il passe d'environ 67 % à 92 % » (`phys.gen.fem-association-mal-composee`)
- explication : « Seule : ρ = 1 − 1,5 × 1,0 / 4,5 ≈ 67 %. En parallèle, E reste 4,5 V et r = 0,75 Ω, donc ρ = 1 − 0,75 × 1,0 / 4,5 ≈ 83 %. 33 % supposerait que les résistances internes s'ajoutent (3,0 Ω), 92 % que les f.é.m. s'ajoutent aussi (9,0 V). »
- difficulty 3

**b) `phys.gen.chute-ohmique-mal-appliquee`** recouvre `phys.gen.loi-generateur-signe` (ajouter r·I au lieu de le retrancher). La garder pour les autres erreurs, avec un libellé resserré dans `etiquettes/06.json` :
  - fr : « Tu places mal la chute r·I : ce n'est pas la tension aux bornes, et elle s'ajoute à E quand un accumulateur se charge »
  - en : « You misplace the r·I drop: it is not the terminal voltage, and it adds to E when a battery is charging »
  - ar : « تضع الهبوط r·I في غير موضعه: ليس هو التوتّر بين القطبين، ويُضاف إلى E عند شحن المركّم »
- `phys.gen.loi-generateur-signe` pour : quiz n° 4 option a, 03-revision n° 3 option c, et `coursePitfalls` à la place de `chute-ohmique-mal-appliquee`.

## MINOR
- **m1 — cours, I_max à deux sens** : limite d'emploi d'un générateur idéal (notion 2), puis intensité réelle de court-circuit (notion 4), et la figure la montre avant de la définir. Après « Au-delà de N, la caractéristique n'est plus linéaire et la pile chauffe excessivement. », ajouter : « En H, la tension est nulle : ici, I_max désigne l'intensité réelle de court-circuit, et non la limite d'emploi d'un générateur idéal. »
- **m2 — `phys.gen.quantite-electricite-mal-calculee` n'est employée par aucune question.** Passer 03-revision n° 2 en QCM (sinon, retirer l'étiquette) :
- prompt : « Une batterie peut fournir en tout 40 A·h. Des lampes oubliées lui prennent 2,5 A pendant 6,0 h. Quelle quantité d'électricité, en coulomb, peut-elle encore fournir ? »
- a **« 90 000 C »** (clé)
- b « 54 000 C »
- c « 25 C » (`phys.gen.quantite-electricite-mal-calculee`)
- d « 1500 C » (`phys.gen.quantite-electricite-mal-calculee`)
- explication : « Les lampes ont pris Q = I·Δt = 2,5 × 6,0 = 15 A·h. Il reste 40 − 15 = 25 A·h, soit 25 × 3600 = 90 000 C. 54 000 C est la quantité déjà débitée ; 25 C oublie la conversion et 1500 C multiplie par 60 au lieu de 3600. »
- difficulty 2
- **m3 — quiz n° 2** : clé la plus longue et seule négative. Remplacer (explication inchangée) :
- prompt : « Tu veux mesurer la f.é.m. d'un générateur avec un voltmètre placé à ses bornes. Que faut-il brancher d'autre à ces bornes ? »
- a **« rien : circuit ouvert »** (clé)
- b « une lampe qui brille » (`phys.gen.fem-lue-en-charge`)
- c « un rhéostat réglé au minimum » (`phys.gen.fem-lue-en-charge`)
- d « un fil reliant P et N » (`phys.gen.vide-court-circuit-confondus`)
- explication : « La f.é.m. est la tension entre les bornes quand le générateur ne débite aucun courant. Avec une lampe ou un rhéostat il débite et la tension est plus petite ; un fil entre P et N le met en court-circuit, avec une tension nulle. »
- difficulty 1
- **m4 — 01-pratique n° 1** : clé la plus longue. b → « Une éolienne qui tourne dans le vent » ; explication, première phrase : « L'éolienne reçoit l'énergie mécanique du vent et fournit de l'énergie électrique. »
- **m5 — « photopile »** : employé au quiz n° 1 et en pratique n° 1, absent du cours. Tableau du cours : « panneau photovoltaïque (fait de photopiles) ».
- **m6 — étiquettes mal placées** : 01-pratique n° 4, options a et c → `phys.gen.ideal-tension-courant-confondus` (le libellé actuel parle de r ≪ Ru, non enseigné) ; 02-boss n° 2, b → `phys.gen.association-resistances-inversee`, d → `phys.rec.chute-interne-oubliee` ; 04-defi n° 4, a et b → `phys.gen.resistance-interne-oubliee`.
- **m7 — cours, piège « diviser U par I »** : 2,1 / 2,0 vaut exactement 1,05 : écrire « = 1,05 Ω ».

**À garder, pour mémoire** : quiz n° 4 est l'application directe de l'exemple du démarrage, tolérable en quiz ; les libellés partagés avec la 3ᵉ info écrivent R0 et E0 là où ce chapitre écrit r et E.

## Contre-vérification (corrections appliquées, avant commit)
**0 BLOCKER · 0 MAJOR restant dans le chapitre 06. Clés fausses : 0/29.** Verdict : publiable.
- **Fidélité** : les 7 MAJOR et les 7 MINOR sont appliqués ; comparaison champ par champ avec les textes proposés. Écarts, tous acceptés : explication du boss n° 4 (plus claire), étiquette au quiz n° 3 option d, étiquette `fem-association-mal-composee` au quiz n° 5 option d (non annoncée), parenthèse sur E′·I dans l'exemple du moteur (elle enseigne ce que demande le défi n° 1), trois explications de pratique et boss retouchées sans changer le sens.
- **Questions neuves re-résolues** : quiz n° 2 (a), n° 3 (b, 48 Ω), n° 5 (c, 2,4 Ω) ; boss n° 4 (a), n° 5 (6 h) ; révision n° 1 (d, 83 %), n° 2 (a, 90 000 C) ; défi n° 1 (75 %), n° 6 (b, 92 %). Clés et explications concordent.
- **Étiquettes (M7)** : `association-mal-composee` retirée du registre et de `etiquettes/06.json` ; libellés élargis identiques dans les deux, en trois langues. ⚠️ **Hors chapitre 06** : le quiz du ch.07 emploie encore l'étiquette supprimée (deux options).
- **Gates** : `content:check` et `content:tranche` verts (clé la plus longue 0/19 ; positions a5 b5 c5 d4), figures et `prettier` verts, aucune balise. `qa:strict` : aucune erreur sur le ch.06.
