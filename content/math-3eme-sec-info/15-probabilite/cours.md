# 🎯 Probabilité — l'oracle des chances

> 💡 «Un seul lancer ne se devine pas ; mille lancers, eux, finissent par parler.»

## 🪙 Le hasard et les fréquences

Une pièce bien équilibrée va être lancée : pile ou face ? Personne ne peut le dire à l'avance.
Que peut-on alors affirmer quand on la lance des centaines de fois ?

::: definition
Une **expérience aléatoire** est une expérience dont on ne peut pas prévoir le résultat, car il est soumis au hasard. La **fréquence** d'un résultat est le nombre de fois où il apparaît, divisé par le nombre d'essais.
:::

::: figure Simulation à l'ordinateur de 2 000 lancers d'une pièce équilibrée : la fréquence de pile bouge beaucoup au début, puis reste près de 0,5 (pointillés)
<svg viewBox="0 0 340 222"><title>Fréquence de pile en fonction du nombre de lancers d’une pièce</title><line x1="50" y1="180" x2="322" y2="180" stroke="#0f172a" stroke-width="1.6"/><line x1="50" y1="180" x2="50" y2="14" stroke="#0f172a" stroke-width="1.6"/><line x1="50" y1="100.0" x2="310" y2="100.0" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="47" y1="180.0" x2="53" y2="180.0" stroke="#0f172a" stroke-width="1.6"/><text x="42" y="184.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,3</text><line x1="47" y1="140.0" x2="53" y2="140.0" stroke="#0f172a" stroke-width="1.6"/><text x="42" y="144.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,4</text><line x1="47" y1="100.0" x2="53" y2="100.0" stroke="#0f172a" stroke-width="1.6"/><text x="42" y="104.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,5</text><line x1="47" y1="60.0" x2="53" y2="60.0" stroke="#0f172a" stroke-width="1.6"/><text x="42" y="64.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,6</text><line x1="47" y1="20.00000000000003" x2="53" y2="20.00000000000003" stroke="#0f172a" stroke-width="1.6"/><text x="42" y="24.00000000000003" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,7</text><line x1="50.0" y1="177" x2="50.0" y2="183" stroke="#0f172a" stroke-width="1.6"/><text x="50.0" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0</text><line x1="115.0" y1="177" x2="115.0" y2="183" stroke="#0f172a" stroke-width="1.6"/><text x="115.0" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">500</text><line x1="180.0" y1="177" x2="180.0" y2="183" stroke="#0f172a" stroke-width="1.6"/><text x="180.0" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">1000</text><line x1="245.0" y1="177" x2="245.0" y2="183" stroke="#0f172a" stroke-width="1.6"/><text x="245.0" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">1500</text><line x1="310.0" y1="177" x2="310.0" y2="183" stroke="#0f172a" stroke-width="1.6"/><text x="310.0" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">2000</text><polyline points="55.2,50.0 60.4,90.0 65.6,90.0 70.8,70.0 76.0,80.0 81.2,86.7 86.4,92.9 91.6,93.8 96.8,94.4 102.0,89.0 107.2,84.5 112.4,92.5 117.6,91.5 122.8,91.4 128.0,91.3 133.2,88.1 138.4,90.0 143.6,88.3 148.8,86.8 154.0,86.5 159.2,86.2 164.4,86.8 169.6,85.2 174.8,85.8 180.0,85.2 185.2,86.5 190.4,87.0 195.6,87.5 200.8,87.9 206.0,89.3 211.2,89.0 216.4,88.1 221.6,88.2 226.8,88.8 232.0,89.7 237.2,88.9 242.4,90.5 247.6,90.5 252.8,92.3 258.0,92.2 263.2,92.2 268.4,93.3 273.6,94.4 278.8,94.3 284.0,94.2 289.2,93.7 294.4,93.0 299.6,93.1 304.8,93.1 310.0,94.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><text x="186" y="214" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">nombre de lancers</text><text x="58" y="16" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">fréquence de pile</text></svg>
:::

On dit que la fréquence tend à **se stabiliser**. Le nombre autour duquel elle se stabilise est la **fréquence théorique**, ou **probabilité** du résultat.

::: exemple Simuler sans pièce
La touche Random de la calculatrice affiche un nombre de [0 ; 1[, et chacun a la même chance de sortir.

1. On affiche 0,583 : on obtient trois chiffres au hasard, 5, 8 et 3.
2. On convient qu'un chiffre pair vaut P et un chiffre impair F, car il y a cinq chiffres de chaque sorte.
3. L'affichage donne donc F, P, F : trois lancers simulés.

:::

Avec l'outil informatique, `random(2)` donne au hasard 0 ou 1. Ce programme compte les piles (les 1) sur 1 000 lancers :

```pascal
randomize;
s := 0;
for i := 1 to 1000 do
  s := s + random(2);
writeln(s / 1000 : 5 : 3);
```

::: piege Comparer des nombres bruts
**Erreur : « 45 piles valent mieux que 30 piles ».** Sur 100 lancers, 45 piles donnent la fréquence 0,45. Sur 50 lancers, 30 piles donnent 0,6. On compare les fréquences, pas les effectifs.
:::

::: verifie
Une punaise retombe pointe en l'air 186 fois sur 500 lancers. Quelle valeur proposer pour sa probabilité ?

---

La fréquence 186/500 = 0,372. C'est une estimation : une autre série de 500 lancers donnerait une valeur voisine, pas forcément la même.
:::

::: retenir
Sur beaucoup d'essais, la fréquence se stabilise autour de la probabilité.
:::

## 🗺️ Le langage des événements

On tire un jeton dans un sac de jetons numérotés de 1 à 10.
Comment écrire proprement « le numéro est pair » ou « le numéro est multiple de 3 » ?

::: definition
Un résultat est une **issue**. L'ensemble des issues est l'**univers des possibles**, noté E. Un **événement** est une partie de E ; réduit à une seule issue, il est **élémentaire**.
E est l'événement **certain** ; ∅ est l'événement **impossible**.
:::

::: figure Les dix issues rangées selon A « le numéro est pair » et B « le numéro est multiple de 3 »
<svg viewBox="0 0 320 180"><title>Issues d’un jeton numéroté de 1 à 10 placées selon les événements A et B</title><rect x="10" y="10" width="300" height="160" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="125" cy="94" r="60" fill="#0f6e56" fill-opacity="0.16" stroke="#0f6e56" stroke-width="2"/><circle cx="195" cy="94" r="60" fill="#b45309" fill-opacity="0.14" stroke="#b45309" stroke-width="2"/><text x="26" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">E</text><text x="72" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3">A</text><text x="248" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3">B</text><text x="94" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">2 4 8 10</text><text x="160" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">6</text><text x="226" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">3 9</text><text x="284" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">1 5 7</text></svg>
:::

::: propriete

- « **A ou B** » est la réunion A ∪ B : au moins l'un des deux est réalisé.
- « **A et B** » est l'intersection A ∩ B : les deux sont réalisés.
- A et B sont **incompatibles** quand A ∩ B = ∅.
- L'**événement contraire** de A, noté A̅, contient toutes les issues de E qui ne sont pas dans A.

:::

::: exemple Lire le sac

1. A = {2 ; 4 ; 6 ; 8 ; 10} et B = {3 ; 6 ; 9}.
2. A ∩ B = {6}, car seul 6 est à la fois pair et multiple de 3.
3. A ∪ B = {2 ; 3 ; 4 ; 6 ; 8 ; 9 ; 10} : le 6 n'est écrit qu'une fois.
4. A̅ = {1 ; 3 ; 5 ; 7 ; 9} : les numéros impairs.

:::

::: piege Incompatibles n'est pas contraires
**Erreur : « C = {1} et D = {2} n'ont rien en commun, donc D est le contraire de C ».** Le contraire de C contient les neuf autres numéros. Deux contraires sont toujours incompatibles, mais deux événements incompatibles ne sont pas forcément contraires.
:::

::: verifie
Dans ce sac, quel est le contraire de « le numéro est au moins égal à 8 » ?

---

« Le numéro est au plus égal à 7 » : il faut prendre tout ce qui n'est pas dans {8 ; 9 ; 10}.
:::

::: retenir
Ou : réunion. Et : intersection. Contraire : tout le reste de E.
:::

## ⚖️ Une probabilité sur E

Un dé est pipé : la face 6 sort plus souvent que les autres.
Comment dire les chances de chaque face, puis d'un événement ?

::: definition
Soit E l'ensemble fini des issues d'une expérience aléatoire. Une **probabilité** sur E associe à chaque événement A un nombre p(A) de [0 ; 1] tel que :

- p(E) = 1 et p(∅) = 0 ;
- p(A) est la somme des probabilités des événements élémentaires de A.

:::

La probabilité de l'événement élémentaire {a} se note p(a).

::: exemple Le dé pipé
Les faces 1 à 5 ont la même probabilité x, la face 6 a la probabilité 3x.

1. La somme des six probabilités vaut p(E) = 1, donc 5x + 3x = 1 et x = 0,125.
2. p(6) = 3 × 0,125 = 0,375.
3. Pour A « le numéro est pair » : p(A) = p(2) + p(4) + p(6) = 0,125 + 0,125 + 0,375 = 0,625.

:::

::: piege Partager en parts égales sans raison
**Erreur : « il y a six faces, donc p(6) = 1/6 ».** Ce partage suppose que les six faces ont la même chance. L'énoncé dit le contraire : ici p(6) = 0,375.
:::

::: methode
Pour trouver une probabilité inconnue, écrire que la somme des probabilités de toutes les issues vaut 1. Cas limite : un résultat p(a) négatif ou plus grand que 1 signale une erreur.
:::

::: verifie
Une roue s'arrête sur rouge, vert ou noir, avec p(rouge) = 0,5 et p(vert) = 0,3. Que vaut p(noir) ?

---

La somme vaut 1, donc p(noir) = 1 − 0,5 − 0,3 = 0,2.
:::

::: retenir
p(A) : on additionne les probabilités des issues de A ; le total sur E vaut 1.
:::

## 🔀 Contraire et réunion

Un atelier contrôle des claviers. 20 % ont le défaut D₁, 25 % le défaut D₂, et 8 % ont les deux.
Quelle est la probabilité qu'un clavier pris au hasard n'ait aucun défaut ?

::: propriete
Pour deux événements A et B :

- p(A̅) = 1 − p(A) ;
- p(A ∪ B) = p(A) + p(B) − p(A ∩ B) ;
- si A et B sont incompatibles : p(A ∪ B) = p(A) + p(B).

:::

::: figure A « défaut D₁ » et B « défaut D₂ » : les quatre zones et leurs probabilités, dont le total vaut 1
<svg viewBox="0 0 320 180"><title>Probabilités des quatre zones pour les événements A et B</title><rect x="10" y="10" width="300" height="160" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="125" cy="94" r="60" fill="#0f6e56" fill-opacity="0.16" stroke="#0f6e56" stroke-width="2"/><circle cx="195" cy="94" r="60" fill="#b45309" fill-opacity="0.14" stroke="#b45309" stroke-width="2"/><text x="26" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">E</text><text x="72" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3">A</text><text x="248" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3">B</text><text x="94" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,12</text><text x="160" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,08</text><text x="226" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,17</text><text x="284" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">0,63</text></svg>
:::

::: exemple Les claviers
On a p(A) = 0,2 ; p(B) = 0,25 et p(A ∩ B) = 0,08.

1. Au moins un défaut : p(A ∪ B) = 0,2 + 0,25 − 0,08 = 0,37. On retranche 0,08, compté deux fois.
2. Aucun défaut est le contraire : 1 − 0,37 = 0,63.
3. Un seul défaut : on enlève de la réunion la partie commune, 0,37 − 0,08 = 0,29.

:::

::: piege Additionner sans regarder la partie commune
**Erreur : p(A ∪ B) = 0,2 + 0,25 = 0,45.** Les claviers qui ont les deux défauts sont alors comptés deux fois. La bonne valeur est 0,37.
:::

::: verifie
A et B sont incompatibles, avec p(A) = 0,35 et p(B) = 0,4. Que vaut la probabilité de « ni A ni B » ?

---

p(A ∪ B) = 0,35 + 0,4 = 0,75, puis on prend le contraire : 1 − 0,75 = 0,25.
:::

::: retenir
« Ou » : additionner puis retrancher le « et ». « Ne pas » : un moins.
:::

## 🎲 L'équiprobabilité

On lance deux dés équilibrés, un rouge et un bleu, et on ajoute les deux numéros.
La somme 7 a-t-elle la même chance que la somme 12 ?

::: definition
Il y a **équiprobabilité** quand toutes les issues ont la même probabilité : pièce bien équilibrée, dé non pipé, objets indiscernables au toucher.
:::

::: propriete
Dans ce cas, avec card(E) = N (le nombre d'issues) :

- chaque événement élémentaire a la probabilité 1/N ;
- p(A) = card(A)/N.

:::

| rouge \ bleu | 1     | 2     | 3     | 4     | 5     | 6     |
| ------------ | ----- | ----- | ----- | ----- | ----- | ----- |
| 1            | 2     | 3     | 4     | 5     | 6     | **7** |
| 2            | 3     | 4     | 5     | 6     | **7** | 8     |
| 3            | 4     | 5     | 6     | **7** | 8     | 9     |
| 4            | 5     | 6     | **7** | 8     | 9     | 10    |
| 5            | 6     | **7** | 8     | 9     | 10    | 11    |
| 6            | **7** | 8     | 9     | 10    | 11    | 12    |

Chaque case est une issue (rouge ; bleu) : il y en a 6 × 6 = 36, toutes de même probabilité.

::: exemple Sommes 7 et 12

1. La somme 7 occupe 6 cases : p = 6/36 = 1/6.
2. La somme 12 occupe une seule case, (6 ; 6) : p = 1/36.
3. La somme 7 est donc six fois plus probable, car plus de couples la réalisent.

:::

::: piege Prendre les sommes pour issues équiprobables
**Erreur : « il y a 11 sommes possibles, de 2 à 12, donc p(12) = 1/11 ».** Les sommes n'ont pas la même chance. On compte les couples, qui eux sont équiprobables.
:::

::: verifie
Avec ces deux dés, quelle est la probabilité d'obtenir deux numéros égaux ?

---

Les six couples (1 ; 1), …, (6 ; 6) conviennent : 6/36 = 1/6.
:::

::: retenir
Équiprobabilité : cas favorables sur cas possibles.
:::

## 🧺 Les trois sortes de tirages

Une urne contient 5 boules jaunes et 3 boules bleues, indiscernables au toucher. On en tire deux.
La probabilité d'avoir deux jaunes dépend-elle de la façon de tirer ?

::: propriete
En tirant p objets parmi n, le nombre de tirages possibles est :

| Tirage                | Ordre         | Nombre |
| --------------------- | ------------- | ------ |
| simultané             | ne compte pas | Cₙᵖ    |
| successif sans remise | compte        | Aₙᵖ    |
| successif avec remise | compte        | nᵖ     |

:::

Rappel : Aₙᵖ = n(n − 1)…(n − p + 1), produit de p facteurs, et Cₙᵖ = Aₙᵖ/p!, avec p! = p(p − 1)…2 × 1.

::: exemple Deux jaunes, trois façons

1. Simultané : card(E) = C₈² = 28 et C₅² = 10 cas favorables, donc p = 10/28 = 5/14.
2. Sans remise : A₈² = 56 et A₅² = 20, donc p = 20/56 = 5/14.
3. Avec remise : 8² = 64 et 5² = 25, donc p = 25/64, car la première boule peut revenir.

:::

::: piege Mélanger deux façons de compter
**Erreur : p = C₅²/A₈² = 10/56.** Les cas favorables ignorent l'ordre et les cas possibles le comptent. Les deux comptages doivent être faits de la même façon.
:::

::: methode

1. Lire le mode : ensemble, successivement, avec ou sans remise.
2. Compter card(E), puis card(A) avec le même mode.

Cas limite : on ne peut pas tirer 9 boules sans remise d'une urne de 8, mais on le peut avec remise.

:::

::: verifie
Dans la même urne, on tire deux boules simultanément. Quelle est la probabilité de deux bleues ?

---

C₃²/C₈² = 3/28.
:::

::: retenir
Ensemble : Cₙᵖ. L'un après l'autre : Aₙᵖ sans remise, nᵖ avec remise.
:::

## 🔗 Les expériences indépendantes

On lance un dé équilibré, puis une pièce bien équilibrée.
Le dé influe-t-il sur la pièce ? Quelle est la probabilité d'obtenir 6 puis pile ?

::: definition
Des expériences aléatoires sont **indépendantes** quand le résultat de l'une n'a aucune influence sur les autres. On convient que la probabilité d'un p-uplet de résultats d'expériences indépendantes est le **produit** des probabilités de chaque résultat.
:::

::: exemple 6 puis pile

1. Le dé donne 6 avec la probabilité 1/6.
2. La pièce donne pile avec la probabilité 1/2, quel que soit le dé.
3. p(6 ; pile) = 1/6 × 1/2 = 1/12. On retrouve bien 1 couple sur les 12.

:::

Quand plusieurs p-uplets réalisent l'événement, on ajoute leurs produits.

::: exemple Deux lancers réussis sur trois
Un joueur de fléchettes touche la cible à chaque lancer avec la probabilité 0,7 ; les lancers sont indépendants.

1. (touché ; touché ; manqué) a la probabilité 0,7 × 0,7 × 0,3 = 0,147.
2. Le lancer manqué peut être le premier, le deuxième ou le troisième : trois triplets.
3. p(exactement deux touchés) = 3 × 0,147 = 0,441.

:::

::: methode Au moins une fois
L'événement « au moins une fois » est le contraire de « jamais » : p = 1 − p(jamais). Pour les trois lancers : 1 − 0,3 × 0,3 × 0,3 = 0,973.
:::

::: piege Additionner au lieu de multiplier
**Erreur : p(6 ; pile) = 1/6 + 1/2 = 2/3.** Les deux résultats doivent se produire l'un après l'autre : on multiplie.
:::

::: verifie
On lance trois fois une pièce bien équilibrée. Quelle est la probabilité d'obtenir au moins une face ?

---

« Aucune face » est (pile ; pile ; pile), de probabilité 1/8. La réponse est 1 − 1/8 = 7/8.
:::

::: retenir
Indépendantes : on multiplie ; « au moins une fois » : 1 − p(jamais).
:::

## 🔁 Les événements dépendants

Une étagère porte 7 romans : 4 en français et 3 en arabe. On en prête deux, l'un après l'autre, au hasard.
La probabilité du second prêt dépend-elle du premier ?

::: definition
Dans une expérience faite de n expériences successives, des événements sont **dépendants** quand la réalisation de l'un influe sur la réalisation du suivant.
:::

::: propriete
Soit p₁ la probabilité de A₁, p₂ celle de A₂ si A₁ se réalise, …, pₙ celle de Aₙ si A₁, …, Aₙ₋₁ se sont tous réalisés. La probabilité que A₁, …, Aₙ se réalisent successivement est p₁ × p₂ × … × pₙ.
:::

::: exemple Deux romans prêtés

1. Premier roman en français : 4/7.
2. S'il est parti, il reste 6 romans dont 3 en français : la probabilité devient 3/6.
3. Deux romans en français : 4/7 × 3/6 = 2/7.
4. Un roman de chaque langue : français puis arabe, ou arabe puis français, soit 4/7 × 3/6 + 3/7 × 4/6 = 4/7.

:::

::: piege Garder la même composition
**Erreur : deux français avec 4/7 × 4/7 = 16/49.** Ce calcul suppose que le premier roman est revenu sur l'étagère. Sans remise, il faut recompter après chaque prêt.
:::

::: methode
À chaque étape, réécrire le contenu : combien d'objets restent, combien sont favorables. Cas limite : si l'urne ne contient qu'une boule rouge, la probabilité d'en tirer une seconde sans remise est 0.
:::

::: verifie
Sur la même étagère, on prête trois romans. Quelle est la probabilité qu'ils soient tous les trois en arabe ?

---

3/7 × 2/6 × 1/5 = 1/35.
:::

::: retenir
Dépendants : chaque probabilité se calcule après ce qui vient de se passer.
:::

> 🏆 Le hasard garde ses secrets coup par coup, mais tu sais maintenant mesurer ses chances : va défier le gardien !
