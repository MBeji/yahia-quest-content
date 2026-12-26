# AUDIT-02 : `02-cycle-d-exploitation`

Auditeur en contexte vierge, 2026-12-25. Chapitre non modifié. 30 questions re-résolues (14 QCM, 7 `numeric`, 3 `multi`, 3 `matching`, 3 `ordering`).

**Bilan : 0 BLOCKER, 6 MAJOR, 10 MINOR.** Les 30 clés sont justes.

Limite de la méthode : mon script d'extraction a laissé visible `answerKey` pour les `numeric`, `matching` et `ordering`. Seuls les 14 QCM et les 3 `multi`
ont été résolus vraiment à l'aveugle ; les 7 `numeric` ont été recalculés depuis l'énoncé par script, les 6 autres refaits en connaissant la clé.

## Contrôles

- Calculs : 7/7 `numeric` retrouvés (15 ; 880 ; 600 ; 335 ; 7 ; 660 ; 3,3), dates comprises ; exemples, pièges et `::: verifie` chiffrés du cours justes.
- Clé strictement la plus longue : **0/14 (0 %)** ; strictement la plus courte : 1/14.
- Figures (3 du cours, 1 du défi) rendues et regardées : lisibles, flèches justes, aucune superposition, clé non révélée.
- Fidélité à `parts/02.md` : vocabulaire conforme, rien de ⛔, aucune erreur imprimée recopiée, aucun flux ni compte (chapitre 03).
- Gates : `content:check` vert ; `content:figures:check` vert ; `content:qa:strict` : seulement « not declared » sur les étiquettes (attendu avant fusion).
- Doublons : aucune question identique avec 01, 03 ni Bac 23.

## MAJOR

**M1. `quiz.json` Q1 : rejoue un `::: verifie`, et deux distracteurs disent la même chose.**
Même suite que la papeterie du cours (réception, vente, paiement : quelle date finit le cycle ?). « La vente […] le 9 avril » et « La sortie des pots […] le 9 avril » sont le même fait.
Correction (clé 48 caractères, autres 48, 47, 49) :
- Énoncé : « La Quincaillerie Ferchichi reçoit des peintures le 2 avril. Elle les vend le 9 avril à un peintre, qui la paiera le 30 avril. Où en est, le 20 avril, le cycle commencé le 2 avril ? »
- a « Terminé, puisque les peintures sont déjà vendues » (`gestion.cycle.fin-a-la-vente`) ; **b « En cours, puisque le peintre n'a pas encore payé »** ;
  c « Pas commencé, puisque aucun argent n'est rentré » ; d « En phase de stockage, puisque rien n'est encaissé ».
- Explication : « Le cycle débute à l'entrée des peintures, le 2 avril, et finit à l'encaissement, le 30 avril. Le 20 avril, les peintures sont vendues et sorties du stock, mais l'argent n'est pas rentré : le cycle est en cours. »

**M2. `exercices/01-pratique.json` Q1 : deux distracteurs contredits par l'énoncé.**
L'énoncé dit que les opérations « reprennent sans cesse » ; « l'activité s'arrête après la première vente » et « n'a lieu qu'une seule fois » s'éliminent sans la notion.
Correction (clé 58, autres 57, 58, 58) : a « Parce que ces opérations se terminent le jour de la vente » (`gestion.cycle.fin-a-la-vente`) ;
d « Parce que ces opérations passent toutes par la même banque ». b et c inchangés.

**M3. `exercices/03-revision.json` Q1 : la réponse est l'exemple du cours.**
L'accroche de « La durée du cycle » oppose déjà le kiosque à journaux et la scierie, repris ici ; « sécher ses troncs un an » donne en plus la durée.
Correction (clé 39, autres 41, 40, 37) : a « Une usine qui met des tomates en conserve » ; b « Un atelier qui coud des costumes d'hiver » ;
**c « Un marchand qui revend du poisson frais »** ; d « Un chantier qui construit des bateaux ».
Explication : « Le poisson frais s'achète et se vend en un jour ou deux : le cycle se compte en jours. Les conserves et les costumes demandent des semaines ou des mois, un bateau encore plus. »

**M4. `cours.md` : le rôle du stock est testé, pas enseigné ; deux distracteurs sont absurdes.** (`exercices/03-revision.json` Q6)
La Synthèse du manuel dit que les stocks assurent l'enchaînement des opérations ; le cours n'en parle pas. « Être payée par ses clients avant de les livrer » et « Supprimer la phase de vente » ne tentent personne.
- Cours, section industrielle, après « Les matières sortent du premier stock vers l'atelier. […] vendus aux clients. », ajouter :
  « Ces stocks assurent le bon enchaînement des opérations : sans réserve de sucre, l'atelier s'arrête dès qu'une livraison tarde. »
- Q6 (clé 46, autres 46, 46, 42) : **a inchangé** ; b « Obtenir un paiement plus rapide de ses clients » ; c « Allonger le crédit accordé par son fournisseur » ; d « Remplacer la phase d'usinage de ses tuiles ».
- Explication : « Le stock d'argile assure le bon enchaînement de l'approvisionnement et de la production : l'atelier ne s'arrête pas si une livraison tarde. Il ne change ni les délais de paiement ni la fabrication. »

**M5. `cours.md` : l'exclusion de l'emprunt et de l'apport est testée trois fois, jamais enseignée.**
`01-pratique.json` Q2, `02-boss.json` Q1 et `04-defi.json` Q5 reposent dessus ; ni « emprunt » ni « apport » ne figurent dans le cours. « Approvisionnement » (pratique Q3 et Q6) n'y est pas défini non plus.
- Section « La notion de cycle », après « Le mot **cycle** porte deux idées […] », ajouter :
  « L'**approvisionnement** (l'achat des matières ou des marchandises), la production et la vente sont des opérations d'exploitation. Un emprunt à la banque ou l'apport d'un associé n'en sont pas : ils servent à financer l'entreprise. »
- Section « Le surplus monétaire », après la définition, ajouter : « Un emprunt reçu fait entrer de l'argent, mais ce n'est pas un encaissement de vente : il ne compte pas dans le surplus. »

**M6. `exercices/02-boss.json` Q4, Q5, Q6 : difficulté 3 sur du rappel ; Q6 rejoue le tableau du cours.**
Q4 est la liste des étapes, Q5 un classement direct, Q6 la chaîne blé, farine, pain avec des olives. Le vrai d3 est Q3 (quatre calculs).
- Étiqueter Q3 en 3, Q4 et Q5 en 2.
- Remplacer Q6 par un QCM (d3 ; clé 34, autres 29, 35, 35) : « Un grossiste achète du sucre en sacs et le revend tel quel à une confiserie, qui en fait des bonbons. Que représente le sucre pour le grossiste, puis pour la confiserie ? »
  a « Marchandise, puis marchandise » (`gestion.cycle.nature-selon-le-vendeur`) ; **b « Marchandise, puis matière première »** ;
  c « Produit fini, puis matière première » ; d « Matière première, puis produit fini ».
  Explication : « Le grossiste revend le sucre en l'état : marchandise. La confiserie le transforme en bonbons : matière première. Le grossiste n'a pas fabriqué le sucre, ce n'est donc pas son produit fini. »
  Il reste 15 questions hors QCM sur 30, et l'étiquette orpheline (m1) sert enfin.

## MINOR

- **m1. `etiquettes/02.json`** : `gestion.cycle.nature-selon-le-vendeur` n'est posée sur aucun distracteur. Réglé par M6, sinon la retirer.
- **m2. `cours.md` (cycle commercial) et `resume.md`** : « encaissement, puis décaissement pour payer les fournisseurs » fait croire à un ordre fixe, alors que l'axe du cours paie le fournisseur (2) avant la vente (5).
  Cours, après « […] constatés par des **factures**. », ajouter : « Le paiement du fournisseur peut tomber avant ou après l'encaissement des ventes. » Résumé, remplacer « encaissement, puis paiement des fournisseurs » par « encaissement ; les liquidités servent à payer les fournisseurs ».
- **m3. `cours.md`, définition du surplus** : « pour la production » seulement, alors que le fleuriste (quiz Q5) et le grossiste (boss Q3) sont des commerçants. Écrire « […] et les **dépenses engagées** pour la production, ou pour l'achat des marchandises chez un commerçant. »
- **m4. `quiz.json` Q2, option b** : « cuit son pain de farine » n'est pas français. Écrire « Une boulangerie qui pétrit et cuit son pain » (43, comme la clé).
- **m5. `03-revision.json` Q3, option a** : « l'imprimeur » n'existe pas dans l'énoncé. Écrire « Un encaissement déjà réalisé » (28 ; clé 26).
- **m6. `04-defi.json` Q6** : « jour 0 » puis « au 10e jour » mélange deux comptages (ordre inchangé). Écrire « puis vend tout au jour 10 ».
- **m7. `04-defi.json` Q5 et `02-boss.json` Q1** : même piège, même emprunt de 1 000 D ; l'explication de l'une donne l'autre. Dans le défi, prendre un apport d'associé de 800 D : ② « avec l'apport d'un associé : 5 200 + 800 = 6 000 D », ④ « 6 000 − 3 900 = 2 100 D » ; explication : « l'apport de l'étape ② » (surplus juste inchangé, 1 300 D).
- **m8. `multi`** : les trois ont exactement trois réponses justes sur cinq (a, b, c), régularité repérable. M6 en retire une ; dans `04-defi.json` Q4, remplacer « Le crédit accordé au client est de 30 jours » par « Le crédit accordé au client est de 45 jours » (faux) et adapter la clé à a, c. L'explication reste juste.
- **m9. `04-defi.json` Q2** : proche de la figure de l'axe du cours, crédits au-dessus et stockage en dessous. Acceptable en d2 ; pour un vrai défi, placer le paiement du fournisseur après la vente.
- **m10. `cours.md`, premier piège** : même titre que dans Bac 23 (« Arrêter le cycle à la vente »), exemple parallèle. Notion commune aux deux programmes ; renommer « Croire que vendre suffit à finir le cycle ».

## Revérification (2026-12-25, après corrections de l'auteur)

**Verdict : LIVRABLE.** Les 6 MAJOR et les 10 MINOR sont levés ; 0 BLOCKER, 0 MAJOR, 1 MINOR facultatif.

- Questions revues, clés masquées cette fois (tous types) : quiz Q1, Q2 ; pratique Q1 ; révision Q1, Q3, Q6 ; boss Q3 à Q6 ; défi Q2, Q4, Q5, Q6. 14/14 clés retrouvées, une seule réponse défendable, explications et étiquettes justes.
- Quiz Q1 (version de l'auteur, différente de la mienne) : ne rejoue plus le `::: verifie`, distracteurs distincts. Révision Q1 demande désormais le cycle le plus long (chantier naval) : clé juste, exemples absents du cours.
- Clé strictement la plus longue : 0/15 QCM ; strictement la plus courte : 3/15.
- Figure du défi Q2 rendue et regardée : X (1 à 2) stockage, Y (2 à 4) crédit clients, Z (1 à 3) crédit fournisseurs ; lisible, clé non révélée, disposition différente de celle du cours.
- `cours.md` : rôle du stock, approvisionnement, emprunt et apport enseignés ; paiement du fournisseur avant ou après l'encaissement ; aucune contradiction nouvelle.
- `content:check` et `content:figures:check` verts ; `content:qa:strict` : rien d'autre que « not declared » sur les étiquettes en attente de fusion.
- MINOR facultatif, `resume.md`, dernière puce : l'aligner sur la définition du cours. Écrire « encaissements des ventes − dépenses engagées pour la production, ou pour l'achat des marchandises chez un commerçant. »
