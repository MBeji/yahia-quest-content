# AUDIT-08 : `08-enregistrement-des-achats-et-des-ventes`

Auditeur en contexte vierge, 2026-12-26. Chapitre non modifié. 30 questions résolues avant lecture des clés (7 QCM, 16 `numeric`,
5 `multi`, 2 `matching`). **30 clés sur 30 confirmées. 0 BLOCKER, 6 MAJOR, 9 MINOR.**

## Contrôles

- **16 `numeric` et 19 écritures** (cours et questions) refaits par script : résultats justes, débits = crédits partout.
- **Comptes** : numéros et intitulés conformes à la nomenclature p. 114. 4367 employé partout (jamais « 3467 ») ; 607 = « Achats de
  marchandises », sans le libellé contaminé. 532 et 54 : annoncés, conformes aux p. 277 et 324.
- **Écritures déduites** (retour, rabais 609/709, consignation, déconsignation, avances) : justes au regard du système comptable des entreprises
  et cohérentes avec les exercices 14, 16, 17 et 18 de la source (avoir AV 13 : 401 / 4096 ; avance : 4091 / 532 ; avoir n° 149 : 709, 4367 / 411).
  Aucune n'est attribuée au manuel.
- **TVA** : aucune sur les emballages consignés ni sur l'avance, comme dans la source ; après escompte, base = net financier des deux côtés ;
  607 et 707 restent au net commercial. Juste.
- **Point de vue** (client ou fournisseur) : dit ou déductible sans ambiguïté dans les 30 énoncés.
- Clé strictement la plus longue 0/7 ; la plus courte 1/7 ; positions a 1, b 2, c 2, d 2.
- Les 2 figures rendues en image : rien ne se superpose ni ne touche un bord, flèches et comptes justes.
- `content:check` et `content:figures:check` : rien sur ce chapitre. `content:qa:strict` : seules erreurs « not declared » (attendu avant
  fusion) ; les avertissements « not echoed » viennent de l'espace des milliers.
- Bornes : ni inventaire permanent écrit, ni variation de stock, ni compte pour le port refacturé (voir m1).

## MAJOR

**M1. `cours.md` § 1, situation et exemple « Les tables de l'hôtel » : l'achat d'un hôtel n'est pas un achat de marchandises.** Des tables
d'hôtel restent durablement : c'est une immobilisation (chapitre 04, et chapitre 02 : marchandise = « achetée pour être revendue en l'état »).
Or le § 1 conclut « un achat de marchandises s'inscrit donc […] 607 ». Remplacer l'acheteur : « Le magasin de meubles Dar Yasmine commande six
tables à un grossiste, pour les revendre. » Titre : « Les tables du magasin ». Étapes : « aucune écriture, ni au magasin ni chez le grossiste » ;
« le magasin écrit un achat, le grossiste écrit une vente ». Ajouter après la phrase sur le 607 : « Une **marchandise** est achetée pour être
revendue en l'état ; un bien gardé pour l'activité est une immobilisation, pas un 607. »

**M2. `cours.md` § 3 : l'« atelier de couture Lamis » vend des nappes au compte 707.** Un atelier vend ce qu'il fabrique : des produits finis, au
**701** selon la nomenclature du manuel. Remplacer partout par un négociant : « Le grossiste en linge Lamis facture des nappes à un magasin »,
« Comment le grossiste écrit-il… », exemple « La vente du grossiste Lamis ».

**M3. `01-pratique` Q3 : « le fabricant de jarres Ezzar » et 707.** Même erreur : un élève qui sait le chapitre 02 refuse le 707, alors qu'il est
dans la clé. De plus, cinq options sur six sont justes : un seul distracteur (leçon 5). Remplacer : « Le grossiste Ezzar facture à un client des
jarres achetées pour la revente : remise de 8 %, TVA 18 %, caisses consignées, ni escompte ni avance. Coche tous les comptes qu'Ezzar utilise
pour écrire cette facture. » Options : a « 411 Clients », b « 707 Ventes de marchandises », c « 4367 Etat, TCA collectées », d « 4196 Clients,
dettes pour emballages et matériel consignés », e « 709 Rabais, remises et ristournes accordés » (étiquette `remise-facture-enregistree`),
f « 4096 Fournisseurs, créances pour emballages et matériel à rendre » (étiquette `consignation-avance-mal-imputee`). Clés a, b, c, d.
Explication : « Vente : 411, 707, 4367, et 4196 pour les caisses. La remise de la facture ne s'écrit pas : pas de 709. Le 4096 est un compte
d'acheteur. »

**M4. `quiz.json` Q4 rejoue l'exemple « Les outils de Hached »** (607 = net commercial + port HT), et `02-boss` Q4 et Q6 refont le même calcul.
Faire trouver l'erreur, d2 : « Une papeterie de Bizerte achète à crédit : marchandises au net commercial 3 200 D (TVA 18 %), port 150 D HT (TVA
10 %), emballages consignés 90 D, sans escompte. Son apprenti débite le 607 de 3 455 D. De combien, en D, ce montant est-il trop élevé ? »
Clé `105`, unité `D`. Explication : « Le 607 reçoit 3 200 + 150 = 3 350 D. L'apprenti y a ajouté la TVA du port (15 D, au 4366) et les emballages
(90 D, au 4096) : 105 D de trop. »

**M5. Les comptes 609 et 709 ne sont testés nulle part**, alors qu'ils ont une ligne du tableau, un `retenir` et une ligne du résumé ; `quiz` Q6
et `04-defi` Q5 ne demandent que le 401 et le 4366. En face, `01-pratique` Q6 se répond avec deux phrases du § 7 (« on ne rature rien »,
« une erreur »). Remplacer `01-pratique` Q6, d2 : « Une droguerie a déjà enregistré une facture d'achat. Son fournisseur lui accorde ensuite un
rabais de 100 D HT (TVA 18 %) pour un retard, et envoie un avoir. Quelle écriture la droguerie passe-t-elle ? » Options :
a « Débit 401 : 118 ; crédit 609 : 100, 4366 : 18 » (**clé**),
b « Débit 401 : 118 ; crédit 709 : 100, 4367 : 18 » (`achat-vente-inverses`),
c « Débit 609 : 100, 4366 : 18 ; crédit 401 : 118 » (`avoir-dans-le-sens-de-la-facture`),
d « Débit 401 : 100 ; crédit 609 : 100 » (sans étiquette).
Explication : « Le rabais arrive après la facture : il va au 609 chez l'acheteur. La TVA déductible baisse de 18 D et la dette de 118 D. Le 709 et
le 4367 sont les comptes du vendeur. »

**M6. `cours.md` § 8, méthode : l'étape 3 donne un résultat faux dès qu'il y a des emballages ou une avance.** Diviser le 411 ou le 401 par
1,18 ne vaut que s'il ne contient que des marchandises. `quiz` Q5, `04-defi` Q1 et Q2 exigent de corriger d'abord ce montant ; remettre
l'avance n'est montré nulle part. Remplacer l'étape 3 : « Pars du 401 ou du 411 : retire les emballages consignés et le port avec sa TVA, remets
l'avance déduite. Il reste les marchandises TTC : divise par 1,18 si la TVA est de 18 %. » Ajouter un mini-exemple : « Un 401 de 1 030 D contient 50 D d'emballages, après déduction d'une avance de 200 D.
Marchandises TTC : 1 030 − 50 + 200 = 1 180. Hors taxes : 1 180 ÷ 1,18 = 1 000. » Adapter la puce « Lecture » de `resume.md` : « TTC des
marchandises ÷ 1,18, une fois les emballages retirés et l'avance remise ».

## MINOR

- **m1. `cours.md` § 5** : le port n'est vu que chez l'acheteur. Le dire, pour que l'élève ne cherche pas : « Chez le vendeur, le compte du port
  facturé n'est pas étudié ici. »
- **m2. `cours.md` § 7** : « Ils servent quand la réduction arrive après la facture » est trop large : la source admet aussi une réduction
  *financière* après facture, qui ne va pas au 609/709. Écrire « quand une réduction **commerciale** arrive après la facture de doit » ; même
  précision dans le tableau.
- **m3. `cours.md` § 1, `retenir`** : « On enregistre à partir de la facture » semble exclure l'avance, que `quiz` Q1 compte comme une écriture.
  Ajouter : « Un versement d'argent, comme une avance, s'enregistre aussi, avec sa propre pièce. »
- **m4. `quiz.json` Q5** : une limonaderie fabrique ce qu'elle vend, et l'explication dit « Marchandises TTC ». Écrire « Le grossiste en boissons
  Carthage ». Question proche de `07` `02-boss` Q5, mais l'entrée (TVA) diffère : à garder.
- **m5. `01-pratique` Q4** : la réponse 350 est un nombre de l'énoncé. Écrire : « Un hôtel a versé à une menuiserie 200 D d'avance pour une
  première commande, puis 350 D et 120 D pour une seconde. » Clé `470` ; explication : « Le 4191 avait reçu 670 D. La facture le débite de
  200 D. Il reste 470 D, pour la seconde commande. »
- **m6. `02-boss` Q3** : mêmes données que la terminale (`01-notions-comptables`, `02-boss` Q4 : brut 5 000, remise 10 %, 4 500, 810).
  Prendre un brut de 7 000 D : 607 débit 6 300 ; 4366 débit 1 134 (faux, juste : 1 111,320) ; 4096 crédit 100 (faux) ; 75 crédit 126 ;
  401 crédit 7 385,320. Explication : « 6 174 × 18 % = 1 111,320, et non 1 134 ».
- **m7. `03-revision` Q6** : mêmes nombres que l'exemple à rebours du chapitre 07 (1 112 D dont 50 D d'emballages). Prendre marchandises 1 100,
  TVA 198, caisses 70 ; l'employé crédite le 401 de 1 298 ; explication : « 1 100 + 198 + 70 = 1 368 D ». Options : 70 D au lieu de 50 D.
- **m8. `03-revision` Q1 et `02-boss` Q1** demandent la même inconnue (total d'une colonne), et Q1 suit l'exemple « café Rihab ». Changer de camp
  dans Q1 : même facture, puis « Quel montant, en D, le fournisseur de Ksouri débite-t-il à son compte 411 Clients ? » Clé `2478` ;
  explication : « 2 600 + 468 + 100 + 10 = 3 178 D, moins l'avance de 700 D : 2 478 D. »
- **m9. Intitulés abrégés** : `02-boss` Q3 « 4096 Emballages à rendre », `03-revision` Q2 et Q4. Reprendre l'intitulé entier du cours.
  `quiz` Q3 est une lecture directe du `retenir` du § « escompte » : difficulté 1.

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR ; 6 MINOR de langue ou de formulation, à poser avant le merge (aucune clé touchée).

- **MAJOR M1 à M6 : résolus.** Marchandise distinguée de l'immobilisation ; Lamis et Ezzar négociants ; `01-pratique` Q3 à quatre clés et deux
  distracteurs ; `quiz` Q4 en recherche d'erreur ; 609 testé ; méthode à rebours juste, avec son exemple (1 030 → 1 180 → 1 000).
- **MINOR m1 à m9 : appliqués.**
- **Les 30 questions, relues dans leur nouvelle version, ont la bonne clé.** Énoncés résolus avant les clés, mais plusieurs remplacements venaient
  de ce rapport : pour eux, le contrôle à l'aveugle vaut surtout par le script. Les 16 `numeric` et toutes les écritures ont été recalculés, dont les nouveaux
  nombres : 105 ; 470 ; 2 478 ; 1 111,320 et 7 385,320 ; 1 368 ; 118 = 100 + 18. Tout est juste et équilibré.
- **Nouveaux métiers** : tous achètent pour revendre ; 607 et 707 conviennent partout. Seuls des accords n'ont pas suivi (r1 à r5).
- Clé strictement la plus longue 0/7 ; positions a 1, b 2, c 2, d 2. `content:check` et figures sans erreur ; `qa:strict` : seulement
  « not declared » et « not echoed ». Les SVG n'ont pas changé.

Restes (MINOR) :

- **r1. `cours.md` § 6, situation** : « Le grossiste en boissons Essid […] **Elle** veut revoir ses caisses » → « **Il** veut ».
- **r2. `cours.md` § 6, exemple** : « L'épicerie Rihab […] **Il** reçoit » → « **Elle** reçoit ».
- **r3. `03-revision` Q3** : « au grossiste Amira […] Amira débite-t-**elle** » → « débite-t-**il** ».
- **r4. `03-revision` Q4** : « dépôt de boissons Mabrouk », mais les cinq options disent « Elle » → « Il achète », « Il vend », « Il rend »,
  « Il achète », « Il verse ».
- **r5. `04-defi` Q4** : « Le commerçant Gharsallah […] chez **elle** » et quatre « Elle » → « chez **lui** » et « Il ».
- **r6. `cours.md` § 1** : « un bien gardé pour l'activité est une immobilisation » est trop large (des fournitures consommées n'en sont pas) →
  « un bien gardé **durablement** pour l'activité ».
