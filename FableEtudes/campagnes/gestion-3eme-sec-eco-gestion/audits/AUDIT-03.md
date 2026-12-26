# AUDIT-03 : `03-flux-et-partie-double`

Auditeur en contexte vierge, 2026-12-25. Chapitre non modifié. 30 questions re-résolues à l'aveugle avant lecture des clés
(13 QCM, 9 `numeric`, 4 `multi`, 3 `matching`, 1 `ordering`).

**Bilan : 1 BLOCKER, 9 MAJOR, 9 MINOR.** Mes 30 réponses coïncident avec les 30 clés, mais trois énoncés laissent une seconde lecture défendable (B1, M1, M2).

## Contrôles

- Calculs refaits par script : 9/9 `numeric` (4 000 ; 1 055 ; 865 ; 1 625 ; 2 490 ; 1 480 ; 1 000 ; 1 400 ; 280), montants des `multi` et du boss Q4, exemples et `::: verifie` du cours : justes.
- Clé strictement la plus longue : 1/13 (8 %, défi Q4, d'un caractère) ; la plus courte : 3/13.
- Figures (2) rendues et regardées : flèches justes, rien de superposé, montants de la Caisse conformes au texte.
- Fidélité à `parts/02.md` : définitions, règle débit/crédit, tableau provisoire/définitif conformes ; aucun numéro de compte, aucune TVA, aucun journal, aucune erreur imprimée recopiée. « Argent en caisse » et « reste dû » restent dans le scope (activité 10 q. 4, ex. 8 q. 2).
- Gates : `content:check` vert, `content:figures:check` vert ; `content:qa:strict` : seulement « not declared » sur les étiquettes (attendu) et des avertissements « value not echoed » sans objet (la valeur est écrite avec une espace).
- Doublons avec 01, 02, 04 : aucun. Avec Bac 01 : voir M3 et M8.
- Les options proposées ci-dessous ont été mesurées : aucune clé strictement la plus longue. Après corrections, seul défi Q4 l'est encore (1/14, 7 %).

## BLOCKER

**B1. `exercices/04-defi.json` Q6 : l'inscription « fausse » peut être juste.**
« Chèque reçu d'un client : débit Banque ; crédit Ventes » est exact si le client paie sa vente par chèque le jour même. Le chapitre le dit lui-même : pratique Q3, « Il vend des bouquets contre un chèque déposé » → Banque / Ventes. Rien dans l'énoncé ne dit que la vente était déjà inscrite.
Correction (clé 64 caractères, autres 66, 60, 59), clé c inchangée, énoncé et explication inchangés :
- a « Vente livrée, à payer dans un mois : débit Clients ; crédit Ventes »
- b « Emprunt versé sur le compte : débit Banque ; crédit Emprunts »
- **c « Chèque réglant une vente à crédit : débit Banque ; crédit Ventes »**
- d « Espèces déposées à la banque : débit Banque ; crédit Caisse »

## MAJOR

**M1. `exercices/04-defi.json` Q2 : un ou deux fournisseurs ?**
Le cuir et le carton peuvent venir de deux vendeurs : « le fournisseur » du cuir n'attend plus que 600 D, contre 1 400 D pour la clé.
Correction de l'énoncé : « Un atelier de reliure achète tout chez le même fournisseur : 2 400 D de cuir à crédit, puis 1 600 D de carton, payé pour moitié en espèces et pour moitié à crédit. Il règle ensuite les trois quarts du cuir par chèque. Combien doit-il encore à ce fournisseur, en D ? »

**M2. `exercices/02-boss.json` Q3 : option d à double sens, et « le client » non défini.**
Dans la langue courante, « la banque est créditée de 1 200 D » est vrai (le cours le rappelle dans son piège « crédit »). Et le compte Clients peut réunir plusieurs clients : « Le client doit encore 800 D » ne s'en déduit pas.
Correction : énoncé « Un grossiste en papeterie n'a qu'un client à crédit, une école. Voici son compte Clients. Au débit : […] » ; c « L'école doit encore 800 D » ; d « Le compte Banque du grossiste est crédité de 1 200 D le 15 juin ».

**M3. `quiz.json` Q4 et `01-pratique.json` Q1 : la caisse qui paie, encore.**
C'est l'exemple « Les vis de Trabelsi » et le piège « Appeler emploi le compte qui paie », avec un autre nom ; Bac 01 pose aussi la même analyse (pratique Q4). La Caisse comme ressource revient encore en pratique Q3.
- Quiz Q4, sens inversé (d2, clé 40, autres 38, 43, 41) : « Dans les comptes de l'épicerie Dridi, une opération a pour emploi Clients et pour ressource Ventes. Quelle est cette opération ? »
  **a « Une vente que le client paiera plus tard »** ; b « Un chèque reçu pour une vente ancienne » (`gestion.flux.reglement-pris-pour-achat`) ;
  c « Une vente encaissée en espèces le jour même » ; d « Un achat à payer plus tard au fournisseur ».
  Explication : « La ressource Ventes montre qu'il s'agit d'une vente. L'emploi est Clients, et non Caisse ou Banque : l'argent n'est pas encore entré, l'épicerie a une créance. Un chèque pour une vente ancienne donnerait Banque et Clients. »
- Pratique Q1 (d1, clé 29, autres 24, 28, 33) : « La librairie Zitouna reçoit un virement de 80 D d'un client. Dans ce flux de monnaie, que représente son compte Banque ? »
  Mêmes quatre options ; **clé a « La destination, donc l'emploi »** ; étiquette `emploi-ressource-inverses` sur b et d seulement.
  Explication : « L'argent arrive sur le compte Banque : c'est le point d'arrivée du flux, donc la destination, et la destination implique un emploi. »

**M4. `quiz.json` Q1 : rejoue le tableau, le piège et le `::: verifie` de la première notion ; flux interne jamais testé.**
Commande, promesse et livraison sont les trois cas du cours. À l'inverse, externe / interne n'a aucune question.
- Correction (d1, clé 42, autres 43, 40, 39) : « Le garage Hamdi note quatre mouvements. Lequel est un flux interne ? »
  a « Des pneus livrés par un grossiste de Sousse » ; **b « Des pneus portés de la réserve à l'atelier »** ; c « Un chèque remis à la société d'assurance » ; d « Une voiture réparée rendue à son client ».
  Explication : « Un flux interne reste dans l'entreprise : les pneus passent de la réserve à l'atelier du même garage. Le grossiste, l'assureur et le client sont des partenaires : les autres flux sont externes. »
- Pour garder les pièges « commande » et « chèque », dans `01-pratique.json` Q2 : c « Le chèque remis au grossiste » ; e « Le bon de commande envoyé au grossiste ». Clé inchangée (a, b, d).
  Explication : « Les flacons sont des biens ; la plomberie et le transport sont des services : ce sont des flux réels. Le chèque est un moyen de règlement : flux financier. Le bon de commande ne déplace encore rien : aucun flux. »

**M5. `exercices/01-pratique.json` Q5 : rejoue le `::: verifie` « loyer, apport, camion ».**
Loyer = charge et véhicule = emploi provisoire y sont déjà donnés ; deux distracteurs (four, camionnette) disent la même chose.
Correction (énoncé inchangé, clé 41, autres 40, 40, 41) : a « L'achat d'un four à pain pour le fournil » (`argent-pris-pour-charge-ou-produit`) ; **b « La réparation du pétrin par un technicien »** ;
c « Le remboursement d'une part d'un emprunt » (même étiquette) ; d « Le règlement d'une farine livrée à crédit » (`reglement-pris-pour-achat`).
Explication : « La réparation est un service consommé : emploi définitif, donc charge. Le four dure des années. Rembourser l'emprunt et régler la farine diminuent des dettes : la farine a déjà été inscrite en achat à sa livraison. »

**M6. `exercices/02-boss.json` Q2 : rejoue l'exemple « Les tôles, en deux temps » et son piège.**
Même suite (achat à crédit, règlement par chèque, second achat à éviter), aussi dans un `::: verifie` de Bac 01 ; défi Q4 demande encore la même inscription.
Correction, les deux côtés de l'opération (manuel, ex. 9 et 12 ; d3 ; clé 60, autres 53, 60, 59) : « L'épicerie Oueslati envoie un chèque de 640 D à la conserverie Baccar, pour des conserves livrées à crédit le mois dernier. Comment chacune inscrit-elle ce règlement, hors compte Banque ? »
a « Épicerie : débit Achats ; conserverie : crédit Ventes » (`reglement-pris-pour-achat`) ; b « Épicerie : crédit Fournisseurs ; conserverie : débit Clients » (`debit-credit-inverses`) ;
c « Épicerie : débit Fournisseurs ; conserverie : crédit Ventes » (`reglement-pris-pour-achat`) ; **d « Épicerie : débit Fournisseurs ; conserverie : crédit Clients »**.
Explication : « L'achat et la vente ont été inscrits à la livraison. Le chèque éteint la dette de l'épicerie, qui débite Fournisseurs et crédite Banque. Il éteint aussi la créance de la conserverie, qui débite Banque et crédite Clients. »

**M7. `exercices/02-boss.json` Q6 et `03-revision.json` Q6 : même question, étiquetée 3 pour une seule étape.**
Les deux demandent seulement « livré à crédit, donc pas de flux financier ce jour ».
- Révision Q6 : la garder, difficulté 2.
- Boss Q6 (d3, options ① à ④ et clé b inchangées) : « Un atelier vend 900 D de chaises qu'il a fabriquées : 300 D reçus en espèces, le reste payable dans un mois. Une élève écrit : ① emploi : Caisse, 300 D ; ② emploi : Fournisseurs, 600 D ; ③ ressource : Ventes de produits finis, 900 D ; ④ contrôle : 900 D de chaque côté. Quelle étape est fausse ? »
  Explication : « Le reste, 900 − 300 = 600 D, est dû par l'acheteur : c'est une créance, au compte Clients. Fournisseurs sert aux dettes nées des achats. Les totaux sont égaux, mais l'égalité ne prouve pas que les comptes sont bien choisis. »

**M8. `cours.md` : le remboursement d'emprunt est testé deux fois (pratique Q5, boss Q5), jamais enseigné ; un `::: verifie` est celui du Bac re-chiffré.**
« L'atelier retire 300 D de la banque pour les mettre en caisse » reprend « Sana retire 800 D de sa banque pour alimenter la caisse » (Bac 01), et pratique Q3 le rejoue.
- Remplacer ce `::: verifie` (section Origine et ressource) par : « L'atelier rembourse 1 000 D de son emprunt, prélevés sur son compte bancaire. Quelle est la ressource, quel est l'emploi ? » Réponse : « L'argent part du compte bancaire : Banque est la ressource. Il sert à réduire la dette envers la banque : Emprunts est l'emploi. »
- Section Charges, après le paragraphe « Une charge ou un produit est d'**exploitation** […] », ajouter : « **Rembourser** un emprunt n'est pas une charge : la dette diminue, rien n'est consommé. Seuls les intérêts sont une charge. »

**M9. `exercices/03-revision.json` : Q1 donne la réponse de Q5.**
Q1 associe « l'associé apporte » et « la banque prête » à « Ressource provisoire » ; Q5 demande de cocher l'apport et l'emprunt comme ressources provisoires. Et « Emploi provisoire : actif » n'est testé nulle part.
Correction de Q1 : l1 « Elle achète une voiture-école » ; r1 « Emploi provisoire : actif » ; l2 à l4 et r2 à r4 inchangés, paires inchangées.
Explication : « La voiture-école dure : actif, emploi provisoire. L'emprunt devra être rendu : passif, ressource provisoire. Les leçons encaissées enrichissent (produit) et l'assurance est consommée (charge). »
Pour que Q1 ne donne plus l'emprunt, dans Q5 : c « Les intérêts reçus sur un placement » (faux) ; clé a, d.
Explication de Q5 : « L'apport vient d'un associé et la dette d'un fournisseur : ce sont des ressources provisoires. Les heures vendues, les intérêts reçus et le loyer encaissé enrichissent le cybercafé : ce sont des produits, ressources définitives. »

## MINOR

- **m1. Étiquettes mal posées** (l'erreur décrite ne mène pas à l'option) : `credit-traite-comme-comptant` sur quiz Q4 d (réglé par M3) et défi Q4 b, qui font l'inverse ; `emploi-ressource-inverses` sur révision Q4 a (charge pour produit) et Q6 c (sens du flux réel) ; `reel-financier-confondus` sur révision Q6 d. Les retirer.
- **m2. `quiz.json` Q5** : « le plus grand des deux totaux » est une consigne artificielle, et le piège « Juger d'après la dernière ligne » n'a aucun distracteur. Proposer un QCM (d2, clé 37, autres 46, 38, 44) : « Le compte Banque du studio photo Belhaj porte, dans cet ordre : au débit 2 000 D, 750 D et 1 250 D, puis au crédit 900 D, 400 D et 2 100 D. Quel est l'état du compte ? » **a « Débiteur, car 4 000 D dépasse 3 400 D »** ; b « Créditeur, car la dernière ligne est au crédit » ; c « Créditeur, car 4 000 D dépasse 3 400 D » ; d « Débiteur, car la première ligne est au débit ». Il reste 16 questions hors QCM.
- **m3. `quiz.json` Q6 d** « Rien, car une seule inscription suffit » : éliminé par « Que faut-il encore ». Écrire « 1 000 D au crédit d'un autre compte » (35 ; clé 33).
- **m4. `01-pratique.json` Q6** : récite le bloc `::: methode` mot pour mot. Difficulté 1.
- **m5. `multi`** : les quatre ont exactement trois réponses justes sur cinq (M9 en change un). Dans défi Q5, b « Le total des débits de tous les comptes est de 12 400 D » (oubli de l'achat à crédit, faux) ; clé a, d ; l'explication donne déjà 13 500 D.
- **m6. `cours.md`, premier `::: verifie`** : la porte confiée entre bien dans l'atelier, un élève peut répondre oui. Ajouter à la réponse : « La porte reste au client : elle n'est ni achetée ni vendue. »
- **m7. `cours.md`, deuxième `::: verifie`** : « pour l'atelier, côté transporteur » se lit mal. Écrire « Pour l'atelier, quelle est la nature des deux flux échangés avec le transporteur ? »
- **m8. `cours.md`, tableau provisoire/définitif** : « stocks » est provisoire, « achats de marchandises » est une charge ; rien ne relie les deux. Ajouter après le tableau : « Une marchandise achetée s'inscrit en charge, car elle sera vite vendue ; celle qui reste en magasin forme un stock, un actif. »
- **m9. Formulations** : révision Q5 e, « Le loyer encaissé pour un coin prêté à un voisin » : écrire « loué » (un prêt n'a pas de loyer). Défi Q3, « 200 D de tabac reçus à crédit » : écrire « 200 D de boissons reçues à crédit » (public mineur).

## Revérification

2026-12-25, même auditeur, chapitre corrigé par son auteur. **Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 1 MINOR facultatif.

- **Points de l'audit** : B1, M1 à M9 et m1 à m9 contrôlés un par un dans les fichiers, tous corrigés. Rangs changés : pratique Q4 à Q6 (ancien Q6 en Q4), boss Q2 et Q3 échangées ; la difficulté reste croissante dans chaque fichier.
- **Questions réécrites, refaites avant lecture des clés** (17) : quiz Q1 b, Q4 a, Q5 a, Q6 b ; pratique Q1 a, Q2 a-b-d, Q4 a-b-c-d, Q6 b ; boss Q2 a-b-c, Q3 d, Q6 b ; révision Q1 (4 paires), Q5 a-d, Q6 a ; défi Q2 1 400 D, Q5 a-d, Q6 c. Toutes conformes, une seule réponse défendable à chaque fois. Limite : j'avais proposé moi-même la plupart de ces énoncés, ce n'est donc plus un regard neuf.
- Révision Q4 et défi Q4 : seule l'étiquette a été retirée, énoncé et clé inchangés et justes.
- **Cours et résumé** : « Rembourser » enseigné dans les deux ; nouveau `::: verifie` juste (Banque ressource, Emprunts emploi) ; phrase stock / charge sans contradiction avec le tableau.
- **Mesures** : 14 QCM, 16 questions hors QCM ; clé strictement la plus longue 1/14 (7 %, défi Q4), la plus courte 2/14.
- **Gates** : `content:check` et `content:figures:check` verts ; `content:tranche` : 0 paire proche, 0 gabarit ; `content:qa:strict` : seulement « not declared », à lever par la fusion des étiquettes avant livraison.
- **MINOR facultatif** : révision Q1 (« Elle achète une voiture-école ») est proche du camion du dernier `::: verifie`. Y remplacer « un camion acheté » par « des étagères achetées pour l'atelier », et dans la réponse « Le camion dure » par « Les étagères durent ».
