# 🔢 Suites réelles : le registre des rangs

> 💡 « Une suite range des nombres par numéro : donne-moi le rang n, je te rends un seul réel. »

## 🏷️ Suite réelle : notation et représentation

Un hôte partage 8 litres de jus à parts égales : 8 litres pour lui seul, 4 chacun avec un invité, puis 8/3 chacun avec deux invités.
Comment désigner d'un seul coup toute cette liste, pour n invités ?

::: definition
Une **suite réelle** définie à partir de l'entier k est une application u de {k, k + 1, k + 2, …} dans IR. Le réel u(n) se note uₙ (« u indice n ») : c'est le **terme général**. La suite se note (uₙ)ₙ≥ₖ, ou (uₙ) si elle est définie sur IN.

Sa **représentation graphique** est l'ensemble des points Mₙ(n ; uₙ).
:::

::: figure Les points de uₙ = 8/(n + 1) sont sur la courbe (pointillés) de x ↦ 8/(x + 1)
<svg viewBox="0 0 320 210"><title>Points (n ; uₙ) de la suite uₙ = 8/(n + 1), de n = 0 à n = 5</title><line x1="16" y1="176.2" x2="304" y2="176.2" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="194" x2="40" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,176.2 297,172.7 297,179.7" fill="#0f172a"/><polygon points="40,16 36.5,23 43.5,23" fill="#0f172a"/><line x1="80" y1="173.2" x2="80" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="80" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="120" y1="173.2" x2="120" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="120" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="160" y1="173.2" x2="160" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="200" y1="173.2" x2="200" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="200" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="240" y1="173.2" x2="240" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="240" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="280" y1="173.2" x2="280" y2="179.2" stroke="#0f172a" stroke-width="1.3"/><text x="280" y="190.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="37" y1="194" x2="43" y2="194" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="37" y1="158.4" x2="43" y2="158.4" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="162.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="37" y1="140.6" x2="43" y2="140.6" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="144.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="37" y1="122.8" x2="43" y2="122.8" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="126.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="37" y1="105" x2="43" y2="105" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="109" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="37" y1="87.2" x2="43" y2="87.2" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="91.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="37" y1="69.4" x2="43" y2="69.4" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="73.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="37" y1="51.6" x2="43" y2="51.6" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="55.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="37" y1="33.8" x2="43" y2="33.8" stroke="#0f172a" stroke-width="1.3"/><text x="34" y="37.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="300" y="169.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="48" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="40,33.8 42,40.6 44,46.7 46,52.4 48,57.5 50,62.3 52,66.7 54,70.7 56,74.5 58,78 60,81.3 62,84.3 64,87.2 66,89.9 68,92.4 70,94.8 72,97.1 74,99.2 76,101.3 78,103.2 80,105 82,106.7 84,108.4 86,110 88,111.5 90,112.9 92,114.3 94,115.6 96,116.9 98,118.1 100,119.2 102,120.4 104,121.4 106,122.5 108,123.5 110,124.4 112,125.3 114,126.2 116,127.1 118,127.9 120,128.7 122,129.5 124,130.3 126,131 128,131.7 130,132.4 132,133 134,133.7 136,134.3 138,134.9 140,135.5 142,136.1 144,136.6 146,137.2 148,137.7 150,138.2 152,138.7 154,139.2 156,139.7 158,140.1 160,140.6 162,141 164,141.5 166,141.9 168,142.3 170,142.7 172,143.1 174,143.5 176,143.8 178,144.2 180,144.6 182,144.9 184,145.2 186,145.6 188,145.9 190,146.2 192,146.5 194,146.8 196,147.1 198,147.4 200,147.7 202,148 204,148.3 206,148.5 208,148.8 210,149.1 212,149.3 214,149.6 216,149.8 218,150.1 220,150.3 222,150.5 224,150.8 226,151 228,151.2 230,151.4 232,151.6 234,151.9 236,152.1 238,152.3 240,152.5 242,152.7 244,152.9 246,153 248,153.2 250,153.4 252,153.6 254,153.8 256,153.9 258,154.1 260,154.3 262,154.5 264,154.6 266,154.8 268,154.9 270,155.1 272,155.3 274,155.4 276,155.6 278,155.7 280,155.9" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="40" cy="33.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="80" cy="105" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="120" cy="128.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="140.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="200" cy="147.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="240" cy="152.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple Calculer avec uₙ = 8/(n + 1)

1. u₃ : on remplace n par 3, ce qui donne 8/4 = 2. Le point M₃ est (3 ; 2).
2. uₙ₊₁ : on remplace n par n + 1 partout, ce qui donne 8/(n + 2).
3. u₂ₙ : on remplace n par 2n, ce qui donne 8/(2n + 1).

:::

::: piege Confondre uₙ₊₁ et uₙ + 1
**Erreur : écrire uₙ₊₁ = 8/(n + 1) + 1.** Cela tente car les deux écritures se ressemblent. Or n + 1 est le rang suivant, tandis que uₙ + 1 ajoute 1 à la valeur.
:::

::: propriete
uₙ désigne un réel, (uₙ) désigne la suite entière. Cas particuliers : une suite **constante** a tous ses termes égaux ; la suite **nulle** a tous ses termes égaux à 0. Les points ne se relient pas : il n'y a pas de terme de rang 2,5.
:::

::: verifie À toi : le premier rang
On pose wₙ = 6/(n − 2). À partir de quel entier la suite est-elle définie, et que vaut son premier terme ?

---

Le dénominateur s'annule pour n = 2 ; à partir de 3, il ne s'annule plus. La suite est donc définie à partir de 3 et w₃ = 6/1 = 6.
:::

::: retenir
L'indice donne le rang, le terme donne la valeur ; la représentation est un nuage de points (n ; uₙ).
:::

## ➕ Suite arithmétique

Sami doit 1 dinar à sa tirelire, puis y glisse 1,5 dinar chaque semaine : son solde vaut −1, puis 0,5, puis 2.
Comment trouver le solde de la semaine 40 sans écrire les quarante lignes ?

::: definition
Une suite définie sur IN est **arithmétique** s'il existe un réel r tel que, pour tout n ∈ IN :

uₙ₊₁ = uₙ + r

r est la **raison** et u₀ le premier terme.
:::

::: figure Les points d'une suite arithmétique sont alignés sur la droite Δ : y = rx + u₀
<svg viewBox="0 0 320 210"><title>Points (n ; uₙ) de la suite arithmétique uₙ = −1 + 1,5n alignés sur une droite</title><line x1="16" y1="154.4" x2="304" y2="154.4" stroke="#0f172a" stroke-width="1.6"/><line x1="43.9" y1="194" x2="43.9" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,154.4 297,150.9 297,157.9" fill="#0f172a"/><polygon points="43.9,16 40.4,23 47.4,23" fill="#0f172a"/><line x1="90.3" y1="151.4" x2="90.3" y2="157.4" stroke="#0f172a" stroke-width="1.3"/><text x="90.3" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="136.8" y1="151.4" x2="136.8" y2="157.4" stroke="#0f172a" stroke-width="1.3"/><text x="136.8" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="183.2" y1="151.4" x2="183.2" y2="157.4" stroke="#0f172a" stroke-width="1.3"/><text x="183.2" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="229.7" y1="151.4" x2="229.7" y2="157.4" stroke="#0f172a" stroke-width="1.3"/><text x="229.7" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="276.1" y1="151.4" x2="276.1" y2="157.4" stroke="#0f172a" stroke-width="1.3"/><text x="276.1" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="40.9" y1="194" x2="46.9" y2="194" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="40.9" y1="174.2" x2="46.9" y2="174.2" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="178.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="40.9" y1="134.7" x2="46.9" y2="134.7" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="138.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="40.9" y1="114.9" x2="46.9" y2="114.9" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="118.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="40.9" y1="95.1" x2="46.9" y2="95.1" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="99.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="40.9" y1="75.3" x2="46.9" y2="75.3" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="79.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="40.9" y1="55.6" x2="46.9" y2="55.6" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="59.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="40.9" y1="35.8" x2="46.9" y2="35.8" stroke="#0f172a" stroke-width="1.3"/><text x="37.9" y="39.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="300" y="147.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="51.9" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,192 17.4,191.1 18.9,190.2 20.3,189.3 21.8,188.3 23.2,187.4 24.6,186.5 26.1,185.6 27.5,184.7 29,183.7 30.4,182.8 31.8,181.9 33.3,181 34.7,180.1 36.2,179.1 37.6,178.2 39,177.3 40.5,176.4 41.9,175.5 43.4,174.5 44.8,173.6 46.2,172.7 47.7,171.8 49.1,170.9 50.6,170 52,169 53.4,168.1 54.9,167.2 56.3,166.3 57.8,165.4 59.2,164.4 60.6,163.5 62.1,162.6 63.5,161.7 65,160.8 66.4,159.8 67.8,158.9 69.3,158 70.7,157.1 72.2,156.2 73.6,155.2 75,154.3 76.5,153.4 77.9,152.5 79.4,151.6 80.8,150.6 82.2,149.7 83.7,148.8 85.1,147.9 86.6,147 88,146 89.4,145.1 90.9,144.2 92.3,143.3 93.8,142.4 95.2,141.4 96.6,140.5 98.1,139.6 99.5,138.7 101,137.8 102.4,136.8 103.8,135.9 105.3,135 106.7,134.1 108.2,133.2 109.6,132.2 111,131.3 112.5,130.4 113.9,129.5 115.4,128.6 116.8,127.6 118.2,126.7 119.7,125.8 121.1,124.9 122.6,124 124,123 125.4,122.1 126.9,121.2 128.3,120.3 129.8,119.4 131.2,118.4 132.6,117.5 134.1,116.6 135.5,115.7 137,114.8 138.4,113.9 139.8,112.9 141.3,112 142.7,111.1 144.2,110.2 145.6,109.3 147,108.3 148.5,107.4 149.9,106.5 151.4,105.6 152.8,104.7 154.2,103.7 155.7,102.8 157.1,101.9 158.6,101 160,100.1 161.4,99.1 162.9,98.2 164.3,97.3 165.8,96.4 167.2,95.5 168.6,94.5 170.1,93.6 171.5,92.7 173,91.8 174.4,90.9 175.8,89.9 177.3,89 178.7,88.1 180.2,87.2 181.6,86.3 183,85.3 184.5,84.4 185.9,83.5 187.4,82.6 188.8,81.7 190.2,80.7 191.7,79.8 193.1,78.9 194.6,78 196,77.1 197.4,76.1 198.9,75.2 200.3,74.3 201.8,73.4 203.2,72.5 204.6,71.5 206.1,70.6 207.5,69.7 209,68.8 210.4,67.9 211.8,66.9 213.3,66 214.7,65.1 216.2,64.2 217.6,63.3 219,62.3 220.5,61.4 221.9,60.5 223.4,59.6 224.8,58.7 226.2,57.8 227.7,56.8 229.1,55.9 230.6,55 232,54.1 233.4,53.2 234.9,52.2 236.3,51.3 237.8,50.4 239.2,49.5 240.6,48.6 242.1,47.6 243.5,46.7 245,45.8 246.4,44.9 247.8,44 249.3,43 250.7,42.1 252.2,41.2 253.6,40.3 255,39.4 256.5,38.4 257.9,37.5 259.4,36.6 260.8,35.7 262.2,34.8 263.7,33.8 265.1,32.9 266.6,32 268,31.1 269.4,30.2 270.9,29.2 272.3,28.3 273.8,27.4 275.2,26.5 276.6,25.6 278.1,24.6 279.5,23.7 281,22.8 282.4,21.9 283.8,21 285.3,20 286.7,19.1 288.2,18.2 289.6,17.3 291,16.4" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="43.9" cy="174.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="90.3" cy="144.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="136.8" cy="114.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="183.2" cy="85.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="229.7" cy="55.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="276.1" cy="25.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="253" y="57.6" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text></svg>
:::

::: exemple Du départ u₀ = −1 et de la raison r = 1,5

1. De u₀ à u₄₀, on ajoute 40 fois la raison : u₄₀ = −1 + 40 × 1,5 = 59.
2. De u₁₀ à u₄₀, on l'ajoute 30 fois : u₄₀ = u₁₀ + 30 × 1,5 = 14 + 45 = 59.
3. Les deux chemins concordent, donc on part du terme connu le plus commode.

:::

::: piege Compter un pas de trop
**Erreur : écrire u₄₀ = u₁₀ + 40 × 1,5.** Cela tente car on recopie la formule partant de u₀. Or de u₁₀ à u₄₀ il y a 40 − 10 = 30 pas.
:::

::: propriete
Pour tous entiers naturels n et p :

uₙ = uₚ + (n − p)r

En particulier uₙ = u₀ + nr. La formule reste vraie si n < p : le nombre de pas est alors négatif. Si r = 0, la suite est constante.
:::

::: methode Prouver qu'une suite est arithmétique
Calculer uₙ₊₁ − uₙ pour n quelconque et montrer que le résultat ne dépend pas de n. Ce résultat est la raison.
:::

::: verifie À toi : deux termes connus
Une suite arithmétique vérifie u₃ = 4 et u₈ = 29. Trouve sa raison puis u₀.

---

De u₃ à u₈ il y a 5 pas : 29 = 4 + 5r, donc r = 5. Ensuite u₀ = u₃ − 3 × 5 = −11, car on recule de 3 pas.
:::

::: retenir
Arithmétique : on ajoute r à chaque rang, et uₙ = uₚ + (n − p)r.
:::

## 🧮 Somme de termes d'une suite arithmétique

Un escalier de briques compte 3 briques sur la première marche, 5 sur la deuxième, et ainsi de suite jusqu'à 21 sur la dixième.
Combien de briques faut-il au total sans les additionner une à une ?

::: propriete
Si (uₙ) est arithmétique et p ≤ n :

uₚ + uₚ₊₁ + … + uₙ = (n − p + 1)(uₚ + uₙ)/2

n − p + 1 est le **nombre de termes**, uₚ le premier et uₙ le dernier.
:::

| termes dans l'ordre | 3   | 5   | …   | 19  | 21  |
| ------------------- | --- | --- | --- | --- | --- |
| termes à l'envers   | 21  | 19  | …   | 5   | 3   |
| somme de la colonne | 24  | 24  | …   | 24  | 24  |

Dix colonnes de somme 24 comptent deux fois le total.

::: exemple Les briques de l'escalier

1. Premier terme 3, dernier 21, raison 2 : le nombre de termes est (21 − 3)/2 + 1 = 10, car il y a 9 écarts entre 10 termes.
2. Somme = 10 × (3 + 21)/2, soit « nombre de termes × moyenne des extrêmes ».
3. Total : 120 briques.

:::

::: piege Oublier un terme
**Erreur : compter n − p termes.** De u₄ à u₉ on serait tenté de dire 5 ; la liste u₄, u₅, u₆, u₇, u₈, u₉ en contient 6.
:::

::: propriete
Depuis le premier terme de la suite :

u₀ + u₁ + … + uₙ = (n + 1)(u₀ + uₙ)/2

Cas limite : pour n = p la somme se réduit à uₚ, et la formule donne bien 1 × 2uₚ/2.

Retrouver un terme à partir des sommes : si Sₙ = u₀ + u₁ + … + uₙ, alors pour n ≥ 1, uₙ = Sₙ − Sₙ₋₁, car seul uₙ distingue les deux sommes. Le premier terme se lit à part : u₀ = S₀.

Si la suite commence à u₁ et Sₙ = u₁ + … + uₙ, cette relation est vraie pour n ≥ 2, et u₁ = S₁.
:::

::: verifie À toi : de l'indice 5 à l'indice 14
(uₙ) est arithmétique avec u₅ = 2 et u₁₄ = 29. Calcule u₅ + u₆ + … + u₁₄.

---

Il y a 14 − 5 + 1 = 10 termes. La somme vaut 10 × (2 + 29)/2 = 155.
:::

::: retenir
Somme arithmétique : (nombre de termes) × (premier + dernier)/2.
:::

## ✖️ Suite géométrique

Une vidéo compte 8 millions de vues la première semaine, puis chaque semaine la moitié des nouvelles vues de la précédente.
Quelle opération fait passer d'une semaine à la suivante ?

::: definition
Une suite définie sur IN est **géométrique** s'il existe un réel q tel que, pour tout n ∈ IN :

uₙ₊₁ = q uₙ

q est la **raison** et u₀ le premier terme.
:::

::: figure Construction sur les axes, avec D : y = qx et Δ : y = x (ici q = 1/2)
<svg viewBox="0 0 320 240"><title>Construction de u₀ = 8, u₁, u₂, u₃ avec D : y = x/2 et Δ : y = x</title><line x1="16" y1="207" x2="304" y2="207" stroke="#0f172a" stroke-width="1.6"/><line x1="39.5" y1="224" x2="39.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,207 297,203.5 297,210.5" fill="#0f172a"/><polygon points="39.5,16 36,23 43,23" fill="#0f172a"/><line x1="98.3" y1="204" x2="98.3" y2="210" stroke="#0f172a" stroke-width="1.3"/><text x="98.3" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="157.1" y1="204" x2="157.1" y2="210" stroke="#0f172a" stroke-width="1.3"/><text x="157.1" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="215.8" y1="204" x2="215.8" y2="210" stroke="#0f172a" stroke-width="1.3"/><text x="215.8" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="274.6" y1="204" x2="274.6" y2="210" stroke="#0f172a" stroke-width="1.3"/><text x="274.6" y="221" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="36.5" y1="164.6" x2="42.5" y2="164.6" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="168.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="36.5" y1="122.1" x2="42.5" y2="122.1" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="126.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="36.5" y1="79.7" x2="42.5" y2="79.7" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="83.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="36.5" y1="37.2" x2="42.5" y2="37.2" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="41.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="300" y="200" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="47.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,224 17.4,223 18.9,221.9 20.3,220.9 21.8,219.8 23.2,218.8 24.6,217.8 26.1,216.7 27.5,215.7 29,214.6 30.4,213.6 31.8,212.6 33.3,211.5 34.7,210.5 36.2,209.4 37.6,208.4 39,207.4 40.5,206.3 41.9,205.3 43.4,204.2 44.8,203.2 46.2,202.2 47.7,201.1 49.1,200.1 50.6,199 52,198 53.4,197 54.9,195.9 56.3,194.9 57.8,193.8 59.2,192.8 60.6,191.8 62.1,190.7 63.5,189.7 65,188.6 66.4,187.6 67.8,186.6 69.3,185.5 70.7,184.5 72.2,183.4 73.6,182.4 75,181.4 76.5,180.3 77.9,179.3 79.4,178.2 80.8,177.2 82.2,176.2 83.7,175.1 85.1,174.1 86.6,173 88,172 89.4,171 90.9,169.9 92.3,168.9 93.8,167.8 95.2,166.8 96.6,165.8 98.1,164.7 99.5,163.7 101,162.6 102.4,161.6 103.8,160.6 105.3,159.5 106.7,158.5 108.2,157.4 109.6,156.4 111,155.4 112.5,154.3 113.9,153.3 115.4,152.2 116.8,151.2 118.2,150.2 119.7,149.1 121.1,148.1 122.6,147 124,146 125.4,145 126.9,143.9 128.3,142.9 129.8,141.8 131.2,140.8 132.6,139.8 134.1,138.7 135.5,137.7 137,136.6 138.4,135.6 139.8,134.6 141.3,133.5 142.7,132.5 144.2,131.4 145.6,130.4 147,129.4 148.5,128.3 149.9,127.3 151.4,126.2 152.8,125.2 154.2,124.2 155.7,123.1 157.1,122.1 158.6,121 160,120 161.4,119 162.9,117.9 164.3,116.9 165.8,115.8 167.2,114.8 168.6,113.8 170.1,112.7 171.5,111.7 173,110.6 174.4,109.6 175.8,108.6 177.3,107.5 178.7,106.5 180.2,105.4 181.6,104.4 183,103.4 184.5,102.3 185.9,101.3 187.4,100.2 188.8,99.2 190.2,98.2 191.7,97.1 193.1,96.1 194.6,95 196,94 197.4,93 198.9,91.9 200.3,90.9 201.8,89.8 203.2,88.8 204.6,87.8 206.1,86.7 207.5,85.7 209,84.6 210.4,83.6 211.8,82.6 213.3,81.5 214.7,80.5 216.2,79.4 217.6,78.4 219,77.4 220.5,76.3 221.9,75.3 223.4,74.2 224.8,73.2 226.2,72.2 227.7,71.1 229.1,70.1 230.6,69 232,68 233.4,67 234.9,65.9 236.3,64.9 237.8,63.8 239.2,62.8 240.6,61.8 242.1,60.7 243.5,59.7 245,58.6 246.4,57.6 247.8,56.6 249.3,55.5 250.7,54.5 252.2,53.4 253.6,52.4 255,51.4 256.5,50.3 257.9,49.3 259.4,48.2 260.8,47.2 262.2,46.2 263.7,45.1 265.1,44.1 266.6,43 268,42 269.4,41 270.9,39.9 272.3,38.9 273.8,37.8 275.2,36.8 276.6,35.8 278.1,34.7 279.5,33.7 281,32.6 282.4,31.6 283.8,30.6 285.3,29.5 286.7,28.5 288.2,27.4 289.6,26.4 291,25.4 292.5,24.3 293.9,23.3 295.4,22.2 296.8,21.2 298.2,20.2 299.7,19.1 301.1,18.1 302.6,17 304,16" fill="none" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,215.5 17.4,215 18.9,214.5 20.3,214 21.8,213.4 23.2,212.9 24.6,212.4 26.1,211.9 27.5,211.4 29,210.8 30.4,210.3 31.8,209.8 33.3,209.3 34.7,208.8 36.2,208.2 37.6,207.7 39,207.2 40.5,206.7 41.9,206.2 43.4,205.6 44.8,205.1 46.2,204.6 47.7,204.1 49.1,203.6 50.6,203 52,202.5 53.4,202 54.9,201.5 56.3,201 57.8,200.4 59.2,199.9 60.6,199.4 62.1,198.9 63.5,198.4 65,197.8 66.4,197.3 67.8,196.8 69.3,196.3 70.7,195.8 72.2,195.2 73.6,194.7 75,194.2 76.5,193.7 77.9,193.2 79.4,192.6 80.8,192.1 82.2,191.6 83.7,191.1 85.1,190.6 86.6,190 88,189.5 89.4,189 90.9,188.5 92.3,188 93.8,187.4 95.2,186.9 96.6,186.4 98.1,185.9 99.5,185.4 101,184.8 102.4,184.3 103.8,183.8 105.3,183.3 106.7,182.8 108.2,182.2 109.6,181.7 111,181.2 112.5,180.7 113.9,180.2 115.4,179.6 116.8,179.1 118.2,178.6 119.7,178.1 121.1,177.6 122.6,177 124,176.5 125.4,176 126.9,175.5 128.3,175 129.8,174.4 131.2,173.9 132.6,173.4 134.1,172.9 135.5,172.4 137,171.8 138.4,171.3 139.8,170.8 141.3,170.3 142.7,169.8 144.2,169.2 145.6,168.7 147,168.2 148.5,167.7 149.9,167.2 151.4,166.6 152.8,166.1 154.2,165.6 155.7,165.1 157.1,164.6 158.6,164 160,163.5 161.4,163 162.9,162.5 164.3,162 165.8,161.4 167.2,160.9 168.6,160.4 170.1,159.9 171.5,159.4 173,158.8 174.4,158.3 175.8,157.8 177.3,157.3 178.7,156.8 180.2,156.2 181.6,155.7 183,155.2 184.5,154.7 185.9,154.2 187.4,153.6 188.8,153.1 190.2,152.6 191.7,152.1 193.1,151.6 194.6,151 196,150.5 197.4,150 198.9,149.5 200.3,149 201.8,148.4 203.2,147.9 204.6,147.4 206.1,146.9 207.5,146.4 209,145.8 210.4,145.3 211.8,144.8 213.3,144.3 214.7,143.8 216.2,143.2 217.6,142.7 219,142.2 220.5,141.7 221.9,141.2 223.4,140.6 224.8,140.1 226.2,139.6 227.7,139.1 229.1,138.6 230.6,138 232,137.5 233.4,137 234.9,136.5 236.3,136 237.8,135.4 239.2,134.9 240.6,134.4 242.1,133.9 243.5,133.4 245,132.8 246.4,132.3 247.8,131.8 249.3,131.3 250.7,130.8 252.2,130.2 253.6,129.7 255,129.2 256.5,128.7 257.9,128.2 259.4,127.6 260.8,127.1 262.2,126.6 263.7,126.1 265.1,125.6 266.6,125 268,124.5 269.4,124 270.9,123.5 272.3,123 273.8,122.4 275.2,121.9 276.6,121.4 278.1,120.9 279.5,120.4 281,119.8 282.4,119.3 283.8,118.8 285.3,118.3 286.7,117.8 288.2,117.2 289.6,116.7 291,116.2 292.5,115.7 293.9,115.2 295.4,114.6 296.8,114.1 298.2,113.6 299.7,113.1 301.1,112.6 302.6,112 304,111.5" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="274.6" y1="207" x2="274.6" y2="122.1" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="274.6" y1="122.1" x2="157.1" y2="122.1" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="157.1" y1="122.1" x2="157.1" y2="164.6" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="157.1" y1="164.6" x2="98.3" y2="164.6" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="98.3" y1="164.6" x2="98.3" y2="185.8" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="98.3" y1="185.8" x2="68.9" y2="185.8" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="274.6" cy="207" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="274.6" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₀</text><circle cx="157.1" cy="207" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="157.1" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₁</text><circle cx="98.3" cy="207" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="98.3" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₂</text><circle cx="68.9" cy="207" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="68.9" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₃</text><text x="276.4" y="28.7" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text><text x="292.2" y="107.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: exemple Construire les termes de u₀ = 8 et q = 1/2

1. On place u₀ sur l'axe des abscisses ; u₁ est l'ordonnée du point de D d'abscisse u₀.
2. La droite Δ sert à reporter u₁ sur l'axe des abscisses.
3. On recommence : on lit 8, 4, 2, 1, qui se rapprochent de 0.

:::

::: piege Confondre ajouter et multiplier
**Erreur : voir en 8, 4, 2, 1 une suite arithmétique de raison −4.** La première différence vaut −4, la suivante −2 : la différence change. C'est le quotient qui reste égal à 1/2.
:::

::: propriete
Pour q ≠ 0 et tous entiers naturels n et p :

uₙ = qⁿ⁻ᵖ uₚ

En particulier uₙ = qⁿ u₀. Si q < 0 et u₀ ≠ 0, les termes changent de signe à chaque rang.
:::

::: methode Prouver qu'une suite est géométrique
Exprimer uₙ₊₁ sous la forme q × uₙ avec q indépendant de n. Exemple : uₙ = 5 × 3²ⁿ donne uₙ₊₁ = 5 × 3²ⁿ⁺² = 9uₙ, donc q = 9.
:::

::: verifie À toi : un saut de trois rangs
(uₙ) est géométrique de raison −2 et u₄ = 3. Calcule u₇.

---

De u₄ à u₇ il y a 3 pas : u₇ = (−2)³ × 3 = −24.
:::

::: retenir
Géométrique : on multiplie par q à chaque rang, et uₙ = qⁿ⁻ᵖ uₚ.
:::

## 🧱 Somme de termes d'une suite géométrique

Pour un défi, Ines partage un message avec 3 amis, qui le partagent chacun avec 3 autres, pendant six vagues : 3, 9, 27, …, 729.
Combien de partages cela fait-il en tout ?

::: propriete
Si (uₙ) est géométrique de raison q ≠ 0 et p ≤ n :

• pour q ≠ 1 : uₚ + uₚ₊₁ + … + uₙ = uₚ (1 − qⁿ⁻ᵖ⁺¹)/(1 − q)

• pour q = 1 : la somme vaut (n − p + 1) uₚ

L'exposant n − p + 1 est le nombre de termes.
:::

| somme  | S =  | 3   | + 9 | + … | + 729        |
| ------ | ---- | --- | --- | --- | ------------ |
| triple | 3S = |     | 9   | + … | + 729 + 2187 |

En retranchant, les termes du milieu disparaissent : 3S − S = 2187 − 3.

::: exemple Les six vagues de partages

1. Premier terme 3, raison 3 ; 729 = 3⁶, donc il y a 6 termes.
2. S = 3 × (1 − 3⁶)/(1 − 3), avec l'exposant égal au nombre de termes.
3. S = 3 × (−728)/(−2) = 1092 partages.

:::

::: piege Mettre le dernier rang en exposant
**Erreur : écrire u₂ + … + u₉ = u₂ (1 − q⁹)/(1 − q).** L'exposant compte les termes : ici 9 − 2 + 1 = 8.
:::

::: methode Sommer une liste à signes alternés
La liste 16 − 8 + 4 − 2 est géométrique de raison −1/2 : premier terme 16, quatre termes, donc 16 × (1 − (−1/2)⁴)/(1 + 1/2) = 10.
:::

::: verifie À toi : cinq termes
Calcule 2 + 10 + 50 + 250 + 1250 avec la formule.

---

Premier terme 2, raison 5, cinq termes : 2 × (1 − 5⁵)/(1 − 5) = 2 × 3124/4 = 1562.
:::

::: retenir
Somme géométrique : premier terme × (1 − qᵐ)/(1 − q), où m est le nombre de termes et q ≠ 1.
:::

## 🎯 Limite d'une suite géométrique

Une balle rebondit : à chaque fois sa hauteur est multipliée par 0,8. Un capital, lui, est multiplié par 1,05 chaque année.
Que deviennent ces nombres quand le rang n devient très grand ?

::: propriete
**Théorème (admis).** Soit (uₙ) géométrique de premier terme u₀ ≠ 0 et de raison q.

• si −1 < q < 1, alors lim n→+∞ uₙ = 0

• si q > 1, la limite est +∞ si u₀ > 0 et −∞ si u₀ < 0

• si q = 1, la suite est constante et sa limite est u₀

• si q ≤ −1, la suite n'admet pas de limite
:::

::: figure uₙ = 5 × (−0,7)ⁿ : les points changent de côté et se rapprochent de l'axe
<svg viewBox="0 0 320 210"><title>Points (n ; uₙ) de la suite uₙ = 5 × (−0,7)ⁿ : de part et d&#x27;autre de 0, de plus en plus près de l&#x27;axe</title><line x1="16" y1="113.1" x2="304" y2="113.1" stroke="#0f172a" stroke-width="1.6"/><line x1="37.1" y1="194" x2="37.1" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,113.1 297,109.6 297,116.6" fill="#0f172a"/><polygon points="37.1,16 33.6,23 40.6,23" fill="#0f172a"/><line x1="34.1" y1="177.8" x2="40.1" y2="177.8" stroke="#0f172a" stroke-width="1.3"/><text x="31.1" y="181.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="34.1" y1="145.5" x2="40.1" y2="145.5" stroke="#0f172a" stroke-width="1.3"/><text x="31.1" y="149.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="34.1" y1="80.7" x2="40.1" y2="80.7" stroke="#0f172a" stroke-width="1.3"/><text x="31.1" y="84.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="34.1" y1="48.4" x2="40.1" y2="48.4" stroke="#0f172a" stroke-width="1.3"/><text x="31.1" y="52.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="300" y="106.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="45.1" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="72.2" y1="110.1" x2="72.2" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="72.2" y="106.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="107.3" y1="110.1" x2="107.3" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="107.3" y="127.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="142.4" y1="110.1" x2="142.4" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="142.4" y="106.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="177.6" y1="110.1" x2="177.6" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="177.6" y="127.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="212.7" y1="110.1" x2="212.7" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="212.7" y="106.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="247.8" y1="110.1" x2="247.8" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="247.8" y="127.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="282.9" y1="110.1" x2="282.9" y2="116.1" stroke="#0f172a" stroke-width="1.3"/><text x="282.9" y="106.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><circle cx="37.1" cy="32.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="72.2" cy="169.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="107.3" cy="73.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="142.4" cy="140.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="177.6" cy="93.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="212.7" cy="126.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="247.8" cy="103.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="282.9" cy="119.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple Lire la raison avant de conclure

1. uₙ = 5 × (−0,7)ⁿ : q = −0,7 est entre −1 et 1, donc la limite est 0.
2. vₙ = −2 × 1,05ⁿ : q = 1,05 > 1 et le premier terme −2 est négatif, donc la limite est −∞.
3. wₙ = (−3)ⁿ : q ≤ −1, les termes grandissent en valeur absolue mais alternent : pas de limite.

:::

::: piege Croire que « q négatif » interdit la limite
**Erreur : déclarer que (−0,7)ⁿ n'a pas de limite à cause des signes qui alternent.** Les deux côtés se rapprochent de 0 : la limite est 0. C'est q ≤ −1 qui empêche la limite.
:::

::: methode Prendre la suite (qⁿ)
Le théorème avec u₀ = 1 donne : qⁿ tend vers 0 si −1 < q < 1, vers +∞ si q > 1, vaut 1 si q = 1, et n'a pas de limite si q ≤ −1.
:::

::: verifie À toi : deux raisons à classer
Donne la limite de (√2)⁻ⁿ puis de (−1,001)ⁿ.

---

(√2)⁻ⁿ = (1/√2)ⁿ avec 0 < 1/√2 < 1 : la limite est 0. Pour (−1,001)ⁿ, q < −1 : pas de limite, même si q est proche de −1.
:::

::: retenir
Compare q à −1 et à 1, puis, si q > 1, regarde le signe de u₀.
:::

## 🔁 Suite récurrente uₙ₊₁ = auₙ + b

Un réservoir contient 11 m³. Chaque nuit il perd la moitié de son eau puis reçoit 3 m³.
Comment prévoir le volume après beaucoup de nuits ?

::: definition
Une suite définie par u₀ et la relation uₙ₊₁ = f(uₙ) est une suite **récurrente**. Pour un terme donné, on calcule d'abord tous ceux qui le précèdent.

Ici f est affine : f(x) = ax + b.
:::

::: figure Ici a = 0,5 et b = 3 : les points de l'axe avancent vers l'abscisse α où D coupe Δ
<svg viewBox="0 0 320 240"><title>Construction de u₀ = 11, u₁, u₂, u₃ avec D : y = 0,5x + 3 et Δ : y = x</title><line x1="16" y1="211.9" x2="304" y2="211.9" stroke="#0f172a" stroke-width="1.6"/><line x1="32.7" y1="224" x2="32.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,211.9 297,208.4 297,215.4" fill="#0f172a"/><polygon points="32.7,16 29.2,23 36.2,23" fill="#0f172a"/><line x1="95.3" y1="208.9" x2="95.3" y2="214.9" stroke="#0f172a" stroke-width="1.3"/><text x="95.3" y="225.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="157.9" y1="208.9" x2="157.9" y2="214.9" stroke="#0f172a" stroke-width="1.3"/><text x="157.9" y="225.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="220.5" y1="208.9" x2="220.5" y2="214.9" stroke="#0f172a" stroke-width="1.3"/><text x="220.5" y="225.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="283.1" y1="208.9" x2="283.1" y2="214.9" stroke="#0f172a" stroke-width="1.3"/><text x="283.1" y="225.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="29.7" y1="121.5" x2="35.7" y2="121.5" stroke="#0f172a" stroke-width="1.3"/><text x="26.7" y="125.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="29.7" y1="76.3" x2="35.7" y2="76.3" stroke="#0f172a" stroke-width="1.3"/><text x="26.7" y="80.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="29.7" y1="31.1" x2="35.7" y2="31.1" stroke="#0f172a" stroke-width="1.3"/><text x="26.7" y="35.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="300" y="204.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="40.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,224 17.4,223 18.9,221.9 20.3,220.9 21.8,219.8 23.2,218.8 24.6,217.8 26.1,216.7 27.5,215.7 29,214.6 30.4,213.6 31.8,212.6 33.3,211.5 34.7,210.5 36.2,209.4 37.6,208.4 39,207.4 40.5,206.3 41.9,205.3 43.4,204.2 44.8,203.2 46.2,202.2 47.7,201.1 49.1,200.1 50.6,199 52,198 53.4,197 54.9,195.9 56.3,194.9 57.8,193.8 59.2,192.8 60.6,191.8 62.1,190.7 63.5,189.7 65,188.6 66.4,187.6 67.8,186.6 69.3,185.5 70.7,184.5 72.2,183.4 73.6,182.4 75,181.4 76.5,180.3 77.9,179.3 79.4,178.2 80.8,177.2 82.2,176.2 83.7,175.1 85.1,174.1 86.6,173 88,172 89.4,171 90.9,169.9 92.3,168.9 93.8,167.8 95.2,166.8 96.6,165.8 98.1,164.7 99.5,163.7 101,162.6 102.4,161.6 103.8,160.6 105.3,159.5 106.7,158.5 108.2,157.4 109.6,156.4 111,155.4 112.5,154.3 113.9,153.3 115.4,152.2 116.8,151.2 118.2,150.2 119.7,149.1 121.1,148.1 122.6,147 124,146 125.4,145 126.9,143.9 128.3,142.9 129.8,141.8 131.2,140.8 132.6,139.8 134.1,138.7 135.5,137.7 137,136.6 138.4,135.6 139.8,134.6 141.3,133.5 142.7,132.5 144.2,131.4 145.6,130.4 147,129.4 148.5,128.3 149.9,127.3 151.4,126.2 152.8,125.2 154.2,124.2 155.7,123.1 157.1,122.1 158.6,121 160,120 161.4,119 162.9,117.9 164.3,116.9 165.8,115.8 167.2,114.8 168.6,113.8 170.1,112.7 171.5,111.7 173,110.6 174.4,109.6 175.8,108.6 177.3,107.5 178.7,106.5 180.2,105.4 181.6,104.4 183,103.4 184.5,102.3 185.9,101.3 187.4,100.2 188.8,99.2 190.2,98.2 191.7,97.1 193.1,96.1 194.6,95 196,94 197.4,93 198.9,91.9 200.3,90.9 201.8,89.8 203.2,88.8 204.6,87.8 206.1,86.7 207.5,85.7 209,84.6 210.4,83.6 211.8,82.6 213.3,81.5 214.7,80.5 216.2,79.4 217.6,78.4 219,77.4 220.5,76.3 221.9,75.3 223.4,74.2 224.8,73.2 226.2,72.2 227.7,71.1 229.1,70.1 230.6,69 232,68 233.4,67 234.9,65.9 236.3,64.9 237.8,63.8 239.2,62.8 240.6,61.8 242.1,60.7 243.5,59.7 245,58.6 246.4,57.6 247.8,56.6 249.3,55.5 250.7,54.5 252.2,53.4 253.6,52.4 255,51.4 256.5,50.3 257.9,49.3 259.4,48.2 260.8,47.2 262.2,46.2 263.7,45.1 265.1,44.1 266.6,43 268,42 269.4,41 270.9,39.9 272.3,38.9 273.8,37.8 275.2,36.8 276.6,35.8 278.1,34.7 279.5,33.7 281,32.6 282.4,31.6 283.8,30.6 285.3,29.5 286.7,28.5 288.2,27.4 289.6,26.4 291,25.4 292.5,24.3 293.9,23.3 295.4,22.2 296.8,21.2 298.2,20.2 299.7,19.1 301.1,18.1 302.6,17 304,16" fill="none" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,172.8 17.4,172.2 18.9,171.7 20.3,171.2 21.8,170.7 23.2,170.2 24.6,169.6 26.1,169.1 27.5,168.6 29,168.1 30.4,167.6 31.8,167 33.3,166.5 34.7,166 36.2,165.5 37.6,165 39,164.4 40.5,163.9 41.9,163.4 43.4,162.9 44.8,162.4 46.2,161.8 47.7,161.3 49.1,160.8 50.6,160.3 52,159.8 53.4,159.2 54.9,158.7 56.3,158.2 57.8,157.7 59.2,157.2 60.6,156.6 62.1,156.1 63.5,155.6 65,155.1 66.4,154.6 67.8,154 69.3,153.5 70.7,153 72.2,152.5 73.6,152 75,151.4 76.5,150.9 77.9,150.4 79.4,149.9 80.8,149.4 82.2,148.8 83.7,148.3 85.1,147.8 86.6,147.3 88,146.8 89.4,146.2 90.9,145.7 92.3,145.2 93.8,144.7 95.2,144.2 96.6,143.6 98.1,143.1 99.5,142.6 101,142.1 102.4,141.6 103.8,141 105.3,140.5 106.7,140 108.2,139.5 109.6,139 111,138.4 112.5,137.9 113.9,137.4 115.4,136.9 116.8,136.4 118.2,135.8 119.7,135.3 121.1,134.8 122.6,134.3 124,133.8 125.4,133.2 126.9,132.7 128.3,132.2 129.8,131.7 131.2,131.2 132.6,130.6 134.1,130.1 135.5,129.6 137,129.1 138.4,128.6 139.8,128 141.3,127.5 142.7,127 144.2,126.5 145.6,126 147,125.4 148.5,124.9 149.9,124.4 151.4,123.9 152.8,123.4 154.2,122.8 155.7,122.3 157.1,121.8 158.6,121.3 160,120.8 161.4,120.2 162.9,119.7 164.3,119.2 165.8,118.7 167.2,118.2 168.6,117.6 170.1,117.1 171.5,116.6 173,116.1 174.4,115.6 175.8,115 177.3,114.5 178.7,114 180.2,113.5 181.6,113 183,112.4 184.5,111.9 185.9,111.4 187.4,110.9 188.8,110.4 190.2,109.8 191.7,109.3 193.1,108.8 194.6,108.3 196,107.8 197.4,107.2 198.9,106.7 200.3,106.2 201.8,105.7 203.2,105.2 204.6,104.6 206.1,104.1 207.5,103.6 209,103.1 210.4,102.6 211.8,102 213.3,101.5 214.7,101 216.2,100.5 217.6,100 219,99.4 220.5,98.9 221.9,98.4 223.4,97.9 224.8,97.4 226.2,96.8 227.7,96.3 229.1,95.8 230.6,95.3 232,94.8 233.4,94.2 234.9,93.7 236.3,93.2 237.8,92.7 239.2,92.2 240.6,91.6 242.1,91.1 243.5,90.6 245,90.1 246.4,89.6 247.8,89 249.3,88.5 250.7,88 252.2,87.5 253.6,87 255,86.4 256.5,85.9 257.9,85.4 259.4,84.9 260.8,84.4 262.2,83.8 263.7,83.3 265.1,82.8 266.6,82.3 268,81.8 269.4,81.2 270.9,80.7 272.3,80.2 273.8,79.7 275.2,79.2 276.6,78.6 278.1,78.1 279.5,77.6 281,77.1 282.4,76.6 283.8,76 285.3,75.5 286.7,75 288.2,74.5 289.6,74 291,73.4 292.5,72.9 293.9,72.4 295.4,71.9 296.8,71.4 298.2,70.8 299.7,70.3 301.1,69.8 302.6,69.3 304,68.8" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="262.3" y1="211.9" x2="262.3" y2="83.8" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="262.3" y1="83.8" x2="210.1" y2="83.8" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="210.1" y1="83.8" x2="210.1" y2="102.7" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="210.1" y1="102.7" x2="184" y2="102.7" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="184" y1="102.7" x2="184" y2="112.1" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="184" y1="112.1" x2="171" y2="112.1" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="262.3" cy="211.9" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="210.1" cy="211.9" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="184" cy="211.9" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="171" cy="211.9" r="3.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="262.3" y="203.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₀</text><text x="210.1" y="203.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₁</text><text x="188" y="203.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₂</text><text x="165" y="203.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₃</text><circle cx="157.9" cy="121.5" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="149.9" y="115.5" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 6</text><text x="273.1" y="31.1" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text><text x="289.4" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: methode La suite auxiliaire (a ≠ 0, a ≠ 1, b ≠ 0)

1. Résoudre f(α) = α.
2. Poser vₙ = uₙ − α et montrer que vₙ₊₁ = a vₙ.
3. Écrire vₙ = v₀ aⁿ, puis uₙ = vₙ + α.

:::

::: exemple Le réservoir : u₀ = 11 et uₙ₊₁ = 0,5uₙ + 3

1. α = 0,5α + 3 donne α = 6.
2. vₙ₊₁ = uₙ₊₁ − 6 = 0,5uₙ − 3 = 0,5 (uₙ − 6) = 0,5vₙ.
3. v₀ = 11 − 6 = 5, donc uₙ = 6 + 5 × 0,5ⁿ.
4. 0,5ⁿ tend vers 0 : le volume tend vers 6 m³.

:::

::: piege S'arrêter à vₙ
**Erreur : conclure « le volume tend vers 0 ».** C'est vₙ qui tend vers 0 ; uₙ = vₙ + α tend donc vers α = 6.
:::

::: propriete
Cas particuliers : si a = 1, (uₙ) est arithmétique de raison b ; si b = 0, elle est géométrique de raison a ; si a = 0, uₙ = b à partir du rang 1. Dans le cas général : si vₙ → 0 alors uₙ → α ; si vₙ → +∞ (ou −∞) alors uₙ de même ; si (vₙ) n'a pas de limite, (uₙ) non plus. Si u₀ = α, la suite est constante.
:::

::: verifie À toi : une raison plus grande que 1
u₀ = 3 et uₙ₊₁ = 2uₙ − 1. Exprime uₙ et donne sa limite.

---

α = 2α − 1 donne α = 1. v₀ = 3 − 1 = 2 et vₙ = 2 × 2ⁿ, donc uₙ = 1 + 2ⁿ⁺¹. Comme 2 > 1 et v₀ > 0, la limite est +∞.
:::

::: retenir
α = f(α), puis vₙ = uₙ − α géométrique de raison a, et enfin uₙ = vₙ + α.
:::

## 💻 Modéliser et programmer

Une banque propose 6 % par an, les intérêts étant ajoutés au capital. Un épargnant place 2000 dinars.
Comment demander à la machine le capital après n années ?

::: definition
Placement à **intérêt composé** au taux t : à la fin de chaque année, les intérêts s'ajoutent au capital. Le capital est donc multiplié par 1 + t chaque année.
:::

| année n        | 0    | 1    | 2       | 3       |
| -------------- | ---- | ---- | ------- | ------- |
| capital cₙ (D) | 2000 | 2120 | 2247,20 | 2382,03 |

::: exemple Algorithme qui calcule cₙ et la somme c₁ + … + cₙ

1. Lire n ; c ← 2000 ; S ← 0 : on part du capital initial et d'une somme vide.
2. Pour i de 1 à n : c ← 1,06 × c, puis S ← S + c. On met le terme à jour avant de l'ajouter.
3. Afficher c et S.

:::

::: piege Prendre le taux pour la raison
**Erreur : multiplier le capital par 0,06.** On obtient alors les seuls intérêts. La raison est 1 + 0,06 = 1,06 ; pour une baisse de 6 %, elle serait 0,94.
:::

::: methode Au tableur, et pour les nombres périodiques
Saisir u₀ dans une cellule, puis dans la cellule du dessous une formule qui désigne la cellule du dessus, par exemple =1,06*B2 ; recopier vers le bas.

Pour 0,2727…, écrire la somme 27/100 + 27/10⁴ + … : le premier terme est 0,27 et la raison 1/100. La somme des n premiers termes vaut 0,27 × (1 − 0,01ⁿ)/0,99, dont la limite est 0,27/0,99 = 3/11.
:::

::: verifie À toi : modéliser une population
Un village de 800 habitants perd 10 % de sa population par an puis accueille 50 personnes. Écris la relation de récurrence.

---

Une perte de 10 % multiplie par 0,9, puis on ajoute les arrivées : p₀ = 800 et pₙ₊₁ = 0,9pₙ + 50.
:::

::: retenir
Raison = 1 ± taux ; dans un algorithme ou un tableur, chaque terme se calcule à partir du précédent.
:::

> 🏆 Registre complet : tu sais nommer un terme, additionner une suite, prévoir sa limite et la programmer. Au combat !
