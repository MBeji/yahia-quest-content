# 📊 Statistiques : le tableau de bord du gérant

> 💡 « Mille tickets de caisse ne se lisent pas : cinq nombres bien choisis, si. »

## 🧾 Série statistique : qui, quoi, combien

Une agence loue des voitures. Le gérant ressort ses 40 derniers contrats et note, pour chacun, le nombre de jours de location.
Comment présenter ces 40 nombres pour que l'on voie d'un coup d'œil ce que demandent les clients ?

::: definition
Une **série statistique** est la donnée d'une **population** (l'ensemble étudié), d'un ou de plusieurs **caractères** (ce que l'on observe sur chaque individu) et de l'**effectif** ou de la fréquence de chaque valeur ou classe du caractère.

Un caractère **quantitatif** est mesurable (une durée, un prix). Un caractère **qualitatif** ne l'est pas (une couleur, un moyen de transport).

La **fréquence** d'une valeur est le quotient de son effectif par l'effectif total N.
:::

Ici la population est l'ensemble des 40 contrats, et le caractère est la durée, quantitatif.

| Durée (jours) | 1   | 2   | 3   | 4   | 7   |
| ------------- | --- | --- | --- | --- | --- |
| Effectif      | 6   | 14  | 10  | 6   | 4   |

::: figure Diagramme en bâtons : la hauteur de chaque bâton est l'effectif de la durée
<svg viewBox="0 0 320 200"><title>Durées des 40 contrats de location</title><line x1="36" y1="146" x2="310" y2="146" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="128" x2="310" y2="128" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="110" x2="310" y2="110" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="92" x2="310" y2="92" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="74" x2="310" y2="74" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="56" x2="310" y2="56" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="38" x2="310" y2="38" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="20" x2="310" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="36" y1="164" x2="310" y2="164" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="164" x2="36" y2="20" stroke="#0f172a" stroke-width="1.6"/><line x1="70.2" y1="161" x2="70.2" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="70.2" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="104.5" y1="161" x2="104.5" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="104.5" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="138.8" y1="161" x2="138.8" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="138.8" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="173" y1="161" x2="173" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="173" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="207.2" y1="161" x2="207.2" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="207.2" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="241.5" y1="161" x2="241.5" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="241.5" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="275.8" y1="161" x2="275.8" y2="167" stroke="#0f172a" stroke-width="1.3"/><text x="275.8" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><text x="30" y="168" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="30" y="150" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="30" y="132" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="30" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="30" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="30" y="78" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="30" y="60" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="30" y="42" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><text x="30" y="24" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="173" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">durée (jours)</text><text x="6" y="10" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">contrats</text><line x1="70.2" y1="164" x2="70.2" y2="110" stroke="#0f6e56" stroke-width="5"/><text x="70.2" y="105" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="104.5" y1="164" x2="104.5" y2="38" stroke="#0f6e56" stroke-width="5"/><text x="104.5" y="33" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><line x1="138.8" y1="164" x2="138.8" y2="74" stroke="#0f6e56" stroke-width="5"/><text x="138.8" y="69" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="173" y1="164" x2="173" y2="110" stroke="#0f6e56" stroke-width="5"/><text x="173" y="105" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="275.8" y1="164" x2="275.8" y2="128" stroke="#0f6e56" stroke-width="5"/><text x="275.8" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text></svg>
:::

::: exemple Lire la série des contrats

1. Effectif total : N = 6 + 14 + 10 + 6 + 4 = 40, car chaque contrat est compté une seule fois.
2. Fréquence de la durée 2 jours : 14/40 = 0,35, soit 35 %, car on rapporte l'effectif au total.
3. Le **mode** est la valeur de plus grand effectif : ici 2 jours.
4. L'**étendue** est l'écart entre la plus grande et la plus petite valeur : 7 − 1 = 6 jours.

:::

::: piege Comparer des effectifs quand les totaux diffèrent
**Erreur : « 14 contrats de 2 jours ici, 20 dans l'autre agence : là-bas, on préfère plus souvent 2 jours ».** Cela tente car 20 > 14. Mais si l'autre agence a signé 100 contrats, la fréquence y est de 20 %, contre 35 % ici. On compare des fréquences.
:::

::: propriete
Une fréquence est comprise entre 0 et 1, et la somme des fréquences vaut 1 (ou 100 %). Quand les valeurs sont nombreuses, on les regroupe en **classes** : [20 ; 40[ contient 20 mais pas 40. Un nombre peut aussi n'être qu'un code : un numéro de bus ne mesure rien, c'est un caractère qualitatif.
:::

::: verifie À toi : retrouver un effectif
Dans une autre agence, 24 % des 75 contrats durent 3 jours. Combien de contrats cela fait-il ?

---

La fréquence est l'effectif divisé par 75, donc l'effectif est 0,24 × 75 = 18 contrats.
:::

::: retenir
Population, caractère, effectifs : la fréquence est l'effectif divisé par N, et c'est elle que l'on compare.
:::

## ⚖️ Moyenne : valeurs, classes et sous-groupes

Le gérant de l'agence veut prévoir l'entretien des voitures : combien de jours dure un contrat, en moyenne ?
La réponse n'est pas (1 + 2 + 3 + 4 + 7)/5, car les contrats de 2 jours sont bien plus nombreux que ceux de 7 jours.

::: definition
Une série a pour valeurs x₁, x₂, …, xₚ, d'effectifs n₁, n₂, …, nₚ, et N est l'effectif total. Sa **moyenne** est le réel :

X̄ = (n₁x₁ + n₂x₂ + … + nₚxₚ)/N
:::

::: exemple La durée moyenne d'un contrat

1. Chaque durée est multipliée par son effectif : 6 × 1 + 14 × 2 + 10 × 3 + 6 × 4 + 4 × 7 = 116 jours. C'est le total des jours loués.
2. On divise par le nombre de contrats : X̄ = 116/40 = 2,9 jours.

:::

::: propriete Série regroupée en classes
On suppose que les effectifs sont répartis régulièrement dans chaque classe. Une valeur approchée de la moyenne s'obtient en remplaçant chaque classe par son **centre**, la demi-somme de ses bornes.
:::

::: exemple Des tickets regroupés en classes
Tickets en DT : 12 dans [0 ; 10[, 20 dans [10 ; 20[, 10 dans [20 ; 30[, 8 dans [30 ; 40[.

1. Centres : 5, 15, 25, 35, car le centre de [a ; b[ est (a + b)/2.
2. X̄ ≈ (12 × 5 + 20 × 15 + 10 × 25 + 8 × 35)/50 = 890/50 = 17,8 DT.

:::

::: piege Faire la moyenne des moyennes
30 ouvriers gagnent en moyenne 700 DT et 10 cadres 1 500 DT. **Erreur : (700 + 1 500)/2 = 1 100 DT.** Cela tente car il y a deux nombres. Mais les ouvriers sont trois fois plus nombreux : (30 × 700 + 10 × 1 500)/40 = 900 DT.
:::

::: propriete
Avec les fréquences, X̄ = f₁x₁ + f₂x₂ + … + fₚxₚ, car fᵢ = nᵢ/N : si 60 % des tickets valent 10 DT et 40 % valent 20 DT, X̄ = 0,6 × 10 + 0,4 × 20 = 14 DT. Pour des sous-groupes, chaque moyenne compte avec l'effectif de son groupe.

Cas surprenant : en A, 90 ouvriers à 800 DT et 10 cadres à 1 600 DT, moyenne 880 DT. En B, 60 ouvriers à 780 DT et 40 cadres à 1 500 DT, moyenne 1 068 DT. Chaque catégorie gagne plus en A, mais B a davantage de cadres et sa moyenne générale est plus forte.
:::

::: verifie À toi : deux groupes de magasins
30 magasins vendent en moyenne 20 milliers de DT par mois, et 10 autres 44 milliers. Quelle est la moyenne des 40 magasins ?

---

On revient aux totaux : 30 × 20 + 10 × 44 = 1 040. Puis 1 040/40 = 26 milliers de DT, et non 32, la moyenne simple de 20 et 44.
:::

::: retenir
Moyenne = total partagé entre les N individus ; en classes, on prend les centres.
:::

## 🎯 Médiane : couper la population en deux

Le gérant annonce une durée moyenne de 2,9 jours. Un client demande : « la moitié des contrats durent-ils moins que cela ? »
La moyenne ne répond pas à cette question. Quel nombre y répond ?

::: definition
La **médiane** Mₑ est la valeur telle que 50 % de la population prend une valeur inférieure ou égale à Mₑ, et 50 % une valeur supérieure ou égale à Mₑ.
:::

::: methode Trouver la médiane d'une série à valeurs isolées
On classe les individus dans l'ordre croissant des valeurs, puis :

- si N est impair, Mₑ est la valeur de rang (N + 1)/2 ;
- si N est pair, Mₑ est la moyenne des valeurs de rangs N/2 et N/2 + 1.

:::

| Durée (jours)             | 1   | 2   | 3   | 4   | 7   |
| ------------------------- | --- | --- | --- | --- | --- |
| Effectif                  | 6   | 14  | 10  | 6   | 4   |
| Effectif cumulé croissant | 6   | 20  | 30  | 36  | 40  |

L'**effectif cumulé croissant** additionne les effectifs jusqu'à la valeur : 20 contrats durent 2 jours ou moins.

::: exemple La médiane des 40 contrats

1. N = 40 est pair : on cherche les rangs 20 et 21, car 20 = 40/2.
2. Le cumul atteint 20 à la durée 2 : le contrat de rang 20 dure 2 jours. Le suivant, de rang 21, dure 3 jours.
3. Mₑ = (2 + 3)/2 = 2,5 jours.

:::

::: piege Prendre le milieu du tableau
**Erreur : « il y a cinq durées, celle du milieu est 3, donc Mₑ = 3 ».** Cela tente car le tableau est rangé. Mais chaque durée compte autant de fois que son effectif : ce sont les contrats que l'on coupe en deux, pas les colonnes.
:::

::: propriete
La médiane ne dépend pas de la taille des valeurs extrêmes. Si les 4 contrats de 7 jours duraient 30 jours, la médiane resterait 2,5 et la moyenne passerait de 2,9 à 5,2 jours.

Cas impair : sans un contrat de 7 jours, N = 39 et Mₑ est la valeur de rang 20, soit 2 jours.
:::

::: verifie À toi : onze factures
Montants en DT : 64, 20, 35, 90, 48, 51, 20, 77, 42, 150, 38. Quelle est la médiane ?

---

On range d'abord : 20, 20, 35, 38, 42, 48, 51, 64, 77, 90, 150. N = 11 est impair, le rang est (11 + 1)/2 = 6, donc Mₑ = 48 DT.
:::

::: retenir
On range, on compte les individus, on lit la valeur du milieu : une valeur de la série, ou la moyenne des deux valeurs centrales.
:::

## 📦 Quartiles : couper la population en quatre

Un service de livraison relève les colis livrés par ses 12 livreurs : 14, 15, 17, 18, 20, 21, 23, 26, 30, 31, 38, 44.
La médiane sépare deux moitiés. Mais qui fait partie du quart le moins chargé, et du quart le plus chargé ?

::: definition
Le **premier quartile** Q₁ est la plus petite valeur de la série telle qu'au moins le quart des valeurs lui sont inférieures ou égales.

Le **troisième quartile** Q₃ est la plus petite valeur de la série telle qu'au moins les trois quarts des valeurs lui sont inférieures ou égales.

La médiane est le **deuxième quartile**. L'intervalle [Q₁ ; Q₃] s'appelle l'**intervalle interquartile**.
:::

::: figure Les 12 livreurs sur un axe : chaque part contient 3 livreurs, mais les parts n'ont pas la même largeur
<svg viewBox="0 0 340 130"><title>Les 12 livreurs sur un axe, avec Q₁ = 17, Mₑ = 22 et Q₃ = 30</title><line x1="16" y1="98" x2="324" y2="98" stroke="#0f172a" stroke-width="1.6"/><line x1="16" y1="101.3" x2="16" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="56.5" y1="101.3" x2="56.5" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="56.5" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="97.1" y1="101.3" x2="97.1" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="97.1" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="137.6" y1="101.3" x2="137.6" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="137.6" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><line x1="178.1" y1="101.3" x2="178.1" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="178.1" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="218.6" y1="101.3" x2="218.6" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="218.6" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">35</text><line x1="259.2" y1="101.3" x2="259.2" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="259.2" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="299.7" y1="101.3" x2="299.7" y2="94.7" stroke="#0f172a" stroke-width="1.3"/><text x="299.7" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">45</text><circle cx="48.4" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="56.5" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="72.7" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="80.8" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="97.1" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="105.2" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="121.4" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="145.7" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="178.1" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="186.2" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="242.9" cy="85.9" r="3.6" fill="#0f6e56"/><circle cx="291.6" cy="85.9" r="3.6" fill="#0f6e56"/><line x1="72.7" y1="98" x2="72.7" y2="36.4" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><text x="72.7" y="29.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q₁</text><line x1="113.3" y1="98" x2="113.3" y2="36.4" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><text x="113.3" y="29.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Mₑ</text><line x1="178.1" y1="98" x2="178.1" y2="36.4" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><text x="178.1" y="29.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q₃</text><line x1="50.4" y1="65" x2="70.7" y2="65" stroke="#1d4ed8" stroke-width="2"/><text x="56.5" y="58.4" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25 %</text><line x1="74.8" y1="65" x2="111.2" y2="65" stroke="#1d4ed8" stroke-width="2"/><text x="93" y="58.4" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25 %</text><line x1="115.3" y1="65" x2="176.1" y2="65" stroke="#1d4ed8" stroke-width="2"/><text x="145.7" y="58.4" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25 %</text><line x1="180.1" y1="65" x2="289.6" y2="65" stroke="#1d4ed8" stroke-width="2"/><text x="234.8" y="58.4" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25 %</text></svg>
:::

::: exemple Les quartiles des 12 livreurs

1. Un quart de 12 fait 3 : Q₁ est la 3ᵉ valeur, 17, car 3 livreurs sur 12 ont 17 colis ou moins.
2. Trois quarts de 12 font 9 : Q₃ est la 9ᵉ valeur, 30.
3. La médiane est (21 + 23)/2 = 22.
4. L'intervalle interquartile est [17 ; 30] : il contient la moitié centrale des livreurs, environ.

:::

::: piege Répondre par le rang
**Erreur : « 12/4 = 3, donc Q₁ = 3 ».** Cela tente car le calcul est juste. Mais 3 est un rang, pas un nombre de colis : le quartile est la valeur placée à ce rang, 17.
:::

::: propriete
Si N/4 n'est pas entier, on prend le rang entier juste au-dessus : pour N = 10, N/4 = 2,5 et Q₁ est la 3ᵉ valeur ; 3N/4 = 7,5 et Q₃ est la 8ᵉ.

Dans un tableau, le rang se cherche avec les effectifs cumulés. Pour les 40 contrats de l'agence, le rang 10 donne Q₁ = 2 jours et le rang 30 donne Q₃ = 3 jours.

D'autres règles existent, et elles donnent parfois une valeur un peu différente. Ici, on applique toujours celle de la définition.
:::

::: verifie À toi : neuf vendeurs
Ventes rangées : 5, 6, 8, 9, 12, 15, 16, 21, 30. Donne Q₁ et Q₃.

---

9/4 = 2,25 : le rang est 3, donc Q₁ = 8. 3 × 9/4 = 6,75 : le rang est 7, donc Q₃ = 16. Avec 2 valeurs seulement, on n'aurait que 22 % de la série, moins du quart.
:::

::: retenir
Q₁, Mₑ, Q₃ laissent environ 25 %, 50 %, 75 % de la population au-dessous d'eux ; [Q₁ ; Q₃] est la moitié centrale.
:::

## 📈 Fréquences cumulées croissantes : lire le polygone

Une boutique a 80 tickets de caisse, regroupés en classes : on ne connaît plus les montants exacts.
Comment dire alors quel montant est dépassé par la moitié des clients ?

| Montant (DT)                     | [0 ; 20[ | [20 ; 40[ | [40 ; 60[ | [60 ; 80[ | [80 ; 100[ |
| -------------------------------- | -------- | --------- | --------- | --------- | ---------- |
| Effectif                         | 8        | 24        | 20        | 20        | 8          |
| Fréquence (%)                    | 10       | 30        | 25        | 25        | 10         |
| Fréquence cumulée croissante (%) | 10       | 40        | 65        | 90        | 100        |

::: definition
Le **polygone des fréquences cumulées croissantes** est la ligne brisée joignant les points (xᵢ ; pᵢ), où xᵢ est une borne de classe et pᵢ le pourcentage des valeurs inférieures à cette borne.
:::

::: figure Le polygone des 80 tickets : on part de 25 %, 50 % et 75 % pour lire Q₁, Mₑ et Q₃
<svg viewBox="0 0 320 230"><title>Polygone des fréquences cumulées croissantes des 80 tickets</title><line x1="38" y1="176.6" x2="306" y2="176.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="159.2" x2="306" y2="159.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="141.8" x2="306" y2="141.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="124.4" x2="306" y2="124.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="107" x2="306" y2="107" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="89.6" x2="306" y2="89.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="72.2" x2="306" y2="72.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="54.8" x2="306" y2="54.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="37.4" x2="306" y2="37.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="20" x2="306" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="194" x2="306" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="38" y1="194" x2="38" y2="20" stroke="#0f172a" stroke-width="1.6"/><line x1="38" y1="191" x2="38" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="38" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="91.6" y1="191" x2="91.6" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="91.6" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="145.2" y1="191" x2="145.2" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="145.2" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="198.8" y1="191" x2="198.8" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="198.8" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><line x1="252.4" y1="191" x2="252.4" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="252.4" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><line x1="306" y1="191" x2="306" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="306" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="32" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="32" y="163.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="32" y="128.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="32" y="93.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="32" y="58.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><text x="32" y="24" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="172" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">montant (DT)</text><text x="8" y="10" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">%</text><line x1="91.6" y1="194" x2="91.6" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="145.2" y1="194" x2="145.2" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="198.8" y1="194" x2="198.8" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="252.4" y1="194" x2="252.4" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="306" y1="194" x2="306" y2="20" stroke="#cbd5e1" stroke-width="0.8"/><line x1="38" y1="150.5" x2="118.4" y2="150.5" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="118.4" y1="150.5" x2="118.4" y2="194" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="38" y1="107" x2="166.6" y2="107" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="166.6" y1="107" x2="166.6" y2="194" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="38" y1="63.5" x2="220.2" y2="63.5" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="220.2" y1="63.5" x2="220.2" y2="194" stroke="#b45309" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="38,194 91.6,176.6 145.2,124.4 198.8,80.9 252.4,37.4 306,20" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="38" cy="194" r="3.2" fill="#0f6e56"/><circle cx="91.6" cy="176.6" r="3.2" fill="#0f6e56"/><circle cx="145.2" cy="124.4" r="3.2" fill="#0f6e56"/><circle cx="198.8" cy="80.9" r="3.2" fill="#0f6e56"/><circle cx="252.4" cy="37.4" r="3.2" fill="#0f6e56"/><circle cx="306" cy="20" r="3.2" fill="#0f6e56"/><circle cx="118.4" cy="150.5" r="3.6" fill="#b45309"/><text x="111.4" y="143.5" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q₁</text><circle cx="166.6" cy="107" r="3.6" fill="#b45309"/><text x="159.6" y="100" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Mₑ</text><circle cx="220.2" cy="63.5" r="3.6" fill="#b45309"/><text x="213.2" y="56.5" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q₃</text></svg>
:::

Le point (40 ; 40) se lit ainsi : 40 % des tickets sont inférieurs à 40 DT.

::: exemple Calculer Mₑ, Q₁ et Q₃ des tickets

1. 50 % est entre 40 % et 65 % : la médiane est dans [40 ; 60[.
2. Il manque 50 − 40 = 10 points sur les 25 de cette classe, donc on avance de 10/25 de son amplitude : Mₑ = 40 + (10/25) × 20 = 48 DT.
3. De même Q₁ = 20 + (15/30) × 20 = 30 DT et Q₃ = 60 + (10/25) × 20 = 68 DT.

:::

::: piege Donner le centre de la classe
**Erreur : « la médiane est dans [40 ; 60[, donc elle vaut 50 DT ».** Cela tente car le centre sert pour la moyenne. Pour la médiane, on avance dans la classe jusqu'à ce que le cumul atteigne 50 % : ici un peu avant le milieu.
:::

::: methode Lire un pourcentage
La part des valeurs inférieures à a est l'ordonnée du point d'abscisse a. La part entre a et b est la différence des deux ordonnées. La part des valeurs à partir de a est 100 % moins l'ordonnée de a.

Le polygone part de 0 % à la première borne et arrive à 100 % à la dernière. On travaille de même avec les effectifs cumulés, de 0 à N.
:::

::: verifie À toi : moins de 50 DT
Quel pourcentage des 80 tickets est inférieur à 50 DT ?

---

50 est au milieu de [40 ; 60[, et les tickets y sont répartis régulièrement : on ajoute la moitié de 25 % aux 40 % déjà cumulés, soit 52,5 %.
:::

::: retenir
Le cumul se place à la borne supérieure de la classe ; entre deux bornes, on avance en proportion.
:::

## 📐 Écart type : mesurer la régularité

Deux kiosques notent leurs ventes de journaux sur cinq jours. A : 7, 9, 10, 11, 13. B : 4, 8, 10, 12, 16.
La moyenne est 10 pour les deux, et la médiane aussi. Pourtant B est bien moins régulier. Quel nombre le montre ?

::: definition
L'**écart type** σ d'une série de moyenne X̄ est le réel positif dont le carré est :

σ² = [n₁(x₁ − X̄)² + n₂(x₂ − X̄)² + … + nₚ(xₚ − X̄)²]/N
:::

::: figure Les ventes de A restent près de la moyenne 10, celles de B s'en écartent
<svg viewBox="0 0 340 130"><title>Ventes des cinq jours pour les deux kiosques</title><line x1="28" y1="107" x2="328" y2="107" stroke="#0f172a" stroke-width="1.6"/><line x1="28" y1="110.3" x2="28" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="65.5" y1="110.3" x2="65.5" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="65.5" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="103" y1="110.3" x2="103" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="103" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="140.5" y1="110.3" x2="140.5" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="140.5" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="178" y1="110.3" x2="178" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="178" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="215.5" y1="110.3" x2="215.5" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="215.5" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="253" y1="110.3" x2="253" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="253" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><line x1="290.5" y1="110.3" x2="290.5" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="290.5" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><line x1="328" y1="110.3" x2="328" y2="103.7" stroke="#0f172a" stroke-width="1.3"/><text x="328" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">18</text><line x1="46.8" y1="35.5" x2="309.2" y2="35.5" stroke="#cbd5e1" stroke-width="1"/><circle cx="121.8" cy="35.5" r="4.5" fill="#0f6e56"/><circle cx="159.2" cy="35.5" r="4.5" fill="#0f6e56"/><circle cx="178" cy="35.5" r="4.5" fill="#0f6e56"/><circle cx="196.8" cy="35.5" r="4.5" fill="#0f6e56"/><circle cx="234.2" cy="35.5" r="4.5" fill="#0f6e56"/><text x="28" y="39.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="46.8" y1="74" x2="309.2" y2="74" stroke="#cbd5e1" stroke-width="1"/><circle cx="65.5" cy="74" r="4.5" fill="#1d4ed8"/><circle cx="140.5" cy="74" r="4.5" fill="#1d4ed8"/><circle cx="178" cy="74" r="4.5" fill="#1d4ed8"/><circle cx="215.5" cy="74" r="4.5" fill="#1d4ed8"/><circle cx="290.5" cy="74" r="4.5" fill="#1d4ed8"/><text x="28" y="78" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="178" y1="107" x2="178" y2="19" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><text x="178" y="15.7" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">X̄ = 10</text></svg>
:::

::: exemple Les deux kiosques

1. A : les écarts à 10 sont −3, −1, 0, 1, 3. On les élève au carré, car leur somme serait nulle : σ² = (9 + 1 + 0 + 1 + 9)/5 = 4, donc σ = 2 journaux.
2. B : les écarts sont −6, −2, 0, 2, 6, donc σ² = (36 + 4 + 0 + 4 + 36)/5 = 16 et σ = 4 journaux.
3. À moyenne égale, le kiosque A, d'écart type plus petit, est le plus régulier.

:::

::: exemple Avec des effectifs
Valeurs 2, 4, 6, 10 d'effectifs 4, 1, 3, 2 : N = 10 et X̄ = (8 + 4 + 18 + 20)/10 = 5.

1. Carrés des écarts : 9, 1, 1, 25, chacun compté avec son effectif.
2. σ² = (4 × 9 + 1 × 1 + 3 × 1 + 2 × 25)/10 = 90/10 = 9, donc σ = 3.
3. L'intervalle [X̄ − σ ; X̄ + σ] est [2 ; 8] : il contient 4 + 1 + 3 = 8 valeurs sur 10, soit 80 %.

:::

::: piege Oublier la racine carrée
**Erreur : annoncer σ = 9 dans l'exemple précédent.** Cela tente car la formule donne 9. Mais 9 est σ² : l'écart type est √9 = 3, dans la même unité que les valeurs.
:::

::: propriete
L'écart type est d'autant plus grand que les valeurs s'écartent de la moyenne. Il est nul quand toutes les valeurs sont égales. Avec des classes, on remplace chaque classe par son centre, et la part de [X̄ − σ ; X̄ + σ] se lit sur le polygone.
:::

::: verifie À toi : vingt commandes
Valeurs 10, 20, 30, 50 d'effectifs 7, 8, 4, 1. Calcule X̄ et σ.

---

X̄ = (70 + 160 + 120 + 50)/20 = 20. Les carrés des écarts sont 100, 0, 100, 900, donc σ² = (700 + 0 + 400 + 900)/20 = 100 et σ = 10.
:::

::: retenir
σ est la racine carrée de la moyenne des carrés des écarts : plus σ est petit, plus la série est régulière.
:::

## 🧱 Classes d'amplitudes inégales : c'est l'aire qui compte

Un transporteur classe 180 livraisons selon la distance, en km : 30 dans [0 ; 10[, 50 dans [10 ; 20[, 60 dans [20 ; 40[ et 40 dans [40 ; 80[.
Un rectangle de hauteur 60 au-dessus de [20 ; 40[ serait énorme, parce que la classe est deux fois plus large. Comment dessiner un **histogramme** (un rectangle par classe) qui ne trompe pas ?

::: propriete
Quand les classes n'ont pas toutes la même amplitude, l'effectif de chaque classe est proportionnel à l'**aire** de son rectangle. On choisit donc une unité d'aire, et non une unité de longueur sur l'axe des effectifs.
:::

::: figure Un carreau représente 10 livraisons : on compte les carreaux de chaque rectangle
<svg viewBox="0 0 234 210"><title>Distances de 180 livraisons, classes d&#x27;amplitudes inégales</title><line x1="14" y1="174" x2="14" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="37.3" y1="174" x2="37.3" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="60.7" y1="174" x2="60.7" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="84" y1="174" x2="84" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="107.3" y1="174" x2="107.3" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="130.7" y1="174" x2="130.7" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="154" y1="174" x2="154" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="177.3" y1="174" x2="177.3" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="200.7" y1="174" x2="200.7" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="224" y1="174" x2="224" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="174" x2="224" y2="174" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="150.7" x2="224" y2="150.7" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="127.3" x2="224" y2="127.3" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="104" x2="224" y2="104" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="80.7" x2="224" y2="80.7" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="57.3" x2="224" y2="57.3" stroke="#cbd5e1" stroke-width="0.9"/><line x1="14" y1="34" x2="224" y2="34" stroke="#cbd5e1" stroke-width="0.9"/><rect x="14" y="104" width="23.3" height="70" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.6"/><rect x="37.3" y="57.3" width="23.3" height="116.7" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.6"/><rect x="60.7" y="104" width="46.7" height="70" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.6"/><rect x="107.3" y="150.7" width="93.3" height="23.3" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.6"/><line x1="14" y1="174" x2="224" y2="174" stroke="#0f172a" stroke-width="1.6"/><text x="14" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="37.3" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="60.7" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="107.3" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="200.7" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><text x="117" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">distance (km)</text><rect x="14" y="6" width="16" height="16" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.4"/><text x="37" y="18" text-anchor="start" font-size="11.5" font-weight="700" fill="#0f172a">1 carreau = 10 livraisons</text></svg>
:::

::: exemple Construire puis relire l'histogramme

1. Un carreau mesure 10 km de large et vaut 10 livraisons.
2. [20 ; 40[ a 60 livraisons, donc 6 carreaux. Il en faut 2 en largeur, donc la hauteur est 6/2 = 3.
3. [40 ; 80[ a 40 livraisons, donc 4 carreaux sur 4 de large : la hauteur est 1.
4. Contrôle par lecture : 3 + 5 + 6 + 4 = 18 carreaux, soit bien 180 livraisons.

:::

::: piege Lire la hauteur comme un effectif
**Erreur : « [0 ; 10[ et [20 ; 40[ ont la même hauteur 3, donc le même effectif ».** Cela tente car c'est vrai quand les classes sont égales. Ici la seconde est deux fois plus large, donc elle contient deux fois plus de livraisons : 60 contre 30.
:::

::: propriete
Le rectangle le plus haut n'est donc pas toujours celui du plus grand effectif : [10 ; 20[ est le plus haut avec 50 livraisons, mais [20 ; 40[ en compte 60. Si toutes les amplitudes sont égales, la hauteur redevient proportionnelle à l'effectif.
:::

::: verifie À toi : une classe de plus
On ajoute 45 livraisons dans [80 ; 110[, à la même échelle. Quelle est la hauteur du rectangle ?

---

45 livraisons font 4,5 carreaux. La classe a 30 km d'amplitude, soit 3 carreaux de large : la hauteur est 4,5/3 = 1,5 carreau.
:::

::: retenir
Effectif = aire : hauteur du rectangle × largeur de la classe, dans l'unité choisie.
:::

## 💻 Tableur et calculatrice : faire calculer, puis contrôler

Une plateforme d'appels a noté huit durées, en minutes, dans les cellules A2 à A9 : 4, 6, 7, 9, 10, 12, 15, 17.
Quelles formules donnent en un instant la moyenne, l'écart type et les quartiles ?

| Formule              | Ce qu'elle affiche                            |
| -------------------- | --------------------------------------------- |
| =MOYENNE(A2:A9)      | la moyenne X̄                                  |
| =ECARTYPEP(A2:A9)    | l'écart type σ                                |
| =QUARTILE(A2:A9 ; 1) | le premier quartile                           |
| =QUARTILE(A2:A9 ; 2) | le deuxième quartile, c'est-à-dire la médiane |
| =QUARTILE(A2:A9 ; 3) | le troisième quartile                         |

::: exemple Les huit appels

1. =MOYENNE(A2:A9) affiche 10, car 80/8 = 10.
2. =ECARTYPEP(A2:A9) affiche environ 4,18 : c'est √(140/8).
3. =QUARTILE(A2:A9 ; 2) affiche 9,5, la moyenne des 4ᵉ et 5ᵉ valeurs.
4. =QUARTILE(A2:A9 ; 1) affiche 6,75, alors que notre définition donne la 2ᵉ valeur, 6 : le tableur calcule une valeur intermédiaire entre deux données. Les deux résultats sont voisins.

:::

::: piege Oublier les effectifs
Les valeurs 2, 4, 6, 10 sont en A2:A5 et leurs effectifs 4, 1, 3, 2 en B2:B5. **Erreur : =MOYENNE(A2:A5)**, qui affiche 5,5. Cela tente car les valeurs sont bien là. Mais le tableur compte chaque cellule une fois : la vraie moyenne est 5.
:::

::: methode Bien utiliser l'outil

- Au tableur, ces formules s'appliquent à la liste de toutes les données, une cellule par individu. Il n'est pas nécessaire de la ranger.
- À la calculatrice, en mode statistique, on entre chaque valeur avec son effectif, puis on affiche X̄, σ et n.
- On contrôle toujours n : il doit être égal à l'effectif total.
- Le graphique en barres d'un tableur donne à toutes les barres la même largeur : il est faux pour des classes d'amplitudes inégales.

:::

::: verifie À toi : des données en désordre
Les cellules C2 à C6 contiennent 12, 5, 9, 20, 7. Qu'affiche =QUARTILE(C2:C6 ; 2) ?

---

C'est la médiane, et le tableur range lui-même les valeurs : 5, 7, 9, 12, 20. Il affiche 9, qui n'est pas ici la moyenne (10,6).
:::

::: retenir
=MOYENNE, =ECARTYPEP et =QUARTILE travaillent sur la liste complète des données, pas sur un tableau d'effectifs.
:::

> 🏆 Tu sais résumer mille tickets en quelques nombres : où est le centre, qui est dans quel quart, et à quel point les données se dispersent. Le prochain registre compte les possibilités et laisse agir le hasard.
