# 🏪 Les pourcentages : le comptoir des coefficients

> 💡 « Un pourcentage ne s'ajoute pas à un prix : il le multiplie. Trouve le bon coefficient, et le prix obéit. »

## 🎯 Valeur approchée, notation scientifique et arrondi

Un artisan doit couper une dalle carrée de 11 m². Son côté mesure √11 mètres et la calculatrice affiche 3,31662479.
Quel nombre doit-il noter sur son plan pour être précis au centimètre ?

::: definition
Un **encadrement** d'un nombre x est la donnée de deux réels a et b tels que a ≤ x ≤ b. Le réel positif b − a est l'**amplitude** de l'encadrement.

L'**arrondi** de x à 10⁻² près est le nombre à deux chiffres après la virgule le plus proche de x ; à 10⁻¹ près, un seul chiffre après la virgule.

La **notation scientifique** d'un nombre est l'écriture a × 10ⁿ, où n est un entier relatif et où le décimal a n'a qu'un chiffre avant la virgule, différent de 0.
:::

::: exemple Le côté de la dalle

1. 3,31 ≤ √11 ≤ 3,32 : on garde deux chiffres après la virgule, puis on ajoute 0,01. L'amplitude est 3,32 − 3,31 = 10⁻².
2. Arrondi à 10⁻² près : le chiffre qui suit 3,31 est 6, donc √11 est plus proche de 3,32. L'artisan note 3,32 m.
3. Arrondi à 10⁻¹ près : le chiffre qui suit 3,3 est 1, donc on garde 3,3.

:::

::: piege Couper au lieu d'arrondir
**Erreur : « √11 ≈ 3,31, car je garde deux chiffres ».** Cela tente, car 3,31 est bien le début de l'affichage. Mais couper donne seulement la borne basse de l'encadrement : c'est le chiffre suivant, ici 6, qui décide de monter à 3,32.
:::

::: methode Arrondir à un rang donné

1. On conserve les chiffres jusqu'au rang demandé et on regarde **le seul chiffre suivant**.
2. S'il est inférieur ou égal à 4, on garde le nombre obtenu ; sinon, on ajoute 1 au dernier chiffre conservé.

Cas limites : si le dernier chiffre conservé est 9, il y a une retenue (2,697 arrondi au centième donne 2,70). Au-dessus de l'unité, on complète par des zéros : 26 814 arrondi à 10³ près donne 27 000. Dans un calcul à plusieurs étapes, on n'arrondit qu'une fois, à la fin.
:::

::: verifie À toi : un très grand nombre
La population d'un pays est de 9 888 400 habitants (valeur d'illustration). Donner sa notation scientifique, puis son arrondi à 10⁵ près.

---

La virgule se place après le premier 9, ce qui fait 6 rangs : 9,8884 × 10⁶. À 10⁵ près, on conserve 98 centaines de mille ; le chiffre suivant est 8, donc on ajoute 1 : 9 900 000. C'est un **ordre de grandeur** : une valeur simple, suffisante pour se représenter la quantité.
:::

::: retenir
Pour arrondir, seul le chiffre qui suit le rang demandé décide : de 0 à 4 on garde, de 5 à 9 on ajoute 1.
:::

## 🧺 Pourcentage d'une quantité

Une coopérative agricole compte 640 adhérents. 65 % d'entre eux cultivent l'olivier et, parmi ces oléiculteurs, 25 % pressent leur huile sur place.
Combien pressent leur huile, et quelle part de toute la coopérative représentent-ils ?

::: propriete
Si une grandeur x vaut t % d'une grandeur y, alors :

x = (t/100) × y
:::

::: figure Les activités des 640 adhérents : les trois parts forment le tout, donc 65 + 20 + 15 = 100
<svg viewBox="0 0 300 216"><title>Diagramme circulaire des activités des 640 adhérents : olivier 65 %, céréales 20 %, élevage 15 %</title><path d="M150 108 L150.0 24.0 A84 84 0 1 1 82.0 157.4 Z" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><path d="M150 108 L82.0 157.4 A84 84 0 0 1 82.0 58.6 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><path d="M150 108 L82.0 58.6 A84 84 0 0 1 150.0 24.0 Z" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="191.0" y="125.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Olivier</text><text x="191.0" y="139.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">65 %</text><text x="96.0" y="105.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Céréales</text><text x="96.0" y="119.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 %</text><text x="124.6" y="55.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Élevage</text><text x="124.6" y="69.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15 %</text></svg>
:::

Le disque entier est y, chaque secteur est un x : si un taux manque, on le trouve en retranchant les autres de 100.

::: exemple De la coopérative au pressoir

1. Oléiculteurs : 0,65 × 640 = 416, car la base des 65 % est toute la coopérative.
2. Ceux qui pressent : 0,25 × 416 = 104, car la base des 25 % est le groupe des oléiculteurs.
3. Leur part dans la coopérative : 104/640 = 0,1625, soit 16,25 %. On retrouve 0,65 × 0,25 : un pourcentage de pourcentage se calcule par un produit.

:::

::: piege Oublier de quoi on prend le pourcentage
**Erreur : « 25 % pressent leur huile, donc 0,25 × 640 = 160 personnes ».** Cela tente, car 640 est le premier nombre de l'énoncé. Mais les 25 % portent sur les seuls oléiculteurs : la base est 416, pas 640.
:::

::: methode Trois questions, une seule formule

- Calculer t % de y : on multiplie, x = (t/100) × y.
- Exprimer x en pourcentage de y : on divise par la base, t = (x/y) × 100. Ainsi, le **taux de scolarisation** compare la population scolarisée à la population totale.
- Retrouver la base y : y = x/(t/100).

Cas limite : un pourcentage dépasse 100 quand x est plus grand que sa base. 90 DT représentent 150 % de 60 DT.
:::

::: verifie À toi : retrouver la base
Dans un club de sport, 48 membres ont choisi l'abonnement annuel, soit 32 % des membres. Combien le club a-t-il de membres ?

---

48 est la part x et l'on cherche la base y : 48 = 0,32 × y, donc y = 48/0,32 = 150. Contrôle : 0,32 × 150 = 48.
:::

::: retenir
Avant tout calcul, nommer la base : x = (t/100) × y, et y est la grandeur qui suit « pour cent de ».
:::

## 🏷️ Diminuer de t % : le coefficient 1 − t/100

Un magasin accorde 15 % de remise sur une paire de chaussures à 84 DT. Le caissier tape une seule opération : 84 × 0,85.
D'où vient ce 0,85 ?

::: definition
Diminuer une grandeur de t %, c'est la multiplier par (1 − t/100).

Ce nombre est le **coefficient multiplicateur** associé à la diminution de t %.
:::

::: exemple Les chaussures, puis un cartable

1. La remise vaut (15/100) × 84 = 12,600 DT, donc on paie 84 − 12,600 = 71,400 DT.
2. En une fois : 84 − 0,15 × 84 = 84 × (1 − 0,15) = 84 × 0,85 = 71,400 DT, car 84 est en facteur. On garde 85 % du prix.
3. Sens inverse : après la même remise de 15 %, un cartable coûte 47,600 DT. Le prix de départ P vérifie P × 0,85 = 47,600, donc P = 47,600/0,85 = 56 DT.

:::

::: piege Confondre « 15 % de » et « 15 % de moins »
**Erreur : « avec 15 % de remise, le prix est 84 × 0,15 = 12,600 DT ».** Cela tente, car 15 % s'écrit bien 0,15. Mais 12,600 DT est la remise, pas le prix : quand on retire 15 %, il reste 85 %, et c'est 0,85 qui donne le prix payé.
:::

::: propriete
Le coefficient k d'une diminution est compris entre 0 et 1, et le taux se retrouve par t = (1 − k) × 100.

Cas limites : une baisse de 0,8 % a pour coefficient 0,992 ; une baisse de 100 % a pour coefficient 0, il ne reste rien. Avec deux prix, le taux de la baisse est (baisse/prix de départ) × 100. De 84 DT à 63 DT : 21/84 = 0,25, soit 25 %.
:::

::: verifie À toi : le prix d'avant
Un manteau soldé à −35 % est payé 104 DT. Quel était son prix avant les soldes ?

---

Le coefficient de la baisse est 1 − 0,35 = 0,65, et il multiplie le prix de départ. Donc P = 104/0,65 = 160 DT. Ajouter 35 % à 104 DT donnerait 140,400 DT : les 35 % se comptent sur 160 DT, pas sur 104 DT.
:::

::: retenir
Baisser de t %, c'est multiplier par 1 − t/100 ; pour remonter au prix de départ, on divise par ce coefficient.
:::

## 🧾 Augmenter de t % : le coefficient 1 + t/100 et la TVA

Une imprimante est affichée 450 DT **hors taxe (HT)**. À la caisse, on ajoute la **TVA** (taxe sur la valeur ajoutée), ici de 18 % : on paie le prix **toutes taxes comprises (TTC)**.
18 % est le taux de ce chapitre ; il dépend du produit et il peut changer : l'énoncé le donne toujours.
Combien paie-t-on, et comment retrouver le prix HT quand on ne connaît que le prix TTC ?

::: definition
Augmenter une grandeur de t %, c'est la multiplier par (1 + t/100).

Ce nombre est le **coefficient multiplicateur** associé à l'augmentation de t %.
:::

::: exemple De HT à TTC, puis de TTC à HT

1. Une TVA de 18 % est une augmentation de 18 % du prix HT : le coefficient est 1 + 0,18 = 1,18.
2. Prix TTC de l'imprimante : 450 × 1,18 = 531 DT, dont 81 DT de taxe.
3. Un écran coûte 767 DT TTC. Son prix HT vérifie HT × 1,18 = 767, donc HT = 767/1,18 = 650 DT.

:::

::: piege Retirer 18 % du prix TTC
**Erreur : « HT = 767 × 0,82 = 628,940 DT ».** Cela tente, car on a ajouté 18 % et l'on croit les enlever. Mais la TVA est 18 % du prix HT, pas du prix TTC : on défait une multiplication par 1,18 en divisant par 1,18.
:::

::: propriete
Le coefficient k d'une augmentation est supérieur à 1, et le taux se retrouve par t = (k − 1) × 100.

Cas limite : augmenter de 100 %, c'est multiplier par 2, donc doubler. Avec deux valeurs, le taux de la hausse est (hausse/valeur de départ) × 100. Un salaire qui passe de 1 250 DT à 1 300 DT augmente de 50/1 250 = 0,04, soit 4 %. De même, un capital placé un an à 4 % est multiplié par 1,04.
:::

::: verifie À toi : la part de la taxe
Une facture s'élève à 318,600 DT TTC, avec une TVA de 18 %. Quel est le montant de la taxe ?

---

On retrouve d'abord le prix HT : 318,600/1,18 = 270 DT. La taxe est la différence : 318,600 − 270 = 48,600 DT. Contrôle : 18 % de 270 font bien 48,600 DT.
:::

::: retenir
Augmenter de t %, c'est multiplier par 1 + t/100 ; du TTC au HT, on divise par 1 + t/100.
:::

## 🔁 Variations successives

Un séjour à Djerba coûte 250 DT au printemps. En été son prix augmente de 20 %, puis en octobre il baisse de 20 %.
A-t-il retrouvé son prix du printemps ?

::: exemple Le séjour, étape par étape

| Étape     | Coefficient | Prix   |
| --------- | ----------- | ------ |
| Printemps |             | 250 DT |
| Été       | 1,2         | 300 DT |
| Octobre   | 0,8         | 240 DT |

1. Été : 250 × 1,2 = 300 DT.
2. Octobre : 300 × 0,8 = 240 DT, car les 20 % de baisse se calculent sur 300 DT, le nouveau prix.
3. En une fois : 250 × 1,2 × 0,8 = 250 × 0,96. Le coefficient 0,96 est inférieur à 1 : au total, le prix a baissé de 4 %.

:::

::: piege Additionner les taux
**Erreur : « + 20 % puis − 20 %, cela fait 0 % ».** Cela tente, car les deux taux ont la même taille. Mais ils n'ont pas la même base : 20 % de 250 font 50 DT, 20 % de 300 font 60 DT. Ce sont les coefficients qui se combinent, par un produit.
:::

::: propriete
Pour obtenir la valeur finale d'une grandeur qui a subi plusieurs variations, on multiplie la valeur initiale par le **produit des coefficients multiplicateurs** de ces variations. Ce produit est le **coefficient multiplicateur de variation**.

Cas limite : l'ordre des variations ne change pas le résultat, puisque l'ordre des facteurs ne change pas un produit.
:::

::: exemple Un taux global, puis un prix de départ

1. Hausse de 30 %, baisse de 5 %, baisse de 20 % : 1,3 × 0,95 × 0,8 = 0,988. Comme 1 − 0,988 = 0,012, la variation finale est une baisse de 1,2 %.
2. Après + 25 % puis + 4 %, un objet coûte 65 DT. Le produit est 1,25 × 1,04 = 1,3, donc le prix de départ était 65/1,3 = 50 DT : on divise par le produit, en une seule fois.

:::

::: verifie À toi : hausse puis baisse
Le chiffre d'affaires (le total des ventes) d'une boutique augmente de 25 % une année, puis baisse de 12 % l'année suivante. Quelle est la variation sur les deux ans ?

---

On multiplie les coefficients : 1,25 × 0,88 = 1,1. Le chiffre d'affaires a augmenté de 10 % en tout. 25 − 12 = 13 % serait faux, car les 12 % se calculent sur une valeur déjà augmentée.
:::

::: retenir
Des variations qui se suivent se multiplient : produit des coefficients, jamais somme des taux.
:::

## 🔍 Retrouver un taux inconnu

Un abonnement passe de 50 DT à 72 DT après deux augmentations de même taux.
Quel est ce taux ?

::: exemple Deux hausses égales

1. On note x le taux, en %. Chaque hausse multiplie par 1 + x/100, donc 50 × (1 + x/100)² = 72.
2. On isole le carré : (1 + x/100)² = 72/50 = 1,44.
3. 1 + x/100 est positif, donc 1 + x/100 = √1,44 = 1,2, et x = 20. Chaque hausse était de 20 %.

:::

::: piege Partager le taux global en deux
**Erreur : « le prix a augmenté de 44 %, donc chaque hausse était de 22 % ».** Cela tente, car il y a deux hausses égales. Mais 1,22 × 1,22 = 1,4884 : le prix serait de 74,420 DT. Le coefficient global est un carré, on prend sa racine.
:::

::: propriete
Si a est un réel strictement positif, les solutions de l'équation x² = a sont √a et −√a. Cas limite : un coefficient multiplicateur n'est jamais négatif, donc ici on écarte −√a.
:::

::: exemple Une hausse qui compense, une baisse qui manque

1. Un prix a baissé de 60 %. Pour retrouver le prix de départ, il faut un coefficient k tel que 0,4 × k = 1, donc k = 1/0,4 = 2,5 : une hausse de 150 %.
2. Après une baisse de 20 %, une seconde baisse porte la baisse totale à 40 %. On veut 0,8 × k = 0,6, donc k = 0,6/0,8 = 0,75 : la seconde baisse est de 25 %, et non de 20 %.

:::

::: methode Le coefficient qui manque

1. On traduit chaque variation par son coefficient, et la variation totale par le coefficient global.
2. On écrit : produit des coefficients = coefficient global.
3. On calcule le coefficient inconnu par une division (ou une racine carrée si deux taux sont égaux), puis on revient au taux.

:::

::: verifie À toi : deux années égales
En deux ans, avec le même taux chaque année, les ventes d'un site ont augmenté de 69 %. Quel est ce taux annuel ?

---

Le coefficient global est 1,69 et c'est un carré : (1 + x/100)² = 1,69, avec 1 + x/100 positif. Donc 1 + x/100 = 1,3 et x = 30 : le taux est de 30 % par an, pas 34,5 %.
:::

::: retenir
Pour retrouver un taux, on cherche d'abord le coefficient : on divise, ou on prend la racine carrée, puis on retire 1.
:::

## 📈 Séries chronologiques et indice base 100

Un atelier et une usine publient leurs chiffres d'affaires, en milliers de DT (valeurs d'illustration).
Laquelle des deux entreprises a le mieux progressé depuis 2020, alors que l'usine est bien plus grosse ?

::: definition
Une **série chronologique** donne les valeurs d'une même grandeur à des dates successives. On choisit une **année de base** b. Si C est le coefficient multiplicateur qui fait passer de l'année b à l'année n, alors :

I = C × 100

est l'**indice** de l'année n, base 100 en l'année b.
:::

| Année               | 2020 | 2021 | 2022 | 2023 |
| ------------------- | ---- | ---- | ---- | ---- |
| Atelier (milliers)  | 80   | 100  | 112  | 84   |
| Usine (milliers)    | 500  | 540  | 600  | 630  |
| Indice de l'atelier | 100  | 125  | 140  | 105  |
| Indice de l'usine   | 100  | 108  | 120  | 126  |

::: figure Indices des chiffres d'affaires, base 100 en 2020 : l'atelier mène jusqu'en 2022, l'usine finit devant
<svg viewBox="0 0 330 236"><title>Indices base 100 en 2020 des chiffres d'affaires : atelier 100, 125, 140, 105 ; usine 100, 108, 120, 126</title><line x1="38.0" y1="210.0" x2="316.0" y2="210.0" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="214.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><line x1="38.0" y1="196.4" x2="316.0" y2="196.4" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="182.9" x2="316.0" y2="182.9" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="186.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">90</text><line x1="38.0" y1="169.3" x2="316.0" y2="169.3" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="155.7" x2="316.0" y2="155.7" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="159.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="38.0" y1="142.1" x2="316.0" y2="142.1" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="128.6" x2="316.0" y2="128.6" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="132.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">110</text><line x1="38.0" y1="115.0" x2="316.0" y2="115.0" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="101.4" x2="316.0" y2="101.4" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="105.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">120</text><line x1="38.0" y1="87.9" x2="316.0" y2="87.9" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="74.3" x2="316.0" y2="74.3" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="78.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">130</text><line x1="38.0" y1="60.7" x2="316.0" y2="60.7" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="47.1" x2="316.0" y2="47.1" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="51.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">140</text><line x1="38.0" y1="33.6" x2="316.0" y2="33.6" stroke="#e2e8f0" stroke-width="0.9"/><line x1="38.0" y1="20.0" x2="316.0" y2="20.0" stroke="#94a3b8" stroke-width="0.9"/><text x="33.0" y="24.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">150</text><line x1="38.0" y1="210.0" x2="316.0" y2="210.0" stroke="#0f172a" stroke-width="1.4"/><line x1="38.0" y1="210.0" x2="38.0" y2="12.0" stroke="#0f172a" stroke-width="1.4"/><text x="8.0" y="11.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Indice</text><line x1="50.0" y1="207.0" x2="50.0" y2="213.0" stroke="#0f172a" stroke-width="1.4"/><text x="50.0" y="227.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2020</text><line x1="134.7" y1="207.0" x2="134.7" y2="213.0" stroke="#0f172a" stroke-width="1.4"/><text x="134.7" y="227.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2021</text><line x1="219.3" y1="207.0" x2="219.3" y2="213.0" stroke="#0f172a" stroke-width="1.4"/><text x="219.3" y="227.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2022</text><line x1="304.0" y1="207.0" x2="304.0" y2="213.0" stroke="#0f172a" stroke-width="1.4"/><text x="304.0" y="227.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2023</text><polyline points="50.0,155.7 134.7,87.9 219.3,47.1 304.0,142.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="50.0" cy="155.7" r="3.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="134.7" cy="87.9" r="3.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="219.3" cy="47.1" r="3.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="304.0" cy="142.1" r="3.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><polyline points="50.0,155.7 134.7,134.0 219.3,101.4 304.0,85.1" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="6 4"/><circle cx="50.0" cy="155.7" r="3.8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="134.7" cy="134.0" r="3.8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="219.3" cy="101.4" r="3.8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="304.0" cy="85.1" r="3.8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="219.3" y="36.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Atelier</text><text x="304.0" y="71.6" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Usine</text></svg>
:::

Chaque point a pour ordonnée l'indice du tableau. L'axe commence à 80 et non à 0 : les écarts paraissent plus grands qu'ils ne sont.

::: exemple Lire et calculer avec des indices

1. Atelier en 2022 : C = 112/80 = 1,4, donc I = 140. Lecture : le chiffre d'affaires a augmenté de 40 % depuis 2020.
2. De 2022 à 2023, on change d'année de départ : le coefficient est 105/140 = 0,75, soit une baisse de 25 %. On retrouve 84/112.
3. Retour à la valeur : si l'usine atteint l'indice 130 en 2024, son chiffre d'affaires sera 500 × 130/100 = 650 milliers de DT.

:::

::: piege Soustraire deux indices
**Erreur : « de 140 à 105, l'atelier a perdu 35 % ».** Cela tente, car 140 − 105 = 35. Mais ces 35 se comptent par rapport à 2020, l'année de base. Par rapport à 2022, on divise : 105/140 = 0,75, donc 25 % de baisse.
:::

::: propriete
L'indice mesure le chemin parcouru depuis l'année de base, pas la taille : indice 140 et 112 milliers de DT pour l'atelier, indice 120 et 600 milliers de DT pour l'usine. Au-dessus de 100, c'est une hausse depuis la base ; au-dessous, une baisse. Cas limite : l'indice 200 signifie que la valeur a doublé, soit une hausse de 100 %, pas de 200 %.
:::

::: verifie À toi : retrouver la base
Une récolte de 54 tonnes a l'indice 75, base 100 en 2018 (valeurs d'illustration). Quelle était la récolte de 2018 ?

---

L'indice 75 correspond au coefficient 0,75, qui multiplie la valeur de la base : 54 = 0,75 × V, donc V = 54/0,75 = 72 tonnes. La récolte a baissé de 25 % depuis 2018.
:::

::: retenir
Indice = 100 × valeur de l'année/valeur de la base ; entre deux autres années, on divise les indices, on ne les soustrait pas.
:::

## 💻 Calculer des indices au tableur

Avec quatre années, la calculatrice suffit. Avec quarante, on laisse faire le tableur : on écrit une formule une fois, puis on la recopie vers le bas.
Comment l'écrire pour qu'elle reste juste à chaque ligne ?

::: definition
Une formule commence par = et cite des cellules, comme B2 (colonne B, ligne 2). Quand on recopie vers le bas, B2 devient B3, B4…

`$B$2` est une **référence absolue** : les signes $ bloquent la cellule, qui ne change pas à la recopie.
:::

|       | A     | B       | C      | D             |
| ----- | ----- | ------- | ------ | ------------- |
| **1** | Année | Atelier | Indice | Évolution (%) |
| **2** | 2020  | 80      | 100    |               |
| **3** | 2021  | 100     | 125    | 25            |
| **4** | 2022  | 112     | 140    | 12            |
| **5** | 2023  | 84      | 105    | −25           |

::: exemple Deux colonnes, deux formules

1. En C2, on écrit `=B2/$B$2*100` : on divise par B2, la valeur de la base, et le signe * veut dire « multiplié par ».
2. On recopie la formule : en C2, une petite croix noire apparaît dans le coin en bas à droite de la cellule ; on la tire jusqu'à C5. En C4, la formule est `=B4/$B$2*100` et affiche 140 : la base est restée bloquée.
3. En D3, pour l'évolution d'une année à la suivante, on écrit `=B3/B2*100-100`. Ici aucun $, car l'année de départ doit avancer aussi : en D5, on obtient `=B5/B4*100-100`, qui affiche −25.

:::

::: piege Oublier les $
**Erreur : écrire `=B2/B2*100` en C2, puis recopier.** Cela tente, car C2 affiche bien 100. Mais en C3 la formule devient `=B3/B3*100`, et toute la colonne affiche 100. La cellule de la base doit être bloquée : `$B$2`.
:::

::: methode Bloquer ou laisser avancer

- La donnée est commune à toutes les lignes (valeur de base, taux écrit dans une seule cellule) : on met les $.
- La donnée change à chaque ligne : on ne met pas de $.

Pour le graphique, on sélectionne les données, on choisit « nuages de points » à points reliés, puis les années pour les x et les indices pour les y.
:::

::: verifie À toi : changer de base
On veut maintenant les indices base 100 en 2022, avec les mêmes données. Quelle formule écrire en C2, et qu'affiche alors C4 ?

---

La valeur de 2022 est en B4, et c'est elle qu'il faut bloquer : `=B2/$B$4*100`. En C4, la formule recopiée est `=B4/$B$4*100` : elle affiche 100, car 2022 est devenue l'année de base.
:::

::: retenir
Dans une formule recopiée, $ bloque ce qui est commun à toutes les lignes ; le reste avance tout seul.
:::

> 🏆 Le comptoir est à toi : prix, taxes, hausses, baisses et indices se lisent tous avec la même clé, le coefficient multiplicateur.
