# 🎲 Dénombrement et simulation : le bazar des possibles

> 💡 « Compter, c'est ne rien oublier et ne rien compter deux fois. Et quand le hasard s'en mêle, c'est le grand nombre qui parle. »

## 🕸️ Incompatibilités : des points et des segments

Une galerie marchande prévoit six animations A, B, C, D, E et F. Certaines partagent une salle ou un animateur : elles ne peuvent pas avoir lieu le même jour. Ce sont A et B, A et C, B et C, C et D, D et E, E et F.
Combien d'animations peut-on placer le même jour, et combien de jours faut-il au minimum ?

::: definition
On représente chaque objet par un **point**, placé sur un cercle. On relie par un **segment** deux objets **incompatibles**, c'est-à-dire qui ne peuvent pas aller ensemble. Un groupe est possible quand aucun segment ne relie deux de ses points.
:::

::: figure Un segment relie deux animations incompatibles
<svg viewBox="0 0 240 210"><title>Six animations, six incompatibilités</title><circle cx="120" cy="105" r="78" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 4"/><line x1="120" y1="27" x2="187.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="27" x2="187.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="66" x2="187.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="144" x2="120" y2="183" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="183" x2="52.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="52.5" y1="144" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><circle cx="120" cy="27" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="120" y="16.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="187.5" cy="66" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="200.5" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="187.5" cy="144" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="200.5" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="120" cy="183" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="120" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="52.5" cy="144" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="39.5" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="52.5" cy="66" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="39.5" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Sur le dessin, le segment CD se lit : « C et D, jamais le même jour ».

::: exemple Le programme des animations

1. Si C a lieu, on écarte A, B et D. Il reste E et F, mais elles sont reliées : une seule des deux accompagne C.
2. Maximum le même jour : au plus une parmi A, B, C et au plus une parmi E, F, plus D. Cela fait au plus 3, et {A, D, F} convient.
3. Minimum de jours : A, B et C sont reliées deux à deux, donc il faut au moins 3 jours. Trois suffisent : {A, D, F}, puis {B, E}, puis {C}.

:::

::: piege Ne regarder que les segments de C
**Erreur : « E et F ne sont pas reliées à C, donc C, E et F vont ensemble ».** Cela tente, car chacune va bien avec C. Mais on doit vérifier **toutes** les paires du groupe : E et F sont reliées entre elles.
:::

::: methode
« Au plus un parmi A, B et C » se traduit par les trois segments AB, AC et BC. Pour prouver un minimum de jours, on cherche des points tous reliés deux à deux, puis on montre une répartition qui convient. Cas limite : dans une boucle de cinq points, on ne trouve pas trois points reliés deux à deux, et pourtant deux jours ne suffisent pas.
:::

::: verifie À toi : cinq livraisons
P et Q, R et S, S et T ne peuvent pas partir le même jour. Combien de jours faut-il au minimum pour P, Q, R, S et T ?

---

P et Q sont reliées : il faut au moins 2 jours. Deux suffisent, car {P, R, T} et {Q, S} ne contiennent aucun segment.
:::

::: retenir
Un segment = « jamais ensemble » ; dans un groupe possible, aucun segment entre deux points.
:::

## 🌳 Arbre de choix et produit

Une imprimerie propose des cartes de visite : 2 formats (petit, grand), 3 papiers (blanc, crème, gris) et 2 finitions (mat, brillant).
Combien de cartes différentes un client peut-il commander ?

::: definition
Un **arbre de choix** représente par des branches les possibilités de chaque étape. Un chemin complet, du départ jusqu'au bout, est un choix possible.
:::

::: figure De gauche à droite, chaque étape ouvre de nouvelles branches
<svg viewBox="0 0 340 262"><title>Arbre de choix : deux formats, trois papiers, deux finitions</title><text x="70" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">format</text><text x="172" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">papier</text><text x="276" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">finition</text><circle cx="12" cy="142.5" r="4" fill="#0f172a"/><line x1="12" y1="142.5" x2="46" y2="85.5" stroke="#0f6e56" stroke-width="1.6"/><text x="70" y="89.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">petit</text><line x1="93" y1="85.5" x2="148" y2="47.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="51.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">blanc</text><line x1="197" y1="47.5" x2="244" y2="38" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="42" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="47.5" x2="244" y2="57" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="61" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text><line x1="93" y1="85.5" x2="148" y2="85.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="89.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">crème</text><line x1="197" y1="85.5" x2="244" y2="76" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="80" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="85.5" x2="244" y2="95" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="99" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text><line x1="93" y1="85.5" x2="148" y2="123.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="127.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">gris</text><line x1="197" y1="123.5" x2="244" y2="114" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="118" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="123.5" x2="244" y2="133" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="137" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text><line x1="12" y1="142.5" x2="46" y2="199.5" stroke="#0f6e56" stroke-width="1.6"/><text x="70" y="203.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">grand</text><line x1="93" y1="199.5" x2="148" y2="161.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="165.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">blanc</text><line x1="197" y1="161.5" x2="244" y2="152" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="156" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="161.5" x2="244" y2="171" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="175" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text><line x1="93" y1="199.5" x2="148" y2="199.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="203.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">crème</text><line x1="197" y1="199.5" x2="244" y2="190" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="194" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="199.5" x2="244" y2="209" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="213" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text><line x1="93" y1="199.5" x2="148" y2="237.5" stroke="#0f6e56" stroke-width="1.6"/><text x="172" y="241.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">gris</text><line x1="197" y1="237.5" x2="244" y2="228" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="232" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mat</text><line x1="197" y1="237.5" x2="244" y2="247" stroke="#0f6e56" stroke-width="1.6"/><text x="250" y="251" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">brillant</text></svg>
:::

Chaque bout de branche, à droite, est une carte : « petit, blanc, mat » est la première.

::: exemple Compter les cartes

1. Le format : 2 branches.
2. Pour chaque format, 3 papiers : 2 × 3 = 6 branches, car on répète les 3 papiers sous chaque format.
3. Pour chacune, 2 finitions : 2 × 3 × 2 = 12 cartes.

:::

::: piege Additionner les choix
**Erreur : « 2 + 3 + 2 = 7 cartes ».** Cela tente, car on voit 7 possibilités sur le catalogue. Mais une carte prend un format **et** un papier **et** une finition : chaque choix se combine avec tous les suivants.
:::

::: propriete Produit des choix
Quand des choix se suivent, et que le nombre de possibilités d'une étape ne dépend pas des choix déjà faits, on **multiplie** ces nombres.

Sinon, on sépare les cas et on **additionne**. Si le papier gris n'existe qu'en mat : 2 × 2 × 2 = 8 cartes blanches ou crème, et 2 × 1 = 2 grises, soit 10 cartes.
:::

::: verifie À toi : l'opticien
Quatre montures existent chacune en 4 couleurs, une cinquième en 2 couleurs seulement. L'étui se choisit parmi 3. Combien d'achats possibles ?

---

Les couleurs dépendent de la monture, donc on additionne les cas : 4 × 4 + 1 × 2 = 18. L'étui ne dépend de rien, donc on multiplie : 18 × 3 = 54.
:::

::: retenir
Étapes qui se suivent : on multiplie. Cas séparés : on additionne.
:::

## 🔐 Répétition permise ou choix distincts

Une salle de sport donne à chaque client un code de 3 lettres, prises parmi A, B, C, D, E et F. L'ordre compte : ABC et CAB sont deux codes.
Combien de clients peut-elle inscrire ? Et si les trois lettres doivent être différentes ?

::: definition
La **répétition est permise** quand un même objet peut servir plusieurs fois, comme dans AAB. Des objets sont **deux à deux distincts** quand ils sont tous différents, comme dans BAD.
:::

::: exemple Les deux sortes de codes

1. Répétition permise : 6 choix à chaque place, car une lettre utilisée reste disponible. 6 × 6 × 6 = 6³ = 216 codes.
2. Lettres distinctes : 6 choix, puis 5, puis 4, car chaque lettre utilisée est retirée. 6 × 5 × 4 = 120 codes.
3. Codes où une lettre au moins se répète : ce sont tous les autres, 216 − 120 = 96.

:::

::: piege Oublier de retirer les objets déjà pris
**Erreur : « lettres distinctes, donc 6 × 6 × 6 ».** Cela tente, car il y a toujours 6 lettres sur le clavier. Mais après B, la lettre B n'est plus permise : il reste 5 choix, puis 4.
:::

::: methode
On traite une place après l'autre, **en commençant par la place soumise à une condition**. Quand on range des personnes, chacune n'a qu'une place : les objets sont distincts.

Cas limite : avec 3 lettres, un code de 4 lettres distinctes est impossible, et le produit le dit : 3 × 2 × 1 × 0 = 0.
:::

::: exemple La photo de l'équipe
Cinq employés se placent côte à côte, la directrice au milieu.

1. Le milieu d'abord, car il est imposé : 1 choix.
2. Les quatre autres places : 4, 3, 2, puis 1 choix. Total : 1 × 4 × 3 × 2 × 1 = 24 photos, contre 5 × 4 × 3 × 2 × 1 = 120 sans condition.

:::

::: verifie À toi : trois primes
Trois primes différentes vont à trois vendeurs différents parmi 8. Combien d'attributions ? Et si un vendeur peut en recevoir plusieurs ?

---

Les primes sont différentes, donc l'ordre compte. Vendeurs distincts : 8 × 7 × 6 = 336. Si un vendeur reste disponible après une prime : 8 × 8 × 8 = 512.
:::

::: retenir
Répétition permise : le nombre de choix ne change pas. Objets distincts : un choix de moins à chaque place.
:::

## 🤝 Former des paires, sans ordre

Six boutiques d'une même rue signent des accords : chaque boutique signe un accord avec chacune des autres. Un accord engage deux boutiques.
Combien d'accords faut-il rédiger ?

::: definition
Une **paire** est un groupe de deux objets différents, **sans ordre** : la paire « A et B » est la même que « B et A ».
:::

::: figure Six points : chaque segment est un accord
<svg viewBox="0 0 240 210"><title>Six boutiques reliées deux à deux</title><circle cx="120" cy="105" r="78" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 4"/><line x1="120" y1="27" x2="187.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="27" x2="187.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="27" x2="120" y2="183" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="27" x2="52.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="27" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="66" x2="187.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="66" x2="120" y2="183" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="66" x2="52.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="66" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="144" x2="120" y2="183" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="144" x2="52.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="187.5" y1="144" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="183" x2="52.5" y2="144" stroke="#b45309" stroke-width="2.2"/><line x1="120" y1="183" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><line x1="52.5" y1="144" x2="52.5" y2="66" stroke="#b45309" stroke-width="2.2"/><circle cx="120" cy="27" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="120" y="16.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="187.5" cy="66" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="200.5" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="187.5" cy="144" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="200.5" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="120" cy="183" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="120" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="52.5" cy="144" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="39.5" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="52.5" cy="66" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="39.5" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

De chaque point partent 5 segments, et chaque segment a deux bouts.

::: exemple Compter les accords

1. Chacune des 6 boutiques a 5 partenaires : 6 × 5 = 30.
2. L'accord entre A et B est compté deux fois : une fois chez A, une fois chez B. On divise par 2 : 30/2 = 15 accords.

:::

::: piege Oublier de diviser par 2
**Erreur : « 6 × 5 = 30 accords ».** Cela tente, car 30 est juste si l'ordre compte : pour élire un président puis un trésorier, il y a bien 30 façons. Dans un accord, les deux rôles sont les mêmes : chaque paire est comptée deux fois.
:::

::: propriete
Avec n objets (n ≥ 2), le nombre de paires sans ordre est n(n − 1)/2. Pour n = 2, on trouve bien 1.

Si l'on accepte aussi deux fois le même objet, on ajoute les n doubles. Avec 4 parfums, une glace de deux boules : 4 × 3/2 = 6 mélanges et 4 doubles, soit 10 glaces.
:::

::: verifie À toi : le sens inverse
À la fin d'une réunion, chacun a serré la main de chacun des autres, une fois. Il y a eu 45 poignées de main. Combien de personnes étaient là ?

---

n(n − 1)/2 = 45, donc n(n − 1) = 90. On cherche deux entiers qui se suivent et dont le produit est 90 : 10 × 9. Il y avait 10 personnes.
:::

::: retenir
Paires sans ordre : n(n − 1)/2. Si l'ordre compte : n(n − 1).
:::

## 🗂️ Deux caractères : remplir un tableau

Un hôtel interroge 120 clients : 70 ont pris le petit-déjeuner, 45 ont pris le dîner, et 30 ont pris les deux.
Combien n'ont pris aucun des deux repas ?

::: definition
**« A et B »** : les deux à la fois. **« Au moins un »** : l'un, l'autre, ou les deux. **« Un seul »** : l'un sans l'autre. **« Au plus un »** : aucun, ou un seul. **« Aucun »** : ni l'un ni l'autre.
:::

|                       | Dîner | Pas de dîner | Total |
| --------------------- | ----- | ------------ | ----- |
| Petit-déjeuner        | 30    | 40           | 70    |
| Pas de petit-déjeuner | 15    | 35           | 50    |
| Total                 | 45    | 75           | 120   |

::: figure Les mêmes nombres : chaque client est dans une seule zone
<svg viewBox="0 0 320 190"><title>Les 120 clients répartis en quatre zones</title><rect x="6" y="6" width="308" height="178" rx="8" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="125" cy="102" r="64" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56" stroke-width="2"/><circle cx="200" cy="102" r="64" fill="#1d4ed8" fill-opacity="0.12" stroke="#1d4ed8" stroke-width="2"/><text x="92" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">petit-déjeuner</text><text x="232" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">dîner</text><text x="98" y="107" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="162" y="107" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="228" y="107" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="290" y="170" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">35</text></svg>
:::

La case « 30 » du tableau est la zone commune aux deux disques.

::: exemple Remplir à partir des totaux

1. On place 30 dans la case commune, car c'est le seul nombre qui décrit une case et non un total.
2. Petit-déjeuner seul : 70 − 30 = 40. Dîner seul : 45 − 30 = 15.
3. Au moins un repas : 40 + 30 + 15 = 85. Aucun : 120 − 85 = 35.

:::

::: piege Additionner les deux effectifs
**Erreur : « 70 + 45 = 115 clients ont pris un repas au moins ».** Cela tente, car ce sont les deux nombres de l'énoncé. Mais les 30 clients communs sont dans 70 et dans 45 : on les retire une fois, 115 − 30 = 85.
:::

::: propriete
Au moins un = (effectif de A) + (effectif de B) − (effectif commun).

Deux contrôles avant de calculer : l'effectif commun ne dépasse pas le plus petit des deux effectifs, et « au moins un » ne dépasse pas le total. Cas limite : si rien n'est commun, on additionne simplement.
:::

::: verifie À toi : un relevé à contrôler
Sur 90 colis, 12 sont abîmés et 20 sont en retard. Un employé note « 15 colis abîmés et en retard ». Est-ce possible ? Et si c'était 5 ?

---

Non : les colis abîmés **et** en retard font partie des 12 colis abîmés, donc ils sont 12 au plus. Avec 5 : au moins un défaut, 12 + 20 − 5 = 27 colis ; aucun défaut, 90 − 27 = 63 colis.
:::

::: retenir
On place d'abord l'effectif commun, puis on complète par soustraction.
:::

## 🧩 Trois caractères : partir du centre

On interroge 100 ménages sur leurs abonnements : 57 ont la fibre, 47 la télé, 41 le mobile. 25 ont fibre et télé, 22 fibre et mobile, 18 télé et mobile ; ces trois nombres comprennent les 10 ménages qui ont les trois.
Combien de ménages n'ont aucun abonnement ?

::: definition
Trois disques qui se coupent partagent la population en **8 zones** : les trois caractères, deux exactement (3 zones), un seul (3 zones), aucun. Chaque individu est dans une seule zone.
:::

::: figure On remplit du centre vers l'extérieur
<svg viewBox="0 0 320 260"><title>Les 100 ménages répartis en huit zones</title><rect x="6" y="6" width="308" height="248" rx="8" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="125" cy="105" r="66" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56" stroke-width="2"/><circle cx="197" cy="105" r="66" fill="#1d4ed8" fill-opacity="0.12" stroke="#1d4ed8" stroke-width="2"/><circle cx="161" cy="166" r="66" fill="#b45309" fill-opacity="0.12" stroke="#b45309" stroke-width="2"/><text x="64" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Fibre</text><text x="258" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Télé</text><text x="252" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Mobile</text><text x="95" y="97" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="227" y="97" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><text x="161" y="206" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">11</text><text x="161" y="84" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="117" y="149" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="205" y="149" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="161" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="290" y="240" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text></svg>
:::

Le nombre 15 est la zone « fibre et télé, sans mobile » : ce n'est pas le 25 de l'énoncé.

::: exemple Remplir les huit zones

1. Le centre : 10.
2. Deux abonnements exactement : 25 − 10 = 15, 22 − 10 = 12, 18 − 10 = 8, car on retire ceux qui ont les trois.
3. Fibre seule : 57 − (15 + 12 + 10) = 20. De même, télé seule : 14 ; mobile seul : 11.
4. Au moins un : 10 + 15 + 12 + 8 + 20 + 14 + 11 = 90. Aucun : 100 − 90 = 10.

:::

::: piege Placer 25 dans la zone « fibre et télé »
**Erreur : « fibre seule : 57 − 25 − 22 = 10 ».** Cela tente, car on retire les deux nombres donnés. Mais les 10 ménages du centre sont dans 25 et dans 22 : on les retire deux fois. Il faut soustraire zone par zone.
:::

::: methode
On remplit du centre vers l'extérieur, puis on additionne des **zones**, jamais des disques entiers. « Au moins deux » réunit quatre zones : ici 15 + 12 + 8 + 10 = 45. Une zone peut être vide.
:::

::: exemple Le centre est inconnu
50 clients ont tous au moins une option parmi trois : 30, 25 et 20 clients. Les paires d'options ont 12, 10 et 8 clients, ceux du centre compris.

1. On note x l'effectif du centre. Zones à deux : 12 − x, 10 − x, 8 − x.
2. Zones à un : 30 − 12 − 10 + x = 8 + x, puis 5 + x et 2 + x.
3. Les sept zones font 45 + x. Or 45 + x = 50, donc x = 5.

:::

::: verifie À toi : au plus un abonnement
Parmi ces 100 ménages, quel pourcentage a au plus un abonnement ?

---

« Au plus un » réunit aucun (10) et un seul (20 + 14 + 11 = 45) : 55 ménages sur 100, soit 55 %. On retrouve 100 − 45, le contraire de « au moins deux ».
:::

::: retenir
Le centre d'abord, puis les zones à deux, puis les zones à un : on n'additionne que des zones.
:::

## 🪙 Expérience aléatoire : autant de chances ?

Deux associés jouent l'ouverture du magasin à pile ou face, avec une pièce de 1 DT et une pièce de 500 millimes lancées ensemble. L'un parie sur « une seule pile », l'autre sur « deux piles ».
Le jeu est-il équitable ?

::: definition
Quand on ne peut pas prévoir le résultat, on dit qu'il est **aléatoire** ; l'expérience est appelée **expérience aléatoire**.

Une pièce est **non truquée** s'il y a théoriquement autant de chances de voir apparaître pile que face. Un dé non truqué a autant de chances de montrer chacune de ses six faces.
:::

| Pièce de 1 DT | Pièce de 500 millimes | Nombre de piles |
| ------------- | --------------------- | --------------- |
| P             | P                     | 2               |
| P             | F                     | 1               |
| F             | P                     | 1               |
| F             | F                     | 0               |

::: exemple Comparer les deux paris

1. Chaque pièce a 2 côtés : 2 × 2 = 4 résultats, qui ont autant de chances, car les pièces sont non truquées.
2. « Une seule pile » est obtenue par 2 résultats, PF et FP ; « deux piles » par un seul, PP.
3. Le premier pari a deux fois plus de chances : le jeu n'est pas équitable.

:::

::: piege Croire que 0, 1 et 2 piles ont autant de chances
**Erreur : « il y a trois possibilités, donc une chance sur trois chacune ».** Cela tente, car on ne note que le nombre de piles. Mais ce sont les 4 résultats du tableau qui ont autant de chances, et deux d'entre eux donnent une pile.
:::

::: propriete
Quand tous les résultats ont autant de chances, on compare deux paris en comptant les résultats qui font gagner chacun.

Un dé **truqué** donne encore un résultat aléatoire : on ne peut pas le prévoir, même si une face sort plus souvent. Lâcher une pierre n'est pas une expérience aléatoire : elle tombe toujours.
:::

::: exemple Être certain malgré le hasard : le pire cas
Un carton contient 6 câbles USB et 4 câbles réseau. On pioche sans regarder et sans remettre.

1. Pour être certain d'avoir un câble réseau, on imagine le pire : les 6 câbles USB sortent d'abord.
2. Le câble suivant est forcément un câble réseau : il faut en prendre 7.

:::

::: verifie À toi : deux dés
On lance un dé rouge et un dé bleu, non truqués. La somme 4 a-t-elle autant de chances que la somme 10 ?

---

Il y a 6 × 6 = 36 résultats, qui ont autant de chances. Somme 4 : (1 ; 3), (2 ; 2), (3 ; 1). Somme 10 : (4 ; 6), (5 ; 5), (6 ; 4). Trois résultats chacune : oui, autant de chances.
:::

::: retenir
On liste les résultats qui ont autant de chances, puis on compte ceux qui réalisent ce que l'on attend.
:::

## 📉 Fréquences, grand nombre et simulation

Un forain affirme que sa pièce est non truquée. On la lance 20 fois : pile sort 13 fois (valeurs d'illustration).
Faut-il l'accuser de tricher, ou lancer encore ?

::: definition
La **fréquence d'apparition** d'un résultat est le nombre de fois où il sort, divisé par le nombre de lancers.

**Simuler** une situation, c'est la remplacer par une expérience facile à répéter où les résultats ont les mêmes chances. Pour simuler une pièce, on peut tirer un chiffre au hasard de 0 à 9 et noter pile s'il est pair : 5 chiffres sur 10.
:::

| Lancers en tout   | 20   | 100  | 200   | 500   | 1 000 |
| ----------------- | ---- | ---- | ----- | ----- | ----- |
| Piles en tout     | 13   | 46   | 103   | 243   | 497   |
| Fréquence cumulée | 0,65 | 0,46 | 0,515 | 0,486 | 0,497 |

::: figure La fréquence cumulée se rapproche de la ligne en tirets, à 0,5
<svg viewBox="0 0 320 214"><title>Fréquence cumulée de pile selon le nombre de lancers</title><line x1="46" y1="176" x2="306" y2="176" stroke="#cbd5e1" stroke-width="0.8"/><text x="40" y="180" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,3</text><line x1="46" y1="138.5" x2="306" y2="138.5" stroke="#cbd5e1" stroke-width="0.8"/><text x="40" y="142.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><line x1="46" y1="101" x2="306" y2="101" stroke="#cbd5e1" stroke-width="0.8"/><text x="40" y="105" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text><line x1="46" y1="63.5" x2="306" y2="63.5" stroke="#cbd5e1" stroke-width="0.8"/><text x="40" y="67.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><line x1="46" y1="26" x2="306" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><text x="40" y="30" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,7</text><line x1="46" y1="173" x2="46" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="46" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="98" y1="173" x2="98" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="98" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="150" y1="173" x2="150" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="150" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="202" y1="173" x2="202" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="202" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="254" y1="173" x2="254" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="254" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">800</text><line x1="306" y1="173" x2="306" y2="179" stroke="#0f172a" stroke-width="1.2"/><text x="306" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 000</text><line x1="46" y1="176" x2="306" y2="176" stroke="#0f172a" stroke-width="1.6"/><line x1="46" y1="176" x2="46" y2="26" stroke="#0f172a" stroke-width="1.6"/><line x1="46" y1="101" x2="306" y2="101" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><polyline points="51.2,44.8 72,116 98,95.4 176,106.2 306,102.1" fill="none" stroke="#0f6e56" stroke-width="2.4"/><circle cx="51.2" cy="44.8" r="3.8" fill="#0f6e56"/><circle cx="72" cy="116" r="3.8" fill="#0f6e56"/><circle cx="98" cy="95.4" r="3.8" fill="#0f6e56"/><circle cx="176" cy="106.2" r="3.8" fill="#0f6e56"/><circle cx="306" cy="102.1" r="3.8" fill="#0f6e56"/><text x="176" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nombre total de lancers</text><text x="8" y="13" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fréquence de pile</text></svg>
:::

Chaque point réunit tous les lancers faits depuis le début, pas seulement les derniers.

::: exemple Cumuler deux séries

1. Première série : 13 piles en 20 lancers. Deuxième série : 33 piles en 80 lancers.
2. On ajoute les piles et on ajoute les lancers : 13 + 33 = 46 piles en 20 + 80 = 100 lancers.
3. La fréquence cumulée est 46/100 = 0,46.

:::

::: piege Faire la moyenne des fréquences
**Erreur : « (0,65 + 0,4125)/2 ≈ 0,53 ».** Cela tente, car il y a deux fréquences. Mais la deuxième série compte quatre fois plus de lancers : on cumule les nombres, pas les fréquences.
:::

::: propriete Stabilisation de la fréquence (admis)
Quand le nombre de lancers devient grand, la fréquence se stabilise autour de la **fréquence attendue** : le nombre de résultats qui conviennent, divisé par le nombre de résultats ayant autant de chances. Pour un dé non truqué, chaque face est attendue 1 fois sur 6, soit environ 100 fois en 600 lancers.

Une hypothèse n'est jamais prouvée : elle est **plausible** si la fréquence est proche de la valeur attendue après beaucoup de lancers, **douteuse** si elle en reste loin. Avec 20 lancers, on ne conclut rien.
:::

::: verifie À toi : la roue du forain
Une roue a 4 secteurs de même taille. En 1 000 tours, le rouge sort 331 fois. Que penser de l'hypothèse « la roue est non truquée » ?

---

La fréquence attendue est 1/4 = 0,25 et on observe 331/1 000 = 0,331. Après 1 000 tours, l'écart est grand : l'hypothèse est douteuse. Ce n'est pas une preuve, mais on relance pour voir si l'écart persiste.
:::

::: retenir
On cumule les nombres, puis on divise ; seule une longue série permet de juger une hypothèse.
:::

> 🏆 Tu sais maintenant compter sans oublier ni répéter, et interroger le hasard sans te laisser piéger par quelques lancers. Le bazar n'a plus de secret : à toi la prochaine porte.
