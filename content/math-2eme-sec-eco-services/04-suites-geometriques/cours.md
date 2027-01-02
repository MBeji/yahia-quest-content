# 🚀 Suites géométriques : la machine à multiplier

> 💡 « Ajouter toujours le même nombre fait monter un escalier ; multiplier toujours par le même nombre fait tourner une machine. »

## 🌱 Suite géométrique

Une application de livraison lance un parrainage : 4 clients à la vague 0, et chaque client en amène 3 nouveaux à la vague suivante.
On compte donc 4, puis 12, 36 et 108 nouveaux clients. Quelle règle fait passer d'une vague à la suivante ?

::: definition
Une suite (uₙ) est **géométrique** s'il existe un réel q tel que, pour tout entier naturel n :

uₙ₊₁ = q × uₙ

Le réel q est la **raison** de la suite.
:::

::: figure En haut, on multiplie toujours par 3 ; en bas, le nombre ajouté change à chaque pas
<svg viewBox="0 0 352 162"><title>Chaîne 4, 12, 36, 108 : on multiplie par 3 à chaque pas, les ajouts 8, 24, 72 changent</title><rect x="14.0" y="64.0" width="48" height="34" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="38" y="86" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><rect x="104.0" y="64.0" width="48" height="34" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="128" y="86" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><rect x="194.0" y="64.0" width="48" height="34" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="218" y="86" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">36</text><rect x="284.0" y="64.0" width="48" height="34" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="308" y="86" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">108</text><path d="M43.0,62.0 Q83.0,32.0 123.0,62.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="123.0,62.0 114.0,60.0 119.5,53.0" fill="#0f6e56"/><text x="83.0" y="40.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56">× 3</text><path d="M43.0,101.0 Q83.0,131.0 123.0,101.0" fill="none" stroke="#b45309" stroke-width="2.2"/><polygon points="123.0,101.0 114.0,103.0 119.5,110.0" fill="#b45309"/><text x="83.0" y="133.0" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309">+ 8</text><path d="M133.0,62.0 Q173.0,32.0 213.0,62.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="213.0,62.0 204.0,60.0 209.5,53.0" fill="#0f6e56"/><text x="173.0" y="40.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56">× 3</text><path d="M133.0,101.0 Q173.0,131.0 213.0,101.0" fill="none" stroke="#b45309" stroke-width="2.2"/><polygon points="213.0,101.0 204.0,103.0 209.5,110.0" fill="#b45309"/><text x="173.0" y="133.0" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309">+ 24</text><path d="M223.0,62.0 Q263.0,32.0 303.0,62.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><polygon points="303.0,62.0 294.0,60.0 299.5,53.0" fill="#0f6e56"/><text x="263.0" y="40.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56">× 3</text><path d="M223.0,101.0 Q263.0,131.0 303.0,101.0" fill="none" stroke="#b45309" stroke-width="2.2"/><polygon points="303.0,101.0 294.0,103.0 299.5,110.0" fill="#b45309"/><text x="263.0" y="133.0" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309">+ 72</text></svg>
:::

Les flèches du haut montrent la raison q = 3. Celles du bas montrent que la suite n'est pas arithmétique.

::: exemple De la situation au calcul

1. Parrainage : 12/4 = 3, 36/12 = 3 et 108/36 = 3. La règle est la même à chaque vague, donc uₙ₊₁ = 3 × uₙ : la suite est géométrique de premier terme u₀ = 4 et de raison 3.
2. Soit vₙ = (2/5)ⁿ. Aucun terme n'est nul, on peut donc former le quotient vₙ₊₁/vₙ.
3. vₙ₊₁/vₙ = (2/5)ⁿ⁺¹/(2/5)ⁿ = 2/5. Le résultat ne dépend pas de n : (vₙ) est géométrique de raison 2/5.

:::

::: piege Conclure d'après les premiers termes
**Erreur : dire « 1 ; 2 ; 4, on multiplie par 2, donc la suite est géométrique ».** Cela tente, mais la suite wₙ = 1 + n(n + 1)/2 commence par 1 ; 2 ; 4, puis donne w₃ = 7. Il faut une règle valable pour tout n.
:::

::: propriete Prouver, réfuter, cas particuliers

- **Prouver** : écrire uₙ₊₁ = q × uₙ, ou, si aucun terme n'est nul, montrer que uₙ₊₁/uₙ ne dépend pas de n.
- **Réfuter** : deux quotients de termes consécutifs qui ne sont pas égaux suffisent.
- Si q = 1, la suite est **constante**. Si q = 0, tous les termes sont nuls à partir du deuxième. Si u₀ = 0, la suite est **nulle**.
- Si q est négatif et u₀ non nul, les termes changent de signe à chaque pas : 5 ; −10 ; 20 ; −40 avec q = −2.

:::

::: verifie À toi : géométrique ou non ?
On pose tₙ = n² + 1 pour tout entier naturel n. La suite est-elle géométrique ?

---

t₀ = 1, t₁ = 2 et t₂ = 5. Les quotients sont 2/1 = 2 et 5/2 = 2,5. Ils ne sont pas égaux, donc la suite n'est pas géométrique.
:::

::: retenir
Géométrique : on multiplie toujours par le même nombre q pour passer d'un terme au suivant.
:::

## 💰 L'intérêt composé

Salma place 5 000 DT à intérêts composés, au taux annuel de 4 %.
La première année lui rapporte 200 DT. Pourquoi la deuxième lui rapporte-t-elle 208 DT ?

::: definition
Un intérêt annuel de i % est **composé** si, à la fin de chaque année, il est **capitalisé**, c'est-à-dire ajouté au capital, et produit lui-même un intérêt de i % l'année suivante.
:::

| n (années) | 0     | 1     | 2     | 3         |
| ---------- | ----- | ----- | ----- | --------- |
| cₙ (DT)    | 5 000 | 5 200 | 5 408 | 5 624,320 |

::: exemple Le capital de Salma

1. Première année : 4 % de 5 000 font 200 DT, donc c₁ = 5 200 DT.
2. Deuxième année : l'intérêt se compte sur 5 200 DT, soit 208 DT, donc c₂ = 5 408 DT.
3. Chaque année : cₙ₊₁ = cₙ + 0,04cₙ = 1,04cₙ. La suite (cₙ) est géométrique de raison 1,04.

:::

::: piege Prendre le taux pour la raison
**Erreur : dire que la raison est 0,04.** Cela tente, car 4 % s'écrit 0,04. Mais 5 000 × 0,04 = 200 DT est l'intérêt seul. Le capital est conservé et augmenté : on multiplie par 1,04.
:::

::: propriete De l'évolution à la raison

- Une hausse de i % par an donne la raison q = 1 + i/100, et i = 100 × (q − 1).
- Une baisse de t % par an donne la raison q = 1 − t/100. Une voiture de 40 000 DT qui perd 15 % par an vaut 40 000, puis 34 000, puis 28 900 DT : la raison est 0,85.
- Cas limites : un taux de 0 % donne q = 1 ; une hausse de 100 % donne q = 2.
- Pour remonter d'un an, on divise par q : si c₁ = 3 120 DT au taux de 4 %, alors c₀ = 3 120/1,04 = 3 000 DT.

:::

::: verifie À toi : un prêt sur deux ans
Tarek emprunte 2 500 DT à intérêts composés, au taux annuel de 8 %. Il rembourse tout en une seule fois au bout de 2 ans. Combien rend-il ?

---

Chaque année, la somme due est multipliée par 1,08 : 2 500 × 1,08 = 2 700 DT, puis 2 700 × 1,08 = 2 916 DT. Les intérêts font 416 DT, et non 400 : les 200 DT de la première année ont rapporté 16 DT.
:::

::: retenir
Intérêts composés : chaque année, le capital est multiplié par 1 + i/100.
:::

## 🎯 Le terme général

Un atelier de poterie vend 640 pièces en 2026, et ses ventes sont multipliées par 1,5 chaque année.
Combien en vendra-t-il en 2031, sans passer par toutes les années ?

| n   | 0   | 1         | 2          | 3          |
| --- | --- | --------- | ---------- | ---------- |
| uₙ  | 640 | 640 × 1,5 | 640 × 1,5² | 640 × 1,5³ |

L'exposant de 1,5 est le nombre de pas faits depuis u₀.

::: propriete Terme général (résultat admis)
Si (uₙ) est géométrique de raison q non nulle, alors pour tout entier naturel n :

uₙ = u₀ × qⁿ
:::

::: exemple De u₀ à uₙ

1. 2031 = 2026 + 5, donc on cherche u₅.
2. u₅ = 640 × 1,5⁵ = 640 × 7,59375 = 4 860 pièces.
3. Raison négative : si v₀ = 160 et q = −1/2, alors vₙ = 160 × (−1/2)ⁿ. On garde les parenthèses : v₂ = 160 × 1/4 = 40 et v₅ = 160 × (−1/32) = −5.

:::

::: piege Multiplier avant d'élever à la puissance
**Erreur : écrire 640 × 1,5⁵ = 960⁵.** Cela tente, car on lit de gauche à droite. Mais l'exposant ne porte que sur 1,5 : on calcule la puissance d'abord, puis on multiplie par 640.
:::

::: propriete Reconnaître la forme b × aⁿ
Soit a et b deux réels non nuls. Si uₙ = b × aⁿ pour tout entier naturel n, alors (uₙ) est géométrique de raison a et de premier terme b.

- Il faut souvent transformer l'écriture : 6 × 2ⁿ⁺¹ = 12 × 2ⁿ, 7/4ⁿ = 7 × (1/4)ⁿ et 3²ⁿ = 9ⁿ.
- Cas limite : (−1)ⁿ = 1 × (−1)ⁿ, de raison −1 et de premier terme 1.

:::

::: verifie À toi : lire une formule
On pose wₙ = 3ⁿ⁺¹/5ⁿ pour tout entier naturel n. Montre que la suite est géométrique ; donne sa raison et son premier terme.

---

On sépare un facteur 3 : 3ⁿ⁺¹ = 3 × 3ⁿ, donc wₙ = 3 × 3ⁿ/5ⁿ = 3 × (3/5)ⁿ. C'est la forme b × aⁿ : la raison est 3/5 et le premier terme est 3.
:::

::: retenir
uₙ = u₀ × qⁿ : le départ, multiplié n fois par la raison.
:::

## 🔗 Passer d'un terme à un autre

Une jeune entreprise compte 1 800 clients au bout de 2 ans et 6 075 au bout de 5 ans. Ce nombre est multiplié chaque année par le même coefficient.
Quel est ce coefficient, et combien avait-elle de clients au départ ?

::: propriete
Si uₙ et uₘ sont deux termes d'une suite géométrique de raison q non nulle, alors :

uₙ = uₘ × qⁿ⁻ᵐ
:::

::: exemple Les clients, avec u₂ = 1 800 et u₅ = 6 075

1. De u₂ à u₅, il y a 5 − 2 = 3 pas : 6 075 = 1 800 × q³.
2. Donc q³ = 6 075/1 800 = 3,375. À la calculatrice, 1,5³ = 3,375 : q = 1,5.
3. De u₂ à u₀, on recule de 2 pas : u₀ = 1 800/1,5² = 1 800/2,25 = 800 clients.

:::

::: exemple Un nombre de pas pair, avec v₁ = 12 et v₃ = 3

1. Il y a 2 pas : q² = 3/12 = 1/4. Deux raisons conviennent, q = 1/2 et q = −1/2.
2. Si q = 1/2, v₀ = 12/(1/2) = 24. Si q = −1/2, v₀ = −24.
3. Si l'énoncé dit que tous les termes sont positifs, comme des prix, seule la raison positive reste.

:::

::: piege Prendre l'indice pour le nombre de pas
**Erreur : écrire 6 075 = 1 800 × q⁵.** Cela tente, car 5 est l'indice d'arrivée. Or on part de u₂ : le coefficient a agi 5 − 2 = 3 fois.
:::

::: propriete Autres points de départ

- Depuis u₁ : uₙ = u₁ × qⁿ⁻¹. Pour n = 1, q⁰ = 1 et on retrouve u₁.
- Si l'on connaît un total de deux termes, on met le premier en facteur. Avec q = 1,25 et u₀ + u₁ = 450 : u₀ × (1 + 1,25) = 450, donc u₀ = 450/2,25 = 200.

:::

::: verifie À toi : avancer et reculer
Une suite géométrique de raison 1/2 vérifie t₃ = 12. Calcule t₀ et t₈.

---

De t₀ à t₃, il y a 3 pas : 12 = t₀ × 1/8, donc t₀ = 96. De t₃ à t₈, il y a 5 pas : t₈ = 12 × 1/32 = 0,375.
:::

::: retenir
Entre deux termes, on multiplie autant de fois par la raison qu'il y a de pas : n − m.
:::

## 📈 Évolution à taux constant et seuil

Une ville compte 12 000 habitants au 1er janvier 2026, et ce nombre augmente de 8 % par an.
En quelle année dépassera-t-il 20 000 pour la première fois ?

::: figure Les points (n ; uₙ) ne sont pas alignés ; le seuil de 20 000 est franchi entre n = 6 et n = 7
<svg viewBox="0 0 330 230"><title>Nombre d&#x27;habitants uₙ pour n de 0 à 8 et seuil de 20 000</title><line x1="42" y1="188" x2="288" y2="188" stroke="#0f172a" stroke-width="1.6"/><line x1="42" y1="188" x2="42" y2="42" stroke="#0f172a" stroke-width="1.6"/><polygon points="288,188 281,184.5 281,191.5" fill="#0f172a"/><polygon points="42,42 38.5,49 45.5,49" fill="#0f172a"/><line x1="69.3" y1="185" x2="69.3" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="69.3" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="96.7" y1="185" x2="96.7" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="96.7" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="124" y1="185" x2="124" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="151.3" y1="185" x2="151.3" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="151.3" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="178.7" y1="185" x2="178.7" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="178.7" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="206" y1="185" x2="206" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="206" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="233.3" y1="185" x2="233.3" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="233.3" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="260.7" y1="185" x2="260.7" y2="191" stroke="#0f172a" stroke-width="1.3"/><text x="260.7" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="39" y1="158.8" x2="45" y2="158.8" stroke="#0f172a" stroke-width="1.3"/><text x="36" y="162.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5 000</text><line x1="39" y1="129.6" x2="45" y2="129.6" stroke="#0f172a" stroke-width="1.3"/><text x="36" y="133.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10 000</text><line x1="39" y1="100.4" x2="45" y2="100.4" stroke="#0f172a" stroke-width="1.3"/><text x="36" y="104.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15 000</text><line x1="39" y1="71.2" x2="45" y2="71.2" stroke="#0f172a" stroke-width="1.3"/><text x="36" y="75.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 000</text><text x="284" y="181" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="50" y="50" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">uₙ</text><line x1="42" y1="71.2" x2="279.8" y2="71.2" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="42" cy="117.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="69.3" cy="112.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="96.7" cy="106.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="124" cy="99.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="151.3" cy="92.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="178.7" cy="85" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="206" cy="76.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="233.3" cy="67.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="260.7" cy="58.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

L'ordonnée de chaque point est uₙ = 12 000 × 1,08ⁿ : d'un point au suivant, la montée est de plus en plus forte.

::: exemple La ville, par essais à la calculatrice

1. Une hausse de 8 % par an donne la raison 1,08, donc uₙ = 12 000 × 1,08ⁿ.
2. On veut 12 000 × 1,08ⁿ > 20 000. On divise par 12 000, qui est positif : 1,08ⁿ > 1,667 environ.
3. On essaie : 1,08⁵ ≈ 1,469 ; 1,08⁶ ≈ 1,587 ; 1,08⁷ ≈ 1,714. Le premier entier qui convient est 7.
4. 2026 + 7 = 2033. Contrôle : u₆ ≈ 19 042 et u₇ ≈ 20 566.

:::

::: piege Additionner les taux
**Erreur : « il manque 8 000 habitants, soit 66,7 % ; 66,7/8 ≈ 8,3, donc 9 ans ».** Cela tente, car le taux est le même chaque année. Mais les 8 % se comptent sur une population qui grandit : on multiplie les coefficients, on n'ajoute pas les taux.
:::

::: methode Trouver un seuil sans se tromper d'un rang

1. Écrire uₙ, puis l'inégalité : « dépasser » donne >, « atteindre » donne ≥, « passer sous » donne <.
2. Diviser par u₀ s'il est positif : il reste une puissance de q à comparer à un nombre.
3. Essayer des entiers, et garder le premier qui convient. Vérifier que celui d'avant ne convient pas.
4. Cas limite : pour 1,5ⁿ > 2,25, n = 2 donne l'égalité, donc il faut n = 3.

:::

::: propriete
Si q est différent de 1 et u₀ non nul, les points (n ; uₙ) ne sont pas alignés. Le temps mis pour doubler ne dépend que de q : dépasser 2u₀ revient à qⁿ > 2, si u₀ est positif.
:::

::: verifie À toi : une valeur qui baisse
Une machine achetée 30 000 DT perd 20 % de sa valeur par an. Au bout de combien d'années vaut-elle moins de 10 000 DT pour la première fois ?

---

La valeur est 30 000 × 0,8ⁿ. On veut 0,8ⁿ < 1/3, soit environ 0,333. Or 0,8⁴ = 0,4096 et 0,8⁵ = 0,32768 : il faut 5 ans. Contrôle : 12 288 DT au bout de 4 ans, 9 830,400 DT au bout de 5 ans.
:::

::: retenir
Un seuil se cherche par essais : le premier entier qui convient, et celui d'avant qui ne convient pas.
:::

## 🧮 Somme de termes consécutifs

Une imprimerie signe un contrat d'entretien de 6 ans : 1 000 DT la 1re année, puis 10 % de plus chaque année.
Combien paiera-t-elle en tout ?

::: exemple Les 6 années, avec u₁ = 1 000 et q = 1,1

1. On pose S = u₁ + u₂ + … + u₆.
2. Multiplier par 1,1 fait avancer chaque terme d'un rang : 1,1 × S = u₂ + u₃ + … + u₆ + 1,1 × u₆.
3. On soustrait, et tout le milieu disparaît : 1,1 × S − S = 1,1 × u₆ − u₁.
4. Or 1,1 × u₆ = 1 000 × 1,1⁶, donc 0,1 × S = 1 000 × (1,1⁶ − 1).
5. S = 1 000 × 0,771561/0,1 = 7 715,610 DT.

:::

::: propriete Somme de N termes consécutifs (résultat admis)
Si P est le premier terme de la somme et si q est différent de 1 :

S = P × (qᴺ − 1)/(q − 1)

Si q = 1, tous les termes sont égaux et S = N × P.
:::

::: piege Prendre l'exposant du dernier terme pour le nombre de termes
**Erreur : « 5 + 10 + 20 + … + 640 a 7 termes, car 640 = 5 × 2⁷ ».** Cela tente, car on lit l'exposant 7. Or le premier terme est 5 × 2⁰ : il y a 7 pas, donc 8 termes, et S = 5 × (2⁸ − 1)/(2 − 1) = 1 275.
:::

::: methode Trouver P et N avant de calculer

1. Avec les indices : N = dernier indice − premier indice + 1. Si u₀ = 2 et q = 3, alors u₂ + u₃ + … + u₆ a 5 termes et commence à P = u₂ = 18 : S = 18 × (3⁵ − 1)/(3 − 1) = 2 178.
2. Sans indice : écrire le dernier terme P × qᵏ. Il y a k pas, donc k + 1 termes.
3. Raison négative : garder les parenthèses. Pour 1 − 3 + 9 − 27 + 81, q = −3 et N = 5 : S = ((−3)⁵ − 1)/(−3 − 1) = −244/(−4) = 61.

:::

::: verifie À toi : une production qui baisse
Une usine fabrique 50 000 lampes en 2026, puis 10 % de moins chaque année. Combien en fabrique-t-elle en tout de 2026 à 2030 inclus ?

---

De 2026 à 2030, il y a 5 années. P = 50 000, q = 0,9 et 0,9⁵ = 0,59049. S = 50 000 × (0,59049 − 1)/(0,9 − 1) = 50 000 × 4,0951 = 204 755 lampes.
:::

::: retenir
Somme = premier terme × (qᴺ − 1)/(q − 1), où N est le nombre de termes.
:::

## ⚖️ Comparer deux modèles

Inès est embauchée en 2026 à 1 000 DT par mois. Elle choisit entre deux modes d'augmentation au 1er janvier de chaque année : + 60 DT (mode A) ou + 5 % (mode B).
Lequel lui donnera le meilleur salaire ?

::: figure Mode A, points vides, alignés ; mode B, points pleins, non alignés : les deux se croisent
<svg viewBox="0 0 340 260"><title>Salaires des modes A et B pour n de 0 à 16</title><line x1="34" y1="226" x2="306" y2="226" stroke="#0f172a" stroke-width="1.6"/><line x1="34" y1="226" x2="34" y2="34" stroke="#0f172a" stroke-width="1.6"/><polygon points="306,226 299,222.5 299,229.5" fill="#0f172a"/><polygon points="34,34 30.5,41 37.5,41" fill="#0f172a"/><line x1="66" y1="223" x2="66" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="66" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="98" y1="223" x2="98" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="98" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="130" y1="223" x2="130" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="130" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="162" y1="223" x2="162" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="162" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="194" y1="223" x2="194" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="194" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="226" y1="223" x2="226" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="226" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="258" y1="223" x2="258" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="258" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><line x1="290" y1="223" x2="290" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="290" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><line x1="31" y1="212.3" x2="37" y2="212.3" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="216.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 000</text><line x1="31" y1="171.1" x2="37" y2="171.1" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="175.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 300</text><line x1="31" y1="130" x2="37" y2="130" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="134" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 600</text><line x1="31" y1="88.9" x2="37" y2="88.9" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="92.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 900</text><line x1="31" y1="47.7" x2="37" y2="47.7" stroke="#0f172a" stroke-width="1.3"/><text x="28" y="51.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 200</text><text x="302" y="219" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="42" y="42" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><circle cx="34" cy="212.3" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="50" cy="205.4" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="50" cy="204.1" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="66" cy="198.2" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="66" cy="195.8" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="82" cy="190.7" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="82" cy="187.6" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="98" cy="182.7" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="98" cy="179.4" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="114" cy="174.4" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="114" cy="171.1" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="130" cy="165.6" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="130" cy="162.9" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="146" cy="156.5" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="146" cy="154.7" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="162" cy="146.8" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="162" cy="146.5" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="178" cy="136.7" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="178" cy="138.2" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="194" cy="126" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="130" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="210" cy="114.9" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="210" cy="121.8" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="226" cy="103.1" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="226" cy="113.5" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="242" cy="90.8" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="242" cy="105.3" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="258" cy="77.9" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="258" cy="97.1" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="274" cy="64.3" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="274" cy="88.9" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><circle cx="290" cy="50.1" r="3.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="290" cy="80.6" r="3.4" fill="#ffffff" stroke="#b45309" stroke-width="2.3"/><text x="276" y="48.1" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="290" y="102.6" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text></svg>
:::

L'axe vertical commence à 900 DT. Autour du croisement, les points se touchent presque : le graphique ne suffit pas, il faut calculer.

::: exemple Les deux salaires, n années après 2026

1. Mode A : on ajoute 60, la suite est arithmétique, uₙ = 1 000 + 60n.
2. Mode B : on multiplie par 1,05, la suite est géométrique, vₙ = 1 000 × 1,05ⁿ.
3. On calcule les deux autour du croisement : u₈ = 1 480 et v₈ ≈ 1 477,455 ; u₉ = 1 540 et v₉ ≈ 1 551,328.
4. Le mode A donne le meilleur salaire jusqu'à n = 8, le mode B à partir de n = 9, donc en 2035.

:::

::: piege Juger sur la première année
**Erreur : « 60 DT valent plus que 50 DT, donc le mode A est toujours meilleur ».** Cela tente, car c'est vrai la première année. Mais 5 % de 1 240 DT font déjà 62 DT : la hausse du mode B grandit avec le salaire, celle du mode A reste la même.
:::

::: methode Comparer un ajout fixe et un pourcentage

1. Écrire les deux termes généraux, avec la même unité et la même année de départ.
2. Calculer les deux valeurs pour plusieurs n, jusqu'à ce que l'ordre change.
3. Donner la réponse selon la durée, et non une fois pour toutes.
4. Lire la question : la valeur à une date est un terme, le total reçu est une somme. De 2026 à 2035, si l'on additionne un salaire mensuel par année, A donne 12 700 DT et B environ 12 578 DT : en 2035, le salaire B est meilleur, mais pas encore le total.

:::

::: verifie À toi : deux placements
On place 3 000 DT, soit à intérêt simple au taux annuel de 7 %, soit à intérêts composés au taux annuel de 6 %. Lequel choisir pour 6 ans ? Pour 7 ans ?

---

À intérêt simple, on ajoute 210 DT par an : 3 000 + 210n. À intérêts composés : 3 000 × 1,06ⁿ. Pour 6 ans : 4 260 DT contre environ 4 255,557 DT, c'est l'intérêt simple. Pour 7 ans : 4 470 DT contre environ 4 510,891 DT, ce sont les intérêts composés.
:::

::: retenir
Ajout fixe : arithmétique. Pourcentage fixe : géométrique. Le meilleur des deux dépend de la durée.
:::

## 💻 Choisir un modèle et prévoir

Une banque en ligne relève son nombre de clients, en milliers, tous les deux ans (valeurs d'illustration).
Quelle suite approche le mieux ces données, et combien de clients prévoir en 2028 ?

::: definition
**Approcher** des données par un modèle, c'est choisir une suite simple dont les termes sont proches des valeurs relevées. On s'en sert pour prévoir la valeur suivante.
:::

| Année (n)       | 2018 (0) | 2020 (1) | 2022 (2) | 2024 (3) | 2026 (4) |
| --------------- | -------- | -------- | -------- | -------- | -------- |
| Clients relevés | 4        | 5        | 6,3      | 7,7      | 9,8      |
| uₙ = 4 + 1,45n  | 4        | 5,45     | 6,9      | 8,35     | 9,8      |
| vₙ = 4 × 1,25ⁿ  | 4        | 5        | 6,25     | 7,81     | 9,77     |

::: exemple La banque en ligne

1. Différences des valeurs relevées : 1 ; 1,3 ; 1,4 ; 2,1. Elles grandissent nettement.
2. Quotients : 1,25 ; 1,26 ; environ 1,22 ; environ 1,27. Ils sont presque égaux : on choisit q = 1,25.
3. Contrôle : (vₙ) s'écarte des données d'environ 0,11 au plus, (uₙ) de 0,65 au plus. Le modèle géométrique est le meilleur ici.
4. 2028 correspond à n = 5 : v₅ = 4 × 1,25⁵ ≈ 12,2, soit environ 12 200 clients.

:::

::: methode Au tableur

1. On écrit 0 en A2 et 4 en B2, puis `=A2+1` en A3 et `=B2*1,25` en B3.
2. On recopie A3 et B3 vers le bas : chaque cellule multiplie celle du dessus par 1,25. Pour une suite arithmétique, on écrit `=B2+1,45`.
3. Pour les totaux, on écrit `=B2` en C2 et `=C2+B3` en C3, puis on recopie C3 : la colonne C donne la somme depuis le début.

:::

::: piege Lire le numéro de ligne comme la valeur de n
**Erreur : lire v₅ sur la ligne 5.** Cela tente, car le tableur numérote ses lignes. Mais v₀ est sur la ligne 2, donc v₅ est sur la ligne 7. La colonne A évite l'erreur.
:::

::: verifie À toi : quel modèle ?
Un parking relève ses abonnés cinq années de suite : 60 ; 72 ; 85 ; 96 ; 108. Quel modèle choisir, et quelle prévision pour l'année suivante ?

---

Les différences 12 ; 13 ; 11 ; 12 sont presque égales, alors que les quotients baissent de 1,2 à 1,125. On choisit une suite arithmétique de raison 12 : 60 ; 72 ; 84 ; 96 ; 108. La prévision est 120 abonnés.
:::

::: retenir
Différences presque égales : modèle arithmétique ; quotients presque égaux : modèle géométrique.
:::

> 🏆 La machine t'obéit : tu lis sa raison, tu sautes à n'importe quelle année, tu fais le total, et tu sais quand un pourcentage dépasse une somme fixe.
