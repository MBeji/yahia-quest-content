# AUDIT-18 : `18-prix`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), calculs refaits par script : **30 clés sur 30
confirmées**. Exemples, tableau et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 8 MAJOR, 13 MINOR.** Verdict : **à corriger**, puis
livrable.

Mesures : 11 QCM, 13 `numeric`, 4 `multi`, 2 `ordering`. Clé la plus longue 1/11 (9 %, boss Q3) ; la plus courte 4/11 ; positions a 3, b 3, c 3, d 2.
`qa:strict` : seulement des étiquettes « not declared » (fusion à venir) et des « not echoed » (faux positif connu). `figures:check` : rien.
`content:check` passe.

## Points demandés

- **13 questions chiffrées** : base du taux toujours dite, taux de TVA donné, pas d'arrondi ambigu. Clés : 600 ; 600 ; 4,5 ; 6 000 ; 3 500 ;
  2,832 ; 25 ; 400 ; 24 % ; 32 ; 20 ; −200 ; 23,04. Deux coûts ne disent pas HT (MINOR 8). TTC ↔ HT : 6 questions ; base du taux : 5 ; bénéfice
  total : 6. C'est la limite ; les corrections ramènent les deux premières à 5 et 4.
- **L'erreur redonne la clé** : révision Q1 (M4) ; donnée-piège sans effet : défi Q3 (M5) et défi Q5 (MINOR 7).
- **Formules en décimal** : justes dans le cours et le résumé. Il manque au résumé une relation inverse testée (MINOR 11).
- **Politique de prix** (quiz Q5, révision Q2, défi Q3, défi Q6) : une seule réponse défendable partout.
- **Les cinq questions signalées** : pratique Q3 rejoue l'exemple de Karim (M1). Révision Q1 et défi Q5 ont la même forme mais pas la même inconnue
  (prix payé, bénéfice) : à garder, corrigées. Quiz Q4 inverse le sens du `::: verifie` des glaces et ajoute des pourcentages : à garder. Révision Q3
  inverse l'inconnue de l'exemple des sacs : à garder.
- **Conjoncture** : dans « À retenir », enseignée, jamais testée (M1).
- **Bac anticipé** : ni seuil, ni élasticité, ni le mot « taux de marque ». Mais boss Q1 et défi Q2 refont deux calculs du chapitre 14 de terminale
  (M2, M3).
- **Tableau Markdown dans un énoncé** : aucun. **Figures** : les 2 rendues et regardées, justes, rien de superposé ; un alignement (MINOR 12).
- **Fidélité** : « À retenir » et Synthèse couverts, aucune coquille recopiée. Défi Q4 reprend des données du manuel (M6).

## MAJOR

**M1. `01-pratique` Q3 : rejeu, et conjoncture non testée.** Coût, fourchette des voisins, plafond des clients : c'est l'exemple de Karim avec
d'autres nombres. Remplacer par, QCM, d1, clé c :
« Une fabrique de meubles réunit des informations avant de fixer le prix d'un salon. Laquelle décrit la conjoncture ? »
- a « Un salon revient à 1 400 D à l'atelier »
- b « Un rival vend un salon proche 1 900 D »
- c « Le chômage augmente dans tout le pays » (clé)
- d « Ses clients préfèrent les salons clairs »

Sans étiquette. Explication : « Le chômage du pays décrit la situation de l'économie : c'est la conjoncture. Les autres informations portent sur le coût,
un concurrent et les goûts des clients. » Dans `cours.md`, définition de la conjoncture, ajouter « (emploi, revenus, hausse des prix) » après
« à un moment donné ».

**M2. `02-boss` Q1 : données de la terminale.** Coût 48 D, 20 % du coût ou 20 % du prix, 57,600 contre 60 D : ce sont l'exemple et le piège du cours
`14-provocation-des-ventes`, et la distinction que la fiche réserve au Bac. Remplacer par, `numeric`, d3, unité %, clé **25** :
« L'État plafonne le prix d'un produit à 23,600 D TTC. La TVA est de 18 %. Le produit revient au fabricant à 16 D HT. S'il vend au prix plafond, quel
pourcentage de son coût de revient son bénéfice représente-t-il, en % ? »
Explication : « Prix plafond HT : 23,600 ÷ 1,18 = 20 D. Bénéfice : 20 − 16 = 4 D. Part du coût : 4 ÷ 16 = 0,25, soit 25 %. Sans retirer la TVA, on
trouverait 47,5 %, car on compterait la taxe comme un gain. »
Montrer le calcul dans `cours.md`, exemple du tabouret, fin de l'étape 5 : « Le bénéfice de 5 D vaut 5 ÷ 25 = 0,20, soit 20 % du coût. »

**M3. `04-defi` Q2 : re-chiffrage de la terminale.** TTC ÷ 1,18 puis × (1 − taux sur le prix) : c'est `14-provocation-des-ventes` boss Q2, plus une
division. Remplacer par, `numeric`, d3, unité D, clé **95** (activité « prix unifié » du manuel, non exploitée) :
« Un fabricant de tables a vendu 300 tables à 90 D HT et 200 tables à 100 D HT. Une table lui revient à 70 D. Il veut maintenant un prix unique et
prévoit de vendre 480 tables. Quel prix unique HT lui donne le même bénéfice total qu'avant, en D ? »
Explication : « Bénéfice d'avant : 300 × 20 + 200 × 30 = 12 000 D. Par table prévue : 12 000 ÷ 480 = 25 D. Prix unique : 70 + 25 = 95 D. Le prix moyen
d'avant, 47 000 ÷ 500 = 94 D, ne suffit pas : il se vend moins de tables. »

**M4. `03-revision` Q1 : l'erreur visée donne la clé.** Sans la TVA, on lit B 40, D 40,500, C 49,400, A 50 : le même ordre que la clé. Mettre
« Boutique A : 46 D TTC ». Clé : `["a","b","d","c"]` (46 ; 47,200 ; 47,790 ; 49,400). Sans TVA on trouve B, D, A, C ; sans remise A, B, C, D. Explication :
commencer par « A = 46 D » et ajouter « Comparer 40 D HT à 46 D TTC tromperait : il faut les mêmes bases. »

**M5. `04-defi` Q3 : le seuil de 800 cartons ne sert à rien.** Avec 15 D partout, 27 D donne 500 × 12 = 6 000 D, toujours sous 6 800 D : l'élève qui
ignore le seuil a juste, et la question devient l'exemple de la boisson. Mettre « 27 D : 600 cartons vendus ». Clé inchangée (b) : 600 × 10 = 6 000 D ;
en oubliant le seuil, 600 × 12 = 7 200 D mène à l'option a. Explication : « Bénéfices : 1 000 × 5 = 5 000 D ; 850 × 8 = 6 800 D ; 600 × (27 − 17) = 6 000 D,
car 600 est sous 800 cartons. Le plus grand volume est à 20 D, le plus grand bénéfice à 23 D. »

**M6. `04-defi` Q4 : quatre réponses justes, un seul distracteur, données du manuel** (13 et 11 D, 10 000 et 14 000 pièces, p. 235-236). Énoncé : « de 15 D
à 13 D HT. Les ventes mensuelles montent de 8 000 à 11 000 pièces et la pièce revient toujours à 11 D ». Options, clé `["a","d","e"]` :
- a « Le chiffre d'affaires mensuel a augmenté de 23 000 D »
- b « Le bénéfice sur chaque pièce a baissé du même pourcentage que le prix »
- c « Le bénéfice total a augmenté comme les quantités vendues »
- d « Le bénéfice total mensuel a diminué de 10 000 D »
- e « Il faudrait 16 000 pièces pour retrouver l'ancien bénéfice »

Explication : « Chiffre d'affaires : 120 000 puis 143 000 D. Bénéfice par pièce : 4 puis 2 D, soit moitié moins, alors que le prix ne perd que 2 D sur 15.
Bénéfice total : 32 000 puis 22 000 D. Pour retrouver 32 000 D à 2 D la pièce, il faut 16 000 pièces. »

**M7. `03-revision` Q6 : rejeu de l'exemple du tabouret** (base prix de vente, 25 ÷ 0,80), et même calcul que `14-provocation-des-ventes` défi Q1.
Changer l'inconnue : on cherche la base. QCM, d2, clé b :
« Une chaise vendue 75 D HT revient à 45 D HT. La TVA est de 18 %. Le commerçant annonce « 40 % de bénéfice ». Sur quelle base a-t-il calculé ce taux ? »
- a « Le coût de revient de la chaise » (étiquette `base-du-taux-confondue`)
- b « Le prix de vente HT de la chaise » (clé)
- c « Le prix de vente TTC de la chaise » (étiquette `ht-ttc-confondus`)
- d « Le coût de revient augmenté de la TVA » (sans étiquette)

Explication : « Bénéfice : 75 − 45 = 30 D. Or 30 ÷ 75 = 0,40 : le taux porte sur le prix de vente HT. Sur le coût, on aurait 30 ÷ 45, soit environ 67 %. »

**M8. `02-boss` Q5 : distracteurs trahis.** « Oblige » et « garantit » s'éliminent à la lecture, et c recopie l'énoncé (25 dépasse 23) en éliminant b.
Garder l'énoncé, a et d ; clé inchangée `["a","c","d"]` :
- b « Le bénéfice par portefeuille a baissé d'un quart »
- c « Même à 23 D, elle gagnerait moins par pièce qu'avant »
- e « Le concurrent gagne lui aussi 1 D par portefeuille »

Explication : « Avant : 22 − 18 = 4 D ; maintenant 22 − 21 = 1 D, soit trois quarts de moins. À 23 D, le gain serait de 2 D, encore sous 4 D. Baisser le coût
redonne de la marge sans toucher au prix. Le coût du concurrent est inconnu : son gain aussi. »

## MINOR

1. `quiz` Q6 : même réponse que `quiz` Q3 (600). Mettre 250 maillots : 250 × 3 = **750** D.
2. `01-pratique` Q1 : la réponse 4,500 D est le prix du premier exemple du cours. Mettre 6 000 D de chiffre d'affaires : clé **5** D.
3. `quiz` Q5 : l'énoncé récite la définition de l'écrémage, et « alignement sur les coûts » n'est pas enseigné. Écrire : « Une marque sort un casque audio à
   900 D ; les autres valent de 150 à 300 D. Sur un marché de 200 000 casques par an, elle prévoit d'en vendre 400. Quelle est sa visée ? » a « Prendre des
   clients à toutes les marques rivales », b « Vendre un gros volume dès la première année », c « Écouler un stock ancien à un prix réduit », d « Toucher
   une clientèle restreinte et aisée » (clé). Étiquette `strategie-mal-reconnue` sur a et b. Explication : « Un prix très élevé et peu de ventes visées :
   c'est la stratégie d'écrémage. La conquête du marché chercherait au contraire le volume. »
4. `01-pratique` Q5 : « sans argent » donne la clé. Supprimer ces deux mots.
5. `02-boss` Q3 : clé strictement la plus longue. Mettre c « En mai, une autre cause que le prix agit sur les ventes ».
6. `02-boss` Q2 : même décor que l'exemple du shampooing (société, pharmacie). Mettre « Une droguerie vend un pot de peinture 39 D HT » et « la société qui
   le lui fournit » ; adapter l'explication. Le calcul inversé est bon.
7. `04-defi` Q5 : oublier la remise du tapis ne change pas l'ordre. Mettre « coût de revient 38 D » : 49,500 − 38 = 11,500 D. Clé : `["b","d","a","c"]`
   (12 ; 11,500 ; 10 ; 9). Sans la remise, le tapis passerait à tort en tête.
8. `04-defi` Q1 et Q5 : le coût ne dit pas HT alors que le prix est TTC. Écrire « 46 D HT » et « Les coûts de revient sont HT. »
9. `03-revision` Q5, d : réfrigérateur et chaussures, absurde. Mettre « Un jean et une veste montrés dans la même vitrine » ; dans l'explication, « et le
   jean se porte sans la veste ».
10. Étiquettes `fixe-sur-un-seul-element` à retirer de `03-revision` Q2 a (calculer son coût) et de `quiz` Q5 b : l'erreur décrite n'y mène pas.
11. `resume.md` : ajouter « Base coût : coût = prix ÷ (1 + taux). Base prix de vente : coût = prix × (1 − taux). » (testé en boss Q2), « Bénéfice total =
    bénéfice par unité × quantité » et une ligne sur l'écrémage : « prix élevé, clientèle restreinte ».
12. `cours.md`, figure 2 : « + bénéfice » est au-dessus de sa flèche et « + TVA » au-dessous. Mettre `y="26"` aux deux.
13. `03-revision` Q4 et Q5 portent toutes deux sur la vente liée, une seule phrase du manuel. Acceptable (un calcul, une reconnaissance) ; ne pas en
    ajouter.

## Après correction

Composition inchangée : 11 QCM, 13 `numeric`, 4 `multi`, 2 `ordering` ; clés des QCM a 3, b 3, c 3, d 2 ; clé la plus longue attendue 0/11. Refaire
`extraire.py 18-prix --mesure`, puis `content:check` et `qa:strict`.

## Revérification

2026-12-26, même auditeur. **Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 1 MINOR nouveau, à poser avant de livrer.

- **8 MAJOR et MINOR 1 à 12 appliqués**, contrôlés un par un dans les fichiers. MINOR 13 ne demandait rien.
- **Questions remplacées ou rechiffrées** : calculs refaits par script, toutes les clés justes. Cette relecture n'est pas à l'aveugle au sens strict :
  j'avais proposé ces questions. Clés : quiz Q6 750 ; pratique Q1 5 ; boss Q1 25 ; défi Q2 95 ; révision Q1 a, b, d, c ; défi Q3 b (5 000 ; 6 800 ;
  6 000, et 7 200 à 27 D si l'on oublie le seuil) ; défi Q4 a, d, e ; défi Q5 b, d, a, c ; révision Q6 b (40 %, contre 67, 34 et 56 % sur les autres bases).
- **Ajout de l'auteur** (« bénéfice par unité = bénéfice total ÷ quantité », retour 900 ÷ 300 = 3 D) : juste, sans contradiction avec le reste. Il montre
  l'opération que demande défi Q2 sans en donner la suite d'étapes.
- **Seconde lecture** : cherchée dans chaque énoncé réécrit ; une seule trouvée, ci-dessous.
- **Mesures** : clé la plus longue 0/11 ; la plus courte 3/11 ; positions a 3, b 3, c 3, d 2. `content:check` et `figures:check` passent ; `qa:strict` : étiquettes
  « not declared » (à fusionner) et 2 « not echoed » (faux positif connu). Figure 2 rendue et regardée : les deux libellés sont alignés.

**MINOR 14. `04-defi` Q4, e : le prix n'est pas dit.** Aux 15 D d'avant, 8 000 pièces suffisent ; 16 000 ne vaut qu'à 13 D. Remplacer l'option par
« À 13 D, il faudrait 16 000 pièces pour retrouver l'ancien bénéfice ». Clé et explication inchangées.
