# 🏭 Les objectifs de la fonction production — combien, comment, quand, à quel coût

> 💡 « Fabriquer ne suffit pas : il faut fabriquer ce qu'il faut, comme il faut, à temps et sans gaspiller. »

Une usine qui livre trop tard, des pièces mal faites ou trop chères perd ses clients. Ce chapitre présente la **fonction production**, ses quatre objectifs et les calculs qui aident à les atteindre.

Les entreprises et les chiffres sont inventés pour s'entraîner. Les montants sont en dinars (D).

## 🎯 La fonction production et ses quatre objectifs

La conserverie Amira, à Nabeul, reçoit des tomates et livre des boîtes de concentré. Le patron a décidé quoi fabriquer.
Que reste-t-il à décider ?

::: definition
La **fonction production** transforme des **matières premières** en **produits finis**, grâce aux **machines** et aux **hommes**. Une fois le produit choisi (« Que fabriquer ? »), elle doit atteindre **en même temps** quatre objectifs.
:::

::: figure La production transforme des matières en produits et poursuit quatre objectifs
<svg viewBox="0 0 360 190">
<g fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="1.5">
<rect x="10" y="20" width="90" height="44" rx="6"/>
<rect x="132" y="20" width="96" height="44" rx="6"/>
<rect x="260" y="20" width="90" height="44" rx="6"/>
<rect x="10" y="132" width="76" height="34" rx="6"/>
<rect x="98" y="132" width="76" height="34" rx="6"/>
<rect x="186" y="132" width="76" height="34" rx="6"/>
<rect x="274" y="132" width="76" height="34" rx="6"/>
</g>
<g fill="none" stroke="#0f6e56" stroke-width="2">
<path d="M100 42 L124 42"/>
<path d="M228 42 L252 42"/>
<path d="M180 64 L180 100 M48 100 L312 100 M48 100 L48 124 M136 100 L136 124 M224 100 L224 124 M312 100 L312 124"/>
</g>
<g fill="#0f6e56">
<path d="M132 42 L122 37 L122 47 Z"/>
<path d="M260 42 L250 37 L250 47 Z"/>
<path d="M48 132 L43 122 L53 122 Z"/>
<path d="M136 132 L131 122 L141 122 Z"/>
<path d="M224 132 L219 122 L229 122 Z"/>
<path d="M312 132 L307 122 L317 122 Z"/>
</g>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">
<text x="55" y="38">Matières</text>
<text x="55" y="54">premières</text>
<text x="180" y="38">Production</text>
<text x="180" y="54">(4 objectifs)</text>
<text x="305" y="46">Produits finis</text>
<text x="48" y="153">Quantité</text>
<text x="136" y="153">Qualité</text>
<text x="224" y="153">Délai</text>
<text x="312" y="153">Coût</text>
</g>
</svg>
:::

| Objectif                       | Questions auxquelles il répond  |
| ------------------------------ | ------------------------------- |
| En termes de quantités         | Combien fabriquer ?             |
| En termes de qualité           | Comment ? Par qui ? Avec quoi ? |
| En termes de délai             | Quand ? Où fabriquer ?          |
| En termes de coût              | Avec quoi ? Comment ? Par qui ? |

Les questions se répètent : les objectifs sont **interdépendants**. Ils sont aussi **complémentaires**, et doivent rester cohérents avec les objectifs des autres fonctions de l'entreprise (commerciale, financière…).

::: exemple Les décisions de la conserverie

1. « Préparer 8 000 boîtes ce mois » répond à « combien ? » : objectif de quantité.
2. « Confier la cuisson à des ouvriers formés » répond à « par qui ? » : ici, pour bien faire, c'est la qualité.
3. « Commencer lundi pour livrer le 20 » répond à « quand ? » : objectif de délai.

:::

::: piege Croire que produire le plus possible est toujours une réussite
On écrit « 6 000 boîtes fabriquées pour 4 000 vendables, bravo ». Cela tente, car l'atelier a beaucoup travaillé. Mais les 2 000 boîtes en trop coûtent et restent en stock : la quantité doit suivre le volume des ventes.
:::

::: verifie
Une briqueterie se demande : « Avec quelle argile et quel four obtenir des briques solides ? » Quel objectif est en jeu ?

---

La qualité : la question porte sur ce qu'on utilise pour obtenir un produit conforme.
:::

::: retenir
Quatre objectifs : la quantité requise, la qualité requise, les délais de livraison, les coûts de production.
:::

## 🔢 Combien fabriquer ? Combinaison technique et rebuts

La menuiserie Ben Amor doit livrer 570 tables. Une partie des tables fabriquées sort toujours abîmée.
Combien faut-il en lancer ?

::: definition
- Un **sous-ensemble** est un groupe de pièces qui entre dans le produit.
- La **combinaison technique** indique ce qu'il faut pour une unité : « Table = 4 pieds + 1 plateau ».
- L'**usinage** façonne les pièces à la machine ; l'**assemblage** les réunit pour former le produit.
- Le **taux de rebut** est la part des unités **défectueuses**, qu'on ne peut pas livrer : unités défectueuses ÷ unités fabriquées × 100.

:::

::: propriete
Dans ce chapitre, on convient que le taux de rebut porte sur la quantité **fabriquée**. Alors :
**quantité à fabriquer = quantité commandée ÷ (1 − taux de rebut)**.
Si le résultat n'est pas entier, on arrondit à l'unité **supérieure**.
:::

::: exemple Les 570 tables, avec 5 % de rebut

1. Les bonnes tables représentent 95 % des tables lancées : 570 ÷ 0,95 = 600 tables à fabriquer.
2. Pieds : 600 × 4 = 2 400. Plateaux : 600 × 1 = 600.
3. Contrôle : 5 % de 600 = 30 tables rebutées, et 600 − 30 = 570.
4. Pour 500 tables : 500 ÷ 0,95 = 526,3 ; il faut en lancer 527.

:::

::: piege Ajouter le taux à la commande
On écrit 570 × 1,05 = 598,5. Cela tente, car le résultat est proche. Mais 5 % se calcule sur les 600 tables fabriquées, pas sur les 570 commandées : avec 599 tables, il en manquerait.
:::

::: verifie
Un atelier doit livrer 970 chaises. Le taux de rebut est de 3 % des chaises fabriquées. Combien faut-il en fabriquer ?

---

970 ÷ 0,97 = 1 000 chaises.
:::

::: retenir
On divise la commande par (1 − taux de rebut), puis on applique la combinaison technique à la quantité à fabriquer.
:::

## ⚙️ Capacité des ateliers et plein emploi

L'atelier Trabelsi fabrique des chaises et des tables qui passent par la découpe puis par le montage.
Jusqu'où peut-il aller ?

::: definition
La **capacité** d'un atelier est le maximum qu'il peut fournir sur une période (heures de machines, ou heures de **main d'œuvre directe**, notée MOD : le travail des ouvriers sur le produit). Une **contrainte** dit que le temps demandé ne dépasse pas la capacité. Un atelier est en **sous-emploi** s'il lui reste des heures libres ; il est en **plein emploi** si toutes sont utilisées. On appelle **quantités optimales**, ici, celles qui mettent les deux ateliers en plein emploi.
:::

Les minutes s'écrivent en fraction d'heure : 30 mn = 0,5 h ; 45 mn = 0,75 h ; 24 mn = 0,4 h ; 12 mn = 0,2 h ; 15 mn = 0,25 h.

La capacité doit être **équilibrée** entre les unités de production : un atelier trop faible freine tous les autres. La capacité de production doit aussi suivre le **volume des ventes**.

::: exemple Chaises (C) et tables (T) : deux ateliers
Découpe : 30 mn par chaise, 1 h 30 mn par table, 900 h. Montage : 1 h par chaise, 1 h par table, 1 000 h.

1. Contraintes : 0,5 C + 1,5 T ≤ 900 et C + T ≤ 1 000.
2. Plein emploi : les deux deviennent des égalités. De la seconde, C = 1 000 − T.
3. On remplace : 0,5 (1 000 − T) + 1,5 T = 900, donc T = 400, puis C = 600.
4. Une commande de 700 chaises et 400 tables demanderait 1 100 h au montage : impossible sans autre solution.

:::

::: exemple Deux ateliers de pièces pour un même vélo
Un vélo demande 2 roues et 1 cadre. Par jour, un atelier fait 300 roues et un autre 120 cadres.

1. Les roues permettent 300 ÷ 2 = 150 vélos ; les cadres, 120 vélos.
2. L'ensemble ne peut pas dépasser 120 vélos par jour : l'atelier des roues est en sous-emploi.

:::

::: piege Retenir l'atelier le plus fort
On écrit « on peut faire 150 vélos ». Cela tente, car l'atelier des roues le permet. Mais un vélo sans cadre n'existe pas : c'est l'atelier le plus limité qui fixe la production.
:::

::: verifie
Un atelier dispose de 500 h. On prévoit 200 bancs de 2 h et 100 tabourets de 1 h 30 mn. Est-ce possible ?

---

Non : 200 × 2 + 100 × 1,5 = 550 h, soit 50 h de plus que la capacité.
:::

::: retenir
Temps unitaire × quantité, somme ≤ capacité. L'atelier le plus limité fixe la production.
:::

## ✅ Produire la qualité requise

La laiterie Hajri remplit des pots de 125 g. La machine ne verse jamais exactement le même poids.
Quels pots peut-on vendre ?

::: definition
La **qualité**, c'est la conformité du produit à ses **spécifications** (ou **normes**). Une norme peut porter sur la durée, le matériel, les performances, la **fiabilité** (la capacité à fonctionner sans panne) ou toute autre caractéristique **mesurable**. La **tolérance** est l'écart accepté autour de la valeur visée : « 125 g plus ou moins 2 g », noté 125 g ± 2 g.
:::

Les outils entretenus et le travail soigné aident à respecter la norme. L'**étiquetage** informe l'acheteur : le contenu doit correspondre à ce qu'il annonce.

::: exemple Les pots de la laiterie (125 g ± 2 g)

1. Valeur minimale : 125 − 2 = 123 g. Valeur maximale : 125 + 2 = 127 g.
2. Un pot de 123 g est accepté, car les bornes en font partie.
3. Un pot de 128 g est non conforme, même s'il contient plus de yaourt.

:::

::: piege Comparer des mesures écrites dans des unités différentes
Pour un flacon de 20 cl ± 3 ml, on écrit « de 17 à 23 ». Cela tente, car les deux nombres se suivent. Mais il faut d'abord la même unité : 20 cl = 200 ml, donc de 197 à 203 ml.
:::

::: verifie
Une vis doit mesurer 40 mm ± 0,5 mm. Une vis de 40,6 mm est-elle conforme ?

---

Non : l'intervalle va de 39,5 à 40,5 mm, et 40,6 le dépasse.
:::

::: retenir
Produire la qualité, c'est respecter la norme, tolérance comprise.
:::

## ⏱️ Respecter les délais

L'imprimerie Gharbi promet des calendriers à un hôtel. Le client attend, et d'autres commandes aussi.
Quand lancer la fabrication ?

::: definition
Le **délai de livraison** est le temps accordé entre la commande et la livraison. Avant d'accepter une commande, l'entreprise regarde la **programmation** de ses ateliers et ses moyens techniques. La **durée de fabrication** vaut : quantité à fabriquer ÷ production par jour, arrondie au jour supérieur. La production par jour s'appelle la **cadence**. On compte en **jours ouvrables**, les jours où l'entreprise travaille.
:::

::: exemple Les calendriers de l'hôtel
900 calendriers, 60 par jour, à livrer dans 25 jours ouvrables. Aucune autre commande n'occupe l'atelier.

1. Durée : 900 ÷ 60 = 15 jours.
2. Marge : 25 − 15 = 10 jours.
3. Il faut lancer au plus tard 10 jours ouvrables après la commande, pour ne pas livrer en retard.

:::

Si un problème menace le délai (panne, absence, retard d'un fournisseur), le responsable a des solutions, et chacune a un risque :

| Solution                                                                 | Risque                               |
| ------------------------------------------------------------------------ | ------------------------------------ |
| **Heures supplémentaires**                                               | coûts élevés, fatigue                |
| **Fractionnement des lots** : livrer au moins une partie                 | temps d'organisation important       |
| Demander l'allongement du délai                                          | clients mécontents                   |
| Augmenter les **stocks de sécurité** (réserve contre les imprévus)       | coût élevé, détériorations           |
| **Sous-traitance** : faire fabriquer par une autre entreprise            | perte de contrôle                    |

::: piege Oublier ce qui occupe déjà l'atelier
On écrit « 4 jours de fabrication, délai de 6 jours, j'accepte ». Cela tente, car 4 est plus petit que 6. Mais si l'atelier est pris pendant encore 3 jours, la commande sort au 7ᵉ jour.
:::

::: verifie
Une usine doit fabriquer 1 000 pièces, à 75 par jour. Combien de jours lui faut-il ?

---

1 000 ÷ 75 = 13,3 : il faut 14 jours, car le 14ᵉ jour est entamé.
:::

::: retenir
Durée = quantité à fabriquer ÷ cadence, plus l'attente. Si le délai est menacé, on choisit une solution en mesurant son risque.
:::

## 💰 Maîtriser le coût de production

La société Jaziri fabrique des lampes. Elle peut aussi acheter leurs pièces toutes prêtes.
Qu'est-ce qui lui coûtera le moins ?

::: definition
Le **coût de production** est l'ensemble des dépenses pour fabriquer : matières et pièces, travail, et autres frais de fabrication. Il faut connaître exactement ces **composantes** pour savoir où agir. Le coût d'une unité = coût total ÷ quantité. Quand il y a des rebuts, le coût d'une **unité bonne** = coût total ÷ nombre d'unités bonnes.
:::

Longtemps, on a baissé les coûts en augmentant le volume produit. Dans l'aéronautique, on a observé que le coût d'une unité baisse **du même pourcentage** chaque fois que la quantité produite **depuis le début** double.

::: exemple Le cumul double
Une unité coûte 20 D quand l'atelier a produit 1 000 unités depuis le début. La baisse est de 10 % à chaque doublement.

1. À 2 000 unités cumulées : 20 × 0,9 = 18 D.
2. À 4 000 unités cumulées : 18 × 0,9 = 16,200 D. On retire 10 % du dernier coût, pas 2 D de nouveau.

:::

Une entreprise peut **fabriquer** une pièce ou l'**acheter**. Elle compare le coût total des deux solutions pour la même quantité bonne.

::: exemple 400 lampes : acheter ou fabriquer les pieds
Acheté : 12 D le pied. Fabriqué : 11 D le pied, mais il faut en fabriquer 420 pour en avoir 400 bons.

1. Acheter : 400 × 12 = 4 800 D.
2. Fabriquer : 420 × 11 = 4 620 D.
3. Fabriquer coûte 180 D de moins. Le reste du montage est identique dans les deux cas.

:::

::: piege Comparer les prix d'une pièce sans les rebuts
On écrit « 11 D contre 12 D, je gagne 1 D sur 400 pièces, soit 400 D ». Cela tente, car les prix se lisent d'un coup. Mais les 20 pièces rebutées se paient aussi : le gain réel est de 180 D.
:::

::: verifie
Un atelier dépense 1 960 D et obtient 200 sacs, dont 4 sont défectueux. Que coûte un sac bon ?

---

Les sacs bons sont 196 : 1 960 ÷ 196 = 10 D.
:::

::: retenir
On connaît les composantes du coût, on compare des totaux et on compte les rebuts.
:::

## 🤸 Un système productif flexible

La demande de la biscuiterie Saïdi grimpe avant l'Aïd, puis retombe.
Comment suivre sans tout changer ?

::: definition
La **flexibilité** est la capacité du système productif à s'adapter : aux variations de la demande, aux changements de son environnement (innovations technologiques) ou à la fabrication de plusieurs produits en même temps. Elle a deux formes principales :

- la **flexibilité technique** : on adapte l'outil de production à la demande, en quantité ou en qualité ;
- la **flexibilité du travail** : on adapte le temps et la charge de travail à l'activité.

:::

::: exemple Avant et après l'Aïd

1. La biscuiterie change le moule de sa machine pour passer des sablés aux makrouds : l'outil s'adapte, c'est la flexibilité technique.
2. Elle allonge les journées avant l'Aïd et les raccourcit ensuite : le temps de travail s'adapte, c'est la flexibilité du travail.

:::

::: piege Confondre flexibilité et vitesse
On écrit « ma machine va vite, je suis flexible ». Cela tente, car les deux aident à livrer. Mais une machine rapide qui ne sait faire qu'un produit ne s'adapte pas.
:::

::: verifie
Un atelier demande à ses couturières de travailler davantage en septembre et moins en janvier. Quelle forme de flexibilité est-ce ?

---

La flexibilité du travail : le temps de travail suit l'activité.
:::

::: retenir
La flexibilité adapte la production : par l'outil (technique) ou par le temps de travail.
:::

> 🏆 Tu sais maintenant répondre aux quatre questions du chef de production : combien, comment, quand et à quel coût.
