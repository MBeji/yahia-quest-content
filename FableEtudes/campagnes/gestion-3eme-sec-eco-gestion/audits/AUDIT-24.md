# AUDIT-24 : `24-processus-de-recrutement`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; calculs refaits par script :
**30 clés sur 30 retrouvées. 0 BLOCKER, 18 MAJOR, 12 MINOR.**
Verdict : **à corriger avant livraison**. Le cours est juste et fidèle, sauf une contradiction (M1). Les 17 autres MAJOR portent sur des questions :
l'énoncé donne la clé, ou la clé récite le cours.

Mesures : 21 QCM, 7 `multi`, 2 `numeric`. Clé la plus longue 1/21 (5 %) ; positions a 5, b 6, c 6, d 4. `qa:strict` : seulement les étiquettes
« not declared » (fusion à venir) ; `figures:check` : rien.
Après corrections : 19 QCM, 9 `multi`, 2 `numeric` ; clés a 5, b 5, c 6, d 3 ; aucune clé strictement la plus longue parmi les remplacements.

## Points demandés

- **Quiz Q1 et Q5, pratique Q5, boss Q2, révision Q3** : les cinq sont à refaire (M2, M4, M8, M10, M14).
- **Ordre des étapes** : figure, cours et clés concordent. Le boss Q5 est juste, mais ses distracteurs sont absurdes (M11).
- **Interne / externe, définition / profil** : quiz Q3 et pratique Q3, une seule réponse défendable. Un distracteur du quiz Q3 est faible (m1).
- **Méthodes de sélection** : deux secondes lectures, quiz Q4 option d (M3) et révision Q3 option a (M14).
- **Besoin par catégorie** : exemple 30 − 4 − 1 + 3 = 28, puis 33 − 28 = 5, juste. Boss Q4 : 18 − 11 − 2 = 5, juste ; il ajoute une mutation partielle, absente
  de l'exemple. Défi Q5 : 2, juste. La fiche admet ce calcul « en activité seulement » : en rester à ces deux questions.
- **Discrimination** : aucun critère discriminatoire présenté comme normal, et la règle est énoncée. Mais une annonce ne s'adresse qu'aux femmes (m4), et l'âge
  manque à la règle (m5).
- **Doublons** : aucun énoncé commun avec 23, 25 et les chapitres 16 à 18 du Bac (énoncés comparés), sauf la révision Q2, proche du quiz Q3 du 23 (M13).
- **Marques** : recherche web sur Dar-Louz, Froid-Nord et Dar-Jasmin, aucune société trouvée sous ces noms ; recherche non exhaustive (m9).
- **Tableau Markdown dans un énoncé** : aucun. **Figure** rendue et regardée : juste, lisible, rien de coupé ni de superposé.

## MAJOR

**M1. `cours.md`, « Du contrat à l'intégration » : le cours se contredit sur la fin du recrutement.** L'accroche demande « Le recrutement est-il terminé ? ».
La définition répond « le recrutement a pour borne la signature du contrat », alors que la première notion et la figure mettent le contrat, l'accueil et
l'intégration dans la phase 3. (La tension est dans le manuel : Synthèse contre À retenir.)
Remplacer les trois premières phrases de la définition par : « La sélection finit par le choix du candidat. La signature du **contrat de travail** termine la recherche, mais pas tout le recrutement : la troisième phase continue avec la période d'**accueil** et d'**insertion** dans l'entreprise. »

**M2. `quiz Q1` : l'énoncé donne la clé.** « Motivée et sérieuse », puis « presque aucune ne convient » : le voisin conclut seul que le besoin est mal précisé. Les options c (« pas assez de candidatures ») et d (« recrues ») sont contredites par l'énoncé.
Remplacer (mcq, d2, clé **c**) : « Une usine de carrelage de Sfax cherche un mécanicien. Laquelle de ces actions relève encore de la première phase du recrutement, celle du besoin ? »

- a Demander aux salariés en place qui veut ce poste
- b Contacter les écoles techniques de la région
- c Interroger sur ses tâches le mécanicien qui part
- d Comparer les diplômes reçus aux exigences du poste

Explication : « Interroger le titulaire sert à analyser le poste : c'est la phase du besoin. Chercher parmi les salariés ou dans les écoles, c'est déjà la campagne ; comparer des diplômes, c'est la sélection. » Étiquettes : `etapes-recrutement-inversees` sur a ; `etapes-recrutement-inversees` sur b ; `etapes-recrutement-inversees` sur d.

**M3. `quiz Q4` : l'énoncé donne la clé.** « Exigé », puis « il n'a pas le permis » : la réponse se lit sans le cours. « Il n'a conduit que des taxis » est aussi un motif de rejet défendable.
Remplacer (mcq, d2, clé **a**) : « Une huilerie de Mahdia a reçu 45 lettres pour un poste de chauffeur. Aujourd'hui, elle envoie 38 réponses négatives et 7 questionnaires accompagnés d'une présentation du poste. Où en est-elle ? »

- a Juste après le tri, avec les dossiers qui restent
- b Juste avant le tri, pour mieux connaître chacun
- c Juste après les entretiens, pour départager les meilleurs
- d Juste après le choix, pour accueillir les nouveaux

Explication : « Le tri vient d'éliminer 38 dossiers sur 45. Les candidats non éliminés reçoivent un questionnaire et une présentation du poste ; les tests et les entretiens viennent ensuite. » Étiquettes : `etapes-recrutement-inversees` sur b ; `etapes-recrutement-inversees` sur c.

**M4. `quiz Q5` : récitation du tableau.** La clé « le même intitulé peut cacher un travail très différent » recopie la ligne « Certificats de travail » du cours ; l'option b recopie la seconde moitié de la même ligne.
Remplacer (mcq, d2, clé **d**) : « Une usine de meubles cherche un chef pour un atelier de 60 ouvriers. Karim présente un certificat de travail : « chef d'atelier », six ans, 3 ouvriers. Celui de Lamia dit : « responsable de fabrication », quatre ans, 55 ouvriers. Que peut-on conclure de ces deux seuls certificats ? »

- a Karim convient mieux, car il a porté le titre exact
- b Lamia dirige mieux, car son équipe était plus grande
- c Les deux se valent, car chacun a dirigé une équipe
- d Lamia a tenu un poste plus proche, réussi ou non

Explication : « Le titre ne suffit pas : diriger 55 ouvriers ressemble plus au poste que d'en diriger 3. Mais un certificat ne dit pas si le travail était bien fait : il reste à le vérifier. » Étiquettes : `methode-selection-surestimee` sur a ; `methode-selection-surestimee` sur b.

**M5. `quiz Q6` : rejeu de l'exemple d'Amira et du `verifie`.** Visiter et présenter l'équipe = accueil : c'est l'étape 1 de l'exemple et la réponse du `verifie`. Le boss Q3 teste déjà cette distinction.
Remplacer (multi, d2, clé **b, d**) : « Une réceptionniste commence dans un hôtel de Djerba. Dix jours plus tard, coche les faits qui montrent que son intégration avance. »

- a Elle a refait le tour des étages avec le directeur
- b Elle enregistre seule un départ selon la procédure
- c Elle a reçu une copie neuve du règlement intérieur
- d Elle règle avec la lingerie un manque de draps
- e On lui a présenté le nouveau chef de cuisine

Explication : « S'intégrer, c'est se familiariser avec les tâches, les procédures et les relations de travail. Une visite, un document remis ou une présentation relèvent de l'accueil : ils ne montrent pas qu'elle maîtrise son poste. »

**M6. `01-pratique Q2` : bon sens.** Une fiche de dix ans et un travail qui a changé : « actualiser » s'impose. Attendre que le remplaçant écrive la fiche, ou prendre celle d'un vendeur, ne tente personne.
Remplacer (mcq, d1, clé **c**) : « Fiche du poste de magasinier d'une librairie de Kairouan :\n• magasinier, service des stocks, dépend du gérant ;\n• but : garder les rayons fournis ;\n• travail : recevoir et ranger les livres, préparer les colis ;\n• matériel : un chariot et un lecteur de codes.\nQue faut-il y ajouter pour savoir quelles qualités physiques demander ? »

- a Le rattachement hiérarchique
- b La mission du poste
- c Les conditions de travail
- d Les moyens mis à disposition

Explication : « Le chef, le but et le matériel sont déjà indiqués. Rien ne dit les horaires, la posture ou les charges portées : ce sont les conditions de travail, dont on tire les qualités physiques nécessaires. »

**M7. `01-pratique Q4` : la définition se lit dans l'énoncé.** « Une seule est connue », « ne cherche pas d'emploi », « la solliciter » : il ne reste que « approche directe ». On inverse la question ; chaque distracteur correspond à un autre moyen.
Remplacer (mcq, d1, clé **b**) : « Une fabrique de vernis hésite à payer un spécialiste pour une approche directe. Dans quel cas ce moyen est-il le mieux adapté ? »

- a Il lui faut vingt manœuvres pour la saison d'été à venir
- b Elle vise une chimiste en poste chez un concurrent
- c Elle veut de jeunes diplômés de l'école voisine
- d Elle veut promouvoir une ouvrière de son atelier

Explication : « L'approche directe va vers une personne précise. Pour vingt manœuvres, une annonce ou le bureau d'emploi convient ; pour de jeunes diplômés, le réseau des écoles ; pour une ouvrière de l'atelier, le recrutement est interne. »

**M8. `01-pratique Q5` : bon sens, et révèle le défi Q1.** « Rester calme » mène seul au test de personnalité. Le défi Q1 repose sur la même association. Le test d'intelligence, lui, n'est testé nulle part.
Remplacer (mcq, d1, clé **a**) : « Un atelier de réparation reçoit souvent des appareils que personne n'y a encore vus. Il veut savoir si un candidat débutant saura remonter d'une panne à sa cause. Quel outil le renseigne le mieux ? »

- a Un test d'intelligence passé à l'atelier
- b Un test de personnalité passé à l'atelier
- c Un essai sur un appareil qu'il connaît bien
- d Un diplôme obtenu dans une école technique

Explication : « Remonter d'un effet à sa cause demande un raisonnement logique : c'est ce qu'explorent souvent les tests d'intelligence. L'essai montre une pratique déjà acquise, le diplôme des connaissances, l'autre test le caractère. » Étiquettes : `methode-selection-surestimee` sur c ; `methode-selection-surestimee` sur d.

**M9. `02-boss Q1` : la règle est dans l'énoncé.** « L'entreprise refuse tout niveau inférieur » : il reste à comparer des nombres, sans le cours. On retire la règle, on fait juger un raisonnement.
Remplacer (mcq, d3, clé **b**) : « Le profil d'un poste de magasinier demande : informatique 3, expérience 2, rigueur 4 (1 = faible, 4 = bien). Niveaux des candidats, dans le même ordre :\n• Anis : 4, 4, 3\n• Basma : 3, 2, 4\nLe chef choisit Anis : « 11 points contre 9. » Que vaut ce raisonnement ? »

- a Il est juste, car Anis a le total le plus élevé
- b Il est faux, car Anis reste sous la demande en rigueur
- c Il est juste, car son expérience compense sa rigueur
- d Il est faux, car Basma dépasse la demande sur chaque ligne

Explication : « Le profil se lit ligne par ligne. Anis a 3 en rigueur pour 4 demandés : ce manque reste, malgré ses 11 points. Basma atteint chaque niveau demandé, sans le dépasser. »

**M10. `02-boss Q2` : la cause est dite dans l'énoncé.** « Chacun pose les questions qui lui viennent » : la clé « préparer des questions communes » en est le simple contraire. Les trois autres options ne tentent pas.
Remplacer (mcq, d3, clé **c**) : « Le profil d'une vendeuse de tissus demande : connaître les tissus, calculer vite la monnaie, garder patience. Trois responsables reçoivent la même candidate. Leurs avis : « elle a l'air honnête », « elle me plaît beaucoup », « je la sens motivée ». Quelle suite donner ? »

- a La retenir, car trois avis favorables se confirment
- b La retenir, car l'entretien est la dernière étape
- c La revoir, avec des questions tirées du profil
- d L'écarter, car trois avis sans preuve valent un refus

Explication : « Les trois avis sont des impressions, et aucun ne porte sur les tissus, la monnaie ou la patience. Trois jugements subjectifs ne font pas une preuve : il faut interroger la candidate sur ce que le poste exige. » Étiquettes : `methode-selection-surestimee` sur a.

**M11. `02-boss Q5` : distracteurs absurdes.** Lire des CV avant de publier l'annonce, ou recevoir avant de lire, ne tente personne. **Garder l'énoncé**, remplacer les options et l'explication.
Remplacer (mcq, d3, clé **a**) : « (inchangé) »

- a L'étape ④ devait précéder l'annonce et le tri
- b L'étape ④ devait se placer entre l'annonce et le tri
- c L'étape ① devait venir après le choix des exigences
- d L'ordre convient, car ④ précède bien les entretiens

Explication : « L'annonce indique déjà les conditions demandées au candidat, et le tri compare les CV aux exigences : il faut donc les fixer avant les deux. La demande, elle, ouvre le recrutement. » Étiquettes : `etapes-recrutement-inversees` sur b ; `etapes-recrutement-inversees` sur c ; `etapes-recrutement-inversees` sur d.

**M12. `02-boss Q6` : rejeu du piège sur le diplôme.** « Elles avaient les diplômes, mais ne savaient pas tenir leur poste » : c'est le piège « diplômé, donc il saura faire », et la cause est donnée. L'essai s'impose.
Remplacer (mcq, d3, clé **b**) : « Une société recrute un coursier à vélo et un futur chef de production, qu'elle formera pendant un an. Elle veut choisir les deux après un essai d'une journée à leur poste. Que lui répondre ? »

- a L'essai suffit pour les deux, car il montre le travail réel
- b L'essai aide pour le coursier, car son métier s'apprend vite
- c L'essai aide pour le chef, car son poste est plus important
- d L'essai est inutile pour les deux, car une journée est courte

Explication : « L'essai montre un savoir-faire immédiat : il renseigne sur le coursier. Le futur chef doit encore apprendre pendant un an : une journée à ce poste ne dit rien de son potentiel. » Étiquettes : `methode-selection-surestimee` sur a.

**M13. `03-revision Q2` : bon sens, et doublon avec le chapitre 23.** Les trois autres options agissent après le départ : seule la gestion « prévisionnelle » reste. Le quiz Q3 du chapitre 23 porte déjà sur des départs préparés. La candidature spontanée n'est testée nulle part.
Remplacer (multi, d2, clé **a, c, e**) : « Une cimenterie de Gabès n'a publié qu'une offre cette année, le 10 mars, pour un poste d'électricien. Coche les candidatures spontanées. »

- a Une électricienne écrit le 2 mars pour devenir électricienne à l'usine
- b Un électricien écrit le 15 mars pour le poste publié
- c Une chimiste écrit le 20 mars pour entrer au laboratoire
- d Un ancien stagiaire de l'usine écrit le 12 mars pour le poste publié
- e Un ancien ouvrier écrit le 25 mars pour devenir gardien

Explication : « Une candidature est spontanée quand aucune offre n'est publiée pour l'emploi demandé : avant le 10 mars, ou pour un autre emploi. Connaître déjà l'usine n'y change rien. »

**M14. `03-revision Q3` : récitation, et question à deux lectures.** La clé « sa pratique, pas son potentiel » recopie la limite de l'essai dans le tableau. L'option a (« bien trop court ») se défend : une heure de guichet ne suffit pas pour un chef d'agence.
Remplacer (mcq, d2, clé **d**) : « Une banque hésite entre deux candidats. Elle a leurs CV, leurs diplômes et leurs certificats de travail. Quelle question reste sans réponse avec ces trois sortes de documents ? »

- a Quels emplois ont-ils déjà tenus ?
- b Quel niveau d'études ont-ils atteint ?
- c Savent-ils présenter un parcours avec clarté ?
- d Faisaient-ils bien leur travail précédent ?

Explication : « Le certificat indique les emplois tenus, le diplôme le niveau d'études, et le CV montre l'ordre et la clarté. Aucun des trois ne juge la qualité du travail fait. »

**M15. `03-revision Q5` : bon sens.** Un diplôme d'ingénieur pour un caissier « sans responsabilité particulière » : l'énoncé nomme lui-même l'excès. La règle du cours sur les critères justifiés n'a, elle, qu'une option au défi Q4.
Remplacer (multi, d2, clé **b, d**) : « Une supérette écrit le profil de son poste de caissier. Coche les exigences qui se justifient par le travail à faire. »

- a Être un homme, car la caisse ferme à 21 heures
- b Rester poli devant une longue file de clients
- c Avoir moins de 25 ans, pour donner une image jeune
- d Pouvoir soulever les packs d'eau posés sur la caisse
- e N'avoir aucune maladie, quelle qu'elle soit

Explication : « Une exigence se justifie par une tâche ou une condition du poste. La politesse et le port des packs en font partie. Le sexe, l'âge et une maladie sans effet sur le travail n'empêchent pas de tenir la caisse : ce ne sont pas des critères. »

**M16. `04-defi Q2` : bon sens.** Des manœuvres cherchés dans un bulletin d'ingénieurs : l'erreur se nomme elle-même.
Remplacer (mcq, d3, clé **b**) : « Une PME a cherché des manœuvres par trois moyens :\n• une annonce dans la presse : 150 lettres, 3 dossiers retenus au tri ;\n• le bureau d'emploi : 14 lettres, 6 dossiers retenus ;\n• une association d'anciens élèves techniciens : 40 lettres, aucun dossier retenu.\nElle cherche encore des manœuvres, avec le même profil. Quel moyen reprendre d'abord ? »

- a L'annonce, car elle a fait venir le plus de lettres
- b Le bureau d'emploi, car il touche le mieux ce profil
- c L'association, car ses membres sont les plus qualifiés
- d Les trois à égalité, car chacun a rapporté des lettres

Explication : « Un bon moyen n'est pas celui qui rapporte le plus de lettres, mais celui qui touche le profil cherché. Le bureau d'emploi donne 6 dossiers retenus, avec 14 lettres à trier ; l'annonce, 3 pour 150. »

**M17. `04-defi Q3` : l'énoncé donne la clé.** « On nous a annoncé un poste en magasin, nous faisons du porte-à-porte » : la clé « le poste tel qu'il a été décrit » le répète.
Remplacer (mcq, d3, clé **d**) : « Une société choisira son chef d'équipe parmi trois de ses ouvriers. Le directeur veut aller vite : « Nous les connaissons, sautons des étapes. » Laquelle peut-on vraiment supprimer ? »

- a La définition des exigences du poste de chef
- b La comparaison de chaque ouvrier aux exigences
- c L'apprentissage des tâches de chef par l'élu
- d La publication d'une annonce dans la presse

Explication : « Le recrutement est interne : inutile de chercher dehors. Mais il faut toujours savoir ce que le poste exige, y comparer chaque ouvrier, puis faire apprendre au nouveau chef des tâches qu'il n'a jamais faites. »

**M18. `04-defi Q6` : récitation, et l'énoncé donne la clé.** « Un ancien chef qui est aussi un ami de sa famille » reprend la limite du tableau (« l'amitié peut influencer l'avis »), et « recouper » est l'option prudente évidente.
Remplacer (mcq, d3, clé **a**) : « Une candidate au poste de comptable présente trois pièces sur son année dans la même société :\n• son CV : « comptable » ;\n• le certificat de travail : « aide au classement » ;\n• l'attestation d'un ancien chef : « une comptable remarquable ».\nQuelle conclusion est exacte ? »

- a Son emploi réel reste à établir, car deux pièces s'opposent
- b Elle a été comptable, car deux pièces sur trois le disent
- c Elle ignore la comptabilité, car le certificat le montre
- d L'attestation est un faux, car le certificat dit autre chose

Explication : « Le certificat renseigne sur l'emploi tenu, et il contredit le CV. L'attestation n'est qu'un avis personnel : elle ne tranche pas. Rien ne prouve pour autant un faux, ni une ignorance de la comptabilité. » Étiquettes : `methode-selection-surestimee` sur b ; `methode-selection-surestimee` sur c.

## MINOR

- **m1. `quiz` Q3, option d** : « elle va changer de métier » contredit l'énoncé (même poste). Mettre : « Externe, car une démission avait libéré le poste ». Dans
  l'explication, remplacer « Son métier ne change pas. » par « L'origine du poste vide ne compte pas : on regarde d'où vient la personne. »
- **m2. `01-pratique` Q1, option c** : « dont le poste est supprimé » donne la réponse. Mettre : « L'emballeur part, et une machine fait désormais son travail ».
- **m3. `03-revision` Q4** : options b et c peu tentantes. Mettre a « Lire d'abord les dossiers, puis tester ceux qui conviennent » (clé) ; b « Recevoir d'abord les 300
  en entretien, puis tester les meilleurs » (inchangée) ; c « Garder cet ordre, car un test est plus fiable que la lecture » ; d « Garder cet ordre, puis
  lire les dossiers des mieux classés ». Étiquettes inchangées.
- **m4. `01-pratique` Q6** : l'annonce « cherche une couturière » réserve le poste aux femmes, contre la règle du cours. Mettre « cherche un couturier ou une couturière »,
  et l'option e « Les conditions demandées au candidat ».
- **m5. `cours.md`, « Du poste au profil »** : écrire « le sexe, l'âge, l'origine ou l'état de santé sans lien avec le poste ne sont pas des critères » (nécessaire à M15).
  Ajouter cette phrase au résumé, sous « Poste et profil ».
- **m6. `cours.md`, piège « recruter, c'est publier une annonce »** : « il faut d'abord regarder les salariés en place » pose une obligation ; le manuel laisse le choix.
  Mettre : « Mais l'entreprise peut aussi choisir un salarié en place, et l'annonce n'est qu'un moyen parmi d'autres. »
- **m7. `cours.md`, profil** : l'exemple emploie « passable » sans l'avoir défini. Mettre : « 1 (faible), 2 (passable), 3 (assez bien), 4 (bien) ».
- **m8. `cours.md`, tableau des méthodes** : les tests d'intelligence manquent. Mettre « Tests psychotechniques (aptitude, intelligence, personnalité) » et « aptitudes, raisonnement et caractère ».
- **m9. `cours.md`, « hôtel Dar-Jasmin »** : nom plausible pour un vrai établissement. Mettre « Un hôtel de Tozeur ».
- **m10. `03-revision` Q6** : a rejoue l'étape 2 de l'exemple, c l'étape 3. Mettre a « Les heures du chef qui corrige avec elle ses premiers courriers » et c « Les dossiers
  bloqués par une dispute avec un collègue ». Explication : remplacer « les erreurs répétées sont un coût caché » par « le conflit est un coût caché ».
- **m11. `04-defi` Q4** : b et d se trahissent. Mettre b « Une candidate est écartée, car elle vient d'une autre région » et d « Le recruteur a mené l'entretien
  sans avoir relu le profil ». Explication : remplacer la phrase sur l'entretien par « Un entretien se prépare : on relit le dossier et le profil. »
- **m12. `etiquettes/24.json`** : `couts-entree-confondus` n'est posée sur aucun distracteur (seul un `multi` teste les coûts) : la retirer.
  `methode-selection-surestimee` parle d'« un seul document », alors qu'elle sert aussi pour un essai ou un entretien. Mettre fr « Tu crois qu'une seule méthode prouve
  tout, alors que chaque méthode de sélection a une limite et se complète » ; en « You believe a single method proves everything, whereas every selection method has a
  limit and needs others » ; ar « تظنّ أنّ طريقة واحدة تثبت كلّ شيء، بينما لكلّ طريقة انتقاء حدود ويجب إكمالها بغيرها ».

## Vérifié, rien à corriger

Quiz Q2, pratique Q3, boss Q3 et Q4, révision Q1, défi Q1 et Q5 : situation neuve, une seule réponse. Les 8 notions couvrent l'À retenir et la Synthèse ;
aucune notion ⛔ (types de contrat, durée d'essai, coûts chiffrés, notation pondérée) n'est enseignée ni testée. Aucune erreur imprimée recopiée.
Les remplacements ont été relus contre le cours, les autres questions du chapitre et celles du 23 et du Bac ; ils n'ont pas été relus par un tiers.

## Contre-audit

2026-12-26, second auditeur en contexte vierge. 30 questions résolues sans les clés, avant la lecture de ce rapport : **30 clés sur 30 retrouvées**,
calculs par script. Les 18 MAJOR et les 12 MINOR ci-dessus sont traités dans le chapitre.

**Verdict : NON LIVRABLE en l'état. 0 BLOCKER, 5 MAJOR, 4 MINOR.** Il devient LIVRABLE dès que les cinq retouches C1 à C5 (avec les deux ajouts au cours
qu'elles demandent) sont posées telles quelles et que les gates passent.

### MAJOR

**C1. `02-boss` Q3 : seconde réponse défendable.** Le cours et la figure nomment « Intégration » la troisième phase entière, accueil compris. Les options a et b
étant des morceaux des deux premières phases, « L'intégration » se lit comme la troisième phase : la réponse devient vraie. On garde la clé **c**.

Énoncé : « Chez un transporteur, une nouvelle employée est mise à son poste dès son arrivée. Une collègue lui apprend les procédures avec soin. Un mois après, elle ignore encore à quoi sert son service, où se trouvent les archives et qui sont les autres salariés. Quel moment de la troisième phase du recrutement a été sauté ? »

- a La définition de poste
- b La période d'essai
- c L'accueil
- d L'apprentissage du poste (étiquette `accueil-integration-confondus`)

Explication : « La troisième phase commence par l'accueil : on présente le site, les personnes et les activités du service. C'est ce qui a manqué. L'apprentissage des procédures a bien eu lieu, et la définition de poste relève de la première phase. »

Ajout au `cours.md`, « Du contrat à l'intégration », dans la définition, juste après la puce « L'**intégration** est le temps d'apprentissage… » (paragraphe séparé par une ligne vide) :
« Le mot « intégration » a donc deux sens : la troisième phase tout entière, et, dans cette phase, le temps d'apprentissage qui complète l'accueil. »

**C2. `02-boss` Q4 : rejeu de l'exemple de la confiserie, avec le même résultat.** Exemple : 30 − 4 − 1 + 3 = 28, puis 33 − 28 = **5**. Question : 16 − 5 + 2 = 13,
puis 18 − 13 = **5**. Même suite d'étapes, même inconnue ; le surplus d'une autre catégorie est aussi dans l'exemple. On change l'inconnue. `numeric`, clé **6**, unité « ouvriers ».

Énoncé : « Dans une fabrique de meubles, le montage est passé de 20 à 19 ouvriers en un an. Pendant cette année, 3 ouvriers y sont arrivés de la peinture, par mutation, et 4 ont été recrutés à l'extérieur. Parmi les ouvriers sortis du montage, 2 sont devenus magasiniers dans la fabrique ; les autres ont quitté la fabrique. Combien d'ouvriers du montage ont quitté la fabrique ? »

Explication : « Entrées : 3 + 4 = 7. Sorties du montage : 20 + 7 − 19 = 8. Deux de ces 8 ouvriers ont seulement changé de poste, par mutation : 8 − 2 = 6 ont quitté la fabrique. »

Ajout au `cours.md`, exemple « Combien de personnes chercher à la confiserie ? », en étape 4 :
« 4. Contrôle : effectif du début + entrées − sorties = effectif de la fin. Ici, 30 + 3 − 5 = 28 (les 5 sorties : 4 départs et 1 promotion). »

**C3. `04-defi` Q5 : se compte sans le cours.** L'énoncé dit deux fois « à l'extérieur », et la réponse est 2. On décrit les arrivées par leur moyen, que l'élève doit
classer en interne ou externe. `numeric`, clé **2** (inchangée), unité « personnes ».

Énoncé : « Une société a rempli trois postes de chef vides :\n• le premier avec un ouvrier de la maison, dont l'ancien poste est supprimé ;\n• le deuxième avec une technicienne de la maison ; un magasinier en place prend le poste de technicien, et l'auteur d'une candidature spontanée devient magasinier ;\n• le troisième grâce à une approche directe.\nAucun autre poste n'a changé. Combien de personnes nouvelles sont entrées dans la société ? »

Explication : « L'ouvrier, la technicienne et le magasinier étaient déjà salariés : ils changent seulement de poste. L'auteur de la candidature spontanée et la personne contactée par approche directe viennent de l'extérieur : 2 entrées. »

**C4. `quiz` Q5 : clé mal lisible.** « Lamia vient d'un poste proche, car l'équipe l'est » : on ne sait pas ce que l'équipe « est ». Énoncé, clé **d**, étiquettes et
explication inchangés. Options :

- a Karim convient mieux, car il a porté le titre exact
- b Lamia dirige mieux, car son équipe était bien plus grande
- c Les deux se valent, car chacun a dirigé une équipe
- d Lamia vient d'un poste plus proche, car de taille voisine

**C5. `01-pratique` Q2 : la clé recopie une phrase du cours** (« Les conditions de travail permettent de préciser les qualités physiques… »), et la fin de l'énoncé y conduit
seule. Doute de l'auteur confirmé. On retire cette fin : il faut reconnaître chaque rubrique derrière un fait. Options et clé **c** inchangées.

Énoncé : « Fiche du poste de magasinier d'une librairie de Kairouan :\n• magasinier, service des stocks, dépend du gérant ;\n• garder les rayons fournis ;\n• recevoir et ranger les livres, préparer les colis ;\n• un chariot et un lecteur de codes.\nQuelle rubrique manque à cette fiche ? »

Explication : « Le gérant est le chef dont le poste dépend, garder les rayons fournis est la mission, le chariot et le lecteur sont les moyens. Rien ne dit les horaires, la posture ou les charges portées : ce sont les conditions de travail. »

### MINOR

- **c1. `quiz` Q6** : même double sens du mot « intégration ». Clés b, d, options et explication inchangées. Énoncé : « Une réceptionniste a commencé il y a dix jours dans un hôtel de Djerba. Son accueil est terminé. Coche les faits qui montrent que son intégration avance. »
- **c2. `03-revision` Q1** : tâches et conditions se séparent trop facilement. Option f : « Il sort les gâteaux du four » (fausse : c'est une action, malgré la chaleur). Clés b, c, e inchangées. Explication : « Les horaires, la posture, la chaleur et le bruit sont les conditions : elles aident à préciser les qualités physiques et de caractère. Préparer, décorer ou sortir les gâteaux du four sont des actions, donc des tâches. »
- **c3. `resume.md`, « Campagne et sélection »** : au moins cinq questions portent sur les limites des méthodes, que le résumé ne donne pas. Remplacer « Chaque méthode a une limite. » par « Chaque méthode a une limite : le certificat ne juge pas la qualité du travail, le diplôme ne montre pas la pratique, l'essai ne montre pas le potentiel, l'attestation et l'entretien peuvent être subjectifs. »
- **c4. `resume.md`** : ajouter, sous « Campagne et sélection », « Annonce : l'entreprise, le poste, le candidat, la rémunération, comment répondre. » (testé en pratique Q6).

### Doutes de l'auteur et points contrôlés

- **Quiz Q4** : à garder. La situation reprend une phrase du cours, mais demande de la replacer dans l'ordre des étapes ; une seule réponse tient, puisque les 45 candidats reçoivent leur première réponse.
- **Gestion prévisionnelle du personnel** : pas de question à ajouter. C'est une phrase de la notion « Exprimer le besoin », déjà testée ; le but de la GPEC est au Bac (chapitre 16, quiz Q1) et la démarche complète est ⛔.
- **Autres questions (23)** : une seule réponse défendable, notion enseignée, ni rejeu ni doublon avec le 23 ou le Bac.
- **Textes de remplacement ci-dessus** : passés aux mêmes épreuves (calculs par script, distracteurs défendus, comparaison au cours, au 23 et au Bac). Aucune clé n'y est strictement la plus longue, sauf si une option est modifiée. Personne d'autre ne les a relus.
