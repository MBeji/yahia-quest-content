# 🪜 Suites arithmétiques : l'escalier au pas constant

> 💡 « Quand on avance toujours du même pas, il suffit de connaître le départ et le pas pour atteindre n'importe quelle marche. »

## 🏷️ Notion de suite

Un traiteur dispose les chaises d'une salle en n rangées de n + 2 chaises : 3 chaises pour une rangée, 8 pour deux rangées, 15 pour trois.
Comment désigner d'un seul coup le nombre de chaises, quel que soit le nombre n de rangées ?

::: definition
Soit a un entier naturel. Lorsqu'à tout entier naturel n supérieur ou égal à a on associe un réel unique u(n), on définit une **suite de nombres réels**.

Le réel u(n) se note **uₙ** : c'est le **terme général** de la suite. La suite se note (uₙ), ou (uₙ) n ≥ a pour préciser le premier indice. L'entier n est l'**indice** du terme uₙ.
:::

::: figure À chaque entier n correspond un seul point, de coordonnées (n ; uₙ), ici avec uₙ = n(n + 2)
<svg viewBox="0 0 300 210"><title>Points (n ; uₙ) pour n = 1, 2, 3, 4</title><line x1="26" y1="184" x2="274" y2="184" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="184" x2="26" y2="26" stroke="#0f172a" stroke-width="1.6"/><polygon points="274,184 267,180.5 267,187.5" fill="#0f172a"/><polygon points="26,26 22.5,33 29.5,33" fill="#0f172a"/><line x1="75.6" y1="181" x2="75.6" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="75.6" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="125.2" y1="181" x2="125.2" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="125.2" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="174.8" y1="181" x2="174.8" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="174.8" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="224.4" y1="181" x2="224.4" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="224.4" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="23" y1="167.1" x2="29" y2="167.1" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="171.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="23" y1="138.9" x2="29" y2="138.9" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="142.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="23" y1="99.4" x2="29" y2="99.4" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="103.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="23" y1="48.6" x2="29" y2="48.6" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="52.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">24</text><text x="270" y="177" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="34" y="34" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ</text><line x1="26" y1="167.1" x2="75.6" y2="167.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="75.6" y1="184" x2="75.6" y2="167.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="75.6" cy="167.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="26" y1="138.9" x2="125.2" y2="138.9" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="125.2" y1="184" x2="125.2" y2="138.9" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="125.2" cy="138.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="26" y1="99.4" x2="174.8" y2="99.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="174.8" y1="184" x2="174.8" y2="99.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="174.8" cy="99.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="26" y1="48.6" x2="224.4" y2="48.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="224.4" y1="184" x2="224.4" y2="48.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="224.4" cy="48.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

L'abscisse du point est l'indice n ; son ordonnée est la valeur du terme uₙ.

::: exemple Calculer avec uₙ = n(n + 2), pour n ≥ 1

1. u₁₀ : on remplace n par 10, donc u₁₀ = 10 × 12 = 120 chaises.
2. uₙ₊₁ : on remplace n par n + 1 partout, donc uₙ₊₁ = (n + 1)(n + 3).
3. u₂ₙ : on remplace n par 2n partout, donc u₂ₙ = 2n(2n + 2).
4. u₂ₙ₊₁ : on remplace n par 2n + 1 partout, donc u₂ₙ₊₁ = (2n + 1)(2n + 3).

:::

::: piege Confondre uₙ₊₁ et uₙ + 1
**Erreur : écrire uₙ₊₁ = n(n + 2) + 1.** Cela tente, car les deux écritures se ressemblent. Or n + 1 désigne le terme suivant, alors que uₙ + 1 ajoute une chaise à la valeur.
:::

::: propriete La place d'un terme dépend du premier indice
Si la suite commence à u₁, le troisième terme est u₃. Si elle commence à u₀, le troisième terme est u₂, car on compte u₀, u₁, u₂.

Une suite peut aussi être définie sur ℕ* (indices 1, 2, 3, …) quand la formule n'a pas de sens pour n = 0, comme vₙ = 1/n.
:::

::: verifie À toi : une suite définie sur ℕ
On pose tₙ = n² + 3 pour tout entier naturel n. Quel est le quatrième terme ? Exprime tₙ₊₁.

---

La suite commence à t₀ : les quatre premiers termes sont t₀, t₁, t₂, t₃. Le quatrième est t₃ = 9 + 3 = 12. Pour tₙ₊₁, on remplace n par n + 1 : tₙ₊₁ = (n + 1)² + 3.
:::

::: retenir
uₙ est la valeur du terme d'indice n ; changer l'indice, c'est remplacer n partout dans la formule.
:::

## ➕ Suite arithmétique

Un atelier de couture livre 85 chemises la semaine 0, puis 92, 99 et 106 les semaines suivantes.
Quelle règle fait passer d'une semaine à la suivante ?

::: definition
Une suite (uₙ) est **arithmétique** s'il existe un réel r tel que, pour tout entier naturel n :

uₙ₊₁ − uₙ = r

Le réel r est la **raison** de la suite.
:::

::: figure D'un terme au suivant, on ajoute toujours le même nombre : la raison est 7
<svg viewBox="0 0 320 120"><title>Axe gradué : 85, 92, 99, 106 séparés par des bonds de 7</title><line x1="25" y1="74.7" x2="295" y2="74.7" stroke="#0f172a" stroke-width="1.6"/><line x1="61" y1="78.2" x2="61" y2="71.1" stroke="#0f172a" stroke-width="1.6"/><text x="61" y="94.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">85</text><line x1="124" y1="78.2" x2="124" y2="71.1" stroke="#0f172a" stroke-width="1.6"/><text x="124" y="94.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">92</text><line x1="187" y1="78.2" x2="187" y2="71.1" stroke="#0f172a" stroke-width="1.6"/><text x="187" y="94.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">99</text><line x1="250" y1="78.2" x2="250" y2="71.1" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="94.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">106</text><polyline points="61.0,71.7 64.1,67.4 67.3,63.1 70.4,59.1 73.6,55.4 76.8,52.0 79.9,49.2 83.1,46.9 86.2,45.2 89.4,44.2 92.5,43.9 95.6,44.2 98.8,45.2 101.9,46.9 105.1,49.2 108.2,52.0 111.4,55.4 114.6,59.1 117.7,63.1 120.9,67.4 124.0,71.7" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="124.0,71.7 117.0,64.7 125.0,61.7" fill="#0f6e56"/><text x="92.5" y="37.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ 7</text><polyline points="124.0,71.7 127.1,67.4 130.3,63.1 133.4,59.1 136.6,55.4 139.8,52.0 142.9,49.2 146.1,46.9 149.2,45.2 152.4,44.2 155.5,43.9 158.6,44.2 161.8,45.2 164.9,46.9 168.1,49.2 171.2,52.0 174.4,55.4 177.6,59.1 180.7,63.1 183.9,67.4 187.0,71.7" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="187.0,71.7 180.0,64.7 188.0,61.7" fill="#0f6e56"/><text x="155.5" y="37.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ 7</text><polyline points="187.0,71.7 190.1,67.4 193.3,63.1 196.4,59.1 199.6,55.4 202.8,52.0 205.9,49.2 209.1,46.9 212.2,45.2 215.4,44.2 218.5,43.9 221.6,44.2 224.8,45.2 227.9,46.9 231.1,49.2 234.2,52.0 237.4,55.4 240.6,59.1 243.7,63.1 246.9,67.4 250.0,71.7" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="250.0,71.7 243.0,64.7 251.0,61.7" fill="#0f6e56"/><text x="218.5" y="37.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ 7</text></svg>
:::

Chaque bond de la figure est une différence uₙ₊₁ − uₙ.

::: exemple De la situation au calcul

1. Livraisons : 92 − 85 = 7, 99 − 92 = 7, 106 − 99 = 7. Si l'atelier continue ainsi chaque semaine, uₙ₊₁ = uₙ + 7 : la suite est arithmétique de premier terme u₀ = 85 et de raison 7.
2. Soit vₙ = 6 − 4n. On écrit d'abord le terme suivant : vₙ₊₁ = 6 − 4(n + 1) = 2 − 4n.
3. On forme la différence : vₙ₊₁ − vₙ = (2 − 4n) − (6 − 4n) = −4.
4. Le résultat ne dépend pas de n : (vₙ) est arithmétique de raison −4. Une raison peut être négative.

:::

::: piege Conclure d'après les premiers termes
**Erreur : dire « 0 ; 2 ; 4, on ajoute 2, donc la suite est arithmétique ».** Cela tente, mais la suite wₙ = 2n + n(n − 1)(n − 2) commence par 0 ; 2 ; 4, puis donne w₃ = 12. Quelques différences égales ne prouvent rien : il faut le calcul pour tout n.
:::

::: propriete Prouver, réfuter, cas limite

- Pour **prouver** : montrer que uₙ₊₁ − uₙ ne dépend pas de n.
- Pour **réfuter** : deux différences de termes consécutifs qui ne sont pas égales suffisent.
- Si r = 0, tous les termes sont égaux au premier : la suite est **constante**.

:::

::: verifie À toi : arithmétique ou non ?
On pose tₙ = n² + n pour tout entier naturel n. La suite est-elle arithmétique ?

---

t₀ = 0, t₁ = 2 et t₂ = 6. Les différences sont 2 − 0 = 2 et 6 − 2 = 4. Elles ne sont pas égales, donc la suite n'est pas arithmétique.
:::

::: retenir
Arithmétique : on ajoute toujours le même nombre r pour passer d'un terme au suivant.
:::

## 💰 L'intérêt simple

Hédi place 2 400 DT à intérêt simple, au taux annuel de 4 %.
De combien son capital augmente-t-il chaque année ?

::: definition
Un capital C₀ est placé à **intérêt simple** au taux annuel de i % s'il augmente chaque année d'une somme constante, égale à i % de C₀.
:::

::: exemple Le capital de Hédi

1. Intérêt d'une année : 4 % de 2 400, soit 2 400 × 4/100 = 96 DT.
2. On note cₙ la somme disponible au bout de n années : c₀ = 2 400, c₁ = 2 496, c₂ = 2 592.
3. On ajoute 96 DT chaque année : cₙ₊₁ = cₙ + 96. La suite (cₙ) est arithmétique de raison 96.

:::

| n (années) | 0     | 1     | 2     | 3     |
| ---------- | ----- | ----- | ----- | ----- |
| cₙ (DT)    | 2 400 | 2 496 | 2 592 | 2 688 |

::: piege Recalculer l'intérêt sur le nouveau capital
**Erreur : prendre 4 % de 2 496 la deuxième année.** Cela tente, car le capital a grandi. Or, à intérêt simple, l'intérêt se calcule toujours sur le capital de départ C₀ : il reste égal à 96 DT.
:::

::: propriete Raison et taux
La raison est une somme en DT, pas le taux : r = C₀ × i/100. Dans l'autre sens, le taux se retrouve par i = 100 × r/C₀.

Par exemple, 1 500 DT qui rapportent 67,500 DT par an sont placés au taux de 100 × 67,5/1 500 = 4,5 %.
:::

::: verifie À toi : retrouver le taux
Un capital de 3 200 DT placé à intérêt simple rapporte 112 DT par an. Quel est le taux annuel ? Quelle somme est disponible au bout de 2 ans ?

---

i = 100 × 112/3 200 = 3,5, donc le taux est de 3,5 %. En deux ans, on ajoute deux fois la même somme : 3 200 + 2 × 112 = 3 424 DT.
:::

::: retenir
Intérêt simple : la même somme, i % du capital de départ, s'ajoute chaque année.
:::

## 🎯 Terme général et seuils

Une société de taxis compte 18 véhicules au 1er janvier 2025 et en ajoute 5 chaque année.
Combien en aura-t-elle au 1er janvier 2040, et quand dépassera-t-elle 80 véhicules ?

::: propriete Terme général (résultat admis)
Si (uₙ) est arithmétique de raison r, alors pour tout entier naturel n :

uₙ = u₀ + nr
:::

De u₀ à uₙ, on fait n pas : on ajoute donc n fois la raison.

::: exemple Les taxis, avec u₀ = 18 et r = 5

1. uₙ est le nombre de taxis au 1er janvier de l'année 2025 + n, donc uₙ = 18 + 5n.
2. 2040 = 2025 + 15 : u₁₅ = 18 + 5 × 15 = 93 taxis.
3. Dépasser 80 se traduit par 18 + 5n > 80, donc 5n > 62 et n > 12,4.
4. n est un entier : le premier qui convient est 13. La date est le 1er janvier 2038, avec u₁₃ = 83.
5. Contrôle : u₁₂ = 78 ne dépasse pas 80.

:::

::: piege Arrondir au plus proche
**Erreur : arrondir 12,4 à 12 et répondre « en 2037 ».** Cela tente, par habitude de l'arrondi. Or n > 12,4 exclut 12. On garde le premier entier qui vérifie l'inégalité, puis on contrôle le terme d'avant.
:::

::: methode Trouver un seuil

1. Mettre tous les nombres dans la même unité : une hausse de 150 millimes vaut 0,150 DT.
2. Écrire uₙ en fonction de n, puis l'inégalité : « dépasser » donne >, « atteindre » donne ≥.
3. Résoudre. Si l'on divise par un nombre négatif, le sens de l'inégalité change : −6n < −30 donne n > 5.
4. Cas limite : n > 5 commence à 6, alors que n ≥ 5 commence à 5.
5. Traduire n en date ou en durée.

:::

::: verifie À toi : un stock qui baisse
Un dépôt a 500 cartons et en sort 35 par semaine. Au bout de combien de semaines le stock passe-t-il pour la première fois sous 100 cartons ?

---

Le stock au bout de n semaines est uₙ = 500 − 35n. On veut 500 − 35n < 100, donc −35n < −400. On divise par −35 et le sens change : n > 400/35, soit n > 11,43 environ. Il faut 12 semaines : u₁₁ = 115 et u₁₂ = 80.
:::

::: retenir
uₙ = u₀ + nr : le départ, plus n fois la raison ; un seuil se trouve avec une inégalité et un contrôle.
:::

## 📈 Reconnaître uₙ = an + b

Un livreur facture 3 DT de prise en charge, puis 1,500 DT par kilomètre.
Le prix d'une course de n kilomètres forme-t-il une suite arithmétique, et que voit-on dans un repère ?

::: figure Les points Aₙ(n ; uₙ) de uₙ = 1,5n + 3 sont sur la droite d'équation y = 1,5x + 3
<svg viewBox="0 0 300 220"><title>Points Aₙ(n ; uₙ) alignés sur la droite y = 1,5x + 3</title><line x1="26" y1="194" x2="274" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="194" x2="26" y2="26" stroke="#0f172a" stroke-width="1.6"/><polygon points="274,194 267,190.5 267,197.5" fill="#0f172a"/><polygon points="26,26 22.5,33 29.5,33" fill="#0f172a"/><line x1="67.3" y1="191" x2="67.3" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="67.3" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="108.7" y1="191" x2="108.7" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="150" y1="191" x2="150" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="191.3" y1="191" x2="191.3" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="191.3" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="232.7" y1="191" x2="232.7" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="232.7" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="23" y1="155.2" x2="29" y2="155.2" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="159.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="23" y1="116.5" x2="29" y2="116.5" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="120.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="23" y1="77.7" x2="29" y2="77.7" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="81.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="23" y1="38.9" x2="29" y2="38.9" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="42.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="270" y="187" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="34" y="34" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="26" y1="155.2" x2="269.9" y2="40.9" stroke="#b45309" stroke-width="1.8"/><circle cx="26" cy="155.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="35" y="169.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₀</text><circle cx="67.3" cy="135.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="76.3" y="149.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><circle cx="108.7" cy="116.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="117.7" y="130.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₂</text><circle cx="150" cy="97.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="159" y="111.1" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₃</text><circle cx="191.3" cy="77.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="200.3" y="91.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₄</text><circle cx="232.7" cy="58.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="241.7" y="72.3" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₅</text></svg>
:::

Le nombre 1,5 de l'équation est la raison : d'un point au suivant, on monte de 1,5.

::: exemple Le prix de la course uₙ = 1,5n + 3

1. Différence : uₙ₊₁ − uₙ = 1,5(n + 1) + 3 − (1,5n + 3) = 1,5. La suite est arithmétique de raison 1,5.
2. Premier terme : u₀ = 3, la prise en charge.
3. Le point A₄ a pour ordonnée u₄ = 1,5 × 4 + 3 = 9 : il est sur la droite d'équation y = 1,5x + 3.

:::

::: propriete

- Soit a et b deux réels. Si uₙ = an + b pour tout entier naturel n, alors (uₙ) est arithmétique de raison a et de premier terme b.
- Si (uₙ) est arithmétique, les points Aₙ(n ; uₙ) sont **alignés**.
- Dans l'autre sens, toute suite arithmétique s'écrit uₙ = an + b, avec a = r et b = u₀.

:::

::: piege Lire la raison sans réduire l'écriture
**Erreur : lire la raison −2 dans uₙ = (7 − 2n)/5.** Cela tente, car −2 est devant n. Or uₙ = −(2/5)n + 7/5 : la raison est −2/5 et le premier terme 7/5. On développe et on réduit d'abord.
:::

::: methode Lire une formule

- On peut l'écrire an + b : arithmétique. Cas limite a = 0 : suite constante.
- On ne peut pas, comme n², 2ⁿ + 5 ou 1/(n + 1) : on calcule trois termes et on montre que deux différences ne sont pas égales.

:::

::: verifie À toi : de la droite à la suite
Les points Aₙ(n ; uₙ) d'une suite sont tous sur la droite d'équation y = −2x + 7. Donne la raison, le premier terme et l'ordonnée de A₅.

---

Pour x = n, on a uₙ = −2n + 7 : c'est la forme an + b avec a = −2 et b = 7. La raison est −2, le premier terme est u₀ = 7 et u₅ = −10 + 7 = −3.
:::

::: retenir
uₙ = an + b : raison a, premier terme b, points alignés.
:::

## 🔗 Passer d'un terme à un autre

Une employée gagne 1 040 DT par mois 3 ans après son embauche et 1 220 DT par mois 8 ans après. Son salaire mensuel augmente de la même somme chaque année.
Quelle est cette augmentation, et quel était son salaire d'embauche ?

::: propriete
Si uₙ et uₘ sont deux termes d'une suite arithmétique de raison r, alors :

uₙ = uₘ + (n − m)r
:::

::: exemple Le salaire, avec u₃ = 1 040 et u₈ = 1 220

1. De u₃ à u₈, il y a 8 − 3 = 5 pas : 1 220 = 1 040 + 5r.
2. Donc 5r = 180 et r = 36 DT par an.
3. De u₃ à u₀, on recule de 3 pas : u₀ = 1 040 − 3 × 36 = 932 DT.

:::

::: exemple Sans situation, avec v₂ = 15 et v₁₂ = −5

1. Il y a 12 − 2 = 10 pas : −5 = 15 + 10r, donc r = −2.
2. v₀ = v₂ − 2r = 15 + 4 = 19.
3. Le terme général est vₙ = 19 − 2n.

:::

::: piege Diviser par l'indice au lieu du nombre de pas
**Erreur : écrire r = 180/8.** Cela tente, car 8 est l'indice d'arrivée. Or on part de l'année 3 : l'écart de 180 DT s'est fait en 8 − 3 = 5 pas.
:::

::: propriete Quand la suite commence à u₁
De u₁ à uₙ, il y a n − 1 pas, donc uₙ = u₁ + (n − 1)r. Cas limite : pour n = 1, on ajoute 0 fois la raison et on retrouve u₁.

La formule reste vraie si n est plus petit que m : le nombre de pas n − m est alors négatif.
:::

::: verifie À toi : partir de u₁
Une suite arithmétique vérifie u₁ = 12 et r = −5. Calcule u₉.

---

De u₁ à u₉, il y a 9 − 1 = 8 pas, et non 9. Donc u₉ = 12 + 8 × (−5) = −28.
:::

::: retenir
Entre deux termes, on ajoute autant de fois la raison qu'il y a de pas : n − m.
:::

## 🧮 Somme de termes consécutifs

Une application gagne 30 abonnés la 1re semaine, 42 la 2e, 54 la 3e, et ainsi de suite, avec 12 de plus chaque semaine.
Combien d'abonnés gagne-t-elle en tout pendant les 8 premières semaines ?

| dans l'ordre        | 30  | 42  | 54  | …   | 102 | 114 |
| ------------------- | --- | --- | --- | --- | --- | --- |
| à l'envers          | 114 | 102 | 90  | …   | 42  | 30  |
| total de la colonne | 144 | 144 | 144 | …   | 144 | 144 |

Les 8 colonnes comptent deux fois le total cherché, et chacune vaut « premier + dernier ».

::: exemple Les abonnés des 8 semaines

1. Dernier terme : de u₁ à u₈, il y a 7 pas, donc u₈ = 30 + 7 × 12 = 114.
2. Deux fois la somme : 8 × (30 + 114) = 1 152.
3. Somme : 1 152/2 = 576 abonnés.

:::

::: propriete Somme de N termes consécutifs (résultat admis)
Si P est le premier terme de la somme et D le dernier :

S = N × (P + D)/2

Cas utile : 1 + 2 + 3 + … + n = n(n + 1)/2, pour tout entier n ≥ 1.
:::

::: piege Compter un terme de moins
**Erreur : dire que u₀ + u₁ + … + u₁₀ a 10 termes.** Cela tente, car le dernier indice est 10. Or on compte aussi u₀ : il y a 11 termes et seulement 10 pas.
:::

::: methode Compter les termes, puis sommer

1. Avec les indices : N = dernier indice − premier indice + 1.
2. Sans indice : diviser l'écart entre le dernier et le premier terme par la raison donne le nombre de pas ; on ajoute 1. Pour 7 + 11 + 15 + … + 83, il y a (83 − 7)/4 = 19 pas, donc 20 termes et S = 20 × (7 + 83)/2 = 900.
3. Si u₀ = 50 et r = −3, alors u₄ + u₅ + … + u₁₅ a 15 − 4 + 1 = 12 termes, avec u₄ = 38 et u₁₅ = 5. La somme vaut 12 × (38 + 5)/2 = 258.

:::

::: verifie À toi : compter sans indice
Calcule S = 14 + 19 + 24 + … + 104.

---

La raison est 5. De 14 à 104, il y a (104 − 14)/5 = 18 pas, donc 19 termes. S = 19 × (14 + 104)/2 = 1 121.
:::

::: retenir
Somme = nombre de termes × (premier + dernier)/2, et le nombre de termes est le nombre de pas plus 1.
:::

## 🧾 Traduire un problème concret

Une machine à café se paie par facilité sur 5 ans : 90 DT par mois la 1re année, puis 8 DT de moins par mois chaque nouvelle année.
Quel est son prix total ?

::: exemple Le prix de la machine à café

1. On choisit la suite : Mₙ est le montant payé pendant la n-ième année, n de 1 à 5.
2. Même unité partout : M₁ = 12 × 90 = 1 080 DT et la baisse annuelle est 12 × 8 = 96 DT. La raison est −96.
3. Dernier terme : M₅ = 1 080 + 4 × (−96) = 696 DT.
4. Total des 5 années : 5 × (1 080 + 696)/2 = 4 440 DT.

:::

::: piege Mélanger mois et années
**Erreur : garder la raison −8 pour des montants annuels.** Cela tente, car 8 est écrit dans l'énoncé. Or 8 DT de moins par mois font 12 × 8 = 96 DT de moins par an.
:::

::: methode Lire l'énoncé avant de calculer

1. Écrire ce que désigne uₙ, son unité et son premier indice.
2. Mettre la raison dans la même unité.
3. « Combien à la date n ? » demande un terme. « Combien en tout ? » demande une somme.
4. Si le total est connu, remplacer S dans la formule et résoudre.

:::

::: exemple Le total est connu

1. Dix paiements en suite arithmétique font 900 DT et le premier vaut 45 DT. Alors 900 = 10 × (45 + D)/2, donc 45 + D = 180 et D = 135 DT.
2. Du 1er au 10e paiement, il y a 9 pas : r = (135 − 45)/9 = 10 DT.
3. Si 1 + 2 + … + n = 78, alors n(n + 1) = 156. On cherche deux entiers consécutifs : 12 × 13 = 156, donc n = 12.

:::

::: verifie À toi : terme ou somme ?
Un ouvrier pose 14 m² de carrelage le 1er jour, puis 3 m² de plus chaque jour. Quelle surface pose-t-il le 6e jour ? Quelle surface a-t-il posée en tout au bout de 6 jours ?

---

Le 6e jour est un terme : 5 pas après le premier, 14 + 5 × 3 = 29 m². « En tout » est une somme de 6 termes : 6 × (14 + 29)/2 = 129 m².
:::

::: retenir
Nommer la suite, unifier les unités, puis choisir : un terme ou une somme.
:::

> 🏆 Chaque marche est à toi : tu reconnais un pas constant, tu sautes à l'indice voulu, tu comptes les termes et tu fais le total sans tout additionner.
