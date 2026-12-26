# 🎲 Probabilités — mesurer le hasard

> 💡 « Le prochain résultat, on l'ignore ; ses chances, on sait les calculer. »

Un nombre entre 0 et 1 va mesurer les chances d'un événement. Huit notions : le vocabulaire et les fréquences, la définition d'une probabilité, le contraire et la réunion, l'équiprobabilité, les dénombrements, puis les épreuves successives et « au moins un ». Avant tout calcul : **quelle est l'expérience, quelles sont ses issues, ont-elles toutes la même chance ?**

## 🧢 Expérience aléatoire, événements et fréquences

Amel lance une capsule de bouteille : elle retombe « à l'endroit » ou « à l'envers ».
Peut-on prévoir un lancer ? Et la proportion de « à l'endroit » sur des milliers de lancers ?

::: definition
Une **expérience aléatoire** (ou **épreuve**) est une expérience dont on ne peut pas prévoir le résultat. Chaque résultat possible est une **issue** ; l'ensemble des issues est l'**univers** E. Un **événement** est une partie de E ; s'il contient une seule issue, il est **élémentaire**.
E est l'événement **certain**, ∅ l'événement **impossible**. Le **contraire** Ā de A contient les issues de E qui ne sont pas dans A. A et B sont **incompatibles** s'ils n'ont aucune issue commune : A ∩ B = ∅.
La **fréquence** d'un résultat est le nombre de fois où on l'obtient, divisé par le nombre d'essais.
:::

Voici un relevé **imaginé pour l'exemple**.

| Nombre de lancers | 50 | 200 | 1000 | 4000 |
|---|---|---|---|---|
| Fois « à l'endroit » | 31 | 112 | 583 | 2324 |
| Fréquence | 0,620 | 0,560 | 0,583 | 0,581 |

::: figure Les quatre fréquences du tableau : d'abord dispersées, puis proches de 0,58 (pointillés) ; l'axe horizontal n'est pas à l'échelle
<svg viewBox="0 0 340 222"><title>Fréquence de la position à l’endroit selon le nombre de lancers</title><line x1="52.0" y1="180.0" x2="330.0" y2="180.0" stroke="#0f172a" stroke-width="1.8"/><line x1="52.0" y1="180.0" x2="52.0" y2="18.0" stroke="#0f172a" stroke-width="1.8"/><line x1="48.0" y1="180.0" x2="52.0" y2="180.0" stroke="#0f172a" stroke-width="1.8"/><text x="42.0" y="184.0" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,50</text><line x1="48.0" y1="130.0" x2="52.0" y2="130.0" stroke="#0f172a" stroke-width="1.8"/><text x="42.0" y="134.0" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,55</text><line x1="48.0" y1="80.0" x2="52.0" y2="80.0" stroke="#0f172a" stroke-width="1.8"/><text x="42.0" y="84.0" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,60</text><line x1="48.0" y1="30.0" x2="52.0" y2="30.0" stroke="#0f172a" stroke-width="1.8"/><text x="42.0" y="34.0" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,65</text><line x1="52.0" y1="100.0" x2="330.0" y2="100.0" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/><text x="330.0" y="115.0" font-size="12" text-anchor="end" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,58</text><text x="90.0" y="196.0" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">50</text><text x="158.0" y="196.0" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">200</text><text x="226.0" y="196.0" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1000</text><text x="294.0" y="196.0" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4000</text><line x1="90.0" y1="60.0" x2="158.0" y2="120.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="158.0" y1="120.0" x2="226.0" y2="97.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="226.0" y1="97.0" x2="294.0" y2="99.0" stroke="#0f6e56" stroke-width="1.6"/><circle cx="90.0" cy="60.0" r="4" fill="#0f6e56"/><circle cx="158.0" cy="120.0" r="4" fill="#0f6e56"/><circle cx="226.0" cy="97.0" r="4" fill="#0f6e56"/><circle cx="294.0" cy="99.0" r="4" fill="#0f6e56"/><text x="58.0" y="14.0" font-size="11" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fréquence</text><text x="190.0" y="214.0" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">nombre de lancers</text></svg>
:::

::: exemple Lire le tableau, puis nommer des événements
1. Après 50 lancers, la fréquence est 31/50 = 0,620.
2. Après 4000 lancers, elle est 2324/4000 = 0,581 : quand les essais se multiplient, la fréquence tend à se stabiliser.
3. On prend donc 0,58 comme **estimation** de la probabilité de « à l'endroit ».
4. Autre épreuve : on tire un jeton parmi des jetons numérotés de 1 à 9. A « multiple de 4 » = {4 ; 8} et B « nombre impair » = {1 ; 3 ; 5 ; 7 ; 9} sont incompatibles.

:::

::: piege
**Erreur : prendre « incompatibles » pour « contraires ».** Avec les jetons, A et B n'ont rien en commun, mais le contraire de A n'est pas B : Ā = {1 ; 2 ; 3 ; 5 ; 6 ; 7 ; 9} contient aussi 2 et 6. Le contraire prend **tout** ce qui n'est pas dans A.
:::

::: propriete
Une fréquence observée sur un grand nombre d'essais donne une valeur approchée de la probabilité, pas la valeur exacte. Deux contraires sont toujours incompatibles ; deux événements incompatibles ne sont pas forcément contraires.
:::

::: verifie À toi : des multiples
On tire un jeton parmi des jetons numérotés de 1 à 20. Les événements « multiple de 5 » et « multiple de 6 » sont-ils incompatibles ?

---

{5 ; 10 ; 15 ; 20} et {6 ; 12 ; 18} n'ont aucun nombre commun : oui. Ils ne sont pas contraires, car 1 n'est dans aucun des deux.
:::

::: retenir
Incompatibles : aucune issue commune. Contraire : toutes les autres issues. La fréquence se stabilise près de la probabilité.
:::

## ⚖️ Définir une probabilité sur un univers fini

Un distributeur lâche un bonbon à la menthe, au citron, à la fraise ou à l'orange, sans donner la même chance à chaque parfum.
Comment décrire ses chances ?

::: definition
Soit E l'univers, fini, d'une épreuve. Une **probabilité** p sur E associe à chaque événement A un nombre p(A) de [0 ; 1] tel que :
- p(E) = 1 et p(∅) = 0 ;
- p(A) est la somme des probabilités des événements élémentaires de A.
:::

Par conséquent, la somme des probabilités de toutes les issues vaut 1.

::: exemple Le distributeur
La menthe a la probabilité 0,35, le citron 0,25, et l'orange trois fois plus de chances que la fraise. On note x la probabilité de la fraise.
1. La somme vaut 1 : 0,35 + 0,25 + x + 3x = 1.
2. Donc 4x = 0,4 et x = 0,1 ; l'orange a la probabilité 0,3.
3. Pour « menthe ou orange », on ajoute les deux issues : 0,35 + 0,3 = 0,65.

:::

::: exemple Un dé truqué
Chaque face paire d'un dé à six faces a trois fois plus de chances que chaque face impaire. Une face impaire a la probabilité q.
1. Trois faces à q et trois faces à 3q : 3q + 9q = 12q = 1, donc q = 1/12.
2. p(nombre pair) = 9q = 3/4.

:::

::: piege
**Erreur : donner la même chance à chaque issue sans que l'énoncé le permette.** Quatre parfums ne donnent pas 1/4 à la fraise : elle a ici la probabilité 0,1.
:::

::: propriete
Quand certaines probabilités sont inconnues, on écrit que leur somme avec les autres vaut 1, puis on résout.
:::

::: verifie À toi : trouver les trois probabilités
Une épreuve a trois issues a, b, c avec p(a) = 2k, p(b) = 3k et p(c) = 5k. Calcule-les.

---

10k = 1, donc k = 0,1 : p(a) = 0,2 ; p(b) = 0,3 ; p(c) = 0,5.
:::

::: retenir
Sur un univers fini, les probabilités des issues sont dans [0 ; 1] et leur somme vaut 1.
:::

## ➕ Contraire et réunion

Dans un village, on choisit une maison au hasard. A : « elle a un panneau solaire », B : « elle a un puits ». p(A) = 0,38 ; p(B) = 0,47 ; et la probabilité d'avoir les deux est 0,21.
Quelle est la probabilité d'avoir au moins l'un des deux ?

::: propriete
A ∩ B se lit « A et B » ; A ∪ B se lit « A ou B », c'est-à-dire A, B, ou les deux. Soit p une probabilité sur un univers fini E.
- Pour tout événement A : p(Ā) = 1 − p(A).
- Pour tous événements A et B : p(A ∪ B) = p(A) + p(B) − p(A ∩ B).
- Si A et B sont incompatibles : p(A ∪ B) = p(A) + p(B).
- Si toutes les issues de A sont dans B (on note A ⊂ B) : p(A) ≤ p(B), car p(B) ajoute au moins les mêmes probabilités.
:::

::: figure La bande représente toutes les maisons : la zone commune 0,21 est à la fois dans A et dans B
<svg viewBox="0 0 340 128"><title>Une bande partagée selon les événements A et B</title><rect x="20.0" y="50.0" width="51.0" height="36.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="45.5" y="73.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,17</text><rect x="71.0" y="50.0" width="63.0" height="36.0" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="102.5" y="73.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,21</text><rect x="134.0" y="50.0" width="78.0" height="36.0" fill="#fed7aa" stroke="#0f172a" stroke-width="1.4"/><text x="173.0" y="73.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,26</text><rect x="212.0" y="50.0" width="108.0" height="36.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="266.0" y="73.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,36</text><line x1="20.0" y1="40.0" x2="134.0" y2="40.0" stroke="#0f6e56" stroke-width="2.4"/><line x1="20.0" y1="40.0" x2="20.0" y2="46.0" stroke="#0f6e56" stroke-width="2.4"/><line x1="134.0" y1="40.0" x2="134.0" y2="46.0" stroke="#0f6e56" stroke-width="2.4"/><text x="77.0" y="30.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A : 0,38</text><line x1="71.0" y1="98.0" x2="212.0" y2="98.0" stroke="#b45309" stroke-width="2.4"/><line x1="71.0" y1="98.0" x2="71.0" y2="92.0" stroke="#b45309" stroke-width="2.4"/><line x1="212.0" y1="98.0" x2="212.0" y2="92.0" stroke="#b45309" stroke-width="2.4"/><text x="141.5" y="118.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B : 0,47</text><text x="266.0" y="30.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ni A ni B</text></svg>
:::

::: exemple Panneau et puits
1. Additionner 0,38 et 0,47 compte deux fois la zone commune : on la retranche une fois.
2. p(A ∪ B) = 0,38 + 0,47 − 0,21 = 0,64.
3. « Ni panneau ni puits » est le contraire de A ∪ B : 1 − 0,64 = 0,36.
4. « Un panneau mais pas de puits » : 0,38 − 0,21 = 0,17.

:::

::: piege
**Erreur : écrire p(A ∪ B) = p(A) + p(B) sans regarder A ∩ B.** Ici 0,38 + 0,47 = 0,85 compte deux fois les maisons qui ont les deux.
:::

::: verifie À toi : retrouver l'intersection
p(A) = 0,6 ; p(B) = 0,25 et p(A ∪ B) = 0,7. Que vaut p(A ∩ B) ?

---

0,7 = 0,6 + 0,25 − p(A ∩ B), donc p(A ∩ B) = 0,15.
:::

::: retenir
p(Ā) = 1 − p(A) et p(A ∪ B) = p(A) + p(B) − p(A ∩ B).
:::

## 🎯 Équiprobabilité : compter les issues

On lance deux dés équilibrés à quatre faces, un premier et un second, et on ajoute les deux nombres.
Les sept sommes possibles, de 2 à 8, ont-elles la même chance ?

::: propriete
Quand toutes les issues ont la même probabilité, on est en **équiprobabilité** (on dit aussi que la loi est **uniforme**). On le sait par l'énoncé : « dé équilibré », « au hasard », objets indiscernables au toucher. Si card E = N, chaque issue a la probabilité 1/N et, pour tout événement A,
p(A) = card A / card E.
:::

::: figure Les 16 couples sont équiprobables ; les 4 cases jaunes donnent la somme 5
<svg viewBox="-10 0 310 192"><title>Les seize couples de deux dés à quatre faces et leurs sommes</title><text x="175.0" y="16.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">second dé</text><text x="22.0" y="118.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">premier</text><text x="22.0" y="133.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">dé</text><text x="96.0" y="40.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="148.0" y="40.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="200.0" y="40.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="252.0" y="40.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="56.0" y="70.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><rect x="70.0" y="48.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="96.0" y="70.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><rect x="122.0" y="48.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="148.0" y="70.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><rect x="174.0" y="48.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="200.0" y="70.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><rect x="226.0" y="48.0" width="52.0" height="34.0" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="70.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="56.0" y="104.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><rect x="70.0" y="82.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="96.0" y="104.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><rect x="122.0" y="82.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="148.0" y="104.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><rect x="174.0" y="82.0" width="52.0" height="34.0" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="200.0" y="104.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><rect x="226.0" y="82.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="104.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="56.0" y="138.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><rect x="70.0" y="116.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="96.0" y="138.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><rect x="122.0" y="116.0" width="52.0" height="34.0" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="148.0" y="138.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><rect x="174.0" y="116.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="200.0" y="138.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><rect x="226.0" y="116.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="138.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><text x="56.0" y="172.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><rect x="70.0" y="150.0" width="52.0" height="34.0" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="96.0" y="172.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><rect x="122.0" y="150.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="148.0" y="172.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><rect x="174.0" y="150.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="200.0" y="172.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><rect x="226.0" y="150.0" width="52.0" height="34.0" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="172.0" font-size="14" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text></svg>
:::

::: exemple Les sommes
1. L'issue est le couple (premier dé ; second dé) : card E = 4 × 4 = 16.
2. « Somme 5 » : {(1 ; 4), (2 ; 3), (3 ; 2), (4 ; 1)}, donc p = 4/16 = 1/4.
3. « Somme 2 » : le seul couple (1 ; 1), donc p = 1/16.

:::

::: piege
**Erreur : prendre les sommes pour des issues équiprobables.** Il y a 7 sommes, mais « somme 5 » n'a pas la probabilité 1/7 : elle réunit 4 couples, alors que « somme 2 » n'en a qu'un.
:::

::: verifie À toi : une grande somme
Avec les mêmes dés, quelle est la probabilité d'une somme au moins égale à 7 ?

---

Les couples (3 ; 4), (4 ; 3) et (4 ; 4) conviennent : p = 3/16.
:::

::: retenir
En équiprobabilité : nombre de cas favorables divisé par nombre de cas possibles. On choisit un univers dont les issues ont la même chance.
:::

## 🧮 Dénombrer pour calculer

Une étagère porte 10 livres différents : 6 romans et 4 recueils de poèmes. On en prend 3 au hasard, d'un seul geste.
Quelle est la probabilité d'avoir exactement 2 recueils ?

::: methode
On reconnaît le type de tirage, puis on compte **card E et card A de la même façon** (chapitre « Dénombrement ») :

| Tirage de p objets parmi n | Ordre | Nombre de résultats |
|---|---|---|
| simultané | non | Cₙᵖ |
| successif sans remise | oui | Aₙᵖ |
| successif avec remise | oui | nᵖ |

Ici, p est un nombre d'objets, pas une probabilité.
:::

::: exemple Les trois livres
1. Tirage simultané : card E = C₁₀³ = 120.
2. A « exactement 2 recueils » : on choisit 2 recueils parmi 4 **et** 1 roman parmi 6, donc card A = C₄² × C₆¹ = 6 × 6 = 36.
3. p(A) = 36/120 = 3/10.
4. « Aucun recueil » : C₆³ = 20 cas, soit une probabilité de 20/120 = 1/6.

:::

::: piege
**Erreur : compter l'ordre en haut et pas en bas, ou l'inverse.** 36/A₁₀³ = 36/720 mélange des groupes sans ordre et des listes ordonnées.
:::

::: verifie À toi : deux recueils
Sur la même étagère, on prend 2 livres d'un seul geste. Quelle est la probabilité de deux recueils ?

---

C₄²/C₁₀² = 6/45 = 2/15.
:::

::: retenir
Même modèle de comptage pour les cas favorables et les cas possibles.
:::

## 🚦 Épreuves successives indépendantes

Sur son trajet, Yosra passe deux feux. Le premier est vert avec la probabilité 0,6, le second avec la probabilité 0,7, et l'un n'a aucun effet sur l'autre.
Quelle est la probabilité de les trouver verts tous les deux ?

::: definition
Dans une suite de n épreuves, des événements A₁, …, Aₙ (un par épreuve) sont **indépendants** quand la réalisation de l'un n'influe pas sur le suivant. La probabilité qu'ils se réalisent successivement est alors p₁ × p₂ × … × pₙ, où pᵢ est la probabilité de Aᵢ (admis).
:::

Un **arbre de choix** montre tous les chemins : on **multiplie** le long d'un chemin et on **additionne** les chemins qui réalisent le même événement. Des tirages avec remise sont indépendants : l'urne retrouve sa composition.

::: figure V : feu vert ; R : feu non vert. La probabilité de chaque chemin est écrite au bout
<svg viewBox="0 0 360 240"><title>Arbre des deux feux, V pour vert et R pour non vert</title><line x1="30.0" y1="120.0" x2="118.0" y2="62.0" stroke="#0f172a" stroke-width="1.8"/><text x="68.0" y="85.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,6</text><text x="134.0" y="67.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><line x1="150.0" y1="62.0" x2="236.0" y2="30.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="41.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,7</text><text x="250.0" y="35.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><text x="268.0" y="35.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,42</text><line x1="150.0" y1="62.0" x2="236.0" y2="94.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="93.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,3</text><text x="250.0" y="99.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="268.0" y="99.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,18</text><line x1="30.0" y1="120.0" x2="118.0" y2="178.0" stroke="#0f172a" stroke-width="1.8"/><text x="68.0" y="165.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,4</text><text x="134.0" y="183.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><line x1="150.0" y1="178.0" x2="236.0" y2="146.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="157.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,7</text><text x="250.0" y="151.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><text x="268.0" y="151.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,28</text><line x1="150.0" y1="178.0" x2="236.0" y2="210.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="209.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,3</text><text x="250.0" y="215.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="268.0" y="215.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,12</text><circle cx="30" cy="120" r="4" fill="#0f172a"/></svg>
:::

::: exemple Les deux feux
1. Deux verts : un seul chemin, V puis V : 0,6 × 0,7 = 0,42.
2. Exactement un vert : deux chemins, V puis R, ou R puis V.
3. p = 0,6 × 0,3 + 0,4 × 0,7 = 0,18 + 0,28 = 0,46.

:::

::: piege
**Erreur : additionner le long d'un chemin.** 0,6 + 0,7 = 1,3 dépasse 1. Et pour « exactement un vert », garder le seul chemin V puis R oublie le chemin R puis V.
:::

::: verifie À toi : aucun vert
Quelle est la probabilité de ne trouver aucun feu vert ?

---

Chemin R puis R : 0,4 × 0,3 = 0,12.
:::

::: retenir
Épreuves indépendantes : on multiplie le long d'un chemin, on additionne les chemins favorables.
:::

## 🧦 Épreuves successives dépendantes

Un tiroir contient 6 chaussettes noires et 4 grises. On en prend deux au hasard, l'une après l'autre, sans remettre la première.
Si la première est noire, la deuxième a-t-elle encore 6 chances sur 10 d'être noire ?

::: propriete
Des événements sont **dépendants** quand la réalisation de l'un influe sur le suivant. Soit p₁ la probabilité de A₁, p₂ celle de A₂ si A₁ se réalise, …, pₙ celle de Aₙ si A₁, …, Aₙ₋₁ se sont **tous** réalisés. La probabilité que A₁, …, Aₙ se réalisent successivement est p₁ × p₂ × … × pₙ (admis).
:::

::: figure N : noire ; G : grise. Au second niveau, il ne reste que 9 chaussettes
<svg viewBox="0 0 360 240"><title>Arbre des deux chaussettes, N pour noire et G pour grise</title><line x1="30.0" y1="120.0" x2="118.0" y2="62.0" stroke="#0f172a" stroke-width="1.8"/><text x="68.0" y="85.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6/10</text><text x="134.0" y="67.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><line x1="150.0" y1="62.0" x2="236.0" y2="30.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="41.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5/9</text><text x="250.0" y="35.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="268.0" y="35.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">30/90</text><line x1="150.0" y1="62.0" x2="236.0" y2="94.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="93.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4/9</text><text x="250.0" y="99.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="268.0" y="99.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">24/90</text><line x1="30.0" y1="120.0" x2="118.0" y2="178.0" stroke="#0f172a" stroke-width="1.8"/><text x="68.0" y="165.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4/10</text><text x="134.0" y="183.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><line x1="150.0" y1="178.0" x2="236.0" y2="146.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="157.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6/9</text><text x="250.0" y="151.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="268.0" y="151.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">24/90</text><line x1="150.0" y1="178.0" x2="236.0" y2="210.0" stroke="#0f172a" stroke-width="1.8"/><text x="190.0" y="209.0" font-size="13" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3/9</text><text x="250.0" y="215.0" font-size="14" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="268.0" y="215.0" font-size="12" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12/90</text><circle cx="30" cy="120" r="4" fill="#0f172a"/></svg>
:::

::: exemple Les chaussettes
1. Deux noires : 6/10 × 5/9 = 1/3, car après une noire il reste 5 noires sur 9.
2. Deux grises : 4/10 × 3/9 = 2/15.
3. « De la même couleur » : 1/3 + 2/15 = 7/15.
4. Trois prises sans remise, toutes noires : 6/10 × 5/9 × 4/8 = 1/6.

:::

::: piege
**Erreur : garder la composition de départ.** 6/10 × 6/10 décrit un tirage **avec** remise. Sans remise, le second facteur se calcule sur 9 chaussettes.
:::

::: verifie À toi : une de chaque
Quelle est la probabilité d'obtenir une noire et une grise, dans un ordre quelconque, en deux prises sans remise ?

---

N puis G, ou G puis N : 6/10 × 4/9 + 4/10 × 6/9 = 48/90 = 8/15.
:::

::: retenir
Sans remise : à chaque branche, on recompte ce qui reste.
:::

## ✳️ « Au moins un » et « exactement k »

Nour répond au hasard, et indépendamment d'une question à l'autre, à 4 questions qui ont chacune 4 réponses dont une seule juste.
Quelle est la probabilité d'avoir au moins une réponse juste ? exactement deux ?

::: methode
- « Au moins un » est le contraire de « aucun » : p(au moins un) = 1 − p(aucun).
- « Exactement k réussites sur n épreuves » indépendantes, de même probabilité de réussite : on calcule la probabilité d'**un** chemin, puis on la multiplie par le nombre de chemins, Cₙᵏ (on choisit les places des réussites).
:::

::: figure J : réponse juste ; F : réponse fausse. Il y a C₄² = 6 chemins avec exactement deux J
<svg viewBox="0 0 230 200"><title>Les six chemins qui donnent exactement deux réponses justes sur quatre</title><text x="52.0" y="16.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q1</text><text x="92.0" y="16.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q2</text><text x="132.0" y="16.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q3</text><text x="172.0" y="16.0" font-size="12" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q4</text><rect x="34.0" y="26.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="42.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="74.0" y="26.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="42.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="114.0" y="26.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="42.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="154.0" y="26.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="42.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="34.0" y="54.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="70.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="74.0" y="54.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="70.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="114.0" y="54.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="70.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="154.0" y="54.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="70.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="34.0" y="82.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="98.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="74.0" y="82.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="98.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="114.0" y="82.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="98.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="154.0" y="82.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="98.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="34.0" y="110.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="126.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="74.0" y="110.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="126.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="114.0" y="110.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="126.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="154.0" y="110.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="126.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="34.0" y="138.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="154.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="74.0" y="138.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="154.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="114.0" y="138.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="154.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="154.0" y="138.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="154.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="34.0" y="166.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="52.0" y="182.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="74.0" y="166.0" width="36.0" height="22.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="92.0" y="182.0" font-size="13" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><rect x="114.0" y="166.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="132.0" y="182.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text><rect x="154.0" y="166.0" width="36.0" height="22.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.4"/><text x="172.0" y="182.0" font-size="13" text-anchor="middle" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">J</text></svg>
:::

::: exemple Les réponses de Nour
1. Une réponse est juste avec la probabilité 1/4 et fausse avec la probabilité 3/4.
2. Aucune juste : (3/4)⁴ = 81/256, donc au moins une juste : 1 − 81/256 = 175/256.
3. Un chemin à deux justes : (1/4)² × (3/4)² = 9/256.
4. Exactement deux justes : 6 × 9/256 = 54/256 = 27/128.

:::

::: piege
**Erreur : additionner les chances de chaque essai.** 4 × 1/4 = 1 annoncerait une réussite certaine, alors que les 4 réponses peuvent être fausses. Autre confusion : le contraire de « au moins une juste » est « aucune juste », pas « toutes justes ».
:::

::: verifie À toi : des colis
Trois colis arrivent à temps indépendamment les uns des autres, chacun avec la probabilité 0,9. Quelle est la probabilité qu'exactement deux arrivent à temps ?

---

Un chemin : 0,9 × 0,9 × 0,1 = 0,081 ; il y en a 3 : p = 0,243.
:::

::: retenir
Au moins un : 1 − p(aucun). Exactement k : la probabilité d'un chemin, multipliée par le nombre de chemins.
:::
