# 🎲 Probabilité : mesurer ses chances

> 💡 « Le hasard ne se prévoit pas coup par coup, mais il se compte. »

Tu vas donner un nombre aux chances d'un événement, puis le calculer : avec une liste d'issues, un comptage ou un arbre.

## 📈 Une expérience aléatoire et ses fréquences

Une punaise lancée retombe la pointe en l'air ou sur le côté.
Peux-tu prévoir le prochain lancer ? Et les mille suivants ?

::: definition
Une **expérience aléatoire** (ou épreuve) est une expérience dont on ne peut pas prévoir le résultat. Un résultat est une **issue**. L'ensemble des issues est l'**univers** E. Un **événement** est une partie de E ; s'il contient une seule issue, il est **élémentaire**.
E est l'événement **certain**, ∅ l'événement **impossible**. Ā, le **contraire** de A, contient les issues qui ne sont pas dans A. Deux événements sont **incompatibles** si A ∩ B = ∅.
La **fréquence** d'un événement est le nombre de fois où il se réalise, divisé par le nombre d'essais.
:::

Quand on répète beaucoup l'épreuve, la fréquence d'un événement tend à se stabiliser. La valeur observée sert alors d'estimation de ses chances.

::: figure Simulation à l'ordinateur de 1500 lancers, programmée avec 0,36 de chances pour « pointe en l'air » (pointillés) : la fréquence s'en écarte au début, puis reste proche
<svg viewBox="0 0 340 222"><title>Fréquence de « pointe en l'air » en fonction du nombre de lancers d'une punaise</title><path d="M50 134.3 H312" fill="none" stroke="#94a3b8" stroke-width="0.8"/><path d="M50 88.6 H312" fill="none" stroke="#94a3b8" stroke-width="0.8"/><path d="M50 42.9 H312" fill="none" stroke="#94a3b8" stroke-width="0.8"/><path d="M50 180 H316 M50 180 V14" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="44" y="184.0" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,2</text><text x="44" y="138.3" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,3</text><text x="44" y="92.6" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,4</text><text x="44" y="46.9" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><text x="50.0" y="194" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="136.7" y="194" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">500</text><text x="223.3" y="194" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1000</text><text x="310.0" y="194" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1500</text><path d="M50 106.9 H312" fill="none" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/><path d="M58.7 79.4 L67.3 79.4 L76.0 85.5 L84.7 95.4 L93.3 88.6 L102.0 90.1 L110.7 92.5 L119.3 95.4 L128.0 95.7 L136.7 104.1 L145.3 103.5 L154.0 103.0 L162.7 105.5 L171.3 105.6 L180.0 103.2 L188.7 105.7 L197.3 106.9 L206.0 107.9 L214.7 106.9 L223.3 106.9 L232.0 107.3 L240.7 109.4 L249.3 109.6 L258.0 108.8 L266.7 108.7 L275.3 108.3 L284.0 108.6 L292.7 108.2 L301.3 109.4 L310.0 109.0" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="312" y="100" font-size="12" text-anchor="end" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,36</text><text x="180" y="214" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">nombre de lancers</text><text x="56" y="14" font-size="11" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fréquence</text></svg>
:::

::: exemple Décrire avec des ensembles

On lance un dé cubique. E = {1, 2, 3, 4, 5, 6}.
1. A « obtenir un nombre pair » est {2, 4, 6} et son contraire Ā est {1, 3, 5}.
2. B « obtenir 5 » est {5} : c'est un événement élémentaire.
3. A ∩ B = ∅ : A et B sont incompatibles. Pourtant B n'est pas le contraire de A.

:::

> ⚠️ Piège classique : croire que le contraire de « au moins un » est « tous » ou « exactement un ». Le contraire de « au moins une pile » est « aucune pile ».

::: retenir
Contraire : tout ce qui n'est pas dans A. Incompatibles : aucune issue commune.
:::

::: verifie À toi : un contraire
On lance un dé cubique. Quel est le contraire de « obtenir au moins 5 » ?

---

« Obtenir 4 au plus », c'est-à-dire {1, 2, 3, 4}.
:::

## ⚖️ Une probabilité sur un ensemble fini

Un dé à quatre faces est truqué : la face 4 sort plus souvent que la face 1.
Comment décrire ses chances ?

::: definition
Soit E l'ensemble, fini, des issues d'une expérience aléatoire. Une **probabilité** p sur E associe à chaque événement A un nombre p(A) de [0, 1] tel que :
- p(E) = 1 et p(∅) = 0 ;
- p(A) est la somme des probabilités des événements élémentaires de A.
:::

La somme des probabilités de tous les événements élémentaires vaut donc 1.

::: exemple Le dé truqué

Les faces 1, 2, 3, 4 ont pour probabilités 0,1 ; 0,2 ; 0,3 ; 0,4.
1. Vérification : 0,1 + 0,2 + 0,3 + 0,4 = 1.
2. A « nombre pair » : p(A) = p(2) + p(4) = 0,2 + 0,4 = 0,6.

:::

> ⚠️ Piège classique : donner à chaque issue la même probabilité sans que l'énoncé le permette. Ici, p(4) n'est pas 1/4.

::: retenir
p(A) est la somme des probabilités des issues de A, et le total sur E vaut 1.
:::

::: verifie À toi : la probabilité manquante
Une expérience a trois issues a, b, c avec p(a) = 0,5 et p(b) = 0,3. Que vaut p(c) ?

---

p(c) = 1 − 0,5 − 0,3 = 0,2.
:::

## 🔀 Contraire et réunion

Dans un lycée, on choisit un élève au hasard. A : « il fait du sport », B : « il fait de la musique ». Certains font les deux.
Quelle est la probabilité de A ∪ B ?

::: propriete
Soit E fini et p une probabilité sur E.
- Pour tout événement A : p(Ā) = 1 − p(A).
- Pour tous événements A et B : p(A ∪ B) = p(A) + p(B) − p(A ∩ B).
- Si A et B sont incompatibles : p(A ∪ B) = p(A) + p(B).
:::

::: figure Les probabilités des quatre zones : la zone commune à A et B ne doit être comptée qu'une fois ; en dehors des deux disques, ni A ni B
<svg viewBox="0 0 320 180"><title>Deux événements A et B qui se chevauchent dans l'univers E</title><path d="M10 10 H310 V170 H10 Z" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="125" cy="92" r="62" fill="#0f6e56" fill-opacity="0.16" stroke="#0f6e56" stroke-width="2"/><circle cx="195" cy="92" r="62" fill="#b45309" fill-opacity="0.14" stroke="#b45309" stroke-width="2"/><text x="26" y="30" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="80" y="40" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="240" y="40" font-size="14" text-anchor="middle" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="94" y="97" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,43</text><text x="160" y="97" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,12</text><text x="226" y="97" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,18</text><text x="280" y="158" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,27</text></svg>
:::

::: exemple Sport et musique

p(A) = 0,55 ; p(B) = 0,30 ; p(A ∩ B) = 0,12.
1. p(A ∪ B) = 0,55 + 0,30 − 0,12 = 0,73.
2. « Ni sport ni musique » est le contraire de A ∪ B : 1 − 0,73 = 0,27.

:::

> ⚠️ Piège classique : écrire p(A ∪ B) = p(A) + p(B) sans vérifier que A et B sont incompatibles. Les issues communes sont alors comptées deux fois.

::: retenir
« A ou B » : on additionne, puis on retranche « A et B ».
:::

::: verifie À toi : deux événements incompatibles
A et B sont incompatibles, p(A) = 0,25 et p(B) = 0,4. Que vaut p(A ∪ B) ?

---

p(A ∪ B) = 0,25 + 0,4 = 0,65.
:::

## 🎯 L'équiprobabilité : compter les cas

On tire au hasard des boules indiscernables au toucher. Toutes les issues ont la même chance.
Faut-il encore connaître chaque probabilité ?

::: propriete
Si toutes les issues ont la même probabilité, on est en **équiprobabilité**. Avec card E = N, où **card E** est le nombre d'éléments de E :
- chaque événement élémentaire a la probabilité 1/N ;
- p(A) = card A / card E.
:::

**Pour compter les tirages**, voici trois formules. Tu les démontreras au chapitre de dénombrement ; ici, tu les utilises. On tire p objets parmi n (p est ici un nombre d'objets) :

- tirages successifs **avec remise**, ordre compté : nᵖ ;
- tirages successifs **sans remise**, ordre compté : n(n − 1)…(n − p + 1), soit p facteurs ;
- tirage **simultané** : Cₙᵖ = n!/(p!(n − p)!), où n! = 1 × 2 × … × n (« factorielle n »).

En pratique, C₉³ = (9 × 8 × 7)/(3 × 2 × 1) = 84 : trois facteurs en haut, 3! en bas.

::: exemple Trois boules d'un coup

Un sac contient 4 boules blanches et 5 noires. On en tire 3 simultanément.
1. card E = C₉³ = 84.
2. A « trois noires » : card A = C₅³ = (5 × 4 × 3)/6 = 10.
3. p(A) = 10/84 = 5/42.

:::

> ⚠️ Piège classique : compter l'ordre pour les cas favorables et pas pour les cas possibles (ou l'inverse). Les deux comptages se font de la même façon.

::: retenir
En équiprobabilité : cas favorables sur cas possibles, comptés de la même manière.
:::

::: verifie À toi : comparer deux dés
On lance un dé rouge et un dé vert, équilibrés. Quelle est la probabilité que le rouge donne un chiffre plus grand que le vert ?

---

Sur 36 issues, 6 donnent deux chiffres égaux. Le rouge l'emporte dans la moitié des 30 autres : 15/36 = 5/12.
:::

## 🌳 Épreuves successives indépendantes

Une archère tire deux flèches et touche la cible avec la probabilité 0,8 à chaque tir.
Le premier tir ne change rien au second. Quelle est la probabilité de deux succès ?

::: propriete
Dans une suite de n épreuves, des événements A₁, …, Aₙ sont **indépendants** quand la réalisation de l'un n'influe pas sur le suivant. La probabilité qu'ils se réalisent successivement est p₁ × p₂ × … × pₙ (admis).
:::

Un **arbre de choix** montre tous les chemins. On **multiplie** le long d'un chemin. On **additionne** les chemins qui réalisent le même événement.

::: figure Deux tirs indépendants : la probabilité de chaque chemin est écrite à son extrémité
<svg viewBox="0 0 340 216"><title>Arbre de choix de deux tirs indépendants, réussis (R) ou manqués (M)</title><path d="M24 108 L110 56" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M24 108 L110 160" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 56 L214 30" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 56 L214 82" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 160 L214 134" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 160 L214 186" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="24" cy="108" r="3.5" fill="#0f172a"/><text x="119" y="61" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="119" y="165" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="223" y="35" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="223" y="87" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="223" y="139" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="223" y="191" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="58" y="74" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,8</text><text x="58" y="150" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,2</text><text x="164" y="33" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,8</text><text x="164" y="84" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,2</text><text x="164" y="137" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,8</text><text x="164" y="188" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,2</text><text x="262" y="35" font-size="12" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,64</text><text x="262" y="87" font-size="12" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,16</text><text x="262" y="139" font-size="12" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,16</text><text x="262" y="191" font-size="12" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,04</text></svg>
:::

::: exemple Exactement un succès

1. Deux succès : 0,8 × 0,8 = 0,64.
2. Exactement un succès : deux chemins, R puis M, ou M puis R.
3. p = 0,16 + 0,16 = 0,32.

:::

> ⚠️ Piège classique : ne compter qu'un seul ordre. « Exactement un succès » correspond à deux chemins.

> ⚠️ Piège classique : additionner le long d'un chemin. 0,8 + 0,8 dépasse 1 : pour « R puis R », on multiplie.

::: retenir
Un chemin : un produit. Plusieurs chemins favorables : une somme.
:::

::: verifie À toi : deux échecs
Dans la même situation, quelle est la probabilité de manquer les deux tirs ?

---

0,2 × 0,2 = 0,04.
:::

## 🔁 Au moins une fois

On lance trois fois un dé équilibré.
Comment calculer la probabilité d'obtenir au moins un 6, sans dessiner les 216 issues ?

::: propriete
« Au moins une fois » est le contraire de « jamais ». Donc p(au moins une fois) = 1 − p(jamais).
:::

::: exemple Au moins un 6 en trois lancers

1. Les lancers sont indépendants : p(aucun 6) = 5/6 × 5/6 × 5/6 = 125/216.
2. p(au moins un 6) = 1 − 125/216 = 91/216.

:::

> ⚠️ Piège classique : faire 3 × 1/6 = 1/2. Avec sept lancers, ce calcul donnerait plus de 1.

::: retenir
Au moins une fois : un moins la probabilité de « jamais ».
:::

::: verifie À toi : trois pièces
On lance trois pièces équilibrées. Quelle est la probabilité d'au moins une face ?

---

1 − 1/2 × 1/2 × 1/2 = 7/8.
:::

## 🧺 Épreuves successives dépendantes

On tire deux boules d'une urne sans remettre la première.
La composition change. La seconde probabilité reste-t-elle la même ?

::: propriete
Les épreuves sont **dépendantes** quand la réalisation d'un événement influe sur la suite. Soit p₁ la probabilité de A₁, p₂ celle de A₂ quand A₁ est réalisé, …, pₙ celle de Aₙ quand A₁, …, Aₙ₋₁ sont **tous** réalisés. La probabilité que A₁, …, Aₙ se réalisent successivement est p₁ × p₂ × … × pₙ (admis).
:::

::: figure Urne de 4 boules rouges (R) et 3 vertes (V), tirées sans remise : au second tirage, les probabilités dépendent de la première boule
<svg viewBox="0 0 300 216"><title>Arbre de deux tirages sans remise dans une urne de 4 boules rouges et 3 vertes</title><path d="M24 108 L130 56" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M24 108 L130 160" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 56 L252 30" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 56 L252 82" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 160 L252 134" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 160 L252 186" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="24" cy="108" r="3.5" fill="#0f172a"/><text x="140" y="61" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="140" y="165" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><text x="262" y="35" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="262" y="87" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><text x="262" y="139" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="262" y="191" font-size="13" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><text x="68" y="73" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4/7</text><text x="68" y="152" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3/7</text><text x="194" y="32" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3/6</text><text x="194" y="86" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3/6</text><text x="194" y="136" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4/6</text><text x="194" y="190" font-size="12" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2/6</text></svg>
:::

::: exemple Deux boules sans remise

Une urne contient 4 boules rouges et 3 vertes.
1. Deux rouges : 4/7 × 3/6 = 2/7.
2. Une de chaque couleur : rouge puis verte, ou verte puis rouge.
3. p = 4/7 × 3/6 + 3/7 × 4/6 = 4/7.

:::

> ⚠️ Piège classique : garder la même composition pour le second tirage. Sans remise, il reste une boule de moins.

::: retenir
Sans remise : à chaque branche, recompte ce qui reste dans l'urne.
:::

::: verifie À toi : deux vertes
Dans la même urne, tirées sans remise, quelle est la probabilité de deux vertes ?

---

3/7 × 2/6 = 1/7.
:::
