# AUDIT-23 : `23-objectifs-ressources-humaines`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; les calculs sont refaits par script :
**30 clés sur 30 retrouvées, une seule lecture par énoncé. 0 BLOCKER, 23 MAJOR, 11 MINOR.**
Verdict : **à corriger avant livraison**. Le cours est juste et fidèle ; ce sont les questions qui pèchent : bon sens ou énoncé qui donne la clé, et
exemples du cours rejoués.

Mesures : 13 QCM, 9 `numeric`, 7 `multi`, 1 `matching`. Clé la plus longue 1/13 (8 %) ; positions a 5, b 3, c 3, d 2. `content:check` passe ;
`qa:strict` : seulement les étiquettes « not declared » (fusion à venir) ; `figures:check` : rien.

## Points demandés

- **« Seuil de pertes » (3 000 ÷ 25 = 120)** : absent de la source, qui dit « aucun compte, aucun taux, aucun calcul dans cette section ». Ce n'est pas le
  coût d'absentéisme du Bac. C'est la division du seuil de rentabilité (montant fixe ÷ gain par unité, ch. 09 du Bac), sans son nom. **À retirer** (M1), ainsi
  que le **boss Q5**, qui ne calcule pas de seuil mais compare une perte à une économie (M15).
- **9 questions chiffrées** : 5 ; 2 ; 4 ; 4 ; 3 ; 900 ; 52 ; 3 ; 2, toutes confirmées. C'est trop pour une section sans calcul, et cinq se font sans
  notion ou rejouent un exemple. Il en reste 5 après corrections : quiz Q4, pratique Q6, boss Q2 et Q6, défi Q2.
- **Bon sens** : quiz Q1, pratique Q1 et Q4, révision Q6 confirmés (M3, M8, M10, M18), plus quiz Q3, Q5, Q6, révision Q1, Q4, défi Q3, Q5, Q6.
- **Pratique Q5 et quiz Q2** : doublon, avec le `verifie` des fours. Garder le quiz Q2, remplacer la pratique Q5 (M11).
- **Chapitres 24 à 27** : formation et paie non anticipées ; calculs de besoins en pratique Q6 et défi Q1 (M12, M19). **Bac** : boss Q1 (M13).
  Aucun autre doublon avec 01, 10, 15 et le Bac (énoncés comparés).
- **Marques** : Lumivolt existe (m1). **Tableau Markdown dans un énoncé** : aucun.
- **Figure** rendue et regardée : juste, lisible, rien de coupé ni de superposé, aucune clé révélée.

## MAJOR

**M1. `cours.md`, exemple « Une économie qui peut coûter cher » : calcul de seuil hors source.** Remplacer tout le bloc par :

```
::: exemple Une économie qui peut coûter cher
Sucrelys pense ne pas remplacer une ouvrière habile qui s'en va.

1. Le capital financier semble y gagner : un salaire de moins à verser.
2. Le capital humain y perd : son savoir-faire part avec elle.
3. Le capital technique ne change pas, mais les machines seront moins bien utilisées.
4. Avant de décider, le patron compare donc l'économie et tout ce qui sera perdu.

:::
```

**M2. `cours.md` : une raison de l'évolution manque, et la révision Q3 (option e) la teste.** La Synthèse explique le changement par la place des
travailleurs ; le cours ne le dit pas. Après « **directeur des ressources humaines**. », ajouter : « La raison : la place des travailleurs dans l'entreprise a
changé. Leur qualification et leur motivation sont devenues essentielles, et le facteur humain est entré dans l'organisation. »

**M3. `quiz` Q1 : l'exemple « La journée de M. Karim » rejoué.** Congé, respect de la loi, sanction : ce sont les trois lignes de l'exemple, et la loi sur les horaires est aussi dans le `verifie`. Les deux intrus se trahissent par le futur (« préparer », « dans quatre ans »).
Remplacer (mcq, d1, clé **c**) : « Une société de transport de Gabès dit être passée de la fonction « personnel » à la fonction « Ressources Humaines ». Quel changement le montre le mieux ? »

- a Les demandes de congé passent désormais par un logiciel
- b Le règlement est désormais affiché dans tous les bus
- c Chacun parle une fois par an du poste qu'il vise
- d Un juriste relit désormais tous les contrats signés

Explication : « Congés, règlement et contrats étaient déjà les tâches du chef du personnel : on les fait seulement mieux. Penser à la carrière de chacun est la nouveauté. » Étiquette : `fonction-reduite-a-l-administratif` sur a, b, d.

**M4. `quiz` Q3 : la clé reprend les mots de l'énoncé.** L'énoncé dit « combler ce besoin », la clé « répondre aux besoins en personnel ».
Remplacer (mcq, d2, clé **c**) : « La directrice d'une clinique de Sousse apprend que quatre infirmiers de nuit partiront l'an prochain. Elle décide dès maintenant qui tiendra ces nuits. Quelle mission des ressources humaines remplit-elle ? »

- a Administrer, car il s'agit de respecter les horaires légaux
- b Communiquer, car il s'agit de prévenir les équipes de nuit
- c Gérer, car il s'agit d'ajuster les personnes aux postes
- d Aucune, car organiser ces nuits revient à la production

Explication : « Gérer, c'est satisfaire les besoins en personnel et les aspirations. Ici, aucune règle n'est appliquée et aucune information n'est diffusée : on prépare les personnes dont les postes auront besoin. » Étiquette : `missions-confondues` sur a, b.

**M5. `quiz` Q4 : étapes 1 et 2 de l'exemple Caséor.** Postes vides puis personnes qui ne conviennent pas : même tableau, on ajoute seulement une somme. L'inconnue s'inverse.
Remplacer (numeric, d2) : « Un hôtel de Djerba a 14 postes de serveur. Il emploie 12 serveurs, un par poste. En tout, 9 postes sont tenus par une personne qui convient. Combien de serveurs employés ne conviennent pas à leur poste ? »

Clé : **3 (serveurs)**.

Explication : « 12 serveurs employés − 9 qui conviennent = 3 : c'est un manque de qualité. Les 14 − 12 = 2 postes vides sont un manque de quantité : on ne les compte pas ici. »

**M6. `quiz` Q5 : le bon sens suffit.** « Très bons soudeurs […] démissionné » répond seul à « garder les employés compétents ».
Remplacer (mcq, d2, clé **d**) : « Un directeur affirme : « Aucune démission cette année, donc l'objectif de garder est atteint. » Quel fait montre qu'il se trompe ? »

- a En juin, la meilleure vendeuse a pris sa retraite à l'âge prévu
- b Depuis mars, un poste créé pour la nouvelle ligne reste vide
- c Au bout d'un mois, un apprenti ne sait pas tenir son poste
- d En fin de contrat, le meilleur technicien a signé ailleurs

Explication : « Le technicien était compétent et a choisi de partir : il n'a pas été gardé, même sans démission. La retraite était prévue ; le poste vide et l'apprenti concernent l'objectif de trouver. » Étiquette : `objectifs-confondus` sur b, c.

**M7. `quiz` Q6 : la technologie se lit dans l'option.** Le robot et le logiciel ne figurent que dans les deux bonnes réponses. Garder la question, remplacer a, c et e pour que la technique y soit aussi.
À poser (multi, d2) : (énoncé inchangé)

- a Des heures en plus sur la machine numérique avant l'Aïd
- b Des soudeuses qui apprennent à piloter un robot de soudage
- c Des saisonniers sachant déjà conduire le robot, pour la récolte
- d Des comptables qui passent du registre papier à un logiciel
- e Des informaticiens prêtés à la caisse les jours d'affluence

Explication : « Dans les deux cas retenus, la technique change et le métier aussi, à moyen terme. L'Aïd, la récolte et l'affluence sont des hausses passagères : la machine ou le robot ne change pas. »

**M8. `01-pratique` Q1 : chaque constat contient le nom de son objectif.** « Sans rien apprendre », « ne savent pas », « sans personne », « de son plein gré » : aucune lecture du cours n'est utile.
Remplacer (matching, d2) : « Un directeur des ressources humaines de Sfax relève quatre constats. Associe chacun à l'objectif qui n'est pas atteint. »

- l1 « On ne confie rien de plus à une employée capable de diriger » → Faire progresser le personnel à potentiel
- l2 « Cinq magasiniers pour cinq postes, mais deux se trompent à chaque inventaire » → Trouver les effectifs en qualité
- l3 « Trois personnes tiennent bien leur poste, le quatrième poste attend » → Trouver les effectifs en quantité
- l4 « Deux soudeurs confirmés ont ouvert leur propre atelier » → Garder les éléments compétents

Explication : « Un poste attend : quantité. Des erreurs répétées sur un poste tenu : qualité. Des soudeurs confirmés partis : garder. Une employée capable de plus, laissée au même point : faire progresser. »

**M9. `01-pratique` Q3 : 3 × 2 − 4, sans aucune notion de gestion.** La différence qualification / compétence, définie dans le cours, n'est testée nulle part.
Remplacer (mcq, d1, clé **a**) : « Nizar a un diplôme de technicien du froid, mais reste sans solution devant une chambre froide en panne. Fethi n'a aucun diplôme et la répare. Qu'est-ce que cette panne montre ? »

- a Nizar a la qualification, Fethi la compétence
- b Nizar a la compétence, Fethi la qualification
- c Nizar a le potentiel, Fethi la qualification
- d Nizar a la compétence, Fethi le potentiel

Explication : « La qualification est la formation reconnue : Nizar l'a. La compétence est ce que l'on sait réellement faire : Fethi la montre. »

**M10. `01-pratique` Q4 : le bon sens suffit, et le `::: piege` de l'ancienneté est rejoué.** « Refuse d'apprendre », « peine », « se perd » éliminent trois options ; « apprend vite » est la définition.
Remplacer (mcq, d1, clé **b**) : « Un grossiste de Gafsa veut savoir si Olfa, magasinière, a un fort potentiel. Quel fait le renseigne le mieux ? »

- a Sa note au dernier inventaire, la meilleure de l'équipe
- b Sa réussite à la caisse, un poste nouveau pour elle
- c Son diplôme, plus élevé que celui de son chef
- d Ses neuf années de présence sans un seul retard

Explication : « Le potentiel est la capacité d'apprendre et d'assumer davantage : réussir à un poste nouveau la montre. L'inventaire mesure son travail actuel ; le diplôme et la présence ne disent rien de ce qu'elle peut apprendre. »

**M11. `01-pratique` Q5 : troisième question sur le capital humain, avec les mots de la définition.** `verifie`, quiz Q2 et celle-ci classent la même chose ; « envie de bien faire » et « qualification » sont recopiés du cours. Garder le quiz Q2, meilleur. « Concilier le social et l'économique », dans « À retenir », n'est jamais testé.
Remplacer (mcq, d1, clé **c**) : « Une entreprise de Béja note l'effet de quatre décisions. Laquelle concilie le social et l'économique ? »

- a Prime de fête : salariés contents, bénéfice réduit de 4 000 D
- b Pauses supprimées : équipe épuisée, bénéfice accru de 6 000 D
- c Sièges réglables : dos soulagés, bénéfice accru de 2 000 D
- d Machine neuve : travail inchangé, bénéfice accru de 5 000 D

Explication : « Concilier, c'est servir à la fois les personnes et les résultats. Les sièges font les deux. La prime ne sert que les personnes ; les deux autres décisions ne servent que le bénéfice. » Étiquette : `personnel-vu-comme-cout` sur b.

**M12. `01-pratique` Q6 : étapes 3 et 4 de l'exemple Caséor.** Rendement, division, arrondi au supérieur : même suite, plus une soustraction ; c'est aussi un calcul d'embauche (ch. 24). Garder le rendement, inverser l'inconnue.
Remplacer (numeric, d2) : « Une vannerie de Nabeul emploie 8 artisans qui font ensemble 320 couffins par semaine, à parts égales. Les commandes montent à 360 couffins par semaine et elle n'embauche pas. De combien de couffins par semaine doit augmenter le rendement de chaque artisan ? »

Clé : **5 (couffins)**.

Explication : « Rendement actuel : 320 ÷ 8 = 40 couffins. Rendement nécessaire : 360 ÷ 8 = 45. Hausse : 45 − 40 = 5 couffins par artisan et par semaine. »

**M13. `02-boss` Q1 : le programme du Bac est anticipé.** Juger chaque catégorie à part, malgré un total excédentaire, est le `::: piege` « Compenser les catégories entre elles » du Bac (ch. 16) ; la fiche classe les écarts en ⛔. Les deux finalités ne sont presque pas testées.
Remplacer (mcq, d3, clé **d**) : « Bilan d'une année dans une usine :\n• le bénéfice augmente de 10 % ;\n• les cadences sont relevées sans discussion ;\n• six ouvriers compétents démissionnent, épuisés.\nQuelle lecture est exacte ? »

- a Finalité sociale atteinte, finalité financière négligée
- b Les deux finalités atteintes, car le bénéfice augmente
- c Aucune finalité atteinte, car des ouvriers sont partis
- d Finalité financière atteinte, finalité sociale négligée

Explication : « Le bénéfice monte : la finalité financière est servie. L'épuisement et les départs montrent que les besoins des personnes ne le sont pas. L'une peut avancer sans l'autre. »

**M14. `02-boss` Q2 : l'exemple Encrelys rejoué.** Retraite, fin de stage, démissions et renvoi pour vol : les mêmes cas, jusqu'au vol. Des faits à la place des étiquettes.
Remplacer (numeric, d3) : « Une société veut mesurer l'objectif « garder les employés compétents ». Mouvements de l'année :\n• Hédi, régleur sans aucune erreur, part ouvrir son affaire ;\n• Mouna, caissière aux erreurs répétées malgré l'aide reçue, démissionne ;\n• Skander, chauffeur sans accident en huit ans, part pour de meilleurs horaires ;\n• Rafik, magasinier efficace, atteint l'âge de la retraite ;\n• Ines, dessinatrice très demandée, passe dans un autre atelier de la société ;\n• Walid, soudeur dont aucune pièce n'est refusée, signe chez un rival.\nCombien de ces mouvements montrent un échec de cet objectif ? »

Clé : **3 (mouvements)**.

Explication : « Hédi, Skander et Walid sont compétents et ont choisi de quitter la société : 3 échecs. Mouna ne tenait pas son poste, le départ de Rafik était prévu, Ines reste dans la société. »

**M15. `02-boss` Q5 : le `::: piege` « compter l'économie sans compter la perte » mis en chiffres.** Voir M1. L'énoncé donne les deux montants et l'ordre du calcul ; aucune notion n'est nécessaire.
Remplacer (mcq, d3, clé **b**) : « Une conserverie remplace un technicien expérimenté par deux débutants, payés à eux deux le même salaire. Le directeur dit : « Même dépense, une personne de plus : nous y gagnons. » Que penser de ce raisonnement ? »

- a Il est juste, car le capital financier n'a pas diminué
- b Il oublie le savoir-faire parti avec le technicien
- c Il est juste, car l'effectif a augmenté d'une personne
- d Il oublie que deux personnes ne tiennent pas un poste

Explication : « La dépense est la même et l'effectif monte, mais le capital humain comprend aussi le savoir-faire. Celui du technicien est parti ; deux débutants ne l'apportent pas tout de suite. » Étiquette : `personnel-vu-comme-cout` sur a ; `quantite-qualite-confondues` sur c.

**M16. `03-revision` Q1 : le bon sens suffit.** « Laisse […] sans rien leur faire apprendre […] à craindre » : « aucune », « meilleure » et « réussite » s'éliminent seuls.
Remplacer (mcq, d2, clé **c**) : « Une société de Tunis nomme ses trois meilleurs soudeurs chefs d'équipe, et ils réussissent. Personne ne les remplace à la soudure. Quel objectif reste à atteindre ? »

- a Garder : les trois soudeurs ne tiennent plus leur poste
- b Faire progresser : les trois chefs sont des débutants
- c Trouver : trois postes de soudure restent vides
- d Aucun : l'effectif de la société n'a pas diminué

Explication : « Les trois soudeurs ont progressé et sont toujours dans la société. Mais leurs anciens postes sont vides : il manque trois personnes, en quantité. » Étiquette : `objectifs-confondus` sur a, b ; `quantite-qualite-confondues` sur d.

**M17. `03-revision` Q4 : le bon sens suffit.** « Pour payer moins » et « pour aller vite » signalent les deux intrus. L'étiquette `personnel-vu-comme-cout`, créée pour ce chapitre, n'est posée nulle part.
Remplacer (mcq, d2, clé **d**) : « Un supermarché de Bizerte veut améliorer son résultat. Quatre responsables défendent leur idée. Laquelle traite le personnel comme une ressource à optimiser ? »

- a « Formons moins : un salarié formé demande ensuite plus »
- b « Gardons chacun à sa place : changer fait perdre du temps »
- c « Versons une prime : un salarié content coûte moins cher »
- d « Confions les commandes au rayon : il connaît ses clients »

Explication : « Optimiser, c'est utiliser au mieux ce que les personnes savent : le rayon connaît ses clients, on s'en sert. Les autres idées cherchent d'abord à éviter une dépense ou une perte de temps. » Étiquette : `personnel-vu-comme-cout` sur a, c.

**M18. `03-revision` Q6 : l'énoncé donne la réponse.** « Les soudeurs qualifiés sont rares » : la recherche est donc difficile.
Remplacer (mcq, d2, clé **b**) : « Une chaudronnerie veut embaucher huit soudeurs. La région compte 900 demandeurs d'emploi, dont cinq soudeurs, et trois autres usines en cherchent aussi. Que peut conclure le directeur ? »

- a Un choix large : 900 personnes pour huit postes
- b Une pénurie : cinq soudeurs pour quatre usines
- c Un manque de postes : 900 personnes sans emploi
- d Un objectif presque atteint : cinq soudeurs sur huit

Explication : « Une pénurie est un manque de personnes ayant un savoir-faire demandé. Le nombre total de demandeurs ne compte pas : seuls cinq savent souder, et quatre usines les veulent. » Étiquette : `quantite-qualite-confondues` sur a.

**M19. `04-defi` Q1 : l'exemple Lumivolt rechiffré, et un besoin de recrutement.** Postes, personnes prêtes, personnes à préparer : mêmes étapes, plus une soustraction. La fiche range ce calcul de besoins en 2.22 (chapitre 24).
Remplacer (mcq, d3, clé **b**) : « Quatre faits relevés dans une laiterie, dans le désordre :\n• deux débutants se trompent souvent au réglage ;\n• trois techniciens habiles ont démissionné ;\n• le réglage ralentit toute la laiterie ;\n• les lettres de départ disent : « cinq ans au même geste ».\nQuel objectif, manqué le premier, explique les autres faits ? »

- a Trouver en quantité, car un poste sur trois est vide
- b Faire progresser, car ils n'apprenaient plus rien
- c Trouver en qualité, car les débutants se trompent
- d Garder, car trois techniciens ont démissionné

Explication : « Tout part des cinq ans au même geste : sans progression, les techniciens partent. Des débutants les remplacent, se trompent, et le réglage devient le goulot d'étranglement. Le départ est une conséquence, pas l'origine. » Étiquette : `objectifs-confondus` sur a, c, d.

**M20. `04-defi` Q3 : l'énoncé nomme le critère.** « Garder le personnel compétent » désigne le plan qui retient les compétents. Il suffit de changer la dernière phrase.
À poser (mcq, d3) : (début inchangé) « Quel plan sert le mieux le deuxième objectif de la fonction Ressources Humaines ? »

Clé : **a (options inchangées)**.

Explication : « Le deuxième objectif est de garder les meilleurs éléments. Avec X, […] » (suite inchangée).

**M21. `04-defi` Q4 : le portrait donne les noms, pas les faits (leçon 3).** « Loi respectée », « une personne qui convient », « n'apprennent rien » recopient les définitions.
Remplacer (multi, d3, clé **a, c, e**) : « Portrait d'une société de 30 postes :\n• 30 titulaires, dont un que les clients refusent pour ses erreurs ;\n• les déclarations sociales partent toujours à temps ;\n• deux jeunes très doués font la même tâche depuis quatre ans ;\n• aucun départ depuis deux ans.\nCoche les constats exacts. »

- a Les effectifs suffisent en quantité, mais pas tout à fait en qualité
- b Il manque une personne en quantité, car un titulaire ne convient pas
- c La mission d'administrer est assurée pour les déclarations
- d L'objectif de faire progresser est atteint, puisque personne ne part
- e L'absence de départs ne prouve pas que tous les objectifs sont atteints

Explication : « 30 titulaires pour 30 postes : la quantité y est, la qualité manque sur un poste. Les déclarations relèvent d'administrer. Les deux jeunes n'avancent pas : garder ne suffit pas à faire progresser. »

**M22. `04-defi` Q5 : le bon sens suffit.** Six serveurs de plus deux mois par an : la réponse vient sans le cours, et l'étape 4 de l'exemple Lumivolt dit la même chose. Combiner les deux horizons.
Remplacer (mcq, d3, clé **c**) : « Une imprimerie a deux besoins. Chaque décembre, il lui faut 5 personnes de plus pour les calendriers. Et une presse numérique remplace pour toujours l'ancienne : il faudra 2 conducteurs. Les 2 conducteurs actuels peuvent apprendre à la conduire. Quel plan ajuste le mieux les ressources aux emplois ? »

- a Engager 7 permanents, capables de faire les deux travaux
- b Engager 7 saisonniers, qui reviendront chaque décembre
- c Préparer les 2 conducteurs, 5 renforts en décembre
- d Engager 2 conducteurs, garder 5 renforts toute l'année

Explication : « Décembre est une fluctuation : des renforts passagers suffisent. La presse est une mutation technologique : on fait progresser les 2 conducteurs. Les autres plans laissent un surplus ou un poste sans titulaire. »

**M23. `04-defi` Q6 : la phrase fausse se contredit elle-même.** « En embaucher une autre, c'est l'avoir gardée » est absurde pour tout lecteur.
Remplacer (mcq, d3) : « Le patron d'une agence de voyages de Hammamet raisonne en quatre phrases :\n① « Nos cinq nouveaux postes sont pourvus : la quantité est atteinte. »\n② « L'un des cinq ne parle pas l'italien, que son poste exige : la qualité ne l'est pas. »\n③ « Notre conseillère est partie chez un rival, une autre aussi bonne la remplace : l'objectif de garder est atteint. »\n④ « Un guide arrivé il y a un an apprend tout très vite : son potentiel est fort. »\nQuelle phrase est fausse ? »

Clé : **c (options inchangées)**.

Explication : « La remplaçante répond à l'objectif de trouver. Garder veut dire que la conseillère compétente serait restée dans l'agence. »

## MINOR

- **m1. `cours.md`, noms** : Lumivolt est une entreprise d'électricité réelle (Riquewihr, France) : écrire « une usine de luminaires de Sousse », et « L'usine
  prépare sa nouvelle ligne » pour le titre de l'exemple. Tissalia est proche de Tissaia, marque textile de E.Leclerc : écrire « un atelier de tissage de
  Monastir ». Rien trouvé pour Boislune, Sucrelys, Caséor et Encrelys (recherche rapide, sans registre des marques).
- **m2. `cours.md`, exemple Caséor** : le goulot, défini juste avant, n'est pas nommé. Ajouter à l'étape 3 : « Le moulage est le goulot d'étranglement. »
- **m3. `cours.md`, capital technique** : les logiciels y sont rangés, alors que le chapitre 04 en fait un investissement immatériel. Retirer « et les
  logiciels », et dans le résumé « équipement et logiciels » → « équipement ».
- **m4. `resume.md`** : la qualification, la compétence, le goulot et la pénurie manquent, alors qu'ils sont testés. Ajouter : « **Qualification** :
  formation reconnue. **Compétence** : ce que l'on sait faire. **Pénurie** : manque d'un savoir-faire. **Goulot** : ce qui limite toute la production. »
- **m5. `01-pratique` Q2** : b et d disent presque la même chose, et d est bien plus longue. d → « Il remplit la fonction RH, puisqu'il suit les salariés ».
- **m6. `02-boss` Q3** : le prix du coton est hors sujet. d → « 5 postes de guide et 5 guides qui conviennent, dont un veut d'autres horaires » (toujours
  fausse) ; explication, dernière phrase → « Les cinq guides conviennent : le souhait d'un seul ne crée pas d'inadéquation. »
- **m7. `02-boss` Q4** : seule clé strictement la plus longue. d → « Gérer les besoins et les aspirations ».
- **m8. `03-revision` Q2** : rappel direct du `retenir` ; passer en d1.
- **m9. `03-revision` Q3** : a (« dès l'origine ») et c (« a remplacé ») sont les seuls intrus et se voient. Remplacer e par « Les tâches de discipline ont
  disparu avec le nouveau nom » (fausse) ; clé **b, d** ; ajouter à l'explication « Les anciennes tâches restent. »
- **m10. `03-revision` Q5** : b, un panier offert, est faible. b → « La nommer vendeuse du mois devant l'équipe » ; explication « Le panier récompense » →
  « Le titre récompense ».
- **m11. `04-defi` Q2** : « veulent partir », puis « le quatrième s'en va » se lit difficilement. Écrire : « Quatre autres, compétents, pensaient partir :
  trois restent, un s'en va et n'est pas remplacé. »

## Après corrections

20 QCM, 5 `numeric`, 4 `multi`, 1 `matching`, soit 10 questions hors QCM (8 demandées). Clés des QCM : a 5, b 5, c 6, d 4 ; aucune clé strictement la plus
longue parmi les QCM proposés. Notions qui gagnent une question : qualification et compétence, conciliation du social et de l'économique, finalités.
Relancer `extraire.py --mesure` après la pose.

## Contre-audit

2026-12-26, second auditeur, contexte vierge, chapitre relu après correction. **Verdict : NON LIVRABLE en l'état ; LIVRABLE dès que C1 à C5 sont posées.**
0 BLOCKER, 5 MAJOR, 1 MINOR facultatif.

- **Résolution à l'aveugle** : 30 clés sur 30 retrouvées, calculs refaits par script (9 ; 5 ; 3 ; 52 ; 2).
- **Rejeux** : la formule du rendement est appliquée dans l'exemple Caséor, la pratique Q6 en cherche la hausse : pas de rejeu. L'exemple du four neuf n'est pas rejoué.
- **Doublons** : quiz Q2 et boss Q5 (C1) ; aucun avec le chapitre 24 ni avec la terminale. Les chapitres 25 à 27 n'existent pas encore : rien ici n'anticipe leur matière.
- **Cours et résumé** : justes et fidèles ; « À retenir » couvert ; tout ce qui est testé est enseigné. **Figure** rendue : juste, lisible.
- **Premier audit** : M1 à M23 et m1 à m11 traités ; les écarts de l'auteur sont justes, sauf le quiz Q3 (c6), où ils ramènent les mots de la clé dans l'énoncé.
- **Mesures** : 20 QCM, clé la plus longue 1/20 (révision Q4) ; positions a 5, b 5, c 6, d 4 ; 5 `numeric`, 4 `multi`, 1 `matching`. `qa:strict` : étiquettes non fusionnées seulement.

### MAJOR

**C1. `quiz` Q2 : doublon du boss Q5, et l'énoncé élimine deux options.** Dans les deux, un expert part avec son savoir-faire. Ici, « les presses et le compte en banque n'ont pas
changé » écarte d'emblée le technique et le financier. Garder le boss Q5 ; remplacer le quiz Q2 (mcq, d2, clé **a**) :
« Une huilerie de Mahdia vend une presse. Avec toute la somme reçue, elle fait apprendre à ses ouvriers un nouveau réglage, qu'ils maîtrisent ensuite. Entre le début et la fin,
quel capital a augmenté, et lequel a baissé ? »
- a « L'humain ; le technique a baissé »
- b « Le technique ; l'humain a baissé »
- c « Le financier ; le technique a baissé »
- d « L'humain ; le financier a baissé »

Explication : « Une presse de moins : le capital technique baisse. Un savoir-faire de plus : le capital humain augmente. L'argent est entré puis ressorti : le capital financier n'a pas
changé. » Étiquette `capitaux-confondus` sur b, c et d.

**C2. `02-boss` Q1 : se lit sans le cours, et une seule étape pour d3.** « Le bénéfice augmente », « épuisés » : la réponse est écrite. Séparer les ventes du bénéfice
(mcq, d3, clé **d**) :
« Bilan d'une année dans une usine :
• les ventes augmentent de 10 % ;
• les charges augmentent encore plus, et le bénéfice baisse ;
• chaque ouvrier a obtenu les horaires qu'il demandait ;
• deux conflits entre ateliers ont été réglés.
Quelle lecture est exacte ? »
- a « Finalité financière servie, finalité sociale en recul »
- b « Les deux finalités servies, car les ventes augmentent »
- c « Les deux finalités en recul, car le bénéfice baisse »
- d « Finalité sociale servie, finalité financière en recul »

Explication : « La finalité financière est le profit, pas les ventes : le bénéfice baisse, elle recule. Les horaires obtenus et les conflits réglés répondent aux besoins des personnes :
la finalité sociale est servie. »

**C3. `03-revision` Q4 : l'option c se défend.** Le cours place la motivation dans le capital humain : verser une prime pour avoir des salariés contents, c'est aussi optimiser la
ressource. Option c : « « Supprimons les primes : chaque vendeur coûtera moins cher » ». Clé d, étiquettes et explication inchangées.

**C4. `04-defi` Q1 : l'option d se défend.** Le cours range les « perspectives » dans la politique qui sert à garder : cinq ans au même geste, c'est donc aussi un échec de cet objectif.
Dernière phrase : « Quel objectif, manqué avant tout départ, explique les autres faits ? » Options, clé b, étiquettes et explication inchangées.

**C5. `04-defi` Q2 : l'erreur redonne la clé (leçon 21).** Un élève qui recopie les « deux titulaires » du début, sans suivre aucun changement, trouve 2. Remplacer la phrase des
quatre autres : « Quatre autres, compétents, pensaient partir : deux restent, deux s'en vont et ne sont pas remplacés. » Clé **3**. Explication : « Il reste 1 titulaire qui ne convient
pas (2 − 1) et 2 postes vides (les départs non remplacés). Total : 3 postes. Les deux personnes restées gardent leur poste. »
(Sans aucun changement : 2 ; apprentissage oublié : 4.)

### MINOR (facultatif)

- **c6. `quiz` Q3 : la clé (« ajuster les personnes aux postes ») reprend l'énoncé** (« les personnes qui occuperont ces postes »). Deuxième phrase : « Elle prépare dès maintenant leur
  remplacement. »
