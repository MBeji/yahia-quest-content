# AUDIT-22 : `22-execution-et-suivi-des-ventes`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; les calculs sont refaits par script :
**30 clés sur 30 retrouvées**, mais deux questions du quiz ont une seconde réponse défendable. **2 BLOCKER, 9 MAJOR, 14 MINOR.**
Verdict : **à corriger**, puis livrable. Le cours est juste ; le défaut dominant est la question qui rejoue le cours ou que l'énoncé résout.

Mesures : 12 QCM, 11 `numeric`, 7 `multi`. Clé la plus longue 0/12 ; la plus courte 4/12 ; positions a 3, b 2, c 4, d 3.
`content:check` : passe. `figures:check` : rien. `qa:strict` : étiquettes « not declared » (fusion à venir) et 2 « not echoed » (faux positifs, leçon 22).

## Points demandés

| Notion | Questions aujourd'hui | Après correction |
| --- | --- | --- |
| Préparer une visite | quiz 1, révision 3 | 2 |
| Négociation | quiz 2, pratique 2 et 3, boss 1, 3, 6, révision 5, défi 5 : **8** | 6 |
| Commande | quiz 3 et 6, révision 1 et 6 | 4 |
| Préparer la livraison | quiz 4, boss 2, révision 2, défi 1 et 2 | 5 |
| Livrer, faire réceptionner | quiz 5, pratique 1 | 3 |
| Facture et compte client | pratique 5, boss 4 et 5, défi 3 et 6 | 4 |
| Service après-vente | pratique 6 : **1** | 2 |
| Effets du SAV | pratique 4, révision 4, défi 4 | 3 |
| Tout le dossier | aucune | 1 (défi 6) |

- **Négociation, trop servie** : le butoir n'occupe que deux lignes d'un exercice du manuel et porte pourtant cinq calculs ou décisions. M4 et M6 rééquilibrent.
- **Chapitres 06 à 08** : l'accusé de réception (06), les trois bons, le doit et l'avoir (07) sont repris en peu de lignes, du côté du vendeur, et la saisie est
  renvoyée au 08. Acceptable. Aucune question identique ; le quiz Q6 frôle le quiz Q6 du 06, la correction B2 l'en écarte. Voir aussi m5.
- **09, 14, 16, 21 et terminale** (`14-provocation-des-ventes`, `15-execution-suivi-ventes`) : aucun doublon. Rien des ⛔ (techniques de vente, tâches de la
  force de vente, coût du suivi).
- **11 questions chiffrées** : 27 ; 80 ; 712,5 ; 90 ; 236 ; 20 ; 15 ; 11 ; 600 ; 6 ; 2 070, toutes confirmées. L'erreur visée ne redonne jamais la clé.
  **Aucune ne porte de TVA** : pas de taux à donner. HT ou TTC manque à deux endroits (m8).
- **Questions signalées par l'auteur** : pratique Q1, forme à revoir (M2) ; pratique Q4, à refaire (M3) ; pratique Q6, à garder ; quiz Q3, à refaire (M1) ;
  défi Q2 et Q6, à refaire (M8, M9) ; défi Q3, à garder (la règle du plafond est donnée, il faut savoir retrancher l'avoir et compter la commande acceptée).
- **Définitions ajoutées** (butoir, marge de négociation, objection, prospect, transporteur, stock prévu, reste dû) : justes, jamais attribuées au manuel.
- **Marques** : noms composés, aucun reconnu comme réel (de mémoire, sans recherche en ligne). **Tableau Markdown dans un énoncé** : aucun.
- **2 figures** rendues et regardées : justes, flèches dans le bon sens, rien de superposé ni de coupé. La première donne la réponse du boss Q6 (M6).

## BLOCKER

**B1. `quiz` Q4 : deux réponses, 27 et 17.** Si l'on promet 27 cartons, il en reste 8 le 18 mars ; la sortie de 10 du 20 mars devient impossible et le stock
minimum n'est plus gardé. Un élève prudent répond 40 + 25 − 30 − 10 − 8 = 17. Changer le mouvement du 20 en **entrée** ; la clé reste **27** :
« Le 8 mars, Papet-Bizertine a 40 cartons de classeurs. Elle attend 25 cartons le 12 mars, doit en sortir 30 le 14 mars et attend encore 10 cartons le 20 mars.
Un client veut une livraison le 18 mars, et l'entreprise garde un stock minimum de 8 cartons. Combien de cartons au plus peut-elle lui promettre ? »
Explication : « Au 18 mars, l'entrée du 20 n'est pas encore arrivée. Stock prévu : 40 + 25 − 30 = 35. En gardant 8 cartons : 35 − 8 = 27. »
(L'erreur visée, compter l'entrée du 20, donne 37.)

**B2. `quiz` Q6 : l'option c est défendable, et la clé n'est pas enseignée.** « À un prix et pour une date convenus » dit que l'atelier est d'accord : on peut
soutenir que le contrat est conclu. Et le cours ne parle pas de la preuve d'une commande verbale. Remplacer, d2, clé **a** :
« Un restaurateur de Sfax appelle un atelier et commande 30 nappes, au prix du catalogue, pour le 12 mai. Aucun bon n'est rempli et l'atelier, qui a noté
l'appel, n'a pas encore donné sa réponse. Quelle analyse est juste ? »
- a « Il a passé une commande, même sans écrit »
- b « Il n'a rien commandé, faute de bon signé »
- c « Le contrat est conclu, car le prix est connu »
- d « L'atelier est engagé, car il a reçu l'appel »

Explication : « Une commande peut être verbale : le client s'engage déjà. Mais l'atelier n'a pas confirmé son consentement : il n'est pas engagé, et le contrat
n'est pas conclu. » Étiquette `contrat-conclu-trop-tot` sur c et d.

## MAJOR

**M1. `quiz` Q3 : rejeu de l'exemple de Papet-Bizertine** (bon le 4, accusé envoyé le 6, livraison le 12), avec d'autres dates. La révision Q1 teste déjà l'effet
de l'accusé, dans une vraie décision. Remplacer par la vérification de la commande, `multi`, d2, clés **b, e** :
« Le 5 mai, un atelier de couture reçoit ce bon de commande :
• 30 vestes de travail, coloris bleu ;
• prix unitaire : 62 D HT ;
• montant : 1 860 D HT ;
• livraison : le 12 mai.
Son catalogue indique : veste de travail, tailles S à XL, coloris bleu ou noir, 62 D HT, livrée 10 jours après l'accusé de réception. Coche les points à
régler avec le client avant d'accepter. »
- a « Le coloris des vestes »
- b « La taille des vestes »
- c « Le prix unitaire »
- d « Le montant total »
- e « La date de livraison »

Explication : « Le bon ne dit pas la taille, alors que le catalogue en propose plusieurs. Du 5 au 12 mai, il n'y a que 7 jours, et il en faut 10. Le coloris et le
prix suivent le catalogue, et 30 × 62 = 1 860 D. »

**M2. `01-pratique` Q1 : la forme désigne la clé.** Trois options ont « tant que » ; la quatrième dit « qui en a reçu la propriété », la réponse mot pour mot.
La situation est bonne : garder l'énoncé, changer les options, clé **d** :
- a « À l'usine, car rien n'est encore payé »
- b « À l'usine, car rien n'est encore facturé »
- c « Aux deux, car le prix reste à régler »
- d « À l'hôtel, car la livraison est faite »

**M3. `01-pratique` Q4 : rejeu de l'exemple de l'ascensoriste** (une pièce casse souvent, on la change ; on est recommandé). Le défi Q4 reprend encore la pièce
changée. Remplacer, `multi`, d2, clés **b, d, e** :
« Pour économiser, une fabrique de réfrigérateurs ferme son service après-vente. Un an plus tard, sa directrice note cinq faits. Coche ceux que cette fermeture
peut expliquer. »
- a « Les factures impayées sont encaissées plus lentement »
- b « L'usine ignore qu'un joint de porte se fend souvent »
- c « Des commandes sont acceptées sans vérifier le stock »
- d « Le fichier ne dit plus comment les appareils servent »
- e « Des commerçants jugent la marque moins sérieuse »

Explication : « Le service après-vente fait connaître les pannes, renseigne le fichier clients et soigne l'image de marque : ces trois apports disparaissent.
L'encaissement relève de la fonction financière, et le stock se vérifie avant d'accepter la commande. »

**M4. `02-boss` Q1 : rejeu de l'exemple du hall de l'hôtel** (marge − service offert), avec deux services ; le défi Q5 refait le même calcul en pourcentage.
Remplacer par le contenu du service après-vente, qui n'a qu'une question. QCM, d3, clé **c** :
« Un vendeur de tracteurs répare les pannes, fait une visite d'entretien par an et échange les pièces hors d'usage. Bilan de ses 40 derniers appels :
• 9 pannes, toutes réparées en deux jours ;
• 5 visites d'entretien, faites à la date prévue ;
• 26 machines en bon état, employées sur un réglage qui ne convient pas au terrain.
Que doit-il ajouter en premier à son service après-vente ? »
- a « Des visites d'entretien plus rapprochées »
- b « Des réparations plus rapides sur place »
- c « Des conseils d'utilisation, une notice »
- d « L'échange immédiat des machines en cause »

Explication : « Les pannes et l'entretien sont bien traités. Les 26 autres appels viennent de machines sans défaut : c'est l'emploi qu'il faut expliquer. Le
service après-vente comprend aussi le conseil et la notice. »

**M5. `02-boss` Q3 : l'énoncé nomme la faute.** « Le vendeur, sans l'avoir relue, a proposé 2 % » se retrouve mot pour mot dans l'option a, et « un prix différent de
celui annoncé » renvoie à un prix absent de l'énoncé. Remplacer, d3, clés **a, d** :
« Compte rendu d'une visite d'un vendeur de Mobi-Cherguia :
• fiche du client : remise de 5 % accordée depuis l'an dernier ;
• le vendeur demande d'abord la place disponible ;
• il montre ensuite une table pliante, qui tient dans la petite salle ;
• il annonce la table à 980 D, avec une remise de 2 % ; son butoir est de 900 D, services offerts déduits ;
• ils s'accordent sur 920 D, montage offert ; ce montage coûte 40 D au magasin.
Coche les erreurs du vendeur. »
- a « Proposer une remise de 2 % à ce client »
- b « Demander la place avant de montrer un produit »
- c « Choisir une table pliante pour ce client »
- d « Conclure à 920 D avec le montage offert »
- e « Descendre au-dessous des 980 D annoncés »

Explication : « Ce client a déjà 5 % : relire la fiche aurait évité de lui proposer moins. L'accord laisse 920 − 40 = 880 D, sous le butoir de 900 D. Questionner,
répondre au besoin et baisser le prix dans la limite du butoir sont normaux. »

**M6. `02-boss` Q6 : la figure et la liste des étapes, redonnées par élimination.** C'est du rappel, noté d3. Remplacer par la notion « livrer », `multi`, d3,
clés **a, d, e** :
« Un fabricant de Béja confie 20 armoires à un transporteur. Le client en accepte 18, en refuse 2 rayées pendant le trajet et signe le bon de réception pour 18.
Au retour, le transporteur perd ce bon signé. Coche les affirmations exactes. »
- a « Le transporteur est déchargé pour les 18 armoires acceptées »
- b « Le bon d'expédition suffit au fabricant comme preuve de livraison »
- c « Le transporteur est déchargé aussi pour les 2 armoires refusées »
- d « Les 18 armoires acceptées appartiennent maintenant au client »
- e « Le fabricant n'a pas encore en main sa preuve de livraison »

Explication : « L'acceptation décharge le transporteur, mais pour les seules armoires acceptées, et le client en est propriétaire. La preuve du fabricant est le bon
de réception signé et retourné : il ne l'a pas. »

**M7. `03-revision` Q4 : le bon sens suffit, et la clé recopie le cours** (« un client déçu […] éloigner d'autres clients »). Deux distracteurs se trahissent par
« Tout » et « toujours ». Remplacer, d2, clé **b** :
« Un client a fait tomber son mixeur et réclame un échange. Quatre employés proposent une réponse. Laquelle prend au compte de l'entreprise un tort qu'elle n'a
pas, pour garder un contact positif ? »
- a « « Vous l'avez fait tomber, mais nous l'échangeons. » »
- b « « Notre notice n'était pas claire : nous l'échangeons. » »
- c « « Un défaut reste possible : envoyez-nous une preuve. » »
- d « « Nous comprenons votre colère, mais la notice est claire. » »

Explication : « L'employé s'excuse pour la notice et échange, sans accuser le client. Échanger en rappelant la faute l'humilie ; demander une preuve ou défendre la
notice, c'est chercher à avoir raison. » Étiquette `client-mecontent-mal-traite` sur a, c et d.

**M8. `04-defi` Q2 : même chaîne que l'exemple des boîtes et que le boss Q2** (stock, mouvements, combien il manque). Inverser l'inconnue, `numeric`, d3, unité
bouilloires, clé **29** :
« Le 2 mai, un fournisseur a 22 bouilloires. Il accepte deux commandes : 20 bouilloires à livrer le 10 mai et 25 à livrer le 14 mai. Une seule entrée est possible,
le 12 mai, et il n'y a aucun autre mouvement. Il veut encore 6 bouilloires en stock après la seconde livraison. Combien de bouilloires, au moins, doit-il faire
entrer le 12 mai ? »
Explication : « Après la première livraison : 22 − 20 = 2. Pour le 14, il faut 25 + 6 = 31. Entrée nécessaire : 31 − 2 = 29. » (Oublis : le stock gardé, 23 ; la
première commande, 9.) Montrer l'inverse dans `cours.md`, exemple « Quatorze boîtes », étape 5 : « Pour livrer 14 et garder 5, l'entrée du 6 mai aurait dû être de
14 + 5 + 25 − 12 = 32 boîtes. »

**M9. `04-defi` Q6 : la pratique Q5 rechiffrée** (quantité acceptée × prix), une seule étape ; « sans preuve » et « à bon droit » désignent la réponse. Remplacer
par une question de synthèse, `multi`, d4, clés **a, c, e** :
« Dossier de vente d'un fabricant de lits de Monastir :
• 3 mai : il reçoit un bon de commande de 40 lits pour le 20 mai ;
• 5 mai : il envoie son accusé de réception ;
• 6 mai : il calcule le stock prévu au 20 mai, 34 lits ;
• 20 mai : un transporteur livre 34 lits, avec un bon de livraison ;
• le même jour : le client en accepte 32, en refuse 2 et signe le double du bon ;
• 21 mai : le double signé revient ; le fabricant facture 34 lits.
Coche les erreurs du fabricant. »
- a « Le calcul du stock fait après l'accusé de réception »
- b « Le double du bon présenté à la signature du client »
- c « Le document qui accompagne les lits du transporteur »
- d « La facture établie après le retour du double signé »
- e « La quantité de lits portée sur la facture »

Explication : « Le stock se vérifie avant l'accusé, qui engage : 40 lits étaient promis pour 34 prévus. Avec un transporteur, il faut un bon d'expédition. On facture
les 32 lits acceptés. Faire signer le double et facturer après son retour sont corrects. »

## MINOR

- **m1. `quiz` Q1 : même entreprise et presque la même fiche que le cours** (12 pompes et 3 %, puis 18 pompes et 4 %). Écrire « Avant de visiter un client, le
  représentant d'une fabrique de bâches lit sa fiche » et « 18 bâches achetées l'an passé » (énoncé et option c).
- **m2. `01-pratique` Q3 : l'option « Un accusé de réception » est impossible.** Mettre c « Un argument » et d « Un butoir ». Explication, fin : « un argument est donné
  par le vendeur ». La question est à sa place en d1.
- **m3. `02-boss` Q2, option b : « il en manque 32 » ne correspond à aucune erreur.** Mettre « il en manque 4 » (sortie ajoutée au lieu d'être retirée : 32 − 28).
- **m4. `03-revision` Q1, option b : « Rien changer » n'est pas français, et l'option est la seule de sa forme.** Mettre « Facturer 25 D, puisque le contrat est conclu ».
- **m5. `cours.md`, livrer : le bon de réception est ici le double du bon de livraison ; au chapitre 07, c'est un document du client, numéroté.** Ajouter : « Au
  chapitre sur la réception, le client avait son propre bon de réception numéroté. Les deux façons existent. »
- **m6. `cours.md`, préparer la livraison : « stock minimum » est employé sans définition**, et le chapitre 09 en fait un seuil de réapprovisionnement. Ajouter :
  « Le **stock minimum** est le niveau à partir duquel on réapprovisionne ; certaines entreprises refusent de descendre plus bas. »
- **m7. `cours.md`, négociation : l'activité n° 1 du manuel manque.** Ajouter après « Argumenter » : « Les arguments changent avec le client : un professionnel regarde
  le rendement, un consommateur final regarde souvent l'usage et le prix. »
- **m8. HT ou TTC.** `02-boss` Q4 : « Quel était le montant de l'avoir, en D TTC ? » ; `04-defi` Q3 : ajouter « Tous les montants sont TTC. »
- **m9. `resume.md` : il manque quatre règles testées** : prix de départ = butoir + marge ; quantité livrable = stock prévu − stock minimum ; date limite = livraison − délai
  du transporteur ; un service offert consomme la marge.
- **m10. Étiquette `negociation-mal-menee` trop large.** Une soustraction croisée n'est pas une négociation mal menée. La remplacer par
  `gestion.vente.marge-et-butoir-mal-lus`, « Tu lis mal la marge de négociation : c'est le prix de départ moins le butoir, et chaque condition a son propre butoir »
  (traduire en et ar), sur le quiz Q2 (a, b, d) et la révision Q5 (a, c) ; la retirer de la pratique Q3 et de la révision Q5 b.
- **m11. Étiquette `contrat-conclu-trop-tot` sur la révision Q6 (b, d)** : l'erreur est de ne pas vérifier la commande. La retirer.
- **m12. Étiquette `effet-du-sav-confondu`** : sans emploi après M3. La poser sur les options a et c de la pratique Q4 si les `multi` l'acceptent, sinon la supprimer.
- **m13. `02-boss` Q5 : dire d'où vient l'avoir.** Ajouter « pour une remise oubliée » après « une facture d'avoir de 150 D ».
- **m14. `03-revision` Q4 : l'explication actuelle affirme que le client déçu coûte « souvent » plus qu'un échange**, ce que rien n'établit. Réglé par M7.

## Après correction

10 QCM (positions a 3, b 2, c 3, d 2), 11 `multi`, 9 `numeric`. Options proposées mesurées par script : aucune clé strictement la plus longue. Nouvelles valeurs vérifiées
par script : 27, 29, 1 860, 880, et 32 dans le cours. Relancer `extraire.py 22-execution-et-suivi-des-ventes --mesure` et `content:check`.
Limite : les textes de remplacement viennent de cet auditeur ; un autre œil doit les relire.

## Contre-audit

2026-12-26, second auditeur, contexte vierge, chapitre relu après correction. **Verdict : NON LIVRABLE en l'état ; LIVRABLE dès que C1 à C5 sont posées.**
1 BLOCKER, 4 MAJOR, 4 MINOR facultatifs.

- **Résolution à l'aveugle** : 30 clés sur 30 retrouvées, calculs refaits par script. Mais la révision Q5 a une seconde réponse vraie, et le défi Q4 se discute.
- **Les deux doutes de l'auteur sont confirmés** : C2 (révision Q4) et C3 (défi Q6).
- **Cours et résumé** : justes, fidèles à la source, exemples et `verifie` recalculés ; tout ce qui est testé est enseigné. **Figures** (2) rendues : justes, lisibles.
- **Premier audit** : B1, B2, M1 à M9 et les MINOR sont traités. M8 a créé un rejeu (C5) : l'étape ajoutée au cours est la solution du défi Q2.
- **Mesures** : 10 QCM, clé la plus longue 0/10, la plus courte 2/10 ; positions a 3, b 2, c 3, d 2. `qa:strict` : étiquettes non fusionnées et le faux positif « 712.5 ».

### BLOCKER

**C1. `03-revision` Q5 : l'option b répond aussi à la question.** Refuser les deux conditions ne dépasse aucun butoir : c'est donc une réponse possible « sans dépasser ses
butoirs ». Dernière phrase de l'énoncé : « Quelle réponse respecte ses deux butoirs et laisse une chance de conclure la vente ? » Options et clé d inchangées.
Explication : « Chaque condition a son butoir. Le prix de 1 170 D respecte le sien ; le délai de 45 jours dépasse 30 jours et doit être renégocié. Tout refuser ferait perdre
un prix qui convient. »

### MAJOR

**C2. `03-revision` Q4 (doute confirmé) : la clé est une excuse inventée.** L'appareil est tombé, et une autre option dit que la notice est claire. La source demande de
« prendre à son compte des torts », pas d'affirmer un fait faux. Option b : « « Cette casse est à notre charge : nous l'échangeons. » » (55 caractères, ni la plus longue
ni la plus courte). Énoncé, autres options, étiquettes et clé b inchangés. Explication : « L'employé met la casse au compte de l'entreprise et échange, sans reproche.
Échanger en rappelant la faute l'humilie ; exiger une preuve ou défendre la notice, c'est chercher à avoir raison. »

**C3. `04-defi` Q6 (doute confirmé) : l'option b se défend comme erreur.** Avec un transporteur, le bon de livraison n'est pas le bon document ; en faire signer le double
prolonge donc la faute de l'option c. Option b : « La signature demandée au client après son contrôle ». Clés a, c, e inchangées. Fin de l'explication : « Faire signer le
client après son contrôle et facturer au retour du double sont corrects. »

**C4. `04-defi` Q4 : l'option b se défend.** Corriger une porte qui se déforme satisfait le boulanger, donc renforce aussi le lien. Énoncé : « Un vendeur de fours à pain
attend trois apports de son service après-vente : un lien avec la clientèle, une meilleure image, des produits améliorés. Coche les actions qui servent directement le
premier apport, le lien. » Options, clés a, c et explication inchangées.

**C5. `04-defi` Q2 : rejoue l'étape 5 de l'exemple « Quatorze boîtes »** (livraison + stock gardé + sortie − stock). Garder le cours, qui doit montrer l'inverse, et ajouter
une étape. Fin de l'énoncé : « Il veut encore 6 bouilloires en stock après la seconde livraison. Les bouilloires arrivent par cartons entiers de 3. Combien de cartons, au moins,
doit-il faire entrer le 12 mai ? » Unité « cartons », clé **10**. Explication : « Après la première livraison : 22 − 20 = 2. Pour le 14, il faut 25 + 6 = 31. Entrée
nécessaire : 31 − 2 = 29 bouilloires. 29 ÷ 3 = 9,67 : 9 cartons n'en apportent que 27, il en faut 10. »
(Erreurs vérifiées : stock restant oublié 11 ; stock gardé oublié 8 ; arrondi vers le bas 9.)

### MINOR (facultatifs)

- **c6. `02-boss` Q1 se devine** : « un réglage qui ne convient pas » appelle les conseils. Troisième ligne : « • 26 pertes de puissance : machine en bon état, remise en
  route sans pièce ni outil. » Option d : « L'échange des pièces, avec plus de stock ». Clé c inchangée. Explication, deuxième phrase : « Les 26 autres appels viennent de
  machines sans défaut : c'est leur emploi qu'il faut expliquer. » (inchangée).
- **c7. `02-boss` Q6, option b : « comme preuve » ne dit pas de quoi.** « La signature du transporteur au départ suffit à prouver la livraison au client ».
- **c8. `02-boss` Q5 : l'avoir ne dit pas HT ou TTC.** « une facture d'avoir de 150 D TTC ».
- **c9. `01-pratique` Q6 : même énoncé et même secteur que la pratique Q8 de la terminale** (`15-execution-suivi-ventes`), options différentes. Énoncé : « Un magasin vend des
  congélateurs et des fours. Coche toutes les actions qui relèvent de son service après-vente. »
