# AUDIT-16 : `16-previsions-des-ventes`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 7 MAJOR, 10 MINOR.** Verdict : **à corriger**, puis livrable.

Mesures : 18 `numeric`, 9 QCM, 2 `multi`, 1 `ordering`. Clé la plus longue 0/9 ; la plus courte 1/9 ; positions a 2, b 3, c 2, d 2.
`content:check` passe ; `qa:strict` ne sort que des étiquettes « not declared » (fusion à venir) et des « not echoed » (faux positif connu) ;
`figures:check` ne signale rien.

## Points demandés

- **18 questions chiffrées** : données complètes, unités présentes, arrondi dit partout où il faut (boss Q1, défi Q1 et Q4). Les erreurs attendues
  essayées (additionner les taux, moyenne des taux, mauvaise base, points au lieu de hausse relative) ne redonnent jamais la clé.
  **Trop de variantes de « × (1 + taux) »** : 12 questions sur 30, et 10 `numeric` sur les 12 questions du boss et du défi (M6, M7).
- **Marge** : 4 questions (quiz Q6, boss Q6, révision Q5, défi Q6). La base est dite chaque fois qu'un taux est donné ; le cours définit les deux
  bases sans attribuer de choix au manuel. Quatre reste beaucoup pour cette notion : M6 en retire une.
- **Formules inverses** : la définition de la part (× 100) est la même qu'au ch. 15, mais la relation inverse n'est pas énoncée ici (M2). Le même
  défaut touche le taux d'accroissement (M1).
- **Méthodes** : seulement celles de la partie 14. Ni moindres carrés, ni coefficients saisonniers, ni budgets. La comparaison prévu / réalisé du
  défi Q2 vient de l'exercice n° 3 du manuel : admise, sans le vocabulaire des écarts du Bac.
- **Rejeux** : M3, M4, M5. **Tableau Markdown dans un énoncé** : aucun.
- **Figures** : les 2 rendues et regardées ; aucun texte superposé ni au bord. Deux légendes à reprendre (MINOR 1 et 2).
- **Fidélité** : « À retenir » et Synthèse couverts ; aucune coquille recopiée ; rien d'attribué à tort au manuel.
- **Doublons** : ch. 09, 10 : aucun. Ch. 15 : aucun (sa révision Q4 cherche aussi un marché, mais notre révision Q6 en classe quatre). Terminale : défi Q4 (M7).

## MAJOR

**M1. `cours.md` (taux d'accroissement) et `resume.md` : formule fausse telle qu'écrite.** Le taux est défini avec « × 100 » (15), puis « valeur prévue =
valeur de départ × (1 + taux) » : l'élève peut calculer 1 + 15 = 16. Même défaut que M1 du ch. 15.
- Cours, dernière phrase de la définition : « La prévision se calcule alors avec le taux écrit en nombre décimal (8 % = 8 ÷ 100 = 0,08) :
  **valeur prévue = valeur de départ × (1 + taux)**. »
- Résumé, ligne « Prévision » : « départ × (1 + taux), avec 8 % = 0,08 ».

**M2. Relation inverse de la part non énoncée ; résumé incomplet.** « 60 000 ÷ 0,12 » n'apparaît que dans l'exemple 5, sans règle, alors que pratique Q6
et révision Q6 la demandent.
- Cours, après la définition des parts : « En sens inverse, avec la part écrite en nombre décimal (12 % = 0,12) : ventes de l'entreprise = marché ×
  part ; marché = ventes de l'entreprise ÷ part. Le même calcul vaut pour la part d'un représentant et le total de l'entreprise. »
- Résumé, lignes à ajouter au tableau : « Valeur de départ | arrivée ÷ (1 + taux) » ; « Marché | ventes de l'entreprise ÷ part, avec 12 % = 0,12 » ;
  « Marge, taux sur le prix de vente | prix de vente × taux » ; « Marge, taux sur le coût d'achat | coût d'achat × taux ».

**M3. `01-pratique` Q2 : l'énoncé donne la règle et rejoue le cours.** « La plus précise, parce qu'il restera le moins de temps pour la corriger » recopie la
phrase sous la figure des horizons ; il ne reste qu'à prendre la date la plus proche. Remplacer, QCM, d2 : « Le gérant d'une boulangerie industrielle
reçoit une seule prévision : 900 pains lundi, 850 mardi, 870 mercredi, 920 jeudi. Quelle décision peut-il prendre avec elle ? »
- a « Fixer le budget de fonctionnement de l'an prochain » (`horizon-confondu`)
- b « Choisir la farine à sortir pour le pain de mardi » (clé)
- c « Ouvrir une seconde boulangerie dans quatre ans » (`horizon-confondu`)
- d « Fixer l'objectif de ses vendeurs pour le semestre » (`horizon-confondu`)

Explication : « Cette prévision couvre quatre jours : elle est immédiate et sert à programmer les activités de la semaine. Un semestre, un an ou quatre
ans demandent des prévisions qui couvrent ces durées. »

**M4. `03-revision` Q1 : rejoue l'exemple Olivia et double quiz Q3.** Trois vendeurs, addition, correction des spécialistes ; quiz Q3 corrige déjà le chiffre d'un
vendeur. De plus « 10 % en moins à cause d'une hausse du prix » donne la réponse de pratique Q3. Remplacer, `numeric`, d2, inconnue inversée : « Trois
vendeurs annoncent 900, 750 et 600 robinets. Deux d'entre eux ont compté la même commande d'un promoteur, qui ne sera livrée qu'une fois. Le service
la retire une fois du total. Les spécialistes ajoutent ensuite 5 % pour une publicité et retiennent 2 205 robinets. De combien de robinets est la
commande du promoteur ? » Clé `150`, unité `robinets`. Explication : « Avant la publicité : 2 205 ÷ 1,05 = 2 100. Total annoncé : 900 + 750 + 600 = 2 250.
Commande comptée deux fois : 2 250 − 2 100 = 150 robinets. »

**M5. `03-revision` Q3 : la forme donne la clé, et la question récite le « croisement ».** Trois options commencent par « Garder », la clé est la seule autre ; « le
chiffre qui paraît le meilleur » est absurde. Remplacer, QCM, d2 : « Un fabricant de cartables a les factures de ses trois dernières rentrées. Quelle
information, croisée avec ces factures, réduit le mieux l'aléa de sa prévision ? »
- a « Les bons de livraison de ces trois mêmes rentrées » (`indicateur-unique`)
- b « La moyenne de ses ventes sur ces trois mêmes rentrées » (`indicateur-unique`)
- c « Les encaissements tirés de ces trois mêmes rentrées » (`indicateur-unique`)
- d « Le nombre d'élèves inscrits à la rentrée qui vient » (clé)

Explication : « Livraisons, moyenne et encaissements redisent les mêmes ventes passées. Le nombre d'élèves vient de dehors et porte sur l'avenir : c'est un
indicateur différent, donc un vrai croisement. »

**M6. `02-boss` Q6 : calcul de trop.** Cinq `numeric` sur six dans le boss ; celui-ci enchaîne × 1,10 et × 25 %, trop court pour un d3, et la marge a déjà
trois autres questions. La démarche n'a aucune question de difficulté 3. Remplacer, `multi`, d3 : « Une société d'eaux minérales prépare une prévision
en janvier N :\n• Trois vendeurs annoncent 5 000, 4 000 et 3 000 packs pour l'année N.\n• Le service commercial fait le total dès leur réception :
12 000 packs.\n• Les spécialistes ajoutent 10 %, car une publicité est prévue : 13 200 packs.\n• La direction décide avec ce chiffre d'une usine qui
ouvrira en N+4.\nCoche tous les défauts de cette démarche. »
- a « Les spécialistes ont tenu compte de la publicité »
- b « Les chiffres des vendeurs n'ont pas été vérifiés » (correcte)
- c « Les vendeurs ont été consultés avant les spécialistes »
- d « L'horizon de la prévision ne convient pas à la décision » (correcte)
- e « La prévision est donnée en volume et non en valeur »

Explication : « Il manque l'ajustement : le total est fait sans vérification. Une prévision de l'année N est à court terme, une usine pour N+4 demande du long
terme. Consulter d'abord les vendeurs et étudier la publicité sont des étapes normales, et une prévision peut être en volume. »

**M7. `04-defi` Q4 : trop proche de la terminale, et encore deux « × (1 + taux) ».** `13-etude-de-marche`, défi Q2 : ventes et marché, deux taux de hausse, nouvelle
part au centième. Seule différence : les taux sont à calculer. Remplacer par le piège du cours « part et montant », qui n'a aucune question. QCM, d3 :
« Ventes HT de deux représentants en N : Hela 60 000 D, Nizar 40 000 D. Pour N+1, on prévoit 5 % de plus pour Hela et 30 % de plus pour Nizar. Que
deviendront les ventes de Hela et sa part dans le total, à l'unité près ? »
- a « Ses ventes montent, et sa part monte à 63 % »
- b « Ses ventes montent, et sa part reste à 60 % »
- c « Ses ventes montent, sa part tombe à 55 % » (clé)
- d « Ses ventes reculent, et sa part tombe à 55 % »

Explication : « Hela : 60 000 × 1,05 = 63 000 D. Nizar : 40 000 × 1,30 = 52 000 D. Total : 115 000 D. Part de Hela : 63 000 ÷ 115 000 × 100 = 54,78 %, soit 55 %,
contre 60 % en N. Elle vend plus, mais le total monte plus vite. »

## MINOR

1. `cours.md`, figure 2 : la légende dit que la prévision « monte », les flèches descendent. Écrire « La prévision part du terrain et arrive aux
   spécialistes, qui regardent l'environnement ».
2. `cours.md`, figure 1 : la légende « Plus on s'éloigne d'aujourd'hui… » ne décrit pas le dessin. Écrire « De l'immédiat au long terme, la période
   couverte s'allonge (barres sans échelle) ».
3. `02-boss` Q5, c : l'étiquette `taux-montant-confondus` ne mène pas à cette option, qui juge bien le taux de Sami. La retirer.
4. `02-boss` Q2 et Q3 : même réponse, 25, à la suite. Dans Q3, mettre « y vendre 378 000 D » : part visée 10,5 %, clé `31.25`, écart 2,5 points ;
   reprendre l'explication.
5. `04-defi` Q5 : « une hausse du prix en retire 8 % » donne aussi la réponse de pratique Q3. Écrire « puis l'arrivée d'un concurrent en retire 8 %. Le prix
   passe aussi de 10 D à 11 D », et « Concurrent : » dans l'explication. Clé inchangée.
6. `04-defi` Q2 : le cours ne montre jamais une comparaison entre prévu et réalisé. Ajouter à l'exemple de la librairie : « 6. Elle prévoyait 20 000 D de
   cartes et en vend 23 000 : (23 000 − 20 000) ÷ 20 000 × 100 = 15 % de plus que prévu. »
7. `quiz` Q4 : seule la clé porte un mot de l'avenir (« prévus »), les trois autres « derniers » ou « passé ». Écrire a « Relever ses factures d'été, mois
   par mois » et d « Demander aux hôtels ce qu'ils comptent acheter », puis vérifier la mesure des longueurs.
8. `03-revision` Q4, d : « plus de tables que de chaises » s'écarte d'un coup d'œil. Mettre « Les tables apportent 60 % du chiffre d'affaires prévu » (réel :
   62,5 %).
9. `01-pratique` Q1 : passer d'une vente prévue à un achat de matière n'a pas d'exemple dans le cours. Compléter l'exemple Selma, étape 1 : « pour 6 000 boîtes
   à 0,200 kg de sucre, il faut 1 200 kg ».
10. `01-pratique` est un exercice de difficulté 1 dont les six questions sont en d2. Passer Q1 et Q5 en d1.

## Après correction

Composition attendue : 16 `numeric`, 10 QCM, 3 `multi`, 1 `ordering`. Refaire `extraire.py 16-previsions-des-ventes --mesure`, puis `content:check` et
`qa:strict`. Révision Q5 (marge sur le coût d'achat) et l'`ordering` restent tels quels.

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** 7 MAJOR sur 7 et 10 MINOR sur 10 appliqués. Deux retouches conseillées, non bloquantes.

- **Questions remplacées ou modifiées**, relues sans clés puis recalculées : pratique Q2 b ; boss Q3 31,25 (écart 2,5 points), boss Q6 b et d ; révision
  Q1 150, Q3 d, Q4 b, c, e ; défi Q4 c (54,78 %, soit 55 %), défi Q5 56 672 : toutes conformes aux clés, explications justes.
- **Cours et résumé** : le taux passe en décimal avant « 1 + taux » ; la relation inverse de la part est énoncée comme au ch. 15 ; le résumé porte les
  formules inverses et les deux marges. Exemples ajoutés (sucre 1 200 kg, cartes + 15 %) justes.
- **Figures** : les 2 rendues et regardées, légendes conformes au dessin.
- **Mesures** : 16 `numeric`, 10 QCM, 3 `multi`, 1 `ordering` ; clé la plus longue 0/10, la plus courte 1/10 ; positions a 2, b 3, c 3, d 2.
  `content:check` passe ; `qa:strict` : seulement « not declared » (fusion à venir) et « not echoed » ; `figures:check` : rien.

Retouches conseillées (seconde lecture possible ; les deux options venaient de cet audit) :
1. `02-boss` Q6, e : un élève peut défendre qu'une usine se décide en dinars. Mettre « Les 10 % sont mal ajoutés au total des vendeurs », et finir
   l'explication par « …sont des étapes normales, et 12 000 × 1,10 donne bien 13 200. »
2. `03-revision` Q4, d : 60 % peut se lire « environ », pour 62,5 %. Mettre « Les tables apportent 1 800 D de plus que les chaises », et finir l'explication
   par « tables : 100 × 90 = 9 000 D, soit 3 600 D de plus. »
