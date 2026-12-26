# AUDIT-06 : `06-achats-du-besoin-a-la-commande`

Auditeur en contexte vierge, 2026-12-26. Chapitre non modifié. 30 questions re-résolues à l'aveugle avant lecture des clés
(12 QCM, 9 `numeric`, 6 `multi`, 2 `matching`, 1 `ordering`). **30 clés sur 30 confirmées. 0 BLOCKER, 13 MAJOR, 12 MINOR.**

## Contrôles

- Questions chiffrées : la consigne en annonce 10, le chapitre compte 9 `numeric` (3 ; 3 ; 8 ; 295 ; 384 ; 6 ; 19 056 ; 5 ; 2) et un QCM de
  calcul, défi Q5. Tout est refait par script et juste. Aucun résultat ne demande d'arrondi. Données complètes, une seule lecture (réserve : m3).
- Cours recalculé : 82 / 78 / 60 ; 82 contre 83 ; 4 250,400 ; 4 210,880 ; 39,520 ; 1 950 ; 5 070 et 70 ; 140,000. Justes.
- Clé strictement la plus longue : 0/12 ; la plus courte : 3/12 ; positions a 3, b 3, c 3, d 3.
- Deux figures rendues en image et regardées : flèches justes, rien de superposé, aucun texte au bord, conformes au texte.
- Fidélité à `parts/05.md` : vocabulaire et documents conformes, rien de ⛔, aucune erreur imprimée recopiée. Manque : m1.
- `content:check`, `content:figures:check` : rien. `content:qa:strict` : seulement « not declared » (attendu avant fusion).
- Doublons : un avec le chapitre 05 (M7) ; aucun avec 01 à 04, 07 et le Bac. Le plus proche au Bac est `10-quantites-a-fabriquer`,
  examen 2019 ex. 5 (exigence, puis coût, puis écart) : il ressemble à l'exemple du § 6, pas à une question.

Défaut dominant : la question qui récite une liste, un tableau ou la figure du cours, ou qui rejoue un exemple (M1 à M6, M8, M10).

## MAJOR

**M1. `quiz.json` Q4 (`ordering`) récite les quatre étapes** du § 4 (liste numérotée, reprise par le `::: retenir`).
Remplacer par un QCM, d2 : « Une clinique de Monastir veut des blouses. Le 2 mars, elle prépare un dossier avec cahier des charges et
quantités. Le 4, elle l'envoie aux 25 ateliers de l'annuaire, sans tri. Le 20, elle note les 25 réponses dans une grille ; 19 viennent
d'ateliers trop petits. Quelle étape a-t-elle sautée ? »
a « Présélectionner les ateliers » (clé) ; b « Préparer le dossier d'appel d'offres » ; c « Envoyer le dossier aux ateliers » ;
d « Comparer les offres dans une grille ».

**M2. `01-pratique.json` Q4 récite la liste des synonymes** de la définition du § 4.
Remplacer (`multi`, d1) : « Une société d'autocars envoie cinq messages. Lesquels sont des appels d'offres ? »
a « À quatre selliers : indiquez-nous votre prix et votre délai pour 60 sièges » ; b « À un sellier : livrez-nous 60 sièges à 95 D le
4 mai, bon signé » ; c « À trois vitriers : remettez-nous vos meilleures conditions pour 12 pare-brise » ; d « Au service achats :
l'atelier a besoin de 20 phares pour lundi » ; e « À cinq peintres : envoyez-nous votre devis pour 5 cars avant le 8 juin ».
Correct : a, c, e.

**M3. `01-pratique.json` Q5 récite la définition de la négociation** (« répond intégralement au besoin »), et la clé est seule à reprendre
le mot « besoin ». Remplacer (QCM, d1) : « Une tannerie a reçu une offre de produits chimiques qui respecte tout son cahier des charges. Elle
rencontre le vendeur pour négocier. Quel sujet reste à discuter ? » a « Le délai de paiement » (clé) ; b « La pureté des produits » ;
c « La norme à respecter » ; d « Le dosage des acides ». Retirer l'étiquette de b ; `prix-seul-critere` se replace en M11.

**M4. `02-boss.json` Q2 rejoue l'exemple « Noter les trois offres de papier »** : barème, notes, coefficients, totaux, mêmes étapes.
Inverser l'inconnue (`numeric`, d3, unité « mois ») : « Une usine note ses offres : prix coefficient 8, délai 5, garantie 7. Barème de la
garantie : 6 mois = 1 point, 12 mois = 3, 18 mois = 4, 24 mois = 5. L'offre L totalise 84 points. L'offre K a 5 au prix et 3 au délai.
Parmi les durées du barème, quelle garantie minimale K doit-elle proposer pour dépasser L ? » Réponse : **24**. Explication : K a déjà
5×8 + 3×5 = 55 ; avec 18 mois, 55 + 28 = 83, c'est trop peu ; avec 24 mois, 55 + 35 = 90.

**M5. `03-revision.json` Q5 récite la figure de la liasse** (« Comptabilité : vérifier la facture » devient « La facture arrive et il faut
la vérifier »). Remplacer (`multi`, d2) : « La société Atlas n'établit que trois exemplaires de sa commande de cartons : deux pour le
fournisseur, un pour le carnet à souche. Quelles difficultés peut-elle rencontrer ? » a « Le magasin ne sait pas combien de cartons
attendre » ; b « La comptabilité n'a pas de commande à comparer à la facture » ; c « Le fournisseur ne sait pas ce qu'il doit livrer » ;
d « Le service achats ne garde aucune trace de la commande ». Correct : a, b.

**M6. `03-revision.json` Q6 récite une phrase du § 7** (« déduite du net à payer lors de la facturation ») ; deux distracteurs sont
absurdes (« remise sur l'appel d'offres », « versée au transporteur »). Remplacer (`numeric`, d2, unité « D ») : « Une boulangerie commande
deux fours. Son contrat prévoit une pénalité fixe de 150 D par livraison en retard (donnée de l'exercice). Le premier four arrive à la date
convenue : net à payer 3 200 D. Le second arrive en retard : net à payer 2 900 D avant pénalité. Combien paie-t-elle en tout ? »
Réponse : **5 950**. Le montant est donné : la formule de la pénalité reste hors programme.

**M7. `03-revision.json` Q4 fait doublon** avec `05-objectifs-approvisionnement/04-defi.json` Q2 (passer d'un fournisseur unique à
plusieurs, mêmes effets à cocher ; voir aussi 05 pratique Q3) et récite le tableau du § 3. Or les critères du choix définitif, dans « À
retenir », n'ont aucune question. Remplacer (`multi`, d2) : « Dans la grille d'une confiserie, deux offres du même sucre ont 78 et 77
points. Qu'est-ce qui peut encore orienter son choix définitif ? » a « L'une des raffineries est dans sa région » ; b « L'un des vendeurs
est aussi son client depuis dix ans » ; c « L'une des réponses est arrivée le matin » ; d « L'un des vendeurs baisse son prix en
négociant » ; e « L'une des offres est écrite sur deux pages ». Correct : a, b, d.

**M8. Même piège trois fois : le seuil de remise n'est jamais atteint** (`03-revision.json` Q2, `02-boss.json` Q4, `04-defi.json` Q5), et
révision Q2 refait l'offre T du boss avec d'autres nombres. L'élève apprend « ignore la remise à seuil ».
Révision Q2, changer l'inconnue (`numeric`, d2, unité « bidons ») : « Un fournisseur vend des bidons à 48 D l'un, hors taxe. Il accorde une
remise de 10 % si le montant brut dépasse 20 000 D. Combien de bidons faut-il commander au minimum pour obtenir la remise ? » Réponse :
**417** (416 × 48 = 19 968 ; 417 × 48 = 20 016).

**M9. `04-defi.json` Q1 (d2) : deux distracteurs faibles** (« n'a plus rien à lui procurer » est absolu et contredit par l'option sur la
farine), et la question est l'exemple des roues lu à l'envers. Trop facile pour ouvrir un défi.
Remplacer (`numeric`, d2, unité « m² ») : « Un hôtel compare deux offres de carreaux, au même niveau de qualité, hors taxe. Offre A : 30 D
le m², franco domicile. Offre B : 27,500 D le m², départ usine ; l'hôtel louerait un camion à 400 D, quelle que soit la quantité. À partir
de quel nombre entier de m² l'offre B coûte-t-elle moins cher que l'offre A ? » Réponse : **161** (à 160 m², 4 800 D des deux côtés).

**M10. `04-defi.json` Q2 (d2) récite « quand, en quelle quantité et par qui »** ; les trois autres options n'ont aucun lien avec l'énoncé.
Remplacer (`multi`, d3) : « Le 4 juin, une clinique envoie une demande de prix à trois ateliers. Le 12, l'atelier Lina propose 40 blouses à
30 D, livrées en 10 jours. Le 14, la clinique remplit et signe l'imprimé à l'en-tête de Lina, aux mêmes conditions. Le 16, Lina en renvoie un
exemplaire signé. Quelles affirmations sont justes ? » a « Le 13, la clinique n'a encore rien commandé » ; b « L'imprimé du 14 est un
bulletin de commande » ; c « Le 15, seul l'atelier Lina est engagé » ; d « Le 17, chacun des deux est engagé » ; e « Le 5, la clinique doit
acheter à chaque atelier ». Correct : a, b, d. La placer après les questions d2.

**M11. `04-defi.json` Q5 : le piège du délai ne sert à rien et l'étiquette de l'option « Ferjani » est fausse.** Sans écarter Ferjani, son
coût est 20 377,200 D, déjà plus cher que Nabli (20 309,600 D) : ignorer l'exigence ne mène pas à cette option.
Corriger : Ferjani à **85 D** au lieu de 86 D (coût 20 142,000 D, sous Nabli). La clé reste Nabli. Compléter l'explication : « Ferjani
coûterait 20 142 D, mais il livre en 12 jours. » Sur l'option « Mejri » (84 D, le prix unitaire le plus bas), poser
`gestion.achats.prix-seul-critere`.

**M12. `04-defi.json` Q6 demande un taux d'escompte inversé que le cours ne montre pas** (leçon 12). Garder la question ; ajouter au § 6,
avant le `::: piege`, un second exemple :
« `::: exemple Retrouver un taux d'escompte` / 1. Une offre a un net commercial de 5 000 D et un net financier de 4 850 D. / 2. L'escompte
vaut 5 000 − 4 850 = 150 D. / 3. Il se calcule sur le net commercial : 150 ÷ 5 000 = 3 %. / `:::` »

**M13. `04-defi.json` Q3, option b défendable.** Le § 2 exige de préciser « la matière et la taille » ; « chaise de bureau à roulettes, tissu
noir » n'a ni taille ni modèle, donc un élève attentif peut cocher « La désignation ne permet pas de reconnaître l'article ».
Corriger l'énoncé : « désignation « chaise de bureau à roulettes, modèle K-20, tissu noir, assise de 45 cm » ».

## MINOR

- **m1. `cours.md` § 3 et § 5, encadré « À retenir » incomplet** : manquent la négociation avec les fournisseurs actuels, l'appel d'offres
  pour les marchés importants, la liste des techniques. Ajouter au § 3, avant la grille : « L'acheteur peut garder ses fournisseurs actuels
  et négocier de meilleures conditions. Pour un marché important, il peut lancer un appel d'offres. » Et au § 5, après « outil d'aide à la
  décision » : « Il existe d'autres techniques : le tableau de comparaison, la notation et l'analyse financière des fournisseurs. »
- **m2. `cours.md` § 6** : « Le port est le prix du transport payé par l'acheteur » contredit « port payé » au § 7. Écrire : « Le **port**
  est le prix du transport ; on l'ajoute quand il est à la charge de l'acheteur. »
- **m3. `02-boss.json` Q4** : ni la base ni la grandeur ne sont dites. Écrire « Prix hors taxe » et finir par « Quel est l'écart entre les
  deux coûts H.T.V.A, en D ? »
- **m4. `cours.md` § 5, piège** : l'ordre des notes 3, 5, 5 n'est pas dit. Écrire « les notes 3, 5 et 5 (prix, délai, qualité) ».
- **m5. `02-boss.json` Q3** : sans l'exigence, quatre fournisseurs sont à égalité à 3 points ; l'erreur ne mène à aucune option précise.
  Passer à 5 critères (ajouter « délai ») : Nord 1,1,1,0,1 ; Sud 0,1,1,1,1 ; Est 1,0,1,1,0 ; Ouest 1,0,0,1,0 ; Centre 1,1,0,1,1.
  La clé reste « Nord, Est et Centre » (4, 3, 4) ; l'erreur donne « Nord, Sud et Centre ». Retirer l'étiquette de b ; refaire
  l'explication (Sud écarté malgré ses 4 points, Ouest 2).
- **m6. `02-boss.json` Q1** : « des volumes très différents » donne la réponse. Écrire « Les offres reçues ne sont pas comparables. »
- **m7. `02-boss.json` Q5** : « Seul le responsable des achats de l'atelier a signé » élimine l'option e. Écrire « En bas, une signature :
  celle du responsable des achats de l'atelier. La case « Signature du fournisseur » est vide. »
- **m8. `quiz.json` Q2** : l'énoncé reprend les colonnes du modèle et la mention « Service demandeur », presque le nom du document. Écrire :
  « Le chef de la cantine d'une usine écrit : 30 plateaux, pour le 8 mai, à livrer en cuisine. Il remet la feuille à ses collègues chargés
  des achats. Quel document a-t-il rempli ? »
- **m9. `quiz.json` Q5** : retirer l'étiquette `transport-mauvais-payeur` de « Départ usine » (là aussi le client paie). L'erreur est de croire
  qu'il transporte lui-même.
- **m10. `quiz.json` Q6** : « Le transporteur seul » est absurde (aucun transporteur dans le cas). Mettre « Personne pour l'instant », et
  retirer l'étiquette de b, qui ne décrit pas cette erreur.
- **m11. Rédaction** : `quiz.json` Q3, unité « fournisseurs » pour des « transporteurs » (mettre « transporteurs ») ; `01-pratique.json` Q1,
  « Le service commande » est ambigu (« Le service achats commande »).
- **m12. `01-pratique.json` Q1 est proche de l'exemple de la menuiserie** (étape « Désignation »). Acceptable en d1 ; ne pas ajouter d'autre
  question sur ce point.

## Après correction

Les corrections M1, M3, M5, M6, M10 changent des types : re-mesurer la clé la plus longue et les positions (`extraire.py --mesure`), et
relancer les gates. Ordre des difficultés à garder croissant dans chaque fichier.

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR restant. Les 30 questions relues ; les questions remplacées ou modifiées re-résolues avant
lecture des clés, calculs refaits par un nouveau script : toutes les clés confirmées.

- **M1 à M13 : appliqués et justes.** Résultats : boss Q2 = 24 mois ; révision Q2 = 417 ; révision Q6 = 5 950 ; défi Q1 = 161 ; boss Q4 = 295.
  Défi Q5 : Nabli 20 309,600, Ferjani 20 142,000, Gharbi 20 797,600 : la clé reste Nabli et l'étiquette de Ferjani est maintenant vraie.
  L'exemple du taux d'escompte (3 %) est juste et utilise d'autres nombres que défi Q6.
- **m1 à m11 : appliqués.** Boss Q3 : clé Nord, Est, Centre ; l'exigence ignorée mène bien à la seule option Nord, Sud, Centre. m12 laissé :
  accepté, comme prévu.
- **Écart 1, révision Q4** : correct. Les clés a, b, d correspondent aux critères du § 5 et à la négociation. L'option c (vendeur écarté pour
  son délai) est fausse par la règle des exigences, l'option e par « outil d'aide à la décision ». Meilleurs distracteurs que ceux proposés.
- **Écart 2, défi Q2** : correct. « Le retour du 16 tient lieu d'accusé de réception » est enseigné au § 8 ; la facture est un distracteur
  plausible et faux. Une seule lecture.
- **Mesures** : 11 QCM, clé la plus longue 0/11, la plus courte 4/11, positions a 3, b 3, c 2, d 3. 19 questions hors QCM. Difficultés
  croissantes dans chaque fichier.
- **Gates** : `content:check` et `content:figures:check` sans remarque ; `content:tranche` vert ; `content:qa:strict` seulement « not
  declared », qui doit disparaître à la fusion des étiquettes.

Cosmétique, non bloquant : révision Q6, explication, « 5 950, soit 5950 D » : écrire « 5 950 D ».
