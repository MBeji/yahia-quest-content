# ⚔️ Dérivabilité — la pente en un point

> 💡 «Un compteur de vitesse répond à une question difficile : à quelle allure vas-tu maintenant, à cet instant précis ?»

Tu sais calculer des limites et reconnaître une fonction continue. La limite d'un taux d'accroissement donne maintenant une vitesse, une pente, puis une fonction nouvelle : la dérivée.

## 🎯 Nombre dérivé en un point

La position d'un chariot, en mètres, est x(t) = t² + 2t à la date t, en secondes. Entre 3 s et 3 + h s, sa vitesse moyenne est [x(3 + h) − x(3)]/h.
Quelle vitesse affiche-t-il à l'instant 3 s exactement ?

::: definition
Soit f définie sur un intervalle ouvert I et x₀ ∈ I. f est **dérivable en x₀** si le taux d'accroissement [f(x₀ + h) − f(x₀)]/h admet une limite finie ℓ quand h tend vers 0. Ce réel ℓ est le **nombre dérivé** de f en x₀, noté f'(x₀).
$$ f'(x₀) = lim h→0 [f(x₀ + h) − f(x₀)]/h $$
Avec x = x₀ + h : f'(x₀) = lim x→x₀ [f(x) − f(x₀)]/(x − x₀).
:::

::: figure Les droites (AM) en tirets pivotent vers la droite noire quand M se rapproche de A
<svg viewBox="0 0 320 240"><title>Sécantes à la courbe x(t) = t² + 2t issues du point A d'abscisse 3</title><path d="M22 210 H304 M30 218 V16" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M310 210 l-8 -4 l0 8 z M30 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="307" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="39" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><path d="M169.29 210 V138.95 H30" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M262.14 210 V44.21 H30" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="30,210 32.99,209.37 35.98,208.7 38.97,207.99 41.96,207.25 44.94,206.46 47.93,205.63 50.92,204.77 53.91,203.86 56.9,202.92 59.89,201.94 62.88,200.92 65.87,199.85 68.85,198.75 71.84,197.61 74.83,196.44 77.82,195.22 80.81,193.96 83.8,192.66 86.79,191.33 89.78,189.95 92.77,188.54 95.75,187.08 98.74,185.59 101.73,184.06 104.72,182.48 107.71,180.87 110.7,179.22 113.69,177.53 116.68,175.8 119.67,174.04 122.65,172.23 125.64,170.38 128.63,168.5 131.62,166.57 134.61,164.61 137.6,162.6 140.59,160.56 143.58,158.48 146.56,156.36 149.55,154.2 152.54,152 155.53,149.76 158.52,147.48 161.51,145.16 164.5,142.8 167.49,140.41 170.48,137.97 173.46,135.5 176.45,132.98 179.44,130.43 182.43,127.84 185.42,125.21 188.41,122.54 191.4,119.83 194.39,117.08 197.38,114.29 200.36,111.46 203.35,108.59 206.34,105.69 209.33,102.74 212.32,99.75 215.31,96.73 218.3,93.67 221.29,90.56 224.27,87.42 227.26,84.24 230.25,81.02 233.24,77.76 236.23,74.46 239.22,71.12 242.21,67.74 245.2,64.33 248.19,60.87 251.17,57.38 254.16,53.84 257.15,50.27 260.14,46.65 263.13,43 266.12,39.31 269.11,35.58" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M122.86 186.32 L276.07 30" fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="6 4"/><path d="M122.86 181.58 L276.07 40.89" fill="none" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="3 3"/><path d="M104.29 192 L276.07 51.79" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="169.29" cy="138.95" r="4" fill="#0f172a" stroke="#ffffff" stroke-width="1"/><circle cx="262.14" cy="44.21" r="4" fill="#d97706" stroke="#ffffff" stroke-width="1"/><circle cx="215.71" cy="96.32" r="4" fill="#2563eb" stroke="#ffffff" stroke-width="1"/><text x="161.29" y="132.95" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="254.14" y="42.21" text-anchor="end" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><path d="M169.29 207 v6" stroke="#0f172a" stroke-width="1.2"/><text x="169.29" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><path d="M215.71 207 v6" stroke="#0f172a" stroke-width="1.2"/><text x="215.71" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><path d="M262.14 207 v6" stroke="#0f172a" stroke-width="1.2"/><text x="262.14" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><path d="M27 138.95 h6" stroke="#0f172a" stroke-width="1.2"/><text x="23" y="142.95" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text></svg>
:::

La pente de (AM) est le taux d'accroissement : en faisant passer M de l'abscisse 5 à 4, cette pente se rapproche de x'(3).

::: exemple Le chariot, puis la fonction x ↦ 1/x

1. x(3) = 15 et x(3 + h) = h² + 8h + 15, en développant (3 + h)².
2. Pour h ≠ 0, le taux vaut (h² + 8h)/h = h + 8 : on simplifie avant de passer à la limite.
3. La limite en 0 vaut 8 : x'(3) = 8, la **vitesse instantanée** est 8 m/s.
4. Pour f(x) = 1/x en 2, le taux vaut −1/(2(2 + h)) : sa limite donne f'(2) = −1/4.

:::

::: piege
**Erreur : prendre le taux calculé avec h = 1 pour le nombre dérivé.** Elle tente parce que h = 1 donne tout de suite un nombre, ici 9 m/s. C'est une vitesse moyenne entre 3 s et 4 s. L'instant 3 s demande la limite, qui vaut 8 m/s.
:::

Cas limite : remplacer h par 0 dans le quotient de départ donne 0/0. On simplifie d'abord.

::: verifie À toi : par la définition
f(x) = 3x² − x. Que vaut f'(1) ?

---

f(1 + h) − f(1) = 3h² + 5h. Pour h ≠ 0, le taux vaut 3h + 5, qui tend vers 5 : f'(1) = 5.
:::

::: retenir
f'(x₀) est la limite, finie, du taux d'accroissement en x₀.
:::

## 📏 Tangente et approximation affine

Dans un montage, une grandeur vaut f(x) = 1/x. On connaît f(2) = 0,5 et il faut vite f(2,02), sans calculatrice.
Une droite bien choisie peut-elle remplacer la courbe près de 2 ?

::: propriete
Si f est dérivable en x₀, sa courbe admet au point d'abscisse x₀ une **tangente** de coefficient directeur f'(x₀) :
$$ y = f'(x₀)(x − x₀) + f(x₀) $$
Le réel f(x₀) + h f'(x₀) est l'**approximation affine** de f(x₀ + h) : une valeur approchée pour h proche de 0.
:::

::: figure Près de A, la tangente orange se confond presque avec la courbe verte
<svg viewBox="0 0 320 230"><title>La courbe y = 1/x et sa tangente au point A(2 ; 0,5)</title><path d="M22 200 H304 M30 208 V16" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M310 200 l-8 -4 l0 8 z M30 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="307" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="39" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M134 200 V146.88 H30" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="63.28,33.98 65.98,46.46 68.69,57.19 71.39,66.52 74.1,74.71 76.8,81.94 79.5,88.39 82.21,94.17 84.91,99.38 87.62,104.11 90.32,108.41 93.02,112.33 95.73,115.94 98.43,119.26 101.14,122.33 103.84,125.18 106.54,127.82 109.25,130.28 111.95,132.58 114.66,134.74 117.36,136.76 120.06,138.65 122.77,140.44 125.47,142.13 128.18,143.72 130.88,145.23 133.58,146.66 136.29,148.02 138.99,149.31 141.7,150.54 144.4,151.7 147.1,152.82 149.81,153.88 152.51,154.9 155.22,155.88 157.92,156.81 160.62,157.7 163.33,158.56 166.03,159.38 168.74,160.18 171.44,160.94 174.14,161.67 176.85,162.38 179.55,163.06 182.26,163.71 184.96,164.35 187.66,164.96 190.37,165.55 193.07,166.12 195.78,166.67 198.48,167.21 201.18,167.72 203.89,168.23 206.59,168.71 209.3,169.19 212,169.64 214.7,170.09 217.41,170.52 220.11,170.94 222.82,171.35 225.52,171.74 228.22,172.13 230.93,172.5 233.63,172.87 236.34,173.22 239.04,173.57 241.74,173.91 244.45,174.24 247.15,174.56 249.86,174.87 252.56,175.18 255.26,175.47 257.97,175.76 260.67,176.05 263.38,176.33 266.08,176.6 268.78,176.86 271.49,177.12 274.19,177.37 276.9,177.62 279.6,177.86" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M30 93.75 L238 200" fill="none" stroke="#d97706" stroke-width="2.4"/><circle cx="134" cy="146.88" r="4" fill="#0f172a" stroke="#ffffff" stroke-width="1"/><circle cx="238" cy="200" r="4" fill="#d97706" stroke="#ffffff" stroke-width="1"/><text x="140" y="137.88" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><path d="M134 197 v6" stroke="#0f172a" stroke-width="1.2"/><text x="134" y="215" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M238 197 v6" stroke="#0f172a" stroke-width="1.2"/><text x="238" y="215" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><path d="M27 93.75 h6" stroke="#0f172a" stroke-width="1.2"/><text x="23" y="97.75" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><path d="M27 146.88 h6" stroke="#0f172a" stroke-width="1.2"/><text x="23" y="150.88" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text><text x="88.8" y="81.94" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1/x</text></svg>
:::

La tangente en A(2 ; 0,5) descend d'un quart d'unité par unité d'abscisse : sa pente est f'(2) = −1/4.

::: exemple La tangente en 2, puis la valeur de 1/2,02

1. f(2) = 1/2 et f'(2) = −1/4, calculés plus haut.
2. La tangente : y = −(x − 2)/4 + 1/2, soit y = −x/4 + 1.
3. 2,02 = 2 + 0,02 : 1/2,02 est proche de 0,5 + 0,02 × (−0,25) = 0,495.
4. La variation f(2 + h) − f(2) est proche de h f'(2), ici −0,005 : f baisse un peu.

:::

::: exemple Retrouver le point de tangence

1. Pour a ≠ 0, f'(a) = −1/a² : la tangente en a est y = −x/a² + 2/a.
2. On veut qu'elle passe par (4 ; 0) : −4/a² + 2/a = 0.
3. En multipliant par a² : −4 + 2a = 0, donc a = 2.
4. Pour une tangente **parallèle** à y = mx + p, on résout de même f'(a) = m.

:::

::: piege
**Erreur : lire f(x₀) comme l'ordonnée à l'origine de la tangente.** Elle tente parce que y = mx + p affiche p. Or p = 1 est la hauteur en x = 0 ; f(2) se lit en remplaçant x par 2 : −2/4 + 1 = 0,5.
:::

Cas limite : si f'(x₀) = 0, la tangente est horizontale, d'équation y = f(x₀).

::: verifie À toi : une tangente
g(x) = x² + 1. On admet g'(−1) = −2. Écris la tangente au point d'abscisse −1.

---

g(−1) = 2, donc y = −2(x + 1) + 2, soit y = −2x.
:::

::: retenir
Tangente : pente f'(x₀), et elle passe par (x₀ ; f(x₀)).
:::

## ↔️ Dérivabilité à gauche et à droite

Le profil d'une pièce est b(x) = x²/4 pour x ≤ 2, puis b(x) = 3 − x pour x > 2.
Au raccord, l'outil peut-il suivre une direction unique ?

::: definition
f est **dérivable à droite en x₀** si [f(x) − f(x₀)]/(x − x₀) a une limite finie quand x → x₀⁺ ; on la note f'_d(x₀). De même à gauche, avec x → x₀⁻ : f'_g(x₀).
:::

::: propriete
f est dérivable en x₀ si et seulement si elle est dérivable à droite et à gauche en x₀ avec f'_d(x₀) = f'_g(x₀). Si ces deux nombres diffèrent, le point d'abscisse x₀ est un **point anguleux**, avec deux **demi-tangentes**.
:::

::: figure En A, la demi-tangente orange (à gauche) et la bleue (à droite) n'ont pas la même pente
<svg viewBox="0 0 320 210"><title>Le point A(2 ; 1) où la courbe de b change brusquement de direction</title><path d="M20 149 H304 M80.8 190 V16" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M310 149 l-8 -4 l0 8 z M80.8 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="307" y="141" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="89.8" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M186.4 149 V94 H80.8" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="38.56,140.2 40.41,140.95 42.26,141.67 44.1,142.36 45.95,143.01 47.8,143.63 49.65,144.21 51.5,144.76 53.34,145.28 55.19,145.77 57.04,146.22 58.89,146.63 60.74,147.01 62.58,147.36 64.43,147.68 66.28,147.96 68.13,148.21 69.98,148.42 71.82,148.6 73.67,148.75 75.52,148.86 77.37,148.94 79.22,148.99 81.06,149 82.91,148.98 84.76,148.92 86.61,148.83 88.46,148.71 90.3,148.55 92.15,148.36 94,148.14 95.85,147.88 97.7,147.59 99.54,147.27 101.39,146.91 103.24,146.52 105.09,146.09 106.94,145.63 108.78,145.14 110.63,144.61 112.48,144.05 114.33,143.46 116.18,142.83 118.02,142.17 119.87,141.47 121.72,140.74 123.57,139.98 125.42,139.18 127.26,138.35 129.11,137.49 130.96,136.59 132.81,135.66 134.66,134.69 136.5,133.7 138.35,132.66 140.2,131.6 142.05,130.5 143.9,129.36 145.74,128.2 147.59,127 149.44,125.76 151.29,124.49 153.14,123.19 154.98,121.86 156.83,120.49 158.68,119.09 160.53,117.65 162.38,116.18 164.22,114.67 166.07,113.14 167.92,111.57 169.77,109.96 171.62,108.32 173.46,106.65 175.31,104.94 177.16,103.2 179.01,101.43 180.86,99.62 182.7,97.78 184.55,95.91 186.4,94" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="186.4,94 187.39,95.03 188.38,96.06 189.37,97.09 190.36,98.13 191.35,99.16 192.34,100.19 193.33,101.22 194.32,102.25 195.31,103.28 196.3,104.31 197.29,105.34 198.28,106.38 199.27,107.41 200.26,108.44 201.25,109.47 202.24,110.5 203.23,111.53 204.22,112.56 205.21,113.59 206.2,114.62 207.19,115.66 208.18,116.69 209.17,117.72 210.16,118.75 211.15,119.78 212.14,120.81 213.13,121.84 214.12,122.88 215.11,123.91 216.1,124.94 217.09,125.97 218.08,127 219.07,128.03 220.06,129.06 221.05,130.09 222.04,131.12 223.03,132.16 224.02,133.19 225.01,134.22 226,135.25 226.99,136.28 227.98,137.31 228.97,138.34 229.96,139.38 230.95,140.41 231.94,141.44 232.93,142.47 233.92,143.5 234.91,144.53 235.9,145.56 236.89,146.59 237.88,147.62 238.87,148.66 239.86,149.69 240.85,150.72 241.84,151.75 242.83,152.78 243.82,153.81 244.81,154.84 245.8,155.88 246.79,156.91 247.78,157.94 248.77,158.97 249.76,160 250.75,161.03 251.74,162.06 252.73,163.09 253.72,164.12 254.71,165.16 255.7,166.19 256.69,167.22 257.68,168.25 258.67,169.28 259.66,170.31 260.65,171.34 261.64,172.38 262.63,173.41 263.62,174.44 264.61,175.47 265.6,176.5" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M186.4 94 L133.6 149" fill="none" stroke="#d97706" stroke-width="2.4"/><path d="M133.6 149 L136.81 140.59 L141.87 145.45 Z" fill="#d97706"/><path d="M186.4 94 L239.2 149" fill="none" stroke="#2563eb" stroke-width="2.4"/><path d="M239.2 149 L230.93 145.45 L235.99 140.59 Z" fill="#2563eb"/><circle cx="186.4" cy="94" r="4" fill="#0f172a" stroke="#ffffff" stroke-width="1"/><text x="198.4" y="92" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><path d="M186.4 146 v6" stroke="#0f172a" stroke-width="1.2"/><text x="186.4" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M77.8 94 h6" stroke="#0f172a" stroke-width="1.2"/><text x="73.8" y="98" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text></svg>
:::

À gauche de A, la pente vaut 1 ; à droite, elle vaut −1.

::: exemple Le profil, puis une valeur absolue

1. b(2) = 1, donné par x²/4.
2. Pour x < 2 : le taux vaut (x + 2)/4, qui tend vers 1 = b'_g(2).
3. Pour x > 2 : le taux vaut (2 − x)/(x − 2) = −1 = b'_d(2).
4. 1 ≠ −1 : b n'est pas dérivable en 2, et A(2 ; 1) est anguleux.
5. Une valeur absolue ne crée pas toujours un angle : pour x ↦ x|x|, le taux en 0 vaut |x|, qui tend vers 0 des deux côtés.

:::

::: piege
**Erreur : calculer un seul côté et annoncer f'(x₀).** Elle tente parce que ce côté donne un nombre fini. Pour le profil, la gauche donne 1 et la droite −1 : il faut les deux.
:::

::: methode
1. Calculer f(x₀) avec le morceau qui contient x₀.
2. Calculer le taux et sa limite de chaque côté.
3. Comparer les deux nombres.
:::

::: verifie À toi : un raccord
k(x) = 2x − 1 si x ≤ 1, et k(x) = x² si x > 1. k est-elle dérivable en 1 ?

---

k(1) = 1. À gauche, le taux vaut 2. À droite, (x² − 1)/(x − 1) = x + 1 tend vers 2. Les deux côtés concordent : k'(1) = 2.
:::

::: retenir
Dérivable en x₀ : deux côtés dérivables, avec le même nombre.
:::

## 🔗 Continuité, et demi-tangente verticale

Le profil précédent se trace sans lever le crayon, et pourtant il n'est pas dérivable en 2.
Quel lien y a-t-il entre continue et dérivable ?

::: propriete
Si f est dérivable en x₀, alors f est continue en x₀. Par conséquent, si f n'est **pas** continue en x₀, elle n'est pas dérivable en x₀.
La réciproque est fausse.
:::

::: propriete
Soit f continue à droite en x₀. Si le taux d'accroissement tend vers +∞ ou −∞ à droite en x₀, la courbe admet au point d'abscisse x₀ une **demi-tangente verticale** (de même à gauche).
:::

::: figure La courbe de g part à la verticale : le taux d'accroissement grandit sans borne
<svg viewBox="0 0 320 200"><title>La courbe de g(x) = √(x − 2) part du point (2 ; 0) à la verticale</title><path d="M20 152.8 H304 M45.6 180 V16" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M310 152.8 l-8 -4 l0 8 z M45.6 10 l-4 8 l8 0 z" fill="#0f172a"/><text x="307" y="144.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="54.6" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="116,152.8 116.35,148 116.7,146.01 117.06,144.49 117.41,143.2 117.76,142.07 118.11,141.04 118.46,140.1 118.82,139.22 119.17,138.4 119.52,137.62 119.87,136.88 120.22,136.17 120.58,135.49 120.93,134.84 121.28,134.21 121.63,133.6 121.98,133.01 122.34,132.44 122.69,131.88 123.04,131.33 123.39,130.8 123.74,130.29 124.1,129.78 124.45,129.28 124.8,128.8 125.15,128.32 125.5,127.86 125.86,127.4 126.21,126.95 126.56,126.51 126.91,126.07 127.26,125.65 127.62,125.23 127.97,124.81 128.32,124.4 128.67,124 129.02,123.6 129.38,123.21 129.73,122.82 130.08,122.44 130.43,122.07 130.78,121.69 131.14,121.32 131.49,120.96 131.84,120.6 132.19,120.24 132.54,119.89 132.9,119.54 133.25,119.2 133.6,118.86 133.95,118.52 134.3,118.19 134.66,117.86 135.01,117.53 135.36,117.2 135.71,116.88 136.06,116.56 136.42,116.24 136.77,115.93 137.12,115.62" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polyline points="137.12,115.62 138.84,114.14 140.55,112.71 142.27,111.33 143.98,110 145.7,108.71 147.42,107.45 149.13,106.23 150.85,105.04 152.56,103.88 154.28,102.74 156,101.63 157.71,100.55 159.43,99.48 161.14,98.44 162.86,97.42 164.58,96.41 166.29,95.43 168.01,94.45 169.72,93.5 171.44,92.56 173.16,91.64 174.87,90.72 176.59,89.83 178.3,88.94 180.02,88.07 181.74,87.2 183.45,86.35 185.17,85.51 186.88,84.68 188.6,83.87 190.32,83.06 192.03,82.25 193.75,81.46 195.46,80.68 197.18,79.91 198.9,79.14 200.61,78.38 202.33,77.63 204.04,76.89 205.76,76.15 207.48,75.42 209.19,74.7 210.91,73.98 212.62,73.27 214.34,72.57 216.06,71.87 217.77,71.18 219.49,70.5 221.2,69.82 222.92,69.14 224.64,68.47 226.35,67.81 228.07,67.15 229.78,66.5 231.5,65.85 233.22,65.21 234.93,64.57 236.65,63.94 238.36,63.31 240.08,62.68 241.8,62.06 243.51,61.44 245.23,60.83 246.94,60.22 248.66,59.62 250.38,59.02 252.09,58.42 253.81,57.83 255.52,57.24 257.24,56.65 258.96,56.07 260.67,55.49 262.39,54.91 264.1,54.34 265.82,53.77 267.54,53.21 269.25,52.64 270.97,52.09 272.68,51.53 274.4,50.98" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M116 152.8 L116 76" fill="none" stroke="#d97706" stroke-width="2.4"/><path d="M116 76 L119.5 84.29 L112.5 84.29 Z" fill="#d97706"/><circle cx="116" cy="152.8" r="4" fill="#0f172a" stroke="#ffffff" stroke-width="1"/><path d="M116 149.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="116" y="167.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M256.8 149.8 v6" stroke="#0f172a" stroke-width="1.2"/><text x="256.8" y="167.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><path d="M42.6 56.8 h6" stroke="#0f172a" stroke-width="1.2"/><text x="38.6" y="60.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><path d="M256.8 152.8 V56.8 H45.6" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/></svg>
:::

La flèche orange est la demi-tangente verticale au point (2 ; 0).

::: exemple La racine g(x) = √(x − 2) en 2

1. g(2) = 0 et g est définie sur [2, +∞[ : seul le côté droit existe.
2. Pour x > 2, le taux vaut √(x − 2)/(x − 2) = 1/√(x − 2).
3. Il tend vers +∞ : g n'est pas dérivable à droite en 2.
4. La courbe a une demi-tangente verticale, alors que g est continue en 2.

:::

::: piege
**Erreur : « f est continue, donc dérivable ».** Elle tente parce que les fonctions usuelles sont souvent les deux à la fois. Le profil anguleux et la racine en 2 sont continus sans être dérivables.
:::

Cas limite : une limite infinie n'est pas un nombre dérivé. Il n'y a alors pas de f'(x₀).

::: verifie À toi : de l'autre côté
q(x) = √(3 − x) sur ]−∞, 3]. Que se passe-t-il au point d'abscisse 3 ?

---

Pour x < 3, le taux vaut √(3 − x)/(x − 3) = −1/√(3 − x). Il tend vers −∞ : la courbe a une demi-tangente verticale à gauche, et q n'est pas dérivable à gauche en 3.
:::

::: retenir
Dérivable ⇒ continue ; continue n'entraîne pas dérivable.
:::

## 📈 Fonction dérivée sur un intervalle

Pour le chariot, on voudrait la vitesse à 1 s, 2 s, 5 s, sans refaire une limite à chaque fois.
Peut-on obtenir une seule formule, valable à tout instant ?

::: definition
f est **dérivable sur un intervalle ouvert I** si f'(x₀) existe pour tout x₀ de I. La fonction x ↦ f'(x) est la **fonction dérivée** f'.
f est dérivable sur [a, b], avec a < b, si elle l'est sur ]a, b[, à droite en a et à gauche en b ; sur [a, +∞[, si elle l'est sur ]a, +∞[ et à droite en a.
:::

| f(x) | dérivable sur | f'(x) |
| --- | --- | --- |
| c (constante) | ℝ | 0 |
| x | ℝ | 1 |
| xⁿ, n entier ≥ 2 | ℝ | n xⁿ⁻¹ |
| 1/x | ℝ* | −1/x² |
| √x | ]0, +∞[ | 1/(2√x) |
| sin x | ℝ | cos x |
| cos x | ℝ | −sin x |

::: exemple D'une limite à une formule

1. Pour f(x) = x² en a, le taux vaut [(a + h)² − a²]/h = 2a + h.
2. Il tend vers 2a : f est dérivable sur ℝ et f'(x) = 2x.
3. Une seule formule donne f'(1) = 2 et f'(5) = 10.
4. Avec le tableau, pour c(x) = cos x : c'(π/6) = −sin(π/6) = −1/2.

:::

::: piege
**Erreur : croire √x dérivable sur [0, +∞[ parce qu'elle y est définie.** En 0, le taux 1/√x tend vers +∞ : la courbe a une demi-tangente verticale. √x n'est dérivable que sur ]0, +∞[.
:::

Cas limite : l'ensemble de dérivabilité peut donc être plus petit que l'ensemble de définition.

::: verifie À toi : lis le tableau
f(x) = x⁴. Que vaut f'(−1) ?

---

f'(x) = 4x³, donc f'(−1) = 4 × (−1) = −4.
:::

::: retenir
f' donne le nombre dérivé en chaque point où f est dérivable.
:::

## ➕ Somme, produit, puissance

La puissance électrique p(t) = u(t) × i(t) est le produit d'une tension par une intensité, toutes deux variables.
Faut-il repasser par la limite pour dériver ce produit, une somme ou une puissance ?

::: propriete
Soit f et g dérivables sur un même intervalle I, a un réel et n un entier ≥ 2.
- (f + g)' = f' + g' et (a f)' = a f'.
- (f g)' = f' g + f g'.
- (fⁿ)' = n f' fⁿ⁻¹.

Toute fonction **polynôme** est dérivable sur ℝ.
:::

::: exemple Trois formules en action

1. a(x) = −x³ + 4x² − 7x + 1 : terme à terme, a'(x) = −3x² + 8x − 7.
2. b(x) = (x² + 1) sin x : b'(x) = 2x sin x + (x² + 1) cos x.
3. c(x) = (x² + 3x)⁵ : avec u(x) = x² + 3x, on a u'(x) = 2x + 3.
4. c'(x) = 5 (2x + 3)(x² + 3x)⁴.

:::

::: piege
**Erreur : écrire (f g)' = f' g'.** Elle tente parce que la somme se dérive terme à terme. Pour x × x = x², ce calcul donnerait 1 au lieu de 2x. La formule a deux termes.
:::

::: methode
1. Reconnaître la forme : somme, produit ou puissance.
2. Noter les fonctions de base et leurs dérivées.
3. Appliquer la formule, puis réduire.
:::

Cas limite : une constante ajoutée disparaît, une constante qui multiplie reste.

::: verifie À toi : un produit
f(x) = x³ cos x. Calcule f'(x).

---

Avec (x³)' = 3x² et (cos x)' = −sin x : f'(x) = 3x² cos x − x³ sin x.
:::

::: retenir
Somme : terme à terme. Produit : f' g + f g'.
:::

## ➗ Inverse et quotient

Dans un circuit, la tension aux bornes d'une résistance r est U(r) = 12r/(r + 6), en volts.
À quelle vitesse U varie-t-elle quand r change ?

::: propriete
Soit f et g dérivables sur I, avec g(x) ≠ 0 sur I.
$$ (1/g)' = −g'/g² $$
$$ (f/g)' = (f' g − g' f)/g² $$
Toute fonction **rationnelle** est dérivable sur son domaine de définition.
:::

::: exemple Un inverse, puis la tension U

1. v(x) = 1/(x² + x + 1) : le dénominateur ne s'annule jamais (Δ = −3).
2. v'(x) = −(2x + 1)/(x² + x + 1)².
3. Pour U : f(r) = 12r, g(r) = r + 6, avec f'(r) = 12 et g'(r) = 1.
4. U'(r) = [12(r + 6) − 12r]/(r + 6)² = 72/(r + 6)².

:::

::: piege
**Erreur : inverser l'ordre au numérateur du quotient.** g' f − f' g donne l'opposé du bon résultat. On commence par la dérivée du numérateur : f' g, puis on retranche g' f.
:::

Cas limite : un quotient à numérateur constant se traite comme un inverse multiplié par ce nombre.

::: verifie À toi : un quotient
q(x) = (x + 4)/(x − 2). Calcule q'(x) pour x ≠ 2.

---

q'(x) = [1 × (x − 2) − 1 × (x + 4)]/(x − 2)² = −6/(x − 2)².
:::

::: retenir
Quotient : (f' g − g' f)/g², là où g ne s'annule pas.
:::

## 🔁 f(ax + b) et dérivée seconde

Une tension alternative s'écrit u(t) = 10 sin(100πt). Le courant d'un condensateur dépend de sa dérivée u'(t).
Comment dériver quand la variable est remplacée par ax + b ?

::: propriete
Soit f dérivable sur I, et J un intervalle tel que ax + b ∈ I pour tout x de J. Alors g(x) = f(ax + b) est dérivable sur J et g'(x) = a f'(ax + b).
En particulier : sin(ax + b) donne a cos(ax + b) ; cos(ax + b) donne −a sin(ax + b) ; √(ax + b), avec a ≠ 0 et ax + b > 0, donne a/(2√(ax + b)).
:::

::: definition
Si f' est elle-même dérivable sur I, sa dérivée est la **dérivée seconde** de f, notée f''. On dit que f est deux fois dérivable sur I.
:::

::: exemple Le signal, une racine, puis f''

1. u(t) = 10 sin(100πt) : u'(t) = 10 × 100π cos(100πt) = 1000π cos(100πt).
2. r(x) = √(3x + 4) sur ]−4/3, +∞[ : r'(x) = 3/(2√(3x + 4)).
3. s(x) = x³ − 2x² + 5x : s'(x) = 3x² − 4x + 5, puis s''(x) = 6x − 4.
4. w(x) = sin 2x : w'(x) = 2 cos 2x, puis w''(x) = −4 sin 2x.

:::

::: piege
**Erreur : oublier le facteur a.** Pour sin(100πt), écrire cos(100πt) tente parce que la forme ressemble au tableau. Le facteur 100π manque : le résultat est environ 314 fois trop petit.
:::

Cas limite : cette règle ne concerne que ax + b. Une expression comme sin(x²) n'entre pas dans ce cas.

::: verifie À toi : deux fois de suite
m(x) = (2x + 1)⁴, qui est de la forme f(ax + b). Calcule m'(x) puis m''(x).

---

m'(x) = 2 × 4(2x + 1)³ = 8(2x + 1)³. En dérivant encore : m''(x) = 2 × 24(2x + 1)² = 48(2x + 1)².
:::

::: retenir
(f(ax + b))' = a f'(ax + b) ; f'' est la dérivée de f'.
:::

> 🏆 Tu sais mesurer une pente en un point et dériver les formules du programme. Prochaine étape : étudier une fonction grâce à sa dérivée.
