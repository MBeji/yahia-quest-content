# 📦 La gestion des stocks — ni pénurie, ni excès

> 💡 « Un stock vide fait perdre des ventes. Un stock trop plein fait dormir de l'argent. »

Une entreprise achète, puis elle vend ou elle fabrique. Entre les deux, les produits attendent au stock. Il faut les recevoir et les garder, les compter et les évaluer, puis décider quand racheter. Huit notions, dans cet ordre.

Les entreprises et les chiffres de ce chapitre sont inventés pour s'entraîner. Les montants sont en dinars (D).

## 📦 Le stock et les trois volets de sa gestion

Une boîte de harissa part de l'usine, passe chez un grossiste, puis chez un épicier, avant d'arriver dans une cuisine. À chaque étape, elle attend quelque part.
Qu'appelle-t-on un stock, et quand un produit est-il « consommé » ?

::: definition
Un **stock** est une provision de produits en instance de **consommation** : marchandises, matières premières, matières consommables, produits finis, emballages, etc.

Pour le gestionnaire de stock, un produit est **consommé** dès qu'il est **sorti du stock**.
:::

La gestion des stocks a trois volets :

| Volet                  | La question posée                              | Chez l'épicier                           |
| ---------------------- | ---------------------------------------------- | ---------------------------------------- |
| gestion **matérielle** | Comment recevoir, ranger, garder, sortir ?     | ranger les boîtes à l'abri de l'humidité |
| gestion **comptable**  | Combien en reste-t-il, et pour quelle valeur ? | compter et chiffrer les boîtes restantes |
| gestion **économique** | Combien garder, et quand racheter ?            | décider de commander dix cartons         |

::: exemple La boîte de harissa, d'un stock à l'autre

1. Pour le grossiste, la boîte est consommée quand elle sort de son stock, vendue à l'épicier.
2. Pour l'épicier, elle est consommée quand il la vend, car elle quitte alors son stock.
3. Pour la famille qui l'achète, l'utilisateur final, elle n'est consommée que lorsqu'on l'utilise en cuisine.

:::

::: piege Attendre que le produit soit utilisé
« Le sac de semoule remis au cuisinier n'est pas consommé : il n'est pas ouvert. » L'erreur tente, car dans la vie courante « consommer » veut dire utiliser. Pour le gestionnaire du magasin, le sac est sorti du stock : il est consommé.
:::

::: verifie
Une fabrique de chaussures garde du cuir, de la colle, des boîtes en carton et des paires terminées. À quelle famille de stock appartient chacun ?

---

Le cuir est une matière première : il forme la chaussure. La colle est une matière consommable : elle sert à la fabrication. Les boîtes sont des emballages. Les paires terminées sont des produits finis.
:::

::: retenir
Stock : provision en attente de consommation. Trois volets : matériel, comptable, économique.
:::

## 🚚 La réception et le rangement

Un camion s'arrête devant l'entrepôt de la société Ben Youssef Surgelés avec des cartons de poisson congelé. Le magasinier ne peut pas les poser n'importe où.
Que doit-il faire entre le quai et l'étagère ?

::: definition
La **réception** consiste à contrôler la qualité, la quantité et la conformité des produits livrés, à les accepter ou à les refuser avec un motif, puis à enregistrer la livraison.

Le **rangement** consiste à chercher le lieu adéquat, à noter l'emplacement sur la fiche ou sur l'ordinateur, et à contrôler les emplacements libres restants.
:::

Ces deux opérations ouvrent la chaîne matérielle du stock.

::: figure La vie matérielle d'un produit stocké : quatre opérations qui se suivent
<svg viewBox="0 0 320 300">
<g fill="#0f6e56" opacity="0.12"><rect x="70" y="12" width="180" height="44" rx="8"/><rect x="70" y="90" width="180" height="44" rx="8"/><rect x="70" y="168" width="180" height="44" rx="8"/><rect x="70" y="246" width="180" height="44" rx="8"/></g>
<g fill="none" stroke="#0f172a" stroke-width="2"><rect x="70" y="12" width="180" height="44" rx="8"/><rect x="70" y="90" width="180" height="44" rx="8"/><rect x="70" y="168" width="180" height="44" rx="8"/><rect x="70" y="246" width="180" height="44" rx="8"/><path d="M160 56 V84 M160 134 V162 M160 212 V240"/></g>
<path d="M154 80 L160 89 L166 80 Z M154 158 L160 167 L166 158 Z M154 236 L160 245 L166 236 Z" fill="#0f172a"/>
<g fill="#0f172a" font-size="16" font-weight="700" text-anchor="middle"><text x="160" y="40">Réception</text><text x="160" y="118">Rangement</text><text x="160" y="196">Conservation</text><text x="160" y="274">Sortie du stock</text></g>
</svg>
:::

Le local de stockage change de nom selon l'entreprise :

| Entreprise                | Nom du local |
| ------------------------- | ------------ |
| industrielle              | magasin      |
| de distribution de gros   | entrepôt     |
| de distribution de détail | réserve      |

Dans le commerce, les marchandises sont aussi stockées dans la surface de vente elle-même.

L'organisation du stockage dépend de la nature des produits, des moyens financiers et des normes de sécurité. Pour retrouver vite un article, on lui donne un **code**, numérique (1220) ou alphanumérique (KL 326). C'est la **codification**.

::: figure Une aire de stockage codée : la lettre désigne l'allée, le chiffre désigne le casier
<svg viewBox="0 0 320 180">
<g fill="none" stroke="#0f172a" stroke-width="2"><rect x="70" y="30" width="200" height="40"/><rect x="70" y="120" width="200" height="40"/><path d="M120 30 V70 M170 30 V70 M220 30 V70 M120 120 V160 M170 120 V160 M220 120 V160"/></g>
<g fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle"><text x="95" y="55">A1</text><text x="145" y="55">A2</text><text x="195" y="55">A3</text><text x="245" y="55">A4</text><text x="95" y="145">B1</text><text x="145" y="145">B2</text><text x="195" y="145">B3</text><text x="245" y="145">B4</text><text x="36" y="55">Allée A</text><text x="36" y="145">Allée B</text></g>
<path d="M75 95 H265" stroke="#0f6e56" stroke-width="3" stroke-dasharray="8 6"/>
</svg>
:::

::: exemple Quarante cartons arrivent chez Ben Youssef

1. Le magasinier compte les cartons et les compare à la commande : c'est le contrôle de la quantité et de la conformité.
2. Il vérifie la température et l'état du poisson : c'est le contrôle de la qualité.
3. Il accepte les cartons sains, refuse un carton éventré en notant le motif, et enregistre la livraison.
4. Il choisit la chambre froide, car le produit est congelé, puis note l'emplacement et les places encore libres.

:::

::: piege Ranger avant de contrôler
« Mettons vite tout au froid, on comptera demain. » L'erreur tente, car le produit est fragile. Mais un carton accepté sans contrôle ne peut plus être refusé avec un motif clair. On contrôle d'abord, vite, puis on range.
:::

::: verifie
Une boutique de décoration attend 30 lampes. Le livreur en apporte 30, dont 2 ont l'abat-jour déchiré. Que fait le magasinier à la réception ?

---

La quantité est conforme, mais la qualité ne l'est pas pour 2 lampes. Il accepte 28 lampes, en refuse 2 en notant « abat-jour déchiré », puis enregistre la livraison.
:::

::: retenir
Réception : contrôler, accepter ou refuser, enregistrer. Rangement : placer, noter le lieu, suivre les places libres.
:::

## 🌡️ La conservation et la sortie

Chez un grossiste en sucre, des sacs bien rangés ont durci : le toit fuyait depuis des semaines. Ranger ne suffit pas.
Comment garder les produits en bon état, puis les faire sortir sans perdre leur trace ?

::: definition
La **conservation** demande un contrôle régulier des conditions de stockage (la chaîne du froid, par exemple) et la tenue de deux fiches :

- la **fiche casier**, qui reste en permanence dans le casier de l'article ;
- la **fiche de stock**, qui permet notamment de déclencher le réapprovisionnement.

La **sortie** demande de recevoir un ordre de sortie, de rédiger un bon de sortie et de mettre à jour les deux fiches.

:::

Un stock doit aussi être gardé et protégé : contre le vol, les intempéries, la chaleur, l'humidité, l'incendie, les rongeurs, les inondations et les déformations.

::: exemple Six caisses de sirop quittent le magasin

1. Le magasinier reçoit l'ordre de sortie : sans lui, rien ne quitte le casier.
2. Il rédige le bon de sortie, qui sert de preuve.
3. Il prend les 6 caisses et retire 6 sur la fiche casier : il y en avait 25, il en reste 19.
4. La fiche de stock enregistre la même sortie, pour savoir quand racheter.

:::

::: piege Confondre fiche casier et fiche de stock
« La fiche accrochée au casier suffit pour savoir quand racheter. » L'erreur tente, car les deux fiches suivent les quantités d'un article. Mais la fiche casier reste dans le casier. C'est la fiche de stock qui permet de déclencher le réapprovisionnement.
:::

::: verifie
Un magasin de tapis craint le vol et l'humidité. Donne une mesure pour chaque risque.

---

Contre le vol : un local fermé à clé, avec un accès réservé. Contre l'humidité : un local aéré et des tapis posés loin du sol. D'autres mesures conviennent si elles protègent bien contre le risque visé.
:::

::: retenir
Conserver, c'est surveiller et tenir les fiches. Sortir, c'est un ordre, un bon, puis les fiches à jour.
:::

## 📝 Les bons et l'inventaire

L'atelier d'une menuiserie dépose 46 chaises finies au magasin. Un mois plus tard, personne ne sait combien il en reste vraiment.
Quels papiers suivent les produits, et comment vérifier ce qu'ils disent ?

::: definition
Chaque mouvement est justifié par un document :

| Mouvement                                  | Document         | Qui le signe ou le remet             |
| ------------------------------------------ | ---------------- | ------------------------------------ |
| entrée venant d'un fournisseur             | bon de réception | établi à l'arrivée par le magasinier |
| entrée venant d'un service de l'entreprise | bon d'entrée     | magasinier et service livreur        |
| sortie vers un service de l'entreprise     | bon de sortie    | magasinier et service receveur       |
| sortie vers un client                      | bon de livraison | remis avec la marchandise            |

L'**inventaire physique** consiste à compter tous les biens présents en magasin. Il est obligatoire au moins une fois par an, en général en fin d'exercice.

:::

Au sens large, on dit aussi que toute entrée est justifiée par un bon d'entrée et toute sortie par un bon de sortie.

Chaque bon porte aussi la date, le code et la désignation de l'article.

| Bon           | Colonnes de quantité                | Celle que la fiche de stock reprend |
| ------------- | ----------------------------------- | ----------------------------------- |
| Bon d'entrée  | quantité reçue, quantité acceptée   | la quantité acceptée                |
| Bon de sortie | quantité commandée, quantité livrée | la quantité livrée                  |

::: exemple Les chaises de la menuiserie

1. L'atelier livre 46 chaises au magasin : un bon d'entrée, signé par le magasinier et l'atelier.
2. La fiche de stock indique donc 46 chaises, sans autre mouvement.
3. À l'inventaire, on en compte 43 : c'est le stock réel.
4. L'écart est de 46 − 43 = 3 chaises manquantes, qu'il faut expliquer (vol, casse, oubli d'un bon).

:::

::: piege Un bon de sortie pour un client
« La marchandise part chez le client : j'établis un bon de sortie signé par un service receveur. » L'erreur tente, car la marchandise sort bien. Mais le client n'est pas un service de l'entreprise : la sortie vers lui se fait par un bon de livraison.
:::

::: verifie
Un service de peinture remet des volets terminés au magasin. Qui signe le bon d'entrée ?

---

Le magasinier, qui reçoit, et le service de peinture, qui livre. La double signature prouve la quantité remise de l'un à l'autre.
:::

::: retenir
Un mouvement, un document. L'inventaire compare le stock compté au stock des fiches.
:::

## 📋 La fiche de stock en quantité

La quincaillerie Mejri vend du plâtre tous les jours. Le gérant veut connaître le nombre de sacs sans aller les compter.
Quel tableau le donne à tout moment ?

::: definition
La **fiche de stock** enregistre tous les mouvements d'un article. Après chaque ligne :

**Existant = existant précédent + entrée − sortie**

En fin de période : **Stock final = stock initial + entrées − sorties**.

:::

| Dates | Libellés         | Entrées | Sorties | Existants |
| ----- | ---------------- | ------- | ------- | --------- |
| 01/06 | Stock initial    |         |         | 40        |
| 06/06 | Bon de livraison |         | 15      | 25        |
| 12/06 | Bon de réception | 60      |         | 85        |
| 20/06 | Bon de livraison |         | 30      | 55        |
| 30/06 | Totaux           | 60      | 45      | 55        |

La dernière ligne se contrôle : 40 + 60 − 45 = 55 sacs.

L'entreprise commerciale suit un stock de marchandises. L'entreprise industrielle suit deux sortes de fiches : matières et produits.

::: figure Deux circuits : le commerçant tient une fiche ; l'industriel en tient une pour les matières, venues des livraisons, et une pour les produits, destinés à la vente
<svg viewBox="0 0 340 200">
<g fill="none" stroke="#0f172a" stroke-width="2"><rect x="115" y="22" width="110" height="38" rx="6"/><rect x="8" y="128" width="90" height="38" rx="6"/><rect x="127" y="128" width="86" height="38" rx="6"/><rect x="242" y="128" width="90" height="38" rx="6"/><path d="M45 41 H108 M225 41 H290 M98 147 H120 M213 147 H235"/></g>
<path d="M106 36 L115 41 L106 46 Z M290 36 L299 41 L290 46 Z M118 142 L127 147 L118 152 Z M233 142 L242 147 L233 152 Z" fill="#0f172a"/>
<g fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle"><text x="170" y="14">Commerce</text><text x="170" y="46">Marchandises</text><text x="170" y="76">fiche</text><text x="60" y="32">achats</text><text x="262" y="32">ventes</text><text x="170" y="108">Industrie</text><text x="53" y="152">Matières</text><text x="170" y="152">Atelier</text><text x="287" y="152">Produits</text><text x="53" y="186">fiche</text><text x="287" y="186">fiche</text></g>
</svg>
:::

::: exemple Retrouver une sortie effacée

Une fiche de sacs de chaux montre : stock initial 18, entrées 50, stock final 24. La quantité sortie est effacée.

1. On part de la règle : stock final = stock initial + entrées − sorties.
2. Donc 24 = 18 + 50 − sorties.
3. Les sorties valent 68 − 24 = 44 sacs, car tout ce qui a disparu est sorti.

:::

::: piege Porter la quantité annoncée
Un bon de réception indique 48 sacs reçus et 45 acceptés : on écrit 48, le premier nombre du bon. Cela tente, car 48 sacs sont bien arrivés. Mais 3 sacs repartent. La fiche porte la quantité qui entre ou sort réellement : ici 45.
:::

::: verifie
Un magasin de vis commence avec 500 boîtes. Il en sort 180, puis il en reçoit 250. Que porte la colonne des existants après chaque ligne ?

---

Après la sortie : 500 − 180 = 320 boîtes. Après l'entrée : 320 + 250 = 570 boîtes. Chaque ligne part de l'existant de la ligne précédente.
:::

::: retenir
Existant après un mouvement : ancien existant, plus l'entrée, moins la sortie.
:::

## 💰 La fiche en valeur et le coût unitaire moyen pondéré

La torréfaction El Manar a acheté son café à trois prix différents. Un sac quitte le magasin pour l'atelier.
Quel prix lui donner sur la fiche ?

::: definition
Les **entrées** sont évaluées à leur **coût d'achat** : dernier net commercial (le montant après les réductions comme la remise) plus frais accessoires hors taxe (port, droits de douane…).

Les **sorties** et le **stock final** peuvent être évalués au **coût unitaire moyen pondéré (CUMP)**, calculé en général en fin de mois.

:::

La formule est la suivante :

**CUMP = (valeur du stock initial + coût des achats) ÷ (quantité du stock initial + quantités achetées)**

La fiche en valeur a trois colonnes pour chaque partie : quantité (Qté), coût unitaire (C.U) et coût total (C.T).

::: exemple Le café de mars

Stock initial : 200 kg à 12 D. Achats : 300 kg à 13 D le 6/03, puis 500 kg à 14,200 D le 18/03. Sorties : 350 kg le 10/03 et 450 kg le 25/03.

1. On additionne les valeurs, stock initial compris : 2 400 + 3 900 + 7 100 = 13 400 D.
2. On additionne les quantités correspondantes : 200 + 300 + 500 = 1 000 kg.
3. CUMP = 13 400 ÷ 1 000 = 13,400 D le kilo ; chaque kilo compte selon son prix et sa quantité.
4. On reporte ce coût sur toutes les sorties du mois, même celle du 10/03.

| Dates | Entrées : Qté | C.U    | C.T       | Sorties : Qté | C.U    | C.T       | Existants : Qté | C.T       |
| ----- | ------------- | ------ | --------- | ------------- | ------ | --------- | --------------- | --------- |
| 01/03 |               |        |           |               |        |           | 200             | 2 400,000 |
| 06/03 | 300           | 13,000 | 3 900,000 |               |        |           | 500             | 6 300,000 |
| 10/03 |               |        |           | 350           | 13,400 | 4 690,000 | 150             | 1 610,000 |
| 18/03 | 500           | 14,200 | 7 100,000 |               |        |           | 650             | 8 710,000 |
| 25/03 |               |        |           | 450           | 13,400 | 6 030,000 | 200             | 2 680,000 |

Le stock final est de 200 kg pour 2 680 D, soit bien 200 × 13,400.

:::

::: exemple Le coût d'une entrée

Une facture porte 500 litres de sirop : net commercial 5 700 D et port 300 D hors taxe. La TVA est récupérable.

1. Coût d'achat = 5 700 + 300 = 6 000 D, sans la TVA, que l'entreprise récupère.
2. Coût d'un litre entré = 6 000 ÷ 500 = 12 D.

:::

On peut aussi lire la formule à l'envers.

::: exemple Retrouver une valeur ou une quantité

1. Un CUMP de 8 D porte sur 300 unités : la valeur totale est 8 × 300 = 2 400 D.
2. Les achats valent 1 700 D : le stock initial valait donc 2 400 − 1 700 = 700 D.
3. Un stock final de 560 D au même CUMP compte 560 ÷ 8 = 70 unités.

:::

::: piege Faire la moyenne simple des prix
Pour le café : (12 + 13 + 14,200) ÷ 3 = 13,067 D. Le calcul tente, car il est rapide. Il est faux : il donne le même poids à 200 kg et à 500 kg. Le CUMP divise une valeur totale par une quantité totale.
:::

::: verifie
Stock initial : 100 litres pour 500 D. Un achat : 300 litres pour 1 800 D. Sortie : 250 litres. Calcule le CUMP puis la valeur de la sortie.

---

CUMP = (500 + 1 800) ÷ (100 + 300) = 5,750 D. La sortie vaut 250 × 5,750 = 1 437,500 D : on applique le CUMP à la quantité sortie.
:::

::: retenir
CUMP de fin de période : valeur (stock initial et achats) divisée par les quantités correspondantes.
:::

## ⚖️ Utilité, inconvénients et frais du stock

Avant la rentrée, la librairie Jaziri remplit sa réserve de cahiers. Son banquier trouve que beaucoup d'argent y dort.
Qui a raison : faut-il un stock ?

::: definition
Les stocks entraînent trois sortes de frais :

- les **frais de passation de commande** (ou d'acquisition) : constituer et renouveler le stock ;
- les **frais de possession** : détenir le stock dans les magasins ;
- les **frais de rupture** : ne plus pouvoir satisfaire la demande.

:::

| Le stock est utile pour…                                                          | Il a des inconvénients…                                                                      |
| --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| éviter la pénurie                                                                 | des produits périssables, difficiles à conserver                                             |
| acheter bas pour revendre à la hausse (but spéculatif)                            | des invendus qui gèlent la trésorerie (l'argent disponible), encombrent et prennent du temps |
| profiter d'une réduction de prix en achetant beaucoup                             | des ruptures, donc des ventes ou des clients perdus                                          |
| grouper les livraisons de produits impossibles à transporter en petites quantités | la nécessité de le garder et de le protéger                                                  |
| disposer d'un produit sans attendre la livraison                                  |                                                                                              |
| éviter le dérangement d'achats trop fréquents                                     |                                                                                              |

Malgré ses inconvénients, le stock rend service. Gérer un stock, c'est le rendre toujours apte à répondre aux demandes, en réduisant au minimum les trois sortes de frais. Il faut éviter deux dangers : la **rupture** et le **sur-investissement** (l'excès de stock coûte cher).

::: exemple Trois dépenses de la librairie Jaziri

1. La secrétaire prépare un bon de commande : elle renouvelle le stock, ce sont des frais de passation.
2. L'électricité de la réserve, qu'on garde au sec : elle tient à la présence du stock, ce sont des frais de possession.
3. Un parent repart sans son cahier et va ailleurs : la demande n'est pas satisfaite, ce sont des frais de rupture.

:::

::: piege Classer d'après le mot « commande »
« Le loyer de la réserve où attendent les articles commandés : frais de passation. » Le mot « commandés » trompe. Demande-toi ce qui cause la dépense. Le loyer dépend de la détention du stock : il est un frais de possession.
:::

::: verifie
Une crémerie paie un technicien pour entretenir la chambre froide où ses fromages attendent. De quelle sorte de frais s'agit-il ?

---

Des frais de possession : la dépense sert à détenir le stock en bon état. Elle ne sert ni à commander ni à réparer une rupture.
:::

::: retenir
Le stock rend service mais coûte : passation, possession, rupture. Ni manque, ni excès.
:::

## 📉 Les niveaux de stock, la cadence et le délai

La pâtisserie Ennour commande sa farine. Le minotier ne livre pas le jour même.
À quel moment commander, et combien au plus ?

::: definition

- **Stock maximum** : niveau à ne pas dépasser.
- **Stock minimum** : niveau à partir duquel on déclenche le réapprovisionnement.
- **Stock de sécurité** : réserve pour faire face à une consommation qui s'accélère pendant le délai, ou à un retard de livraison.
- **Cadence d'approvisionnement** : nombre de commandes à effectuer par an pour un article.
- **Délai de livraison** : temps nécessaire pour que la commande parvienne à l'entreprise.

:::

Du plus haut au plus bas : maximum, minimum, sécurité. La réserve de sécurité est comprise dans le stock.

La commande part dès que le stock atteint le minimum, ou passe en dessous.

::: figure Le stock descend, la commande part au minimum, la livraison le fait remonter avant qu'il touche la réserve de sécurité
<svg viewBox="0 0 340 210">
<path d="M40 15 V185 H325" fill="none" stroke="#0f172a" stroke-width="2"/>
<g stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6 4"><path d="M40 40 H265 M40 118 H265 M40 158 H265"/></g>
<path d="M40 40 L160 143 V65 L222 118" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linejoin="round"/>
<circle cx="131" cy="118" r="5" fill="#0f172a"/>
<g fill="#0f172a" font-size="12" font-weight="700"><text x="270" y="44">maximum</text><text x="270" y="122">minimum</text><text x="270" y="162">sécurité</text><text x="44" y="200">temps</text><text x="46" y="20">stock</text><text x="62" y="134">commande</text><text x="168" y="62">livraison</text></g>
</svg>
:::

Entre la commande et la livraison passe le délai. Pour commander au plus, on remonte jusqu'au maximum :

**Quantité maximale = stock maximum − stock existant**

On calcule le jour de la commande, comme si rien ne sortait avant la livraison. Ainsi, même sans aucune vente pendant le délai, le maximum n'est pas dépassé.

::: exemple La farine de la pâtisserie Ennour

Maximum 60 sacs, minimum 20 sacs, sécurité 8 sacs.

1. Le stock tombe à 20 sacs : il atteint le minimum, on commande.
2. Au plus : 60 − 20 = 40 sacs. Même si rien ne sort avant la livraison, le maximum n'est pas dépassé.
3. Si le minotier a du retard, les 8 sacs de sécurité, compris dans le stock, évitent l'arrêt du four.

:::

::: piege Confondre minimum et sécurité
« J'attends d'entamer la réserve de sécurité pour commander. » L'erreur tente, car les deux sont des seuils bas. Mais la sécurité sert aux imprévus. La commande doit partir plus tôt, au minimum.
:::

::: verifie
Un garage garde au plus 90 bidons d'huile. Il en reste 25 et rien ne sortira avant la livraison. Combien peut-il commander au plus ?

---

90 − 25 = 65 bidons. Au-delà, le stock maximum serait dépassé et l'argent serait immobilisé pour rien.
:::

::: retenir
Minimum : on commande. Sécurité : pour les imprévus. Maximum : on ne dépasse pas. Cadence : commandes par an. Délai : temps d'attente.
:::

> 🏆 Tu sais suivre un produit du quai de réception à la fiche de stock, et dire quand racheter.
