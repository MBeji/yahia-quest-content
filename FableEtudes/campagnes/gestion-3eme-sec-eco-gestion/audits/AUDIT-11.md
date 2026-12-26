# Audit du chapitre 11 : `11-preparation-de-la-production`

2026-12-26, auditeur en contexte vierge. **Verdict : 0 BLOCKER, 6 MAJOR, 13 MINOR. Livrable après correction des MAJOR.**
Les 30 questions ont été résolues avant lecture des clés, les calculs refaits par script : **30 clés sur 30 confirmées**, explications justes.

## MAJOR

**M1. Les 5 `multi` du chapitre ont leurs bonnes réponses en tête de liste** (quiz Q5 a b c ; pratique Q2 a b ; boss Q5 a b c ; révision Q2
a b c d ; défi Q2 a b c). Le moteur mélange les options des QCM, pas celles des `multi` (`question-input.tsx`, l. 68) : cocher les premières cases
suffit. Réordonner, en renommant les ids `a`, `b`, `c`… dans le nouvel ordre :
- quiz Q5 : emporte-pièce ; dessiner la forme ; piqueuse ; équipe de Sami ; 4 minutes. Clé `a, c, e`.
- pratique Q2 : perceuse ; charnières ; affiche ; fond en panneau ; reporter à jeudi. Clé `b, d`.
- boss Q5 : manque 40 taquets ; bon des montants exact ; 24 étagères ; trois bons suffisent ; manque 30 tablettes. Clé `b, c, e`.
- révision Q2 : nomenclature ; facture ; gamme ; coût de revient ; fiche suiveuse du lot livré ; bons de matière. Clé `a, c, d, f`.
- défi Q2 : réglé par M5.

**M2. `cours.md`, § gamme : le tableau et la figure se contredisent.** La gamme de la poignée donne 6 min pour mouler et 1 min pour contrôler, par
pièce ; la figure « lot de poignées » donne 12 min et 3 min, soit 2 pièces d'un côté et 3 de l'autre ; l'ébarbage y manque.
Correction : la figure porte sur un autre produit.
- Phrase d'avant : « Le bureau des méthodes peut aussi dessiner le **déroulement** du travail, une forme par activité. Voici celui d'un autre
  produit de la fonderie, un lot d'anneaux. »
- Légende : `::: figure Déroulement d'un lot d'anneaux : une forme par type d'activité`.

**M3. `02-boss` Q2 : rejoue l'exemple « Deux commandes pour un seul four »** (même four, même départ au jour 1, une commande de plus). Trier par date
de livraison suffit. Remplacer (`ordering`, d3) :
- Énoncé : « Une seule presse doit faire trois commandes, l'une après l'autre, à partir du début du jour 1. Une commande commencée n'est jamais
  interrompue. G dure 2 jours, pour la fin du jour 8 ; sa matière est là. E dure 3 jours, pour la fin du jour 7 ; sa matière est là. F dure 2 jours,
  pour la fin du jour 4, mais sa matière n'arrive qu'au début du jour 3. Range les commandes pour que les trois dates soient tenues. »
- Options : a « Commande E », b « Commande F », c « Commande G ». Clé `c, b, a`.
- Explication : « F ne peut occuper que les jours 3 et 4. Avant elle, il reste 2 jours : seule G y tient. E suit, des jours 5 à 7. Commencer par F
  laisse la presse vide 2 jours, et la dernière commande finit au jour 9, en retard. »
- Vérifié par énumération : un seul des 6 ordres convient ; le tri par date de livraison (F, E, G) échoue.

**M4. `01-pratique` Q6 : l'imprimé redonne la définition du cours** (« une opération précise : quel poste, quel lot, quand » ; imprimé : poste 4,
lot 22, 5 mai). Récitation, notée d2. Remplacer (`mcq`, d2, clé `d`) :
- Énoncé : « Pour un lot de 60 portes, un chef d'atelier veut réunir quatre documents : la nomenclature, la gamme, le bon de matière et le bon de
  travail. Il trouve trois papiers. Papier 1 : « Panneau P-1 : 1 par porte. Charnière P-2 : 3 par porte. » Papier 2 : « 1. Percer : perceuse, mèche
  de 8, 4 min par porte. 2. Visser : visseuse, embout plat, 3 min par porte. » Papier 3 : « Lot 22 : remettre 60 panneaux et 180 charnières. » Quel
  document manque ? »
- Options : « La nomenclature », « La gamme », « Le bon de matière », « Le bon de travail » ; garder l'étiquette actuelle sur a, b et c.
- Explication : « Le papier 1 liste les pièces d'une porte : nomenclature. Le papier 2 décrit les opérations : gamme. Le papier 3 fait sortir des
  pièces du magasin : bon de matière. Aucun papier n'ordonne le travail à un poste : il manque le bon de travail. »

**M5. `04-defi` Q2 : quatre comparaisons directes, sans calcul, notées d3** (leçon 18). Remplacer (`multi`, d3) :
- Énoncé : « Le cahier des charges d'un tabouret pliant exige : poids de 1,2 kg au plus, charge supportée de 80 kg au moins, pliage en 5 secondes au
  plus, coût de revient de 30 D au plus (données de l'exercice). Le prototype suit cette nomenclature.\n\n| Pièce | Quantité | Poids d'une pièce |\n|
  ----- | -------- | ----------------- |\n| Assise | 1 | 0,480 kg |\n| Pied | 4 | 0,160 kg |\n| Traverse | 2 | 0,060 kg |\n\nAux essais, il supporte
  95 kg et se plie en 4 secondes. Son coût est évalué à 29,500 D. Coche tous les jugements exacts. »
- Options inchangées (poids, charge, pliage, coût, projet arrêté sans retouche). Clé `b, c, d`.
- Explication : « Poids : 0,480 + 4 × 0,160 + 2 × 0,060 = 1,240 kg, au-dessus de 1,2 kg. Charge, pliage et coût respectent leur limite. Une exigence
  manque : il faut retoucher le projet avant de l'arrêter. »
- Vérifié : oublier les quantités donne 0,700 kg, donc l'erreur mène bien à cocher le poids.

**M6. `04-defi` Q3 : l'énoncé élimine lui-même deux options** (« sans rien changer au produit ni aux fournisseurs » contre « remplacer le plastique »
et « un vendeur moins cher »), et avancer une date ne baisse aucun coût. Rien à analyser pour un d3. Remplacer (`mcq`, d3, clé `c`) :
- Énoncé : « Un capuchon de stylo se fabrique par lots de 2 000. Réglage : 60 min par lot. Ensuite, chaque moulage dure 0,5 min et donne 2 capuchons.
  Pour payer moins d'heures de machine, le bureau des méthodes étudie quatre propositions, une seule à la fois. Laquelle donne le temps total le plus
  court pour 2 000 capuchons ? »
- a « Un réglage plus simple, réduit à 30 min pour le lot » (530) ; b « Un moulage plus rapide, réduit à 0,45 min » (510) ; c « Un moule de
  4 capuchons, avec un moulage de 0,8 min » (460) ; d « Deux lots de 1 000, avec un moulage réduit à 0,4 min » (520).
- Étiquette `gestion.preparation.temps-mal-compte` sur d (un seul réglage compté donne 460, à égalité avec la clé : c'est l'erreur attendue).
- Explication : « Aujourd'hui : 60 + 1 000 × 0,5 = 560 min. Réglage réduit : 530. Moulage à 0,45 min : 510. Moule de 4 : 60 + 500 × 0,8 = 460. Deux
  lots : 2 × 60 + 1 000 × 0,4 = 520, car chaque lot demande son réglage. »

## MINOR

1. `cours.md`, § gamme, exemple : « 10 ÷ 30, soit environ un tiers » : c'est exactement un tiers. Supprimer « environ ».
2. `cours.md`, tableau de la gamme : le titre occupe la ligne d'en-tête, avec trois cases vides. Mettre « Gamme de la poignée (matière : aluminium) : »
   en phrase au-dessus, et « Opération, Machine, Outil, Temps par pièce » en en-tête.
3. `cours.md`, § méthodes et § ordonnancement : les étapes sont « dans l'ordre » aux méthodes, et l'ordonnancement répond à « dans quel ordre ».
   Ajouter au § ordonnancement : « Les méthodes fixent l'ordre des opérations sur une pièce ; l'ordonnancement fixe l'ordre des travaux dans
   l'atelier. » Cela protège aussi révision Q1 (« ni par quoi commencer »). Ne pas l'attribuer au manuel, qui se contredit.
4. `cours.md`, § lancement : bon de travail, bon de matière et fiche suiveuse sont nommés mais non définis par le manuel. Annoncer l'usage (leçon 20) :
   « … remet à l'atelier les documents de travail, au sens usuel : ».
5. `cours.md`, § cahier des charges : point de « À retenir » absent. Écrire « La **nomenclature** décompose le produit en éléments simples : c'est la
   liste des pièces qui le composent, avec leur code. »
6. `02-boss` Q6 : « Le prototype essayé » ne dit pas que les essais sont bons. Écrire « Le prototype, qui a réussi ses essais, porte 3 charnières ».
   Clé strictement la plus longue : écrire « La nomenclature, par les études », « La gamme, par les méthodes ».
7. `04-defi` Q6 : « Que peut programmer le lancement » : dans le cours, programmer revient à l'ordonnancement. Écrire « Combien de chaises peut-on
   lancer au montage demain ? ».
8. `03-revision` Q3 : l'énoncé donne trois étapes dans l'ordre. Écrire « Un cadre photo se monte par l'arrière, une fois ses baguettes collées. La
   photo se trouve entre la vitre et le fond en carton, qui ferme l'arrière. Remets les opérations dans l'ordre. » Clé inchangée.
9. `03-revision` Q5 : « Seules les opérations transforment le produit » donne la règle à appliquer (leçon 3). Supprimer la phrase, elle est au cours.
10. `01-pratique` Q2 : les options « jeudi » et « affiche » sont faciles ; acceptable en d1.
11. `cours.md`, figure du déroulement : petits blancs de part et d'autre de la flèche « Transport ». Faire finir le trait à 171 et repartir à 179.
12. `resume.md` : ajouter la **cadence** (quantité à produire par unité de temps), utilisée dans la règle des machines.
13. Pièges « concevoir et fabriquer » et « prototype à vendre » sans distracteur étiqueté (leçon 7). À faire si une question s'y prête.

## Points demandés

- **Temps** : réalisation = réglage + fabrication est annoncé comme une convention (« On convient ici »), non attribué au manuel, cohérent avec sa
  liste (p. 163). Les questions redisent le réglage et le temps par pièce : une seule lecture.
- **Plan de production** : le cours et le résumé le donnent à l'ordonnancement (document n° 2, p. 205 ; la Synthèse, p. 167, dit les méthodes).
  Aucune question n'en dépend. Gardé.
- **« Enchaînement des tâches »** : expression absente du chapitre ; aucune question ne porte sur qui le définit.
- **Nomenclature et besoins** : 4 × 25, 2 × 25, quiz Q3 (4 roues), boss Q5 (60, 150, 600 ; 24 étagères) justes.
- **Pratique Q6** : récitation, voir M4. **Quiz Q2** : gardé ; l'élève part de la question d'un client, pas de la définition, et c'est un d1 de quiz.
- **4 figures** (2 au cours, révision Q5, défi Q4), rendues en image : lisibles, aucun texte coupé ni superposé, clé non révélée. Voir M2 et MINOR 11.

## Examiné et gardé

- **Voisins** : chapitres 06, 07, 09, 10, 12, 13 et Bac 03, 10, 11, 12 (énoncés, par mots clés ou en liste ; ceux des chapitres 10, 12 et 13 lus) :
  aucun doublon. Quiz Q3 est proche des tabourets du chapitre 10 (quiz), mais l'inconnue change (une ligne illisible et un total).
- **Fidélité** : « À retenir » et Synthèse couverts, sauf MINOR 5 ; ni Gantt, ni PERT, ni contrat de phase, ni calcul de coût de revient ; aucune coquille
  du manuel recopiée ; rien n'est attribué au manuel à tort.
- **Forme** : clé la plus longue 1/12 (8 %), la plus courte 1/12 ; positions a 3, b 2, c 3, d 4.
- **Gates** : `content:check`, `content:qa:strict` et `content:figures:check`, sorties filtrées sur ce chapitre : seulement
  les « not declared » attendus avant la fusion de `etiquettes/11.json`. `content:tranche` vert.
- Les remplacements M3, M5 et M6 ont été vérifiés par script.

## Revérification

2026-12-26, après correction par l'auteur ; relu dans les fichiers, chapitre non modifié par l'auditeur. **Verdict : LIVRABLE**, sans retouche.

- **MAJOR** : M1 à M6 corrigés. Clés des `multi` : a c e ; b d ; b c e ; a c d f ; b c d.
- **MINOR** : 1 à 9, 11 et 12 corrigés ; 10 et 13 non appliqués, acceptés.
- **Questions remplacées, résolues avant lecture des clés** (calculs par script) : pratique Q6 d ; boss Q2 G, F, E (seul ordre valable sur 6) ; défi Q2
  b c d (1,240 kg) ; défi Q3 c. 4 clés sur 4 confirmées, explications justes. Les énoncés retouchés (boss Q6, révision Q3 et Q5, défi Q6) gardent
  leur clé.
- **Écart de M6 accepté, et meilleur que ma proposition** : à 0,38 min, l'option d vaut 500 min, et 440 si l'on ne compte qu'un réglage. L'erreur passe
  donc sous la clé (460) et mène à d ; avec 0,4 min, elle donnait une égalité.
- **Six énoncés en lignes « • »** : défaut que mon premier passage n'avait pas vu. Quiz Q3, pratique Q3, boss Q4, boss Q5 et défi Q6 comparés à leur
  ancien tableau, défi Q2 au texte de M5 : toutes les données y sont. Dans le code du moteur (`svg-figure.tsx`, `renderLines`), chaque ligne
  devient un bloc : la liste s'affiche ligne par ligne. Aucune barre `|` ne reste dans les énoncés.
- **Figure de la gamme**, rendue en image : trait continu jusqu'à la flèche « Transport », rien ne se touche ; elle porte sur un lot d'anneaux et ne
  contredit plus le tableau de la poignée, dont l'en-tête est réparé.
- **Forme** : clé la plus longue 0/12, la plus courte 1/12 ; positions a 3, b 2, c 3, d 4.
- **Gates** : `content:check` et `content:figures:check` sans autre remarque sur ce chapitre que les étiquettes ; `content:tranche` vert.
  `content:qa:strict` sort en erreur, uniquement pour des étiquettes « not declared » : fusionner `etiquettes/11.json` avant de livrer.
