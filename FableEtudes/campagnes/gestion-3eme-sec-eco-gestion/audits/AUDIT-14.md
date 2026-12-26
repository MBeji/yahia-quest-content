# AUDIT-14 : `14-controle-de-la-production`

2026-12-26, auditeur en contexte vierge. 30 questions résolues avant lecture des clés, calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 6 MAJOR, 10 MINOR.**
Verdict : **à corriger**, puis livrable.

Mesures : 13 QCM, 12 `numeric`, 3 `multi`, 2 `matching`. Clé la plus longue 0/13 ; la plus courte 3/13 ; positions a 3, b 3, c 4, d 3.
`content:check` passe ; `qa:strict` ne sort que des étiquettes « not declared » (fusion à venir) et un « not echoed » (défi Q4, faux
positif connu) ; `figures:check` ne signale rien.

## Points demandés

- **Écart = réel − prévu** : rappelé dans chaque question où l'élève calcule ou lit un écart ; signes et sens tous justes pour les coûts et
  les temps. Aucune question ne demande l'écart d'une quantité produite, mais le cours ne dit pas que le sens s'y inverse (m1).
- **Coût de production et coût de revient** : juste dans le chapitre, mais le chapitre 13 met emballages et publicité DANS le coût de
  production, sans que ce chapitre prévienne l'élève (M1).
- **Définitions d'usage** : temps standard, temps alloué, fichiers : justes, non attribuées au manuel. Cercle de qualité : trop court (m2).
- **Questions chiffrées** : 12 `numeric` et non 13 ; toutes justes, unité présente, l'erreur visée ne redonne jamais la clé (boss Q1 avec
  200 tabliers donne − 326, pas + 134).
- **Rejeux du cours** : M3, M4, M5, M6. Acceptés, car il y a plus que des nombres changés : boss Q1 (commande réduite), boss Q2
  (compensation), boss Q5 (tri par origine), défi Q6 (erreurs à trouver dans un rapport).
- **Décomposition des écarts (Bac)** : absente du cours et des questions ; prix et quantité ne servent qu'à chercher la cause.
- **Tableau Markdown dans un énoncé** : aucun.
- **Figures** : les 2 rendues et regardées. Flèches justes, rien ne se superpose ni ne touche un bord, légendes conformes au tracé.
- **Doublons** : chapitres 10 à 13, aucun. Terminale, aucun identique ; un décor trop proche (m5).

## MAJOR

**M1. `cours.md`, notion 8 : contredit le chapitre 13 sans prévenir.** Le chapitre 13 écrit « Le coût de production d'un bien se compose de
deux parties », avec les emballages en coûts variables et la publicité en coûts fixes. Ici l'emballage et la distribution sont hors du coût
de production. Remplacer « Ici, l'emballage est compté après la production ; un énoncé doit dire où le ranger. » par :
« Dans le chapitre sur les processus, on réunissait toutes les dépenses, emballage et publicité compris, pour comparer des quantités. Ici, on
sépare : l'emballage et la distribution s'ajoutent **après** la production. Selon l'entreprise, l'emballage peut être rangé autrement :
l'énoncé le précise. »

**M2. `cours.md`, notion 4, `::: retenir` : règle en absolu, contredite par la définition et par le défi Q2.** « Grande série ou essai
destructif : on échantillonne », alors que la définition dit le 100 % « facile avec des tests non destructifs » et que le défi Q2 mesure
5 000 pièces à 100 %. Remplacer par : « Essai destructif : on échantillonne presque toujours. Essai non destructif : le 100 % est possible,
surtout si la production est limitée ; en grande série, on échantillonne souvent pour gagner du temps. »

**M3. `quiz` Q3 : rejoue l'exemple des allumettes** (brûler le produit) ; hauteur, masse et couleur sont les trois lignes du tableau du
cours. Remplacer, QCM, d2 : « Un atelier doit livrer 400 casques de vélo et ne peut en perdre aucun. Quelle vérification peut-il faire sur
tous les casques ? »
- a « Chercher la force du choc qui fend la coque » (`destructif-mal-reconnu`)
- b « Couper la mousse pour mesurer son épaisseur » (`destructif-mal-reconnu`)
- c « Tirer sur la sangle jusqu'à ce qu'elle cède » (`destructif-mal-reconnu`)
- d « Fermer et rouvrir l'attache sous le menton » (clé)

Explication : « Fermer puis rouvrir l'attache laisse le casque intact. Fendre la coque ou rompre la sangle le détruit. Couper la mousse
aussi, même si c'est pour prendre une mesure : c'est l'essai qui compte. »

**M4. `01-pratique` Q4 et `03-revision` Q6 : rejouent l'exemple Ksouri et son piège** (mêmes charges additionnées dans le même ordre,
distribution à écarter).

Pratique Q4, QCM, d1 : « Un bol a un coût de production de 4 D et un coût de revient de 4,700 D. Un atelier fabrique et vend 500 bols.
Combien dépense-t-il en tout pour les conditionner et les distribuer ? »
- a « 2 350 D » (`cout-revient-confondu`) ; b « 2 000 D » (`cout-revient-confondu`) ; c « 350 D » (clé) ; d « 4 350 D »

Explication : « Le coût de revient ajoute au coût de production le conditionnement et la distribution : 4,700 − 4 = 0,700 D par bol. Pour
500 bols : 350 D. »

Révision Q6, `multi`, d2 : « Une entreprise compte l'emballage après la production. Elle étudie cinq changements, un à la fois. Coche ceux
qui diminuent le coût de revient d'un article sans changer son coût de production. »
- a « Un transporteur moins cher pour livrer les clients »
- b « Une matière première achetée à un prix plus bas »
- c « Un prix de vente HTVA augmenté de 0,500 D »
- d « Un temps de travail plus court pour les ouvriers »
- e « Un carton d'emballage plus simple et moins cher »

Clés a, e. Explication : « Le transport au client et l'emballage s'ajoutent après la production : ils ne touchent que le coût de revient. La
matière et le travail des ouvriers changent les deux coûts. Le prix de vente change le résultat, pas les coûts. »

**M5. `01-pratique` Q6 : l'énoncé recopie la définition.** « Opération par opération » est mot pour mot la description du fichier des tâches.
Remplacer par une question sur le moment du contrôle, enseigné et jamais testé. QCM, d1 : « Une faïencerie contrôle seulement ses assiettes
finies. Elle en rejette 90 par semaine, presque toutes à cause de bulles déjà présentes dans la pâte à son arrivée. Quel changement réduira
le plus ces rejets ? »
- a « Contrôler deux fois les assiettes finies »
- b « Examiner la pâte avant de former les assiettes » (clé)
- c « Vérifier un échantillon des assiettes finies »
- d « Réparer plus vite les assiettes à la sortie du four »

Explication : « Le défaut existe avant la fabrication : c'est là qu'il faut le voir. Contrôler les assiettes finies le constate trop tard,
quand la matière et le travail sont déjà dépensés. »

**M6. `04-defi` Q5 : trop donné, et doublon.** Le dossier « prix plus élevé → renégocier le prix ou changer de fournisseur » est la révision
Q5 avec sa réponse ; « machine arrêtée → entretien régulier des machines » est l'exemple de la laiterie ; les mots se répètent de gauche à
droite (prix, ouvriers, machine). Remplacer, `matching`, d3 : « Pour chacune de quatre commandes, on avait prévu 100 m de tissu à 10 D le
mètre et 50 h de travail à 6 D l'heure. Un seul élément a changé dans chaque commande. Associe chaque relevé à la cause possible. »
- l1 « Tissu : 1 120 D pour 100 m » → « Un fournisseur plus cher »
- l2 « Tissu : 1 120 D pour 112 m » → « Des chutes trop nombreuses à la coupe »
- l3 « Travail : 336 D pour 56 h » → « Des couseuses ralenties par des pannes »
- l4 « Travail : 336 D pour 50 h » → « Des heures payées à un taux majoré »

Mélanger la colonne de droite. Explication : « Les montants sont égaux deux à deux : il faut regarder la quantité. 100 m et 50 h sont
conformes : c'est le prix du mètre (11,200 D) ou de l'heure (6,720 D) qui a monté. 112 m et 56 h dépassent la prévision, aux prix prévus. »

## MINOR

1. **`cours.md`, notion 5** : après « un écart négatif est **favorable** », ajouter : « Pour une quantité produite, le sens s'inverse : avoir
   fabriqué moins que prévu donne un écart négatif, défavorable. » Le `verifie` de la notion 1 évoque justement ce cas.
2. **`cours.md`, notion 7** : cercle de qualité. Écrire « (au sens usuel, un petit groupe d'opérateurs qui se réunit régulièrement pour
   étudier les problèmes de qualité et proposer des solutions) ».
3. **`cours.md`, notion 5** : gamme définie plus étroitement qu'au chapitre 11 (matières, mode opératoire, temps, contrôles). Écrire « La
   **gamme de fabrication** indique notamment les opérations, dans l'ordre, avec leurs temps. »
4. **`cours.md`, notion 2, `verifie`** : la question contient sa réponse (« avant toute coupe »). Écrire « Un atelier contrôle le tissu à sa
   réception. Ce contrôle a-t-il lieu avant, pendant ou après la fabrication ? »
5. **`02-boss` Q3** : même décor que la terminale, ch. 11, révision Q5 (savonnerie, 3 kg d'huile par lot). L'inconnue diffère, mais changer
   le décor : biscuiterie, 60 cartons, 3 kg de beurre par carton, « prix réel du kg de beurre ». Mêmes nombres, même clé.
6. **`03-revision` Q4** : trop proche de l'activité 7 du manuel (fraisage, facteur 10), et « fraisage » n'est pas défini. Écrire « au poste de
   perçage » et « 1,2 h par pièce au lieu de 0,2 h » ; clé : 150 × 1 = **150 h** (180 h affichées, 30 h correctes) ; adapter
   l'explication.
7. **`01-pratique` Q3, option b** « + 1 h, favorable » : éliminée par l'énoncé (« positif : défavorable »). Mettre « + 5 h, défavorable »
   (les deux différences additionnées sans leur signe) et retirer l'étiquette `sens-de-l-ecart`.
8. **`quiz` Q2** : les unités (« en cl », « en mm ») et le verbe « Relever » désignent les clés ; « bien présente » recopie la définition.
   Options : a « La solidité apparente de l'anse, jugée à l'œil » ; b « La contenance de la tasse » ; c « La ressemblance avec la
   teinte du modèle » ; d « Le diamètre du bord ». Clés inchangées.
9. **`02-boss` Q5** : « toile tachée à la livraison » peut se lire livraison au client. Écrire « toile déjà tachée à sa réception ».
   **`04-defi` Q4** : ajouter « sans autre charge » après « 0,600 D par article », car le cours compte aussi le conditionnement.
10. **Étiquettes** : `01-pratique` Q5, option d (piles vidées), mérite `destructif-mal-reconnu` comme l'option b ; `quiz` Q1, option d,
    mérite `ecart-favorable-sans-suite`. L'autocontrôle, enseigné, n'est testé nulle part (sans gravité : complément du manuel).

Après corrections, positions des clés QCM : a 3, b 3, c 4, d 3 ; aucune clé strictement la plus longue dans les options proposées.

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 3 retouches MINOR conseillées, aucune ne change une clé.

M1 à M6 et m1 à m10 relus dans les fichiers : tous posés, seul l'autocontrôle reste non testé (accepté). Les questions remplacées ou
réécrites sont re-résolues avant lecture des clés, et les 28 QCM, `numeric` et `multi` recomparés par script : 28 sur 28 ; les 2
`matching` vérifiés à la main. Révision Q4 donne bien 150 h. Explications et étiquettes conformes aux nouvelles options. Clé la plus
longue 0/13, la plus courte 5/13 ; positions a 3, b 3, c 4, d 3. `content:check` passe ; `qa:strict` : étiquettes à fusionner et le « not
echoed » connu (défi Q4) ; `figures:check` : rien.

Seconde lecture cherchée dans chaque énoncé réécrit : aucune ne rend une autre réponse juste. Retouches de texte :

- **R1. `cours.md`, notion 8** (ma formule de M1 était incomplète : le chapitre 13 emploie le NOM « coût de production » pour ce total, et
  il compare des processus). Remplacer la première phrase par : « Dans le chapitre sur les processus, on réunissait toutes les dépenses,
  emballage et publicité compris, sous le nom de coût de production, pour comparer des processus. »
- **R2. `03-revision` Q6, option d** : « plus court pour les ouvriers » peut se lire comme un horaire réduit (l'option reste fausse).
  Écrire : « Un temps de travail plus court par article ».
- **R3. `03-revision` Q4**, première phrase plus lisible : « Dans une entreprise, une erreur de saisie dans la gamme indique 1,2 h par pièce
  au poste de perçage, au lieu de 0,2 h. »
