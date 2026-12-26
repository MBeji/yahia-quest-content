# 📈 Fonctions — lire, comparer, dompter les courbes

> 💡 «Une formule se calcule, une courbe se regarde : savoir passer de l'une à l'autre, c'est tenir la fonction.»

## 🧭 Fonction, ensemble de définition, courbe

Un rectangle a une aire de 12 m². Si l'un de ses côtés mesure x mètres, l'autre mesure 12/x mètres.
Quelles valeurs de x ont un sens, et comment voir d'un coup toutes les réponses ?

::: definition
Soit D une partie de IR. Une **fonction** (numérique à variable réelle) f de D vers IR est un procédé qui, à tout réel x de D, fait correspondre **au plus un** réel noté f(x). L'**ensemble de définition** de f est l'ensemble des réels x pour lesquels f(x) existe.

Dans un repère, la **courbe représentative** (C) de f est l'ensemble des points M(x ; f(x)) : M(x ; y) ∈ (C) signifie x ∈ D et y = f(x).

:::

::: figure 3 a une image par f, mais deux antécédents : la droite y = 3 coupe (C) deux fois
<svg viewBox="0 0 300 220"><title>Courbe d&#x27;une fonction : images et antécédents</title><line x1="16" y1="141.3" x2="284" y2="141.3" stroke="#0f172a" stroke-width="1.6"/><line x1="116.5" y1="204" x2="116.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,141.3 277,137.8 277,144.8" fill="#0f172a"/><polygon points="116.5,16 113,23 120,23" fill="#0f172a"/><line x1="16" y1="138.3" x2="16" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="49.5" y1="138.3" x2="49.5" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="49.5" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="83" y1="138.3" x2="83" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="83" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="150" y1="138.3" x2="150" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="183.5" y1="138.3" x2="183.5" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="183.5" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="217" y1="138.3" x2="217" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="217" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="250.5" y1="138.3" x2="250.5" y2="144.3" stroke="#0f172a" stroke-width="1.3"/><text x="250.5" y="155.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="113.5" y1="204" x2="119.5" y2="204" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="208" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="113.5" y1="172.7" x2="119.5" y2="172.7" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="176.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="113.5" y1="110" x2="119.5" y2="110" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="113.5" y1="78.7" x2="119.5" y2="78.7" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="82.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="113.5" y1="47.3" x2="119.5" y2="47.3" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="51.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="134.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="124.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="49.5,47.3 52.9,56.6 56.2,65.5 59.6,74.1 62.9,82.4 66.2,90.4 69.6,98.1 72.9,105.5 76.3,112.5 79.7,119.2 83,125.7 86.4,131.8 89.7,137.6 93,143.1 96.4,148.2 99.8,153.1 103.1,157.6 106.5,161.9 109.8,165.8 113.1,169.4 116.5,172.7 119.9,175.6 123.2,178.3 126.5,180.7 129.9,182.7 133.2,184.4 136.6,185.8 139.9,186.9 143.3,187.7 146.7,188.2 150,188.3 153.3,188.2 156.7,187.7 160,186.9 163.4,185.8 166.8,184.4 170.1,182.7 173.5,180.7 176.8,178.3 180.2,175.6 183.5,172.7 186.8,169.4 190.2,165.8 193.5,161.9 196.9,157.6 200.2,153.1 203.6,148.2 207,143.1 210.3,137.6 213.7,131.8 217,125.7 220.3,119.2 223.7,112.5 227,105.5 230.4,98.1 233.8,90.4 237.1,82.4 240.5,74.1 243.8,65.5 247.2,56.6 250.5,47.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,47.3 17.3,47.3 18.7,47.3 20,47.3 21.4,47.3 22.7,47.3 24,47.3 25.4,47.3 26.7,47.3 28.1,47.3 29.4,47.3 30.7,47.3 32.1,47.3 33.4,47.3 34.8,47.3 36.1,47.3 37.4,47.3 38.8,47.3 40.1,47.3 41.5,47.3 42.8,47.3 44.1,47.3 45.5,47.3 46.8,47.3 48.2,47.3 49.5,47.3 50.8,47.3 52.2,47.3 53.5,47.3 54.9,47.3 56.2,47.3 57.5,47.3 58.9,47.3 60.2,47.3 61.6,47.3 62.9,47.3 64.2,47.3 65.6,47.3 66.9,47.3 68.3,47.3 69.6,47.3 70.9,47.3 72.3,47.3 73.6,47.3 75,47.3 76.3,47.3 77.6,47.3 79,47.3 80.3,47.3 81.7,47.3 83,47.3 84.3,47.3 85.7,47.3 87,47.3 88.4,47.3 89.7,47.3 91,47.3 92.4,47.3 93.7,47.3 95.1,47.3 96.4,47.3 97.7,47.3 99.1,47.3 100.4,47.3 101.8,47.3 103.1,47.3 104.4,47.3 105.8,47.3 107.1,47.3 108.5,47.3 109.8,47.3 111.1,47.3 112.5,47.3 113.8,47.3 115.2,47.3 116.5,47.3 117.8,47.3 119.2,47.3 120.5,47.3 121.9,47.3 123.2,47.3 124.5,47.3 125.9,47.3 127.2,47.3 128.6,47.3 129.9,47.3 131.2,47.3 132.6,47.3 133.9,47.3 135.3,47.3 136.6,47.3 137.9,47.3 139.3,47.3 140.6,47.3 142,47.3 143.3,47.3 144.6,47.3 146,47.3 147.3,47.3 148.7,47.3 150,47.3 151.3,47.3 152.7,47.3 154,47.3 155.4,47.3 156.7,47.3 158,47.3 159.4,47.3 160.7,47.3 162.1,47.3 163.4,47.3 164.7,47.3 166.1,47.3 167.4,47.3 168.8,47.3 170.1,47.3 171.4,47.3 172.8,47.3 174.1,47.3 175.5,47.3 176.8,47.3 178.1,47.3 179.5,47.3 180.8,47.3 182.2,47.3 183.5,47.3 184.8,47.3 186.2,47.3 187.5,47.3 188.9,47.3 190.2,47.3 191.5,47.3 192.9,47.3 194.2,47.3 195.6,47.3 196.9,47.3 198.2,47.3 199.6,47.3 200.9,47.3 202.3,47.3 203.6,47.3 204.9,47.3 206.3,47.3 207.6,47.3 209,47.3 210.3,47.3 211.6,47.3 213,47.3 214.3,47.3 215.7,47.3 217,47.3 218.3,47.3 219.7,47.3 221,47.3 222.4,47.3 223.7,47.3 225,47.3 226.4,47.3 227.7,47.3 229.1,47.3 230.4,47.3 231.7,47.3 233.1,47.3 234.4,47.3 235.8,47.3 237.1,47.3 238.4,47.3 239.8,47.3 241.1,47.3 242.5,47.3 243.8,47.3 245.1,47.3 246.5,47.3 247.8,47.3 249.2,47.3 250.5,47.3 251.8,47.3 253.2,47.3 254.5,47.3 255.9,47.3 257.2,47.3 258.5,47.3 259.9,47.3 261.2,47.3 262.6,47.3 263.9,47.3 265.2,47.3 266.6,47.3 267.9,47.3 269.3,47.3 270.6,47.3 271.9,47.3 273.3,47.3 274.6,47.3 276,47.3 277.3,47.3 278.6,47.3 280,47.3 281.3,47.3 282.7,47.3 284,47.3" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><line x1="49.5" y1="141.3" x2="49.5" y2="47.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="49.5" cy="47.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="250.5" y1="141.3" x2="250.5" y2="47.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="250.5" cy="47.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="183.5" y="40.3" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 3</text><text x="231" y="133.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text></svg>
:::

Sur cette courbe de f(x) = x²/2 − x − 1, l'**image** de 4 est 3 : on part de 4 sur l'axe des abscisses. Les **antécédents** de 3 sont −2 et 4 : on part de 3 sur l'axe des ordonnées.

::: exemple Ensemble de définition de f(x) = √(6 − x)/(x − 2)

1. La racine exige 6 − x ≥ 0, donc x ≤ 6 : on ne prend pas la racine d'un nombre négatif.
2. Le dénominateur exige x − 2 ≠ 0, donc x ≠ 2 : on ne divise pas par 0.
3. Les deux conditions en même temps donnent D = ]−∞ ; 2[ ∪ ]2 ; 6].

:::

::: piege Échanger image et antécédent
**Erreur : répondre « 3 » quand on demande un antécédent de 3.** La tentation vient de ce que les deux mots parlent du même couple. L'antécédent est le x (axe des abscisses), l'image est le f(x) (axe des ordonnées).
:::

::: methode
Pour un ensemble de définition : écrire une condition par dénominateur (≠ 0) et par racine (contenu ≥ 0), puis les réunir. Sans dénominateur ni racine (un polynôme, par exemple), D = IR.
:::

::: verifie
Une courbe coupe une droite parallèle à l'axe des ordonnées en deux points. Peut-elle représenter une fonction ?

---

Non : ces deux points ont la même abscisse x et deux ordonnées différentes, alors qu'une fonction donne au plus un réel f(x).
:::

::: retenir
Image : de x vers f(x). Antécédent : de y vers les x qui le donnent.
:::

## 📊 Sens de variation et taux de variation

La température d'un four monte, puis baisse, puis remonte.
Comment dire précisément « elle monte » sans essayer tous les instants ?

::: definition
Soit f définie sur D. Elle est **croissante** sur D si, pour tous x₁ ≤ x₂ de D, f(x₁) ≤ f(x₂) ; **décroissante** si f(x₁) ≥ f(x₂). Elle est **strictement** croissante (ou décroissante) si x₁ < x₂ donne f(x₁) < f(x₂) (ou f(x₁) > f(x₂)). Elle est **monotone** si elle est croissante ou décroissante.

Pour x₁ ≠ x₂ dans D, le **taux de variation** de f entre x₁ et x₂ est T = (f(x₂) − f(x₁))/(x₂ − x₁).

:::

::: figure La courbe monte, descend entre −1 et 1, puis remonte
<svg viewBox="0 0 300 210"><title>Courbe qui monte, descend puis remonte</title><line x1="16" y1="105" x2="284" y2="105" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="194" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,105 277,101.5 277,108.5" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="16" y1="102" x2="16" y2="108" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="60.7" y1="102" x2="60.7" y2="108" stroke="#0f172a" stroke-width="1.3"/><text x="60.7" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="105.3" y1="102" x2="105.3" y2="108" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="194.7" y1="102" x2="194.7" y2="108" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="239.3" y1="102" x2="239.3" y2="108" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="147" y1="194" x2="153" y2="194" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="147" y1="149.5" x2="153" y2="149.5" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="153.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="60.5" x2="153" y2="60.5" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="64.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="280" y="98" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="44.9,193.6 45.9,188.9 47,184.4 48,180 49.1,175.7 50.1,171.4 51.1,167.3 52.2,163.3 53.2,159.5 54.3,155.7 55.3,152 56.3,148.4 57.4,144.9 58.4,141.6 59.5,138.3 60.5,135.1 61.6,132 62.6,129 63.6,126.2 64.7,123.4 65.7,120.7 66.8,118 67.8,115.5 68.9,113.1 69.9,110.7 70.9,108.5 72,106.3 73,104.2 74.1,102.2 75.1,100.3 76.2,98.5 77.2,96.7 78.2,95 79.3,93.4 80.3,91.9 81.4,90.4 82.4,89.1 83.4,87.8 84.5,86.5 85.5,85.4 86.6,84.3 87.6,83.3 88.7,82.3 89.7,81.4 90.7,80.6 91.8,79.8 92.8,79.1 93.9,78.5 94.9,77.9 96,77.4 97,77 98,76.6 99.1,76.2 100.1,76 101.2,75.7 102.2,75.6 103.2,75.4 104.3,75.4 105.3,75.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="105.3,75.3 106.8,75.4 108.3,75.5 109.8,75.8 111.3,76.1 112.8,76.5 114.3,77 115.8,77.6 117.2,78.2 118.7,78.9 120.2,79.7 121.7,80.6 123.2,81.5 124.7,82.5 126.2,83.5 127.7,84.6 129.2,85.7 130.6,86.9 132.1,88.1 133.6,89.4 135.1,90.7 136.6,92.1 138.1,93.4 139.6,94.8 141.1,96.2 142.6,97.7 144,99.1 145.5,100.6 147,102 148.5,103.5 150,105 151.5,106.5 153,108 154.5,109.4 156,110.9 157.4,112.3 158.9,113.8 160.4,115.2 161.9,116.6 163.4,117.9 164.9,119.3 166.4,120.6 167.9,121.9 169.4,123.1 170.8,124.3 172.3,125.4 173.8,126.5 175.3,127.5 176.8,128.5 178.3,129.4 179.8,130.3 181.3,131.1 182.8,131.8 184.2,132.4 185.7,133 187.2,133.5 188.7,133.9 190.2,134.2 191.7,134.5 193.2,134.6 194.7,134.7" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="194.7,134.7 195.7,134.6 196.8,134.6 197.8,134.4 198.8,134.3 199.9,134 200.9,133.8 202,133.4 203,133 204,132.6 205.1,132.1 206.1,131.5 207.2,130.9 208.2,130.2 209.3,129.4 210.3,128.6 211.3,127.7 212.4,126.7 213.4,125.7 214.5,124.6 215.5,123.5 216.6,122.2 217.6,120.9 218.6,119.6 219.7,118.1 220.7,116.6 221.8,115 222.8,113.3 223.8,111.5 224.9,109.7 225.9,107.8 227,105.8 228,103.7 229.1,101.5 230.1,99.3 231.1,96.9 232.2,94.5 233.2,92 234.3,89.3 235.3,86.6 236.4,83.8 237.4,81 238.4,78 239.5,74.9 240.5,71.7 241.6,68.4 242.6,65.1 243.7,61.6 244.7,58 245.7,54.3 246.8,50.5 247.8,46.7 248.9,42.7 249.9,38.6 250.9,34.3 252,30 253,25.6 254.1,21.1 255.1,16.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="105.3" cy="75.3" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="194.7" cy="134.7" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: propriete
f est croissante sur D si et seulement si T ≥ 0 pour tous x₁ ≠ x₂ de D ; décroissante si et seulement si T ≤ 0. Avec T > 0 (ou T < 0), elle est strictement croissante (ou décroissante). Une fonction constante a T = 0 : elle est à la fois croissante et décroissante.
:::

::: exemple Variations de f(x) = x² − 6x sur [3 ; +∞[

1. On prend x₁ ≠ x₂ dans l'intervalle, car le taux porte sur deux réels distincts.
2. f(x₂) − f(x₁) = (x₂ − x₁)(x₂ + x₁) − 6(x₂ − x₁), donc T = x₁ + x₂ − 6.
3. Deux réels distincts au moins égaux à 3 ont une somme supérieure à 6 : T > 0.
4. f est strictement croissante sur [3 ; +∞[.

:::

Deux résultats utiles, par le même calcul : pour x ↦ x², T = x₁ + x₂, positif sur [0 ; +∞[ ; pour x ↦ x³, T = x₁² + x₁x₂ + x₂² = (x₁ + x₂/2)² + 3x₂²/4 ≥ 0. Donc x² est croissante sur [0 ; +∞[ et x³ est croissante sur IR.

::: piege Deux valeurs ne prouvent rien
**Erreur : « f(1) < f(4), donc f est croissante sur [1 ; 4] ».** Entre 1 et 4, la courbe peut descendre puis remonter. Il faut comparer **tous** les couples x₁ < x₂.
:::

Avec un tableur, on calcule f(x) pour x = 3 ; 3,5 ; 4… Des valeurs qui augmentent donnent une **conjecture** ; la preuve reste le signe de T.

::: verifie
Quel est le sens de variation de f(x) = 5/x sur ]0 ; +∞[ ?

---

T = (5/x₂ − 5/x₁)/(x₂ − x₁) = −5/(x₁x₂). Comme x₁ et x₂ sont positifs, T < 0 : f est strictement décroissante.
:::

::: retenir
Le signe du taux de variation donne le sens de variation, sur tout l'ensemble étudié.
:::

## ➕ Opérations sur les fonctions

Un atelier vend x objets : la recette est R(x), le coût est C(x).
Comment obtenir d'un seul coup la fonction du bénéfice, ou celle du prix moyen ?

::: definition
Pour f et g définies sur D et α réel, on définit sur D :

| Fonction | Valeur en x | Condition      |
| -------- | ----------- | -------------- |
| f + g    | f(x) + g(x) | aucune         |
| αf       | α × f(x)    | aucune         |
| f × g    | f(x) × g(x) | aucune         |
| f/g      | f(x)/g(x)   | g(x) ≠ 0 sur D |

Une **fonction polynôme** est définie sur IR par P(x) = aₙxⁿ + … + a₁x + a₀ ; si aₙ ≠ 0, n est son **degré** (degré 1 : binôme ; degré 2 : trinôme). Une **fonction rationnelle** est un quotient u/v de deux fonctions polynômes.

:::

::: exemple Simplifier H = F/G avec F(x) = x² − 4x + 3 et G(x) = x² − 9

1. G(x) = 0 donne x = 3 ou x = −3 : H est définie sur IR privé de −3 et 3.
2. On factorise : F(x) = (x − 1)(x − 3) et G(x) = (x − 3)(x + 3).
3. Sur cet ensemble, x − 3 ≠ 0, donc H(x) = (x − 1)/(x + 3).
4. H est rationnelle, et la simplification ne rend pas 3 à l'ensemble de définition.

:::

::: piege Oublier la condition après simplification
**Erreur : lire l'ensemble de définition sur (x − 1)/(x + 3) et garder x = 3.** Le quotient de départ n'existe pas en 3 : on cherche D **avant** de simplifier.
:::

::: propriete
La courbe de x ↦ f(x) + b se déduit de celle de f par la translation de vecteur b j⃗. Celle de x ↦ f(x + a) par la translation de vecteur −a i⃗. Ainsi x ↦ f(x + a) + b correspond au vecteur −a i⃗ + b j⃗.
:::

::: verifie
La courbe de x ↦ (x + 2)² se déduit de celle de x ↦ x² par quelle translation ?

---

On reconnaît f(x + a) avec a = 2 : le vecteur est −2 i⃗, donc la courbe glisse de 2 unités vers la gauche.
:::

::: retenir
On opère valeur par valeur ; un quotient exige g(x) ≠ 0.
:::

## 🔀 Variations et opérations

Dans h(x) = 1/x − x² − 3x, aucune étude directe n'est agréable.
Peut-on déduire les variations de h de celles de morceaux plus simples ?

::: propriete
Sur un ensemble D :

- la somme de deux fonctions croissantes est croissante ; la somme de deux fonctions décroissantes est décroissante ;
- le produit d'une fonction croissante par un réel positif est croissant ; de même pour une fonction décroissante, qui reste décroissante ;
- l'opposé d'une fonction croissante est décroissante.

:::

::: exemple Variations de h(x) = 1/x − x² − 3x sur ]0 ; +∞[

1. u(x) = 1/x est décroissante sur ]0 ; +∞[ : son taux vaut −1/(x₁x₂) < 0.
2. v(x) = x² + 3x est croissante : x² et 3x le sont sur cet intervalle, donc leur somme aussi.
3. −v est l'opposé d'une fonction croissante : elle est décroissante.
4. h = u + (−v) est une somme de deux fonctions décroissantes : h est décroissante.

:::

::: piege Additionner deux sens contraires
**Erreur : « f croissante et g décroissante, donc f + g est constante ».** Avec x et −2x, la somme −x décroît ; avec 2x et −x, la somme x croît. Le théorème ne conclut pas.
:::

Le théorème ne dit rien non plus sur le **produit** de deux fonctions : x ↦ x est croissante sur IR, mais x ↦ x × x ne l'est pas.

::: methode
Découper la fonction en termes, donner le sens de chaque terme sur **le même** ensemble, puis appliquer la règle de la somme. Si aucune règle ne s'applique, revenir au taux de variation ou à la définition : partir de x₁ ≤ x₂ et comparer les images.
:::

::: verifie
Que dire de x ↦ 4x³ + 2x − 7 sur IR ?

---

x³ et x sont croissantes sur IR (vu avec le taux de variation) ; les multiplier par 4 et 2, positifs, conserve ce sens ; ajouter la constante −7, croissante au sens large, aussi. La somme est croissante sur IR.
:::

::: retenir
Deux sens identiques s'additionnent ; deux sens contraires ne permettent pas de conclure.
:::

## ⚖️ Égalité, restriction, comparaison, signe

Deux forfaits coûtent f(x) et g(x) dinars pour x heures.
Pour quels x le premier est-il au moins aussi cher ?

::: definition
Soit f et g définies sur D. **f = g sur D** si f(x) = g(x) pour tout x de D. **f ≥ g sur D** si f(x) ≥ g(x) pour tout x de D. f est **positive** sur D si f(x) ≥ 0, **négative** si f(x) ≤ 0, pour tout x de D. La **restriction** de f à une partie D′ de D, notée f|D′, est la fonction x ↦ f(x) définie sur D′ seulement.
:::

::: figure Entre −1 et 3, la droite (C′) passe au-dessus de la parabole (C)
<svg viewBox="0 0 300 240"><title>Parabole et droite : positions relatives</title><line x1="16" y1="189.3" x2="284" y2="189.3" stroke="#0f172a" stroke-width="1.6"/><line x1="130.9" y1="224" x2="130.9" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,189.3 277,185.8 277,192.8" fill="#0f172a"/><polygon points="130.9,16 127.4,23 134.4,23" fill="#0f172a"/><line x1="16" y1="186.3" x2="16" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="54.3" y1="186.3" x2="54.3" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="54.3" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="92.6" y1="186.3" x2="92.6" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="92.6" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="169.1" y1="186.3" x2="169.1" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="169.1" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="207.4" y1="186.3" x2="207.4" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="207.4" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="245.7" y1="186.3" x2="245.7" y2="192.3" stroke="#0f172a" stroke-width="1.3"/><text x="245.7" y="203.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="127.9" y1="172" x2="133.9" y2="172" stroke="#0f172a" stroke-width="1.3"/><text x="124.9" y="176" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="127.9" y1="120" x2="133.9" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="124.9" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="127.9" y1="33.3" x2="133.9" y2="33.3" stroke="#0f172a" stroke-width="1.3"/><text x="124.9" y="37.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><text x="280" y="182.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="138.9" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,33.3 19.9,43.8 23.8,53.9 27.8,63.7 31.7,73.1 35.6,82.1 39.5,90.7 43.5,99 47.4,107 51.3,114.5 55.2,121.7 59.2,128.6 63.1,135 67,141.1 70.9,146.9 74.9,152.3 78.8,157.3 82.7,161.9 86.6,166.2 90.6,170.1 94.5,173.7 98.4,176.9 102.3,179.7 106.3,182.2 110.2,184.3 114.1,186 118,187.4 122,188.4 125.9,189 129.8,189.3 133.7,189.2 137.7,188.8 141.6,188 145.5,186.8 149.4,185.3 153.3,183.4 157.3,181.1 161.2,178.4 165.1,175.4 169,172.1 173,168.4 176.9,164.3 180.8,159.8 184.7,155 188.7,149.8 192.6,144.3 196.5,138.4 200.4,132.1 204.4,125.4 208.3,118.4 212.2,111.1 216.1,103.3 220.1,95.2 224,86.8 227.9,77.9 231.8,68.8 235.8,59.2 239.7,49.3 243.6,39 247.5,28.4 251.5,17.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="36.1,223.1 37.4,221.9 38.8,220.7 40.1,219.5 41.5,218.3 42.8,217.1 44.1,215.9 45.5,214.6 46.8,213.4 48.2,212.2 49.5,211 50.8,209.8 52.2,208.6 53.5,207.4 54.9,206.1 56.2,204.9 57.5,203.7 58.9,202.5 60.2,201.3 61.6,200.1 62.9,198.9 64.2,197.7 65.6,196.4 66.9,195.2 68.3,194 69.6,192.8 70.9,191.6 72.3,190.4 73.6,189.2 75,187.9 76.3,186.7 77.6,185.5 79,184.3 80.3,183.1 81.7,181.9 83,180.7 84.3,179.5 85.7,178.2 87,177 88.4,175.8 89.7,174.6 91,173.4 92.4,172.2 93.7,171 95.1,169.7 96.4,168.5 97.7,167.3 99.1,166.1 100.4,164.9 101.8,163.7 103.1,162.5 104.4,161.3 105.8,160 107.1,158.8 108.5,157.6 109.8,156.4 111.1,155.2 112.5,154 113.8,152.8 115.2,151.5 116.5,150.3 117.8,149.1 119.2,147.9 120.5,146.7 121.9,145.5 123.2,144.3 124.5,143.1 125.9,141.8 127.2,140.6 128.6,139.4 129.9,138.2 131.2,137 132.6,135.8 133.9,134.6 135.3,133.3 136.6,132.1 137.9,130.9 139.3,129.7 140.6,128.5 142,127.3 143.3,126.1 144.6,124.9 146,123.6 147.3,122.4 148.7,121.2 150,120 151.3,118.8 152.7,117.6 154,116.4 155.4,115.1 156.7,113.9 158,112.7 159.4,111.5 160.7,110.3 162.1,109.1 163.4,107.9 164.7,106.7 166.1,105.4 167.4,104.2 168.8,103 170.1,101.8 171.4,100.6 172.8,99.4 174.1,98.2 175.5,96.9 176.8,95.7 178.1,94.5 179.5,93.3 180.8,92.1 182.2,90.9 183.5,89.7 184.8,88.5 186.2,87.2 187.5,86 188.9,84.8 190.2,83.6 191.5,82.4 192.9,81.2 194.2,80 195.6,78.7 196.9,77.5 198.2,76.3 199.6,75.1 200.9,73.9 202.3,72.7 203.6,71.5 204.9,70.3 206.3,69 207.6,67.8 209,66.6 210.3,65.4 211.6,64.2 213,63 214.3,61.8 215.7,60.5 217,59.3 218.3,58.1 219.7,56.9 221,55.7 222.4,54.5 223.7,53.3 225,52.1 226.4,50.8 227.7,49.6 229.1,48.4 230.4,47.2 231.7,46 233.1,44.8 234.4,43.6 235.8,42.3 237.1,41.1 238.4,39.9 239.8,38.7 241.1,37.5 242.5,36.3 243.8,35.1 245.1,33.9 246.5,32.6 247.8,31.4 249.2,30.2 250.5,29 251.8,27.8 253.2,26.6 254.5,25.4 255.9,24.1 257.2,22.9 258.5,21.7 259.9,20.5 261.2,19.3 262.6,18.1 263.9,16.9" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="92.6" cy="172" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="245.7" cy="33.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="30.8" y="85.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text><text x="176.3" y="85.3" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C′)</text></svg>
:::

::: exemple Comparer f(x) = x² et g(x) = 2x + 3

1. On étudie la différence, car son signe dit qui est au-dessus : f(x) − g(x) = x² − 2x − 3.
2. On factorise : (x + 1)(x − 3).
3. Ce produit est négatif pour x entre −1 et 3, positif à l'extérieur.
4. Donc f ≤ g sur [−1 ; 3], et f ≥ g sur ]−∞ ; −1] et sur [3 ; +∞[.

:::

::: piege Comparer sans regarder les ensembles
**Erreur : « x²/x et x sont égales ».** Les valeurs coïncident pour x ≠ 0, mais x²/x n'est pas définie en 0. Les deux fonctions ne sont égales que sur une partie commune, par exemple IR*.
:::

::: methode
Graphiquement, f ≥ g là où (C) est au-dessus de (C′). Par le calcul, on étudie le signe de f(x) − g(x). Cas limite : aux points communs, la différence est nulle et les deux inégalités larges sont vraies.
:::

::: verifie
Comment s'écrit la restriction de x ↦ |x − 5| à ]−∞ ; 5] ?

---

Sur cet intervalle, x − 5 ≤ 0, donc |x − 5| = 5 − x : la restriction est x ↦ 5 − x.
:::

::: retenir
Comparer, c'est étudier le signe de la différence, sur un ensemble précis.
:::

## 🏔️ Majorant, minorant et extremums

Le niveau d'un barrage reste toujours sous la crête, sans forcément l'atteindre.
Quelle différence entre « ne pas dépasser » et « atteindre au plus haut » ?

::: definition
f est **majorée** sur D s'il existe un réel M (un **majorant**) tel que f(x) ≤ M pour tout x de D ; **minorée** s'il existe m (un **minorant**) tel que f(x) ≥ m ; **bornée** si elle est les deux.

Soit x₀ ∈ D. f(x₀) est un **maximum global** sur D si f(x) ≤ f(x₀) pour tout x de D. f admet un **maximum local** en x₀ s'il existe un intervalle ouvert I inclus dans D, contenant x₀, tel que f(x) ≤ f(x₀) pour tout x de I. On définit de même les **minimums**, avec ≥. Un **extremum** est un maximum ou un minimum.

:::

::: figure A est le plus haut point de la courbe ; B et D ne se comparent qu'à leurs voisins
<svg viewBox="0 0 320 220"><title>Maximum global, maximum local et minimum local</title><line x1="16" y1="150.3" x2="304" y2="150.3" stroke="#0f172a" stroke-width="1.6"/><line x1="146.9" y1="204" x2="146.9" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,150.3 297,146.8 297,153.8" fill="#0f172a"/><polygon points="146.9,16 143.4,23 150.4,23" fill="#0f172a"/><line x1="16" y1="147.3" x2="16" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−5</text><line x1="42.2" y1="147.3" x2="42.2" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="42.2" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="68.4" y1="147.3" x2="68.4" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="68.4" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="94.5" y1="147.3" x2="94.5" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="94.5" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="120.7" y1="147.3" x2="120.7" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="120.7" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="173.1" y1="147.3" x2="173.1" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="173.1" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="199.3" y1="147.3" x2="199.3" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="199.3" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="225.5" y1="147.3" x2="225.5" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="225.5" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="251.6" y1="147.3" x2="251.6" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="251.6" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="277.8" y1="147.3" x2="277.8" y2="153.3" stroke="#0f172a" stroke-width="1.3"/><text x="277.8" y="164.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="143.9" y1="204" x2="149.9" y2="204" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="208" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="143.9" y1="177.1" x2="149.9" y2="177.1" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="181.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="143.9" y1="123.4" x2="149.9" y2="123.4" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="127.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="143.9" y1="96.6" x2="149.9" y2="96.6" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="100.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="143.9" y1="69.7" x2="149.9" y2="69.7" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="73.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="143.9" y1="42.9" x2="149.9" y2="42.9" stroke="#0f172a" stroke-width="1.3"/><text x="140.9" y="46.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="300" y="143.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="154.9" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="42.2" y1="177.1" x2="94.5" y2="42.9" stroke="#0f6e56" stroke-width="2.6"/><line x1="94.5" y1="42.9" x2="173.1" y2="123.4" stroke="#0f6e56" stroke-width="2.6"/><line x1="173.1" y1="123.4" x2="225.5" y2="83.1" stroke="#0f6e56" stroke-width="2.6"/><line x1="225.5" y1="83.1" x2="277.8" y2="150.3" stroke="#0f6e56" stroke-width="2.6"/><circle cx="42.2" cy="177.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="94.5" cy="42.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="173.1" cy="123.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="225.5" cy="83.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="277.8" cy="150.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="94.5" y="33.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="173.1" y="141.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="225.5" y="74.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Ici 4 est un maximum global, 2,5 (en D) un maximum local, 1 (en B) un minimum local. Le minimum global, −1, est atteint au bord.

::: exemple Encadrer f(x) = 4/(x² + 2) sur IR

1. x² + 2 ≥ 2, donc 0 < f(x) ≤ 4/2 = 2 : diviser 4 par un nombre plus grand donne un quotient plus petit.
2. f(0) = 2 : la valeur 2 est atteinte, c'est le maximum global.
3. f est minorée par 0, mais 0 n'est jamais atteint : 0 n'est pas un minimum.

:::

::: piege Prendre un majorant pour un maximum
**Erreur : « f(x) ≤ 10, donc le maximum de f est 10 ».** 10 majore aussi f(x) = 4/(x² + 2), qui ne dépasse jamais 2. Un maximum doit être **atteint**.
:::

::: verifie
La fonction x ↦ x² est-elle majorée sur IR ? Minorée ?

---

Elle est minorée par 0 (atteint en 0) et n'est pas majorée : x² dépasse tout réel M pour x assez grand. Elle n'est donc pas bornée.
:::

::: retenir
Un maximum est un majorant atteint ; un extremum local ne compare qu'avec les voisins.
:::

## 🪞 Fonctions paires et fonctions impaires

Sur un dessin, la moitié droite d'une courbe suffit parfois à tracer l'autre.
Quand peut-on le faire ?

::: definition
f, définie sur D, est **paire** si, pour tout x de D, −x ∈ D et f(−x) = f(x). Elle est **impaire** si, pour tout x de D, −x ∈ D et f(−x) = −f(x).
:::

::: figure Fonction paire : la courbe est symétrique par rapport à l'axe des ordonnées
<svg viewBox="0 0 260 220"><title>Courbe d&#x27;une fonction paire</title><line x1="16" y1="110" x2="244" y2="110" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="204" x2="130" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="244,110 237,106.5 237,113.5" fill="#0f172a"/><polygon points="130,16 126.5,23 133.5,23" fill="#0f172a"/><line x1="16" y1="107" x2="16" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="54" y1="107" x2="54" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="54" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="92" y1="107" x2="92" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="168" y1="107" x2="168" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="168" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="206" y1="107" x2="206" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="206" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="127" y1="204" x2="133" y2="204" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="208" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="127" y1="172.7" x2="133" y2="172.7" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="176.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="127" y1="141.3" x2="133" y2="141.3" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="145.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="127" y1="78.7" x2="133" y2="78.7" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="82.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="127" y1="47.3" x2="133" y2="47.3" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="51.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="240" y="103" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="138" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="46.4,21 49.2,31 52,40.6 54.8,49.8 57.5,58.8 60.3,67.4 63.1,75.6 65.9,83.5 68.7,91.1 71.5,98.4 74.3,105.3 77.1,111.8 79.8,118.1 82.6,124 85.4,129.5 88.2,134.8 91,139.6 93.8,144.2 96.6,148.4 99.3,152.3 102.1,155.8 104.9,159 107.7,161.9 110.5,164.4 113.3,166.6 116.1,168.5 118.9,170 121.6,171.2 124.4,172 127.2,172.5 130,172.7 132.8,172.5 135.6,172 138.4,171.2 141.1,170 143.9,168.5 146.7,166.6 149.5,164.4 152.3,161.9 155.1,159 157.9,155.8 160.7,152.3 163.4,148.4 166.2,144.2 169,139.6 171.8,134.8 174.6,129.5 177.4,124 180.2,118.1 182.9,111.8 185.7,105.3 188.5,98.4 191.3,91.1 194.1,83.5 196.9,75.6 199.7,67.4 202.5,58.8 205.2,49.8 208,40.6 210.8,31 213.6,21" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="54" cy="47.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="206" cy="47.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="54" y1="47.3" x2="206" y2="47.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/></svg>
:::

::: figure Fonction impaire : la courbe est symétrique par rapport à l'origine O
<svg viewBox="0 0 260 220"><title>Courbe d&#x27;une fonction impaire</title><line x1="16" y1="110" x2="244" y2="110" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="204" x2="130" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="244,110 237,106.5 237,113.5" fill="#0f172a"/><polygon points="130,16 126.5,23 133.5,23" fill="#0f172a"/><line x1="16" y1="107" x2="16" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="54" y1="107" x2="54" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="54" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="92" y1="107" x2="92" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="168" y1="107" x2="168" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="168" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="206" y1="107" x2="206" y2="113" stroke="#0f172a" stroke-width="1.3"/><text x="206" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="127" y1="204" x2="133" y2="204" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="208" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="127" y1="172.7" x2="133" y2="172.7" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="176.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="127" y1="141.3" x2="133" y2="141.3" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="145.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="127" y1="78.7" x2="133" y2="78.7" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="82.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="127" y1="47.3" x2="133" y2="47.3" stroke="#0f172a" stroke-width="1.3"/><text x="124" y="51.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="240" y="103" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="138" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="43.4,202.8 46.2,193.9 49.1,185.5 52,177.7 54.9,170.4 57.8,163.7 60.7,157.5 63.6,151.8 66.5,146.6 69.4,141.8 72.2,137.5 75.1,133.6 78,130.1 80.9,126.9 83.8,124.1 86.7,121.6 89.6,119.4 92.5,117.6 95.3,115.9 98.2,114.6 101.1,113.4 104,112.5 106.9,111.8 109.8,111.2 112.7,110.7 115.6,110.4 118.4,110.2 121.3,110.1 124.2,110 127.1,110 130,110 132.9,110 135.8,110 138.7,109.9 141.6,109.8 144.4,109.6 147.3,109.3 150.2,108.8 153.1,108.2 156,107.5 158.9,106.6 161.8,105.4 164.7,104.1 167.5,102.4 170.4,100.6 173.3,98.4 176.2,95.9 179.1,93.1 182,89.9 184.9,86.4 187.8,82.5 190.6,78.2 193.5,73.4 196.4,68.2 199.3,62.5 202.2,56.3 205.1,49.6 208,42.3 210.9,34.5 213.8,26.1 216.6,17.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="54" cy="172.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="206" cy="47.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="54" y1="172.7" x2="206" y2="47.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/></svg>
:::

Dans un repère orthogonal, la courbe d'une fonction paire a pour axe de symétrie l'axe des ordonnées ; celle d'une fonction impaire a pour centre de symétrie l'origine O.

::: exemple Parité de f(x) = x³ − 4x et de g(x) = x²/(|x| − 3)

1. f est définie sur IR, qui contient −x dès qu'il contient x.
2. f(−x) = −x³ + 4x = −f(x) : f est impaire.
3. g est définie pour |x| ≠ 3, ensemble qui contient aussi les opposés.
4. g(−x) = x²/(|x| − 3) = g(x) : g est paire.

:::

::: piege Sauter l'ensemble de définition
**Erreur : « f(x) = x² sur [−1 ; 5] est paire ».** 5 est dans l'ensemble, mais pas −5 : la condition échoue avant tout calcul.
:::

::: methode
Vérifier d'abord que −x ∈ D pour tout x de D, puis comparer f(−x) à f(x) et à −f(x). Beaucoup de fonctions ne sont ni paires ni impaires : un seul x qui fait échouer chaque égalité le prouve.
:::

::: verifie
La fonction x ↦ x² + x est-elle paire, impaire, ou ni l'une ni l'autre ?

---

En x = 1 elle vaut 2, en −1 elle vaut 0. Comme 0 n'est ni 2 ni −2, elle n'est ni paire ni impaire.
:::

::: retenir
Paire : miroir sur l'axe des ordonnées. Impaire : symétrie par rapport à O.
:::

## 🎯 Axe et centre de symétrie

Une courbe peut être symétrique ailleurs qu'autour de l'axe des ordonnées ou de l'origine.
Comment tester une droite x = a ou un point I(a ; b) ?

::: definition
Dans un repère orthogonal, la droite Δ : x = a est un **axe de symétrie** de (C) si S_Δ(C) = (C), où S_Δ est la symétrie d'axe Δ. Le point I(a ; b) est un **centre de symétrie** si S_I(C) = (C), où S_I est la symétrie de centre I.
:::

::: propriete
Δ : x = a est axe de symétrie si et seulement si, pour tout x de D : 2a − x ∈ D et f(2a − x) = f(x).

I(a ; b) est centre de symétrie si et seulement si, pour tout x de D : 2a − x ∈ D et f(2a − x) = 2b − f(x).

:::

::: figure I est le milieu de [MM′] : à chaque point M de la courbe répond un point M′
<svg viewBox="0 0 300 240"><title>Courbe et son centre de symétrie I(1 ; 3)</title><line x1="16" y1="198" x2="284" y2="198" stroke="#0f172a" stroke-width="1.6"/><line x1="116.5" y1="224" x2="116.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,198 277,194.5 277,201.5" fill="#0f172a"/><polygon points="116.5,16 113,23 120,23" fill="#0f172a"/><line x1="16" y1="195" x2="16" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="49.5" y1="195" x2="49.5" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="49.5" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="83" y1="195" x2="83" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="83" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="150" y1="195" x2="150" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="183.5" y1="195" x2="183.5" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="183.5" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="217" y1="195" x2="217" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="217" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="250.5" y1="195" x2="250.5" y2="201" stroke="#0f172a" stroke-width="1.3"/><text x="250.5" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="113.5" y1="224" x2="119.5" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="113.5" y1="172" x2="119.5" y2="172" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="176" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="113.5" y1="146" x2="119.5" y2="146" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="150" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="113.5" y1="120" x2="119.5" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="113.5" y1="94" x2="119.5" y2="94" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="98" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="113.5" y1="68" x2="119.5" y2="68" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="72" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="113.5" y1="42" x2="119.5" y2="42" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="46" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="280" y="191" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="124.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,133 17,133.1 18,133.2 19,133.3 20,133.4 21,133.5 21.9,133.6 22.9,133.7 23.9,133.8 24.9,133.9 25.9,134 26.9,134.2 27.9,134.3 28.9,134.4 29.9,134.5 30.9,134.6 31.9,134.7 32.8,134.9 33.8,135 34.8,135.1 35.8,135.3 36.8,135.4 37.8,135.5 38.8,135.7 39.8,135.8 40.8,135.9 41.8,136.1 42.8,136.2 43.7,136.4 44.7,136.5 45.7,136.7 46.7,136.9 47.7,137 48.7,137.2 49.7,137.4 50.7,137.5 51.7,137.7 52.7,137.9 53.7,138.1 54.7,138.3 55.6,138.5 56.6,138.7 57.6,138.9 58.6,139.1 59.6,139.3 60.6,139.5 61.6,139.7 62.6,139.9 63.6,140.2 64.6,140.4 65.6,140.6 66.5,140.9 67.5,141.1 68.5,141.4 69.5,141.6 70.5,141.9 71.5,142.2 72.5,142.5 73.5,142.8 74.5,143.1 75.5,143.4 76.5,143.7 77.4,144 78.4,144.3 79.4,144.7 80.4,145 81.4,145.4 82.4,145.8 83.4,146.2 84.4,146.5 85.4,147 86.4,147.4 87.4,147.8 88.3,148.3 89.3,148.7 90.3,149.2 91.3,149.7 92.3,150.2 93.3,150.7 94.3,151.3 95.3,151.8 96.3,152.4 97.3,153 98.3,153.7 99.2,154.3 100.2,155 101.2,155.7 102.2,156.5 103.2,157.2 104.2,158 105.2,158.9 106.2,159.8 107.2,160.7 108.2,161.6 109.2,162.7 110.1,163.7 111.1,164.8 112.1,166 113.1,167.2 114.1,168.5 115.1,169.9 116.1,171.4 117.1,172.9 118.1,174.6 119.1,176.3 120.1,178.2 121.1,180.2 122,182.3 123,184.6 124,187.1 125,189.7 126,192.6 127,195.7 128,199.1 129,202.9 130,207 131,211.5 132,216.5 132.9,222.1" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="167.1,17.9 168,23.5 169,28.5 170,33 171,37.1 172,40.9 173,44.3 174,47.4 175,50.3 176,52.9 177,55.4 178,57.7 178.9,59.8 179.9,61.8 180.9,63.7 181.9,65.4 182.9,67.1 183.9,68.6 184.9,70.1 185.9,71.5 186.9,72.8 187.9,74 188.9,75.2 189.9,76.3 190.8,77.3 191.8,78.4 192.8,79.3 193.8,80.2 194.8,81.1 195.8,82 196.8,82.8 197.8,83.5 198.8,84.3 199.8,85 200.8,85.7 201.7,86.3 202.7,87 203.7,87.6 204.7,88.2 205.7,88.7 206.7,89.3 207.7,89.8 208.7,90.3 209.7,90.8 210.7,91.3 211.7,91.7 212.6,92.2 213.6,92.6 214.6,93 215.6,93.5 216.6,93.8 217.6,94.2 218.6,94.6 219.6,95 220.6,95.3 221.6,95.7 222.6,96 223.5,96.3 224.5,96.6 225.5,96.9 226.5,97.2 227.5,97.5 228.5,97.8 229.5,98.1 230.5,98.4 231.5,98.6 232.5,98.9 233.5,99.1 234.4,99.4 235.4,99.6 236.4,99.8 237.4,100.1 238.4,100.3 239.4,100.5 240.4,100.7 241.4,100.9 242.4,101.1 243.4,101.3 244.4,101.5 245.3,101.7 246.3,101.9 247.3,102.1 248.3,102.3 249.3,102.5 250.3,102.6 251.3,102.8 252.3,103 253.3,103.1 254.3,103.3 255.3,103.5 256.3,103.6 257.2,103.8 258.2,103.9 259.2,104.1 260.2,104.2 261.2,104.3 262.2,104.5 263.2,104.6 264.2,104.7 265.2,104.9 266.2,105 267.2,105.1 268.1,105.3 269.1,105.4 270.1,105.5 271.1,105.6 272.1,105.7 273.1,105.8 274.1,106 275.1,106.1 276.1,106.2 277.1,106.3 278.1,106.4 279,106.5 280,106.6 281,106.7 282,106.8 283,106.9 284,107" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="224" x2="150" y2="16" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="16" y1="120" x2="284" y2="120" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="150" cy="120" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="158" y="112" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="83" cy="146" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="217" cy="94" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="83" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="221" y="85" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M′</text><line x1="83" y1="146" x2="217" y2="94" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/></svg>
:::

::: exemple Vérifier que I(1 ; 3) est centre de la courbe de f(x) = 3 + 2/(x − 1)

1. D = IR privé de 1 ; si x ≠ 1, alors 2 − x ≠ 1 : 2a − x reste dans D.
2. f(2 − x) = 3 + 2/(1 − x) = 3 − 2/(x − 1).
3. 2b − f(x) = 6 − 3 − 2/(x − 1) = 3 − 2/(x − 1).
4. Les deux résultats sont égaux : I(1 ; 3) est un centre de symétrie.

:::

::: piege Oublier l'ordonnée du centre
**Erreur : tester f(2a − x) = −f(x).** Cette égalité ne convient que si b = 0. Sinon il faut 2b − f(x), comme le montre le 3 de l'exemple.
:::

::: verifie
Quel axe de symétrie a la courbe de x ↦ (x − 4)² + 1 ?

---

La droite x = 4 : f(8 − x) = (4 − x)² + 1 = (x − 4)² + 1 = f(x).
:::

::: retenir
Le réel symétrique de x par rapport à a est 2a − x.
:::

> 🏆 Courbe lue, variations prouvées, symétries repérées : tu es prêt pour les limites.
