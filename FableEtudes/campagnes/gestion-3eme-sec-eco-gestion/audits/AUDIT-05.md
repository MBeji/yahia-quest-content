# Audit du chapitre 05-objectifs-approvisionnement (2026-12-26)

**Verdict : À CORRIGER.** 1 BLOCKER, 7 MAJOR, 9 MINOR.

- **À l'aveugle** : 30 questions résolues sans clés, puis comparées. 30 identiques ; la clé de `02-boss` Q6 reste contestable (B1).
- **Calculs** refaits par script : 5 jours ; 30 vitres ; 14 700 D ; 8,200 D. Exemples et `::: verifie` du cours : justes.
- **Forme** : 17 QCM, clé strictement la plus longue 0/17, la plus courte 2/17, clés a 3, b 6, c 4, d 4. 13 questions hors QCM.
- **Gates** : `content:figures:check` sans défaut. `content:check` et `content:qa:strict` : seulement « not declared » (étiquettes à fusionner).
- **Fidélité** : aucun élément ⛔, aucune erreur imprimée recopiée, rien d'attribué à tort au manuel. « Risque » et « profit espéré »
  sont définis sans citer le manuel : correct, mais la définition est incomplète (M2).

## BLOCKER

**B1. `02-boss` Q6 (levure) : deux réponses défendables.** Clé a, b, e pour « les mesures qui protègent **directement** l'arrivée de la
levure ». Le fournisseur a déjà annoncé ses pertes : étudier ses comptes (a) informe, sans protéger l'arrivée ; évaluer les quantités (e) ne
la protège pas non plus si le fournisseur disparaît. Un élève qui coche seulement b raisonne bien. Remplacer la question :

> Une boulangerie industrielle relit ses notes du mois. Coche tous les constats qui annoncent un risque de rupture des livraisons.

- a « Son unique producteur de levure perd de l'argent depuis trois ans » (**juste**)
- b « Le sucre coûte 2 % de plus que l'an dernier, chez ses trois vendeurs »
- c « Les œufs livrés sont un peu plus petits que prévu »
- d « Personne n'a prévu les besoins de beurre pour la forte saison » (**juste**)
- e « La farine arrive à l'heure, dans un nouvel emballage »

Clé `["a","d"]`. Explication : « Un producteur unique fragile peut cesser de livrer, et un besoin non prévu peut ne pas être servi à temps. Le
sucre concerne le prix, les œufs la qualité ; la farine arrive normalement. »

## MAJOR

**M1. `cours.md` § 2 : continuité et sécurité ne se distinguent pas.** Le tableau donne les actions sans le but de la continuité, que le manuel
imprime (« créer et entretenir des relations stables avec les fournisseurs »). La phrase « Certaines actions se ressemblent… » constate le
recouvrement sans donner de repère. La remplacer par : « Certaines actions se ressemblent, car les objectifs se complètent. Pour les
distinguer, regarde le but. La **continuité** vise des relations stables avec les fournisseurs. La **sécurité** vise à éviter les ruptures et à
protéger ce qui est stocké. Les **délais** visent une livraison rapide et régulière. La solidité d'un fournisseur sert à la fois la
continuité et la sécurité. »

**M2. `cours.md` § 5 : le profit espéré est testé avec un indice non enseigné.** La définition parle d'un « gain » ; l'exemple, le
`::: verifie` et `01-pratique` Q6 le déduisent du poids dans les dépenses, sans que la règle soit dite. De plus « peu de fournisseurs » est
rangé parmi les effets du risque, alors que c'en est une cause. Remplacer les deux premières phrases de la définition par : « Le **risque
d'approvisionnement** est le risque de ne pas être servi comme prévu (rupture, retard) ; il est fort quand peu de fournisseurs vendent le
produit. Le **profit espéré** est le gain que l'entreprise peut tirer d'une meilleure façon d'acheter ce produit ; il est souvent fort quand
le produit pèse lourd dans ses dépenses. » Ne pas l'attribuer au manuel.

**M3. `01-pratique` Q4 (garage) rejoue l'exemple du § 1.** « Acheminer les pièces jusqu'aux mécaniciens » est « Porter les planches à
l'atelier ». Remplacer :

> Dans un garage, les fournisseurs livrent les bonnes pièces à l'heure. Pourtant, des pneus s'abîment au soleil dans la cour et les
> mécaniciens attendent leurs pièces. Que faut-il améliorer d'abord ?

- a « La mission d'achat, car les pneus viennent d'un fournisseur » (étiquette `mission-achat-logistique-confondues`)
- b « Les deux missions, car toute perte vient d'un fournisseur »
- c « La fonction production, car les mécaniciens attendent »
- d « La mission logistique, car rangement et trajets échouent » (**clé**)

Explication : « Les fournisseurs font leur travail. Le stockage et la circulation des pièces fonctionnent mal : c'est la mission logistique. »

**M4. `03-revision` Q4 (sacs haut de gamme) rejoue le `::: verifie` du § 3** (chocolatier haut de gamme : la qualité passe devant). En
plus, a et c sont absurdes, et le critère de la concurrence n'est testé nulle part. Remplacer :

> Deux fabricants de sacs achètent le même cuir. P classe ses objectifs ainsi : qualité, délais, prix. R les classe ainsi : prix, délais,
> qualité. Quelle explication est la plus logique ?

- a « P vend du haut de gamme, R affronte des rivaux à bas prix » (**clé**)
- b « P vise les petits budgets, R vend des modèles uniques et chers »
- c « P et R ont la même image et les mêmes concurrents »
- d « R s'est trompé, car la qualité vient partout en premier »

Explication : « Le classement dépend des orientations, de l'image et de la concurrence. Le haut de gamme pousse la qualité ; des rivaux à bas
prix poussent les coûts. Aucun classement ne vaut pour tous. »

**M5. `03-revision` Q2 (moteurs) recopie le tableau du § 4 et son piège**, et ses deux distracteurs se trahissent (« garantit », « les plus
sûres grâce à la distance »). Remplacer par un cas à lire :

> Une société compare deux moteurs (données de l'exercice). Local : 900 D livré, délai de 5 jours, livraisons régulières. Étranger : 780 D
> affichés, plus 60 D de transport et 50 D de droits de douane, délai de 40 jours, deux retards l'an passé, technologie nouvelle absente
> du moteur local. Coche toutes les affirmations exactes.

- a « Tous frais compris, le moteur étranger coûte moins cher » (**juste**, 890 D)
- b « L'écart de coût réel entre les deux dépasse 100 D »
- c « Le moteur étranger donne accès à une innovation » (**juste**)
- d « Le vendeur local est le plus sûr pour les livraisons » (**juste**)
- e « Les conditions sont égales : l'usage est de choisir le local »

Clé `["a","c","d"]`. Explication : « Étranger : 780 + 60 + 50 = 890 D, soit 10 D de moins que le local, et non 120 D. Il apporte une
innovation, mais ses livraisons sont moins sûres. Coût, délai et technique diffèrent : les conditions ne sont pas égales. »

**M6. `04-defi` Q2 (encre) double `06-achats…/03-revision` Q4** (un seul grossiste, puis quatre : mêmes effets à cocher). Elle recopie aussi le
tableau, et b et e se trahissent (« suppriment », « garantiraient »). Remplacer par un `numeric` (d3, unité D) :

> Une société achète 1 200 cartouches d'encre par an, à 20 D l'une. Un fabricant unique lui accorderait 12 % de remise. Si elle partage ses
> achats entre trois fabricants, chacun ne lui accorde que 5 %. Combien de D par an paie-t-elle en plus pour ne pas dépendre d'un seul
> fabricant ?

Clé `1680`. Explication : « Achats bruts : 1 200 × 20 = 24 000 D. Remise unique : 2 880 D. Remise à trois : 1 200 D. Écart : 1 680 D par an :
c'est le prix d'une dépendance plus faible. » Montrer l'opération au § 4, après le tableau : « Une remise de 10 % sur 5 000 D d'achats fait
économiser 5 000 × 10 ÷ 100 = 500 D. »

**M7. Les six `multi` ont tous exactement trois réponses justes sur cinq** (leçon 14) : l'élève le remarque vite. B1 en ramène un à deux
et M6 en retire un. Modifier aussi `04-defi` Q5 : enlever de l'énoncé « cadres mis au point par les deux bureaux d'études ; ». Clé
`["a","c"]`. Explication : « Les quantités modifiables servent la flexibilité et la pénalité sert les délais. Un prix plus élevé ne prouve pas
une meilleure qualité, et rien ne concerne l'entrepôt. »

## MINOR

**m1. `02-boss` Q5 (bocaux)** : la clé reprend « la chaîne » de l'énoncé, et l'explication ne réfute pas c. d devient « Nabeul, car ses délais sont
courts et sans surprise ». Ajouter à l'explication : « Les conditions ne sont pas égales (prix et délais diffèrent) : la règle du vendeur
local ne s'applique pas. » Y écrire « la continuité des livraisons » au lieu de « la continuité ».

**m2. `04-defi` Q4 (argile)** : un arrêt « faute de livraison » relève de la continuité ou de la sécurité. Une seule option convient, donc pas
de double réponse ; écrire dans l'explication « la continuité des livraisons ».

**m3. Figure du § 2 (rendue et regardée)** : les flèches vers Continuité et Sécurité n'ont que 8 px, leur pointe passe sous l'ellipse. La légende
parle de la « politique d'approvisionnement », absente du dessin. Mettre `rx="48"` à l'ellipse ; tracés horizontaux `M132 120 L112 120` et
`M228 120 L248 120` ; départs obliques à x = 141 (gauche) et x = 219 (droite). Légende : « Les six objectifs de l'approvisionnement ».

**m4. Même action trois fois** : la protection du dépôt est la clé de `quiz` Q3 et de `03-revision` Q1 (et un distracteur de l'ancienne
`02-boss` Q6). Dans `03-revision` Q1, c devient « Prévision des besoins de l'année : flexibilité » ; explication : « Prévoir ses besoins
sert la continuité. La flexibilité consiste à s'adapter quand le besoin change. »

**m5. `03-revision` Q6 (vitres)** : même taux de 2 % que l'exemple de la farine, une seule opération. Prendre 4 % : clé `60`,
explication « 1 500 × 4 ÷ 100 = 60 vitres ». Difficulté 1.

**m6. `quiz` Q5 (sous-traiter)** : reconnaissance directe de la définition, difficulté 1 et non 2.

**m7. `quiz` Q4, option e** : le manuel parle du client qui intervient dans la conception ; ici c'est l'inverse. Écrire « Participer avec le
fournisseur à la conception d'un agenda ».

**m8. Étiquettes** : retirer `prix-seul-critere` de `02-boss` Q4 a (juger au seul prix mène à Y, pas à cette option). Ajouter
`matrice-axes-mal-lus` à `04-defi` Q1 a (profit lu à l'envers : A, puis C) et c (risque lu à l'envers : D, puis B).

**m9. `04-defi` Q3 et Q6, explications** : supprimer les doublons « (14700) » et « (8,2) ».

## Contrôles sans défaut

- **Figure de `04-defi` Q1** : rendue, axes lisibles, clé non révélée.
- **Rejeu examiné et accepté** : `02-boss` Q2 (case retrouvée depuis les actions), `03-revision` Q5 (case qui change), `04-defi` Q3
  (deux seuils puis le prix) et Q6 (prix affiché cherché) inversent ou combinent les exemples.
- **Terminale** : le chapitre 10 du Bac traite la sous-traitance par le calcul ; aucune question commune.
- **Chapitres 01 à 04, 06, 07** : un seul doublon (M6). 06 et 07 étaient en cours d'écriture : à revérifier après leur audit.
- **Résumé et encadré « À retenir »** : complets.

## Après correction

17 QCM, clés a 4, b 5, c 4, d 4. Longueurs proposées (M3, M4, m1) mesurées par script : aucune clé strictement la plus longue.

## Revérification (2026-12-26)

**Verdict : LIVRABLE**, une fois les étiquettes fusionnées. 0 BLOCKER, 0 MAJOR, 2 MINOR facultatifs.

- **Points de l'audit** : B1, M1 à M7 et m1 à m9 constatés dans les fichiers.
- **Questions** : les questions remplacées ou retouchées, refaites depuis l'extraction sans clés, donnent les clés posées. Calculs refaits
  par script : 60 vitres ; 890 D ; 1 680 D ; 14 700 D ; 8,2 D. Explications justes, étiquettes cohérentes avec leurs options.
- **Écarts de l'auteur acceptés** : question des vitres en tête de la révision ; « Prévision des besoins annuels » ; valeurs sans espace.
- **Forme** : 17 QCM, clé strictement la plus longue 0/17, la plus courte 2/17, clés a 4, b 5, c 4, d 4. `multi` : 3, 3, 2, 3 et 2 réponses justes.
- **Doublons avec 06 et 07** (énoncés relus, version du jour) : aucun. `06/03-revision` Q4 a changé de sujet ; le doublon de M6 a disparu.
- **Figure du § 2** : rendue et regardée ; les six flèches sont visibles et atteignent leur cadre, la légende correspond au dessin.
- **Gates** : `content:check` et `content:figures:check` sortent en 0. `content:qa:strict` sort en 1 ; pour ce chapitre, uniquement 19
  messages « not declared », à lever par la fusion de `etiquettes/05.json`.

MINOR facultatifs : **r1.** `04-defi` Q2, explication : « 1680 D » voisine avec « 24 000 D » et « 2 880 D » ; écrire « 1 680 D » si le contrôle
le permet. **r2.** `cours.md` § 4 : la phrase sur la remise de 10 % arrive sans lien ; commencer par « Chez un fournisseur unique, une
remise de 10 %… ».
