# ⚛️ Un modèle de répartition des électrons — l'ordre caché du cortège électronique

> 💡 «Un atome ne range pas ses électrons au hasard : il remplit ses couches une à une, et c'est la dernière qui décide de sa chimie.»

Tu sais déjà qu'un atome de nombre de charge Z possède Z électrons, qui forment son cortège (ou nuage) électronique. Sept notions te disent comment ces électrons s'organisent : les couches électroniques, les deux règles de remplissage, la formule électronique, le schéma des couches, les électrons de valence et la structure électronique des ions simples. On suppose acquis le nombre de charge Z (ou numéro atomique), l'électroneutralité de l'atome (Z protons, Z électrons), le nombre de masse A = Z + N, où N est le nombre de neutrons, l'ion monoatomique et l'élément chimique.

## 🧲 Des électrons plus ou moins retenus : les couches K, L, M

Le noyau, chargé positivement, attire les électrons, chargés négativement. Pour arracher un électron à un atome, il faut donc fournir de l'énergie. L'expérience montre que cette énergie n'est pas la même pour tous les électrons d'un même atome : certains s'arrachent plus facilement que d'autres.
Si les électrons ne sont pas tous retenus de la même façon, comment sont-ils rangés autour du noyau ?

::: definition
**Couches électroniques ou niveaux d'énergie** — Les électrons d'un atome se répartissent sur des couches, ou niveaux d'énergie, repérées par un nombre entier n = 1, 2, 3… et désignées par les lettres K, L, M, N…
:::

| Rang n | 1   | 2   | 3   | 4   |
| ------ | --- | --- | --- | --- |
| Couche | K   | L   | M   | N   |

::: figure Les couches entourent le noyau : K est la plus proche, puis viennent L et M, de plus en plus loin
<svg viewBox="0 0 340 250"><title>Le noyau entouré des couches K, L et M</title><circle cx="170" cy="130" r="40" fill="none" stroke="#0f6e56" stroke-width="2"/><circle cx="170" cy="130" r="70" fill="none" stroke="#2563eb" stroke-width="2"/><circle cx="170" cy="130" r="100" fill="none" stroke="#7c3aed" stroke-width="2"/><circle cx="170" cy="130" r="16" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="136" text-anchor="middle" font-size="18" font-weight="700" fill="#0f172a">+</text><text x="212" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">K</text><text x="236" y="87" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">L</text><text x="261" y="70" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text></svg>
:::

Sur la figure, le rang n se lit de l'intérieur vers l'extérieur : n = 1 pour la couche K, contre le noyau, n = 3 pour la couche M, la plus éloignée des trois.

::: exemple Quel électron s'arrache le plus facilement ?
Observation : dans un même atome, on compare un électron de la couche K et un électron de la couche M.

1. La couche K a le rang n = 1 : c'est la plus proche du noyau, donc ses électrons sont les plus attirés par lui.
2. La couche M a le rang n = 3 : plus éloignée, elle porte des électrons moins attirés.
3. Il faut donc moins d'énergie pour arracher l'électron de la couche M : c'est lui qui s'arrache le plus facilement.

:::

::: piege
**Erreur : croire que les électrons les plus éloignés du noyau sont les plus retenus, ou que tous le sont autant.** On l'imagine parce qu'une couche éloignée semble envelopper et protéger l'atome. Mais l'attraction du noyau diminue avec la distance : les électrons de la couche K sont les plus retenus, ceux de la couche la plus éloignée les moins retenus.
:::

::: propriete
**Liaison des électrons au noyau.** Plus le rang n d'une couche est petit, plus elle est proche du noyau et plus ses électrons sont retenus. Les électrons de la couche K sont les plus attirés par le noyau.
Cas limite : l'atome d'hydrogène (Z = 1) n'a qu'un électron, sur la couche K ; il n'y a rien à comparer.
:::

::: verifie À toi : deux électrons à comparer
Dans un même atome, un électron est sur la couche L, un autre sur la couche M. Lequel demande le plus d'énergie pour être arraché ?

---

L'électron de la couche L : de rang n = 2, elle est plus proche du noyau que la couche M (n = 3), donc ses électrons sont plus retenus et plus difficiles à arracher.
:::

::: retenir
Les électrons sont rangés sur des couches K, L, M… de rang n = 1, 2, 3… ; plus la couche est proche du noyau, plus ses électrons sont retenus.
:::

## 📦 Première règle : au plus 2n² électrons par couche

L'atome de soufre possède 16 électrons. Puisque la couche K est la plus proche du noyau, pourquoi ne pas y loger les 16 ?
Combien d'électrons une couche peut-elle accueillir ?

::: definition
**Première règle de remplissage** — Une couche de rang n ne peut contenir qu'un nombre limité d'électrons, égal à 2n².
Une couche qui contient ce nombre maximal d'électrons est dite **saturée**.
:::

| Couche | Rang n | Nombre maximal d'électrons 2n² |
| ------ | ------ | ------------------------------ |
| K      | 1      | 2                              |
| L      | 2      | 8                              |
| M      | 3      | 18                             |

Dans le tableau, la dernière colonne est 2 × n² calculé pour chaque rang : c'est le nombre d'électrons qui sature la couche.

::: exemple Calculer la capacité de chaque couche
Observation : il faut loger les 16 électrons de l'atome de soufre.

1. Couche K, n = 1 : 2 × 1² = 2 électrons au plus. Les 16 électrons du soufre ne tiennent donc pas sur K.
2. Couche L, n = 2 : on élève d'abord n au carré, 2² = 4, puis on multiplie par 2 : 8 électrons au plus.
3. Couche M, n = 3 : 3² = 9 et 2 × 9 = 18 électrons au plus, et non 2 × 3 = 6, car le carré porte sur n.
4. K et L réunies n'accueillent que 2 + 8 = 10 électrons : pour le soufre, il faudra aussi la couche M.

:::

::: piege
**Erreur : croire que toute couche a une capacité de 8 électrons.** Le nombre 8 revient souvent, car c'est la capacité de la couche L. Mais la capacité maximale dépend de la couche : 2 pour K, 8 pour L, 18 pour M. Au sens de la définition 2n², une couche M qui porte 8 électrons n'est donc pas pleine : elle pourrait en accueillir 10 de plus.
:::

::: propriete
**Couche saturée.** Une couche est saturée quand elle contient exactement 2n² électrons : 2 pour K, 8 pour L, 18 pour M. On ne peut jamais y placer davantage d'électrons.
Cas limite : une couche K qui porte un seul électron n'est pas saturée ; avec deux électrons, elle l'est déjà.
:::

> 💡 **Deux usages du mot « saturée » pour la couche M.** Pour les 18 premiers éléments, la couche M ne reçoit jamais plus de 8 électrons : l'argon (Z = 18), le dernier, en porte 8 sur M. C'est pourquoi des exercices, y compris ceux de ton manuel, disent d'une couche M à 8 électrons qu'elle est « saturée » : pour Z ≤ 18, elle ne reçoit plus d'électron. Au sens strict de la définition, sa capacité maximale reste 2 × 3² = 18. Retiens les deux faits, et lis ce que demande l'énoncé : s'il parle du maximum 2n², M n'est saturée qu'à 18.

::: verifie À toi : remplir les trois couches
Combien d'électrons faut-il, au total, pour saturer à la fois les couches K, L et M ?

---

On additionne les capacités 2n² des trois couches : 2 pour K, 8 pour L et 18 pour M, soit 2 + 8 + 18 = 28 électrons.
:::

::: retenir
Une couche de rang n contient au plus 2n² électrons (K : 2, L : 8, M : 18) ; quand elle contient ce maximum, elle est saturée ; pour Z ≤ 18, M n'en reçoit jamais plus de 8.
:::

## 🪜 Deuxième règle : K d'abord, puis L, puis M

Les 16 électrons du soufre doivent se loger sur les couches K, L et M sans dépasser leurs capacités. Mais dans quel ordre les placer ?
Peut-on commencer par M, ou mettre quelques électrons sur chaque couche ?

::: definition
**Deuxième règle de remplissage** — Pour les 18 premiers éléments (Z ≤ 18), on remplit d'abord la couche K ; quand elle est saturée à 2 électrons, on remplit la couche L, puis, quand L est saturée à 8 électrons, la couche M.
Quand la répartition respecte les deux règles, l'atome est dans son **état fondamental**, son état le plus stable.
:::

::: exemple Les 16 électrons de l'atome de soufre
Observation : l'atome de soufre a pour nombre de charge Z = 16.

1. On place 2 électrons sur K : elle est saturée, il en reste 16 − 2 = 14.
2. On place 8 électrons sur L : elle est saturée à son tour, il en reste 14 − 8 = 6.
3. Les 6 électrons restants vont sur M, qui pourrait en contenir 18 : la place ne manque pas.
4. Vérification : 2 + 8 + 6 = 16, le nombre d'électrons de l'atome. Les couches K et L sont saturées, la couche M ne l'est pas.

:::

::: piege
**Erreur : occuper une couche avant que la précédente soit saturée.** Pour l'aluminium (13 électrons), on écrit parfois 2 électrons sur K, 3 sur L et 8 sur M : le total de 13 est juste et le 8 semble « rond ». Mais la deuxième règle impose de saturer L avant d'ouvrir M : la bonne répartition est 2 sur K, 8 sur L et 3 sur M.
:::

::: methode
**Répartir les électrons d'un atome (Z ≤ 18).**

1. Lire le nombre de charge Z : l'atome, électriquement neutre, possède Z électrons.
2. Placer les deux premiers électrons sur la couche K.
3. Placer les suivants, huit au plus, sur la couche L.
4. Placer ceux qui restent sur la couche M.
5. Vérifier que le nombre total d'électrons placés est égal à Z.

Cas limite : si Z ≤ 2, seule la couche K est occupée (hydrogène : 1 électron sur K) ; pour le néon (Z = 10), K et L sont saturées et M reste vide.
:::

::: verifie À toi : l'atome de chlore
L'atome de chlore a pour nombre de charge Z = 17. Répartis ses électrons sur les couches.

---

17 électrons : 2 sur K, qui est saturée, il en reste 15 ; 8 sur L, saturée à son tour, il en reste 7 ; les 7 derniers vont sur M. Vérification : 2 + 8 + 7 = 17.
:::

::: retenir
Pour Z ≤ 18, on sature K (2 électrons), puis L (8 électrons), avant de placer les électrons restants sur M : c'est l'état fondamental.
:::

## ✍️ La formule électronique : (K)²(L)⁸(M)³

Écrire « 2 électrons sur K, 8 sur L, 3 sur M » pour chaque atome est long, et la même répartition revient dans tous les exercices.
Comment noter en une ligne la structure électronique de l'aluminium, et retrouver un atome à partir de cette ligne ?

::: definition
**Formule électronique ou configuration électronique** — On écrit, dans l'ordre, la lettre de chaque couche occupée entre parenthèses, affectée d'un exposant écrit en haut à droite qui indique le nombre d'électrons de cette couche : (K)²(L)⁸(M)³.
:::

| Atome     | Z   | Répartition                | Formule électronique |
| --------- | --- | -------------------------- | -------------------- |
| Azote     | 7   | 2 sur K, 5 sur L           | (K)²(L)⁵             |
| Aluminium | 13  | 2 sur K, 8 sur L, 3 sur M  | (K)²(L)⁸(M)³         |

Dans le tableau, chaque exposant de la formule est le nombre d'électrons écrit dans la colonne de la répartition, couche par couche.

::: exemple De l'atome à sa formule, et retour
Observation : le noyau de l'atome d'aluminium est noté ²⁷₁₃Al ; un autre atome a pour formule (K)²(L)⁴.

1. Dans ²⁷₁₃Al, le nombre écrit en bas est Z = 13 : l'atome possède 13 électrons.
2. Répartition : 2 sur K, 8 sur L, puis 13 − 10 = 3 sur M, d'où la formule (K)²(L)⁸(M)³.
3. En sens inverse, (K)²(L)⁴ compte 2 + 4 = 6 électrons ; l'atome est neutre, donc Z = 6 : c'est le carbone.

:::

::: piege
**Erreur : répartir A électrons au lieu de Z.** Dans ²⁷₁₃Al, le nombre de masse 27 est écrit en haut et attire l'œil. Mais A compte les nucléons du noyau, protons et neutrons : on obtiendrait 27 électrons et une formule fausse. Le nombre d'électrons d'un atome est son nombre de charge Z, ici 13, et pas non plus son nombre de neutrons A − Z = 14.
:::

::: propriete
**Lire une formule électronique.** Pour un atome, la somme des exposants est égale à Z, ce qui permet de l'identifier. On n'écrit que les couches occupées.
Cas limite : la formule du néon (Z = 10) est (K)²(L)⁸, sans parenthèse pour M ; celle de l'hydrogène (Z = 1) est (K)¹.
:::

::: verifie À toi : l'atome de bore
Le noyau de l'atome de bore est noté ¹¹₅B. Écris sa formule électronique.

---

Le nombre écrit en bas est Z = 5 : l'atome a 5 électrons, 2 sur K puis 3 sur L. Sa formule est (K)²(L)³ ; vérification : 2 + 3 = 5.
:::

::: retenir
La formule électronique (K)ᵃ(L)ᵇ(M)ᶜ donne le nombre d'électrons de chaque couche occupée ; pour un atome, a + b + c = Z.
:::

## 📏 Le schéma des couches : des traits et des points

La formule (K)²(L)⁵ de l'azote dit combien d'électrons porte chaque couche, mais pas comment ils s'y disposent. Or certains électrons vont par deux, d'autres restent seuls.
Comment le montrer d'un coup d'œil ?

::: definition
**Représentation schématique des couches** — Chaque couche est représentée par un trait horizontal, K en bas, puis L, puis M au-dessus, et chaque électron par un point. Deux points groupés forment un **doublet** d'électrons ; un point seul est un **électron célibataire**.
:::

::: figure Schémas de l'atome d'azote et de l'atome d'aluminium : chaque trait est une couche, chaque point un électron
<svg viewBox="0 0 340 190"><title>Schéma des couches de l'atome d'azote et de l'atome d'aluminium</title><text x="88" y="18" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="258" y="18" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al</text><path d="M198 146 H318" stroke="#0f172a" stroke-width="2.2" fill="none"/><text x="182" y="151" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">K</text><circle cx="253.5" cy="137" r="3.6" fill="#0f172a"/><circle cx="262.5" cy="137" r="3.6" fill="#0f172a"/><path d="M198 98 H318" stroke="#0f172a" stroke-width="2.2" fill="none"/><text x="182" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">L</text><circle cx="214.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="223.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="240.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="249.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="266.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="275.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="292.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="301.5" cy="89" r="3.6" fill="#0f172a"/><path d="M198 50 H318" stroke="#0f172a" stroke-width="2.2" fill="none"/><text x="182" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><circle cx="232" cy="41" r="3.6" fill="#0f172a"/><circle cx="258" cy="41" r="3.6" fill="#0f172a"/><circle cx="284" cy="41" r="3.6" fill="#0f172a"/><path d="M28 146 H148" stroke="#0f172a" stroke-width="2.2" fill="none"/><text x="12" y="151" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">K</text><circle cx="83.5" cy="137" r="3.6" fill="#0f172a"/><circle cx="92.5" cy="137" r="3.6" fill="#0f172a"/><path d="M28 98 H148" stroke="#0f172a" stroke-width="2.2" fill="none"/><text x="12" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">L</text><circle cx="44.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="53.5" cy="89" r="3.6" fill="#0f172a"/><circle cx="75" cy="89" r="3.6" fill="#0f172a"/><circle cx="101" cy="89" r="3.6" fill="#0f172a"/><circle cx="127" cy="89" r="3.6" fill="#0f172a"/></svg>
:::

Sur la figure, chaque trait correspond à une parenthèse de la formule : 2 points sur K et 5 sur L donnent (K)²(L)⁵ pour l'azote ; 2, 8 et 3 points donnent (K)²(L)⁸(M)³ pour l'aluminium.

::: exemple Lire le schéma de l'azote
Observation : on lit, trait par trait, le schéma de gauche de la figure.

1. Sur le trait K, un doublet : 2 électrons.
2. Sur le trait L, un doublet et trois électrons célibataires : 2 + 3 = 5 électrons.
3. Au total 2 + 5 = 7 électrons : l'atome a pour nombre de charge Z = 7 et pour formule (K)²(L)⁵.

:::

::: piege
**Erreur : compter un doublet comme un seul électron.** Un doublet se dessine comme un petit groupe, et on le compte volontiers comme un seul objet. Mais il représente deux électrons : sur la couche L de l'aluminium, les quatre doublets font 8 électrons, pas 4.
:::

::: propriete
**Compter et dessiner.** Le nombre d'électrons d'une couche vaut 2 × (nombre de doublets) + (nombre de célibataires). Pour le dessin, on suit une convention : le manuel ne l'énonce pas comme une règle, mais tous ses schémas la respectent. Sur les couches L et M, les quatre premiers électrons sont dessinés seuls ; à partir du cinquième, chaque nouvel électron forme un doublet avec un électron célibataire.
Cas limite : sur la couche K, deux électrons forment un doublet et un électron seul, celui de l'hydrogène, reste célibataire ; une couche L saturée porte quatre doublets et aucun célibataire.
:::

::: verifie À toi : le schéma de l'oxygène
L'atome d'oxygène a pour formule (K)²(L)⁶. Décris son schéma.

---

Trait K : un doublet, soit 2 électrons. Trait L : 6 électrons ; selon la convention de dessin, les quatre premiers sont seuls, puis deux s'apparient, soit 2 doublets et 2 célibataires ; vérification : 2 × 2 + 2 = 6.
:::

::: retenir
Couches = traits horizontaux, électrons = points ; un doublet vaut 2 électrons, un électron célibataire 1.
:::

## 🎯 Les électrons de valence : la couche externe

L'atome de sodium possède 11 électrons répartis sur trois couches. Lors d'une réaction chimique, ce sont les électrons les moins retenus par le noyau qui entrent en jeu.
Lesquels, et combien sont-ils ?

::: definition
**Couche externe et électrons de valence** — La couche externe est la dernière couche occupée, la plus éloignée du noyau ; les autres sont les couches internes. Les électrons de la couche externe sont appelés **électrons de valence**, ou électrons externes.
:::

| Atome     | Formule électronique | Couche externe | Électrons de valence |
| --------- | -------------------- | -------------- | -------------------- |
| Azote     | (K)²(L)⁵             | L              | 5                    |
| Aluminium | (K)²(L)⁸(M)³         | M              | 3                    |
| Sodium    | (K)²(L)⁸(M)¹         | M              | 1                    |

Dans le tableau, le nombre d'électrons de valence est l'exposant de la dernière parenthèse de la formule.

::: exemple Les électrons de valence du sodium
Observation : l'atome de sodium a pour nombre de charge Z = 11.

1. Répartition des 11 électrons : 2 sur K, 8 sur L, 1 sur M, d'où (K)²(L)⁸(M)¹.
2. La dernière couche occupée est M : c'est la couche externe ; K et L sont des couches internes.
3. Le sodium a donc 1 électron de valence. Le plus éloigné du noyau, il est le moins retenu : c'est lui qui intervient dans les réactions chimiques.

:::

::: piege
**Erreur : compter tous les électrons de l'atome, ou ceux d'une couche interne, comme électrons de valence.** On répond 11 pour le sodium parce que tous ses électrons lui appartiennent, ou 2 parce que K est la première couche. Mais seuls comptent les électrons de la dernière couche occupée : le sodium a 1 électron de valence.
:::

::: propriete
**Dénombrer les électrons de valence.** On écrit la formule électronique et on lit l'exposant de la dernière couche occupée. La couche externe n'est pas toujours M : pour l'azote, c'est L.
Cas limite : l'oxygène (K)²(L)⁶ et le soufre (K)²(L)⁸(M)⁶ ont chacun 6 électrons de valence, mais leurs structures électroniques diffèrent : le même nombre d'électrons de valence ne veut pas dire la même structure.
:::

::: verifie À toi : l'hélium et le chlore
Combien d'électrons de valence possèdent l'atome d'hélium (Z = 2) et l'atome de chlore (Z = 17) ?

---

Hélium : (K)² ; sa seule couche, K, est aussi sa couche externe, donc 2 électrons de valence. Chlore : (K)²(L)⁸(M)⁷ ; sa couche externe est M, donc 7 électrons de valence.
:::

::: retenir
Les électrons de valence sont ceux de la couche externe, la dernière occupée : les moins retenus, ceux qui interviennent dans les réactions chimiques.
:::

## ⚡ Les ions simples : mêmes règles, autre nombre d'électrons

L'atome de fluor (Z = 9) gagne un électron et devient l'ion fluorure F⁻. Ses électrons se rangent-ils selon d'autres règles ?
Comment écrire la structure électronique de cet ion ?

::: definition
**Structure électronique d'un ion simple** — On applique les mêmes règles de remplissage que pour les atomes ; seul le nombre d'électrons change. Un ion Xⁿ⁺ a perdu n électrons : il en possède Z − n. Un ion Xⁿ⁻ en a gagné n : il en possède Z + n.
:::

::: exemple L'ion fluorure F⁻ et l'ion potassium K⁺
Observation : le fluor a pour nombre de charge Z = 9, le potassium Z = 19.

1. F⁻ porte une charge négative : il a gagné 1 électron, il en possède donc 9 + 1 = 10.
2. On répartit ces 10 électrons : 2 sur K, 8 sur L, d'où (K)²(L)⁸.
3. K⁺ porte une charge positive : il a perdu 1 électron, il en possède donc 19 − 1 = 18.
4. On répartit ces 18 électrons : 2 sur K, 8 sur L, 8 sur M, d'où (K)²(L)⁸(M)⁸.

:::

::: piege
**Erreur : donner à l'ion la structure électronique de l'atome dont il vient.** On recopie (K)²(L)⁸(M)¹ pour l'ion sodium Na⁺, parce que c'est « toujours du sodium ». Mais l'ion a perdu un électron : il en possède 11 − 1 = 10, qu'on répartit à nouveau, d'où (K)²(L)⁸.
:::

::: propriete
**Écrire la structure d'un ion simple.** On compte d'abord ses électrons, Z − n pour un cation et Z + n pour un anion, jamais l'inverse : un ion positif a moins d'électrons que son atome, un ion négatif en a plus. Puis on applique les deux règles de remplissage.
Cas limite : F⁻ et Na⁺ ont tous deux 10 électrons et la même structure (K)²(L)⁸, celle de l'atome de néon ; K⁺ a la structure de l'atome d'argon (Z = 18), (K)²(L)⁸(M)⁸. La couche externe de ces ions porte 8 électrons.
:::

::: verifie À toi : l'ion sulfure
L'atome de soufre a pour nombre de charge Z = 16. Écris la structure électronique de l'ion sulfure S²⁻.

---

S²⁻ porte deux charges négatives : il a gagné 2 électrons, il en possède 16 + 2 = 18. On les répartit, 2 sur K, 8 sur L, 8 sur M : (K)²(L)⁸(M)⁸, la structure de l'atome d'argon.
:::

::: retenir
Un ion simple suit les mêmes règles que l'atome, avec Z − n électrons pour un ion Xⁿ⁺ et Z + n pour un ion Xⁿ⁻.
:::

> 🏆 Tu sais maintenant ranger le cortège électronique de tout atome de Z = 1 à 18, l'écrire, le dessiner et compter ses électrons de valence. Prochaine porte : de l'atome aux édifices chimiques, où ces électrons de valence vont unir les atomes entre eux.
