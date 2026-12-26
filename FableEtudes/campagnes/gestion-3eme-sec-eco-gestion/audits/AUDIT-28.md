# AUDIT-28 : `28-objectifs-fonction-financiere`

2026-12-26, auditeur en contexte vierge. 30 questions résolues sans clés, puis comparées : **30 clés sur 30 retrouvées**.
**1 BLOCKER, 15 MAJOR, 12 MINOR.** Verdict : **à corriger avant livraison**. Le cours, le résumé et la figure sont justes et fidèles ;
les défauts sont presque tous dans les questions (rejeu du cours, énoncé qui donne la clé).

Mesures : 19 QCM, 9 `multi`, 2 `matching`. Clé la plus longue 0/19, la plus courte 2/19 ; positions a 5, b 4, c 5, d 5.
`content:check` et `qa:strict` : rien d'autre que les étiquettes « not declared » (fusion à venir) ; `figures:check` : rien.

## Points demandés

- **Boss Q1** : rejeu confirmé de l'exemple et du piège de la boulangerie (M7).
- **Indépendance** : quiz Q4, défi Q1 (offre 4) et défi Q4 (option e) reprennent toutes le `verifie` « le prêteur décide des produits ». On garde la
  notion dans le quiz Q4 (question inversée) et le défi Q1, on la retire du défi Q4 (M1, M12, M14).
- **Test du voisin** : quiz Q4, pratique Q5 et révision Q4 échouent (M1, M5, M11), avec d'autres.
- **Définitions usuelles** : coût des fonds, rentabilité, tiers, équilibre financier sont justes et ne sont pas attribuées au manuel. Une précision : m9.
- **`matching`** : une seule association possible dans les deux. Révision Q1 : à garder. Défi Q3 : se résout par les mots (M13).
- **Chapitres 29 à 33 et Bac** : ni calcul d'intérêt, ni moyens de financement détaillés, ni bilan. Aucune question identique dans 01, 02, 23, 29 ni au
  Bac (énoncés comparés). Le Bac 22 (révision Q5) dit que l'emprunt réduit l'autonomie : c'est ce qui fragilise le quiz Q4.
- **Entreprises réelles** : aucune nommée, mais « une cimenterie de Gabès » en désigne une vraie (m1). **Tableau Markdown dans un énoncé** : aucun.
- **Figure** rendue et regardée : quatre doubles flèches, conforme au schéma du manuel, lisible, rien de coupé, aucune clé révélée (m10, détail).

## BLOCKER

**B1. `quiz` Q6 : deux réponses défendables.** « Une presse achetée en double n'a jamais été branchée » ne prouve pas non plus un excès de capitaux : l'achat peut être une erreur, payée par une entreprise qui manque d'argent. Seule l'option c change.
Remplacer (mcq, d2, clé **a**) : « Une briqueterie de Mahdia examine son argent. Quel fait, à lui seul, ne prouve pas un excès de capitaux ? »

- a La caisse est très remplie la veille du jour de paie
- b Une somme empruntée reste depuis un an sans projet
- c La somme reçue vaut le double de ce que le projet demande
- d Des achats inutiles se font car il reste de l'argent

Explication : « Il y a excès quand les capitaux dépassent les besoins. La veille de la paie, une caisse remplie répond à un besoin proche. Les trois autres faits montrent de l'argent au-delà du besoin. » Étiquette : `exces-et-manque-mal-juges` sur b, c, d.

## MAJOR

**M1. `quiz` Q4 : `verifie` de l'indépendance rejoué.** Le mot courant « indépendance » suffit à trouver la clé. De plus, « tout devoir à une seule banque » se défend comme une dépendance.
Remplacer (mcq, d2, clé **d**) : « Une société de Nabeul étudie un prêt. Le prêteur pose une condition. Laquelle respecte l'indépendance de la société ? »

- a Acheter toutes ses matières à une entreprise du prêteur
- b Demander son accord avant d'embaucher un salarié
- c Ne plus vendre aux magasins qui concurrencent le prêteur
- d Lui envoyer chaque mois un relevé des sommes dépensées

Explication : « L'indépendance se perd quand un tiers dicte l'activité : ici, le choix des fournisseurs, des salariés ou des clients. Informer le prêteur de l'emploi des fonds ne lui donne aucune décision. »

**M2. `quiz` Q5 : la clé est incomplète.** La rentabilité compare le gain à l'argent engagé : il faut donc aussi la facture (option a). La question inverse en outre le `verifie` du camion.
Remplacer (mcq, d2, clé **b**) : « Un transporteur de Bizerte a ouvert deux lignes d'autocar. Chacune rapporte 6 000 D par an, une fois ses frais payés. La ligne du port a demandé 90 000 D de fonds, la ligne du lac 60 000 D. Que conclure sur leur rentabilité ? »

- a Les deux lignes se valent, car elles rapportent la même somme
- b La ligne du lac est la plus rentable, car elle a pris moins de fonds
- c La ligne du port est la plus rentable, car elle a reçu plus de fonds
- d Aucune n'est rentable, car les fonds ne sont pas encore récupérés

Explication : « La rentabilité compare ce que l'opération rapporte à l'argent engagé. Pour le même gain, la ligne du lac a demandé moins de fonds. Des fonds pas encore récupérés ne prouvent pas une mauvaise rentabilité. » Étiquette : `depense-crue-bien-employee` sur c.

**M3. `pratique` Q2 : l'exemple, le piège et le `verifie` des deux aspects rejoués.** Chiffrer et juger les dettes viennent de l'exemple de la scie, comparer deux banques du piège, chercher un apport du `verifie`. Les aspects restent testés au quiz Q2 et au défi Q2 ; « gérer les recettes » n'est testé nulle part.
Remplacer (multi, d1, clé **b, e**) : « Une librairie de Sfax fait le point sur le mois de mai. Coche les faits qui lui apportent une recette ce mois-ci. »

- a La banque lui verse un prêt de 10 000 D
- b Un client paie trois romans en espèces
- c Une école commande cent cahiers pour juin
- d Un associé apporte 5 000 D de plus
- e Un lycée règle les livres livrés en avril

Explication : « Une recette est une somme encaissée grâce à la vente. Le lycée paie en mai une vente d'avril : l'argent entre bien ce mois-ci. Un prêt et un apport sont des fonds, pas des ventes ; une commande n'est pas encore encaissée. »

**M4. `pratique` Q3 : même question que le quiz Q1.** « Quelle tâche n'est pas à la finance ? » reprend aussi le piège du séchoir, et fixer une livraison saute aux yeux. « Identifier » et « analyser » ne sont testés nulle part.
Remplacer (mcq, d1, clé **b**) : « Pour lancer une limonade, un directeur note : « Il nous faudra une embouteilleuse, du sucre et deux ouvriers. » Il n'écrit rien d'autre. Qu'a-t-il fait des besoins financiers ? »

- a Il a analysé les besoins, sans les identifier
- b Il a identifié les besoins, sans les analyser
- c Il a identifié et analysé tous les besoins
- d Il a satisfait les besoins, sans les contrôler

Explication : « Identifier, c'est dire lesquels : la liste est faite. Analyser, c'est dire combien, quand et pourquoi : aucune somme ni aucune date n'est notée. Rien n'est encore satisfait, car aucun argent n'est trouvé. » Étiquette : `objectifs-confondus` sur d.

**M5. `pratique` Q5 : l'énoncé donne la clé.** « Sans comparer, le crédit le plus coûteux » se lit directement comme « fonds au moindre coût ».
Remplacer (mcq, d1, clé **c**) : « Le patron d'une menuiserie a négocié une scie à 9 000 D au lieu de 11 000 D. Il va emprunter les 9 000 D et dit : « J'ai donc obtenu mes fonds au moindre coût. » Que lui répondre ? »

- a C'est juste : le prix de la scie est le coût des fonds
- b C'est juste, si la scie est livrée à la date prévue
- c C'est faux : il faut regarder les intérêts et les frais
- d C'est faux : il fallait attendre un prix encore plus bas

Explication : « Le coût des fonds est ce qu'on paie en plus de la somme reçue. Un bon prix d'achat réduit la somme à trouver, mais ne dit pas si le prêt choisi est le moins coûteux. » Étiquette : `besoin-mal-delimite` sur a.

**M6. `pratique` Q6 : les faits se nomment eux-mêmes.** « Laissé faute d'argent » est la définition du manque ; les trois autres options ne ressemblent pas à un manque.
Remplacer (multi, d1, clé **b, d**) : « Une conserverie de Nabeul fait le point sur son année. Coche les faits qui signalent un manque de capitaux. »

- a Une machine est arrêtée : la pièce n'est plus fabriquée
- b Les ouvriers attendent leur paie depuis trois semaines
- c Un contrat est refusé : son prix ne couvre pas les frais
- d Un atelier bradé est laissé : aucune banque n'a prêté
- e Une grosse somme empruntée attend sur le compte

Explication : « Le manque se voit quand l'argent empêche de payer l'activité ou de saisir une occasion. La pièce introuvable et le contrat à perte ont une autre cause. Une somme qui attend évoque plutôt un excès. »

**M7. `boss` Q1 : l'exemple de la boulangerie rejoué.** Même suite : somme prévue, total égal, une part détournée ; la phrase du directeur est celle du piège. L'option b contredit l'énoncé (presse : 30 000 et 30 000). On prend le cas inverse.
Remplacer (mcq, d3, clé **c**) : « Une fabrique de chaussures a emprunté 50 000 D. Voici le suivi :\n• presse : 30 000 D prévus, 30 000 D dépensés ;\n• cuir : 20 000 D prévus, 15 000 D dépensés, car le prix a baissé ; toute la quantité prévue est livrée ;\n• 5 000 D rendus à la banque.\nLe directeur dit : « Tout n'est pas dépensé, les fonds sont donc mal utilisés. » Que répondre ? »

- a Il a raison, car des fonds empruntés doivent être dépensés en entier
- b Il a raison, car le cuir a reçu moins que la somme prévue pour lui
- c Il a tort, car les achats prévus sont faits et rien n'est détourné
- d Il a tort, car une dépense plus faible prouve la rentabilité des fonds

Explication : « Contrôler l'utilisation, c'est vérifier que l'argent a servi à ce qui était prévu. Presse et cuir sont là, le reste est rendu. La rentabilité est une autre question : il faudra voir ce que l'opération rapporte. » Étiquette : `depense-crue-bien-employee` sur a ; `objectifs-confondus` sur d.

**M8. `boss` Q2 : la clé se voit à sa forme.** Trois options commencent par « Il faudra », la clé est la seule différente. Même énoncé, options à la même forme.
Remplacer (mcq, d3, clé **d**) : « Une laiterie a déterminé la somme à dépenser pour doubler sa production de yaourts. Arrivent ensuite quatre nouvelles. Laquelle ne change pas ce que le projet doit acheter et payer pour démarrer ? »

- a Le local de la nouvelle cuve devra être aménagé
- b Le lait sera acheté en quantité double chaque semaine
- c L'emballage occupera deux ouvriers de plus
- d Le prêt viendra d'une banque aux intérêts plus bas

Explication : « Le local, le lait et les salaires ajoutent des sommes à dépenser. Un intérêt plus faible rend les fonds moins coûteux, sans changer ce que le projet doit acheter et payer. » Étiquette : `besoin-mal-delimite` sur a, b, c.

**M9. `boss` Q5 : exemple des huileries et `verifie` de la confiserie mis bout à bout.** 90 000 D empruntés pour un projet plus petit, puis une commande refusée faute d'argent : les deux réponses sont dans le cours.
Remplacer (multi, d3, clé **a, d**) : « Un glacier de Sousse écrit seulement à sa banque : « Nous avons besoin de 60 000 D pour acheter une chambre froide. » Coche les questions qui manquent encore pour bien déterminer ce besoin. »

- a À quelle date la chambre froide devra-t-elle être payée ?
- b À quel bien la somme demandée est-elle destinée ?
- c Quelle banque demande le moins d'intérêts ?
- d Quelle électricité faudra-t-il payer pour la faire marcher ?
- e Quelles recettes la chambre froide a-t-elle déjà apportées ?

Explication : « Déterminer, c'est dire combien, quand et pourquoi, en comptant l'équipement et son fonctionnement. Le bien est déjà nommé. Comparer les intérêts sert à satisfaire le besoin ; regarder les recettes obtenues sert à contrôler. »

**M10. `boss` Q6 : l'énoncé contient la clé.** « Reste sur son compte et lui coûte des intérêts chaque mois » devient « l'argent dort des mois et coûte ». L'option c (la banque prend le contrôle) est absurde.
Remplacer (mcq, d3, clé **b**) : « Un traiteur de Tunis doit payer un camion frigorifique en décembre. Le prix est fixé. Dès avril, il emprunte exactement cette somme et la garde sur son compte. Que reprocher à ce choix ? »

- a Le besoin n'a pas été déterminé avant l'emprunt
- b Des mois d'intérêts sont payés sans utilité
- c Les fonds risquent d'arriver trop tard en décembre
- d Rien : l'argent sera là le jour où il faudra payer

Explication : « Le moment opportun exclut le retard, et aussi une avance inutile : d'avril à décembre, l'emprunt coûte sans servir. Le besoin, lui, est bien déterminé : le prix et la date sont connus. » Étiquette : `objectifs-confondus` sur a, c ; `financement-juge-sur-un-critere` sur d.

**M11. `révision` Q4 : le bon sens suffit.** « Réserver de quoi payer chaque mois » est la seule conduite raisonnable, et la caisse remplie avant une dépense est déjà le quiz Q6.
Remplacer (mcq, d2, clé **a**) : « Une école de langues de Sfax encaisse toutes ses recettes en septembre. Sur l'année, elles dépassent ses dépenses, et elle n'a aucun emprunt. Pourtant, chaque année en mai, elle paie ses salariés en retard. Quel est le diagnostic ? »

- a Ses fonds ne sont pas assurés régulièrement
- b Ses fonds de septembre sont en excès
- c Son activité n'est pas assez rentable sur l'année
- d Ses fonds lui coûtent trop d'intérêts

Explication : « L'argent suffit sur l'année, mais il manque en mai : la fonction financière doit assurer les fonds régulièrement. La somme de septembre n'est pas un excès, car elle doit couvrir les mois suivants. » Étiquette : `exces-et-manque-mal-juges` sur b ; `objectifs-confondus` sur c, d.

**M12. `défi` Q1 : le critère d'indépendance est donné deux fois, avec les mots du `verifie`.** « Veut garder le choix de ses produits » puis « le prêteur choisira
les produits ». La structure à quatre critères est bonne : garder options, clé **a** et étiquettes, et modifier trois passages :

- début : « Une usine de Siliana doit payer 90 000 D de matériel le 1er mars. Voici quatre offres : » ;
- offre 4 : « 90 000 D le 20 février, coût 6 000 D, le prêteur fixera la liste des clients à livrer. » ;
- fin : « Aucune offre ne se cumule. Laquelle respecte tous les objectifs de la fonction financière ? »

**M13. `défi` Q3 : les paires se trouvent par les mots.** « Versé après la date » et « arrivent trop tard », « se vend trop peu » et « trop peu rentable ».
Remplacer (matching, d3) : « Quatre ateliers de Tataouine ont chacun un problème d'argent. Associe chaque histoire à l'objectif que leur fonction financière a manqué. »

- l1 Le tour est acheté, puis on découvre qu'il faut un ouvrier de plus → r1 Déterminer les besoins
- l2 La camionnette achetée pour les livraisons sert aux vacances du gérant → r2 Contrôler l'utilisation des fonds
- l3 Le four est livré et à payer en mars, la banque verse en mai → r3 Satisfaire les besoins au moment opportun
- l4 Nul ne sait ce que rapporte la machine achetée il y a trois ans → r4 Contrôler la rentabilité des fonds

Explication : « Le salaire de l'ouvrier faisait partie du besoin. La camionnette n'a pas servi à ce qui était prévu. L'argent du four arrive après la date de paiement.
Sans suivre les recettes de la machine, on ne peut pas juger sa rentabilité. »

**M14. `défi` Q4 : l'énoncé donne la clé b, et l'option e copie le `verifie`.** « Il n'a rien prévu pour leur nourriture » dit déjà que cette part manque.
Remplacer (multi, d3, clé **b, d**) : « Un éleveur de Zaghouan veut une nouvelle bergerie et cinquante brebis, à garder dix ans. Voici tout son dossier :\n• le prix de la construction et celui des brebis ;\n• l'accord d'une banque, la première consultée, qui versera la somme avant le début des travaux.\nCoche les constats exacts. »

- a Le besoin est complet, puisque les biens durables sont comptés
- b L'argent pour nourrir et soigner les brebis reste à prévoir
- c L'achat des brebis est un besoin d'exploitation courante
- d La date prévue par la banque convient aux travaux
- e Le moindre coût est assuré, puisque la banque a accepté

Explication : « Nourrir et soigner reviennent sans cesse : c'est de l'exploitation courante, absente du dossier. Les brebis, gardées dix ans, sont un investissement. La date convient, mais une seule banque consultée ne permet pas de juger le coût. »

**M15. `défi` Q5 : l'énoncé donne la clé.** « Personne n'a jamais comparé ses recettes à l'argent reçu » est la définition du contrôle de rentabilité, et « refuser toute commande à la boulangerie » est absurde. La société n'est pas décrite.
Remplacer (mcq, d3, clé **d**) : « Une société de Médenine tient une boulangerie et un kiosque :\n• depuis un an, le kiosque vend moins qu'il ne coûte ;\n• chaque trimestre, il reçoit de nouveau la même somme ;\n• la boulangerie n'a maintenant plus de quoi acheter sa farine.\nQuelle mesure, prise dès le début, aurait évité cette situation ? »

- a Emprunter à l'avance de quoi acheter la farine
- b Verser sa somme au kiosque avant chaque trimestre
- c Chercher une banque moins chère pour la société
- d Comparer les recettes du kiosque à ses fonds

Explication : « Ce contrôle de la rentabilité aurait montré que le kiosque perdait de l'argent, avant qu'il ne prive la boulangerie. Emprunter soulage le manque sans corriger sa cause ; la date et le coût des fonds ne sont pas en jeu. » Étiquette : `objectifs-confondus` sur a, b, c.

## MINOR

- **m1. `quiz` Q1** : une cimenterie existe réellement à Gabès. Écrire « Dans une tuilerie de Testour », options « Fixer le prix de vente d'un lot de tuiles », « Négocier le
  prix de l'argile avec le fournisseur » ; explication : « l'achat de l'argile ».
- **m2. `quiz` Q2** : la ligne 3 reprend le `verifie` (un associé). Écrire « Ligne 3 : partager la somme à emprunter entre deux banques : aspect technique. »
- **m3. `pratique` Q1, option c** : une panne ne « revient pas sans cesse », critère du cours. Écrire « L'entretien de la machine à café, fait chaque trimestre » ;
  explication : « loyer, entretien, fournitures ».
- **m4. `boss` Q3, option e** : elle redit l'énoncé. Écrire « L'offre retenue convient à la fois par son coût et par sa date » (fausse) ; clé **a, d**.
  Explication : « … le bas prix ne rattrape pas la date, donc l'offre ne convient pas. »
- **m5. `boss` Q4** : la clé est la seule à reprendre « l'été ». Options : a « Déterminer les besoins financiers » (clé), b « Contrôler la rentabilité des fonds »,
  c « Obtenir les fonds au moindre coût », d « Gérer les recettes déjà encaissées ».
- **m6. `révision` Q2** : « le nom du directeur » est absurde. Options : a « Le montant exact que le confiseur doit réunir », b « La sorte de besoin que créent les
  machines », c « La date à laquelle chaque banque verse la somme » (clé), d « Les recettes que les machines vont apporter au confiseur ».
- **m7. `révision` Q5, option e** : un choix n'est pas une somme. Écrire « Les intérêts du prêt prévu pour construire » ; explication : « Sans construction, ni ce prix ni ce prêt. »
- **m8. `défi` Q2** : la clé est le seul document nouveau et récite la définition. Options : a « Un calcul des intérêts du prêt déjà obtenu », b « Une comparaison avec
  d'autres offres de prêt », c « Une étude de la solidité de toute la société » (clé), d « Un contrôle de l'emploi de la somme prêtée ».
- **m9. `cours.md` et `resume.md`, tiers** : une banque ou une société est aussi un tiers. Écrire « une personne ou un organisme extérieur ».
- **m10. Figure** : les pointes des flèches mordent d'un ou deux pixels sur le cadre central. Lisible ; correction facultative.
- **m11. `cours.md`, dernier `retenir`** : « l'excès gaspille, le manque bloque » est absolu. Écrire « l'excès peut gaspiller, le manque peut bloquer ».
- **m12. `quiz` Q4, étiquettes actuelles** : dette longue ou prêteur unique ne relèvent pas de « juger sur un seul point ». Réglé par M1 (aucune étiquette).

## Questions gardées telles quelles

`pratique` Q4, `révision` Q1, Q3 et Q6, `défi` Q6, `quiz` Q3. Chaque distracteur y a été défendu : aucun ne tient.

## Mes remplacements, repassés aux mêmes épreuves

Seconde lecture, test du voisin et comparaison au cours faits sur chaque texte ci-dessus. Restent assez accessibles à un bon lecteur : quiz Q4 et M13 (l2, l3).
Indépendance : 2 questions (quiz Q4, défi Q1). « Gérer les recettes », « identifier / analyser » et « régulièrement » sont désormais testés.
Après corrections : 19 QCM et 11 questions hors QCM.

## Contre-audit (2026-12-26, second auditeur en contexte vierge)

**Verdict : NON LIVRABLE en l'état ; LIVRABLE dès la pose des retouches C1 à C4, sans nouvel audit.** 0 BLOCKER, 4 MAJOR, 2 MINOR.

### Vérifié

- 30 questions résolues avant lecture des clés : 30 clés sur 30 identiques. 0 clé strictement la plus longue sur 19 QCM (a 5, b 5, c 5, d 4).
- B1, M1 à M15 et les MINOR : traités, souvent avec un texte de l'auteur. Quatre questions gardent ou prennent un défaut (C1 à C4).
- **Textes de l'auteur qui tiennent** : `01-pratique` Q1 (critère « revient sans cesse » net pour chaque option) ; `02-boss` Q5 (date et électricité manquent, le bien est nommé, la banque et le livreur ne déterminent rien) ;
  `04-defi` Q1 (une seule offre passe les quatre critères), Q4 (brebis gardées dix ans, juin après mai, une seule banque consultée) et Q5 (le mot « cause » écarte l'emprunt d'avance, qui ne soigne que le manque).
- **`01-pratique` Q3** : il faut connaître la différence du cours entre « identifier » et « analyser » ; on garde, avec C6.
- **Doublons** (01, 02, 23, 29, Bac) : aucune question identique. Figure rendue : juste et lisible.

### C1 (MAJOR). `quiz` Q4 : la clé se trouve sans le cours

« Laisse à la société toutes ses décisions » remplace le mot du cours par sa définition ; trois options sont des interdictions visibles, la quatrième parle d'argent. On rend le mot « indépendance » et on inverse : trois conditions
ordinaires d'un prêt, une seule qui dicte l'activité. Remplacer (mcq, d2, clé **d**, sans étiquette) :

« Quatre prêteurs posent chacun une condition à une société de Nabeul. Laquelle porte atteinte à l'indépendance de la société ? »

- a Rembourser chaque mois, avec des frais en cas de retard
- b Payer des intérêts plus élevés que dans les autres banques
- c Montrer la facture de la machine que le prêt doit payer
- d Prendre le fournisseur de matières choisi par le prêteur

Explication : « L'indépendance se perd quand un tiers dicte l'activité : ici, le choix du fournisseur. Rembourser à date fixe, payer cher ou prouver l'emploi des fonds sont des obligations, mais la société décide toujours de ce qu'elle achète, produit et vend. »

(Longueurs : 55, 58, 55 et 56 caractères ; la clé n'est pas la plus longue.)

### C2 (MAJOR). `02-boss` Q2 : deux réponses défendables

La somme est déjà déterminée « pour doubler la production » : acheter deux fois plus de lait y est donc déjà compté, et l'option b « ne change rien » non plus. De plus « acquérir et faire fonctionner » écarte le prêt par les mots.
Remplacer (mcq, d3, clé **d**) :

« Une laiterie veut doubler sa production de yaourts. Elle a déterminé son besoin : une cuve, et le lait, les pots et l'électricité en plus. Quatre nouvelles arrivent ensuite. Laquelle ne change pas le montant de ce besoin ? »

- a Le local de la nouvelle cuve devra être aménagé
- b Le lait coûtera plus cher que le prix prévu
- c L'emballage occupera deux ouvriers de plus
- d Un associé apportera la moitié de la somme

Explication : « L'aménagement, la hausse du lait et les deux salaires ajoutent des sommes à dépenser. L'apport d'un associé est un moyen de satisfaire le besoin : il dit d'où vient l'argent, pas combien le projet demande. »
Étiquette : `gestion.finance.besoin-mal-delimite` sur a, b, c (inchangée).

(Pas d'intérêts dans la clé : ils sont comptés comme un besoin d'argent dans `03-revision` Q5.)

### C3 (MAJOR). `03-revision` Q4 : le cas est impossible

Si les recettes de septembre dépassent les dépenses de toute l'année, l'argent suffit encore en mai. Un retard « chaque année en mai » suppose que l'argent est parti ailleurs : gaspillage (option b) ou mauvais emploi deviennent défendables.
Remplacer par une activité qui dépense avant sa première recette (mcq, d2, clé **a**) :

« Une école de langues de Sfax ouvre en janvier. Ses élèves la paieront seulement en juin. Sur l'année, ses recettes dépasseront ses dépenses. Pourtant, dès avril, elle paie ses salariés en retard. Quel diagnostic ces faits montrent-ils ? »

- a Ses fonds ne sont pas assurés régulièrement
- b Ses fonds ne servent pas à ce qui était prévu
- c Son activité rapporte trop peu sur l'année
- d Ses fonds sont obtenus à un coût trop élevé

Explication : « L'argent suffira sur l'année, mais il manque avant juin : la fonction financière doit assurer les fonds régulièrement, donc aussi pendant les mois sans recettes. Rien n'est dit sur l'emploi des fonds ni sur leur coût. »
Étiquette : `gestion.finance.objectifs-confondus` sur b, c, d (retirer `exces-et-manque-mal-juges` de b).

### C4 (MAJOR). `04-defi` Q3 : exemples du cours rejoués, paires trouvées par les mots

« La camionnette sert aux vacances du gérant » est l'exemple de la boulangerie (« la voiture personnelle du patron ») ; « il faut un ouvrier de plus » est celui de la presse ; « ce que rapporte » et « en mars… en mai » nomment leur objectif.
Garder l'énoncé, r1 à r4, les paires et la difficulté 3 ; remplacer les quatre histoires, où un point réussi masque le point manqué :

- l1 (→ r1 Déterminer) : « Une tannerie obtient vite et à bas coût l'argent d'une cuve. À la livraison, elle découvre le prix du raccordement à l'eau. »
- l2 (→ r2 Utilisation) : « Une vannerie reçoit à temps l'argent de son osier. Sa vitrine est refaite à neuf, mais l'osier n'est toujours pas acheté. »
- l3 (→ r3 Moment opportun) : « Une poterie a bien chiffré son four et choisi le prêt le moins cher. Le four est là, mais son vendeur attend encore l'argent de la banque. »
- l4 (→ r4 Rentabilité) : « Une forge a payé son marteau mécanique avec l'argent prévu pour lui. Elle ignore si les pièces vendues justifient cette dépense. »

Explication : « Le raccordement faisait partie du besoin : il était mal déterminé. L'argent de l'osier a payé une vitrine : l'utilisation n'est pas contrôlée. Le prêt de la poterie est bon marché, mais il arrive trop tard. La forge a bien utilisé ses fonds, sans suivre leur rentabilité. »

### C5 (MINOR). `cours.md`, « satisfaire, à temps et au moindre coût » : « régulièrement » n'est pas expliqué

`03-revision` Q4 repose sur ce mot. Première phrase de la définition :

« La fonction financière doit **satisfaire les besoins financiers** en assurant **régulièrement** (toute l'année, même les mois sans recettes) les fonds nécessaires. »

### C6 (MINOR). `01-pratique` Q3 : « deux ouvriers » répond déjà à « combien »

Écrire dans l'énoncé : « Il nous faudra une embouteilleuse, du sucre et des ouvriers. » Options, clé **b** et explication inchangées.
