# AUDIT-17 : `17-etude-de-marche`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 8 MAJOR, 13 MINOR.** Verdict : **à corriger**, puis livrable.

Mesures : 16 QCM, 7 `numeric`, 5 `multi`, 1 `matching`, 1 `ordering`. Clé la plus longue 0/16 ; la plus courte 1/16 ; positions a 4, b 4, c 4, d 4.
`content:check` passe ; `qa:strict` ne sort sur ce chapitre que des étiquettes « not declared » (fusion à venir) et des « not echoed » (faux
positif connu) ; `figures:check` ne signale rien.

## Points demandés

- **Notions ajoutées** : aucune n'est attribuée au manuel.
  - Non consommateurs relatifs / absolus : à garder (le manuel emploie les mots sans les définir). « Absolus » est trop étroit (MINOR 1).
  - Prescripteur : à garder (cité p. 279), mais la question qui le teste est une récitation (M3).
  - Trois conditions d'un segment exploitable : à garder, elles répondent à la question 5 de l'activité n° 7 ; « en règle générale » est dit.
  - Grossiste et détaillant : **à retirer** (MINOR 2). Ils appartiennent à la distribution et ne servent qu'à une option.
- **Deux réponses défendables** : aucune clé n'est fausse. Pratique Q3 repose toutefois sur un point que le cours laisse flou (M2).
- **Récitation** : pratique Q4, pratique Q5 et révision Q5 confirmées (M3, M4, M5) ; quiz Q3 se trouve à la forme (M6).
- **7 questions chiffrées** (plus l'`ordering`) : données complètes, unités présentes, une seule lecture. Clés : 8 500 ; 7 ; 12 500 ; 240 ; 10 000 ;
  26 800 ; 500. Révision Q6 : 6 000 est bien l'erreur visée, car le cours dit « national (tout le pays) ».
- **Page 233 (bébés)** : aucun chiffre repris. **Tableau Markdown dans un énoncé** : aucun.
- **Figures** : les 2 rendues et regardées ; aucun texte superposé ni au bord, sens des flèches juste, légendes justes.
- **Fidélité** : « À retenir » et Synthèse couverts ; aucune coquille recopiée ; rien de ⛔. Manque la distinction consommateur / acheteur (M1).
- **Doublons** : ch. 15, 16 et 18 : aucun. Terminale : pratique Q5 et boss Q6 trop proches (M4, M7) ; révision Q1 voisine de
  `14-provocation-des-ventes` quiz Q2, mais elle fait chercher une erreur : admise.

## MAJOR

**M1. `cours.md` : la différence entre consommateur et acheteur manque.** L'exercice n° 2 du manuel (p. 233) la demande, et la p. 279 cite acheteurs,
consommateurs et prescripteurs. Remplacer la phrase « Un **prescripteur** est… » par :
« Trois rôles se distinguent. Le **consommateur** utilise le produit. L'**acheteur** le paie. Le **prescripteur** le conseille ou le recommande à d'autres,
sans forcément l'acheter. Une même personne peut tenir plusieurs rôles : pour un livre scolaire, le parent est l'acheteur et l'élève le
consommateur. » Les questions de M3 et M5 la testent.

**M2. `cours.md` : l'étude documentaire n'a pas de place dans les phases.** Le cours dit que l'étude « débute par une étude documentaire », puis que sa
première phase est la définition. Or pratique Q3 compte la recherche dans les archives comme de la collecte. Dans la liste des phases, écrire :
« la **collecte des données** : on réunit les informations (les données), en commençant par l'étude documentaire, puis en cherchant ce qui manque sur le
terrain ; ». Dans la notion précédente, remplacer « Elle débute par » par « La recherche d'informations débute par ». Même retouche dans `resume.md`.

**M3. `01-pratique` Q4 : récitation.** « Conseille », « n'en achète pas et n'en vend pas » : l'énoncé redonne la définition et élimine lui-même trois options.
Remplacer par un `matching`, d1 :
« Autour d'un dentifrice pour enfants, quatre personnes interviennent. Associe chacune à son rôle. »
- l1 « Le dentiste note le nom du dentifrice sur une feuille pour la famille » → « Prescripteur »
- l2 « La grand-mère règle le tube à la caisse » → « Acheteur »
- l3 « Lina, 6 ans, se brosse les dents avec » → « Consommateur »
- l4 « Le pharmacien commande des tubes et les propose à ses clients » → « Distributeur »

Mélanger l'ordre des rôles. Explication : « Le dentiste oriente le choix : prescripteur. La grand-mère paie : acheteur. Lina utilise le produit :
consommatrice. Le pharmacien le revend : distributeur. »

**M4. `01-pratique` Q5 : le mot du cours donne la clé.** « Mode de vie » est recopié de la liste des critères culturels, « revenus » de celle des critères
économiques ; `14-provocation-des-ventes` pratique Q1 pose déjà la même reconnaissance. Remplacer par, d1 :
« Deux sœurs de 28 et 29 ans partagent la même maison à Sousse et gagnent autant. L'une court chaque matin et achète des tenues de sport ; l'autre n'en
porte jamais. Quelle famille de critères sépare ces deux clientes ? »
- a « Des critères démographiques »
- b « Des critères économiques »
- c « Des critères géographiques »
- d « Des critères culturels » (clé)

Garder l'étiquette sur a, b, c. Explication : « Même sexe, âges voisins, même revenu, même adresse : seule leur façon de vivre les sépare. Le mode de vie
est un critère culturel. »

**M5. `03-revision` Q5 : récitation des phases.** « Pas encore classés » appelle « Classer les réponses », mot pour mot la définition de l'analyse ; pratique
Q3 et boss Q3 testent déjà les phases. Remplacer par une question sur la notion de M1, QCM, d2 :
« Un fabricant de céréales apprend deux choses. Les enfants, qui les mangent, veulent un goût chocolat. Les parents, qui les paient, refusent les paquets
trop sucrés. Quelle décision tient compte à la fois du consommateur et de l'acheteur ? »
- a « Un goût chocolat très sucré, avec un jeu dans le paquet »
- b « Un goût chocolat peu sucré, indiqué sur le paquet » (clé)
- c « Un goût nature peu sucré, indiqué sur le paquet »
- d « Un goût nature très sucré, avec un jeu dans le paquet »

Sans étiquette. Explication : « Le consommateur est l'enfant : il veut du chocolat. L'acheteur est le parent : il veut peu de sucre, et doit pouvoir le
lire. Une seule décision répond aux deux. »

**M6. `quiz` Q3 : la clé se voit à la forme.** Les trois distracteurs portent un nombre, la clé n'en porte pas ; « trois pots par mois » reprend aussi
l'exemple de la savonnerie. Garder l'énoncé, remplacer les options :
- a « Les familles nombreuses achètent plus de pots que les autres »
- b « Une famille dépense en moyenne 90 D de confiture par an »
- c « Deux mères expliquent que le couvercle est dur à ouvrir » (clé)
- d « Les achats de pots doublent quand arrive le ramadan »

Explication : « Les deux mères disent ce qui les gêne : on comprend un comportement, c'est qualitatif, même avec le mot « deux ». Comparer des achats,
calculer une dépense ou constater un doublement, c'est mesurer : c'est quantitatif. »

**M7. `02-boss` Q6 : difficulté 3 sur du rappel.** Trois besoins sont dits satisfaits, un seul ne l'est pas ; le cours donne la règle telle quelle, et
`13-etude-de-marche` pratique Q3 (terminale) pose la même idée. Remplacer par, QCM, d3 :
« Une enquête porte sur 1 000 foyers. Pour chaque besoin : foyers mal satisfaits, puis part de ces foyers prête à payer une solution.
• Rangement des vêtements : 700, dont 30 %
• Cuisson des plats : 120, dont 90 %
• Éclairage du jardin : 400, dont 60 %
• Eau fraîche en déplacement : 580, dont 50 %
Quel besoin offre le plus d'acheteurs possibles ? »
- a « Le rangement des vêtements dans la chambre »
- b « La cuisson des plats pour toute la famille »
- c « L'éclairage du jardin après le coucher du soleil »
- d « Le transport de l'eau fraîche hors du foyer » (clé)

Explication : « Rangement : 700 × 0,30 = 210. Cuisson : 120 × 0,90 = 108. Éclairage : 400 × 0,60 = 240. Eau fraîche : 580 × 0,50 = 290 foyers. Ni le besoin le
plus répandu ni la part la plus forte ne suffisent : il faut les deux. »

**M8. `04-defi` Q2 : la clé annonce qu'elle est la bonne.** L'option d dit « qui remplit les trois conditions ». Remplacer d par « Le segment 4, dont
9 000 personnes sont mal servies ». Clé inchangée ; elle n'est pas la plus longue (51 caractères, b en a 52).

## MINOR

1. `cours.md`, non consommateurs absolus : « ils ne peuvent pas consommer » oublie le refus durable. Écrire « ils ne consommeront jamais ce produit, même si
   on agit (maladie, conviction, impossibilité) ».
2. `cours.md`, plan de marchéage : retirer la phrase « Un **grossiste** achète… ». `03-revision` Q1, c : « « Vente dans 30 librairies du pays » :
   distribution » ; dans l'explication, « le grossiste » devient « les librairies ».
3. `01-pratique` Q1 : « trop chères » reprend l'exemple du miel. Mettre « Rim garde ses lunettes, car elle craint d'avoir mal en posant des lentilles » ;
   explication : « Rim pourrait changer d'avis si on la rassurait ».
4. `01-pratique` Q6 : « et aucune autre région » souffle « régional ». Écrire « et rien ailleurs ».
5. `02-boss` Q3 : « le public visé n'était pas fixé » donne la clé. Écrire « … d'autres de café. Chaque enquêteur avait choisi lui-même son produit et
   les personnes à interroger. Quelle phase a été manquée ? ».
6. `02-boss` Q5, d : « Le nom de la marque bue » est absurde, sans donnée. Ajouter à l'énoncé « • Revenus faibles : 5,8 bouteilles ; revenus élevés :
   6,4 bouteilles » et mettre d « Le niveau de revenu » ; dans l'explication, « le sexe, la région ou le revenu ».
7. `02-boss` Q4, b : « il faut forcément » trahit le distracteur. Écrire « Les trois âges différents imposent trois segments ».
8. `03-revision` Q2, b et d : « Être certain » et « à sa place » s'écartent d'un coup d'œil, et d rejoue le piège du rapport. Mettre b « Attirer vers ses
   jus les clients qui les évitent » et d « Obtenir un délai de paiement de son fournisseur ». Explication, deuxième phrase : « Attirer des clients relève
   de la promotion, et un délai se négocie avec le fournisseur : ce sont des actions, pas des informations. »
9. `03-revision` Q3, c : « prenez-vous votre café » se lit aussi « buvez-vous ». Écrire « Quel jour et dans quel magasin trouvez-vous votre café ? ».
10. `04-defi` Q6 : la recette n'est jamais montrée. Compléter l'exemple des tomates, étape 2 : « Seules 200 caisses se vendent : la recette est de
    200 × 4 = 800 D. »
11. `cours.md`, tableau du plan : « politique produit » et « promotion » ; le manuel et le `::: verifie` disent « politique du produit » et « politique de
    promotion ». Uniformiser, ainsi que dans les options de `03-revision` Q1.
12. `cours.md`, salle de sport : étudiants, salariés, retraités ne relèvent d'aucune des quatre familles listées. Ajouter après la liste « D'autres critères
    existent, comme l'occupation (étudiant, salarié, retraité). »
13. `resume.md` : non consommateurs relatifs et absolus cités sans définition. Ajouter « relatifs : pourraient acheter ; absolus : n'achèteront jamais ».

## Après correction

Composition attendue : 15 QCM, 7 `numeric`, 5 `multi`, 2 `matching`, 1 `ordering`. Clés des QCM : a 4, b 3, c 4, d 4. Refaire
`extraire.py 17-etude-de-marche --mesure`, puis `content:check` et `qa:strict`.

## Revérification

2026-12-26, même auditeur (il a rédigé les remplacements : regard moins neuf que celui d'un tiers). **Verdict : LIVRABLE une fois R1 et R2 posées**, sans
nouvel audit.

- **8 MAJOR et 13 MINOR : tous appliqués**, relus dans les fichiers. La ligne sur les trois rôles dans `resume.md` est juste.
- **Questions remplacées ou réécrites** : résolues depuis `extraire.py`, clés et explications concordantes. Boss Q6 par script : 210, 108, 240, 290, clé d.
  Les 7 `numeric` et l'`ordering` recalculés : inchangés et justes.
- **Grossiste, détaillant** : plus aucune occurrence (cours, résumé, questions, étiquettes).
- **Mesures** : 15 QCM, 7 `numeric`, 5 `multi`, 2 `matching`, 1 `ordering`. Clé la plus longue 0/15, la plus courte 2/15 ; a 4, b 3, c 4, d 4.
- **Gates** : `content:check` et `figures:check` passent ; `qa:strict` ne sort que les « not declared » (fusion à venir) et 4 « not echoed » (faux positif
  connu). Figures identiques au premier rendu.

Retouches, toutes issues de textes proposés par cet audit :

- **R1, à poser. `03-revision` Q2, énoncé : seconde lecture.** « Ce qu'il peut en attendre » peut couvrir b, car on commande une étude pour finir par attirer
  des clients. Écrire : « Un gérant de supérette commande une étude de marché sur les jus frais. Coche tout ce que l'étude lui permet à elle seule, avant toute
  autre action. »
- **R2, à poser. `cours.md`, trois rôles : l'exemple contredit sa phrase.** « Une même personne peut tenir plusieurs rôles : » est suivi de deux personnes
  différentes. Écrire : « Une même personne peut tenir plusieurs rôles, mais pas toujours : pour un livre scolaire, le parent est l'acheteur et l'élève le
  consommateur. »
- **R3, facultative. `01-pratique` Q4, l4** : « commande » et « propose » évoquent aussi l'acheteur et le prescripteur ; l'association reste unique. Écrire :
  « Le pharmacien a ces tubes en rayon et les vend aux familles ».
