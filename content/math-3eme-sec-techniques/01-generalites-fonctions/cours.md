# ⚔️ Généralités sur les fonctions — décrire un signal avant de le calculer

> 💡 «Avant de calculer avec une fonction, demande-lui où elle existe, comment elle évolue et si elle se répète.»

En 2ème année, tu as lu des courbes et comparé des images. Ce chapitre consolide ces acquis et ajoute trois outils : le taux d'accroissement, les extremums locaux et la périodicité. Huit notions, chacune vérifiée sur place.

## 🚧 Ensemble de définition

Deux résistances sont montées en parallèle : l'une vaut 6 Ω, l'autre x Ω. La résistance équivalente vaut R(x) = 6x/(x + 6).
Le technicien ne branche que des x positifs ou nuls. Mais pour quels réels la formule, à elle seule, a-t-elle un sens ?

::: definition
L'ensemble des réels x tels que f(x) existe s'appelle l'**ensemble de définition** (ou **domaine de définition**) de f, noté D_f.
:::

Trois situations courantes demandent une condition :

| écriture | condition |
| --- | --- |
| un quotient | dénominateur non nul |
| une racine carrée √u | u ≥ 0 |
| une racine carrée au dénominateur | radicande strictement positif |

::: figure Ensemble de définition de f(x) = √(x + 4)/(|x| − 3) : les valeurs à partir de −4, sans −3 ni 3
<svg viewBox="0 0 360 90">
<title>Ensemble de définition sur une droite graduée</title>
<line x1="14.0" y1="43.0" x2="336.0" y2="43.0" stroke="#94a3b8" stroke-width="1.6"/><line x1="40.83" y1="46.96" x2="40.83" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="40.83" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−5</text><line x1="67.67" y1="46.96" x2="67.67" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="67.67" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−4</text><line x1="94.5" y1="46.96" x2="94.5" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="94.5" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−3</text><line x1="121.33" y1="46.96" x2="121.33" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="121.33" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−2</text><line x1="148.17" y1="46.96" x2="148.17" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="148.17" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−1</text><line x1="175.0" y1="46.96" x2="175.0" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="175.0" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">0</text><line x1="201.83" y1="46.96" x2="201.83" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="201.83" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="228.67" y1="46.96" x2="228.67" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="228.67" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="255.5" y1="46.96" x2="255.5" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="255.5" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="282.33" y1="46.96" x2="282.33" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="282.33" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">4</text><line x1="309.17" y1="46.96" x2="309.17" y2="39.04" stroke="#0f172a" stroke-width="1.2"/><text x="309.17" y="65.0" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">5</text><line x1="67.67" y1="43.0" x2="336.0" y2="43.0" stroke="#0f6e56" stroke-width="5"/><circle cx="67.67" cy="43.0" r="5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="94.5" cy="43.0" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="255.5" cy="43.0" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="201.83" y="29.0" text-anchor="middle" fill="#0f6e56" font-size="13" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">D_f</text>
</svg>
:::

Sur la figure, le point plein garde −4 ; les deux points vides retirent −3 et 3.

::: exemple La résistance, puis une racine sur une valeur absolue

1. R(x) = 6x/(x + 6) existe quand x + 6 ≠ 0 : D_R = ℝ \ {−6}.
2. Le montage impose en plus x ≥ 0 : on étudie alors R sur [0, +∞[. Cette restriction vient de la physique, pas de la formule.
3. Pour f(x) = √(x + 4)/(|x| − 3), la racine demande x + 4 ≥ 0, soit x ≥ −4.
4. Le quotient demande |x| ≠ 3, soit x ≠ 3 **et** x ≠ −3.
5. On garde les x qui vérifient les deux conditions : D_f = [−4, −3[ ∪ ]−3, 3[ ∪ ]3, +∞[.

:::

::: piege
**Erreur : écrire que |x| − 3 ≠ 0 donne seulement x ≠ 3.** Elle tente parce que |3| = 3 se voit tout de suite. Mais |−3| = 3 aussi : x = −3 annule le dénominateur. Une équation |x| = a, avec a > 0, a deux solutions opposées.
:::

::: methode
1. Repérer chaque quotient et chaque racine carrée.
2. Écrire une condition par élément repéré.
3. Garder les x qui vérifient **toutes** les conditions, puis écrire une réunion d'intervalles.
:::

Cas limite : un polynôme, ou |x − 5|, n'impose aucune condition ; son domaine est ℝ.

Pour une fonction définie par morceaux, on cherche les conditions morceau par morceau : une valeur interdite ne compte que si elle appartient au morceau.

::: verifie À toi : détermine le domaine
Donne l'ensemble de définition de g(x) = √(7 − x)/(x + 2).

---

La racine demande 7 − x ≥ 0, soit x ≤ 7. Le quotient demande x ≠ −2. Donc D_g = ]−∞, −2[ ∪ ]−2, 7].
:::

::: retenir
Un domaine s'obtient en cumulant toutes les conditions d'existence.
:::

## 📈 Taux d'accroissement et sens de variation

Un générateur de 12 V et de résistance interne 2 Ω fournit la puissance P(i) = 12i − 2i² (en watts), pour un courant i de 0 à 6 A.
La puissance augmente-t-elle toujours quand le courant augmente ?

::: definition Rappel : sens de variation
f est **croissante** sur I si, pour tous a et b de I, a < b entraîne f(a) ≤ f(b) ; elle est **décroissante** si a < b entraîne f(a) ≥ f(b).
Avec f(a) < f(b), ou f(a) > f(b), on dit **strictement** croissante, ou **strictement** décroissante.
:::

::: definition
Soit a et b deux réels distincts d'un intervalle I sur lequel f est définie. Le réel
$$ (f(b) − f(a))/(b − a) $$
s'appelle le **taux d'accroissement** de f entre a et b.
:::

::: figure La puissance P(i) : entre A (i = 1) et B (i = 2), le segment monte ; la courbe atteint 18 W pour i = 3 puis redescend
<svg viewBox="0 0 340 260">
<title>Courbe de P(i) = 12i − 2i² sur [0, 6]</title>
<line x1="30.0" y1="214.17" x2="320.0" y2="214.17" stroke="#0f172a" stroke-width="1.6"/><line x1="53.51" y1="232.0" x2="53.51" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="326.0,214.17 318.0,210.17 318.0,218.17" fill="#0f172a"/><polygon points="53.51,12.0 49.51,20.0 57.51,20.0" fill="#0f172a"/><line x1="92.7" y1="211.17" x2="92.7" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="92.7" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="131.89" y1="211.17" x2="131.89" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="131.89" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="171.08" y1="211.17" x2="171.08" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="171.08" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="210.27" y1="211.17" x2="210.27" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="210.27" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">4</text><line x1="249.46" y1="211.17" x2="249.46" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="249.46" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">5</text><line x1="288.65" y1="211.17" x2="288.65" y2="217.17" stroke="#0f172a" stroke-width="1.2"/><text x="288.65" y="229.17" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">6</text><line x1="50.51" y1="125.0" x2="56.51" y2="125.0" stroke="#0f172a" stroke-width="1.2"/><text x="46.51" y="128.5" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">10</text><line x1="50.51" y1="71.5" x2="56.51" y2="71.5" stroke="#0f172a" stroke-width="1.2"/><text x="46.51" y="75.0" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">16</text><line x1="50.51" y1="53.67" x2="56.51" y2="53.67" stroke="#0f172a" stroke-width="1.2"/><text x="46.51" y="57.17" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">18</text><text x="322" y="207.17" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">i (A)</text><text x="61.51" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">P (W)</text><polyline points="53.51,214.17 55.47,208.86 57.43,203.65 59.39,198.52 61.35,193.48 63.31,188.53 65.27,183.67 67.23,178.9 69.19,174.22 71.15,169.63 73.11,165.12 75.07,160.71 77.03,156.39 78.99,152.15 80.95,148.01 82.91,143.95 84.86,139.98 86.82,136.1 88.78,132.31 90.74,128.61 92.7,125.0 94.66,121.48 96.62,118.04 98.58,114.7 100.54,111.45 102.5,108.28 104.46,105.2 106.42,102.22 108.38,99.32 110.34,96.51 112.3,93.79 114.26,91.16 116.22,88.62 118.18,86.17 120.14,83.81 122.09,81.53 124.05,79.35 126.01,77.25 127.97,75.25 129.93,73.33 131.89,71.5 133.85,69.76 135.81,68.11 137.77,66.55 139.73,65.08 141.69,63.7 143.65,62.41 145.61,61.2 147.57,60.09 149.53,59.06 151.49,58.12 153.45,57.28 155.41,56.52 157.36,55.85 159.32,55.27 161.28,54.78 163.24,54.38 165.2,54.07 167.16,53.85 169.12,53.71 171.08,53.67 173.04,53.71 175.0,53.84 176.96,54.07 178.92,54.38 180.88,54.78 182.84,55.27 184.8,55.85 186.76,56.52 188.72,57.28 190.68,58.12 192.64,59.06 194.59,60.09 196.55,61.2 198.51,62.4 200.47,63.7 202.43,65.08 204.39,66.55 206.35,68.11 208.31,69.76 210.27,71.5 212.23,73.33 214.19,75.25 216.15,77.25 218.11,79.35 220.07,81.53 222.03,83.81 223.99,86.17 225.95,88.62 227.91,91.16 229.86,93.79 231.82,96.51 233.78,99.32 235.74,102.22 237.7,105.21 239.66,108.28 241.62,111.45 243.58,114.7 245.54,118.05 247.5,121.48 249.46,125.0 251.42,128.61 253.38,132.31 255.34,136.1 257.3,139.98 259.26,143.95 261.22,148.01 263.18,152.15 265.14,156.39 267.09,160.71 269.05,165.12 271.01,169.63 272.97,174.22 274.93,178.9 276.89,183.67 278.85,188.53 280.81,193.48 282.77,198.52 284.73,203.64 286.69,208.86 288.65,214.17" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="92.7" y1="125.0" x2="131.89" y2="71.5" stroke="#d97706" stroke-width="2.4"/><line x1="171.08" y1="214.17" x2="171.08" y2="53.67" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="53.51" y1="53.67" x2="171.08" y2="53.67" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="53.51" y1="125.0" x2="92.7" y2="125.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="53.51" y1="71.5" x2="131.89" y2="71.5" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="92.7" cy="125.0" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><circle cx="131.89" cy="71.5" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><circle cx="171.08" cy="53.67" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="102.7" y="133.0" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">A</text><text x="142.89" y="79.5" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">B</text>
</svg>
:::

La pente du segment [AB] est le taux d'accroissement entre 1 et 2 : (16 − 10)/(2 − 1) = 6.

::: exemple Les variations de la puissance

1. Entre a et b distincts : P(b) − P(a) = 12(b − a) − 2(b² − a²), car on regroupe les termes de même nature.
2. On factorise par b − a : (b − a)(12 − 2(a + b)).
3. Le taux vaut donc 12 − 2(a + b) ; avec a = 1 et b = 2, on retrouve 6.
4. Si a et b sont dans [0, 3], alors a + b ≤ 6 : le taux est positif ou nul, P est croissante sur [0, 3].
5. Si a et b sont dans [3, 6], alors a + b ≥ 6 : le taux est négatif ou nul, P est décroissante sur [3, 6].

:::

::: piege
**Erreur : juger le sens de variation au signe de P.** Sur [3, 6], P(i) reste positive, mais elle décroît : P(4) = 16 et P(5) = 10. « Positive » parle de la valeur, « croissante » parle de l'évolution.
:::

::: propriete
Soit f définie sur un intervalle I, et a, b deux réels distincts quelconques de I.

- Si le taux est toujours ≥ 0, f est **croissante** sur I.
- Si le taux est toujours ≤ 0, f est **décroissante** sur I.
- Si le taux est toujours nul, f est **constante** sur I.
:::

Si le taux est toujours **strictement** positif, la croissance est stricte ; de même pour la décroissance. Un seul couple (a, b) ne prouve rien : il faut tous les couples de I.

::: verifie À toi : un autre taux
Soit q(x) = x² + 2x. Calcule le taux entre a et b distincts, puis donne le sens de variation de q sur [−1, +∞[.

---

q(b) − q(a) = (b − a)(b + a + 2), donc le taux vaut a + b + 2. Sur [−1, +∞[, a ≥ −1 et b ≥ −1 donnent a + b + 2 ≥ 0 : q y est croissante.
:::

::: retenir
Le sens de variation sur I se lit sur le signe du taux d'accroissement, pour tous les couples de I.
:::

## ⚖️ Parité

Le profil d'un réflecteur parabolique est donné par h(x) = x²/4, pour x de −4 à 4.
L'atelier n'a mesuré que la moitié droite. Peut-on en déduire la moitié gauche ?

::: definition
f est **paire** si, pour tout x de D_f, −x appartient à D_f et f(−x) = f(x).
f est **impaire** si, pour tout x de D_f, −x appartient à D_f et f(−x) = −f(x).
:::

::: figure Le réflecteur h, pair : M(3, h(3)) et M′ sont symétriques par rapport à l'axe des ordonnées
<svg viewBox="0 0 250 210">
<title>Fonction paire : h(x) = x²/4</title>
<line x1="16.0" y1="150.26" x2="234.0" y2="150.26" stroke="#0f172a" stroke-width="1.6"/><line x1="121.48" y1="182.0" x2="121.48" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="240.0,150.26 232.0,146.26 232.0,154.26" fill="#0f172a"/><polygon points="121.48,12.0 117.48,20.0 125.48,20.0" fill="#0f172a"/><line x1="51.16" y1="147.26" x2="51.16" y2="153.26" stroke="#0f172a" stroke-width="1.2"/><text x="51.16" y="165.26" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−3</text><line x1="191.81" y1="147.26" x2="191.81" y2="153.26" stroke="#0f172a" stroke-width="1.2"/><text x="191.81" y="165.26" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><text x="244.0" y="143.26" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">x</text><text x="129.48" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">y</text><polyline points="27.72,44.45 29.28,47.95 30.85,51.39 32.41,54.77 33.97,58.09 35.53,61.35 37.1,64.55 38.66,67.7 40.22,70.79 41.78,73.81 43.35,76.78 44.91,79.69 46.47,82.54 48.04,85.33 49.6,88.07 51.16,90.74 52.72,93.36 54.29,95.91 55.85,98.41 57.41,100.85 58.97,103.23 60.54,105.55 62.1,107.82 63.66,110.02 65.23,112.17 66.79,114.25 68.35,116.28 69.91,118.25 71.48,120.16 73.04,122.01 74.6,123.81 76.16,125.54 77.73,127.22 79.29,128.83 80.85,130.39 82.42,131.89 83.98,133.33 85.54,134.71 87.1,136.03 88.67,137.3 90.23,138.5 91.79,139.65 93.35,140.74 94.92,141.76 96.48,142.73 98.04,143.65 99.61,144.5 101.17,145.29 102.73,146.03 104.29,146.7 105.86,147.32 107.42,147.88 108.98,148.38 110.54,148.82 112.11,149.2 113.67,149.52 115.23,149.79 116.8,149.99 118.36,150.14 119.92,150.23 121.48,150.26 123.05,150.23 124.61,150.14 126.17,149.99 127.73,149.79 129.3,149.52 130.86,149.2 132.42,148.82 133.99,148.38 135.55,147.88 137.11,147.32 138.67,146.7 140.24,146.03 141.8,145.29 143.36,144.5 144.92,143.65 146.49,142.73 148.05,141.76 149.61,140.74 151.18,139.65 152.74,138.5 154.3,137.3 155.86,136.03 157.43,134.71 158.99,133.33 160.55,131.89 162.11,130.39 163.68,128.83 165.24,127.22 166.8,125.54 168.37,123.81 169.93,122.01 171.49,120.16 173.05,118.25 174.62,116.28 176.18,114.25 177.74,112.17 179.3,110.02 180.87,107.82 182.43,105.55 183.99,103.23 185.56,100.85 187.12,98.41 188.68,95.91 190.24,93.36 191.81,90.74 193.37,88.07 194.93,85.33 196.49,82.54 198.06,79.69 199.62,76.78 201.18,73.81 202.75,70.79 204.31,67.7 205.87,64.55 207.43,61.35 209.0,58.09 210.56,54.77 212.12,51.39 213.68,47.95 215.25,44.45" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="51.16" y1="90.74" x2="191.81" y2="90.74" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5 3"/><circle cx="51.16" cy="90.74" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><circle cx="191.81" cy="90.74" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><line x1="51.16" y1="150.26" x2="51.16" y2="90.74" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="191.81" y1="150.26" x2="191.81" y2="90.74" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="202.81" y="94.74" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">M</text><text x="39.16" y="94.74" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">M′</text>
</svg>
:::

::: figure La fonction impaire f(x) = x³/(x² + 2) : M et M′ sont symétriques par rapport à O
<svg viewBox="0 0 250 210">
<title>Fonction impaire : f(x) = x³/(x² + 2)</title>
<line x1="16.0" y1="102.48" x2="234.0" y2="102.48" stroke="#0f172a" stroke-width="1.6"/><line x1="120.52" y1="182.0" x2="120.52" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="240.0,102.48 232.0,98.48 232.0,106.48" fill="#0f172a"/><polygon points="120.52,12.0 116.52,20.0 124.52,20.0" fill="#0f172a"/><line x1="60.79" y1="99.48" x2="60.79" y2="105.48" stroke="#0f172a" stroke-width="1.2"/><text x="60.79" y="117.48" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−2</text><line x1="180.25" y1="99.48" x2="180.25" y2="105.48" stroke="#0f172a" stroke-width="1.2"/><text x="180.25" y="117.48" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><text x="244.0" y="95.48" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">x</text><text x="128.52" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">y</text><polyline points="30.93,163.48 32.42,162.09 33.92,160.7 35.41,159.31 36.9,157.92 38.4,156.53 39.89,155.13 41.38,153.74 42.88,152.34 44.37,150.94 45.86,149.55 47.36,148.15 48.85,146.75 50.34,145.35 51.84,143.96 53.33,142.56 54.82,141.17 56.32,139.77 57.81,138.39 59.3,137.0 60.79,135.62 62.29,134.24 63.78,132.87 65.27,131.5 66.77,130.14 68.26,128.79 69.75,127.45 71.25,126.12 72.74,124.8 74.23,123.5 75.73,122.22 77.22,120.95 78.71,119.7 80.21,118.48 81.7,117.28 83.19,116.11 84.68,114.97 86.18,113.86 87.67,112.79 89.16,111.76 90.66,110.77 92.15,109.82 93.64,108.93 95.14,108.09 96.63,107.3 98.12,106.58 99.62,105.91 101.11,105.3 102.6,104.76 104.1,104.28 105.59,103.87 107.08,103.51 108.58,103.22 110.07,102.99 111.56,102.81 113.05,102.67 114.55,102.58 116.04,102.53 117.53,102.5 119.03,102.49 120.52,102.48 122.01,102.48 123.51,102.47 125.0,102.44 126.49,102.39 127.99,102.3 129.48,102.16 130.97,101.98 132.47,101.75 133.96,101.46 135.45,101.1 136.95,100.69 138.44,100.21 139.93,99.67 141.42,99.06 142.92,98.39 144.41,97.67 145.9,96.88 147.4,96.04 148.89,95.14 150.38,94.2 151.88,93.21 153.37,92.18 154.86,91.11 156.36,90.0 157.85,88.86 159.34,87.69 160.84,86.49 162.33,85.27 163.82,84.02 165.32,82.75 166.81,81.47 168.3,80.16 169.79,78.85 171.29,77.52 172.78,76.18 174.27,74.83 175.77,73.47 177.26,72.1 178.75,70.73 180.25,69.35 181.74,67.97 183.23,66.58 184.73,65.19 186.22,63.8 187.71,62.41 189.21,61.01 190.7,59.62 192.19,58.22 193.68,56.82 195.18,55.42 196.67,54.03 198.16,52.63 199.66,51.23 201.15,49.84 202.64,48.44 204.14,47.05 205.63,45.66 207.12,44.27 208.62,42.88 210.11,41.49" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="60.79" y1="135.62" x2="180.25" y2="69.35" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5 3"/><circle cx="60.79" cy="135.62" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><circle cx="180.25" cy="69.35" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><text x="191.25" y="77.35" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">M</text><text x="48.79" y="135.62" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">M′</text><text x="111.52" y="96.48" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">O</text>
</svg>
:::

::: exemple Le réflecteur, puis une fonction impaire

1. D_h = [−4, 4] est symétrique par rapport à 0 : pour chaque x de D_h, −x y est aussi.
2. h(−x) = (−x)²/4 = x²/4 = h(x) : h est paire. Si h(3) = 2,25, alors h(−3) = 2,25.
3. Pour f(x) = x³/(x² + 2), le domaine est ℝ, car x² + 2 > 0.
4. f(−x) = (−x)³/((−x)² + 2) = −x³/(x² + 2) = −f(x) : f est impaire.

:::

::: piege
**Erreur : calculer f(−x) sans regarder le domaine.** La fonction x ↦ x² définie sur [−1, 3] n'est pas paire : 2 est dans le domaine, −2 n'y est pas.
:::

::: propriete
- f paire : dans un repère **orthogonal**, sa courbe est symétrique par rapport à l'axe des ordonnées.
- f impaire : sa courbe est symétrique par rapport à l'origine O.

On peut donc étudier f sur les x ≥ 0 du domaine, puis compléter par symétrie.
:::

Une fonction peut n'être ni paire ni impaire, comme x ↦ x + 1.

::: verifie À toi : la parité
Soit k(x) = |x| − x² sur ℝ. Est-elle paire, impaire ou ni l'une ni l'autre ?

---

Le domaine ℝ est symétrique. k(−x) = |−x| − (−x)² = |x| − x² = k(x) : k est paire.
:::

::: retenir
D'abord le domaine symétrique, ensuite la comparaison de f(−x) avec f(x) et −f(x).
:::

## 🏔️ Extremums absolus et locaux

Un capteur relève l'altitude h(x) d'un convoyeur sur 8 m : deux bosses et un creux.
La petite bosse est-elle un « maximum », alors qu'il existe un point plus haut ailleurs ?

::: definition
Soit f définie sur D et x₀ un réel de D.

- f admet un **maximum absolu** en x₀ si f(x) ≤ f(x₀) pour tout x de D.
- f admet un **maximum local** en x₀ s'il existe un intervalle ouvert I, inclus dans D et **contenant x₀**, tel que f(x) ≤ f(x₀) pour tout x de I.

Pour les **minimums**, on remplace ≤ par ≥. Un **extremum** est un maximum ou un minimum.
:::

::: figure Profil du convoyeur h sur [0, 8] : sommets aux abscisses 2 et 7, creux à l'abscisse 4
<svg viewBox="0 0 340 250">
<title>Profil d’altitude h sur [0, 8]</title>
<line x1="30.0" y1="198.69" x2="320.0" y2="198.69" stroke="#0f172a" stroke-width="1.6"/><line x1="48.51" y1="222.0" x2="48.51" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="326.0,198.69 318.0,194.69 318.0,202.69" fill="#0f172a"/><polygon points="48.51,12.0 44.51,20.0 52.51,20.0" fill="#0f172a"/><line x1="110.21" y1="195.69" x2="110.21" y2="201.69" stroke="#0f172a" stroke-width="1.2"/><text x="110.21" y="213.69" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="171.91" y1="195.69" x2="171.91" y2="201.69" stroke="#0f172a" stroke-width="1.2"/><text x="171.91" y="213.69" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">4</text><line x1="264.47" y1="195.69" x2="264.47" y2="201.69" stroke="#0f172a" stroke-width="1.2"/><text x="264.47" y="213.69" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">7</text><line x1="295.32" y1="195.69" x2="295.32" y2="201.69" stroke="#0f172a" stroke-width="1.2"/><text x="295.32" y="213.69" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">8</text><line x1="45.51" y1="169.54" x2="51.51" y2="169.54" stroke="#0f172a" stroke-width="1.2"/><text x="41.51" y="173.04" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="45.51" y1="140.4" x2="51.51" y2="140.4" stroke="#0f172a" stroke-width="1.2"/><text x="41.51" y="143.9" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="45.51" y1="111.26" x2="51.51" y2="111.26" stroke="#0f172a" stroke-width="1.2"/><text x="41.51" y="114.76" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="45.51" y1="82.11" x2="51.51" y2="82.11" stroke="#0f172a" stroke-width="1.2"/><text x="41.51" y="85.61" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">4</text><line x1="45.51" y1="52.97" x2="51.51" y2="52.97" stroke="#0f172a" stroke-width="1.2"/><text x="41.51" y="56.47" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">5</text><text x="330.0" y="191.69" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">x</text><text x="56.51" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">h(x)</text><line x1="110.21" y1="198.69" x2="110.21" y2="52.97" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="48.51" y1="52.97" x2="110.21" y2="52.97" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="171.91" y1="198.69" x2="171.91" y2="169.54" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="48.51" y1="169.54" x2="171.91" y2="169.54" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="264.47" y1="198.69" x2="264.47" y2="82.11" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="48.51" y1="82.11" x2="264.47" y2="82.11" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="295.32" y1="198.69" x2="295.32" y2="111.26" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="48.51" y1="111.26" x2="295.32" y2="111.26" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><polyline points="48.51,140.4 110.21,52.97 171.91,169.54 264.47,82.11 295.32,111.26" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="48.51" cy="140.4" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="110.21" cy="52.97" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="171.91" cy="169.54" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="264.47" cy="82.11" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="295.32" cy="111.26" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/>
</svg>
:::

::: exemple Lire les extremums du convoyeur

1. La plus grande altitude sur [0, 8] est 5, atteinte en 2 : maximum absolu.
2. La plus petite est 1, atteinte en 4 : minimum absolu.
3. En 7, l'altitude 4 est la plus grande autour de 7, par exemple sur ]6, 8[ : maximum local, mais pas absolu, car 5 > 4.
4. Les points en 2 et en 4 sont aussi des extremums locaux : un intervalle ouvert du domaine les entoure.

:::

::: piege
**Erreur : appeler « maximum local » une extrémité du domaine.** En 8, h vaut 3, mais aucun intervalle ouvert contenant 8 n'est inclus dans [0, 8]. Avec la définition du cours, 0 et 8 ne portent pas d'extremum local.
:::

::: methode
1. Préciser toujours « absolu » ou « local ».
2. Pour l'absolu, comparer avec **toutes** les valeurs, extrémités comprises.
3. Pour le local, regarder seulement autour du point, à l'intérieur du domaine.
:::

La plus grande ou la plus petite valeur, même atteinte en une extrémité du domaine, est un extremum absolu.

::: verifie À toi : les extremums de g
g est définie sur [−1, 5]. Elle décroît de 6 à −2 sur [−1, 2], puis croît de −2 à 3 sur [2, 5]. Quels extremums absolus et locaux a-t-elle ?

---

Maximum absolu 6 en −1 et minimum absolu −2 en 2. Le minimum en 2 est aussi local. Il n'y a pas de maximum local : −1 et 5 sont des extrémités, et g ne change pas de sens ailleurs.
:::

::: retenir
Absolu : sur tout le domaine. Local : sur un intervalle ouvert contenant x₀.
:::

## 🔁 Fonctions périodiques

Un générateur produit un signal en dents de scie : u(t) = 2t pour t dans [0, 3[, puis le même motif recommence toutes les 3 secondes.
Comment connaître u(20) sans tracer sept motifs ?

::: definition
Soit f définie sur ℝ et T un réel strictement positif. f est **périodique de période T** si, pour tout réel x, f(x + T) = f(x).
:::

::: figure Signal u de période 3 : en t = 2, 5 et 8, la tension vaut 4 V
<svg viewBox="0 0 380 230">
<title>Signal u de période 3</title>
<line x1="30.0" y1="180.6" x2="360.0" y2="180.6" stroke="#0f172a" stroke-width="1.6"/><line x1="46.34" y1="202.0" x2="46.34" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="366.0,180.6 358.0,176.6 358.0,184.6" fill="#0f172a"/><polygon points="46.34,12.0 42.34,20.0 50.34,20.0" fill="#0f172a"/><line x1="111.68" y1="177.6" x2="111.68" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="111.68" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="144.36" y1="177.6" x2="144.36" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="144.36" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="209.7" y1="177.6" x2="209.7" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="209.7" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">5</text><line x1="242.38" y1="177.6" x2="242.38" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="242.38" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">6</text><line x1="307.72" y1="177.6" x2="307.72" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="307.72" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">8</text><line x1="340.4" y1="177.6" x2="340.4" y2="183.6" stroke="#0f172a" stroke-width="1.2"/><text x="340.4" y="195.6" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">9</text><line x1="43.34" y1="95.02" x2="49.34" y2="95.02" stroke="#0f172a" stroke-width="1.2"/><text x="39.34" y="98.52" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">4</text><line x1="43.34" y1="52.23" x2="49.34" y2="52.23" stroke="#0f172a" stroke-width="1.2"/><text x="39.34" y="55.73" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">6</text><text x="360" y="173.6" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">t (s)</text><text x="54.34" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">u (V)</text><polyline points="46.34,180.6 144.36,52.23" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="46.34" cy="180.6" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144.36" cy="52.23" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><polyline points="144.36,180.6 242.38,52.23" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="144.36" cy="180.6" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="242.38" cy="52.23" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><polyline points="242.38,180.6 340.4,52.23" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="242.38" cy="180.6" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="340.4" cy="52.23" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="46.34" y1="95.02" x2="307.72" y2="95.02" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="111.68" y1="180.6" x2="111.68" y2="95.02" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="111.68" cy="95.02" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><line x1="209.7" y1="180.6" x2="209.7" y2="95.02" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="209.7" cy="95.02" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><line x1="307.72" y1="180.6" x2="307.72" y2="95.02" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="307.72" cy="95.02" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/>
</svg>
:::

::: exemple Calculer u(20)

1. On écrit 20 comme un multiple de la période plus un reste : 20 = 6 × 3 + 2.
2. Six périodes ne changent pas la valeur : u(20) = u(2).
3. Sur [0, 3[, u(t) = 2t : u(20) = 4.

:::

::: piege
**Erreur : ajouter 6 fois quelque chose à la valeur.** La période s'ajoute à la **variable**, pas à l'image : u(t + 3) = u(t), et non u(t) + 3.
:::

::: propriete
Si f est périodique de période T, alors pour tout entier relatif k et tout réel x : f(x + kT) = f(x).
La courbe de f est conservée par la translation de vecteur kT i⃗.
:::

Pour tracer f, on trace un motif sur un intervalle de longueur T, l'**intervalle d'étude** ([0, T] ou [−T/2, T/2]), puis on le translate. Si f est de plus paire ou impaire, [0, T/2] suffit.

::: verifie À toi : un autre signal
v est périodique de période 4, et v(2) = 9. Calcule v(26) et v(−2).

---

26 = 6 × 4 + 2, donc v(26) = v(2) = 9. Et −2 = 2 − 4, donc v(−2) = v(2) = 9.
:::

::: retenir
f(x + kT) = f(x) : on ramène la variable dans un intervalle de longueur T.
:::

## 🔌 Périodes de sin(ax + b) et cos(ax + b)

La tension du secteur se modélise par u(t) = 325 sin(100πt), t en secondes.
Au bout de combien de temps le motif recommence-t-il ?

::: propriete
Pour a ≠ 0, les fonctions x ↦ sin(ax + b) et x ↦ cos(ax + b) sont périodiques de période
$$ T = 2π/|a| $$
:::

::: figure La tension u(t) = 325 sin(100πt) : deux motifs identiques entre 0 et 0,04 s
<svg viewBox="0 0 380 210">
<title>u(t) = 325 sin(100πt) sur deux périodes</title>
<line x1="34.0" y1="105.12" x2="350.0" y2="105.12" stroke="#0f172a" stroke-width="1.6"/><line x1="47.45" y1="182.0" x2="47.45" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polyline points="47.45,105.12 48.79,101.91 50.14,98.7 51.48,95.52 52.83,92.38 54.17,89.29 55.51,86.26 56.86,83.3 58.2,80.44 59.55,77.66 60.89,75.0 62.24,72.46 63.58,70.04 64.93,67.77 66.27,65.64 67.62,63.66 68.96,61.85 70.31,60.21 71.65,58.75 73.0,57.47 74.34,56.38 75.69,55.49 77.03,54.78 78.37,54.28 79.72,53.98 81.06,53.88 82.41,53.98 83.75,54.28 85.1,54.78 86.44,55.49 87.79,56.38 89.13,57.47 90.48,58.75 91.82,60.21 93.17,61.85 94.51,63.66 95.86,65.64 97.2,67.77 98.54,70.04 99.89,72.46 101.23,75.0 102.58,77.66 103.92,80.44 105.27,83.3 106.61,86.26 107.96,89.29 109.3,92.38 110.65,95.52 111.99,98.7 113.34,101.91 114.68,105.12 116.03,108.34 117.37,111.55 118.71,114.73 120.06,117.87 121.4,120.96 122.75,123.99 124.09,126.95 125.44,129.81 126.78,132.59 128.13,135.25 129.47,137.79 130.82,140.21 132.16,142.48 133.51,144.61 134.85,146.59 136.2,148.4 137.54,150.04 138.89,151.5 140.23,152.78 141.57,153.87 142.92,154.76 144.26,155.47 145.61,155.97 146.95,156.27 148.3,156.38 149.64,156.27 150.99,155.97 152.33,155.47 153.68,154.76 155.02,153.87 156.37,152.78 157.71,151.5 159.06,150.04 160.4,148.4 161.74,146.59 163.09,144.61 164.43,142.48 165.78,140.21 167.12,137.79 168.47,135.25 169.81,132.59 171.16,129.81 172.5,126.95 173.85,123.99 175.19,120.96 176.54,117.87 177.88,114.73 179.23,111.55 180.57,108.34 181.91,105.13 183.26,101.91 184.6,98.7 185.95,95.52 187.29,92.38 188.64,89.29 189.98,86.26 191.33,83.3 192.67,80.44 194.02,77.66 195.36,75.0 196.71,72.46 198.05,70.04 199.4,67.77 200.74,65.64 202.09,63.66 203.43,61.85 204.77,60.21 206.12,58.75 207.46,57.47 208.81,56.38 210.15,55.49 211.5,54.78 212.84,54.28 214.19,53.98 215.53,53.88 216.88,53.98 218.22,54.28 219.57,54.78 220.91,55.49 222.26,56.38 223.6,57.47 224.94,58.75 226.29,60.21 227.63,61.85 228.98,63.66 230.32,65.64 231.67,67.77 233.01,70.04 234.36,72.46 235.7,75.0 237.05,77.66 238.39,80.44 239.74,83.3 241.08,86.26 242.43,89.29 243.77,92.38 245.11,95.52 246.46,98.7 247.8,101.91 249.15,105.12 250.49,108.34 251.84,111.55 253.18,114.73 254.53,117.87 255.87,120.96 257.22,123.99 258.56,126.95 259.91,129.81 261.25,132.59 262.6,135.25 263.94,137.79 265.29,140.21 266.63,142.48 267.97,144.61 269.32,146.59 270.66,148.4 272.01,150.04 273.35,151.5 274.7,152.78 276.04,153.87 277.39,154.76 278.73,155.47 280.08,155.97 281.42,156.27 282.77,156.38 284.11,156.27 285.46,155.97 286.8,155.47 288.14,154.76 289.49,153.87 290.83,152.78 292.18,151.5 293.52,150.04 294.87,148.4 296.21,146.59 297.56,144.61 298.9,142.48 300.25,140.21 301.59,137.79 302.94,135.25 304.28,132.59 305.63,129.81 306.97,126.95 308.31,123.99 309.66,120.96 311.0,117.87 312.35,114.73 313.69,111.55 315.04,108.34 316.38,105.13" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="181.91" y1="108.2" x2="181.91" y2="102.05" stroke="#0f172a" stroke-width="1.6"/><text x="195.91" y="120.12" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">0,02</text><line x1="316.38" y1="108.2" x2="316.38" y2="102.05" stroke="#0f172a" stroke-width="1.6"/><text x="330.38" y="120.12" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">0,04</text><line x1="44.09" y1="53.88" x2="50.81" y2="53.88" stroke="#0f172a" stroke-width="1.6"/><text x="42.45" y="57.38" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">325</text><line x1="44.09" y1="156.38" x2="50.81" y2="156.38" stroke="#0f172a" stroke-width="1.6"/><text x="42.45" y="159.88" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−325</text><line x1="81.06" y1="38.5" x2="215.53" y2="38.5" stroke="#d97706" stroke-width="1.8"/><line x1="81.06" y1="53.88" x2="81.06" y2="38.5" stroke="#d97706" stroke-width="1" stroke-dasharray="3 3"/><line x1="215.53" y1="53.88" x2="215.53" y2="38.5" stroke="#d97706" stroke-width="1" stroke-dasharray="3 3"/><text x="148.3" y="32.5" text-anchor="middle" fill="#d97706" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">une période</text><text x="350.0" y="97.12" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">t (s)</text><text x="55.45" y="24.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">u (V)</text>
</svg>
:::

::: exemple La tension du secteur

1. Ici a = 100π et b = 0.
2. T = 2π/(100π) = 0,02 s : on divise par |a|.
3. En une seconde, le motif se répète 1/0,02 = 50 fois : c'est une fréquence de 50 Hz.
4. Contrôle : u(t + 0,02) = 325 sin(100πt + 2π) = u(t).

:::

::: exemple Un coefficient négatif

1. Pour f(x) = cos(−3x + 1), a = −3 : on prend |a| = 3.
2. La période est 2π/3. Le terme b = 1 déplace la courbe sans changer la période.

:::

::: piege
**Erreur : multiplier 2π par a.** Plus a est grand, plus le signal oscille vite, donc plus la période est **courte**. On divise : T = 2π/|a|.
:::

::: verifie À toi : une période
Donne la période de g(x) = sin(x/2 + 3).

---

a = 1/2, donc T = 2π/(1/2) = 4π. Le terme 3 n'intervient pas.
:::

::: retenir
La période de sin(ax + b) ou cos(ax + b) vaut 2π/|a|.
:::

## 📏 Fonctions affines par intervalles

Un montage délivre g(x) = 2|x + 1| − x. La valeur absolue change de formule selon le signe de x + 1.
Comment tracer cette courbe et compter les solutions de g(x) = m ?

::: definition
f est **affine par intervalles** si son domaine est une réunion d'intervalles sur chacun desquels f(x) est de la forme ax + b.
:::

::: figure Courbe de g(x) = 2|x + 1| − x : deux demi-droites de même origine (−1, 1), coupées deux fois par la droite y = 3
<svg viewBox="0 0 340 260">
<title>Courbe de g(x) = 2|x + 1| − x</title>
<line x1="30.0" y1="206.52" x2="320.0" y2="206.52" stroke="#0f172a" stroke-width="1.6"/><line x1="175.0" y1="232.0" x2="175.0" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="326.0,206.52 318.0,202.52 318.0,210.52" fill="#0f172a"/><polygon points="175.0,12.0 171.0,20.0 179.0,20.0" fill="#0f172a"/><line x1="54.17" y1="203.52" x2="54.17" y2="209.52" stroke="#0f172a" stroke-width="1.2"/><text x="54.17" y="221.52" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−3</text><line x1="134.72" y1="203.52" x2="134.72" y2="209.52" stroke="#0f172a" stroke-width="1.2"/><text x="134.72" y="221.52" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−1</text><line x1="215.28" y1="203.52" x2="215.28" y2="209.52" stroke="#0f172a" stroke-width="1.2"/><text x="215.28" y="221.52" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="295.83" y1="203.52" x2="295.83" y2="209.52" stroke="#0f172a" stroke-width="1.2"/><text x="295.83" y="221.52" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="172.0" y1="181.05" x2="178.0" y2="181.05" stroke="#0f172a" stroke-width="1.2"/><text x="182.0" y="184.55" text-anchor="start" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="172.0" y1="130.1" x2="178.0" y2="130.1" stroke="#0f172a" stroke-width="1.2"/><text x="168.0" y="126.1" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="172.0" y1="79.14" x2="178.0" y2="79.14" stroke="#0f172a" stroke-width="1.2"/><text x="168.0" y="82.64" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">5</text><text x="330.0" y="199.52" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">x</text><text x="183.0" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">y</text><polyline points="62.22,43.48 134.72,181.05 307.92,71.5" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="38.06" y1="130.1" x2="311.94" y2="130.1" stroke="#d97706" stroke-width="2" stroke-dasharray="6 4"/><text x="311.94" y="144.1" text-anchor="end" fill="#d97706" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">y = 3</text><line x1="134.72" y1="206.52" x2="134.72" y2="181.05" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="175.0" y1="181.05" x2="134.72" y2="181.05" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="134.72" cy="181.05" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="107.87" cy="130.1" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/><circle cx="215.28" cy="130.1" r="3.8" fill="#d97706" stroke="#d97706" stroke-width="1.6"/>
</svg>
:::

::: exemple Étudier g(x) = 2|x + 1| − x

1. Si x ≥ −1, |x + 1| = x + 1 : g(x) = x + 2.
2. Si x ≤ −1, |x + 1| = −x − 1 : g(x) = −3x − 2.
3. Le coefficient de x est −3 < 0 puis 1 > 0 : g décroît sur ]−∞, −1] puis croît sur [−1, +∞[.
4. g(−1) = 1 est le minimum absolu de g.
5. g(x) = m a donc 0 solution si m < 1, 1 solution si m = 1, 2 solutions si m > 1.

:::

::: piege
**Erreur : garder x + 1 pour |x + 1| quel que soit x.** En x = −3, |x + 1| = 2 et non −2. On teste le signe de l'intérieur avant d'enlever les barres.
:::

::: propriete
La courbe d'une fonction affine par intervalles est une réunion de **segments** ou de **demi-droites**. Sur chaque morceau, le signe de a donne le sens de variation.
:::

Aux points de raccord, on calcule la valeur avec la formule qui inclut la borne.

::: verifie À toi : un autre montage
Écris r(x) = |x − 3| + x sans valeur absolue.

---

Si x ≥ 3 : r(x) = 2x − 3. Si x < 3 : r(x) = 3 − x + x = 3. La fonction est constante, puis croissante.
:::

::: retenir
On découpe selon le signe de chaque valeur absolue, puis on étudie chaque morceau.
:::

## 🧱 La partie entière

On découpe un câble de 17,6 m en tronçons de 1 m. Combien de tronçons entiers obtient-on ?
Et que vaut « la partie entière » d'un nombre négatif ?

::: definition
Pour tout réel x, il existe un entier relatif n unique tel que n ≤ x < n + 1 (résultat admis). Cet entier est la **partie entière** de x, notée E(x). La **partie décimale** est d(x) = x − E(x), élément de [0, 1[.
:::

::: figure La fonction E sur [−2, 3[ : des paliers d'un entier à l'autre, point plein à gauche et point vide à droite
<svg viewBox="0 0 330 260">
<title>Courbe de la fonction partie entière sur [−2, 3[</title>
<line x1="30.0" y1="141.21" x2="310.0" y2="141.21" stroke="#0f172a" stroke-width="1.6"/><line x1="140.3" y1="232.0" x2="140.3" y2="18.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="316.0,141.21 308.0,137.21 308.0,145.21" fill="#0f172a"/><polygon points="140.3,12.0 136.3,20.0 144.3,20.0" fill="#0f172a"/><line x1="55.45" y1="138.21" x2="55.45" y2="144.21" stroke="#0f172a" stroke-width="1.2"/><text x="55.45" y="156.21" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−2</text><line x1="97.88" y1="138.21" x2="97.88" y2="144.21" stroke="#0f172a" stroke-width="1.2"/><text x="97.88" y="156.21" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−1</text><line x1="182.73" y1="138.21" x2="182.73" y2="144.21" stroke="#0f172a" stroke-width="1.2"/><text x="182.73" y="156.21" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="225.15" y1="138.21" x2="225.15" y2="144.21" stroke="#0f172a" stroke-width="1.2"/><text x="225.15" y="156.21" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><line x1="267.58" y1="138.21" x2="267.58" y2="144.21" stroke="#0f172a" stroke-width="1.2"/><text x="267.58" y="156.21" text-anchor="middle" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">3</text><line x1="137.3" y1="206.06" x2="143.3" y2="206.06" stroke="#0f172a" stroke-width="1.2"/><text x="133.3" y="209.56" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−2</text><line x1="137.3" y1="173.64" x2="143.3" y2="173.64" stroke="#0f172a" stroke-width="1.2"/><text x="148.3" y="177.14" text-anchor="start" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">−1</text><line x1="137.3" y1="108.79" x2="143.3" y2="108.79" stroke="#0f172a" stroke-width="1.2"/><text x="133.3" y="112.29" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">1</text><line x1="137.3" y1="76.36" x2="143.3" y2="76.36" stroke="#0f172a" stroke-width="1.2"/><text x="133.3" y="79.86" text-anchor="end" fill="#0f172a" font-size="10" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">2</text><text x="320.0" y="134.21" text-anchor="middle" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">x</text><text x="148.3" y="16.0" text-anchor="start" fill="#0f172a" font-size="11" paint-order="stroke" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round">y</text><line x1="55.45" y1="206.06" x2="97.88" y2="206.06" stroke="#0f6e56" stroke-width="3"/><circle cx="55.45" cy="206.06" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="97.88" cy="206.06" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="97.88" y1="173.64" x2="140.3" y2="173.64" stroke="#0f6e56" stroke-width="3"/><circle cx="97.88" cy="173.64" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="140.3" cy="173.64" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.3" y1="141.21" x2="182.73" y2="141.21" stroke="#0f6e56" stroke-width="3"/><circle cx="140.3" cy="141.21" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="182.73" cy="141.21" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="182.73" y1="108.79" x2="225.15" y2="108.79" stroke="#0f6e56" stroke-width="3"/><circle cx="182.73" cy="108.79" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="225.15" cy="108.79" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="225.15" y1="76.36" x2="267.58" y2="76.36" stroke="#0f6e56" stroke-width="3"/><circle cx="225.15" cy="76.36" r="3.8" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="267.58" cy="76.36" r="3.8" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/>
</svg>
:::

::: exemple Le câble, puis un nombre négatif

1. 17 ≤ 17,6 < 18 : E(17,6) = 17, soit 17 tronçons entiers.
2. d(17,6) = 0,6 : il reste 0,6 m.
3. Pour −3,4 : on a −4 ≤ −3,4 < −3, donc E(−3,4) = −4.
4. La partie décimale vaut alors −3,4 − (−4) = 0,6.

:::

::: piege
**Erreur : écrire E(−3,4) = −3.** « Supprimer les chiffres après la virgule » ne marche que pour les positifs et les entiers. E(x) est l'entier immédiatement **inférieur ou égal** à x, donc −4.
:::

::: propriete
Pour tout réel x : E(x + 1) = E(x) + 1. La fonction x ↦ x − E(x) est périodique de période 1.
:::

En effet, n ≤ x < n + 1 donne n + 1 ≤ x + 1 < n + 2. Sur [0, 1[, x − E(x) = x. Cas limite : si x est entier, E(x) = x et d(x) = 0.

::: verifie À toi : des racines
Calcule E(√20) puis E(−√20).

---

4 ≤ √20 < 5 donne E(√20) = 4. Comme −5 ≤ −√20 < −4, E(−√20) = −5.
:::

::: retenir
E(x) est l'entier n tel que n ≤ x < n + 1 ; la partie décimale est x − E(x).
:::

> 🏆 Tu sais décrire une fonction avant de la calculer : domaine, variations, symétries, extremums, période. Prochaine étape : ce qu'elle devient près d'une valeur, avec les limites.
