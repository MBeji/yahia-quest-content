# AUDIT-29 : `29-besoins-de-financement` (2026-12-26)

Auditeur en contexte vierge. Source : `parts/26.md` (manuel p. 348-357).
**Bilan : 0 BLOCKER, 7 MAJOR, 8 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques.

## Ce qui est vérifié et juste

- **Calculs** : cours, figures, `::: verifie`, questions et explications refaits par script. Aucun chiffre faux. Le tableau de l'imprimerie donne bien −2 000, −8 000, −14 000, −11 000.
- **Erreurs classiques** (prix de vente au lieu des charges, délai du client oublié, dernier cumul, installation oubliée, délai décalé d'un mois) : aucune ne redonne une clé `numeric`.
  Au boss Q2, 50 000 D est le dernier cumul, 15 000 D le premier, 47 000 D l'oubli du loyer d'avril.
- **Répartition des calculs** : coût d'un projet 4 (quiz Q2, boss Q1, révision Q2, défi Q2) ; charges × quantité 5 (pratique Q1, boss Q3, révision Q6, défi Q5 et Q6) ; durée 3 (quiz Q6, boss Q5, défi Q3) ;
  tableau mensuel et dates 6 (pratique Q3 et Q4, boss Q2, révision Q3, défi Q1 et Q2 ; défi Q2 compte deux fois). Le plafond de 5 ou 6 est tenu.
- **Forme** : 10 QCM, 0 clé strictement la plus longue, 1 la plus courte, clés a 4, b 2, c 2, d 2 ; 20 questions hors QCM ; aucun tableau Markdown dans un énoncé, une option ou une explication.
- **Bornes** : ni moyens de financement, ni bilan, ni fonds de roulement, ni BFR, ni budget nommés. Quiz Q5 cite « ses économies » sans étudier ce moyen : le 30 n'est pas entamé.
  La durée est toujours « achats payés à la réception », donc sans crédit fournisseur à retrancher : la formule du BFR en jours n'apparaît pas.
- **Figures** : rendues en PNG et regardées. Textes lisibles, rien ne se touche, flèches justes ; les largeurs de la seconde sont proportionnelles (7 par jour) et 6 + 3 + 9 + 30 = 48.
- **« À retenir » du manuel** : tous les éléments sont dans le cours. 7 notions.
- **`qa:strict`** : erreurs dues aux seules étiquettes non fusionnées, plus le faux positif de l'espace des milliers. `figures:check` : rien.

## Réponses aux points posés

1. **« Investissements + plus fort besoin cumulé »** : à garder, avec une condition (M1).
   - Le « plus fort besoin » est dans la source : l'exercice n° 6 demande « le besoin de financement du cycle d'exploitation », et seul le maximum (78 000 D) y répond.
   - L'addition des deux besoins n'est pas dans le manuel. Elle reste dans son esprit (la fonction financière évalue les deux) et prolonge le 28 (machine + fonctionnement).
   - Elle n'est juste que si les investissements sont payés **avant** le mois du plus fort besoin. Contre-exemple avec les données du défi Q2 : machines payées au mois 4, il faut 82 000 D et non 90 000 D.
2. **Modernisation / expansion** : boss Q4 et défi Q4 ont une seule réponse défendable. Le matériel d'expansion y est toujours **en plus**, celui de modernisation **à la place** d'un appareil en état. Aucune question ne porte sur le cas ambigu
   (une machine de remplacement qui produit plus). Le cours, lui, laisse les deux définitions se recouvrir (m2).
   « Fabriquer un produit nouveau » vient du 04 (expansion qualitative) et de l'activité n° 3 : fidèle.
3. **Matières consommables, produits en cours** : justes, cohérentes avec le 09, jamais attribuées au manuel. Il manque seulement de les dire usuelles (m3).
4. **Quiz Q1 et Q2** : rejeux (M2, M3). **Défi Q3, phrase a** : rejeu de la première étape de l'exemple des tuiles, à changer (m1) ; le reste de la question est bon.

## MAJOR

### M1. `cours.md` (tableau mensuel), `resume.md`, `04-defi` Q2 : règle sans sa condition, jamais montrée
« Pour lancer un projet, on prévoit en plus le montant des investissements » est énoncé en absolu et sans exemple, puis testé. Le défi Q2 ne dit pas quand les machines sont payées : 90 000 D n'est pas la seule réponse.

- `cours.md`, dernière phrase de la définition : « Si des investissements sont payés dès le départ, on ajoute leur montant à ce plus fort besoin. »
- `cours.md`, exemple de l'imprimerie, étape à ajouter : « 3. Si elle paie aussi une presse de 20 000 D début janvier, elle doit prévoir 20 000 + 14 000 = 34 000 D en tout. »
- `resume.md`, fin de la dernière puce : « Ajoute les investissements payés dès le départ. »
- `04-defi` Q2 (numeric, **5 000**). Les soldes remplacent les cumuls et l'inconnue devient le manque, donc l'exemple ajouté n'est pas rejoué :

```json
{
  "type": "numeric",
  "prompt": "Un atelier de reliure se crée avec 85 000 D. Au début du mois 1, il paie des machines à 60 000 D et leur installation à 4 000 D (sans TVA). Voici ensuite le solde de chaque mois de son tableau d'exploitation :\n• mois 1 : −9 000 D ;\n• mois 2 : −12 000 D ;\n• mois 3 : −5 000 D ;\n• mois 4 : +8 000 D.\nQuelle somme lui manquera au moment le plus difficile, en D ?",
  "answerKey": {
    "value": 5000,
    "unit": "D"
  },
  "explanation": "Reste après les machines : 85 000 − 64 000 = 21 000 D. Cumuls de l'exploitation : −9 000, −21 000, −26 000, −18 000. Le plus fort besoin est de 26 000 D, fin du mois 3. Il manque 26 000 − 21 000 = 5 000 D.",
  "difficulty": 3
}
```

(Erreurs : dernier cumul → aucun manque ; installation oubliée → 1 000 ; mois lus un par un → aucun manque.)

### M2. `quiz` Q1 : rejeu du premier piège et d'un `::: retenir`
La clé (« l'argent payé reste bloqué dans les stocks et les créances ») redit « Stocks et délais laissés aux clients bloquent l'argent dépensé ». Les 40 et 30 jours ne servent à rien. Remplacer (clé **c**) :

```json
{
  "prompt": "Quatre commerçants achètent chacun un lot et le revendent. Lequel n'a aucune somme à avancer pour cette opération ?",
  "options": [
    {
      "id": "a",
      "text": "Il paie à la réception, vend le jour même et est payé 30 jours après",
      "misconceptionTag": "gestion.cycle.fin-a-la-vente"
    },
    {
      "id": "b",
      "text": "Il paie à la réception, stocke 30 jours et est payé le jour de la vente"
    },
    {
      "id": "c",
      "text": "Il est payé par son client à la commande, puis il achète et paie le lot"
    },
    {
      "id": "d",
      "text": "Il paie à la commande, est livré 30 jours après et vend aussitôt au comptant"
    }
  ],
  "correctOption": "c",
  "explanation": "Il y a une somme à avancer quand l'argent sort avant de rentrer. Un seul commerçant encaisse avant de payer. Les autres attendent 30 jours : le paiement du client, la fin du stockage ou la livraison du lot.",
  "difficulty": 2
}
```

### M3. `quiz` Q2 : rejeu de l'exemple du devis et de la serre
Terrain + surface × prix du m² + équipement : mêmes postes, même ordre que la briqueterie. Seul le tri du lait est neuf. Remplacer (numeric, **2 000**) :

```json
{
  "type": "numeric",
  "prompt": "Une fromagerie de Béja hésite entre deux locaux de 300 m². Montants sans TVA :\n• construire sur un terrain qu'elle possède déjà : 150 D le m² ;\n• acheter un local existant : 38 000 D, plus 30 D de travaux par m².\nDans les deux cas, elle achète les mêmes cuves à 35 000 D. De combien le besoin d'investissement est-il plus élevé avec le local existant, en D ?",
  "answerKey": {
    "value": 2000,
    "unit": "D"
  },
  "explanation": "Construire : 300 × 150 = 45 000 D. Local existant : 38 000 + 300 × 30 = 47 000 D. Écart : 47 000 − 45 000 = 2 000 D. Les cuves coûtent autant dans les deux cas : elles ne changent pas l'écart.",
  "difficulty": 2
}
```

(Erreur : travaux oubliés → le local existant paraît moins cher de 7 000 D.)

### M4. `01-pratique` Q6 : la clé est la définition
« Des résultats supérieurs à la somme » recopie la ligne « Économique » du tableau, et les trois autres faits (versement unique, prix du matériel, ancienneté des agents) s'écartent sans le cours.
Remplacer par une question qui oblige à reconnaître deux points de vue pour trouver le troisième (clé **a**) :

```json
{
  "prompt": "Deux phrases sur le nouveau four d'une pâtisserie de Sfax :\n• « Nous nous privons d'une somme, dans l'espoir de gagner davantage. »\n• « Les recettes des dix prochaines années couvriront son prix. »\nQuelle phrase exprime le troisième point de vue sur l'investissement ?",
  "options": [
    {
      "id": "a",
      "text": "« Ce four restera à l'atelier, parmi nos biens durables. »"
    },
    {
      "id": "b",
      "text": "« Ce four sera remboursé par des années de ventes. »"
    },
    {
      "id": "c",
      "text": "« Ce four nous coûte, mais il rapportera plus que son prix. »"
    },
    {
      "id": "d",
      "text": "« Ce four sera compté en charge, comme la farine. »",
      "misconceptionTag": "gestion.investissement.charge-prise-pour-immobilisation"
    }
  ],
  "correctOption": "a",
  "explanation": "La première phrase est économique (un sacrifice), la seconde est financière (des recettes qui couvrent la dépense). Il manque le point de vue comptable : le four est une immobilisation, un bien destiné à rester dans l'entreprise.",
  "difficulty": 1
}
```

### M5. `02-boss` Q1 : rejeu de l'exemple « Le devis puis la réalité »
Même histoire (m² plus cher, installation du four en plus, écart avec le devis), avec un poste en baisse. Remplacer par une décision, inconnue inversée (numeric, **150**) :

```json
{
  "type": "numeric",
  "prompt": "Un atelier de poterie a réuni 101 000 D, le montant exact de son devis d'extension (sans TVA) :\n• atelier de 500 m² à 80 D le m² ;\n• fours : 45 000 D ;\n• tours : 16 000 D.\nMais le m² coûte finalement 100 D, et l'installation des fours, oubliée, ajoute 5 000 D. Il garde les fours et les tours, et ne peut pas réunir plus. De combien de m² doit-il réduire l'atelier, en m² ?",
  "answerKey": {
    "value": 150,
    "unit": "m²"
  },
  "explanation": "Reste pour l'atelier : 101 000 − 45 000 − 16 000 − 5 000 = 35 000 D. Surface possible : 35 000 ÷ 100 = 350 m². Réduction : 500 − 350 = 150 m².",
  "difficulty": 3
}
```

(Erreurs : installation oubliée → 100 ; surface restante donnée à la place de la réduction → 350.)

### M6. `02-boss` Q3 : rejeu de l'exemple des matelas
Matière + salaire + autres charges, puis × quantité, prix de vente en leurre : même suite, avec une soustraction. Remplacer par des tables à des stades différents (numeric, **6 700**) :

```json
{
  "type": "numeric",
  "prompt": "Pour chaque table, un menuisier paie 45 D de bois à la réception, puis 25 D de salaire et 10 D d'autres charges pendant la fabrication. Il la vend 130 D (montants sans TVA). Aujourd'hui, il a :\n• le bois de 60 tables, pas encore commencées ;\n• 20 tables terminées, en magasin ;\n• 30 tables livrées, que les clients n'ont pas payées.\nQuelle somme est bloquée dans son exploitation, en D ?",
  "answerKey": {
    "value": 6700,
    "unit": "D"
  },
  "explanation": "Pour les 60 tables à venir, seul le bois est payé : 60 × 45 = 2 700 D. Les 20 tables en magasin et les 30 tables livrées ont coûté chacune 45 + 25 + 10 = 80 D : 50 × 80 = 4 000 D. Total : 6 700 D.",
  "difficulty": 3
}
```

(Erreurs : 80 D partout → 8 800 ; tables livrées au prix de vente → 8 200.)

### M7. `04-defi` Q5 : rejeu de la « question inverse » des matelas
Somme disponible ÷ total des trois mêmes charges, après une soustraction : trop court pour un défi. Remplacer (numeric, **1 600**) :

```json
{
  "type": "numeric",
  "prompt": "Un fabricant de bougies a 5 000 D et aucune autre ressource. Une bougie demande 2,500 D de charges et se vend 4 D (sans TVA). Au mois 1, il engage tout son argent dans un premier lot, qu'il livre en entier. La moitié des bougies est payée à la fin du mois 1, l'autre moitié le sera à la fin du mois 2. De combien de bougies peut-il avancer les charges au début du mois 2 ?",
  "answerKey": {
    "value": 1600,
    "unit": "bougies"
  },
  "explanation": "Premier lot : 5 000 ÷ 2,5 = 2 000 bougies. Argent reçu à la fin du mois 1 : 1 000 × 4 = 4 000 D. Second lot : 4 000 ÷ 2,5 = 1 600 bougies. Les 1 000 bougies impayées bloquent encore de l'argent.",
  "difficulty": 3
}
```

(Erreurs : tout le lot supposé encaissé → 3 200 ; encaissement compté aux charges → 1 000.)

## MINOR

- **m1. `04-defi` Q3, phrase a** : écrire « Z seule ramène la durée à 107 jours » (110 − 3, toujours juste ; clés a, c, d inchangées). Explication, à compléter après « Z 3 » : « (110 − 3 = 107 jours) ».
- **m2. `cours.md`, « Classer »** : les deux définitions disent « produire davantage » et « augmenter la capacité ». Ajouter après la liste, en accord avec le 04 : « Une machine plus performante peut aussi faire produire plus.
  Regarde alors ce que l'entreprise cherche d'abord : un coût plus bas (modernisation) ou un volume plus grand (expansion). »
  Au boss Q4, préciser l'appareil photo : « bien plus performant, qui réduit le coût de chaque photo, à la place d'un ancien qui fonctionne encore ».
- **m3. `cours.md`, tableau des stocks** : ajouter avant le tableau « Voici le sens usuel de chaque stock : ».
- **m4. HT / TTC** : seul le boss Q2 le dit, alors que chaque énoncé se lit seul. Ajouter « Montants sans TVA. » à pratique Q1, Q2 et Q3, boss Q4, révision Q2 et Q6, défi Q4 et Q6. Les remplacements ci-dessus le disent déjà.
- **m5. `quiz` Q3** : « qui cuit encore » et « à vendre » nomment presque leur stock. Énoncé : « Une confiturerie de Nabeul revend aussi du miel acheté tout prêt. Associe chaque élément au stock dont il fait partie. »
  l3 : « La purée cuite, à mettre en pot demain » ; l4 : « Les pots de miel d'un apiculteur » ; r4 : « Marchandises ». Fin de l'explication : « La purée n'est pas encore un produit terminé : produit en cours. Le miel est revendu sans transformation : marchandise. »
- **m6. Phases de l'exploitation** : aucune question ne les nomme. Révision Q4, ajouter à l'explication : « La phase de production s'ajoute à l'approvisionnement et à la commercialisation. »
- **m7. `cours.md`, « Investir »** : « L'investissement forme un cycle long » → « Le cycle d'investissement est un **cycle long**, de plusieurs années » (terme du manuel ; un investissement isolé ne s'arrête pas avec l'entreprise).
- **m8. `02-boss` Q5** : proche de la cible des tuiles (cible − autres temps). Acceptable : l'inconnue change et le stock est divisé par deux. Rien à faire, mais n'ajouter aucune autre question sur cette relation.

## Doublons

- **Chapitres 02, 04, 13, 14, 28** : aucune question identique. Les trois points de vue et le classement par objectif sont aussi dans le 04, parce que le manuel les répète. Pratique Q6 (M4) ne reprend pas l'association du 04.
- **Terminale (20, 23, 24)** : aucune question rechiffrée. Les plus proches sont le 23 (`02-boss` Q4, délai fournisseur inconnu) et le boss Q5 d'ici (délai client, sans fournisseur) : notions distinctes.

## Épreuves passées aux remplacements

Clés calculées par script ; erreurs attendues appliquées, aucune ne redonne la clé ; longueurs des deux QCM mesurées (clé jamais la plus longue) ; chaque question comparée aux exemples, pièges et `verifie`, et aux autres questions du chapitre.
Clés des QCM après correction : a 3, b 2, c 3, d 2. Les textes proposés n'ont pas été passés dans `content:check` : à faire après la pose.

## Contre-audit (2026-12-26, second auditeur en contexte vierge)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 3 MINOR (retouches de texte, à poser avant la livraison ; aucune clé ne change).

### Vérifié

- 30 questions résolues avant lecture des clés, calculs par script : 30 clés sur 30 identiques. 0 clé strictement la plus longue sur 10 QCM (a 3, b 2, c 3, d 2).
- M1 à M7 et m1 à m7 sont posés (m8 ne demandait rien).
- **`quiz` Q1 (texte de l'auteur)** : une seule réponse. Le client paie avant le fournisseur dans c seulement (50 < 60) ; écarts dans a, b, d : 30, 30 et 15 jours d'avance. a et d sont de vraies erreurs (vente prise pour l'encaissement ;
  délai du fournisseur cru suffisant). La question demande de comparer des dates : elle ne se devine pas d'emblée. Il manque seulement une phrase au cours (C1).
- **« Investissements + plus fort besoin cumulé »** : juste, puisque l'investissement payé au départ abaisse tous les cumuls du même montant ; la condition « dès le départ » est dans le cours, l'exemple (34 000 D) et le résumé.
  `04-defi` Q2 donne la date de paiement, tous les soldes et le capital de départ : 64 000 + 26 000 − 85 000 = 5 000 D, seule réponse.
- **TVA** : chaque énoncé dont un montant sert au calcul dit « sans TVA ». `04-defi` Q3 cite une machine de 80 000 D sans le dire, mais ce montant n'entre dans aucun calcul.
- **Leçon 30** : solde, cumul, encaissement, décaissement, charge, devis, au comptant, immobilisation, actions, durée à financer et les cinq stocks sont définis dans le cours.
- **Doublons** (04, 13, 14, 28, Bac) : aucun. Le plus proche est le Bac 28, `04-defi` Q4 (besoin maximal), où les encaissements sont donnés ; `02-boss` Q2 demande d'abord de les dater. Figures rendues : lisibles et justes.
- `01-pratique` Q1 (même piège que les matelas) et `02-boss` Q5 (cible des tuiles) restent acceptables : la première teste si les sacs livrés et impayés comptent encore, la seconde change l'inconnue.

### C1 (MINOR). `cours.md`, « La durée à financer » : le délai du fournisseur n'est jamais relié à l'avance

`quiz` Q1 repose sur lui, mais la définition ne traite que l'achat payé à la réception. Ajouter à la fin de la définition, après « ajoute 0 jour. » :

```markdown
Si le fournisseur accorde un délai, l'argent n'est avancé qu'à partir du jour où on le paie.
```

(Aucune formule n'est ajoutée : la borne « pas de BFR » est respectée. La phrase ne donne pas la réponse, il faut encore comparer avec le paiement du client.)

### C2 (MINOR). `cours.md`, « Le besoin de financement de l'exploitation » : « Il grandit » ne renvoie plus à rien

La phrase « Une **charge** est… » a été insérée entre « L'argent immobilisé » et « Il grandit ». Remplacer le dernier paragraphe de la définition par :

```markdown
L'argent immobilisé est celui que l'entreprise a **dépensé** (les charges engagées : matières, salaires, autres frais), pas le prix de vente. Une **charge** est une dépense consommée par l'activité. L'argent immobilisé grandit avec l'activité : plus de stocks et plus de clients à attendre.
```

### C3 (MINOR). `01-pratique` Q1 : « paie chaque sac de farine 40 D de charges » se lit mal

Première phrase de l'énoncé, le reste inchangé (clé 9 600) :

« Pour une minoterie de Kairouan, chaque sac de farine demande 40 D de charges, déjà payées, et se vend 65 D. »
