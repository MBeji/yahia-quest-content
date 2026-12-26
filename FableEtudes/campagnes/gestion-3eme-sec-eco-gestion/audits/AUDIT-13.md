# AUDIT-13 : `13-processus-de-fabrication-et-couts`

2026-12-26, auditeur en contexte vierge. 30 questions résolues avant lecture des clés, calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 6 MAJOR, 9 MINOR.**
Verdict : **à corriger**, puis livrable.

Mesures : 11 QCM, 12 `numeric`, 4 `multi`, 2 `matching`, 1 `ordering`. Clé la plus longue 1/11 (9 %) ; la plus courte 4/11 ; positions
a 3, b 2, c 3, d 3. `content:check` passe ; `qa:strict` ne sort que des étiquettes « not declared » (fusion à venir) et des « not echoed »
(faux positif connu) ; `figures:check` ne signale rien.

## Points demandés

- **Formules** (coût total, coût unitaire, quantité d'égalité) : justes, conformes au complément de la fiche, non attribuées au manuel.
- **Repères de la ligne** : justes (demande grande et régulière, produit peu varié, approvisionnement sûr, entretien), annoncés « usuels ».
- **Programme du Bac** : dans le cours, rien (ni centres d'analyse, ni coûts complets, ni marge, ni résultat). Dans les questions, un cas :
  boss Q6 est un seuil de rentabilité déguisé (M4).
- **12 questions chiffrées** : clés justes, unités présentes, l'erreur visée ne redonne jamais la clé. Une a deux lectures : boss Q5 (M3) ;
  une est à préciser : boss Q3 (MINOR 1).
- **Récitation** : quiz Q1 acceptable (il faut changer de point de vue : sortie de l'un, entrée de l'autre) ; quiz Q6 acceptable (d et e se
  déduisent) ; quiz Q3 trop donné (MINOR 2) ; quiz Q4 et révision Q3 récitent (M1, M5).
- **Tableau Markdown dans un énoncé** : aucun.
- **Figures** : les 2 rendues et regardées. Flèches justes, rien ne se superpose ni ne touche un bord, légende conforme au tracé.
- **Doublons** : ch. 09, 10, 11, 12 : aucune question identique ni rechiffrée. Terminale : boss Q6 seulement (M4).

## MAJOR

**M1. `quiz` Q4 : la clé recopie la règle du cours** (« chacun peut être fabriqué selon n'importe lequel »), et le `verifie` du potier montre déjà
un produit standard hors chaîne. L'option d est contredite par l'énoncé. Remplacer, QCM, d2 : « Un fabricant de portes travaille à la
chaîne. Un hôtel lui commande 40 portes dans une teinte absente de son catalogue. Que peut-il faire ? »
- a « Accepter, après avoir évalué le coût du changement » (clé)
- b « Refuser, car une chaîne ne fabrique que du produit standard » (`processus-selon-le-produit`)
- c « Fabriquer à l'unité, car toute commande particulière l'impose » (`processus-selon-le-produit`)
- d « Accepter au coût habituel, car une chaîne change vite de produit » (`processus-discontinu-continu-confondus`)

Explication : « Un produit sur commande peut suivre n'importe quel processus, même la chaîne. Mais une chaîne change difficilement de produit : il
faut d'abord évaluer ce que coûte ce changement. »

**M2. `01-pratique` Q5 : rejoue le `verifie` et la définition.** Le cours classe déjà le fil d'une chemise, le loyer et la publicité ; l'énoncé
dit « abonnement fixe », donc nomme la réponse. Remplacer, `multi`, d1 : « Un atelier de sacs étudie cinq dépenses du mois. Coche celles qui
sont des coûts variables. »
- a « Le salaire du gardien, versé même quand l'atelier est fermé »
- b « La prime des couseuses, versée pour chaque sac terminé »
- c « Le logiciel de dessin, loué au même prix chaque mois »
- d « L'électricité des machines, 0,050 D par sac fabriqué »
- e « La colle des poignées, achetée plus cher depuis janvier »

Clés b, d, e. Explication : « La prime, l'électricité et la colle augmentent avec le nombre de sacs. Le gardien et le logiciel coûtent autant pour
peu ou beaucoup de sacs. La hausse du prix de la colle ne change rien à ce classement. »

**M3. `02-boss` Q5 : deux réponses défendables, 30 000 D et 52 000 D.** Le cours dit que l'équipement d'une chaîne est conçu pour le produit, et
celui des ateliers non : un élève peut donc racheter toutes les machines. Remplacer « Ses ateliers possèdent déjà une machine de chaque sorte. »
par « Ses ateliers possèdent déjà une machine de chaque sorte, et chacune peut être réinstallée sur une ligne. » Clé inchangée. Dans
l'explication : « Quatre machines sont réinstallées ; les racheter aurait coûté 22 000 D. Achat : 52 000 − 22 000 = 30 000 D. »

**M4. `02-boss` Q6 : seuil de rentabilité déguisé, hors programme** (⛔ de la fiche). 9 000 ÷ (25 − 10) est le calcul du Bac, `09-couts-partiels`,
pratique Q7 (36 000 ÷ (12 − 8)) : le prix devient un « coût maximal ». Remplacer, `numeric`, d3 : « Une usine fabrique 400 casques par mois.
Leur coût unitaire est de 32,500 D, dont 10 D de coût variable. Elle passe à 900 casques, sans changer le coût variable par casque, mais elle doit
louer une salle de plus à 1 800 D par mois. De combien baisse le coût unitaire, en D ? » Clé `10.5`, unité `D`. Explication : « Coûts fixes au
départ : (32,500 − 10) × 400 = 9 000 D, puis 10 800 D avec la salle. Nouveau coût unitaire : 10 800 ÷ 900 + 10 = 22 D. Baisse : 32,500 − 22 =
10,500 D. » (Salle oubliée : 12,500 D, réponse différente.)

**M5. `03-revision` Q3 : récite les repères, et l'énoncé se trompe.** Il annonce « Quatre entreprises » pour cinq options. Les bonnes réponses
redisent les repères du cours (« demande forte et stable, bien approvisionnée »), et b et d sont trop faciles à écarter. Remplacer, `multi`, d2 :
« Cinq entreprises veulent installer une chaîne de production. Coche celles à qui il manque une condition importante pour la réussir. »
- a « Une limonaderie vend beaucoup toute l'année, mais son sucre arrive avec des retards imprévisibles »
- b « Une briqueterie vend un seul modèle en masse toute l'année et extrait son argile sur place »
- c « Un lunetier vend 90 000 paires par an, en 1 500 modèles fabriqués par petites quantités »
- d « Un glacier vend un seul parfum en masse en juillet et en août, puis presque rien »
- e « Une sucrerie remplit chaque jour le même sachet pour tout le pays et reçoit son sucre chaque matin »

Clés a, c, d. Explication : « La limonaderie n'a pas d'approvisionnement sûr, le lunetier a un produit trop varié, le glacier une demande
irrégulière. La briqueterie et la sucrerie réunissent les conditions. »

**M6. `03-revision` Q5 : le tableau « coûts fixes / coûts variables » du cours redonné en `matching`** (leçon 16). Garder le type, mais cacher les
composantes. Énoncé : « Un même produit peut suivre trois processus, notés X, Y et Z. On connaît seulement leur coût total pour 100 unités, puis
pour 300 unités. Associe chacun au processus qui lui ressemble le plus. »
- l1 « X : 12 000 D pour 100 unités, 12 800 D pour 300 » avec `Continu`
- l2 « Y : 5 100 D pour 100 unités, 9 300 D pour 300 » avec `À l'unité`
- l3 « Z : 7 100 D pour 100 unités, 9 300 D pour 300 » avec `Discontinu`

Explication : « Pour 200 unités de plus, X ajoute 800 D, soit 4 D par unité ; Y ajoute 4 200 D, soit 21 D ; Z ajoute 2 200 D, soit 11 D. Coûts fixes :
11 600 D pour X, 3 000 D pour Y, 6 000 D pour Z. Le plus fort coût fixe et le plus faible coût variable : le continu. L'inverse : l'unité. »

## MINOR

1. `02-boss` Q3 : l'atelier est déjà en discontinu, ses 6 000 D peuvent sembler déjà payés. Après « Continu : 21 000 D et 10 D. », ajouter :
   « Les coûts fixes du processus retenu sont à payer pour cette commande. » Remplacer « Combien gagne-t-il » par « Combien économise-t-il ».
2. `quiz` Q3 : l'énoncé nomme l'atelier « couture » et la clé répond « machines à coudre ». Remplacer, d2 : « Une entreprise de confection affirme
   travailler en discontinu. Quel fait la contredit ? » a « Les vestes coupées attendent parfois devant la salle de repassage » ; b « Les vestes
   passent par la salle de broderie, mais pas les robes » ; c « Les robes et les vestes sont cousues dans une même salle » ; d « Chaque modèle a
   sa machine à coudre, juste après sa coupe ». Clé `d` ; étiquette `processus-discontinu-continu-confondus` sur a, b et c. Explication :
   « Des machines rangées selon les étapes de chaque modèle forment des lignes : c'est le continu. Attente, parcours variés et salle commune sont
   des signes du discontinu. »
3. `03-revision` Q1 : « ce que le marché accepte » souffle « n'est pas acceptable ». Écrire : « … livre à la date prévue les 500 tenues commandées.
   Chacune lui coûte 60 D, contre 20 D chez ses concurrents pour la même tenue. » L'option d est absurde : « Il est à revoir, car les tenues
   devaient partir plus tôt ».
4. `02-boss` Q4 : `choix-sur-une-composante` décrit c, mais pas a ni b (seuils mal lus, troisième processus oublié). La retirer de a et b.
5. `04-defi` Q3 : bonnes réponses a, b, c, toutes en tête (leçon 23). Nouvel ordre : 800 unités ; 500 unités ; 2 000 unités, 20 D ; économie de
   24 000 D ; 1 000 unités, 28 D. Clés a, c, e.
6. `04-defi` Q4 jumelle de `02-boss` Q2 (même égalité, un coût inconnu). Ajouter une étape : « … doit-elle avoir au plus pour faire économiser au
   moins 1 500 D au fabricant ? » Clé `2`. Explication : « Actuel : 18 500 D. Chaîne : 17 000 D au plus, dont 14 000 D fixes. Reste 3 000 D, soit
   3 000 ÷ 1 500 = 2 D par tente. »
7. `01-pratique` Q2 : b et d disent presque la même chose. Remplacer b par « Les postes avant le four continuent et remplissent un stock ».
8. `cours.md`, « à l'unité » : « chaque produit est un cas à part » semble exclure le potier du `verifie` suivant, qui refait le même bol. Ajouter à la
   réponse du potier : « Chaque bol est façonné à part, même si le modèle ne change pas. »
9. `cours.md`, méthode du choix, étape 3 : vraie seulement si l'un a les coûts fixes les plus bas et l'autre le coût variable le plus bas. Ajouter :
   « Si un processus a les deux plus bas, il est toujours le moins cher : il n'y a pas d'égalité à chercher. » `resume.md` : « Exact désir du
   client » devient « Répond au désir exact du client ».

## Revérification

2026-12-26, même auditeur, sur les fichiers corrigés. **Verdict : LIVRABLE.** Les 6 MAJOR et les 9 MINOR sont appliqués ; 0 BLOCKER, 0 MAJOR
restant, 2 retouches facultatives.

- **Limite** : la plupart des questions remplacées suivent les textes proposés par ce rapport. Elles ont été résolues de nouveau et recalculées par
  script, mais ce n'est pas une lecture vierge.
- **Clés** : toutes confirmées. Boss Q3 : 3 800 ; boss Q5 : 30 000 ; boss Q6 : 10,500 (12,500 si la salle est oubliée) ; révision Q5 : X 4 D et
  11 600 D, Y 21 D et 3 000 D, Z 11 D et 6 000 D ; défi Q3 : a, c, e ; défi Q4 : 2.
- **Seconde lecture** : aucune ne change une clé. Boss Q3 dit qui paie les coûts fixes, boss Q5 que les machines se réinstallent, boss Q6 que les
  autres coûts fixes ne bougent pas (ajout utile de l'auteur).
- **Seuil de rentabilité** : plus aucune trace, ni mot (« seuil », « marge », « bénéfice », « rentab ») ni calcul prix moins coût variable.
- **Écart de quiz Q4** : accepté. La clé garde un « car » comme les autres options ; sa formule est un peu floue (retouche 1).
- **Mesures** : clé la plus longue 1/11 (9 %) ; la plus courte 5/11 ; positions a 3, b 2, c 3, d 3. `content:check` passe ; `qa:strict` ne sort
  que les étiquettes « not declared » et les « not echoed » connus ; `figures:check` ne signale rien.

Retouches facultatives :
1. `quiz` Q4, option a : « Accepter, car ce changement est possible, mais il a un coût ».
2. `03-revision` Q5, après « puis pour 300 unités. », ajouter : « Pour chacun, les coûts fixes et le coût variable par unité ne changent pas. »
