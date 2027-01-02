# ⚖️ Proportion et partages proportionnels : la balance des parts

> 💡 « Partager juste, ce n'est pas donner autant à chacun : c'est garder le même rapport pour tous. »

## 📋 Reconnaître un tableau de proportionnalité

Une papeterie affiche trois prix de gros : 6 cahiers pour 10,800 DT, 10 cahiers pour 18 DT et 25 cahiers pour 42,500 DT.
Paie-t-on chaque cahier au même prix, quelle que soit la quantité ?

::: definition
Un tableau de deux lignes est un **tableau de proportionnalité** si les quotients des nombres d'une même colonne sont égaux.

On dit alors que les nombres d'une ligne sont **respectivement proportionnels** à ceux de l'autre ligne.
:::

| Nombre de cahiers        | 6    | 10  | 25   |
| ------------------------ | ---- | --- | ---- |
| Prix (DT)                | 10,8 | 18  | 42,5 |
| Quotient (DT par cahier) | 1,8  | 1,8 | 1,7  |

::: exemple Les prix de la papeterie

1. On divise toujours dans le même sens, ici prix par nombre de cahiers : le quotient est alors le prix d'un cahier.
2. 10,8/6 = 1,8 et 18/10 = 1,8 : 10,8 et 18 sont respectivement proportionnels à 6 et 10.
3. 42,5/25 = 1,7, et non 1,8. Une seule colonne différente suffit : le tableau entier n'est pas un tableau de proportionnalité. À partir d'une certaine quantité, le cahier coûte moins cher.

:::

::: piege Comparer des écarts au lieu de quotients
**Erreur : « 3, 5, 8 et 7, 9, 12 sont proportionnels, car on ajoute 4 à chaque fois ».** Cela tente, car la règle est bien la même dans chaque colonne. Mais 7/3 ≈ 2,33, 9/5 = 1,8 et 12/8 = 1,5 : les quotients diffèrent. La proportionnalité multiplie, elle n'ajoute pas.
:::

::: propriete
Quand tous les prix d'un rayon subissent la même remise, les nouveaux prix sont proportionnels aux anciens : le quotient commun est le coefficient multiplicateur.

Cas limite : un tableau qui n'est pas de proportionnalité peut se couper en plusieurs tableaux qui le sont, en regroupant les colonnes de même quotient.
:::

::: verifie À toi : trier un rayon soldé
Quatre articles coûtaient 40, 90, 150 et 60 DT. Après les soldes, ils coûtent 32, 72, 105 et 42 DT. Combien de tableaux de proportionnalité peut-on former, au moins ?

---

On divise le nouveau prix par l'ancien : 32/40 = 0,8 et 72/90 = 0,8, mais 105/150 = 0,7 et 42/60 = 0,7. Il faut deux tableaux, un pour chaque coefficient : les deux premiers articles ont baissé de 20 %, les deux autres de 30 %.
:::

::: retenir
Pour tester la proportionnalité, on calcule le quotient de chaque colonne, toujours dans le même sens : tous égaux, ou ce n'est pas proportionnel.
:::

## ⚖️ La proportion : égalité de deux rapports

Deux maçons préparent du mortier. Le premier mélange 12 kg de ciment et 30 kg de sable, le second 18 kg de ciment et 45 kg de sable.
Font-ils le même mortier, et peut-on le vérifier sans aucune division ?

::: definition
Soit a, b, c et d des réels tels que b ≠ 0 et d ≠ 0. a et c sont respectivement proportionnels à b et d si et seulement si a/b = c/d.

Cette égalité de deux rapports s'appelle une **proportion**. a et d sont ses **termes extrêmes**, b et c ses **termes moyens**.
:::

::: exemple Les deux mortiers

1. 12/30 = 0,4 et 18/45 = 0,4 : on met 0,4 kg de ciment par kg de sable dans les deux cas. C'est le même mortier.
2. Dans la proportion 12/30 = 18/45, les extrêmes sont 12 et 45, les moyens sont 30 et 18.
3. Sans division : 12 × 45 = 540 et 30 × 18 = 540. Le produit des extrêmes est égal au produit des moyens.

:::

::: piege Multiplier les mauvais termes
**Erreur : vérifier 12/30 = 18/45 en comparant 12 × 18 et 30 × 45.** Cela tente, car on multiplie en suivant les lignes. Mais 216 et 1 350 ne prouvent rien : on multiplie un numérateur par le dénominateur de l'autre rapport.
:::

::: propriete
Soit a, b, c et d quatre réels tels que b ≠ 0 et d ≠ 0. Les écritures a/b = c/d et ad = bc sont équivalentes.

En effet, si a/b = c/d, on multiplie les deux membres par bd et l'on obtient ad = bc ; si ad = bc, on divise les deux membres par bd et l'on retrouve a/b = c/d.

Cas limite : si b = 0 ou d = 0, le rapport n'existe pas, même si les deux produits sont égaux. Si les quatre nombres sont non nuls, ad = bc donne aussi a/c = b/d : on peut échanger les moyens.
:::

::: verifie À toi : l'inconnue au dénominateur
Trouver le réel x non nul tel que 7,5/x = 3/8.

---

Le produit des extrêmes est égal au produit des moyens : 7,5 × 8 = 3 × x, donc 60 = 3x et x = 20. Contrôle : 7,5/20 = 0,375 et 3/8 = 0,375.
:::

::: retenir
a/b = c/d équivaut à ad = bc, avec b ≠ 0 et d ≠ 0 : produit des extrêmes = produit des moyens.
:::

## 🏹 La règle de trois

Un traiteur paie 57,600 DT pour 24 kg de semoule. Il lui en faut maintenant 35 kg, au même prix le kilo.
Combien va-t-il payer ?

::: exemple La semoule du traiteur

1. On écrit une flèche par ligne, avec les mêmes unités l'une sous l'autre : 24 → 57,6 puis 35 → x.
2. « Au même prix le kilo » veut dire que 24 et 35 sont proportionnels à 57,6 et x, donc 24/57,6 = 35/x.
3. Produit des extrêmes et des moyens : 24 × x = 35 × 57,6, donc x = (35 × 57,6)/24 = 84. Il paie 84 DT.
4. Sens inverse, avec 108 DT : 57,6 → 24 et 108 → y, donc y = (108 × 24)/57,6 = 45 kg. On place l'inconnue au bout de la seconde flèche.

:::

::: propriete Règle de trois
Soit a, b et c trois réels non nuls. Pour déterminer x tel que a et b sont proportionnels à c et x, on écrit a → c puis b → x, et l'on a :

x = (b × c)/a
:::

::: piege Ajouter la différence
**Erreur : « 11 kg de plus, donc 57,6 + 11 = 68,600 DT ».** Cela tente, car 35 = 24 + 11. Mais chaque kilo de plus coûte 2,400 DT, pas 1 DT : on ne peut pas ajouter des kilos à des dinars. Le rapport se garde par un produit, pas par une somme.
:::

::: methode Bien poser les flèches

1. Même unité dans chaque colonne : on convertit avant d'écrire (1 h 10 min = 70 min, 1 m³ = 1 000 L).
2. La ligne connue en haut, l'inconnue en bas à droite.
3. On multiplie les deux nombres voisins de x, puis on divise par le troisième.

Cas limite : si la réponse doit être un entier, le contexte décide. 150 kg de sable à raison de 40 kg par sac font 3,75, donc 4 sacs. Une cuve remplie en 3,75 jours l'est au cours du 4e jour.
:::

::: verifie À toi : la pompe
Une pompe débite 45 litres en 18 minutes, toujours au même rythme. Combien de litres débite-t-elle en 1 h 10 min ?

---

On convertit d'abord : 1 h 10 min = 70 min. Puis 18 → 45 et 70 → x, donc x = (70 × 45)/18 = 175 litres. Écrire 1,10 au lieu de 70 mélangerait des heures et des minutes.
:::

::: retenir
a → c, b → x donne x = (b × c)/a, à condition que la situation soit proportionnelle et les unités identiques.
:::

## 📈 Deux grandeurs qui varient proportionnellement

Un four de boulangerie consomme 2,5 kWh par heure. On note E(t) l'énergie consommée, en kWh, en t heures.
Comment connaître la consommation pour n'importe quelle durée, sans refaire un tableau ?

::: definition
Lorsque x et y sont deux grandeurs variables telles que le rapport y/x reste constant, on dit que **y varie proportionnellement à x**.

Si l'on note k ce rapport constant, alors y = kx : toute situation de proportionnalité se traduit par une **application linéaire** x ↦ kx.
:::

::: figure La consommation du four : une droite qui passe par l'origine
<svg viewBox="0 0 320 236"><title>Énergie consommée par le four en fonction de la durée : droite passant par l&#x27;origine, point (6 ; 15)</title><line x1="82" y1="206" x2="82" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="134" y1="206" x2="134" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="186" y1="206" x2="186" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="238" y1="206" x2="238" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="290" y1="206" x2="290" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="170.8" x2="290" y2="170.8" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="135.6" x2="290" y2="135.6" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="100.4" x2="290" y2="100.4" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="65.2" x2="290" y2="65.2" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="30" x2="290" y2="30" stroke="#cbd5e1" stroke-width="0.9"/><line x1="30" y1="206" x2="290" y2="206" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="206" x2="30" y2="30" stroke="#0f172a" stroke-width="1.6"/><text x="30" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="82" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="134" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="186" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="238" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="290" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="25" y="174.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="25" y="139.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="25" y="104.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="25" y="69.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="25" y="34" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><text x="6" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">kWh</text><text x="290" y="233" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">heures</text><line x1="30" y1="206" x2="290" y2="30" stroke="#0f6e56" stroke-width="2.4"/><line x1="186" y1="206" x2="186" y2="100.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="186" y1="100.4" x2="30" y2="100.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="186" cy="100.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

Le nombre 2,5 de la formule est l'énergie consommée en une heure ; les pointillés relient la durée 6 à l'énergie 15.

::: exemple Le four, en théorie et en pratique

1. Le rapport E(t)/t vaut toujours 2,5, donc E(t) = 2,5t. La représentation est une droite passant par l'origine, car E(0) = 0.
2. Pour 6 heures : E(6) = 2,5 × 6 = 15 kWh, comme sur le graphique.
3. En pratique, le four consomme 10 % de plus que la théorie : 15 × 1,1 = 16,5 kWh.

:::

::: piege Croire que « plus… plus… » suffit
**Erreur : « plus un disque est grand, plus son aire est grande, donc l'aire est proportionnelle au rayon ».** Cela tente, car les deux grandeurs augmentent ensemble. Mais l'aire est πr² et le rapport (πr²)/r = πr change avec r. C'est au **carré** du rayon que l'aire est proportionnelle : (πr²)/r² = π, constant.
:::

::: propriete
Si y est proportionnel au carré de x, alors y = kx². Quand x est multiplié par n, y est multiplié par n².

Exemple : le prix d'une dalle de marbre carrée est proportionnel au carré de son côté, et une dalle de 40 cm coûte 24 DT. Pour 60 cm, le côté est multiplié par 1,5, donc le prix par 1,5² = 2,25 : 24 × 2,25 = 54 DT.

Cas limite : un montant fixe casse la proportionnalité, même si le reste est proportionnel.
:::

::: verifie À toi : l'abonnement
Une salle de sport fait payer 20 DT d'inscription, puis 5 DT par séance. Le prix total varie-t-il proportionnellement au nombre de séances ?

---

Pour 4 séances : 20 + 20 = 40 DT, soit 10 DT par séance. Pour 8 séances : 20 + 40 = 60 DT, soit 7,500 DT par séance. Le rapport n'est pas constant, donc non : l'inscription fixe en est la cause.
:::

::: retenir
y varie proportionnellement à x quand y/x est constant ; au carré de x quand c'est y/x² qui est constant.
:::

## 🗺️ Échelle d'un plan, diagramme en demi-disque

Sur le plan d'un magasin, dessiné à l'échelle 1/200, la vitrine mesure 3,5 cm.
Quelle est sa vraie longueur, et que devient une surface mesurée sur ce plan ?

::: definition
L'**échelle** d'un plan est le rapport de la longueur dessinée à la longueur réelle, exprimées dans la même unité.

À l'échelle 1/k, 1 cm du plan représente k cm réels : les longueurs dessinées sont proportionnelles aux longueurs réelles.
:::

::: exemple Le plan du magasin

1. Vitrine : 3,5 × 200 = 700 cm = 7 m. On multiplie par 200 pour passer du plan à la réalité.
2. Un comptoir réel de 4,60 m mesure 460/200 = 2,3 cm sur le plan : on convertit en cm, puis on divise.
3. Trouver une échelle : 18 m sont dessinés par 7,2 cm, donc l'échelle est 7,2/1 800 = 1/250.
4. Une réserve de 7 cm sur 2 cm au plan 1/200 a pour aire 14 cm². En réalité, chaque longueur est multipliée par 200, donc l'aire par 200² = 40 000 : 560 000 cm² = 56 m², car 1 m² = 10 000 cm².

:::

::: piege Oublier de changer d'unité
**Erreur : « 18 m pour 7,2 cm, donc l'échelle est 7,2/18 = 1/2,5 ».** Cela tente, car les deux nombres sont dans l'énoncé. Mais au 1/2,5, ces 18 m seraient dessinés par 7,20 m, pas par 7,2 cm : on a divisé des centimètres par des mètres.
:::

::: figure Modes de paiement d'une boutique (valeurs d'illustration) : 45 % en espèces, 35 % par carte, 20 % par chèque
<svg viewBox="0 0 300 176"><title>Demi-disque des modes de paiement : espèces 81 degrés, carte 63 degrés, chèque 36 degrés</title><path d="M150 150 L30.0 150.0 A120 120 0 0 1 131.2 31.5 Z" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><path d="M150 150 L131.2 31.5 A120 120 0 0 1 247.1 79.5 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><path d="M150 150 L247.1 79.5 A120 120 0 0 1 270.0 150.0 Z" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="89.8" y="98.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Espèces</text><text x="89.8" y="112.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">81°</text><text x="180.3" y="76.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Carte</text><text x="180.3" y="90.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">63°</text><text x="225.3" y="125.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Chèque</text><text x="225.3" y="139.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">36°</text></svg>
:::

::: methode Représenter des pourcentages sur un demi-disque

1. Le demi-disque entier vaut 180° et représente 100 %.
2. Règle de trois : 100 → 180 et p → x, donc x = 1,8 × p. Ici 45 % donnent 81°, 35 % donnent 63° et 20 % donnent 36°.
3. Contrôle : 81 + 63 + 36 = 180.

Cas limite : sur un disque entier, 100 % valent 360° et non 180°.
:::

::: verifie À toi : de l'angle au pourcentage
Sur un demi-disque, un secteur mesure 27°. Quel pourcentage représente-t-il ?

---

On inverse les flèches : 180 → 100 et 27 → x, donc x = (27 × 100)/180 = 15. Le secteur représente 15 % du total. Diviser par 360 donnerait 7,5 %, la réponse pour un disque entier.
:::

::: retenir
Échelle = longueur du plan/longueur réelle, dans la même unité ; les aires, elles, sont multipliées par le carré.
:::

## 🍕 Partager proportionnellement

Inès et Skander ont cueilli des oranges : 7 caisses pour Inès, 5 pour Skander. On leur verse 84 DT en tout.
Comment partager cette somme pour que chaque caisse soit payée au même prix ?

::: figure Une caisse = une case de même valeur ; les 84 DT se répartissent sur 12 cases
<svg viewBox="0 0 300 96"><title>Bande de 12 cases égales : 7 pour Inès et 5 pour Skander</title><rect x="12" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="35" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="58" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="81" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="104" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="127" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="150" y="34" width="23" height="30" fill="#a7f3d0" stroke="#0f172a" stroke-width="1.3"/><rect x="173" y="34" width="23" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.3"/><rect x="196" y="34" width="23" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.3"/><rect x="219" y="34" width="23" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.3"/><rect x="242" y="34" width="23" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.3"/><rect x="265" y="34" width="23" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.3"/><path d="M14 30 v-7 H286 v7" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="17" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12 caisses : 84 DT</text><path d="M14 68 v7 H171 v-7" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="92.5" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Inès : 7 caisses</text><path d="M175 68 v7 H286 v-7" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="230.5" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Skander : 5 caisses</text></svg>
:::

::: exemple Les oranges

1. On note x et y les deux parts. « Même prix par caisse » veut dire x/7 = y/5.
2. Les 84 DT paient 7 + 5 = 12 caisses : ce rapport commun est aussi 84/12 = 7 DT par caisse.
3. Inès reçoit 7 × 7 = 49 DT et Skander 5 × 7 = 35 DT. Contrôle : 49 + 35 = 84.

:::

::: propriete
Si a/b = c/d, avec b ≠ 0, d ≠ 0 et b + d ≠ 0, alors (a + c)/(b + d) = a/b = c/d.

En effet, si k est le rapport commun, a = kb et c = kd, donc a + c = k(b + d).
:::

::: definition
Partager un nombre S en parties **proportionnelles** à des nombres non nuls a, b et c, de somme non nulle, c'est trouver trois nombres x, y et z de somme S tels que :

x/a = y/b = z/c = S/(a + b + c)
:::

::: piege Comparer à l'autre part au lieu du total
**Erreur : « Skander a les 5/7, donc il reçoit 84 × 5/7 = 60 DT ».** Cela tente, car 5/7 est bien le rapport des deux parts. Mais 84 DT est la somme des deux : Skander reçoit 5/12 du total. Avec 60 DT pour lui, il n'en resterait que 24 pour Inès, qui a cueilli plus.
:::

::: methode Tout passer par le rapport commun k

1. On écrit chaque part : x = ka, y = kb, z = kc.
2. On trouve k avec ce que l'on connaît : la somme (k = S/(a + b + c)), une seule part (k = x/a) ou un écart.
3. On calcule le reste, puis on contrôle la somme.

Exemple avec un écart : deux parts sont proportionnelles à 8 et 5, et la première dépasse la seconde de 42 DT. Alors 8k − 5k = 42, donc k = 14 ; les parts sont 112 et 70 DT, la somme 182 DT.

Cas limite : multiplier a, b et c par un même nombre non nul ne change pas les parts ; **ajouter** un même nombre les change, en général.
:::

::: verifie À toi : des nombres fractionnaires
Partager 260 DT en parties proportionnelles à 1/2, 1/3 et 1/4.

---

La somme est 6/12 + 4/12 + 3/12 = 13/12, donc k = 260 ÷ (13/12) = 260 × 12/13 = 240. Les parts sont 120, 80 et 60 DT. On peut aussi tout multiplier par 12 et partager selon 6, 4 et 3 : 260/13 = 20 donne encore 120, 80 et 60.
:::

::: retenir
Partage proportionnel : k = somme à partager/somme des nombres, puis chaque part = k × son nombre.
:::

## 🏦 Partager un bénéfice ou un capital

Trois associés ont apporté 24 000, 36 000 et 60 000 DT pour créer une société. La première année rapporte 15 000 DT de bénéfice (ce qui reste quand tous les coûts sont payés), partagés proportionnellement aux **apports** (les sommes que chacun a versées au départ).
Et si, au lieu des apports, on connaissait seulement les revenus de chacun ?

::: exemple Le bénéfice des associés

1. Somme des apports : 24 000 + 36 000 + 60 000 = 120 000 DT.
2. Rapport commun : 15 000/120 000 = 0,125, soit 0,125 DT de bénéfice par dinar apporté.
3. Parts : 24 000 × 0,125 = 3 000 DT, 36 000 × 0,125 = 4 500 DT et 60 000 × 0,125 = 7 500 DT. Contrôle : la somme fait 15 000 DT.

:::

::: exemple Un capital partagé d'après ses revenus
On place 9 200 DT en trois parts x, y et z, à 4 %, 6 % et 5 % par an. Les revenus de la première année sont proportionnels à 1, 3 et 2.

1. Les revenus sont 0,04x, 0,06y et 0,05z. L'énoncé dit que 0,04x/1 = 0,06y/3 = 0,05z/2 = k.
2. On exprime chaque part : x = k/0,04 = 25k, y = 3k/0,06 = 50k et z = 2k/0,05 = 40k.
3. La somme donne k : 115k = 9 200, donc k = 80. Les parts sont x = 2 000 DT, y = 4 000 DT et z = 3 200 DT.
4. **Valeurs acquises** au bout d'un an (capital et revenu) : 2 000 × 1,04 = 2 080 DT, 4 000 × 1,06 = 4 240 DT et 3 200 × 1,05 = 3 360 DT.

:::

::: piege Partager le capital avec les nombres des revenus
**Erreur : « 1, 3 et 2 font 6, donc x = 9 200/6 ».** Cela tente, car ce sont les seuls nombres du partage. Mais ils concernent les revenus, pas les parts. Ici, les parts sont proportionnelles à 25, 50 et 40.
:::

::: methode À quoi les parts sont-elles proportionnelles ?

1. On repère la grandeur qui est proportionnelle aux nombres donnés : apport, superficie, heures, revenu…
2. Si ce n'est pas la part elle-même, on écrit cette grandeur en fonction de la part, puis chaque part à l'aide de k.
3. La somme des parts donne k.

Cas limite : si une somme est retirée d'abord (réserve, prime), on ne partage que le reste.
:::

::: verifie À toi : des revenus égaux
On place 5 000 DT en deux parts, à 4 % et à 6 % par an. Les deux revenus annuels sont égaux. Quelles sont les deux parts ?

---

0,04x = 0,06y = k donne x = k/0,04 et y = k/0,06, donc x/y = 0,06/0,04 = 3/2 : les parts sont proportionnelles à 3 et 2. Comme 5 000/5 = 1 000, x = 3 000 DT et y = 2 000 DT. Contrôle : chaque part rapporte 120 DT. Le taux le plus faible demande la plus grosse part.
:::

::: retenir
Avant de partager, se demander ce qui est proportionnel aux nombres donnés : la part, ou seulement son revenu.
:::

## 🚰 Quand c'est le produit qui est constant

Une pompe qui débite 30 litres par minute remplit une citerne en 14 minutes.
Avec une pompe de 35 litres par minute, faut-il plus de temps ou moins de temps, et combien ?

::: exemple La citerne

| Débit x (L/min)   | 30  | 35  | 42  | 60  |
| ----------------- | --- | --- | --- | --- |
| Temps t (min)     | 14  | 12  | 10  | 7   |
| Produit x × t (L) | 420 | 420 | 420 | 420 |

1. Ce qui ne change pas, c'est la citerne : 30 × 14 = 420 litres. On note k = 420.
2. Avec 35 litres par minute, le temps t vérifie 35 × t = 420, donc t = 420/35 = 12 minutes.
3. Pour un débit quelconque x non nul : t = k/x. Avec un débit de 1 litre par minute, il faudrait k minutes.

:::

::: piege Appliquer la règle de trois partout
**Erreur : « 30 → 14 et 35 → t, donc t = (35 × 14)/30 ≈ 16,3 minutes ».** Cela tente, car l'énoncé donne trois nombres. Mais une pompe plus rapide ne peut pas mettre plus de temps. Ici t/x n'est pas constant, c'est t × x qui l'est.
:::

::: methode Trouver la quantité totale, puis la répartir

1. On se demande : si l'une des grandeurs double, l'autre double-t-elle, ou est-elle divisée par 2 ?
2. Dans le second cas, on calcule le produit constant k : volume, travail total en heures, dépense totale…
3. On divise k par la nouvelle valeur.

Exemple : 4 ouvriers, à 6 heures par jour, emballent 720 colis en 3 jours. Ils fournissent 4 × 6 × 3 = 72 heures de travail, soit 10 colis par heure. Pour 1 400 colis, il faut 140 heures ; 5 ouvriers à 7 heures par jour en font 35 par jour, donc ils mettent 140/35 = 4 jours.

Cas limites : ce calcul suppose que tous travaillent au même rythme. Si deux pompes coulent ensemble, ce sont leurs débits qui s'ajoutent, jamais leurs temps : 30 et 40 litres par minute font 70 litres par minute, et la citerne de 420 litres est pleine en 420/70 = 6 minutes.
:::

::: verifie À toi : le car
15 élèves louent un car et paient 12 DT chacun. Le prix du car ne dépend pas du nombre de passagers. Combien paierait chacun s'ils étaient 20 ?

---

Ce qui ne change pas, c'est le prix du car : 15 × 12 = 180 DT. À 20, chacun paie 180/20 = 9 DT. La règle de trois donnerait 16 DT, ce qui est absurde : on paierait plus cher en étant plus nombreux.
:::

::: retenir
Si doubler l'une divise l'autre par deux, c'est le produit qui est constant : on calcule k, puis on divise.
:::

> 🏆 La balance est réglée : tu sais reconnaître ce qui est proportionnel, garder le rapport, et donner à chacun sa juste part.
