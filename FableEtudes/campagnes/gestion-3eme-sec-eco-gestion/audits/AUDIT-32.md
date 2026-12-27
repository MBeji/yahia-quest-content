# AUDIT-32 : `32-bilan-fonctionnel` (2026-12-27)

Auditeur en contexte vierge. Source : `parts/29.md` (manuel p. 385-393).
**Bilan : 0 BLOCKER, 6 MAJOR, 9 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques.

## Ce qui est vérifié et juste

- **Bilans refaits par script**, équilibrés au comptable et au fonctionnel : Enclume-Dorée (133 000 → 176 000), boss Q3 (120 000 → 140 000), boss Q6 (104 000 → 142 000), défi Q4 (84 000 → 108 000) ; révision Q5 s'équilibre à 80 000 malgré l'erreur voulue. Exemples et `::: verifie` justes.
- **Masses et reclassements** : conformes au manuel. Les provisions de l'actif (stocks et clients compris) vont en ressources stables ; celles du passif restent dans les passifs non courants, comptées une fois ; le découvert reste en passif courant ; le résultat reste dans les capitaux propres.
- **Exercice p. 392** : 25 500 équilibre bien N-1 (899 800 des deux côtés ; 896 800 avec 22 500). Le chapitre ne reprend aucun des deux nombres.
- **Erreurs classiques** : aucune ne redonne une clé `numeric`.

| Question | Clé | Valeurs des erreurs |
| --- | --- | --- |
| Quiz Q3 | 45 000 | 18 000 (net) ; 27 000 (amortissements) |
| Quiz Q6 | 108 000 | 89 000 (corrections oubliées) ; 118 000 (perte ajoutée) ; 114 000 (provision du passif deux fois) ; 106 000 (provision clients oubliée) ; 122 000 (fournisseurs) |
| Pratique Q2 | 27 000 | 30 000 (brut) ; 31 000 (stock net) |
| Pratique Q5 | 17 500 | 20 500 (provision du passif) ; 14 300 (provisions courantes oubliées) ; 13 500 (amortissements seuls) |
| Pratique Q6 | 6 000 | 2 500 (sans découvert) ; 6 800 (avec provision) ; 0 (avec emprunt) |
| Boss Q1 | 140 000 | 110 000 (corrections oubliées) ; 138 000 (provision oubliée) ; 80 000 (retranchées) |
| Boss Q2 | 4 500 | 7 000 (stocks oubliés) ; 38 000 (toutes les corrections) |
| Boss Q4 | 99 000 | 67 000 (net) ; 104 000 (placements) ; 98 000 (provision oubliée) |
| Révision Q2 | 12 000 | 27 000 (totaux fonctionnels) ; 15 000 (totaux comptables) |
| Révision Q3 | 11 000 | 16 000, un bénéfice (corrections oubliées) |
| Révision Q6 | 3 000 | −8 000 (corrections oubliées) ; 9 000 (perte ajoutée) ; 6 000 (perte omise) |
| Défi Q1 | 83 000 | 90 000 (brut) ; 97 000 (ajout) ; 87 000 (clients oubliés) |
| Défi Q3 | 30 000 | 15 000 (net) |
| Défi Q5 | 82 000 | 75 000 (toutes les corrections retirées) |

- **Forme** : 9 QCM, 0 clé strictement la plus longue, 2 la plus courte, clés a 2, b 3, c 2, d 2 ; 21 questions hors QCM. Aucun tableau Markdown dans une question.
- **Répartition par calcul** : valeur d'origine des immobilisations 6 (quiz Q1 et Q3, pratique Q1, boss Q4, révision Q4, défi Q3), plafond atteint ; ressources stables 4 (quiz Q6, boss Q1, révision Q3 et Q6) ; écart des totaux ou somme des corrections 4 ; actifs courants nets 2 ; quatre masses 2.
- **Bornes** : ni fonds de roulement, ni BFR, ni trésorerie nette, ni ratio, ni échéance à moins d'un an, ni effet escompté. Rien n'entame le 33.
- **« À retenir »** du manuel : entièrement couvert, 6 notions.
- **`qa:strict`** : étiquettes non fusionnées et faux positif de l'espace des milliers. `figures:check` : rien. Figure rendue et regardée : lisible, rien ne se touche (voir m1).

## MAJOR

### M1. `quiz` Q4 : le cours donne la réponse telle quelle
Section « Passer du bilan… » : « Si le bilan comptable ne porte aucune correction, les deux totaux sont les mêmes », et le `::: piege` « Ajouter deux fois la provision du passif ». De plus « au dinar près » isole la clé. Remplacer (clé **c**) :

```json
{
  "prompt": "Deux ateliers ont chacun un bilan comptable de 90 000 D au total.\n• Atelier A : une provision de 6 000 D sur ses clients.\n• Atelier B : une provision de 6 000 D pour un litige (un désaccord porté en justice), au passif non courant.\nIls n'ont aucun amortissement ni aucune autre provision. Quel est le total de chaque bilan fonctionnel ?",
  "options": [
    {
      "id": "a",
      "text": "Atelier A : 96 000 D ; atelier B : 96 000 D",
      "misconceptionTag": "gestion.bilan.provision-du-passif-comptee-deux-fois"
    },
    {
      "id": "b",
      "text": "Atelier A : 90 000 D ; atelier B : 96 000 D",
      "misconceptionTag": "gestion.bilan.provision-du-passif-comptee-deux-fois"
    },
    {
      "id": "c",
      "text": "Atelier A : 96 000 D ; atelier B : 90 000 D"
    },
    {
      "id": "d",
      "text": "Atelier A : 90 000 D ; atelier B : 90 000 D",
      "misconceptionTag": "gestion.bilan.provision-courante-mal-placee"
    }
  ],
  "correctOption": "c",
  "explanation": "La provision sur clients a été déduite à l'actif : on remet les clients en brut et on la transfère dans les ressources stables, 90 000 + 6 000 = 96 000 D. La provision pour litige est déjà dans les passifs non courants : rien ne s'ajoute, 90 000 D.",
  "difficulty": 2
}
```

Quatre options de même longueur et de même forme : rien à deviner sans le cours.

### M2. `quiz` Q5 : classement scolaire, et question du Bac
Même question que le Bac 25 quiz Q4 (quatre éléments, mêmes quatre masses), avec d'autres éléments. Trois éléments se lisent dans les listes du cours ; le quatrième, le seul intéressant, tombe par élimination. Proche aussi de 31 révision Q2. Remplacer par un diagnostic :

```json
{
  "type": "matching",
  "prompt": "Quatre élèves établissent le même bilan fonctionnel. Chacun fait une seule erreur, le reste est juste. Associe chaque erreur à ce qu'elle provoque.",
  "options": [
    {
      "id": "l1",
      "text": "Il inscrit le matériel en net, mais transfère bien les amortissements"
    },
    {
      "id": "l2",
      "text": "Il met tous les actifs en brut, sans rien transférer en face"
    },
    {
      "id": "l3",
      "text": "Il ajoute la provision du passif aux corrections de l'actif"
    },
    {
      "id": "l4",
      "text": "Il range le découvert dans les ressources stables"
    },
    {
      "id": "r1",
      "text": "Le total des emplois est trop petit"
    },
    {
      "id": "r2",
      "text": "Le total des ressources est trop petit"
    },
    {
      "id": "r3",
      "text": "Le total des ressources est trop grand"
    },
    {
      "id": "r4",
      "text": "Les totaux sont égaux, mais deux masses sont fausses"
    }
  ],
  "answerKey": {
    "pairs": [
      ["l1", "r1"],
      ["l2", "r2"],
      ["l3", "r3"],
      ["l4", "r4"]
    ]
  },
  "explanation": "Un matériel laissé en net diminue les emplois. Des corrections non transférées manquent aux ressources. La provision du passif, déjà dans les passifs non courants, est comptée deux fois. Le découvert passe d'une ressource à une autre : le total ne bouge pas, mais les ressources stables sont trop grandes et les passifs courants trop petits.",
  "difficulty": 2
}
```

Le `::: piege` du cours montre l'effet nul d'un mauvais rangement pour la provision sur clients seulement ; les trois autres effets sont à raisonner.

### M3. `01-pratique` Q3 : liste du cours redonnée, et doublon du 31
« Autres actifs non courants », « terrain », « actions » et « placements à court terme » sont les mots mêmes des définitions. 31 quiz Q3 demande déjà les actifs non courants (actions gardées des années comprises) et Bac 02 révision Q2 les emplois stables. Remplacer (clés **a, d**) :

```json
{
  "type": "multi",
  "prompt": "Une cimenterie artisanale part de son bilan comptable :\n• matériel : 30 000 D nets (amortissements 12 000 D) ;\n• terrain : 40 000 D, sans correction ;\n• stocks : 9 000 D nets (provision 1 000 D) ;\n• concours bancaires : 3 000 D ;\n• emprunt à long terme : 15 000 D.\nCoche les postes qui n'auront pas le même montant au bilan fonctionnel.",
  "options": [
    {
      "id": "a",
      "text": "Le matériel"
    },
    {
      "id": "b",
      "text": "Les concours bancaires"
    },
    {
      "id": "c",
      "text": "Le terrain"
    },
    {
      "id": "d",
      "text": "Les stocks"
    },
    {
      "id": "e",
      "text": "L'emprunt à long terme"
    }
  ],
  "answerKey": {
    "correct": ["a", "d"]
  },
  "explanation": "Le matériel et les stocks sont remis en valeur brute : 42 000 D et 10 000 D. Le terrain n'a pas de correction : son net est déjà son brut. L'emprunt et les concours bancaires gardent leur montant.",
  "difficulty": 1
}
```

L'erreur courante (oublier la provision des stocks, ou croire que tout change) mène à une mauvaise réponse.

### M4. `01-pratique` Q6 : doublon de 31 pratique Q4 (signalé par l'auditeur du 31)
Même addition (fournisseurs, dettes au personnel, découvert, emprunt en intrus), faite deux fois. La question du 31 reste. Remplacer (clé **43 000**) :

```json
{
  "type": "numeric",
  "prompt": "Le bilan fonctionnel de la sellerie Boucle-Fauve s'équilibre et annonce 40 000 D de passifs courants. En le relisant, son gérant remarque que :\n• la provision sur clients, de 2 000 D, figure dans les passifs courants ;\n• les concours bancaires, de 5 000 D, figurent dans les ressources stables.\nTous les autres postes sont bien rangés. Quel est le montant juste des passifs courants, en D ?",
  "answerKey": {
    "value": 43000,
    "unit": "D"
  },
  "explanation": "La provision sur clients est une correction de l'actif : elle sort des passifs courants pour les ressources stables. Les concours bancaires sont une ressource à court terme : ils y entrent. 40 000 − 2 000 + 5 000 = 43 000 D. Le total des ressources ne change pas : le bilan s'équilibrait déjà, mais il était faux.",
  "difficulty": 2
}
```

Erreurs : 38 000 (provision seule), 45 000 (découvert seul), 37 000 (sens inversé), 40 000 (« il s'équilibre, donc il est juste »). Le `::: piege` parle de la provision sans calcul ; révision Q5 fait chercher un poste, pas un montant.

### M5. `03-revision` Q1 : question du Bac avec une autre dette
Bac 25 pratique Q3 : un achat de machine, une dette à plus d'un an, et les mêmes quatre masses suivies d'un « car ». Bac 25 révision Q4 reprend aussi le fournisseur d'immobilisations. Remplacer (clé **b**), en gardant l'idée utile (« fournisseur » ne veut pas dire « courant ») :

```json
{
  "prompt": "Un atelier de reliure achète une presse 30 000 D (sans TVA). Il paie 10 000 D par chèque tout de suite ; il versera les 20 000 D restants au vendeur dans trois ans. Que deviennent les masses de son bilan fonctionnel, en D, le jour de l'achat ?",
  "options": [
    {
      "id": "a",
      "text": "Emplois stables +30 000 ; actifs courants −10 000 ; passifs courants +20 000",
      "misconceptionTag": "gestion.bilan.masse-mal-choisie"
    },
    {
      "id": "b",
      "text": "Emplois stables +30 000 ; actifs courants −10 000 ; ressources stables +20 000"
    },
    {
      "id": "c",
      "text": "Emplois stables +10 000 ; actifs courants −10 000 ; ressources stables inchangées"
    },
    {
      "id": "d",
      "text": "Emplois stables +20 000 ; actifs courants inchangés ; ressources stables +20 000"
    }
  ],
  "correctOption": "b",
  "explanation": "La presse entre pour son prix entier, 30 000 D. Le chèque retire 10 000 D de la banque, un actif courant. La dette de 20 000 D dure plus d'un an : c'est une ressource stable, même si elle est due à un fournisseur. Contrôle : 30 000 − 10 000 = 20 000 D de chaque côté.",
  "difficulty": 2
}
```

Longueurs : 76, 78, 81, 80. Les quatre options s'équilibrent : l'égalité ne trahit pas la clé. Demande l'exemple de M6. Défi Q6 traite les cas simples séparément, sans montant ni dette à un vendeur.

### M6. `cours.md` : deux idées testées et jamais montrées (leçon 12)
- **Effet d'une opération sur les masses** : boss Q5, défi Q6 (et M5) le demandent ; le cours ne fait que classer des postes. Ajouter après l'exemple « Comparer deux années » :

```markdown
::: exemple L'effet d'une opération
Un associé verse 10 000 D en banque à un atelier. Puis l'atelier paie 4 000 D à son fournisseur de fil, par chèque.

1. L'apport : ressources stables +10 000 D (capital), actifs courants +10 000 D (banque).
2. Le chèque : actifs courants −4 000 D (banque), passifs courants −4 000 D (fournisseurs).
3. Chaque fois, les deux totaux restent égaux.

:::
```

  Aucune de ces deux opérations n'est dans une question.
- **L'amortissement n'est pas de l'argent** : pratique Q4 le teste, et une étiquette existe, mais le cours dit seulement qu'il « finance le renouvellement », ce qui pousse à l'erreur. Dans « Les ressources stables », après « On les traite donc comme des ressources de financement. », ajouter : « Ce transfert est un changement de présentation : il ne crée ni argent ni nouvelle dette. » L'élève doit encore l'appliquer à la banque et aux passifs courants.

## MINOR

- **m1. Figure** : « cycle court » n'existe ni dans le texte ni dans le manuel. Le définir dans le texte : « L'exploitation a une rotation à court terme : on l'appelle ici le **cycle court**. »
- **m2. Pratique Q4, option b** : « La banque passe à 25 000 D, le reste étant déjà dépensé » est absurde avec 3 000 D en banque. Écrire « Les ressources perdent 25 000 D, les presses étant usées » (même étiquette, qui parle de « perte de ressources »). Longueurs : 54, 56, 55, 55.
- **m3. Quiz Q1** : un bilan ne « compare » pas. Finir l'énoncé par « Que montre son bilan fonctionnel pour ces moulins ? » et écrire les options « 70 000 D en emplois stables, 45 000 D en ressources stables » (b, clé), « 25 000 D en emplois stables, rien en ressources stables » (a), « 70 000 D en emplois stables, rien en ressources stables » (c), « 25 000 D en emplois stables, 45 000 D en ressources stables » (d). Supprimer « Elle veut comparer cet investissement à son financement. » Clé et d : même longueur.
- **m4. Révision Q4** : troisième question, après quiz Q3 et pratique Q1, où il suffit de recopier le prix d'achat ; proche du four d'Épi-Vermeil. Clé et distracteurs justes. Ne pas en ajouter une autre.
- **m5. Boss Q6** : oublier la provision des stocks (actifs courants 54 000, ressources stables 92 000) donne le même ordre. Seules les erreurs sur le net ou sur les amortissements sont vues. Acceptable.
- **m6. Provision du passif** : « somme prévue pour une dépense probable » ici, « charge ou risque probable » au 31. Reprendre la phrase du 31 une fois corrigée ; de même pour « masse ».
- **m7. Écritures** : « N−1 » ici (cours, résumé, pratique, révision, défi), « N-1 » au 31 et dans le manuel : prendre « N-1 ». « Capital » dans le bilan d'Enclume-Dorée, « Capital social » au 31.
- **m8. Défi Q4** : dix montants sur une ligne. Les donner en lignes « • … », comme boss Q3 et Q6.
- **m9. Mots rares** : « alambics » (boss Q5) : ajouter « (appareils à distiller) ». Deux savonneries (révision Q2, défi Q3) et deux verreries (cours, défi Q4) : changer un métier sur deux.

## Questions examinées et gardées

- **Une seule réponse défendable** : dettes et placements ont toujours leur durée ; boss Q3 ne laisse qu'une erreur (les emplois en brut sont justes, seule la droite est courte de 20 000 D) ; révision Q5 aussi, la provision sur clients étant bien placée.
- **Boss Q4** ressemble à 31 boss Q2 par ses rubriques, mais l'opération est inverse (du net au brut) : c'est le cœur du chapitre.
- **Boss Q2 et révision Q2** partent toutes deux de l'écart des totaux ; l'une cherche un poste, l'autre une évolution : gardées.
- **Quiz Q6** reprend l'exemple de Brume-Cobalt avec une perte, une provision du passif et un intrus : trois pièges de plus, gardée.
- **Pratique Q5** applique le `::: piege` à cinq corrections chiffrées : gardée.

Après corrections : 9 QCM, clés a 2, b 3, c 2, d 2, 0 clé la plus longue ; toujours 14 `numeric`.

---

## Contre-audit (2026-12-27, second auditeur, contexte vierge)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 3 MINOR (aucun ne bloque).

### Vérifié

- **30 clés sur 30** retrouvées avant lecture des clés, calculs refaits par script. Aucune seconde réponse défendable.
- **Corrections du premier audit** : M1 à M6 et les MINOR sont dans le chapitre, parfois avec une rédaction de l'auteur, relue ici.
- **Quiz Q5 (M2)** : les quatre effets sont distincts et justes. Parenté avec le défi Q4 du 31 acceptable : là-bas, on repère dans un bilan comptable les erreurs qui gardent l'égalité ; ici, on dit quel total est faux et dans quel sens, avec des erreurs propres au bilan fonctionnel (transfert oublié, provision du passif comptée deux fois).
- **Pratique Q3 (M3)** : logiciel 9 000 D et clients 10 000 D changent ; fournisseurs, liquidités et résultat ne changent pas. L'option sur le résultat teste une vraie confusion.
- **Quiz Q1 (m3)** : quatre options de même forme, une seule juste.
- **Boss Q6, données changées** : comptable 104 000 D des deux côtés, fonctionnel 142 000 D. Ordre 86 000, 84 000, 58 000, 56 000. Oublier la provision des stocks change maintenant l'ordre (84 000, 82 000, 56 000, 54 000) : la réserve m5 est levée.
- **Défi Q6, modifié hors audit** : quatre associations justes et uniques. Aucune n'est dans l'exemple neuf du cours (apport en banque, chèque au fournisseur).
- **Exemple neuf (M6)** : juste, les deux totaux restent égaux après chaque opération.
- **Accord avec le 31** : provision, seuil d'un an, résultat, « N-1 » et « Capital social » concordent. Reste « masse » (C1).
- **Figure** rendue en image : lisible, rien ne se touche, « cycle court » est défini dans le texte.
- **Doublons** : rien d'identique ni de simplement rechiffré avec 29, 30, 31 ni avec le Bac 02, 23, 25 et 26.

### C1. MINOR : `cours.md`, « postes » n'est défini nulle part

Les questions l'emploient (pratique Q3 et Q6, révision Q5), et la définition des masses s'appuie dessus. Le 31 parle maintenant de « groupes de lignes du bilan ». Remplacer « le bilan fonctionnel se lit par grandes **masses**, des blocs de postes. » par :

« le bilan fonctionnel se lit par grandes **masses**, des groupes de **postes** (les lignes du bilan). »

### C2. MINOR : `01-pratique` Q1, deux distracteurs disent la même chose

« Rien, car sa valeur est devenue nulle » (b) et « 0 D dans les emplois stables » (d) sont synonymes : l'élève peut les écarter ensemble sans le cours. Remplacer l'option d, sans étiquette :

`{ "id": "d", "text": "6 000 D dans les emplois stables" }`

C'est l'erreur de celui qui ajoute les amortissements au prix d'achat. Même longueur que la clé a, inchangée. Ajouter à la fin de l'explication : « On ne les ajoute pas au prix d'achat : 3 000 D est déjà la valeur brute. »

### C3. MINOR : `03-revision` Q5, mot douteux

« Un apprenti comptable d'une mosaïcrie » : écrire « Un apprenti comptable d'un atelier de mosaïque ».

Ces textes n'ont pas été passés dans les gates (chapitre non modifié).
