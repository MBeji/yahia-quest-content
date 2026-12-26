# AUDIT-21 : `21-distribution`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; calculs refaits par script :
**30 clés sur 30 retrouvées**, mais deux questions ont une seconde réponse défendable (B1, B2). **2 BLOCKER, 11 MAJOR, 9 MINOR.**
Verdict : **à corriger**, puis livrable. Le cours est juste et fidèle ; le défaut dominant est la question qui récite ou rejoue le cours.

Mesures : 17 QCM, 5 `numeric`, 6 `multi`, 2 `ordering`. Clé la plus longue 0/17 ; la plus courte 2/17 ; positions a 4, b 4, c 4, d 5.
`content:check` : passe. `qa:strict` : étiquettes « not declared » (fusion à venir) et un « not echoed » (défi Q2, faux positif, leçon 22).
`figures:check` : rien.

## Points demandés

| Point | Constat |
| --- | --- |
| Circuit direct, court, long ; réseau | fidèles à la Synthèse et à « À retenir » |
| Canal | la source ne le définit pas ; le cours ne dit pas quand deux ventes forment deux canaux, alors que c'est testé (M9) |
| Grossiste, demi-grossiste, détaillant | la source emploie les mots sans les définir ; définitions usuelles, justes, non attribuées au manuel |
| Appareil commercial | fidèle à la Synthèse ; la question associée récite la phrase (M2) |
| Surfaces | 250 m² retenu contre la coquille « 200 » : bon choix ; aucune question ne tombe sur 250 ou 1 000 pile |
| Prix le long du circuit | **dans la source** (exercice n° 2, p. 263, et § 7 INCLUS). 7 questions, plus une phrase du défi Q3 : trop, pour un seul exercice du manuel. Le défi en porte 3 sur 6. Ramener à 6 au plus (M7) |
| Base des taux | dite partout, sauf défi Q3 d (B1) |
| HT ou TTC | dit nulle part (M10) |
| Pratique Q3, Q4 ; révision Q3, Q5 ; défi Q3, Q4 | les six sont à reprendre (M1, M2, M3, M4, B1, M5) |
| Tableau Markdown dans un énoncé | aucun |
| Marque réelle | aucune reconnue avec certitude ; un nom trop proche d'une vraie enseigne (m1) |
| Figure | rendue et regardée : juste, rien de superposé ni de coupé, aucune clé révélée ; détail en m2 |
| Doublons | aucun énoncé identique avec 17 à 20 ni avec la terminale ; voisinage du chapitre 18 en M5 et m9 |

## BLOCKER

**B1. `04-defi` Q3 : la phrase d a deux réponses.** « Un détaillant vend 12 D avec 20 % de marge : son prix d'achat est 12 moins 20 % » ne dit pas la base. Sur le prix
d'achat, elle est fausse (10 D). Sur le prix de vente, elle est vraie (9,600 D), et le cours prévient justement que la base peut changer. De plus, a, b et c
redonnent pratique Q6, quiz Q4 et pratique Q1. Remplacer les cinq phrases, d3, énoncé inchangé (« Coche les phrases fausses. »), clés **b, d, e** :
- a « Baisser de 6 D à 5 D un pot que nous avons acheté 4 D n'est pas une vente à perte. »
- b « Un détaillant vend 12 D, avec une marge de 20 % de son prix d'achat : il a payé 9,600 D. »
- c « Ouvrir un second canal, en gardant le premier, agrandit notre réseau. »
- d « Le choix d'un circuit nous engage peu : c'est une décision de quelques semaines. »
- e « Notre politique est la pénétration : trois points de vente bien choisis suffisent. »

Explication : « Prix d'achat du détaillant : 12 ÷ 1,20 = 10 D, et non 9,600 D. Le choix d'un circuit engage à long terme. La pénétration demande en général de
nombreux points de vente. Un pot acheté 4 D et vendu 5 D rapporte encore 1 D. »

**B2. `03-revision` Q6 : l'option b relève aussi du produit.** « Des cartons de 6 pots au lieu de 24 » change l'emballage, que le chapitre 19 classe dans la politique
de produit (son exemple est un carton de 12 bouteilles). Un élève qui ne la coche pas a raison. Remplacer b :
« Livrer les épiciers deux fois par semaine au lieu d'une ». Clés **b, e** inchangées. Explication, première phrase :
« Livrer plus souvent et réserver du stock mettent les pots à disposition au moment et en quantité voulus : c'est la distribution. »

## MAJOR

**M1. `01-pratique` Q3 : récite la définition du demi-grossiste** (« achète au grossiste et revend à des détaillants »). Remplacer, d2, clé **a** :
« Dans un circuit de savon, Amel vend à Badr, Chiheb vend à Dalel, Dalel vend à Amel et Badr vend aux familles. Chiheb fabrique le savon. Qui est le
demi-grossiste ? » a « Amel » ; b « Badr » ; c « Chiheb » ; d « Dalel ».
Explication : « La chaîne est : Chiheb (producteur) → Dalel (grossiste) → Amel (demi-grossiste) → Badr (détaillant) → familles. Amel achète au grossiste et
revend au détaillant. »

**M2. `01-pratique` Q4 : l'énoncé recopie la phrase du cours** (« formes d'entreprises commerciales ») et ne demande que le mot. Remplacer, d2, clé **d** :
« Quelle phrase emploie correctement l'expression « appareil commercial » ? »
- a « L'appareil commercial d'une laiterie réunit les canaux où passe son lait »
- b « L'appareil commercial d'une épicerie réunit les articles qu'elle propose »
- c « L'appareil commercial d'une usine réunit ses vendeurs et ses camions »
- d « L'appareil commercial d'une ville réunit ses épiceries et ses grossistes »

Explication : « L'appareil commercial est constitué des différentes formes d'entreprises commerciales. Les canaux d'une laiterie forment son réseau ; les articles
d'une épicerie forment son assortiment. » Aucune étiquette.

**M3. `03-revision` Q3 : se trouve sans le cours.** Trois options servent des familles, une seule « fournit les épiciers ». Remplacer, d2, clé **b** :
« Un hypermarché de Gabès achète des conserves à l'usine et les vend aux familles. Il se met aussi à en fournir à trente épiceries, qui les revendent. Pour les
conserves vendues par ces épiceries, quel est le rôle de l'hypermarché, et quel est le circuit ? »
- a « Il est détaillant ; circuit court »
- b « Il est grossiste ; circuit long »
- c « Il est grossiste ; circuit court »
- d « Il est détaillant ; circuit long »

Explication : « Sur ce chemin, l'hypermarché achète à l'usine et revend à des commerçants : il joue le rôle d'un grossiste. Avec l'épicerie, cela fait deux
intermédiaires : circuit long. » Étiquette `intermediaires-mal-comptes` sur c seulement.

**M4. `03-revision` Q5 : l'énoncé donne la réponse, et le défi Q5 reprend le cas.** « Dans tout le pays » appelle « présente partout » ; deux employés et une camionnette
pour tout le pays, c'est déjà le pain de mie du défi Q5. Remplacer, d2, clé **c** (teste les atouts et limites des circuits, peu interrogés) :
« Un fabricant de chaises écrit, un an après avoir changé de circuit : « Je n'ai plus que trois clients à livrer et on trouve mes chaises jusqu'à Tataouine. Mais
j'ignore à quel prix elles sont vendues, et les plaintes des acheteurs ne me parviennent plus. » Quel changement a-t-il fait ? »
- a « Du circuit long au circuit court »
- b « Du circuit court au circuit direct »
- c « Du circuit direct au circuit long »
- d « Du circuit long au circuit direct »

Explication : « Peu de clients à livrer, une large couverture, mais un prix final et un service moins maîtrisés : c'est le circuit long. Avant, il connaissait les
prix et entendait les acheteurs : il leur vendait directement. » Aucune étiquette.

**M5. `04-defi` Q4 : rejoue l'exemple des bijoux de Meriem** (cher, clients aisés, conseil, donc quelques magasins choisis), ressemble au défi Q6 du chapitre 18 (écrémage et
boutiques spécialisées), et la clé répète « ces villes ». Remplacer, d3, clé **c** :
« Une usine du Kef fabrique des chaudières. Ses acheteurs sont 60 hôtels de Sousse et de Hammamet, qui s'en servent eux-mêmes. Un technicien règle chaque appareil
sur place ; l'usine en emploie huit, qui savent aussi vendre. Ses rivaux passent par des grossistes. Quel choix est le mieux justifié ? »
- a « Le circuit long, car ses rivaux l'emploient déjà »
- b « Le circuit court, car les hôtels sont des détaillants »
- c « Le circuit direct, car ses acheteurs sont peu nombreux »
- d « Le circuit long, car ses acheteurs sont loin de l'usine »

Explication : « Soixante acheteurs regroupés dans deux villes, un réglage technique et huit techniciens qui savent vendre : l'usine peut traiter seule. Les hôtels se
servent des chaudières, ils ne les revendent pas. L'exemple des rivaux ne suffit pas. »
Étiquettes : `choix-sur-un-seul-critere` sur a et d, `intermediaires-mal-comptes` sur b.

**M6. `quiz` Q6 : rejoue l'exemple des briques** (deux multiplications, puis une différence). Garder la cascade et changer l'inconnue, d2, clé **d** :
« Un grossiste ajoute 20 % à son prix d'achat, puis le détaillant ajoute 25 % au sien. De quel pourcentage le prix payé par le client dépasse-t-il le prix du
producteur ? » a « 45 % » (étiquette `taux-additionnes`) ; b « 25 % » ; c « 22,5 % » ; d « 50 % ».
Explication : « 1,20 × 1,25 = 1,50 : le prix final est 1,5 fois celui du producteur, soit 50 % de plus. Le second taux porte sur un prix déjà augmenté. »

**M7. `04-defi` Q6 : l'erreur attendue donne le bon ordre (leçon 21), et c'est le septième calcul de prix.** Il suffit de classer les sommes des taux, 10, 15, 20 et 45, sans
rien calculer. Remplacer par un `multi`, d3, clés **b, c, e** :
« Le réseau d'une laiterie a trois canaux : sa boutique, qui sert les familles ; un magasin de 900 m² qu'elle fournit ; un grossiste qui fournit des épiciers du Nord et
du Sud. Trois changements ont lieu : la boutique ferme ; le magasin passe à 1 200 m² ; au Sud seulement, un demi-grossiste s'ajoute entre le grossiste et les
épiciers. Coche les phrases exactes. »
- a « Le réseau garde un circuit direct »
- b « Le réseau compte toujours trois canaux »
- c « Tout le lait passe désormais par au moins un intermédiaire »
- d « La vente au Sud passe d'un circuit court à un circuit long »
- e « Le magasin fourni par la laiterie change de catégorie de surface »

Explication : « Un canal disparaît, la boutique, et un autre naît, avec demi-grossiste au Sud : il en reste trois, tous avec intermédiaire. Au Sud, le circuit était déjà
long (grossiste et épicier). De 900 à 1 200 m², le magasin passe de moyenne à grande surface. »
Suppose la phrase ajoutée en M9.

**M8. `03-revision` Q1 : rejoue les étapes 1 et 5 de l'exemple des briques** (diviser le lot, puis marge ÷ prix d'achat). Remplacer, `numeric`, d2, unité %, clé **25** inchangée :
« Un détaillant de Tozeur achète 10 lampes à 16 D l'une. Deux se cassent ; il vend les huit autres 25 D l'une. Quelle marge réalise-t-il sur le lot, en % du prix
d'achat du lot ? On ne tient pas compte de la TVA. »
Explication : « Achat du lot : 10 × 16 = 160 D. Ventes : 8 × 25 = 200 D. Marge : 200 − 160 = 40 D. Taux : 40 ÷ 160 = 0,25, soit 25 %. Les lampes cassées ont été
payées : elles comptent dans l'achat. »

**M9. `01-pratique` Q6 : le critère n'est pas enseigné.** Le cours définit le canal comme « un chemin suivi par le produit » : un grossiste du nord et un grossiste du sud
sont alors deux chemins, et b devient défendable. La règle n'apparaît que dans l'explication. Garder la question et ajouter à `cours.md`, définition des canaux,
après « On parle aussi de **circuit**, en précisant sa longueur. » :
« Deux ventes suivent le **même canal** quand elles passent par les mêmes sortes d'intermédiaires, dans le même ordre : vendre à dix épiciers, même dans dix villes, ne
fait qu'un canal. » Reprendre la phrase dans `resume.md`, sous « Canaux, circuits, réseau ».

**M10. Aucun énoncé de prix ne dit HT ou TTC**, alors que le chapitre 18 vient d'apprendre la différence et que le client paie un prix TTC. La source n'a pas de TVA.
Ajouter « On ne tient pas compte de la TVA. » à la fin du boss Q1, du boss Q3, du défi Q1 et du défi Q2 (déjà posé en M8 ; inutile en M6, où aucun
prix n'est donné). `cours.md`, introduction, après « Les montants sont en dinars (D) » : « et l'on ne tient pas compte de la TVA ».

**M11. `01-pratique` Q2 : rejoue l'exemple « Trois magasins à classer »**, et c'est la même lecture des seuils que le quiz Q4. Remplacer, `numeric`, d1, unité m², clé **65** :
« Un commerçant de Kairouan agrandit son magasin de 185 m². Il veut qu'il reste une petite surface. Combien de m² peut-il ajouter au plus ? »
Explication : « Une petite surface va jusqu'à 250 m². 250 − 185 = 65 m². »

## MINOR

- **m1. `cours.md`, magasins : « Zitounette »** est proche d'enseignes tunisiennes réelles en « Zitouna ». Écrire « une marque de biscuits vend dans… ».
- **m2. Figure** : les cases disent « Client », la légende « consommateur ». Écrire « le client » dans la légende. Le titre « Long » est serré entre deux rangées : descendre la
  troisième rangée de 10 et porter le `viewBox` à 190.
- **m3. `02-boss` Q3 : étiquettes mal posées** (leçon 7). Prendre le prix de vente comme base donne 20 % et 16,7 % : encore le grossiste. L'erreur ne mène ni à b ni à d : retirer
  `base-du-taux-confondue`. Sur c, `taux-montant-confondus` parle d'une « progression » : la retirer aussi.
- **m4. `02-boss` Q2 et `03-revision` Q2 partent de la même chaîne** et retirent un seul commerçant. Boss Q2, option d :
  « Vendre par téléphone au client final, sans plus passer par aucun commerçant ». Clés b, d inchangées. Explication, début : « Vendre elle-même aux
  détaillants retire deux intermédiaires ; vendre au client final les retire tous. »
- **m5. `04-defi` Q2 : l'unité et le payeur des frais sont implicites.** Écrire « Une bouteille de sirop doit coûter 12 D au consommateur ; elle coûte 7 D à produire. Le
  producteur paie les frais de distribution. »
- **m6. `resume.md` et le `::: retenir` des magasins : « de 250 à 1 000 m² »** classe 250 m² deux fois. Écrire « au-delà de 250 et jusqu'à 1 000 m² ».
- **m7. `resume.md` : il manque** les rôles des trois intermédiaires et les atouts et limites des circuits, testés (M1, M3, M4).
- **m8. `02-boss` Q6 : l'option « Aucun des trois » n'attire personne**, puisqu'un projet respecte les deux conditions. La remplacer par « Le direct et le long réunis ».
- **m9. `02-boss` Q1 : la double remontée est celle de l'exemple et du boss Q2 du chapitre 18.** Le carton et le coût ajoutent deux étapes : acceptable, ne pas en ajouter d'autre.

## Après correction

16 QCM (positions a 5, b 3, c 4, d 4), 6 `numeric`, 7 `multi`, 1 `ordering`. Prix le long du circuit : 6 questions, plus une phrase du défi Q3.
Longueurs des options proposées et nouvelles clés chiffrées (50 ; 25 ; 65 ; 10) vérifiées par script : aucune clé proposée n'est strictement la plus longue.
Relancer `extraire.py 21-distribution --mesure` et `content:check`. Ces textes sont de l'auditeur : les faire relire par un œil neuf.

## Contre-audit

2026-12-26, second auditeur, contexte vierge, chapitre relu après correction. **Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 2 MINOR facultatifs.

- **Résolution à l'aveugle** : 30 clés sur 30 retrouvées, calculs refaits par script (50 % ; 65 ; 6 ; 37,5 ; 25 ; 20 ; 1 200 ; 25 % contre 20 % ; 10 D).
- **Seconde lecture** : chaque distracteur défendu, aucun ne tient. Contrôlés de près : défi Q3 a (vendu 5 D, acheté 4 D : pas de perte), défi Q6 c (magasin, Nord, Sud :
  trois canaux selon la règle du cours), révision Q5 (une seule option mène au circuit long), boss Q6 (un seul projet tient le délai et la zone).
- **Sans le cours** : seul le quiz Q2 se resserre trop vite (c1).
- **Cours et résumé** : la règle du « même canal », les rôles des intermédiaires, les seuils, les atouts et limites, le taux inversé et la vente à perte sont enseignés avant
  d'être testés. Exemples et `verifie` recalculés. Aucune question ne rejoue un exemple ou un piège ; le boss Q1 prolonge la remontée de prix par deux étapes.
- **Figure** rendue et regardée : juste, lisible. **Doublons** : aucun avec les chapitres voisins de ce sujet ni avec ceux de la terminale.
- **Premier audit** : B1, B2, M1 à M11 et m1 à m9 sont traités. L'auteur s'est écarté du texte proposé en pratique Q4 c, défi Q3 d et e, défi Q6 (ordre des options) : ces versions sont
  justes.
- **Mesures** : 16 QCM, clé la plus longue 0/16, positions a 5, b 3, c 4, d 4 ; 6 `numeric`, 7 `multi`, 1 `ordering`. `content:check` passe ; `qa:strict` ne rend que les étiquettes
  non fusionnées et le faux positif « 1200 » du défi Q2.

### MINOR (facultatifs)

**c1. `quiz` Q2 : une seule option porte « circuit direct ».** « Sans aucun commerçant » suffit donc à choisir, sans avoir trouvé l'utilisateur final. Remplacer l'option d par
« L'acheteur du pain ; circuit direct » et retirer son étiquette (`intermediaires-mal-comptes` n'y mène plus). Clé a, énoncé et explication inchangés.

**c2. `cours.md`, « Choisir un circuit » : les « modes de distribution » de la Synthèse manquent** (non testés). Ajouter au début de la définition, suivi d'une ligne vide :
« Les **modes de distribution** sont les diverses possibilités dont dispose un producteur pour commercialiser son produit, selon le marché visé et le positionnement
souhaité (l'image qu'il veut donner au produit face aux concurrents). »
