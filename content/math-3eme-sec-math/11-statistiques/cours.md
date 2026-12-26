# 📊 Statistiques : résumer, comparer, prévoir

> 💡 « Deux séries peuvent avoir le même centre et ne pas se ressembler du tout. »

Tu connais déjà la moyenne, la médiane et l'écart type. Ici, tu apprends les définitions de ton manuel, tu compares des séries, tu étudies une évolution dans le temps et deux caractères à la fois.

## 📦 Médiane et quartiles : des valeurs de rang

Une infirmière note la pointure de 10 élèves, rangées par ordre croissant : 36, 37, 37, 38, 39, 41, 41, 42, 43, 44.
Quel nombre placer « au milieu » de cette liste ?

::: definition
Soit x₁, x₂, …, x_N les valeurs d'une série rangées par ordre croissant. On note [r] la partie entière de r.
- Le **premier quartile** Q₁ est la valeur de rang [N/4] + 1.
- La **médiane** m est la valeur de rang [N/2] + 1.
- Le **troisième quartile** Q₃ est la valeur de rang [3N/4] + 1.
L'**écart interquartile** est Q₃ − Q₁.
:::

La médiane et les quartiles sont donc toujours des valeurs de la série.

::: exemple Les pointures

1. N = 10 et [10/4] + 1 = 2 + 1 = 3 : Q₁ est la 3ᵉ valeur, donc Q₁ = 37.
2. [10/2] + 1 = 6 : la médiane est la 6ᵉ valeur, donc m = 41.
3. [30/4] + 1 = 7 + 1 = 8 : Q₃ est la 8ᵉ valeur, donc Q₃ = 42.
4. L'écart interquartile est 42 − 37 = 5.

:::

> ⚠️ Piège classique : garder la règle de 2ᵉ année. Pour N pair, tu prenais la demi-somme des deux valeurs centrales, ici (39 + 41)/2 = 40.
> Dans ce chapitre, la définition change : la médiane est la valeur de rang [N/2] + 1, soit 41.

Pour N impair, les deux règles donnent la même médiane. Les quartiles changent seulement si N est un multiple de 4 : pour N = 20, Q₁ est la 6ᵉ valeur, alors que la règle de 2ᵉ donnait la 5ᵉ.

> ⚠️ Piège classique : prendre le rang [N/4] au lieu de [N/4] + 1. Pour N = 10, Q₁ est la 3ᵉ valeur, pas la 2ᵉ.

::: retenir
Rangs à connaître : [N/4] + 1 pour Q₁, [N/2] + 1 pour la médiane, [3N/4] + 1 pour Q₃.
:::

::: verifie À toi : une série de 13 valeurs
Une série rangée compte 13 valeurs. Quels sont les rangs de Q₁, de la médiane et de Q₃ ?

---

[13/4] + 1 = 4, [13/2] + 1 = 7 et [39/4] + 1 = 10.
:::

## 📉 Boite, classes et comparaison autour de la médiane

Deux groupes A et B d'élèves ont relevé leur temps de trajet.
Comment voir d'un coup d'œil lequel est le plus dispersé ?

::: definition
Le **diagramme en boite** résume une série par cinq valeurs : la plus petite, Q₁, la médiane, Q₃ et la plus grande. Pour comparer deux séries, on trace leurs boites à la même échelle.
L'**écart interquartile relatif** est le quotient (Q₃ − Q₁)/m. C'est un nombre sans unité.
:::

::: figure Deux diagrammes en boite lus à la même échelle : en orange, la médiane ; la boite va de Q₁ à Q₃
<svg viewBox="0 0 330 166"><title>Diagrammes en boite des trajets de deux groupes A et B</title><path d="M40 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M66 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M92 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M118 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M144 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M170 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M196 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M222 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M248 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M274 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M300 14 V130" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M40 130 H300" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="92" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><text x="144" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><text x="196" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">16</text><text x="248" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><text x="300" y="144" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">24</text><path d="M66 44 H118 M196 44 H274 M66 36 V52 M274 36 V52" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M118 31 H196 V57 H118 Z" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="2"/><path d="M157 31 V57" fill="none" stroke="#b45309" stroke-width="3"/><text x="24" y="48" font-size="11" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M105 96 H131 M170 96 H209 M105 88 V104 M209 88 V104" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M131 83 H170 V109 H131 Z" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="2"/><path d="M144 83 V109" fill="none" stroke="#b45309" stroke-width="3"/><text x="24" y="100" font-size="11" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="170" y="160" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">temps de trajet (min)</text></svg>
:::

Quand les valeurs sont groupées en classes, on ne peut plus compter les rangs.

::: propriete
Pour une série en classes, les abscisses des points de la courbe des fréquences cumulées croissantes d'ordonnées 0,25 ; 0,5 et 0,75 sont des valeurs convenables de Q₁, de la médiane et de Q₃.
:::

::: figure Courbe des fréquences cumulées croissantes : on part de 0,25, 0,5 et 0,75 sur l'axe vertical et on redescend sur l'axe des durées
<svg viewBox="0 0 320 224"><title>Courbe des fréquences cumulées croissantes de durées en classes</title><path d="M46 147.5 H296" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M46 105 H296" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M46 62.5 H296" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M46 20 H296" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><path d="M46 190 H304 M46 190 V12" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="194" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="40" y="151.5" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,25</text><text x="40" y="109" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><text x="40" y="66.5" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,75</text><text x="40" y="24" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="46" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="96" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><text x="146" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><text x="196" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">30</text><text x="246" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">40</text><text x="296" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">50</text><path d="M46 190 L96 173 L146 130.5 L196 79.5 L246 37 L296 20" fill="none" stroke="#0f6e56" stroke-width="2.4"/><circle cx="46" cy="190" r="3.2" fill="#0f6e56"/><circle cx="96" cy="173" r="3.2" fill="#0f6e56"/><circle cx="146" cy="130.5" r="3.2" fill="#0f6e56"/><circle cx="196" cy="79.5" r="3.2" fill="#0f6e56"/><circle cx="246" cy="37" r="3.2" fill="#0f6e56"/><circle cx="296" cy="20" r="3.2" fill="#0f6e56"/><path d="M46 147.5 H126 V190" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5 4"/><text x="130" y="182" font-size="11" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q₁</text><path d="M46 105 H171 V190" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5 4"/><text x="175" y="182" font-size="11" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">m</text><path d="M46 62.5 H216 V190" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5 4"/><text x="220" y="182" font-size="11" text-anchor="start" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Q₃</text><text x="175" y="218" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">durée (min)</text><text x="52" y="10" font-size="11" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fréquence cumulée</text></svg>
:::

::: exemple Lire la courbe, puis les boites

1. Sur la courbe, l'ordonnée 0,25 est atteinte à l'abscisse 16, donc Q₁ = 16.
2. On lit de même m = 25 et, pour l'ordonnée 0,75, Q₃ = 34.
3. L'écart interquartile relatif est (34 − 16)/25 = 0,72, soit 72 %.
4. Sur les boites, A a un écart interquartile de 16 − 10 = 6 et B de 14 − 11 = 3 : les trajets de B sont plus resserrés autour de la médiane.

:::

> ⚠️ Piège classique : comparer des écarts bruts pour deux séries d'ordres de grandeur différents. Un écart de 2 kg est énorme pour des bébés et faible pour des camions : on compare alors les écarts relatifs.

::: retenir
Plus l'écart interquartile relatif est faible, plus la dispersion autour de la médiane est faible.
:::

::: verifie À toi : un écart relatif
Une série a Q₁ = 45, m = 60 et Q₃ = 72. Calcule son écart interquartile relatif.

---

(72 − 45)/60 = 27/60 = 0,45, soit 45 %.
:::

## ⚖️ Moyenne, variance et écart type

Cinq sacs de semoule pèsent 23, 24, 25, 26 et 27 kg.
Comment mesurer leur étalement autour de la moyenne ?

::: definition
Soit une série de valeurs x₁, …, x_p d'effectifs n₁, …, n_p, et N = n₁ + … + n_p.
La **moyenne** est X̄ = (n₁x₁ + … + n_p x_p)/N.
La **variance** est V = (n₁x₁² + … + n_p x_p²)/N − X̄².
L'**écart type** est σ = √V.
:::

Pour des classes, on prend pour xᵢ le centre de chaque classe.

::: exemple Les cinq sacs

1. X̄ = (23 + 24 + 25 + 26 + 27)/5 = 125/5 = 25 kg.
2. La moyenne des carrés est (529 + 576 + 625 + 676 + 729)/5 = 3135/5 = 627.
3. V = 627 − 25² = 627 − 625 = 2.
4. σ = √2 ≈ 1,41 kg.

:::

À chaque paramètre de position correspond un paramètre de dispersion. Le mode, valeur la plus fréquente, va avec l'étendue, écart entre la plus grande et la plus petite valeur. La médiane et les quartiles vont avec l'écart interquartile, la moyenne avec la variance et l'écart type.

> ⚠️ Piège classique : annoncer la variance comme écart type. L'écart type est la racine carrée de la variance, et il a la même unité que les valeurs.

::: retenir
Variance : moyenne des carrés moins carré de la moyenne. Écart type : racine carrée de la variance.
:::

::: verifie À toi : trois valeurs
Calcule la moyenne et la variance de la série 1, 4, 7.

---

X̄ = 12/3 = 4 et V = (1 + 16 + 49)/3 − 16 = 22 − 16 = 6.
:::

## 🔁 Changer toutes les valeurs : ax + b

Un magasin augmente tous ses prix de 10 %, puis ajoute 2 dinars de livraison.
Faut-il recalculer la médiane, la moyenne et l'écart type à partir de chaque prix ?

::: propriete
On remplace chaque valeur x par y = ax + b.
- Moyenne et écart type, pour tous réels a et b : Ȳ = aX̄ + b et σ' = |a|σ.
- Médiane et quartiles, **pour a > 0** : ils deviennent am + b, aQ₁ + b et aQ₃ + b.
:::

Ajouter b décale la série : la dispersion ne change pas. Pour a > 0, l'écart interquartile est multiplié par a.

::: exemple Les nouveaux prix

1. Ici y = 1,1x + 2, avec au départ X̄ = 50 dinars, σ = 8 dinars et m = 45 dinars.
2. Ȳ = 1,1 × 50 + 2 = 57 dinars.
3. σ' = 1,1 × 8 = 8,8 dinars : les 2 dinars ne comptent pas.
4. Comme 1,1 > 0, la nouvelle médiane est 1,1 × 45 + 2 = 51,5 dinars.

:::

> ⚠️ Piège classique : ajouter b à l'écart type ou à l'écart interquartile. Une translation décale la série sans l'étaler.

::: retenir
Les positions suivent ax + b. L'écart type est multiplié par |a|, sans ajout de b.
:::

::: verifie À toi : un coefficient négatif
Une série a pour moyenne 6 et pour écart type 1,5. On remplace chaque valeur x par y = −0,5x + 10. Que deviennent ces deux nombres ?

---

La moyenne devient −0,5 × 6 + 10 = 7 et l'écart type |−0,5| × 1,5 = 0,75.
:::

## 🔔 La distribution normale

Une machine remplit des milliers de sachets, et le polygone des effectifs des masses a la forme d'une cloche.
Peut-on prévoir combien de sachets s'écartent beaucoup de la moyenne ?

::: definition
Une série de moyenne X̄ et d'écart type σ est une **distribution normale**, ou gaussienne, lorsque environ :
- 68 % des effectifs sont dans [X̄ − σ, X̄ + σ] ;
- 95 % sont dans [X̄ − 2σ, X̄ + 2σ] ;
- 99 % sont dans [X̄ − 3σ, X̄ + 3σ].
Son polygone des effectifs a la forme d'une cloche symétrique par rapport à la moyenne.
:::

::: figure Courbe en cloche, symétrique par rapport à la moyenne, et les trois pourcentages de la distribution normale
<svg viewBox="0 0 340 226"><title>Courbe en cloche d'une distribution normale avec les intervalles à un, deux et trois écarts types</title><path d="M10 140 H330" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M18.2 139.5 L23.3 139.3 L28.3 139 L33.4 138.5 L38.4 138 L43.5 137.3 L48.6 136.3 L53.6 135.1 L58.7 133.6 L63.7 131.7 L68.8 129.3 L73.9 126.5 L78.9 123.1 L84 119.1 L89 114.5 L94.1 109.2 L99.2 103.3 L104.2 96.8 L109.3 89.8 L114.3 82.3 L119.4 74.5 L124.5 66.5 L129.5 58.5 L134.6 50.8 L139.6 43.5 L144.7 36.8 L149.8 31.1 L154.8 26.4 L159.9 22.9 L164.9 20.7 L170 20 L175.1 20.7 L180.1 22.9 L185.2 26.4 L190.2 31.1 L195.3 36.8 L200.4 43.5 L205.4 50.8 L210.5 58.5 L215.5 66.5 L220.6 74.5 L225.7 82.3 L230.7 89.8 L235.8 96.8 L240.8 103.3 L245.9 109.2 L251 114.5 L256 119.1 L261.1 123.1 L266.1 126.5 L271.2 129.3 L276.3 131.7 L281.3 133.6 L286.4 135.1 L291.4 136.3 L296.5 137.3 L301.6 138 L306.6 138.5 L311.7 139 L316.7 139.3 L321.8 139.5" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M32 140 V138.7" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M78 140 V123.8" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M124 140 V67.2" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M216 140 V67.2" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M262 140 V123.8" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M308 140 V138.7" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><text x="32" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄−3σ</text><text x="78" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄−2σ</text><text x="124" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄−σ</text><text x="170" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄</text><text x="216" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄+σ</text><text x="262" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄+2σ</text><text x="308" y="154" font-size="10" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">X̄+3σ</text><path d="M124 172 H216 M124 167 V177 M216 167 V177" fill="none" stroke="#b45309" stroke-width="1.6"/><text x="170" y="167" font-size="11" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">≈ 68 %</text><path d="M78 194 H262 M78 189 V199 M262 189 V199" fill="none" stroke="#b45309" stroke-width="1.6"/><text x="170" y="189" font-size="11" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">≈ 95 %</text><path d="M32 216 H308 M32 211 V221 M308 211 V221" fill="none" stroke="#b45309" stroke-width="1.6"/><text x="170" y="211" font-size="11" text-anchor="middle" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">≈ 99 %</text></svg>
:::

::: exemple Des sachets de 200 g

Les masses suivent une distribution normale avec X̄ = 200 g et σ = 3 g.
1. [197, 203] est l'intervalle à un écart type : environ 68 % des sachets.
2. Il reste environ 100 − 68 = 32 % en dehors.
3. Par symétrie, environ 16 % pèsent plus de 203 g et 16 % moins de 197 g.

:::

> ⚠️ Piège classique : donner à un seul côté toute la part située hors de l'intervalle. La cloche est symétrique : cette part se partage en deux moitiés.

> ⚠️ Piège classique : prendre un pourcentage pour un autre. Compte d'abord combien d'écarts types séparent la borne de la moyenne.

::: retenir
Un, deux, trois écarts types : environ 68 %, 95 %, 99 %. Hors de l'intervalle, on partage en deux.
:::

::: verifie À toi : au-delà de deux écarts types
Avec les mêmes sachets, quel pourcentage environ pèse moins de 194 g ?

---

194 = X̄ − 2σ. Il reste environ 5 % hors de [194, 206], donc environ 2,5 % sous 194 g.
:::

## 🎯 Comparer ce qui n'a pas la même échelle

Sami a 14 en sciences et 13 en anglais, dans deux classes aux résultats très différents.
Laquelle des deux notes est la meilleure, compte tenu des autres élèves ?

::: definition
L'**écart type relatif** d'une série est le quotient σ/X̄, souvent donné en pourcentage.
L'écart d'une valeur x à la moyenne, **en unités d'écart type**, est z = (x − X̄)/σ.
:::

L'écart type relatif compare deux dispersions. Le nombre z compare la place de deux valeurs, chacune dans sa série.

::: exemple Sciences ou anglais

1. En sciences, X̄ = 11 et σ = 3 : z = (14 − 11)/3 = 1.
2. En anglais, X̄ = 10 et σ = 1,5 : z = (13 − 10)/1,5 = 2.
3. Sami se détache davantage en anglais, même si sa note y est plus basse.
4. Dispersions : 3/11 ≈ 27 % en sciences contre 1,5/10 = 15 % en anglais.

:::

Si l'on remplace chaque valeur x d'une série par z = (x − X̄)/σ, avec σ non nul, on obtient la **variable centrée réduite** : sa moyenne est 0 et son écart type 1.

> ⚠️ Piège classique : comparer deux écarts types de séries dont les moyennes n'ont pas le même ordre de grandeur, sans les diviser par ces moyennes.

::: retenir
Deux dispersions : compare σ/X̄. Deux performances : compare les nombres z.
:::

::: verifie À toi : une note sous la moyenne
Une classe a pour moyenne 12 et pour écart type 2. Quel est le nombre z d'une note de 9 ?

---

z = (9 − 12)/2 = −1,5 : la note est à un écart type et demi sous la moyenne.
:::

## 📈 Les séries chronologiques

Une coopérative relève sa récolte d'olives année après année.
Comment dire de combien elle a progressé, quelle que soit l'unité ?

::: definition
Une **série chronologique** donne les valeurs d'une grandeur à des dates successives.
Le **coefficient multiplicateur** d'une date à une autre est le quotient « valeur d'arrivée / valeur de départ ».
L'**indice**, base 100 à une date choisie, est 100 × (valeur / valeur de cette date).
:::

::: exemple La récolte d'olives
La coopérative récolte 800 tonnes en 2018, 920 en 2020 et 1 150 en 2022.
1. Base 100 en 2018 : l'indice de 2020 est 100 × 920/800 = 115.
2. L'indice de 2022 est 100 × 1150/800 = 143,75.
3. De 2020 à 2022, le coefficient multiplicateur est 1150/920 = 1,25 : hausse de 25 %.
4. La différence des indices, 28,75, est en pourcentage de la récolte de 2018, pas de celle de 2020.

:::

> ⚠️ Piège classique : soustraire deux indices pour obtenir le pourcentage de hausse entre deux dates qui ne sont pas la base. Il faut diviser les indices.

Une prévision à partir du passé suppose que l'évolution continue de la même façon : elle reste une estimation.

::: retenir
Entre deux dates, on divise la valeur d'arrivée par la valeur de départ, ou les deux indices.
:::

::: verifie À toi : retrouver un indice
Un prix a l'indice 160 en 2019. De 2019 à 2023, il augmente de 25 %. Quel est son indice en 2023 ?

---

Le coefficient multiplicateur est 1,25 : l'indice devient 160 × 1,25 = 200.
:::

## 🔮 Deux caractères : nuage et ajustement affine

On mesure sur chaque individu deux nombres X et Y, par exemple un nombre de semaines et une longueur.
Peut-on prévoir Y quand on connaît X ?

::: definition
On obtient une **série double** (X, Y) quand les deux caractères sont observés en même temps sur une même population.
La **distribution marginale** de X est la distribution des seules valeurs de X ; celle de Y se définit de même. Dans un tableau à double entrée, on les lit avec les totaux.
Le **nuage de points** est l'ensemble des points M(x, y), et le **point moyen** est G(X̄, Ȳ).
:::

Par exemple, 60 élèves sont classés selon leur club et leur transport. Échecs : 8 à pied, 12 en bus. Théâtre : 15 à pied, 25 en bus. La distribution marginale du transport est : 23 à pied, 37 en bus.

::: propriete
On partage le nuage en deux parties contenant à peu près le même nombre de points, de points moyens G₁ et G₂. La droite (G₁G₂) passe par G et définit un **ajustement affine** du nuage (admis).
:::

::: figure Nuage de six points : la droite passe par G₁ (trois premiers points), G₂ (trois derniers) et par le point moyen G
<svg viewBox="0 0 320 210"><title>Nuage de points ajusté par la droite passant par deux points moyens</title><path d="M40 190 H300" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><text x="34" y="194" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><path d="M40 140 H300" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><text x="34" y="144" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><path d="M40 90 H300" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><text x="34" y="94" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><path d="M40 40 H300" fill="none" stroke="#94a3b8" stroke-width="0.8" opacity="0.55"/><text x="34" y="44" font-size="11" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">25</text><path d="M40 190 H306 M40 190 V14" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="80" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="120" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="160" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="200" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="240" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="280" y="204" font-size="11" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><path d="M64 185.6 L296 24.4" fill="none" stroke="#0f6e56" stroke-width="2"/><circle cx="80" cy="170" r="3.6" fill="#0f172a"/><circle cx="120" cy="140" r="3.6" fill="#0f172a"/><circle cx="160" cy="130" r="3.6" fill="#0f172a"/><circle cx="200" cy="80" r="3.6" fill="#0f172a"/><circle cx="240" cy="70" r="3.6" fill="#0f172a"/><circle cx="280" cy="40" r="3.6" fill="#0f172a"/><circle cx="120" cy="146.7" r="5" fill="#b45309"/><text x="110" y="136.667" font-size="11" text-anchor="middle" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G₁</text><circle cx="180" cy="105" r="5" fill="#b45309"/><text x="171" y="94" font-size="11" text-anchor="middle" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><circle cx="240" cy="63.3" r="5" fill="#b45309"/><text x="252" y="79.3333" font-size="11" text-anchor="middle" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G₂</text></svg>
:::

L'ordonnée du point de la droite d'abscisse x estime la valeur de Y. De même, l'abscisse du point d'ordonnée y estime celle de X.

::: exemple Les six points de la figure
Les points sont (1, 12), (2, 15), (3, 16), (4, 21), (5, 22) et (6, 25).
1. G₁ est le point moyen des trois premiers : G₁(2 ; 43/3).
2. G₂ est le point moyen des trois derniers : G₂(5 ; 68/3).
3. La pente de (G₁G₂) est (68/3 − 43/3)/(5 − 2) = 25/9.
4. La droite a pour équation y = (25/9)x + 79/9. Pour x = 8, on estime y = 31.

:::

> ⚠️ Piège classique : faire la demi-somme des coordonnées de G₁ et G₂ pour trouver G quand les deux parties n'ont pas le même nombre de points. Chaque partie compte selon son effectif.

::: retenir
G₁, G₂ et G sont alignés. On estime une valeur en la plaçant sur la droite d'ajustement.
:::

::: verifie À toi : une estimation
Une droite d'ajustement a pour équation y = 4x + 7. Quelle valeur de x estime-t-on quand y = 39 ?

---

4x + 7 = 39 donne x = 8.
:::

> 🏆 Chapitre terminé : tu sais résumer une série, comparer deux séries, suivre une évolution et prévoir avec une droite.
