# AUDIT-27 : `27-documents-de-paie-et-saisie-comptable` (2026-12-26)

Auditeur en contexte vierge. Source : `parts/24.md` (2-3, activité n° 12, exercices n° 5 et 6, bornes de scope).
**Bilan : 0 BLOCKER, 12 MAJOR, 11 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques.

## Ce qui est vérifié et juste

- **Montants et écritures** : tous les montants du cours, des `::: verifie`, des questions et des explications sont refaits par script (décimaux exacts). Aucun chiffre faux.
  Chaque écriture à plusieurs lignes est équilibrée (411 ; 500 ; 100 ; 610 ; 1 150), le 425 et le 453 d'Argilève finissent à zéro.
- **Erreurs classiques** (net au lieu du brut, acompte oublié, parts salariale et patronale confondues) appliquées aux questions `numeric` : aucune ne redonne la clé.
- **Comptes** : numéros et intitulés du tableau p. 328 ; CNSS au 453, jamais 435 ; sens débit / crédit justes. TFP et FOPROLOS : 66 cité, aucun compte à créditer inventé, aucune écriture.
- **« Salaire net » / « net à payer »** : mêmes sens qu'au 26 ; « reste à payer » est défini comme le net à payer.
- **Données** : taux ou montants donnés dans chaque énoncé ; aucune question insoluble ; tous les résultats tombent juste au millime, donc aucun arrondi à annoncer.
- **Bac** : aucune notion du 19 anticipée. **Tableaux Markdown** : aucun dans les énoncés, options ou explications.
- **Longueur** : 0 clé sur 15 strictement la plus longue, 4 la plus courte. 15 questions hors QCM.
- `qa:strict` : seulement des étiquettes non encore fusionnées et le faux positif de l'espace des milliers. `figures:check` : rien.

## MAJOR

### M1. `cours.md`, étape 3 : le 421 présenté comme une part « due à d'autres »
La légende de la figure (« en parts dues à d'autres »), l'ancrage (« une partie appartient à d'autres »), la règle (« on crédite chaque bénéficiaire ») et le piège (« les nouvelles dettes au crédit »)
s'appliquent aussi au 421. Or l'acompte retenu n'est dû à personne : la créance de l'entreprise s'éteint. `03-revision` Q3 compte justement cette idée comme fausse. Quatre remplacements :

- Ancrage : « La société Argilève ne versera pas 2 400 D à ses potiers : une partie est due à d'autres, une autre a déjà été versée en acompte. / Comment sortir ces sommes de la dette envers le personnel ? »
- Définition : « On **débite le 425** du total des retenues et on crédite un compte par retenue : »
- Légende : `::: figure Ce que devient la dette envers le personnel : quatre retenues et un reste à payer`
- Piège, dernière phrase : « Mais la dette envers le personnel diminue : le 425 est au débit. Au crédit, le 453, le 432 et le 427 montrent de nouvelles dettes, et le 421 solde l'acompte. »

### M2. `quiz` Q3 : recopie du tableau des comptes
La ligne « 427 : les sommes retenues pour un tiers » donne la clé mot pour mot. Remplacer (clé **a**) :

```json
{
  "prompt": "Fin avril, le compte 427 de l'hôtel Sable-Corail est créditeur de 75 D. Les comptes 421, 425, 432 et 453 sont à zéro. Quelle opération manque ?",
  "options": [
    {
      "id": "a",
      "text": "Le versement de 75 D au créancier d'un salarié"
    },
    {
      "id": "b",
      "text": "La retenue de 75 D sur la paie d'un des salariés",
      "misconceptionTag": "gestion.ecriture.paie-reglement-mal-impute"
    },
    {
      "id": "c",
      "text": "Le versement au Trésor de 75 D d'impôt retenu",
      "misconceptionTag": "gestion.ecriture.paie-comptes-de-retenues-confondus"
    },
    {
      "id": "d",
      "text": "Le versement de 75 D de salaire à un salarié",
      "misconceptionTag": "gestion.ecriture.paie-comptes-de-retenues-confondus"
    }
  ],
  "correctOption": "a",
  "explanation": "Le 427 est crédité quand on retient une opposition ou une cession, et débité quand on paie le tiers. S'il reste créditeur, la retenue est faite et le tiers attend son argent.",
  "difficulty": 2
}
```


### M3. `quiz` Q4 : même chaîne que le 26
« Une cotisation → le brut → l'autre cotisation » est la suite d'étapes du 26 (`quiz` Q4 et `02-boss` Q4), et 384 ÷ 0,16 est dans le cours. Remplacer par une lecture du 453 (numeric, **4 872**) :

```json
{
  "type": "numeric",
  "prompt": "En juin, le compte 453 de l'imprimerie Encrevive a reçu deux crédits : 325,500 D et 672 D. L'un vient de l'écriture des retenues, l'autre de celle des charges patronales. Données : CNSS salariale 7,75 % et patronale 16 % du salaire brut. Quel est le total porté au débit du compte 64 en juin, en D ?",
  "answerKey": {
    "value": 4872,
    "unit": "D"
  },
  "explanation": "La part patronale est la plus grande : 672 D. Salaires bruts : 672 ÷ 0,16 = 4 200 D (contrôle : 4 200 × 0,0775 = 325,500 D). Débit du 64 : 4 200 + 672 = 4 872 D. La part salariale est déjà dans le brut.",
  "difficulty": 2
}
```

(Erreurs : 5 197,500 si l'on ajoute les deux parts ; 997,500 sans le brut ; 4 200 sans la part patronale ; 2 359,875 si l'on inverse les deux parts.)

### M4. `quiz` Q6 : rejeu du `::: verifie` et de la terminale
Mêmes soustractions que le `verifie` du bulletin ; presque la même question que `gestion-bac-eco-gestion/19`, `04-defi` Q6 (brut, CNSS, IRPP, acompte de 100 D). Et le reste à payer est surreprésenté (voir M12).
Remplacer (multi, clés **a, d**) :

```json
{
  "type": "multi",
  "prompt": "La paie d'avril d'une miroiterie est calculée, mais rien n'est encore écrit au journal. On apprend qu'une opposition de 50 D frappe la paie d'un tailleur de verre. Coche ce que cette opposition modifie.",
  "options": [
    {
      "id": "a",
      "text": "Le total de la colonne « reste à payer » de l'état de paie"
    },
    {
      "id": "b",
      "text": "Le salaire imposable sur le bulletin du tailleur de verre"
    },
    {
      "id": "c",
      "text": "Le débit du compte 64 pour les salaires bruts du mois"
    },
    {
      "id": "d",
      "text": "Le débit du compte 425 dans l'écriture des retenues"
    },
    {
      "id": "e",
      "text": "Le crédit du compte 453 dans l'écriture des retenues"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "d"
    ]
  },
  "explanation": "L'opposition se retire après le salaire imposable : le brut, la CNSS et l'imposable ne changent pas, donc ni le 64 ni le 453. Le reste à payer baisse de 50 D. L'écriture des retenues gagne 50 D : au débit du 425 et au crédit du 427.",
  "difficulty": 2
}
```


### M5. `01-pratique` Q2 : l'exemple des règlements, avec un autre nom
« Débit 427 : 50 ; crédit 532 : 50 » est dans « Les règlements d'Argilève », et la question a la forme exacte de Q1 (que l'on garde : le 532 / 54 y départage deux options). Remplacer (clé **d**) :

```json
{
  "prompt": "Une écriture du journal de paie d'une société de transport porte : débit 425 : 340 D. Le numéro du seul compte crédité est effacé. L'écriture est juste. Quel compte ne peut pas être celui-là ?",
  "options": [
    {
      "id": "a",
      "text": "432"
    },
    {
      "id": "b",
      "text": "54"
    },
    {
      "id": "c",
      "text": "427"
    },
    {
      "id": "d",
      "text": "64"
    }
  ],
  "correctOption": "d",
  "explanation": "On débite le 425 pour une retenue (crédit 453, 432, 421 ou 427) ou pour le paiement du personnel (crédit 532 ou 54). Avec le 64, le 425 est au crédit : c'est l'écriture des salaires bruts.",
  "difficulty": 1
}
```


### M6. `01-pratique` Q4 : recopie du tableau des retenues
Deux lignes du tableau de l'étape 3 donnent la réponse, qui résout aussi `02-boss` Q1. Remplacer (clé **c**) :

```json
{
  "prompt": "Une caissière reçoit une avance de 300 D en espèces, enregistrée au compte 421. On retient 50 D sur sa paie de mai, puis 50 D sur celle de juin, pour la rembourser. Quel est le solde du 421 après la paie de juin ?",
  "options": [
    {
      "id": "a",
      "text": "Débiteur de 100 D"
    },
    {
      "id": "b",
      "text": "Créditeur de 200 D",
      "misconceptionTag": "gestion.compte.debit-credit-inverses"
    },
    {
      "id": "c",
      "text": "Débiteur de 200 D"
    },
    {
      "id": "d",
      "text": "Créditeur de 100 D",
      "misconceptionTag": "gestion.compte.debit-credit-inverses"
    }
  ],
  "correctOption": "c",
  "explanation": "Le 421 est débité de 300 D au versement, puis crédité de 50 D à chaque retenue : 300 − 100 = 200 D au débit. La caissière doit encore 200 D à l'entreprise.",
  "difficulty": 1
}
```


### M7. `02-boss` Q6 : réponse trouvée sans le cours
L'acompte n'est pas retiré : le peintre a donc « reçu 200 D de trop », et une seule option le dit. Garder l'énoncé jusqu'à « est viré. », finir par la nouvelle question (clé **b**) :

```json
{
  "prompt": "Le 12 mars, un peintre reçoit en espèces un acompte de 200 D (débit 421, crédit 54). À la paie, l'acompte est oublié : il n'est pas retiré du reste à payer ni repris dans l'écriture des retenues, et ce reste est viré. Quel compte garde la trace de l'erreur ?",
  "options": [
    {
      "id": "a",
      "text": "Le 425, débiteur de 200 D"
    },
    {
      "id": "b",
      "text": "Le 421, débiteur de 200 D"
    },
    {
      "id": "c",
      "text": "Le 421, créditeur de 200 D",
      "misconceptionTag": "gestion.compte.debit-credit-inverses"
    },
    {
      "id": "d",
      "text": "Le 64, trop débité de 200 D"
    }
  ],
  "correctOption": "b",
  "explanation": "Le 421 n'est jamais crédité : il garde 200 D au débit, car le peintre a reçu cette somme deux fois. Le 425 est soldé : la retenue et le virement font ensemble tout le brut. Le 64 porte le brut, sans erreur.",
  "difficulty": 3
}
```


### M8. `03-revision` Q1 : le bon sens suffit
Devant deux totaux différents, « chercher l'erreur » se devine, et « retenir le plus élevé » est absurde. Remplacer (clé **b**) :

```json
{
  "prompt": "À la menuiserie, les bulletins d'avril, tous justes, donnent 18 150 D de salaires bruts. L'état de paie du même mois, pour le même personnel, affiche 18 400 D de salaires bruts. Quelle erreur peut expliquer cet écart ?",
  "options": [
    {
      "id": "a",
      "text": "La prime de 250 D d'un ouvrier manque dans l'état de paie"
    },
    {
      "id": "b",
      "text": "La prime de 250 D d'un ouvrier compte double dans l'état"
    },
    {
      "id": "c",
      "text": "L'acompte de 250 D d'un ouvrier est oublié dans l'état"
    },
    {
      "id": "d",
      "text": "L'IRPP de 250 D d'un ouvrier est oublié dans l'état de paie"
    }
  ],
  "correctOption": "b",
  "explanation": "L'état dépasse les bulletins de 250 D : un gain y est compté en trop. Une prime oubliée donnerait un total plus petit. L'acompte et l'IRPP se retirent après le brut : les oublier change le reste à payer, pas le brut.",
  "difficulty": 2
}
```


### M9. `03-revision` Q2 : rejeu de « Retrouver une retenue dans le journal »
Même inconnue (une retenue effacée), même soustraction ; `04-defi` Q6 la reprend en plus riche. Remplacer par la suite du piège « Mettre en charge une somme prêtée » (clé **a**) :

```json
{
  "prompt": "Un acompte de 200 D remis en espèces a été écrit par erreur : débit 64 ; crédit 54. À la paie, les salaires bruts et toutes les retenues, acompte compris, sont enregistrés correctement. Quel est le résultat ?",
  "options": [
    {
      "id": "a",
      "text": "La charge dépasse de 200 D et le 421 est créditeur de 200 D"
    },
    {
      "id": "b",
      "text": "La charge dépasse de 200 D et le 421 est débiteur de 200 D",
      "misconceptionTag": "gestion.compte.debit-credit-inverses"
    },
    {
      "id": "c",
      "text": "La charge est juste et le 421 est créditeur de 200 D"
    },
    {
      "id": "d",
      "text": "La charge dépasse de 200 D et le 421 est soldé par la retenue"
    }
  ],
  "correctOption": "a",
  "explanation": "Le 64 porte le brut, plus 200 D qui ne sont pas une charge. La retenue crédite le 421 de 200 D, mais le versement ne l'a jamais débité : il reste créditeur.",
  "difficulty": 2
}
```


### M10. `04-defi` Q3 : rejeu de l'exemple d'Argilève (et de l'exercice n° 5 du manuel)
Ancien solde du 453 + 23,75 % du brut du mois : ce sont les points 3 de « La part patronale » et 4 de « Les règlements ». Remplacer (numeric, **1 040**) :

```json
{
  "type": "numeric",
  "prompt": "Le 15 janvier, une société vire 4 275 D à la CNSS : les deux parts de tout le 4ᵉ trimestre. Les salaires bruts étaient de 5 800 D en octobre et de 5 700 D en novembre. CNSS : 7,75 % salariale, 16 % patronale. Quel montant a été porté au débit du compte 64 pour les charges patronales de décembre, en D ?",
  "answerKey": {
    "value": 1040,
    "unit": "D"
  },
  "explanation": "Bruts du trimestre : 4 275 ÷ 0,2375 = 18 000 D. Décembre : 18 000 − 5 800 − 5 700 = 6 500 D. Part patronale : 6 500 × 0,16 = 1 040 D. La part salariale, 503,750 D, ne passe pas par cette écriture.",
  "difficulty": 3
}
```

(Erreurs : 503,750 avec la part salariale ; 1 543,750 avec les deux parts ; 2 880 pour tout le trimestre ; 2 435 si l'on divise par 0,16.)

### M11. `04-defi` Q5 : explication par rang, distracteur contredit par l'énoncé
« Les deux premières erreurs inversées… la dernière… » renvoie à l'ordre des options et ne se comprend pas. L'option **d** (« sans enregistrer la part patronale ») contredit « Toutes les écritures de paie sont passées ».
- Option d : « La société a versé le total en comptant deux fois la part retenue », sans étiquette (elle laisse aussi 1 240 D, mais au débit).
- Explication : « Part retenue : 16 000 × 0,0775 = 1 240 D ; part patronale : 2 560 D. Le solde créditeur égale la part retenue : elle n'a pas été versée. Oublier la part patronale, ou l'enregistrer deux fois, laisserait 2 560 D. Verser deux fois la part retenue laisserait 1 240 D au débit. »

### M12. Répartition : le reste à payer dans 8 questions sur 30
`quiz` Q2 et Q6, `02-boss` Q2 et Q4, `03-revision` Q2 et Q5, `04-defi` Q1 et Q6 posent « brut − retenues = reste », à l'endroit ou à l'envers (maximum : 5 ou 6). M4 et M9 ramènent à 6 : rien d'autre à faire.
Les calculs aux taux CNSS restent à 5 (`quiz` Q4, `01-pratique` Q3, `02-boss` Q2, `04-defi` Q3 et Q5).

## MINOR

1. **`quiz` Q5** : a (« la charge est seulement juste », mal dit) et d (« rien d'autre n'est faussé ») disent la même chose. Option a : « La charge est juste et la dette du 453 n'est pas éteinte » ;
   option d : « La charge est comptée deux fois et la dette 453 est soldée ». Garder b, c et les étiquettes.
2. **`04-defi` Q2, ②** : même erreur que `02-boss` Q1 (acompte au 427). Écrire « ② débit 425 : 2 430 / crédits 453 : 1 900, 432 : 330, 421 : 200 » et, dans l'explication, « ② la part patronale (1 280 D) n'est pas
   retenue aux salariés : le débit du 425 est 620 + 330 + 200 = 1 150 D ». Clés inchangées (b, c, e).
3. **`02-boss` Q5, option d** : « virée au salarié en plus du reste » contredit « le reste exact, 2 560 D, a été viré ». Écrire « L'acompte d'un salarié a été retenu en plus de l'opposition », sans étiquette ;
   l'explication reste juste (le 425 deviendrait débiteur).
4. **Étiquettes qui ne mènent pas à l'option** : `02-boss` Q1 a (`paie-charge-au-net`) et Q5 b (`paie-comptes-de-retenues-confondus`) : les retirer. `01-pratique` Q1 a : remplacer par `gestion.compte.debit-credit-inverses`.
5. **`02-boss` Q4** : mêmes étapes que « L'état de paie de deux salariées », avec une ligne de plus. Acceptable après M12 ; à changer en premier si une question de boss est reprise.
6. **`03-revision` Q4** : l'énoncé dit quelles dettes sont payées ; il reste à savoir CNSS = 453. Et 421 est écarté d'office (« ne comporte que la CNSS et l'IRPP »). Tolérable en difficulté 2, pas plus.
7. **`quiz` Q1 a** : « est le document qui remplace le bulletin remis au salarié » : plus simple « La fiche individuelle de salaire remplace le bulletin remis au salarié ».
8. **`cours.md`, « Deux sommes, deux natures », point 3** : « au crédit d'un compte 42, 43 ou 45 » est posé pour toute dette (un fournisseur est au 40). Écrire « Dans la paie, une somme due et pas encore payée est une dette : on la porte au crédit d'un compte 42, 43 ou 45. »
9. **Figure 2** : la première et la dernière flèche ont un petit vide entre le trait et la pointe. Finir les traits par `L206 29` (au lieu de `L204 30`) et `L206 244` (au lieu de `L204 242`). Rien ne se superpose. Figure 1 : juste et lisible.
10. **`resume.md`, bulletin** : « il connaît aussi le total » : le sujet n'est pas clair. Écrire « le salarié y trouve aussi le total des cotisations patronales ».
11. **`resume.md`, étape 3** : ajouter « le 421 est soldé quand l'acompte est retenu en entier », idée testée en `03-revision` Q3.

## Contrôle des remplacements

Chaque valeur est recalculée par script, avec ses valeurs d'erreur ; aucune clé n'est strictement la plus longue. Chaque texte est relu contre les exemples, pièges et `verifie` du cours, contre le 26 et contre la terminale.
Après pose : QCM a 3, b 5, c 4, d 3 ; 15 questions hors QCM ; `multi` à 2, 2, 3, 3 et 4 réponses justes, dans des ordres différents.

## Contre-audit (2026-12-26, second auditeur en contexte vierge)

**Verdict : NON LIVRABLE en l'état ; LIVRABLE dès la pose des retouches C1 et C2, sans nouvel audit.** 0 BLOCKER, 2 MAJOR, 1 MINOR.

### Vérifié

- 30 questions résolues avant comparaison (calculs par script) : 30 clés sur 30 identiques, y compris les textes réécrits. (La clé de `quiz` Q1 a été aperçue par accident au premier affichage ; elle se défend sans elle.)
- Écritures du cours équilibrées, soldes d'Argilève et état de paie recalculés. Clé la plus longue : 0 QCM sur 15.
- Points de l'audit : M1 à M12 et MINOR 1 à 11 sont posés, sauf les MINOR 5 et 6, laissés au choix de l'auteur et acceptables.
- **M2, `quiz` Q3** (« Quelle opération le soldera ? ») : une seule réponse. Seul le paiement du tiers débite le 427 ; une retenue de plus le crédite ; l'impôt débite le 432, le salaire le 425.
- **M7, `02-boss` Q6** : une seule réponse. Le 425 est à zéro (retenues + virement = brut), le 421 garde 200 D au débit.
- **`quiz` Q5** : quatre combinaisons charge / dette, une seule vraie ; la part salariale est aussi dans le brut du 64, donc « deux fois » vaut pour toute la somme.
- **Figures** rendues en image : flèches de la figure 2 jointives, aucun texte superposé.
- **`04-defi` Q1** : majorations sur quatre semaines à 3 D l'heure, comme au Bac (`19`, `09-examen` Q5), mais avec CNSS, IRPP, acompte et virement en plus : ce n'est pas un simple rechiffrage, on garde.

### C1 (MAJOR). `cours.md`, étape 3, et `resume.md` : « solde », « soldé » employés sans définition

Onze questions reposent sur ces mots (`quiz` Q3, Q5 ; `01-pratique` Q4, Q5 ; `02-boss` Q3, Q5, Q6 ; `03-revision` Q2, Q6 ; `04-defi` Q5, Q6). Le 03 définit « compte débiteur » et « compte créditeur », aucun chapitre
ne définit « solde » ni « soldé », et le cours du 27 n'emploie jamais « débiteur » ni « créditeur ».

`cours.md`, définition de l'étape 3 : remplacer « Après cette écriture, le solde du 425 est le **reste à payer** au personnel. » par :

```markdown
Le **solde** d'un compte est l'écart entre le total de son débit et le total de son crédit. Le compte est **débiteur** si le débit est le plus grand, **créditeur** si c'est le crédit. Si les deux totaux sont égaux, le solde est nul : le compte est **soldé**.

Après l'écriture des retenues, le solde créditeur du 425 est le **reste à payer** au personnel.
```

`cours.md`, exemple « Les retenues d'Argilève », remplacer le point 3 par :

```markdown
3. Le 425 porte 2 400 au crédit et 411 au débit : il est créditeur de 2 400 − 411 = 1 989 D, le reste à payer.
4. Le 421 porte 80 au débit et 80 au crédit : il est soldé.
```

`resume.md`, section « Contrôles », remplacer « Débits = crédits. » par :

```markdown
Débits = crédits. Solde d'un compte : écart entre son débit et son crédit ; débiteur si le débit est le plus grand, créditeur si c'est le crédit, soldé si l'écart est nul.
```

### C2 (MAJOR). `01-pratique` Q3 : doublon de `quiz` Q4

Oui, c'est un doublon : même inconnue (total débité au 64), même dernière étape (brut + part patronale). Q3 est la fin de `quiz` Q4, et le même calcul que `gestion-bac-eco-gestion/19`, `01-pratique` Q8 (bruts + charges de
l'employeur). `quiz` Q4, plus riche, reste. Remplacer Q3 (numeric, **345**) par une question sur le 432, dont aucune question ne calcule l'évolution sur deux mois :

```json
{
  "type": "numeric",
  "prompt": "La société Laineclaire enregistre sa paie à la fin de chaque mois. Fin mai, son compte 432 est à zéro.\n• Retenues de juin : CNSS 217 D, IRPP 240 D\n• Retenues de juillet : CNSS 232,500 D, IRPP 255 D\nLe 10 juillet, elle ne verse au Trésor que 150 D. Quel est le solde créditeur du compte 432 au 31 juillet, après la paie de juillet, en D ?",
  "answerKey": {
    "value": 345,
    "unit": "D"
  },
  "explanation": "Le 432 reçoit au crédit l'IRPP retenu : 240 + 255 = 495 D. Le versement au Trésor le débite de 150 D. Solde : 495 − 150 = 345 D au crédit. La CNSS va au 453.",
  "difficulty": 2
}
```

Erreurs vérifiées par script : 255 (reliquat de juin oublié), 495 (versement oublié), 405 (juin oublié et versement ajouté), 794,500 (CNSS comptée au 432) ; aucune ne redonne 345. Aucun exemple, piège ni `verifie` ne suit cette chaîne ;
`01-pratique` Q5 porte sur le 453 et cherche l'ancien solde. Le nombre de questions `numeric` ne change pas.

### C3 (MINOR, à poser avec les autres). `04-defi` Q5 : options a et d écartées par l'énoncé

« Toutes les écritures de paie sont passées correctement » exclut une part patronale « enregistrée deux fois » et des parts mal « calculées » : c'est le défaut que M11 voulait corriger. Énoncé, options b et c, clé **c** inchangés.

- Option a, sans étiquette : « La société a versé deux fois la part patronale »
- Option d, étiquette `gestion.paie.base-de-calcul-mal-choisie` gardée : « La société a versé 23,75 % des salaires imposables »
- Explication : « Part retenue : 16 000 × 0,0775 = 1 240 D ; part patronale : 2 560 D. Le solde créditeur égale la part retenue : elle n'a pas été versée. Oublier la part patronale laisserait 2 560 D. Verser 23,75 % des salaires imposables ne laisserait que 294,500 D. Verser deux fois la part patronale rendrait le 453 débiteur de 1 320 D. »

Les options b et c restent à égalité les plus longues : la clé n'est pas strictement la plus longue.
