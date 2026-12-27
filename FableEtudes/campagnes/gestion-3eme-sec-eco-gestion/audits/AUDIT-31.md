# AUDIT-31 : `31-bilan-comptable` (2026-12-26)

Auditeur en contexte vierge. Source : `parts/28.md` (manuel p. 370-384).
**Bilan : 0 BLOCKER, 8 MAJOR, 9 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 réponses sur 30 identiques aux clés (mais voir M1 et M2 pour la rédaction).

## Ce qui est vérifié et juste

- **Calculs** refaits par script : Burin-Doré (60 000, puis 69 000), Argile-Nacrée (123 500), Plume-d'Ocre, Port-Vermeil (70 000 des deux côtés en N et en N-1), plan d'Enclume-Verte, camion (54 800, retour à 60 000), tous les `::: verifie`, toutes les questions et explications. Aucun chiffre faux.
- **Erreurs classiques** : aucune ne redonne la clé d'un `numeric`. Exemples : boss Q2 en brut 124 500, avec les stocks 96 500 ; boss Q3 perte ajoutée −2 000, perte omise 1 000 ; révision Q3 en brut 98 000 ;
  révision Q6 avec la provision sur stocks 37 400 ; défi Q2 avec une seule annuité 63 000 ; défi Q3 perte ajoutée 48 000 ; défi Q5 découvert retiré 43 000 ; défi Q6 écart des cumuls 5 400.
- **Rubriques** : intitulés, ordre et sous-totaux conformes au modèle normalisé. Résultat et résultats reportés en capitaux propres, provisions du passif en non courant, découvert en concours bancaires : conformes.
- **Critère d'un an et provision** : justes, et jamais attribués au manuel (voir m2 et m3 pour deux précisions).
- **13 `numeric`, répartition** : total d'une masse 4 (pratique Q4, boss Q2, révision Q6, défi Q5) ; montant manquant par l'égalité 3 (boss Q3, révision Q3, défi Q3) ; total après opérations 1 (boss Q1) ;
  amortissement 5 (boss Q5, révision Q4, défi Q1, Q2, Q6), 6 avec le QCM pratique Q6. Plafond tenu : ne pas ajouter d'amortissement.
- **Forme** : 7 QCM, 1 clé strictement la plus longue (14 %), clés a 2, b 2, c 2, d 1. Aucun tableau Markdown dans un énoncé, une option ou une explication. 7 notions. « À retenir » entièrement couvert.
- **Bornes** : ni bilan fonctionnel, ni fonds de roulement, ni ratios, ni affectation, ni dégressif, ni écriture au journal. Aucun empiètement sur 32, 33 ou le Bac.
- **Outils** : `content:qa:strict` ne signale que les étiquettes non fusionnées et le faux positif de l'espace des milliers ; `figures:check` : rien.

## Réponses aux points posés

- **Pratique Q3** : oui, recopie du tableau des actifs, et double du quiz Q3 (M4).
- **Révision Q1** : oui, la phrase « On amortit… Un terrain ne s'use pas… » donne trois réponses sur cinq (M6).
- **Quiz Q6** : oui, la réponse est le montant écrit dans l'énoncé (M3).

## MAJOR

### M1. `quiz` Q2 : la clé affirme plus que ce que l'on sait
« La somme due est la même à ces deux dates **seulement** » n'est pas prouvé : la dette a pu valoir 8 000 D à d'autres dates. Sans « seulement », la clé redit l'énoncé. Remplacer (clé **c**) :

```json
{
  "prompt": "La savonnerie Mousse-d'Olive doit 8 000 D à ses fournisseurs au bilan du 31/12/N-1, et 8 000 D au bilan du 31/12/N. Le gérant conclut : « Nous n'avons payé aucun fournisseur en N. » Que vaut sa conclusion ?",
  "options": [
    {
      "id": "a",
      "text": "Elle est juste : un paiement aurait fait baisser le montant de N",
      "misconceptionTag": "gestion.bilan.date-periode-confondues"
    },
    {
      "id": "b",
      "text": "Elle est juste : tous les achats de N restent encore à payer",
      "misconceptionTag": "gestion.bilan.date-periode-confondues"
    },
    {
      "id": "c",
      "text": "Elle n'est pas prouvée : des achats ont pu remplacer les dettes payées"
    },
    {
      "id": "d",
      "text": "Elle est fausse : une dette égale montre que les achats de N sont payés"
    }
  ],
  "correctOption": "c",
  "explanation": "Le bilan donne la dette à deux dates, pas les paiements entre elles. La savonnerie a pu payer 8 000 D, puis acheter de nouveau à crédit pour 8 000 D. Elle a pu aussi ne rien payer et ne rien acheter à crédit : ces deux lignes ne permettent pas de trancher.",
  "difficulty": 2
}
```

### M2. `01-pratique` Q1 : une option a deux lectures
« Le sucre livré, à payer dans un mois » : le sucre est un bien (emploi), la dette est la ressource. Un élève qui classe le sucre en emploi a raison. Remplacer (2 bonnes réponses, **a** et **c**) :

```json
{
  "type": "multi",
  "prompt": "La pâtisserie Miel-d'Orange fait le point sur sa situation au 31 décembre. Coche les ressources.",
  "options": [
    {
      "id": "a",
      "text": "Le salaire de décembre qu'elle doit encore à un vendeur"
    },
    {
      "id": "b",
      "text": "La somme qu'elle a prêtée à son livreur"
    },
    {
      "id": "c",
      "text": "Les bénéfices passés qu'elle a gardés"
    },
    {
      "id": "d",
      "text": "Le sucre rangé pour les gâteaux de janvier"
    },
    {
      "id": "e",
      "text": "Les billets placés dans sa caisse"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "c"
    ]
  },
  "explanation": "Une ressource est l'origine d'une somme : ici, un salaire encore dû et des bénéfices gardés. Le prêt au livreur est une créance, le sucre est un bien et les billets sont de l'argent détenu : ce sont des emplois.",
  "difficulty": 1
}
```

### M3. `quiz` Q6 : la réponse est dans l'énoncé
« Ont apporté 50 000 D… sans rien ajouter » donne la ligne Capital social sans aucun calcul (test du voisin). Le remplacement teste les deux sous-totaux du modèle, qu'aucune question ne faisait lire. Clé **b** :

```json
{
  "prompt": "Au bilan de la menuiserie Cèdre-Safrané au 31/12/N, on lit deux totaux :\n• capitaux propres avant résultat de l'exercice : 54 000 D ;\n• capitaux propres avant affectation : 47 500 D.\nQue montre l'écart entre ces deux totaux ?",
  "options": [
    {
      "id": "a",
      "text": "L'année N a donné un bénéfice de 6 500 D",
      "misconceptionTag": "gestion.bilan.resultat-mal-integre"
    },
    {
      "id": "b",
      "text": "L'année N a donné une perte de 6 500 D"
    },
    {
      "id": "c",
      "text": "Les associés ont repris 6 500 D de capital"
    },
    {
      "id": "d",
      "text": "L'entreprise a utilisé 6 500 D de réserves"
    }
  ],
  "correctOption": "b",
  "explanation": "Entre ces deux totaux, une seule ligne : le résultat de l'exercice. 47 500 − 54 000 = −6 500 D : c'est une perte, qui se retire. Le capital et les réserves sont déjà comptés dans le premier total.",
  "difficulty": 2
}
```

### M4. `01-pratique` Q3 : tableau du cours redonné en `matching`, et double du quiz Q3
Les actions gardées et le droit d'usage acheté pour des années sont aussi dans le quiz Q3 ; les quatre paires sont quatre lignes du tableau. Le remplacement fait classer par l'usage :

```json
{
  "type": "matching",
  "prompt": "Le magasin d'informatique Clavier-Perle dresse son actif. Associe chaque élément à sa rubrique.",
  "options": [
    {
      "id": "l1",
      "text": "Les logiciels de jeu exposés en rayon"
    },
    {
      "id": "l2",
      "text": "Le logiciel qui tient les comptes du magasin"
    },
    {
      "id": "l3",
      "text": "L'ordinateur du bureau de la gérante"
    },
    {
      "id": "l4",
      "text": "La somme due par une école pour des ordinateurs livrés"
    },
    {
      "id": "r1",
      "text": "Clients et comptes rattachés"
    },
    {
      "id": "r2",
      "text": "Immobilisations corporelles"
    },
    {
      "id": "r3",
      "text": "Stocks"
    },
    {
      "id": "r4",
      "text": "Immobilisations incorporelles"
    }
  ],
  "answerKey": {
    "pairs": [
      [
        "l1",
        "r3"
      ],
      [
        "l2",
        "r4"
      ],
      [
        "l3",
        "r2"
      ],
      [
        "l4",
        "r1"
      ]
    ]
  },
  "explanation": "C'est l'usage qui classe. Les logiciels en rayon sont à vendre : stocks. Le logiciel de comptes sert durablement et n'a pas de forme physique : incorporel. L'ordinateur de la gérante est un bien physique gardé : corporel. L'école doit une somme : c'est une créance sur un client.",
  "difficulty": 1
}
```

### M5. `quiz` Q4 : l'exemple et la définition recopiés
Le client qui « risque de ne payer qu'une partie » est l'exemple de Plume-d'Ocre ; « ont baissé, mais peuvent remonter » est la définition. Le remplacement ajoute le choix actif / passif, enseigné et jamais testé seul :

```json
{
  "type": "matching",
  "prompt": "La maroquinerie Cuir-Safran prépare son bilan. Associe chaque situation à son traitement.",
  "options": [
    {
      "id": "l1",
      "text": "Des ceintures démodées se vendront sans doute moins cher que leur coût"
    },
    {
      "id": "l2",
      "text": "Elle devra sans doute réparer gratuitement des sacs déjà vendus"
    },
    {
      "id": "l3",
      "text": "Son logiciel de caisse sera dépassé dans quelques années"
    },
    {
      "id": "l4",
      "text": "Le terrain de l'atelier vaut plus cher qu'à son achat"
    },
    {
      "id": "r1",
      "text": "Un amortissement, en moins de l'actif"
    },
    {
      "id": "r2",
      "text": "Aucune correction"
    },
    {
      "id": "r3",
      "text": "Une provision, en moins de l'actif"
    },
    {
      "id": "r4",
      "text": "Une provision, au passif"
    }
  ],
  "answerKey": {
    "pairs": [
      [
        "l1",
        "r3"
      ],
      [
        "l2",
        "r4"
      ],
      [
        "l3",
        "r1"
      ],
      [
        "l4",
        "r2"
      ]
    ]
  },
  "explanation": "Les ceintures risquent une perte probable : une provision réduit le stock. Les réparations sont une charge probable : la provision se place au passif. Le logiciel perd sa valeur avec le progrès technique, sans retour : amortissement. Le terrain n'a perdu aucune valeur : rien à retirer.",
  "difficulty": 2
}
```

### M6. `03-revision` Q1 : liste du cours redonnée
Le remplacement combine deux notions (l'usage classe le bien, seule une immobilisation s'amortit). Clé **a** et **d** :

```json
{
  "type": "multi",
  "prompt": "Le concessionnaire Volant-Corail vend et répare des véhicules. Il a cinq camionnettes au 31 décembre. Coche celles qu'il doit amortir.",
  "options": [
    {
      "id": "a",
      "text": "Celle qui livre les pièces aux garages de la région"
    },
    {
      "id": "b",
      "text": "Celle exposée en vitrine, au prix de 60 000 D"
    },
    {
      "id": "c",
      "text": "Celle reprise à un client, pour être revendue"
    },
    {
      "id": "d",
      "text": "Celle prêtée aux clients pendant une réparation"
    },
    {
      "id": "e",
      "text": "Celle réservée par un client, qui viendra la payer en janvier"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "d"
    ]
  },
  "explanation": "On amortit une immobilisation, pas un stock. La camionnette de livraison et celle que l'on prête servent durablement à l'activité : elles s'usent et s'amortissent. Les trois autres attendent d'être vendues : ce sont des stocks, même la plus chère.",
  "difficulty": 2
}
```

### M7. `02-boss` Q1 : rejeu de l'exemple Burin-Doré et de son `::: verifie`
Apport en banque, matériel payé par banque, retrait pour la caisse, embauche, emprunt : cinq opérations sur six sont celles du cours, dans la même suite d'étapes. Le remplacement inverse l'inconnue (**6 000** ; prêt oublié 21 000, tout à crédit 10 000) :

```json
{
  "type": "numeric",
  "prompt": "Le studio photo Lumière-Cobalt vient d'ouvrir :\n• les associés ont déposé 40 000 D en banque ;\n• la banque a prêté 15 000 D, versés sur le compte ;\n• un matériel de 22 000 D a été payé par banque ;\n• des cadres à vendre ont été achetés pour 10 000 D : une partie payée par banque, le reste à crédit.\nIl n'y a pas d'autre opération. Le total de son bilan est de 61 000 D. Quelle somme doit-il au vendeur des cadres, en D ?",
  "answerKey": {
    "value": 6000,
    "unit": "D"
  },
  "explanation": "Les ressources sont l'apport, le prêt et la dette envers le vendeur : 40 000 + 15 000 + dette = 61 000 D, donc la dette est de 6 000 D. Le matériel et les 4 000 D de cadres payés par banque remplacent de l'argent : ils ne changent pas le total.",
  "difficulty": 3
}
```

### M8. `04-defi` Q4 : du rappel dans un défi, réponses écrites dans le cours
Fournitures « rangées dans les immobilisations », amortissements « ajoutés » (piège), CNSS et résultats reportés (tableau) : rien à raisonner. Clé **b** et **d** :

```json
{
  "type": "multi",
  "prompt": "Le bilan d'une fromagerie est juste. Un apprenti le recopie avec une erreur. Chaque erreur est prise seule. Coche celles qui laissent les deux totaux égaux entre eux.",
  "options": [
    {
      "id": "a",
      "text": "Les amortissements des cuves, 5 000 D, sont ajoutés à la valeur brute"
    },
    {
      "id": "b",
      "text": "Un achat de lait à crédit, encore en stock, n'est inscrit nulle part"
    },
    {
      "id": "c",
      "text": "Un emprunt de 9 000 D est inscrit à gauche, avec les créances"
    },
    {
      "id": "d",
      "text": "Le découvert, 1 000 D, est retiré de la caisse et effacé à droite"
    },
    {
      "id": "e",
      "text": "La provision sur les clients, 800 D, n'est pas retirée"
    }
  ],
  "answerKey": {
    "correct": [
      "b",
      "d"
    ]
  },
  "explanation": "Sans l'achat de lait, le stock et la dette manquent : chaque côté baisse du même montant. Le découvert déplacé baisse aussi chaque côté de 1 000 D. Les autres erreurs rompent l'égalité : les cuves ajoutent 10 000 D à gauche seulement, les clients 800 D à gauche seulement, et l'emprunt passe d'un côté à l'autre. Deux totaux égaux ne prouvent donc pas que le bilan est juste.",
  "difficulty": 3
}
```

## MINOR

- **m1. Nombre de bonnes réponses** : les 7 `multi` ont tous 3 bonnes réponses sur 5 (leçon 14). Les remplacements règlent le point : 3, 2, 3, 3, 2, 2.
- **m2. `cours.md`, tableau de droite, ligne Provisions** : « mis de côté » laisse croire à de l'argent rangé, erreur que le 32 (pratique Q4) combat. Écrire « charges ou risques probables, prévus d'avance ».
- **m3. `cours.md`, provision** :
  - « (définition usuelle) » ne porte que sur le passif. Remplacer les deux phrases par : « La **provision** (définition usuelle) constate une perte de valeur **probable**, qui peut encore disparaître (stocks, clients, immobilisations financières). Au passif, elle prévoit une charge ou un risque probable, comme un procès. »
  - Le chapitre 30 appelle « provision » l'argent disponible sur un compte. Ajouter ensuite : « Ce n'est pas la provision d'un compte bancaire, qui est l'argent disponible sur ce compte. »
- **m4. `cours.md`, « masse » n'est défini nulle part** et la révision Q2 l'emploie (leçon 30). Après la définition des capitaux propres et des passifs : « Le bilan a donc cinq grandes **masses** : actifs non courants, actifs courants, capitaux propres, passifs non courants, passifs courants. »
- **m5. `cours.md`, passifs** : dire que le seuil est usuel, comme pour les actifs, et traiter l'emprunt court. Écrire « les **dettes** de l'entreprise, **non courantes** (à plus d'un an) ou **courantes** (à un an au plus) ; ce seuil est usuel », et ajouter sous le tableau : « Un prêt à rendre dans moins d'un an n'est pas dans Emprunts : il va avec les concours bancaires et autres passifs financiers. »
- **m6. Figure** : « CAPITAUX ET PASSIFS » n'est pas l'intitulé du manuel. Remplacer ce texte par deux lignes (rendu vérifié, rien ne se touche) :

```svg
<text x="260" y="14" font-weight="700">CAPITAUX PROPRES</text>
<text x="260" y="28" font-weight="700">ET PASSIFS</text>
```

  Le reste est lisible, flèches justes. La légende peut finir par « (convention en partie abandonnée) », comme le texte.
- **m7. `03-revision` Q2**, l4 : « Les bénéfices passés gardés en réserve » recopie la ligne Réserves. Écrire « La perte de l'année qui vient de finir » ; dernière phrase de l'explication : « La perte de l'année fait partie des capitaux propres, en moins. » Cela éloigne aussi la question du Bac 02 (`01-pratique` Q1).
- **m8. `01-pratique` Q2**, option d : le cours définit le résultat comme celui « de l'année », et le bilan est ici au 30/06. Ajouter à la ligne Résultat de l'exercice du tableau : « bénéfice (ajouté) ou perte (retirée) de l'année, ou depuis son début si le bilan est dressé en cours d'année ».
- **m9. `quiz` Q1** : l'ordre attendu est celui des lignes du tableau des actifs. Acceptable, car l'élève doit d'abord classer quatre objets concrets. Ne pas ajouter d'autre `ordering` sur ce tableau.

## Doublons

- **03, 04, 08, 29 et 30** : aucune question identique ni rechiffrée.
- **Bac 01, 02, 25, 26** : aucune reprise. Les plus proches sont le Bac 02 `01-pratique` Q1 (m7) et `03-revision` Q3 (un seul bien amorti, contre trois rubriques corrigées au boss Q2).
- **À traiter dans le 32, pas ici** : `32/01-pratique` Q6 (fournisseurs + autres passifs courants + concours bancaires, emprunt en piège) est la pratique Q4 d'ici, rechiffrée.

## Épreuves passées aux remplacements

- Clés recalculées ; chaque distracteur défendu à voix haute ; comparaison avec les exemples, pièges, `::: verifie` et les autres questions du chapitre.
- Posés dans une **copie** du corpus : `content:check` passe, `content:qa:strict` ne signale rien de neuf hors étiquettes et espace des milliers.
- Longueurs : aucune des deux clés de QCM remplacées n'est la plus longue. Clés des 7 QCM après correction : a 2, b 2, c 2, d 1.
- Les retouches de texte du cours (m2 à m5, m8) n'ont pas été passées dans les outils : à faire après la pose.

---

## Contre-audit (2026-12-27, second auditeur, contexte vierge)

**Verdict : NON LIVRABLE en l'état, pour une seule question ; LIVRABLE dès que C1 est posé.** 0 BLOCKER, 1 MAJOR, 2 MINOR.

### Vérifié

- **30 clés sur 30** retrouvées avant lecture des clés, calculs refaits par script.
- **Corrections du premier audit** : M1 à M8 et m2 à m8 sont dans le chapitre, plusieurs avec une rédaction de l'auteur, relue ici. m1 est réglé (3, 2, 4, 3, 3, 2, 2 bonnes réponses), m9 ne demandait rien.
- **Quiz Q2** : une seule réponse. L'option d est fausse : sans nouvel achat à crédit, une dette payée aurait fait baisser les 8 000 D. L'explication le dit. Les options a et b sont de vraies erreurs d'élève.
- **Pratique Q1** : une seule lecture. Le salaire dû et les bénéfices laissés sont à droite du bilan ; prêt accordé, sucre et billets sont des emplois.
- **Boss Q1** : banque 29 000 + matériel 22 000 + cadres = 61 000, donc cadres 10 000 D. Par les ressources : dette 6 000 + 4 000 payés = 10 000 D. Prêt oublié : 25 000 ; dette seule : 6 000. Pas de rejeu : l'inconnue est inversée.
- **Quiz Q4 et Q6, pratique Q3, révision Q1 et Q2, défi Q4** : chaque distracteur défendu, aucun ne tient.
- **Définitions neuves** : provision (actif, passif, compte bancaire) et résultat en cours d'année justes, non attribués au manuel. Le seuil d'un an est juste, mais la phrase sur l'emprunt court ouvre C1.
- **Figure** rendue en image : titre sur deux lignes lisible, rien ne se touche, flèches et légende justes.
- **Doublons** : rien d'identique ni de simplement rechiffré avec 03, 04, 29, 30 ni avec le Bac 01 et 02.

### C1. MAJOR : `02-boss` Q4, l'option e n'est plus sûre

Le cours dit maintenant : « Un emprunt à rembourser dans un an au plus n'est pas à la ligne Emprunts : il figure avec les concours bancaires ». La ligne « emprunts » qui passe de 50 000 à 42 000 D peut donc baisser sans remboursement : 8 000 D ont pu changer de ligne. L'élève qui a bien lu le cours a raison de ne pas cocher **e**, qui est une clé.
Dire que le montant réunit toutes les échéances. Dans l'énoncé, remplacer la dernière puce :

- avant : `• emprunts : 50 000 D, puis 42 000 D.`
- après : `• emprunts, part à rendre dans l'année comprise : 50 000 D, puis 42 000 D.`

Dans l'explication, remplacer « L'emprunt baisse de 8 000 D. » par : « Sans nouvel emprunt, la dette totale d'emprunt ne baisse que par un remboursement : 8 000 D. »

Options et clés (**b, c, e**) inchangées. Le reste de l'explication est juste. La phrase du cours reste : elle est exacte.

### C2. MINOR : `cours.md`, définition des masses

« des blocs de **postes** » définit un mot par un autre, qui n'est défini nulle part (leçon 30). Écrire : « Le bilan comptable se lit par grandes **masses**, des groupes de lignes du bilan : actifs non courants, actifs courants, capitaux propres, passifs non courants et passifs courants. »

### C3. MINOR : `resume.md`, les deux sous-totaux des capitaux propres

Le quiz Q6 les fait lire et le défi Q3 part du premier ; le résumé n'en dit rien. Remplacer la puce « Capitaux propres » par :

`- **Capitaux propres** : capital social, réserves, autres, résultats reportés, résultat (bénéfice ajouté, perte retirée). Total avant résultat, plus ou moins le résultat = total avant affectation.`

Ces textes n'ont pas été passés dans les gates (chapitre non modifié).
