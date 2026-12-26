# AUDIT-12 : `12-modes-de-production`

2026-12-26, auditeur en contexte vierge. 30 questions résolues avant lecture des clés, calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 10 MAJOR, 10 MINOR.**
Verdict : **à corriger**, puis livrable. Les gates n'ont pas été lancés (hors consigne).

Mesures : 13 QCM, 10 `numeric`, 6 `multi`, 1 `ordering`. Clé la plus longue 2/13 (15 %) ; la plus courte 3/13 ; positions a 3, b 3, c 4, d 3.
Figure rendue et regardée : flèches justes, rien ne se superpose, un mot serré (MINOR 6).

## Points demandés

- **Calculs ajoutés** : aucun n'est attribué au manuel, qui n'en contient pas ici.
  - Stock de produits finis : formule, tableau et `verifie` présents, utile au thème (l'activité n° 3 parle du maximum de juin). Déjà au ch. 09.
  - Argent immobilisé : défini et montré, utile (c'est l'avantage cité par la Synthèse).
  - Bénéfice : défini en une phrase, **jamais calculé** dans le cours, alors que boss Q3, défi Q2 et défi Q4 l'exigent : M2.
- **Atelier qui relèverait de deux modes** : aucun cas ambigu dans les questions. Chaque lot porte ses dates ou son déclencheur. Le devis
  sans réponse (quiz Q6, défi Q6) est tranché par la définition du cours.
- **« Unitaire » et 1 000 tables** : bien traité, conforme au point à surveiller de la fiche. Mais deux définitions restent en absolu : M1.
- **Quiz Q3** : pas un rejeu exact, clé la plus longue : MINOR 1. **Pratique Q6** : rejeu, M4. **Révision Q5** : rejeu, M7.
- **Terminale** : aucune question identique ni rechiffrée. **Ch. 09** : un doublon, M3. **Ch. 10, 11, 13** : rien.

## MAJOR

**M1. `cours.md` : deux définitions excluent des cas que le cours classe dedans (leçon 15).**
- § 3 : « Le produit est **personnalisé** ». Or les tabliers de l'école sont identiques à ceux de la boutique, et quiz Q6 b (modèle de
  catalogue) est sur commande. Écrire : « Le produit est **en général personnalisé** : fait aux dimensions, au motif ou au nom du client. »
- § 2 : « consiste à fabriquer un grand nombre d'articles identiques ». Or le `verifie` du § 1 classe une seule lampe sur stock. Ajouter après la
  définition : « C'est le cas courant. Une pièce isolée fabriquée sans commande est aussi sur stock : le critère reste la commande. »
- § 4, tableau, coût sur commande : « plus élevé, car le produit est à part » devient « plus élevé en général : pas de grande série ».

**M2. `cours.md` § 4 : le bénéfice est testé trois fois et jamais calculé (leçon 12).** Ajouter après « Les sacs invendus d'un fabricant » :

```
::: exemple Le bénéfice d'un lot avec des invendus
Un atelier fabrique d'avance 100 trousses à 20 D l'une. Il en vend 70 à 30 D, puis solde les 30 autres à 5 D.

1. Coût : 100 × 20 = 2 000 D, car on paie aussi la fabrication des invendus.
2. Recette : 70 × 30 + 30 × 5 = 2 100 + 150 = 2 250 D.
3. Bénéfice : 2 250 − 2 000 = 250 D.

:::
```

Un seul mode est montré : boss Q3 (écart entre deux modes) et défi Q2 (égalité) gardent leur étape propre.

**M3. `01-pratique` Q5 : doublon du ch. 09.** Même suite d'étapes que l'exemple « Retrouver une sortie effacée » (18 + 50 − sorties = 24).
Remplacer par un QCM, d2 : « Une usine de brosses fabrique sur stock 3 000 brosses par mois. Le 1er mai, elle en a 400 en stock. Ventes prévues :
3 200 en mai, 3 300 en juin, 3 400 en juillet, 2 600 en août. Quel est le premier mois où elle ne pourra pas servir toutes les ventes prévues ? »
Options : a « Mai » ; b « Juin » ; c « Juillet » ; d « Août ». Clé `b`. Explication : « Fin mai : 400 + 3 000 − 3 200 = 200 brosses, les ventes sont
servies grâce au stock. En juin : 200 + 3 000 = 3 200 brosses pour 3 300 demandées, il en manque 100. »

**M4. `01-pratique` Q6 : rejoue la définition.** Le cours dit « perte de valeur : produit démodé » ; la clé dit « se démodent et valent moins ». Clé
la plus longue, et l'étiquette de a et c (avantage de l'autre mode) ne décrit pas l'erreur. Remplacer par un `numeric`, d2 : « Une
fabrique solde un vieux stock de lampes à 17 D l'une. Chaque lampe avait coûté 25 D à fabriquer. Sur ce stock, elle perd 480 D par rapport à son
coût. Combien de lampes a-t-elle soldées ? » Clé `60`, unité `lampes`. Explication : « Perte par lampe : 25 − 17 = 8 D. Nombre de lampes :
480 ÷ 8 = 60. »

**M5. `03-revision` Q1 : rejoue l'exemple « Le délai pour un même client »** (attente + fabrication + livraison, ou livraison seule), quatre fois
de suite. Boss Q4, boss Q5 et défi Q3 refont déjà cette somme. Inverser, `numeric`, d2 : « Un client veut sa porte sur mesure 21 jours au plus
après sa commande. L'atelier mettra 6 jours à la fabriquer et 2 jours à la livrer. Avant elle, il doit terminer d'autres commandes, de 3 jours chacune.
Combien de ces commandes, au maximum, peuvent passer avant la porte ? » Clé `4`, unité `commandes`. Explication : « Attente possible :
21 − 6 − 2 = 13 jours. 13 ÷ 3 = 4,3 : quatre commandes prennent 12 jours, une cinquième ferait dépasser la date. »

**M6. `03-revision` Q2 : confond ventes régulières et flux de production régulier.** L'énoncé ne donne que des **ventes prévues**. Le cours définit
le flux comme « la quantité qui sort des ateliers », et sa papeterie fabrique 8 000 cahiers par mois avec des ventes très irrégulières : chaque
atelier de la question pourrait faire de même. Récrire, d2 : « Quatre ateliers ont chacun 2 000 articles en stock au départ. Voici leurs quatre
mois suivants. Lequel a un flux de production régulier ? » Options :
- a « Jouets : 100, 900, 50 puis 1 200 fabriqués ; 500 vendus chaque mois » ;
- b « Fanions : 0, 0, 2 000 puis 0 fabriqués ; 300 vendus chaque mois » ;
- c « Craies : 500 fabriquées par mois ; 100, 900, 50 puis 1 200 vendues » ;
- d « Masques : 800, 200, 0 puis 600 fabriqués ; 400 vendus chaque mois ».

Clé `c` (66 caractères ; a en a 67). Aucun stock ne devient négatif (vérifié). Explication : « Le flux de production est ce qui sort des ateliers. Les
craies sortent au rythme de 500 par mois ; le stock absorbe les ventes irrégulières. Les trois autres ont des ventes régulières, mais une
fabrication irrégulière. »

**M7. `03-revision` Q5 : rejoue le tableau comparatif et trois questions du chapitre.** c = délai (pratique Q4), e = article standard (quiz
Q2), a = dépréciation (pratique Q6). Remplacer par un QCM, d2 : « Une fabrique produit des ventilateurs sur stock. Fin juin, l'argent immobilisé dans
ses ventilateurs finis dépasse ce qu'elle avait prévu. Quel fait peut l'expliquer ? » Options :
- a « Elle a relevé le prix de vente de 5 D, sans effet sur les ventes » ;
- b « Elle a acheté d'avance des moteurs pour les prochains lots » (étiquette `stock-de-matieres-confondu`) ;
- c « Elle a servi une commande imprévue avec des ventilateurs finis » ;
- d « Elle a vendu moins que prévu, sans ralentir la fabrication ».

Clé `d`. Explication : « Fabriquer autant et vendre moins laisse plus de ventilateurs finis en magasin. L'argent immobilisé se compte au coût, pas au
prix de vente. Les moteurs sont des matières, et une commande servie fait baisser le stock. »

**M8. `03-revision` Q6 : la clé récite la définition** (« fixés d'avance selon la demande prévisionnelle »). Les trois autres options commencent par la
même idée (« chaque acheteur ») et tombent ensemble. L'énoncé donne aussi la méthode de défi Q6. Remplacer par un `numeric`, d2 : « Une fabrique de
balais produit sur stock. Pour juillet, elle prévoyait de vendre 1 200 balais et de finir le mois avec 150 en stock. Elle a fabriqué exactement la
quantité prévue, aucun balai n'est perdu, et il en reste 420 le 31 juillet. Combien en a-t-elle vendu en juillet ? » Clé `930`, unité `balais`. Explication :
« La fabrication a suivi le programme : le stock en trop vient des ventes manquées. 420 − 150 = 270 balais de moins que prévu, donc
1 200 − 270 = 930 vendus. »

**M9. `02-boss` Q1 : même question que quiz Q1, et rejeu de l'exemple de Sahloul.** Comparer date de lancement et date de commande, puis compter ; le lot 1 est
le point 3 de l'exemple. Quatre reconnaissances simples ne font pas une d3. Remplacer, d3 : « En mars, la menuiserie Trad livre 900 meubles, tous
commandés ferme. Une partie sort de son stock de produits finis : 320 meubles le 1er mars, 150 ajoutés en mars, fabriqués sans commande, et 200
restants le 31 mars. Aucun n'est perdu. Les autres meubles livrés ont été lancés après leur commande. Combien des meubles livrés ont été produits sur
commande ? » Clé `630`, unité `meubles`. Explication : « Sortis du stock : 320 + 150 − 200 = 270 meubles, produits sur stock même si un client les a
ensuite commandés. Produits sur commande : 900 − 270 = 630. »

**M10. `02-boss` Q6 : la clé est la règle du § 1 mot pour mot**, cotée d3. Remplacer par un document à lire, d3, même contexte :

« Une fromagerie affirme qu'elle ne travaille plus que sur commande. Voici son registre de mai.

| Lot | Fromages | Devis envoyé | Commande ferme | Lancement | Livraison |
| --- | -------- | ------------ | -------------- | --------- | --------- |
| 1   | 900      | le 2         | le 4           | le 6      | le 12     |
| 2   | 60       | le 5         | le 9           | le 7      | le 14     |
| 3   | 200      | aucun        | le 8           | le 15     | le 27     |
| 4   | 20       | le 10        | le 11          | le 12     | le 16     |

Quel lot contredit cette affirmation ? »

Options : a « Le lot 1 » (étiquette `mode-selon-la-quantite`) ; b « Le lot 2 » ; c « Le lot 3 » ; d « Le lot 4 ». Clé `b`. Explication : « Le lot 2 a été
lancé le 7, alors que le client ne s'est engagé que le 9 : un devis n'est pas une commande ferme. Les autres ont attendu la commande. Ni la
quantité, ni la longueur du délai ne changent le mode. »

## MINOR

1. `quiz.json` Q3 : clé strictement la plus longue. Option d : « Le programme de fabrication établi pour les autres clients » (58 caractères
   contre 50). Dans l'énoncé, « compagnie » devient « compagnie de transport ».
2. Explications qui citent une option par son rang. `01-pratique` Q1 : « Seul « Nous commandons… » est un engagement d'acheter. » `04-defi` Q3 : « Les
   40 rampes : 10 + 8 + 1 = 19 jours, prix suffisant. Les 25 rampes : 10 + 5 + 1 = 16 jours, juste à temps. Les 60 rampes demandent 23 jours, les
   20 rampes sont sous le coût, et l'atelier ne travaille pas l'inox. »
3. Milliers sans espace dans des explications : boss Q2 (3 000), boss Q3 (2 650), défi Q1 (2 700), défi Q6 (1 395).
4. `02-boss` Q5 : pendant l'écoulement, les rideaux vendus ont encore l'ancien coût. Écrire « … passe sur commande. Une fois l'ancien stock écoulé : coût
   de 38 D par rideau, puis 2 jours d'attente… » et « Coche toutes les affirmations exactes à partir de ce moment. »
5. `quiz.json` Q2 : « culot » n'est défini nulle part (leçon 20). Option b : « Obtenir une forme faite pour sa vieille lampe de famille » ; adapter
   l'explication (« Une forme faite pour… »). Elle a la même longueur que d (56).
6. Figure : « Fabrication » (rangée du haut) laisse environ 2 unités de chaque côté de sa case. Passer ce seul texte en `font-size="9"`.
7. `01-pratique` Q2 fait juger d'après le produit, alors que le cours dit que le produit ne décide pas. Ajouter à l'explication : « Le produit
   rend la série possible ; c'est l'absence de commande qui fait la production sur stock. »
8. `03-revision` Q4 : deux divisions, lien mince avec le thème. Finir l'explication par « C'est l'avantage de coût de l'article standard. »
9. `04-defi` Q5 : la livraison est passée sous silence. Écrire « 12 jours pour fabriquer et livrer » pour les parasols, et « 10 jours pour
   fabriquer et livrer » dans l'explication.
10. `resume.md` : reporter M1 (« produire ce que le client commande, en général un produit personnalisé ») et ajouter la règle
    « bénéfice = recette des ventes − coût de tout ce qui est fabriqué ».

## Après correction

13 QCM, 12 `numeric`, 5 `multi`, 0 `ordering` ; positions a 3, b 3, c 4, d 3. Les cinq étiquettes restent utilisées.

## Revérification (2026-12-26, après correction)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 2 retouches MINOR facultatives. Gates non lancés par l'auditeur.

- M1 à M10 et MINOR 1, 2, 4 à 10 : vérifiés dans les fichiers, appliqués. Figure rendue de nouveau : « Fabrication » a sa marge.
- Questions remplacées, résolues sans les clés puis recalculées par script : pratique Q5 `b` (200, puis −100), pratique Q6 `60`, boss Q1 `630`,
  boss Q6 `b`, révision Q1 `4`, Q2 `c`, Q5 `d`, Q6 `930`. **Les 8 clés concordent**, explications justes, étiquettes menant à leur option.
- Mesures : 13 QCM, 12 `numeric`, 5 `multi` ; clé la plus longue 0/13, la plus courte 1/13 ; positions a 3, b 3, c 4, d 3.
- Seconde lecture cherchée dans chaque énoncé réécrit : aucune ne change la réponse. Les deux précisions de l'auteur sont justes : sans la première,
  des brosses vendables le mois suivant donneraient « Mai » ; la seconde évite un stock de meubles déjà commandés.
- Boss Q6 : le registre en puces est le bon choix. Le lecteur affiche un énoncé ligne à ligne et **ne rend pas les tableaux Markdown**
  (`renderLines`, `src/components/ui/svg-figure.tsx` du moteur) : le tableau proposé en M10 se serait affiché avec ses barres.
- MINOR 3 reste au coordinateur : boss Q2 « 3000 par mois » et défi Q6 « 1395 tabourets ».

Retouches facultatives :
1. `cours.md` § 2 : après « On **produit puis on vend**. », « C'est le cas courant. » ne dit pas quoi. Écrire « Le grand nombre est le cas courant, pas
   une condition : une pièce isolée fabriquée sans commande est aussi sur stock, car le critère reste la commande. »
2. `04-defi` Q5, explication : « 10 jours pour fabriquer et livrer, contre 21 acceptés » au lieu de « … livrer pour 21 acceptés ».
