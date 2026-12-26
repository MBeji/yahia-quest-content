# AUDIT-15 : `15-objectifs-fonction-commerciale`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), calculs refaits par script : **30 clés sur 30
confirmées**. Exemples, pièges et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 10 MAJOR, 10 MINOR.**
Verdict : **à corriger**, puis livrable.

Mesures : 13 QCM, 11 `numeric`, 4 `multi`, 1 `matching`, 1 `ordering`. Clé la plus longue 1/13 (8 %, révision Q3) ; la plus courte 3/13 ;
positions a 3, b 4, c 3, d 3. `content:check` passe ; `qa:strict` ne sort que des étiquettes « not declared » (fusion à venir) et des « not
echoed » (faux positif connu) ; `figures:check` ne signale rien.

## Points demandés

- **12 questions chiffrées** (11 `numeric` et l'`ordering`) : clés justes, unités présentes. Chiffre d'affaires, bénéfice, pourcentage de bénéfice
  et part de marché viennent des activités 6 à 8 de la fiche et sont dans le cours ; les relations inverses y sont écrites, mais sans exemple, et
  celle du marché est ambiguë (M1). Une question anticipe le chapitre 16 : défi Q2 (M2). Rien des chapitres 17 à 22. Déséquilibre : 5 questions
  sur la part de marché, ramenées à 3 par M2 et M3.
- **Deux objectifs défendables** : quiz Q2 (M4). Révision Q5 tient : « directement » et l'appariement un à un ne laissent qu'une réponse.
- **Récitation** : quiz Q1 acceptable (connaître ou agir, sur des actions neuves, d1) ; pratique Q2 acceptable (le cas du cours est inversé, et c
  est la lecture de l'élève qui récite) ; révision Q5 acceptable (actions neuves), voir MINOR 1.
- **Rejeux** : M5 à M9. **Tableau Markdown dans un énoncé** : aucun.
- **Figure** : rendue et regardée. Flèches justes, rien ne se superpose ni ne touche un bord, conforme au texte et à la fiche.
- **Fidélité** : « À retenir » et Synthèse couverts ; rien d'attribué à tort au manuel ; aucune coquille recopiée ; pas de « 4 P » ni de comparaison
  des optiques.
- **Doublons** : ch. 01, 05, 10 : aucun. Ch. 12 : boss Q4 (M6). Ch. 16 (lu en cours d'écriture) : défi Q2 (M2). Terminale : boss Q2 (M3), défi Q5 (M5).

## MAJOR

**M1. `cours.md`, gamme et part de marché : relation inverse fausse telle qu'écrite.** La part est définie avec « × 100 » (15), puis « marché = ventes
de l'entreprise ÷ part » : l'élève divise par 15 et se trompe d'un facteur 100. Aucun exemple ne montre l'inverse, que révision Q4 demande.
- Remplacer la phrase par : « La même relation se lit dans l'autre sens, avec la part écrite en nombre décimal (12 % = 12 ÷ 100 = 0,12) : ventes de
  l'entreprise = marché × part ; marché = ventes de l'entreprise ÷ part. »
- Ajouter à l'exemple de la laiterie : « 4. En sens inverse : si elle vise 12 % d'un marché de 200 000 pots, elle doit en vendre 200 000 × 0,12 = 24 000. »
- Ajouter à l'exemple Hedi, pour pratique Q6 : « 4. En sens inverse : une lampe coûte 40 D et le bénéfice voulu est 25 % de ce coût. Bénéfice :
  40 × 25 % = 10 D. Prix : 40 + 10 = 50 D. »

**M2. `04-defi` Q2 : prévision des ventes, objet du chapitre 16.** Part visée × marché attendu : même suite d'étapes que `16-previsions-des-ventes`,
boss Q3 (8 % d'un marché, part en hausse, marché en hausse). Remplacer, `numeric`, d3 : « Une laiterie vend chaque mois 10 000 bouteilles de lait, avec
0,200 D de bénéfice par bouteille. Elle ajoute à sa gamme un pot de 25 cl : coût de revient 0,350 D, prix de vente 0,450 D. Elle vend alors
12 000 pots par mois, mais seulement 7 000 bouteilles, car des clients sont passés au pot. De combien de D son bénéfice total mensuel a-t-il augmenté ? »
Clé `600`, unité `D`. Explication : « Pots : (0,450 − 0,350) × 12 000 = 1 200 D de plus. Bouteilles : 3 000 de moins, soit 3 000 × 0,200 = 600 D de moins.
Hausse : 1 200 − 600 = 600 D. »

**M3. `02-boss` Q2 : question de terminale rechiffrée.** `gestion-bac-eco-gestion/13-etude-de-marche`, boss Q2 : même produit (une marque de lait),
même inconnue (variation de la part en points de N-1 à N). De plus, le marché de l'an dernier (1 200 000) ne sert à rien. Remplacer, `numeric`, d3 :
« Une conserverie vend une boîte de concentré de tomate 3,500 D ; son coût de revient est de 2,900 D. Elle propose un lot de trois boîtes à
9,900 D ; l'emballage du lot ajoute 0,150 D de coût. De combien de D le bénéfice d'un lot est-il inférieur à celui de trois boîtes vendues une à
une ? » Clé `0.75`, unité `D`. Explication : « Trois boîtes : 3 × (3,500 − 2,900) = 1,800 D. Lot : 9,900 − 3 × 2,900 − 0,150 = 1,050 D. Écart :
1,800 − 1,050 = 0,750 D. Le lot n'est intéressant que s'il fait vendre plus. » (Emballage oublié : 0,600 D, réponse différente.)

**M4. `quiz` Q2 : deux réponses défendables.** Les hôtels cherchent de « petits savons » et rien ne dit que la savonnerie en fabrique : lancer ce
format, c'est aussi élargir la gamme (c). Nouvel énoncé : « Une savonnerie de Sfax apprend que des hôtels de Djerba cherchent un fournisseur pour
un savon qu'elle fabrique déjà. Elle leur envoie un vendeur. Quel objectif commercial poursuit-elle d'abord ? » Options et clé inchangées.

**M5. `04-defi` Q5 : clé seule à citer une part, et rejeu.** Les trois distracteurs ne parlent que des ventes ou du marché : la clé se voit sans calcul.
C'est aussi l'exemple de la laiterie (deux parts, une comparaison) et un schéma répété en terminale (ch. 13 et 15). Garder le cas, ajouter une étape.
Énoncé : « La marque de café Bahri vendait 90 000 paquets sur un marché de 600 000. L'année suivante, elle en vend 84 000 et ses concurrents réunis
416 000. Que devient sa place sur le marché ? »
- a « Elle recule : sa part passe de 15 % à 14 % » (ancien marché gardé)
- b « Elle progresse : sa part passe de 15 % à 16,8 % » (clé)
- c « Elle progresse : sa part passe de 15 % à 20,2 % » (ses ventes oubliées dans le marché)
- d « Elle recule : ses ventes passent de 90 000 à 84 000 » (`part-de-marche-selon-les-ventes`)

Explication : « Nouveau marché : 84 000 + 416 000 = 500 000 paquets. Part avant : 90 000 ÷ 600 000 = 15 %. Part après : 84 000 ÷ 500 000 = 16,8 %. Diviser
par les seules ventes des concurrents donnerait 20,2 %, et garder l'ancien marché 14 %. »

**M6. `02-boss` Q4 : calcul du chapitre 12, et trop facile pour d3.** Une soustraction, une multiplication : invendus × coût, déjà dans
`12-modes-de-production` (quiz Q4 et révision Q3). Garder le cas et le relier à la notion. Énoncé, `numeric`, d3 : « Une fabrique produit 6 000 cahiers
illustrés sans étudier la demande. Chacun lui revient à 2,400 D et se vend 3 D. Elle en vend 4 250 et jette les autres. Une étude à 500 D lui aurait
montré qu'il suffisait d'en produire 4 250, au même coût par cahier. Combien de D aurait-elle économisés en tout grâce à cette étude ? » Clé
`3700`, unité `D`. Explication : « Les ventes sont les mêmes dans les deux cas. L'étude évite 6 000 − 4 250 = 1 750 cahiers jetés, soit
1 750 × 2,400 = 4 200 D, mais elle coûte 500 D. Économie : 4 200 − 500 = 3 700 D. »

**M7. `03-revision` Q1 : même raisonnement que `01-pratique` Q1.** Deux fois « compare l'offre et la demande sur quatre lignes et repère la pénurie ».
Remplacer, QCM, d2 : « Une société montre le dessin d'une lampe à 200 personnes et leur donne son prix : 180 la trouvent belle, 10 disent qu'elles
l'achèteraient. L'atelier peut en fabriquer 5 000. Que conclure avant de produire ? »
- a « La demande est forte, car 180 personnes aiment la lampe »
- b « La demande est inconnue tant que rien n'est fabriqué » (`produire-avant-d-etudier`)
- c « La demande est faible, car 10 personnes l'achèteraient » (clé)
- d « La demande est de 5 000 lampes, comme la capacité » (`produire-avant-d-etudier`)

Explication : « La demande est ce que les clients veulent acheter, pas ce qu'ils trouvent beau : 10 personnes sur 200. La capacité de l'atelier ne dit
rien des clients, et la demande s'étudie avant de fabriquer. »

**M8. `03-revision` Q2 : le `verifie` des couffins, cinq fois.** Prix et coût unitaires sont côte à côte : on compare deux nombres. Donner le prix
de la commande entière. Énoncé : « Une couturière examine cinq commandes de tabliers. Coche toutes les ventes rentables. »
- a « Hôtel : 20 tabliers pour 250 D, coût de revient 12 D l'un » (12,500 D, clé)
- b « École : 30 tabliers pour 270 D, coût de revient 9 D l'un » (9 D)
- c « Clinique : 10 tabliers pour 160 D, coût de revient 17,200 D l'un » (16 D)
- d « Café : 40 tabliers pour 460 D, coût de revient 11 D l'un » (11,500 D, clé)
- e « Usine : 50 tabliers pour 400 D, coût de revient 8,300 D l'un » (8 D)

Clés a, d inchangées. Explication : « Prix d'un tablier = prix de la commande ÷ quantité. Hôtel : 12,500 D pour un coût de 12 D. Café : 11,500 D
pour 11 D. L'école paie 9 D, juste le coût : aucun bénéfice. La clinique (16 D) et l'usine (8 D) paient moins que le coût. »

**M9. `03-revision` Q3 : rejoue l'exemple de l'atelier Sami.** Même produit (des sacs), même gadget lumineux, et les énoncés nomment la réponse
(« exigé par les clients », « que nul n'attendait »). C'est aussi la seule clé la plus longue. Remplacer, QCM, d2 : « Un fabricant de réveils hésite
entre quatre projets. Lequel cherche à provoquer un besoin ? »
- a « Un réveil plus sonore, après des plaintes de clients »
- b « Un réveil à gros chiffres, réclamé par des personnes âgées »
- c « Un réveil qui sent le café, idée née à l'atelier » (clé)
- d « Un réveil silencieux, demandé dans plusieurs boutiques »

Explication : « Personne n'a demandé un réveil parfumé : le fabricant espère créer cette envie. Les plaintes et les demandes montrent des besoins qui
existent déjà ; y répondre, c'est les satisfaire. »

**M10. `04-defi` Q4 : se résout en repérant les mots communs.** « Taille 6 ans », « boutons » et « lin » sont dans l'énoncé et dans les trois clés, jamais
dans les distracteurs ; aucun raisonnement, dans un défi. Remplacer, `multi`, d3 : « Une boutique de vêtements pour enfants retient un article à deux
conditions : le besoin est signalé par une information externe, et la vente est rentable. Coche tous les articles retenus. »
- a « Robe en 6 ans : demandes notées par ses vendeuses ; prix 35 D, coût de revient 28 D »
- b « Veste en lin : mode annoncée par la presse du métier ; prix 48 D, coût de revient 41 D » (clé)
- c « Cape de pluie : succès vu chez un concurrent ; prix 30 D, coût de revient 31,500 D »
- d « Bonnet large : réclamations reçues en caisse ; prix 12 D, coût de revient 9 D »
- e « Pyjama doux : document d'un syndicat professionnel ; prix 26 D, coût de revient 22 D » (clé)

Explication : « La presse, le concurrent et le syndicat professionnel sont des sources externes ; les vendeuses et les réclamations sont internes. Parmi les
trois articles restants, la cape se vend sous son coût de revient. Il reste la veste (+7 D) et le pyjama (+4 D). »

## MINOR

1. `03-revision` Q5, l1 : même cas que quiz Q2 (aller vers de nouveaux clients d'une autre ville). Et « clients » relie l4 à r2 par le mot. Écrire l4
   « Reprendre sans discuter un pot mal fermé », puis r2 « Améliorer l'image de marque ».
2. `02-boss` Q3 : « coût de revient de 14 D, hors livraison » contredit la définition du cours (« jusqu'à sa vente ») et le ch. 14, où le transport au
   client entre dans le coût de revient. Écrire « Avant livraison, un pot de miel coûte 14 D à un apiculteur. »
3. `02-boss` Q5, c : « le débouché a déjà disparu » est absurde, les ventes montent. Mettre « Les retours augmentent, donc le pouvoir d'achat recule » et
   retirer l'étiquette.
4. `02-boss` Q6, c : affirmation écartée dès que b est cochée. Mettre « Le chiffre d'affaires a augmenté de 1 200 D » (400 × 3, réel : 80 D), et finir
   l'explication à « soit 800 D de plus. »
5. `03-revision` Q6 : calcul juste, mais la notion (comportement psychologique) n'est que dans l'explication. Tolérable en d2.
6. `01-pratique` Q6 : proche de `16`, quiz Q6 (même relation, autre inconnue). À garder ici ; à signaler à l'auteur du 16.
7. `etiquettes/15.json` : `information-interne-externe` n'est posée nulle part (aucun `multi` du sujet ne porte d'étiquette). La retirer, ou écrire un QCM.
8. `cours.md`, `verifie` du tailleur : il donne en modèle un artisan qui attend la commande, alors que la section suivante dit « L'entreprise n'attend
   pas les commandes ». Écrire « Un tailleur demande aux boutiques quelles vestes elles prendront, puis il coud. »
9. `cours.md` : « syndicats professionnels » n'est pas expliqué. Ajouter « (groupements d'entreprises d'un même métier) ».
10. `resume.md`, « Calculs utiles » : manque « Bénéfice total = bénéfice unitaire × quantité vendue », employé dans 5 questions.

## Après correction

Refaire `extraire.py 15-objectifs-fonction-commerciale --mesure` : aucune clé proposée n'est la plus longue de sa question, et les positions restent a 3, b 4,
c 3, d 3. Part de marché : 3 questions
(quiz Q5, révision Q4, défi Q5). Relancer `content:check` et `qa:strict`.

## Revérification (2026-12-26, même auditeur)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 3 retouches MINOR conseillées, non bloquantes.

- **M1 à M10 : appliqués.** MINOR 1 à 4 et 7 à 10 : appliqués. MINOR 5 et 6 : laissés tels quels, accepté.
- **Questions réécrites refaites depuis les énoncés, calculs par script** : quiz Q2 b ; boss Q2 0,750 D, Q3 b, Q4 3 700 D, Q5 d, Q6 b-d-e ; révision Q1 c,
  Q2 a-d, Q3 c, Q5 (4 paires) ; défi Q2 600 D, Q4 b-e, Q5 b. Toutes conformes aux clés ; explications justes, étiquettes cohérentes.
  (Je connaissais ces clés pour les avoir proposées : la preuve est le recalcul, pas l'aveugle.)
- **Relation inverse de la part de marché** : juste. La part est écrite en décimal (0,12) avant les deux formules ; 200 000 × 0,12 = 24 000 ; révision Q4
  s'y résout (54 000 ÷ 0,18 = 300 000). Nouvel exemple Hedi juste (40 + 10 = 50 D).
- **Mesures** : clé la plus longue 0/13, la plus courte 4/13, positions a 3, b 4, c 3, d 3. `content:check` passe ; `qa:strict` ne sort que « not declared »
  et « not echoed » ; `figures:check` ne signale rien. Ch. 16 relu dans son état du jour : aucun doublon avec les questions réécrites.

Retouches conseillées :

1. `02-boss` Q4 : « Combien de D aurait-elle économisés en tout » peut se lire sans déduire l'étude (4 200 D). Remplacer la dernière phrase par : « De combien
   de D ses dépenses totales auraient-elles baissé, étude comprise ? » Clé 3700 et explication inchangées.
2. `04-defi` Q2 : dire que le bénéfice par bouteille ne change pas. « mais seulement 7 000 bouteilles, car des clients sont passés au pot » devient « mais
   seulement 7 000 bouteilles, au même bénéfice par bouteille, car des clients sont passés au pot ». Clé inchangée.
3. `cours.md`, exemple de la laiterie, point 4 : le marché passe de 3 000 000 à 200 000 bouteilles sans le dire. « En sens inverse : avec 12 % » devient « En sens
   inverse, pour une autre marque : avec 12 % ».
