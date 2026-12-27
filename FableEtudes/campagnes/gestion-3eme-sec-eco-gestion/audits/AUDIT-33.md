# AUDIT-33 : `33-fonds-de-roulement-bfr-tresorerie` (2026-12-27)

Auditeur en contexte vierge. Source : `parts/30.md` (manuel p. 394-409).
**Bilan : 0 BLOCKER, 6 MAJOR, 9 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques.

## Ce qui est vérifié et juste

- **Calculs refaits par script** : tous les exemples, pièges et `::: verifie` du cours, la figure 1 (148 000 − 120 000 = 28 000) et les 12 clés `numeric`. Les bilans complets s'équilibrent (Cèdre-Rubis 185 000, boss Q5 164 000, défi Q2 240 000 puis 320 000, les quatre ateliers du défi Q3) ; FDR par le haut = par le bas ; TN = FDR − BFR = trésorerie actif − trésorerie passif partout où les deux chemins sont calculables.
- **Formules, intitulés et signes** : ceux du manuel (p. 400-403). « À retenir » couvert, 7 notions.
- **Placements** : l'Annexe 1 (p. 408) imprime bien « Placement et autres actifs financiers » au-dessus de « Total des actifs courants avant trésorerie », et 13 000 (les seules liquidités) en trésorerie actif. Le cours dit la même chose. Le chapitre 32 les range en actifs courants : cohérent. **Le Bac fait pareil** (25, cours : 12 000 D de placements dans le BFR de l'Huilerie Marzouki ; 27, examen 2015 : 2 400 D dans le BFR). Aucune divergence à signaler. Voir m1 pour les énoncés.
- **Chiffres du manuel** : rien du bilan déséquilibré de la p. 405, rien de la société ABC (p. 407-408).
- **Bornes** : ni ratio, ni BFR en jours, ni BFR d'exploitation et hors exploitation, ni effet escompté, ni tableau de financement.
- **Leviers et interprétation** : boss Q4 donne −4 000, +1 000, −9 000, +3 000, −5 000 : seules b et d atteignent zéro. Quiz Q2, Q3 et Q5, pratique Q4 et Q6, boss Q5, révision Q3, Q5 et Q6, défi Q2, Q4 et Q6 : une seule réponse défendable, chaque distracteur est faux.
- **Forme** : 9 QCM, clé strictement la plus longue 1 fois (quiz Q5, 11 %), clés a 2, b 2, c 3, d 2 ; 21 questions hors QCM ; aucun tableau Markdown dans une question.
- **Répartition par calcul** : TN = FDR − BFR 5 ; BFR = FDR − TN 3 ; variations 4 ; BFR par les postes 3. Plafond respecté.
- **`content:check`** vert ; `qa:strict` : seulement les étiquettes non fusionnées et le faux positif de l'espace des milliers ; `figures:check` : rien.

| Question | Clé | Valeurs des erreurs |
| --- | --- | --- |
| Quiz Q1 | 12 000 | **12 000 (net partout) : voir M2** ; −20 000 (amortissements non transférés) ; 44 000 (net, avec transfert) ; −12 000 (sens inversé) |
| Quiz Q4 | 3 000 | 19 000 (fournisseurs ajoutés) ; 9 000 (stocks ajoutés) ; −4 000 (trésorerie comprise) ; 11 000 (fournisseurs oubliés) |
| Pratique Q2 | 32 000 | 27 000 (net, ou placements oubliés) ; 23 000 (concours) ; 39 000 (liquidités) ; 30 000 (FDR) ; 38 000 (autres passifs oubliés) |
| Pratique Q3 | −4 500 | 500 (placements) ; 4 500 (sens inversé) ; −1 500 (facilité oubliée) ; −14 500 (emprunt) |
| Boss Q1 | 58 000 | 32 000 (signe) ; 39 000 (trésorerie passif oubliée) |
| Boss Q2 | 21 000 | −13 000 (signe) ; 17 000 (liquidités oubliées) ; 25 000 (liquidités dans le BFR) |
| Boss Q3 | 27 000 | 22 000 (réserve de 5 000 oubliée) ; 17 000 (réserve retranchée) ; 40 000 (tout emprunter) |
| Boss Q6 | −7 000 | **−7 000 (net partout) : voir M2** ; −16 000 (amortissements oubliés) ; 7 000 (sens inversé) |
| Révision Q2 | 157 000 | 193 000 (FDR ajouté) |
| Révision Q4 | −7 000 | −17 000 (signe du BFR) ; −12 000 (BFR oublié) |
| Défi Q1 | 19 000 | −7 000 (signe) ; 13 000 (FDR oublié) |
| Défi Q5 | −9 000 | 6 000 (hausse oubliée) ; 9 000 (sens inversé) |

## MAJOR

### M1. `quiz` Q6 : le tableau des leviers est redonné
« Vendre un terrain inutile » est « vente d'une immobilisation inutile », « Relancer les clients » est « faire payer les clients plus tôt », le gros stock est l'inverse de « réduire les stocks ». Le remboursement d'emprunt est déjà dans 32 défi Q6. Remplacer par l'effet sur les trois montants :

```json
{
  "type": "matching",
  "prompt": "La brosserie Crin-d'Ambre étudie quatre opérations, prises chacune seule. Associe chaque opération à son effet sur son FDR, son BFR et sa trésorerie nette (TN) au bilan fonctionnel.",
  "options": [
    { "id": "l1", "text": "Acheter un véhicule, payé en totalité par un emprunt à long terme" },
    { "id": "l2", "text": "Verser par banque les salaires encore dus au personnel" },
    { "id": "l3", "text": "Rendre par banque sa part de capital à un associé qui part" },
    { "id": "l4", "text": "Revendre des placements à court terme à leur prix d'achat, payés par banque" },
    { "id": "r1", "text": "Le BFR baisse, la TN monte" },
    { "id": "r2", "text": "Le FDR et la TN baissent" },
    { "id": "r3", "text": "Aucun des trois ne change" },
    { "id": "r4", "text": "Le BFR monte, la TN baisse" }
  ],
  "answerKey": {
    "pairs": [["l1", "r3"], ["l2", "r4"], ["l3", "r2"], ["l4", "r1"]]
  },
  "explanation": "Le véhicule et l'emprunt ajoutent le même montant aux emplois et aux ressources stables. Payer les salaires réduit les autres passifs courants : le BFR monte. Rendre du capital réduit les ressources stables : le FDR baisse. Les placements comptent dans le BFR : les changer en argent le réduit.",
  "difficulty": 2
}
```

Relu : aucune paire n'est écrite dans le cours, et chaque effet est unique.

### M2. `quiz` Q1 et `02-boss` Q6 : l'erreur visée redonne la clé
Les deux questions veulent tester « brut et transfert des amortissements ». Or un amortissement ajouté des deux côtés s'annule : l'élève qui garde tout en net trouve aussi 12 000 et −7 000 (leçon 21). Changer les nombres ne suffit pas ; il faut une provision sur un **actif courant**, qui entre dans les ressources stables sans entrer dans les emplois stables.

Quiz Q1 (clé **15 000** ; le net partout donne 12 000) :

```json
{
  "type": "numeric",
  "prompt": "La fonderie Creuset-Saphir relève à son bilan comptable :\n• capitaux propres : 74 000 D ;\n• emprunt à long terme : 26 000 D ;\n• immobilisations : 88 000 D nets, après 32 000 D d'amortissements ;\n• stocks : 19 000 D nets, après une provision de 3 000 D.\nAucun autre poste n'a d'amortissement ni de provision. Il n'y a ni autre immobilisation, ni autre ressource durable. Quel est son fonds de roulement au bilan fonctionnel, en D ?",
  "answerKey": { "value": 15000, "unit": "D" },
  "explanation": "Emplois stables en brut : 88 000 + 32 000 = 120 000 D. Ressources stables : 74 000 + 26 000 + 32 000 (amortissements) + 3 000 (provision sur stocks) = 135 000 D. FDR = 135 000 − 120 000 = 15 000 D. Garder les valeurs nettes ferait oublier la provision.",
  "difficulty": 2
}
```

Boss Q6 (clé **−4 000** ; le net partout donne −7 000) :

```json
{
  "type": "numeric",
  "prompt": "La matelasserie Ressort-Jade compare deux bilans comptables (fin N−1, puis fin N) :\n• capital : 90 000 D, puis 102 000 D ;\n• emprunt à long terme : 50 000 D, puis 42 000 D ;\n• immobilisations en valeur brute : 160 000 D, puis 180 000 D ;\n• amortissements de ces immobilisations : 45 000 D, puis 54 000 D ;\n• provision sur les stocks : 2 000 D, puis 5 000 D.\nLes autres ressources stables et emplois stables n'ont pas changé. Quelle est la variation de son FDR au bilan fonctionnel (N − N−1), en D ? Mets le signe − si c'est une baisse.",
  "answerKey": { "value": -4000, "unit": "D" },
  "explanation": "Ressources stables : +12 000 (capital) − 8 000 (emprunt) + 9 000 (amortissements) + 3 000 (provision sur stocks) = +16 000 D. Emplois stables en brut : +20 000 D. Variation du FDR = 16 000 − 20 000 = −4 000 D.",
  "difficulty": 3
}
```

Poser avec eux le rappel de m2, qui donne la composition des ressources stables.

### M3. `02-boss` Q1 : question du Bac rechiffrée
Bac 25 boss Q4 donne les mêmes quatre masses (ressources stables, emplois stables, deux trésoreries) et demande le BFR. Le quiz Q3 et la révision Q3 font déjà BFR = FDR − TN. Remplacer (clé **9 000**) :

```json
{
  "type": "numeric",
  "prompt": "Un stagiaire étudie le bilan fonctionnel de la marbrerie Veine-Pourpre. Il relève :\n• FDR : 45 000 D ;\n• liquidités : 6 000 D ;\n• concours bancaires : 19 000 D.\nCes trois montants sont justes. Il calcule ensuite un BFR de 49 000 D, mais il a oublié d'y compter une créance. Tout le reste de son calcul est juste. Quel est le montant de cette créance, en D ?",
  "answerKey": { "value": 9000, "unit": "D" },
  "explanation": "TN par les trésoreries : 6 000 − 19 000 = −13 000 D. Le vrai BFR est FDR − TN = 45 000 + 13 000 = 58 000 D. Le stagiaire trouve 49 000 D : il manque 58 000 − 49 000 = 9 000 D de créance.",
  "difficulty": 3
}
```

Les deux calculs de la TN servent de contrôle, ce que ni le cours ni le Bac ne demandent sous cette forme.

### M4. `04-defi` Q1 : question du Bac et exemple du cours
Bac 25 défi Q3 (variations du FDR et de la TN connues, trouver celle du BFR) et l'étape 4 de l'exemple « Deux années à l'imprimerie ». Ajouter la recherche de la cause (clé **16 000**) :

```json
{
  "type": "numeric",
  "prompt": "La coutellerie Lame-Turquoise avait une trésorerie nette de 8 000 D à la fin de N−1. À la fin de N, elle est de −5 000 D. Entre ces deux dates :\n• ressources stables : 26 000 D de plus ;\n• emplois stables : 20 000 D de plus ;\n• stocks : 7 000 D de plus ;\n• dettes fournisseurs : 4 000 D de plus.\nLes créances sur les clients sont le seul autre élément du BFR qui a changé. De combien ont-elles augmenté, en D ?",
  "answerKey": { "value": 16000, "unit": "D" },
  "explanation": "Variation du FDR : 26 000 − 20 000 = +6 000 D. Variation de la TN : −5 000 − 8 000 = −13 000 D. Variation du BFR : 6 000 − (−13 000) = +19 000 D. Or 19 000 = 7 000 (stocks) + créances − 4 000 (fournisseurs), donc créances = 16 000 D.",
  "difficulty": 3
}
```

Erreurs : 19 000 (arrêt au BFR), 8 000 (fournisseurs ajoutés), −10 000 (signe de la TN). Aucune ne redonne la clé.

### M5. `01-pratique` Q1 : l'intrus se voit sans le cours
12, 10 et 9 ans dépassent 7 ans, 6 ans est le seul en dessous : trois fois la même erreur, et la clé est l'intrus (leçon 27). La comparaison est aussi celle du four et du `::: verifie`. Tester le cas limite « inférieure ou égale » (clé **d**) :

```json
{
  "prompt": "La blanchisserie Lin-Turquoise peut obtenir un emprunt remboursable en 7 ans. Elle étudie trois achats, pris chacun seul :\n• une essoreuse utilisable 5 ans ;\n• une presse utilisable 7 ans ;\n• une chaudière utilisable 12 ans.\nLesquels cet emprunt peut-il financer en respectant la règle de l'équilibre financier ?",
  "options": [
    { "id": "a", "text": "La presse et la chaudière", "misconceptionTag": "gestion.equilibre.regle-de-duree-inversee" },
    { "id": "b", "text": "L'essoreuse seulement" },
    { "id": "c", "text": "La chaudière seulement", "misconceptionTag": "gestion.equilibre.regle-de-duree-inversee" },
    { "id": "d", "text": "L'essoreuse et la presse" }
  ],
  "correctOption": "d",
  "explanation": "La durée de vie du bien doit être inférieure ou égale à celle du financement. 5 ans et 7 ans conviennent : l'égalité suffit. La chaudière sert 12 ans : l'emprunt serait à rembourser avant qu'elle ait fini de rapporter.",
  "difficulty": 1
}
```

La clé (24 caractères) n'est pas la plus longue ; l'étiquette garde son emploi.

### M6. `04-defi` Q3 : une seconde réponse se défend
« finance une partie de son BFR par des crédits de trésorerie » : l'atelier a couvre ses emplois stables (FDR 10) et utilise bien 2 de crédits de trésorerie. L'élève qui lit TP > 0 a un argument. Remplacer la dernière phrase de l'énoncé par :

> Lequel couvre ses emplois stables, alors que son FDR ne suffit pas à financer tout son BFR ?

Contrôle (FDR ; BFR) : a 10 ; 4. b −5 ; 2. c 15 ; 21. d 40 ; 28. Seul c convient. Début de l'explication : « Il faut un FDR positif, mais plus petit que le BFR, donc une TN négative. » Le reste est inchangé.

## MINOR

- **m1. Placements : le cours tranche, pas les énoncés** (`01-pratique` Q2 et Q3). Le cours suffit, mais il ne donne pas de raison et le résumé n'en dit rien. Cours : « Les placements à court terme (des titres achetés pour être revendus vite) restent dans les actifs courants hors trésorerie : ce n'est pas encore de l'argent en banque ou en caisse. » Résumé, ligne « Trésorerie », ajouter : « Les placements comptent dans le BFR. » Pratique Q3 : remplacer « fait le point » par « relève à son bilan fonctionnel ».
- **m2. Cours, « Rappel du chapitre précédent »** : la composition des ressources stables manque, alors que le quiz Q1 et le boss Q6 en ont besoin (leçon 30). Remplacer la phrase sur les amortissements par : « Les ressources stables réunissent les **capitaux propres** (capital, réserves, résultat), les emprunts à long terme et les amortissements et provisions de l'actif, y compris ceux des stocks et des clients. »
- **m3. Figure 2** : le BFR est dessiné sous le titre « Crédits obtenus », alors qu'il est ce que ces crédits ne financent pas. Remplacer le titre de droite par « Financement ». Sinon les deux figures sont lisibles, rien ne se touche.
- **m4. Cours, « L'équilibre financier »** : « La règle se dit de trois façons » en fait trois équivalents, mais le `::: piege` montre des totaux bons avec une durée mauvaise. Écrire : « La **règle** de cet équilibre demande trois choses : ».
- **m5. Cours, « Trois situations »** : « le FDR finance tout le besoin » est faux quand le FDR est négatif. Remplacer « La comparaison reste la même. » par : « Compare-les de la même façon pour trouver la TN, puis interprète chaque signe à part : la troisième colonne du tableau suppose un FDR et un BFR positifs. »
- **m6. `03-revision` Q1** : l'option d (camion 6 ans, emprunt 4 ans) rejoue le four ; l'option a ne dit rien des durées. Énoncé : « Coche les situations qui, d'après ces seules données, ne respectent pas la règle de l'équilibre financier. » Option d : « Un camion utilisable 6 ans, payé avec un emprunt sur 8 ans ». Clés **b, e**. Explication : « Un emploi stable demande une ressource stable qui dure au moins autant que lui : le découvert est à court terme. L'emprunt de 8 ans couvre la vie du camion. 110 000 D ne couvrent pas 120 000 D. Le stock relève de l'exploitation. »
- **m7. `03-revision` Q6, option c** : −42 000 vient d'un signe perdu (−12 000 − 30 000), pas d'une soustraction inversée. Écrire « … négative de 18 000 D » (−30 000 + 12 000) : l'étiquette devient juste.
- **m8. `quiz` Q2, option a** : « toujours » la trahit (leçon 5). Écrire : « Il est positif : le stock de 8 000 D reste à payer par le fonds de roulement ».
- **m9. Noms trop proches** : « menuiserie Cèdre-Rubis » (cours) et « menuiserie Cèdre-Corail » (défi Q2) ; « brosserie Crin-d'Ambre » (quiz Q6) et « Crin-d'Argile » (révision Q2). Renommer les secondes, par exemple « charpenterie Poutre-Corail » et « tapisserie Laine-d'Argile ».

## Après correction

9 QCM, 1 clé la plus longue (quiz Q5, 11 %) ; clés a 2, b 2, c 3, d 2 ; 21 questions hors QCM. Les textes proposés ont été recalculés par script et confrontés au cours, aux chapitres 29, 31 et 32 et aux chapitres 23 à 25 du Bac.

## Contre-audit (2026-12-27, second auditeur, contexte vierge)

**Verdict : NON LIVRABLE en l'état : 0 BLOCKER, 2 MAJOR, 7 MINOR.** Livrable dès que C1 et C2 sont posés ; les MINOR se posent dans le même passage.

### Contrôlé et juste

- 30 questions résolues avant lecture des clés : 30 sur 30 identiques. Calculs et équilibre des bilans refaits par script (boss Q5 : 164 000 ; défi Q2 : 240 000 puis 320 000 ; les quatre ateliers du défi Q3).
- Les 6 MAJOR et 9 MINOR du premier audit sont traités.
- **Questions refaites** : quiz Q1 et Q6, boss Q1 et Q6, défi Q1 et Q3, pratique Q1 ont une seule réponse, et l'erreur visée ne redonne pas la clé. Seule l'explication du défi Q3 est à retoucher (c1).
- **Figure 2** (rendue en image) : le titre « Financement » convient, rien ne se touche. Figure 1 : voir c6.
- **Quiz Q6 / révision Q5** : un seul raisonnement commun, payer par banque une dette d'exploitation (salaires, fournisseur). Aucun énoncé ne donne la réponse de l'autre. Retouche légère en c2.
- Révision Q2 se trouve aussi par l'égalité des totaux (chapitre 32). Ce chemin est légitime à ce niveau : question gardée.

### MAJOR

**C1. `quiz` Q3 : rejoue la notion « Trois situations ».** Le cours ouvre sur « Fil-Corail a un FDR de 40 000 D et une TN de −6 000 D. Que peut-on en déduire ? », puis calcule BFR = 40 000 − (−6 000) = 46 000. Le quiz donne un FDR positif et une TN négative, et demande « ce qu'on peut affirmer » : même couple, même question, même calcul. L'inconnue devient le FDR, qui se révèle négatif. Clés **a, d** :

```json
{
  "type": "multi",
  "prompt": "La tonnellerie Douve-Pourpre a un besoin en fonds de roulement de 22 000 D et une trésorerie nette de −30 000 D. Coche ce qu'on peut affirmer.",
  "options": [
    { "id": "a", "text": "Ses emplois stables dépassent ses ressources stables de 8 000 D" },
    { "id": "b", "text": "Son fonds de roulement est de 52 000 D" },
    { "id": "c", "text": "Elle n'a plus un seul dinar en banque ni en caisse" },
    { "id": "d", "text": "Sa trésorerie passif dépasse sa trésorerie actif" },
    { "id": "e", "text": "Son exploitation dégage une ressource" }
  ],
  "answerKey": { "correct": ["a", "d"] },
  "explanation": "FDR = BFR + TN = 22 000 − 30 000 = −8 000 D : les emplois stables dépassent les ressources stables. TN négative : la trésorerie passif dépasse la trésorerie actif, qui n'est pas forcément nulle. Le BFR est positif : l'exploitation demande de l'argent, elle n'en dégage pas.",
  "difficulty": 2
}
```

Poser avec elle la retouche c4 du cours, qui montre la relation FDR = BFR + TN.

**C2. `02-boss` Q2 : double 31 boss Q3 et se passe du chapitre.** « Concours bancaires : montant effacé », tous les autres postes donnés : l'égalité des totaux suffit (170 + 40 + 35 + 4 − 200 − 28 = 21), comme au chapitre 31. Ni FDR, ni BFR, ni TN ne servent, et la difficulté 3 tombe. Sans la liste des postes, ce raccourci disparaît. Clé **21 000**, inchangée :

```json
{
  "type": "numeric",
  "prompt": "La ferblanterie Étain-Safran a au 31 décembre :\n• ressources stables : 200 000 D ;\n• emplois stables : 170 000 D ;\n• BFR : 35 000 D.\nElle laisse ensuite plus de temps à ses clients pour payer : ses créances montent de 12 000 D. Les autres postes du BFR, les ressources stables et les emplois stables ne changent pas. Elle veut garder 4 000 D de liquidités. De quel montant total de concours bancaires a-t-elle alors besoin, en D ?",
  "answerKey": { "value": 21000, "unit": "D" },
  "explanation": "FDR = 200 000 − 170 000 = 30 000 D. Nouveau BFR = 35 000 + 12 000 = 47 000 D. TN = 30 000 − 47 000 = −17 000 D. Trésorerie passif = trésorerie actif − TN = 4 000 + 17 000 = 21 000 D.",
  "difficulty": 3
}
```

Valeurs des erreurs : 9 000 (hausse oubliée), 17 000 (liquidités oubliées), 13 000 (liquidités retranchées). Aucune ne redonne la clé.

### MINOR

- **c1. `04-defi` Q3, explication** : elle cite les options par leur rang (« Le troisième », « Le deuxième »). Écrire : « Il faut un FDR positif, mais plus petit que le BFR, donc une TN négative. L'atelier qui a 60 d'emplois stables a FDR = 75 − 60 = 15 et TN = 4 − 10 = −6, donc un BFR de 21. Celui qui en a 70 a une TN négative, mais aussi un FDR négatif. Les deux autres ont une TN positive. »
- **c2. `03-revision` Q5, option a** (voisine de la ligne « salaires » du quiz Q6) : « Encaisser par banque la facture ancienne d'un client ». Clés inchangées (b, c, e). Dernière phrase de l'explication : « Encaisser une créance ou vendre comptant le stock diminue le BFR. »
- **c3. Cours, « Comparer deux années et agir »** : quiz Q6, révision Q5, défi Q4 et Q6 demandent de lire l'effet d'une opération, mais la méthode n'est écrite que dans l'étiquette d'erreur. Ajouter après « Un découvert plus élevé comble un manque, mais il ne change ni le FDR ni le BFR. », en paragraphe séparé : « Pour lire l'effet d'une opération, repère les postes touchés et la masse de chacun. Les postes stables jouent sur le FDR ; les postes courants hors trésorerie jouent sur le BFR. »
- **c4. Cours, exemple « Le BFR de Fil-Corail », ligne 2** : FDR = BFR + TN est énoncée, jamais montrée (leçon 25). Écrire : « 2. Contrôle, en cherchant le FDR : BFR + TN = 46 000 + (−6 000) = 40 000 D. »
- **c5. `quiz` Q5, explication** : « crédits de trésorerie » n'est pas défini dans ce chapitre (leçon 30). Fin de phrase : « rien ne finance le besoin du cycle d'exploitation, qui repose sur des concours bancaires. »
- **c6. Figure 1** : « 148 000 » est écrit dans la partie verte, aussi haute que les 120 000 d'en face ; on peut lire 148 000 + 28 000. Remplacer `<text x="225" y="95">148 000</text>` par `<text x="225" y="95">148 000 en tout</text>`.
- **c7. Cours, exemple « Un camion à la mercerie »** : la seule mercerie du cours, Fil-Corail, a un FDR de 40 000 D, et l'exemple en donne 50 000. Titre : « Un camion à la minoterie ».

### Après retouches

9 QCM inchangés dans leur forme : 1 clé la plus longue (quiz Q5, 11 %). 21 questions hors QCM. Les deux textes neufs ont été recalculés par script et confrontés au cours, aux chapitres 29, 31 et 32 et au Bac 25 et 27.
