# AUDIT-30 : `30-moyens-de-financement` (2026-12-26)

Auditeur en contexte vierge. Source : `parts/27.md` (manuel p. 358-369 et Complément p. 410-416).
**Bilan : 0 BLOCKER, 4 MAJOR, 10 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques.

## Ce qui est vérifié et juste

- **Calculs** : cours, `::: verifie`, questions et explications refaits par script (dates par calendrier). Aucun chiffre faux.
- **Erreurs classiques** (jour de départ compté, mois de 30 jours, diviseur 36 000 avec des mois, année de 365 jours, TVA sur tout l'agio, commission oubliée, CAF prise pour l'autofinancement) : aucune ne redonne une clé `numeric` ou QCM.
  Révision Q4 est la seule où un décompte faux ne change pas la réponse (m5).

| Question | Clé | Valeurs des erreurs |
| --- | --- | --- |
| Quiz Q6 | 210 | 7 (÷ 36 000) ; 504 (année entière) |
| Pratique Q3 | 7 200 (81 jours) | 7 290 (80 jours) ; 7 112,195 (82 jours) ; 7 300 (365 jours) |
| Pratique Q4 | 2 juillet | 1er juillet (départ compté) ; 3 juillet (« deux mois ») ; 9 juillet (depuis la facture) |
| Boss Q1 | 32 000 | 52 000 (stagiaire) ; 37 000 (CAF) ; 27 000 (dividendes ôtés deux fois) |
| Boss Q2 | 7 juin (65 jours) | 6 juin (départ compté) ; 8 juin (mois de 30 jours) |
| Boss Q3 | 180 | 210 (Est) ; 87,500 (Ouest) ; 187,500 (Nord) |
| Boss Q4 | 5 990 D (net 5 928,283) | nets des autres : 5 863,617 ; 5 848,867 ; 5 838,200 |
| Révision Q1 | 235,920 | 258,420 (TVA sur tout) ; 231,200 (fixe oublié) ; 219 (sans TVA) |
| Défi Q1 | 20 | 23,600 (TTC) ; 19,352 (TTC × 0,82) |
| Défi Q2 | 18 000 | 0 (CAF prise pour l'autofinancement) |
| Défi Q3 | 9 | 270 (÷ 36 000) ; 8,612 (sur la valeur acquise) |
| Défi Q4 | 45 (72 jours) | 42,500 (73 jours) |

- **Convention** : année de 360 jours, départ exclu, arrivée comprise, mois réels, arrondi au millime. C'est celle du manuel (p. 410-411) ; elle est dans le cours et dans chaque énoncé qui en dépend. Tous les taux sont donnés.
- **Une seule réponse** : interne / externe (quiz Q1), facilité / découvert (quiz Q2), emprunt / apport (quiz Q4) sont sûrs. Points faibles : révision Q5 (M2) et boss Q6 (M3).
- **Répartition** : CAF et autofinancement 6 (quiz Q5, boss Q1 et Q5, révision Q6, défi Q2 et Q5) ; intérêt simple 6 (quiz Q6, pratique Q3, boss Q2 et Q3, révision Q4, défi Q3) ;
  escompte et agio chiffrés 5 (pratique Q2, boss Q4, révision Q1, défi Q1 et Q4). Plafond atteint, pas dépassé : n'en ajouter aucune.
- **Bornes** : ni tableau d'amortissement, ni crédit-bail, ni comparaison escompte / découvert, ni impayé, ni écriture. Boss Q3 compare des offres de découvert : c'est l'activité n° 11 du manuel. Rien n'entame les chapitres 31 à 33.
- **Doublons** : aucun avec 02, 28, 29, 31, 32 ni avec le Bac 20, 22 et 24. Le plus proche est le Bac 24 boss Q5 (de l'agio au taux) ; défi Q1 va du net à la commission : inconnue différente.
- **Forme** : 8 QCM, 0 clé strictement la plus longue, 0 la plus courte, clés a, b, c, d deux fois chacune ; 22 questions hors QCM ; aucun tableau Markdown dans une question.
- **« À retenir » du manuel** : tout est dans le cours. 8 notions, le maximum.
- **`qa:strict`** : seulement les étiquettes non fusionnées et le faux positif de l'espace des milliers. `figures:check` : rien.

## MAJOR

### M1. `cours.md` : trois opérations testées et jamais montrées (leçons 12 et 25)
Aucun exemple n'emploie des **mois** (quiz Q6, boss Q3, défi Q3), ne cherche un **capital** (pratique Q3), ni ne trouve une **date d'échéance** (pratique Q4, boss Q2). Ajouter après l'exemple « Retrouver la durée ou le taux » :

```markdown
::: exemple Retrouver un capital, avec des mois
Un placement de 4 mois à 6 % l'an a rapporté 50 D. La durée est en mois : on prend 1 200.

1. Capital : C = 50 × 1 200 ÷ (6 × 4) = 2 500 D.
2. Contrôle : 2 500 × 6 × 4 ÷ 1 200 = 50 D.

:::

::: exemple Trouver une date d'échéance
Une somme est due 75 jours après le 8 octobre.

1. Octobre : 31 − 8 = 23 jours. Novembre : 30 jours. Total : 53.
2. Il reste 75 − 53 = 22 jours en décembre. Échéance : le 22 décembre.

:::
```

Contrôlé par script. Pas de rejeu : pratique Q3 cherche un capital avec des jours à compter ; pratique Q4 oblige à choisir entre livraison et facture ; boss Q2 cherche d'abord la durée ; défi Q3 cherche un taux.
Dans l'exemple de Jasmin-Cuivré, finir l'étape 2 par : « … au taux convenu ; ils se calculent comme un intérêt simple (section suivante). »

### M2. `03-revision` Q5 : réponse donnée par l'énoncé, distracteurs en double
« Elle ne veut payer aucun agio » élimine l'escompte. « L'endosser à sa banque » est synonyme de « la remettre à l'escompte » dans le cours ; en pratique, on endosse aussi pour un simple encaissement, donc l'option se défend. « La faire accepter une seconde fois » est absurde.
De plus, aucune question ne teste le cœur de « À retenir » : quel moyen pour l'investissement, lequel pour l'exploitation. Remplacer (clé **a**) :

```json
{
  "prompt": "La poterie Argile-Rubis prépare quatre paiements et choisit un moyen pour chacun. Lequel est mal financé ?",
  "options": [
    {
      "id": "a",
      "text": "Un grand four neuf, par une facilité de caisse"
    },
    {
      "id": "b",
      "text": "Un stock d'argile, par un crédit fournisseurs"
    },
    {
      "id": "c",
      "text": "Les salaires du mois, par l'escompte d'une traite"
    },
    {
      "id": "d",
      "text": "Un nouveau hangar, par un apport en numéraire"
    }
  ],
  "correctOption": "a",
  "explanation": "Un four sert des années : c'est un investissement. La facilité de caisse ne couvre qu'un besoin de courte durée. Le stock et les salaires sont de l'exploitation : crédit fournisseurs et escompte conviennent. L'apport en numéraire est une ressource stable, adaptée au hangar.",
  "difficulty": 2
}
```

Longueurs : 46, 45, 49, 45, la clé n'est pas la plus longue. Le cas retiré (encaissement ou escompte) revient dans M4.

### M3. `02-boss` Q6 : rejeu du cours, et un indice qui contredit le tableau
- Dans les bornes : l'activité n° 7 parle bien de fractions et d'intérêt sur le capital restant, et rien n'est calculé.
- Mais « 10 ans = long terme » rejoue le `::: verifie` (12 ans), et « les intérêts baissent » rejoue l'étape 3 d'Olive-d'Argent. Les options a et b s'excluent : ce n'est pas de la difficulté 3.
- « Trois banques prêteuses » est, dans le tableau du cours, la marque du **moyen** terme : l'élève a un argument pour la mauvaise réponse.

Remplacer (clés **b, e**) :

```json
{
  "type": "multi",
  "prompt": "La distillerie Néroli-Ardent compare deux prêts de 60 000 D sur 6 ans, à 8 % l'an. Les intérêts de l'année sont payés à la fin de chaque année.\n• Prêt X : 10 000 D de capital rendus à la fin de chaque année.\n• Prêt Y : tout le capital rendu à la fin de la sixième année.\nCoche les phrases justes.",
  "options": [
    {
      "id": "a",
      "text": "Seul le prêt X est un crédit à moyen terme"
    },
    {
      "id": "b",
      "text": "Les intérêts de la première année sont égaux pour X et Y"
    },
    {
      "id": "c",
      "text": "Avec X, le versement de la première année est de 10 000 D en tout"
    },
    {
      "id": "d",
      "text": "Avec Y, l'entreprise ne doit plus que 10 000 D de capital au début de la sixième année"
    },
    {
      "id": "e",
      "text": "Les intérêts de la sixième année sont plus élevés pour Y que pour X"
    }
  ],
  "answerKey": {
    "correct": [
      "b",
      "e"
    ]
  },
  "explanation": "Les deux prêts durent 6 ans : moyen terme. La première année, l'entreprise doit 60 000 D dans les deux cas : mêmes intérêts, qui s'ajoutent aux 10 000 D de X. La sixième année, elle ne doit plus que 10 000 D avec X, mais encore 60 000 D avec Y.",
  "difficulty": 3
}
```

Ni tableau d'amortissement, ni coût total : on reste dans les deux modes de remboursement de l'activité n° 7. Le Bac 20 et 22 chiffre ces emprunts ; ici, aucun montant d'intérêt n'est demandé.

### M4. `04-defi` Q6 : rejeu de Fil-d'Ocre
Même histoire (un fabricant livre, tire une traite acceptée, l'escompte). « Avance la date de paiement du client » est le `::: piege` ; « la somme revient à la banque » est l'étape 4 de l'exemple. Remplacer par une lecture de documents (clés **a, d**) :

```json
{
  "type": "multi",
  "prompt": "La tannerie Cuir-Indigo a tiré deux traites de 6 000 D sur le maroquinier Sac-Ambré, qui les a acceptées. Le 4 avril, elle reçoit de sa banque deux avis de crédit datés du jour.\n• Avis 1 : traite à échéance du 3 avril, retenue 5,900 D, net 5 994,100 D.\n• Avis 2 : traite à échéance du 30 juin, retenue 127,800 D, net 5 872,200 D.\nCoche les phrases justes.",
  "options": [
    {
      "id": "a",
      "text": "La traite de l'avis 1 a été remise à l'encaissement"
    },
    {
      "id": "b",
      "text": "La traite de l'avis 2 a déjà été payée par Sac-Ambré"
    },
    {
      "id": "c",
      "text": "Le 30 juin, Sac-Ambré devra payer 5 872,200 D"
    },
    {
      "id": "d",
      "text": "La traite de l'avis 2 a été remise à l'escompte"
    },
    {
      "id": "e",
      "text": "Les 5,900 D de l'avis 1 sont l'intérêt d'une avance"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "d"
    ]
  },
  "explanation": "L'avis 1 suit l'échéance : la banque a encaissé la traite, sans rien avancer, et n'a retenu que des frais. L'avis 2 précède l'échéance de presque trois mois : la banque avance l'argent, c'est un escompte. Le 30 juin, Sac-Ambré devra la valeur nominale, 6 000 D.",
  "difficulty": 3
}
```

Montants cohérents : 5 × 1,18 = 5,900 ; 87 jours à 8 % = 116 D d'escompte, plus 10 × 1,18 = 11,800, soit 127,800 D.
Le cours doit dire que l'encaissement a un prix. Dans la définition des effets, après « (remise **à l'encaissement**) », ajouter : « ; la banque ne retient alors que des frais ».

## MINOR

- **m1. Figure 2** : « (2) accepte et renvoie » touche les cadres Fournisseur et Client. Mettre `y="82"` au lieu de `y="68"` (rendu vérifié : le texte passe sous les cadres). La figure 1 est bonne ; les flèches de la figure 2 sont celles du manuel (p. 413).
- **m2. `cours.md`, capital** : la figure 1 classe « capital augmenté » en externe, mais une des trois formes est l'inscription de bénéfices déjà gardés, donc de l'argent interne. Ajouter après « **argent nouveau** » : « C'est lui qui compte comme financement externe. »
- **m3. `cours.md`, leçons 4 et 30** : « capital » a deux sens (capital social ; somme prêtée ou placée) et « court terme » n'est pas défini.
  Dans l'emprunt : « Ici, le **capital** est la somme prêtée, à ne pas confondre avec le capital social. » Dans l'intérêt simple : « à court terme (en général, un an au plus) ».
- **m4. `cours.md`, tableau des crédits** : 7 ans figure dans les deux lignes. Le manuel l'imprime ainsi et aucune question n'en dépend. Ajouter sous le tableau : « À 7 ans juste, les deux noms se rencontrent. »
- **m5. `03-revision` Q4** : 89, 90 ou 91 jours donnent le même classement ; la date ne sert à rien (leçon 17). Option c : « 4 600 D à 6,5 % du 1er mars au 30 mai 2027 ». 90 jours donnent 74,750 D (avant 75 D) ; 91 jours donnent 75,581 D et inversent les deux derniers. L'ordre d, a, c, b reste juste.
  Explication : remplacer « 70 D pour les 4 000 D » par « 74,750 D pour les 4 600 D ».
- **m6. `01-pratique` Q5, option a** : rejeu du `::: verifie` de la papeterie. Mettre : « Elle accepte une traite à 60 jours de son marchand, pour des rubans reçus ». Clés a, c inchangées.
- **m7. `03-revision` Q3, option c** : « Capital inchangé » contredit l'énoncé. Mettre : « Capital en hausse, capitaux propres inchangés, caisse en hausse ». La clé d n'est plus la seule avec « capitaux propres inchangés ».
- **m8. `03-revision` Q2, option a** : « une traite payée avant son échéance » ne dit pas par qui. Mettre : « Une banque retient une somme sur une traite qu'elle paie avant l'échéance ».
- **m9. `resume.md`** : les relations inverses, testées quatre fois, manquent. Fin de la puce « Intérêt simple » : « Inverses : C = I × 36 000 ÷ (t × n) ; t = I × 36 000 ÷ (C × n) ; n = I × 36 000 ÷ (C × t) ; 1 200 avec des mois. »
- **m10. `quiz` Q5 et `02-boss` Q1** : même piège (un prêt compté dans les encaissements). Le boss y ajoute les dividendes et une erreur à corriger : acceptable. Ne pas ajouter une troisième question de ce type.

## Après correction

Refaire `extraire.py --mesure`, `content:qa:strict` et le rendu de la figure 2. Les 3 questions remplacées gardent 8 QCM et la même répartition des clés.
Je les ai relues contre le cours et les voisins, mais elles n'ont pas été passées dans les gates (chapitre non modifié).

---

## Contre-audit (2026-12-27, second auditeur, contexte vierge)

**Verdict : NON LIVRABLE en l'état, pour une seule question ; LIVRABLE dès que C1 est posé.** 0 BLOCKER, 1 MAJOR, 3 MINOR.

### Vérifié

- **30 clés sur 30** retrouvées avant lecture des clés, calculs et dates refaits par script. Aucune seconde réponse défendable.
- **Corrections du premier audit** : M1 à M4 et m1 à m9 sont dans le chapitre (m4 avec une autre phrase, juste) ; m10 ne demandait rien.
- **Exemples neufs** : 50 × 1 200 ÷ (6 × 4) = 2 500 D ; 8 octobre + 75 jours = 22 décembre. Justes. Le second crée le rejeu C1.
- **Révision Q5** : une seule réponse ; le cours relie bien salaires et achats à l'exploitation, et l'apport en numéraire à une ressource stable.
- **Boss Q6** : intérêts de X : 4 800 D la première année, 800 D la sixième ; de Y : 4 800 D chaque année. L'option d de l'auteur est fausse sans ambiguïté, et c'est une vraie erreur d'élève : elle applique à Y la baisse vue chez Olive-d'Argent.
- **Défi Q6** : une seule lecture. Avis 1 : 5 × 1,18 = 5,900 D, après l'échéance. Avis 2 : 87 jours avant l'échéance.
- **Figure 2** rendue en image : aucun texte ne touche un cadre ni une flèche, sens conformes au manuel (p. 413). Figure 1 bonne.
- **Doublons** : rien d'identique ni de simplement rechiffré avec les chapitres 28 et 29, ni avec le Bac 20, 22 et 24.
- **Quiz Q6** est une application directe de la formule en mois. La ligne « Contrôle » de l'exemple neuf en montre le calcul, mais l'inconnue de l'exemple est le capital : gardé, une question de difficulté 1 peut appliquer une formule.

### C1. MAJOR : `01-pratique` Q4 rejoue l'exemple neuf « Trouver une date d'échéance »

Même inconnue, mêmes étapes (jours restants du mois, mois entier, reste). Le premier audit comptait sur le choix entre livraison et facture, mais l'énoncé donne la réponse : « 60 jours à compter de la livraison ». On garde l'exemple, dont boss Q2 a besoin, et on remplace la question (clé **d**, inchangée) :

```json
{
  "prompt": "La quincaillerie Clou-Vermillon n'aura l'argent pour payer que le 5 juillet 2027. Quatre fournisseurs lui proposent les mêmes outils ; chaque délai court à compter de la livraison. Le jour de la livraison n'est pas compté et chaque mois a sa durée réelle. Quelle offre pourra-t-elle payer sans retard ?",
  "options": [
    {
      "id": "a",
      "text": "Livraison le 3 mai, délai de 60 jours"
    },
    {
      "id": "b",
      "text": "Livraison le 20 avril, délai de 75 jours",
      "misconceptionTag": "gestion.financement.duree-mal-comptee"
    },
    {
      "id": "c",
      "text": "Livraison le 4 juin, délai de 30 jours"
    },
    {
      "id": "d",
      "text": "Livraison le 6 mai, délai de 60 jours"
    }
  ],
  "correctOption": "d",
  "explanation": "L'échéance doit tomber le 5 juillet ou après. Livraison le 6 mai : 25 jours en mai, 30 en juin, il en reste 5 : le 5 juillet, juste à temps. Les autres échéances tombent trop tôt : le 2 juillet pour le 3 mai, le 4 juillet pour le 20 avril et pour le 4 juin. Ni le délai le plus long ni la livraison la plus tardive ne suffit.",
  "difficulty": 2
}
```

Contrôlé par script : échéances 2, 4, 4 et 5 juillet. Des mois de 30 jours font passer l'offre b au 5 juillet : son étiquette est juste. Le délai le plus long (b) et la livraison la plus tardive (c) sont faux. La clé n'est ni la plus longue ni la seule plus courte (a a la même longueur).
Ce qui change par rapport à l'exemple : une date limite à respecter et une offre à choisir. Boss Q2 cherche d'abord une durée à partir d'un intérêt : pas de doublon.

### C2. MINOR : `02-boss` Q3, la période du taux n'est pas dite

« taux 8 % », pour des offres de 1 à 3 mois, peut se lire comme un taux pour la durée. Dans les quatre puces, écrire « taux annuel » :

- `• Banque Est : 7 % du chiffre d'affaires mensuel, 3 mois, permanent, taux annuel 8 % ;`
- `• Banque Ouest : 15 000 D, 1 mois, occasionnel, taux annuel 7 % ;`
- `• Banque Sud : 9 % du chiffre d'affaires mensuel, 2 mois, permanent, taux annuel 8 % ;`
- `• Banque Nord : 12 500 D, 3 mois, occasionnel, taux annuel 6 %.`

Clé (180) et explication inchangées.

### C3. MINOR : `02-boss` Q4, étiquette de l'option d

Aucun agio mal composé ne mène à l'effet de 6 000 D plutôt qu'aux autres ; on le choisit en négligeant les 90 jours. Retirer `misconceptionTag` de l'option **d** ; garder celle de l'option a (agio non retiré).

### C4. MINOR : `resume.md`, deux points testés manquent

Le résumé ne dit pas quels moyens financent l'exploitation (révision Q5), ni ce qu'est l'encaissement (révision Q2, défi Q6).

- Ajouter avant la puce « Crédit fournisseurs » : `- **Exploitation (achats, salaires, loyers)** : crédit fournisseurs, escompte commercial, concours bancaires.`
- Remplacer la puce « Escompte commercial » par : `- **Escompte commercial** : vendre l'effet à la banque avant l'échéance ; elle avance l'argent contre un intérêt. Remise **à l'encaissement** : la banque encaisse l'effet à l'échéance et ne retient que des frais.`

Ces textes n'ont pas été passés dans les gates (chapitre non modifié).
