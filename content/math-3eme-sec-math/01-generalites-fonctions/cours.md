# 🧭 Généralités sur les fonctions

> 💡 « Une courbe se lit comme une carte : on y voit où l'on monte, où l'on descend, et jusqu'où. »

Ce chapitre reprend les fonctions de la deuxième année et ajoute de nouveaux outils : restriction, bornes, partie entière, racine d'une fonction et opérations. Dans tout le cours, le plan est muni d'un repère (O, i⃗, j⃗). Une **fonction** f associe à chaque réel x de son **ensemble de définition** D un seul réel f(x). Sa **courbe représentative** C est l'ensemble des points M(x, f(x)) avec x dans D.

## ↗️ Lire une courbe et ses variations

Voici la courbe d'une fonction f définie sur [−2, 4].
Sur quels intervalles la courbe monte-t-elle, et sur lesquels descend-elle ?

::: figure La courbe monte de x = −2 à x = 0, descend jusqu'à x = 2, puis remonte jusqu'à x = 4
<svg viewBox="0 0 288 250"><title>Courbe d'une fonction f définie sur [−2, 4] passant par (−2, −2), (0, 3), (2, −1) et (4, 2)</title><line x1="20" y1="230" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="230" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="230" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="230" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="230" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="230" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="230" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="230" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="230" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="230" x2="260" y2="230" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="200" x2="260" y2="200" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="170" x2="260" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="260" y2="140" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="110" x2="260" y2="110" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="80" x2="260" y2="80" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="50" x2="260" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="260" y2="140" stroke="#0f172a" stroke-width="1.4"/><line x1="110" y1="230" x2="110" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,140 258,136 258,144" fill="#0f172a"/><polygon points="110,13 106,22 114,22" fill="#0f172a"/><polyline points="50,200 51.5,199.8 53,199.1 54.5,197.9 56,196.3 57.5,194.3 59,191.8 60.5,188.9 62,185.7 63.5,182 65,178 66.5,173.7 68,169.1 69.5,164.2 71,159 72.5,153.7 74,148.2 75.5,142.5 77,136.7 78.5,130.9 80,125 81.5,119.1 83,113.3 84.5,107.5 86,101.8 87.5,96.3 89,91 90.5,85.8 92,80.9 93.5,76.3 95,72 96.5,68 98,64.3 99.5,61.1 101,58.2 102.5,55.7 104,53.7 105.5,52.1 107,50.9 108.5,50.2 110,50" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="110,50 111.5,50.2 113,50.7 114.5,51.7 116,52.9 117.5,54.6 119,56.5 120.5,58.8 122,61.5 123.5,64.4 125,67.6 126.5,71 128,74.7 129.5,78.7 131,82.8 132.5,87 134,91.5 135.5,96 137,100.6 138.5,105.3 140,110 141.5,114.7 143,119.4 144.5,124 146,128.5 147.5,133 149,137.2 150.5,141.3 152,145.3 153.5,149 155,152.4 156.5,155.6 158,158.5 159.5,161.2 161,163.5 162.5,165.4 164,167.1 165.5,168.3 167,169.3 168.5,169.8 170,170" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="170,170 171.5,169.9 173,169.4 174.5,168.8 176,167.8 177.5,166.6 179,165.1 180.5,163.4 182,161.4 183.5,159.2 185,156.8 186.5,154.2 188,151.5 189.5,148.5 191,145.4 192.5,142.2 194,138.9 195.5,135.5 197,132 198.5,128.5 200,125 201.5,121.5 203,118 204.5,114.5 206,111.1 207.5,107.8 209,104.6 210.5,101.5 212,98.5 213.5,95.8 215,93.2 216.5,90.8 218,88.6 219.5,86.6 221,84.9 222.5,83.4 224,82.2 225.5,81.2 227,80.6 228.5,80.1 230,80" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="200" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="110" cy="50" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="170" cy="170" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="230" cy="80" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="50" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="170" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="230" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="104" y="204" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="104" y="174" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="104" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="104" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="104" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="102" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="260" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="121" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: definition
**Sens de variation** — Soit f définie sur un intervalle I, et a, b deux réels de I tels que a ≤ b. f est **croissante** sur I si l'on a toujours f(a) ≤ f(b). Elle est **décroissante** si l'on a toujours f(a) ≥ f(b). Elle est **constante** si toutes les images sont égales. Une fonction **monotone** sur I est croissante sur I ou décroissante sur I.
:::

::: exemple Variations et lectures sur la figure

1. f est croissante sur [−2, 0] et sur [2, 4], car la courbe y monte.
2. f est décroissante sur [0, 2], car la courbe y descend.
3. Sur [0, 2], on a 0,5 ≤ 1,5, donc f(0,5) ≥ f(1,5) : la fonction décroissante renverse l'ordre.
4. La droite y = 1 coupe la courbe trois fois, donc l'équation f(x) = 1 a trois solutions.

:::

> ⚠️ Piège classique : « f est décroissante, donc f(x) est négatif ». Les variations donnent le sens de la courbe, pas son signe. Sur la figure, f descend entre 0 et 1 alors que f(x) y reste positif.

::: propriete
**Lectures graphiques** — Les solutions de f(x) = g(x) sont les **abscisses** des points communs aux courbes de f et de g. Celles de f(x) > g(x) sont les abscisses où la courbe de f est au-dessus de celle de g.
:::

::: verifie À toi : comparer sans calculer
Avec la même courbe, compare f(2,5) et f(3,5).

---

Les réels 2,5 et 3,5 sont dans [2, 4], où f est croissante. Comme 2,5 ≤ 3,5, on a f(2,5) ≤ f(3,5).
:::

::: retenir
Fonction croissante : elle conserve l'ordre. Fonction décroissante : elle le renverse.
:::

## 🔁 Construire une courbe à partir d'une autre

La courbe d'une fonction f est tracée.
Peut-on obtenir les courbes de −f, de 2f ou de la fonction x ↦ |f(x)| sans nouveau tableau de valeurs ?

::: propriete
**Courbes déduites** (rappel) — On part de la courbe de f.
- x ↦ −f(x) : symétrie par rapport à l'axe des abscisses (repère orthogonal).
- x ↦ |f(x)| : on garde ce qui est au-dessus de l'axe des abscisses et on symétrise ce qui est au-dessous.
- x ↦ 2f(x) : chaque ordonnée est multipliée par 2.
- x ↦ f(x − a) + b : translation de vecteur a·i⃗ + b·j⃗.
:::

::: figure La partie de la courbe de f située sous l'axe (en pointillés) se replie au-dessus ; le reste ne bouge pas
<svg viewBox="0 0 288 250"><title>Courbe de f en ligne brisée et courbe de la valeur absolue de f</title><line x1="20" y1="230" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="230" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="230" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="230" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="230" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="230" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="230" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="230" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="230" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="230" x2="260" y2="230" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="200" x2="260" y2="200" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="170" x2="260" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="260" y2="140" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="110" x2="260" y2="110" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="80" x2="260" y2="80" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="50" x2="260" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="260" y2="140" stroke="#0f172a" stroke-width="1.4"/><line x1="140" y1="230" x2="140" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,140 258,136 258,144" fill="#0f172a"/><polygon points="140,13 136,22 144,22" fill="#0f172a"/><polyline points="50,80 80,140 110,80 170,140 230,50" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polyline points="80,140 110,200 170,140" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><circle cx="50" cy="80" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="230" cy="50" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="110" cy="200" r="4" fill="#94a3b8" stroke="#94a3b8" stroke-width="2"/><circle cx="110" cy="80" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="110" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">|f|</text><text x="110" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="50" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><text x="110" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="170" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="230" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="134" y="204" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="134" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="134" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="134" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="132" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="260" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="151" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple De la parabole y = x² à la courbe de g(x) = x² + 6x + 5

1. On écrit g sous forme canonique : g(x) = (x + 3)² − 4, car (x + 3)² = x² + 6x + 9.
2. On lit a = −3 et b = −4, puisque x + 3 = x − (−3).
3. La courbe de g est l'image de la parabole y = x² par la translation de vecteur −3·i⃗ − 4·j⃗.
4. Son point le plus bas est donc S(−3, −4).

:::

> ⚠️ Piège classique : pour tracer |f|, symétriser toute la courbe. Les parties déjà au-dessus de l'axe ne bougent pas, car là |f(x)| = f(x).

::: propriete
**Et les variations ?** Sur un intervalle où f est croissante, −f est décroissante et 2f reste croissante. Pour |f|, il faut aussi regarder le signe de f : là où f est négative, les variations sont renversées.
:::

::: verifie À toi : suivre un point
La courbe de f passe par A(4, −3). Par quel point passe celle de x ↦ 2f(x) ? Et celle de x ↦ f(x − 1) ?

---

Pour 2f, on double l'ordonnée : le point est (4, −6). Pour f(x − 1), on translate de i⃗ : le point est (5, −3), car en x = 5 on calcule f(4).
:::

::: retenir
−f retourne la courbe, |f| replie ce qui est sous l'axe, f(x − a) + b la translate de a·i⃗ + b·j⃗.
:::

## ⚖️ Fonctions paires, fonctions impaires

On ne trace la courbe d'une fonction que pour les x positifs.
Dans quels cas la moitié gauche se déduit-elle toute seule ?

::: definition
**Parité** — f, définie sur D, est **paire** si, pour tout x de D, −x appartient à D et f(−x) = f(x). Elle est **impaire** si, pour tout x de D, −x appartient à D et f(−x) = −f(x).
:::

Dans un repère orthogonal, f est paire si et seulement si sa courbe est symétrique par rapport à l'axe des ordonnées.

::: figure Fonction paire x ↦ x² − 2|x| : deux abscisses opposées donnent la même hauteur
<svg viewBox="0 0 216 180"><title>Courbe d'une fonction paire avec deux points d'abscisses opposées à la même hauteur</title><line x1="20" y1="160" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="48" y1="160" x2="48" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="76" y1="160" x2="76" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="104" y1="160" x2="104" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="132" y1="160" x2="132" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="160" y1="160" x2="160" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="188" y1="160" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="160" x2="188" y2="160" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="132" x2="188" y2="132" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="188" y2="104" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="76" x2="188" y2="76" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="48" x2="188" y2="48" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="188" y2="104" stroke="#0f172a" stroke-width="1.4"/><line x1="104" y1="160" x2="104" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="195,104 186,100 186,108" fill="#0f172a"/><polygon points="104,13 100,22 108,22" fill="#0f172a"/><polyline points="20,20 21.4,25.5 22.8,30.9 24.2,36.2 25.6,41.3 27,46.2 28.4,51.1 29.8,55.8 31.2,60.3 32.6,64.7 34,69 35.4,73.1 36.8,77.1 38.2,81 39.6,84.7 41,88.2 42.4,91.7 43.8,95 45.2,98.1 46.6,101.1 48,104 49.4,106.7 50.8,109.3 52.2,111.8 53.6,114.1 55,116.2 56.4,118.3 57.8,120.2 59.2,121.9 60.6,123.5 62,125 63.4,126.3 64.8,127.5 66.2,128.6 67.6,129.5 69,130.2 70.4,130.9 71.8,131.4 73.2,131.7 74.6,131.9 76,132 77.4,131.9 78.8,131.7 80.2,131.4 81.6,130.9 83,130.2 84.4,129.5 85.8,128.6 87.2,127.5 88.6,126.3 90,125 91.4,123.5 92.8,121.9 94.2,120.2 95.6,118.3 97,116.2 98.4,114.1 99.8,111.8 101.2,109.3 102.6,106.7 104,104" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="104,104 105.4,106.7 106.8,109.3 108.2,111.8 109.6,114.1 111,116.2 112.4,118.3 113.8,120.2 115.2,121.9 116.6,123.5 118,125 119.4,126.3 120.8,127.5 122.2,128.6 123.6,129.5 125,130.2 126.4,130.9 127.8,131.4 129.2,131.7 130.6,131.9 132,132 133.4,131.9 134.8,131.7 136.2,131.4 137.6,130.9 139,130.2 140.4,129.5 141.8,128.6 143.2,127.5 144.6,126.3 146,125 147.4,123.5 148.8,121.9 150.2,120.2 151.6,118.3 153,116.2 154.4,114.1 155.8,111.8 157.2,109.3 158.6,106.7 160,104 161.4,101.1 162.8,98.1 164.2,95 165.6,91.7 167,88.2 168.4,84.7 169.8,81 171.2,77.1 172.6,73.1 174,69 175.4,64.7 176.8,60.3 178.2,55.8 179.6,51.1 181,46.2 182.4,41.3 183.8,36.2 185.2,30.9 186.6,25.5 188,20" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="34" cy="69" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="174" cy="69" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><line x1="34" y1="69" x2="174" y2="69" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><text x="39" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="169" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="98" y="136" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="98" y="80" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="98" y="52" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="96" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="188" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="115" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

Dans un repère (O, i⃗, j⃗), f est impaire si et seulement si sa courbe est symétrique par rapport à l'origine O.

::: figure Fonction impaire x ↦ 3x/(x² + 1) : O est le milieu du segment qui joint les deux points marqués
<svg viewBox="0 0 216 208"><title>Courbe d'une fonction impaire avec deux points symétriques par rapport à O</title><line x1="20" y1="188" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="48" y1="188" x2="48" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="76" y1="188" x2="76" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="104" y1="188" x2="104" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="132" y1="188" x2="132" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="160" y1="188" x2="160" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="188" y1="188" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="188" x2="188" y2="188" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="160" x2="188" y2="160" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="132" x2="188" y2="132" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="188" y2="104" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="76" x2="188" y2="76" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="48" x2="188" y2="48" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="188" y2="104" stroke="#0f172a" stroke-width="1.4"/><line x1="104" y1="188" x2="104" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="195,104 186,100 186,108" fill="#0f172a"/><polygon points="104,13 100,22 108,22" fill="#0f172a"/><polyline points="20,129.2 21.7,129.6 23.4,130 25,130.5 26.7,130.9 28.4,131.4 30.1,131.8 31.8,132.3 33.4,132.8 35.1,133.3 36.8,133.8 38.5,134.4 40.2,134.9 41.8,135.5 43.5,136 45.2,136.6 46.9,137.2 48.6,137.8 50.2,138.4 51.9,139 53.6,139.7 55.3,140.3 57,140.9 58.6,141.5 60.3,142.2 62,142.8 63.7,143.4 65.4,143.9 67,144.4 68.7,144.9 70.4,145.3 72.1,145.6 73.8,145.9 75.4,146 77.1,146 78.8,145.8 80.5,145.4 82.2,144.7 83.8,143.8 85.5,142.6 87.2,141.1 88.9,139.1 90.6,136.8 92.2,134 93.9,130.8 95.6,127.1 97.3,123.1 99,118.6 100.6,113.9 102.3,109 104,104 105.7,99 107.4,94.1 109,89.4 110.7,84.9 112.4,80.9 114.1,77.2 115.8,74 117.4,71.2 119.1,68.9 120.8,66.9 122.5,65.4 124.2,64.2 125.8,63.3 127.5,62.6 129.2,62.2 130.9,62 132.6,62 134.2,62.1 135.9,62.4 137.6,62.7 139.3,63.1 141,63.6 142.6,64.1 144.3,64.6 146,65.2 147.7,65.8 149.4,66.5 151,67.1 152.7,67.7 154.4,68.3 156.1,69 157.8,69.6 159.4,70.2 161.1,70.8 162.8,71.4 164.5,72 166.2,72.5 167.8,73.1 169.5,73.6 171.2,74.2 172.9,74.7 174.6,75.2 176.2,75.7 177.9,76.2 179.6,76.6 181.3,77.1 183,77.5 184.6,78 186.3,78.4 188,78.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="48" cy="137.6" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="160" cy="70.4" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><line x1="48" y1="137.6" x2="160" y2="70.4" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><text x="48" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="160" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="98" y="164" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="98" y="52" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="96" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="188" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="115" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Étudier la parité de k(x) = x³ − 5x sur ℝ

1. ℝ est symétrique : si x est un réel, −x en est un aussi.
2. k(−x) = (−x)³ − 5(−x) = −x³ + 5x, car un cube garde le signe.
3. −x³ + 5x = −k(x), donc k est impaire.
4. En particulier, k(0) = −k(0), donc k(0) = 0.

:::

> ⚠️ Piège classique : calculer f(−x) sans regarder D. La fonction x ↦ x² définie sur [−2, 3] n'est ni paire ni impaire : 3 appartient à D, mais pas −3.

::: propriete
**Cas limites** — Une fonction impaire définie en 0 vérifie f(0) = 0. Une fonction paire n'a pas cette obligation : x ↦ x² + 1 vaut 1 en 0. La plupart des fonctions ne sont ni paires ni impaires.
:::

::: verifie À toi : avec une valeur absolue
Étudie la parité de h(x) = x·|x| sur ℝ.

---

ℝ est symétrique et h(−x) = (−x)·|−x| = −x·|x| = −h(x), car |−x| = |x|. Donc h est impaire.
:::

::: retenir
D'abord D symétrique, ensuite f(−x) : f(x) si f est paire, −f(x) si f est impaire.
:::

## ✂️ Restriction et fonctions affines par intervalles

Une citerne contient 20 L. On la remplit pendant 4 minutes, on attend 2 minutes, puis on la vide en 2 minutes.
Le volume v(t) suit-il une seule formule affine ?

::: figure Trois segments, donc trois formules affines : montée, palier, descente
<svg viewBox="-14 0 332 238"><title>Volume d'eau d'une citerne : de 20 à 80 litres entre 0 et 4, constant jusqu'à 6, puis nul à 8</title><line x1="20" y1="218" x2="290" y2="218" stroke="#0f172a" stroke-width="1.4"/><line x1="20" y1="218" x2="20" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="297,218 288,214 288,222" fill="#0f172a"/><polygon points="20,13 16,22 24,22" fill="#0f172a"/><line x1="20" y1="174" x2="24.5" y2="174" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><text x="14" y="178" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="20" y1="42" x2="140" y2="42" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><text x="14" y="46" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><line x1="140" y1="218" x2="140" y2="42" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="200" y1="218" x2="200" y2="42" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><polyline points="20,174 140,42 200,42 260,218" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="20" cy="174" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="140" cy="42" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="200" cy="42" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="260" cy="218" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="80" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="140" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="200" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="260" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="12" y="232" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="290" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="31" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

::: definition
**Restriction** — Soit f définie sur E et D une partie de E. La **restriction** de f à D est la fonction g définie sur D par g(x) = f(x), pour tout x de D. Sa courbe est la partie de la courbe de f formée des points d'abscisses dans D.
**Fonction affine par intervalles** — fonction définie sur une réunion d'intervalles, dont la restriction à chacun d'eux est affine.
:::

::: exemple Le volume de la citerne

1. Sur [0, 4], v passe de 20 à 80 : v(t) = 15t + 20, car le débit est de 60/4 = 15 L par minute.
2. Sur [4, 6], rien ne bouge : v(t) = 80.
3. Sur [6, 8], v passe de 80 à 0 : v(t) = −40(t − 8), car elle s'annule en 8 et perd 40 L par minute.
4. v est donc affine par intervalles, et sa restriction à [4, 6] est constante.

:::

> ⚠️ Piège classique : enlever les barres d'une valeur absolue sans étudier le signe. |x − 1| vaut x − 1 seulement si x ≥ 1 ; sinon il vaut 1 − x.

::: methode
**Écrire sans valeur absolue** — Cherche où chaque expression entre barres s'annule, découpe ℝ à ces réels, puis étudie le signe sur chaque intervalle. Exemple avec f(x) = |x − 1| + x :
- si x ≤ 1 : f(x) = 1 − x + x = 1 ;
- si x ≥ 1 : f(x) = x − 1 + x = 2x − 1.
:::

::: verifie À toi : deux formules
Écris sans valeur absolue g(x) = |x + 4| − 2x.

---

x + 4 s'annule en −4. Si x ≥ −4, g(x) = x + 4 − 2x = 4 − x. Si x ≤ −4, g(x) = −x − 4 − 2x = −3x − 4.
:::

::: retenir
Une restriction garde la formule et réduit l'ensemble ; affine par intervalles : une formule affine sur chaque morceau.
:::

## 🪜 La fonction partie entière

Avec 7,6 m de ruban, combien de morceaux entiers de 1 m peut-on couper ?
Et comment définir ce « nombre entier en dessous » pour n'importe quel réel, même négatif ?

::: definition
**Partie entière** — La partie entière d'un réel x, notée **E(x)**, est le plus grand entier inférieur ou égal à x. Pour l'entier n tel que x appartient à [n, n+1[, on a E(x) = n.
:::

::: figure Sur [−2, 3[, des paliers d'une unité : point plein à gauche, point vide à droite
<svg viewBox="0 0 286 220"><title>Courbe en escalier de la fonction partie entière sur [−2, 3[</title><line x1="20" y1="200" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="200" x2="54" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="88" y1="200" x2="88" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="122" y1="200" x2="122" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="156" y1="200" x2="156" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="190" y1="200" x2="190" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="224" y1="200" x2="224" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="258" y1="200" x2="258" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="200" x2="258" y2="200" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="170" x2="258" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="258" y2="140" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="110" x2="258" y2="110" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="80" x2="258" y2="80" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="50" x2="258" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="258" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="110" x2="258" y2="110" stroke="#0f172a" stroke-width="1.4"/><line x1="122" y1="200" x2="122" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="265,110 256,106 256,114" fill="#0f172a"/><polygon points="122,13 118,22 126,22" fill="#0f172a"/><line x1="54" y1="170" x2="88" y2="170" stroke="#0f6e56" stroke-width="3"/><circle cx="54" cy="170" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="88" cy="170" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><line x1="88" y1="140" x2="122" y2="140" stroke="#0f6e56" stroke-width="3"/><circle cx="88" cy="140" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="122" cy="140" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><line x1="122" y1="110" x2="156" y2="110" stroke="#0f6e56" stroke-width="3"/><circle cx="122" cy="110" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="156" cy="110" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><line x1="156" y1="80" x2="190" y2="80" stroke="#0f6e56" stroke-width="3"/><circle cx="156" cy="80" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="190" cy="80" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><line x1="190" y1="50" x2="224" y2="50" stroke="#0f6e56" stroke-width="3"/><circle cx="190" cy="50" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="224" cy="50" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><text x="54" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="88" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="156" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="190" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="224" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="116" y="174" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="130" y="144" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="116" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="116" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="114" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="258" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="133" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Trois parties entières

1. 7 ≤ 7,6 < 8, donc E(7,6) = 7 : on coupe 7 morceaux.
2. −3 ≤ −2,4 < −2, donc E(−2,4) = −3, le plus grand entier sous −2,4.
3. 4 ≤ √20 < 5, car 16 ≤ 20 < 25 ; donc E(√20) = 4.

:::

> ⚠️ Piège classique : écrire E(−2,4) = −2 en « effaçant la virgule ». Or −2 est plus grand que −2,4 : il ne convient pas. La bonne valeur est −3.

::: propriete
**Encadrement** — Pour tout réel x : E(x) ≤ x < E(x) + 1. Si x est un entier, E(x) = x. La fonction partie entière est constante sur chaque intervalle [n, n+1[ : elle est donc affine par intervalles.
:::

::: verifie À toi : une équation
Quels sont les réels x tels que E(x) = −1 ?

---

E(x) = −1 signifie que −1 ≤ x < 0, par définition. L'ensemble des solutions est [−1, 0[.
:::

::: retenir
E(x) = n signifie n ≤ x < n + 1, avec n entier.
:::

## 🏔️ Maximum, minimum et bornes

La courbe de f(x) = 5/(1 + (x − 2)²) − 1 reste dans une bande horizontale.
Touche-t-elle les deux bords de cette bande ?

::: figure La courbe atteint la droite y = 4 en x = 2 ; elle s'approche de y = −1 sans jamais la toucher
<svg viewBox="0 0 348 250"><title>Courbe en cloche comprise entre les droites y = −1 et y = 4, touchant y = 4 au point d'abscisse 2</title><line x1="20" y1="230" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="230" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="230" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="230" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="230" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="230" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="230" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="230" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="230" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="290" y1="230" x2="290" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="320" y1="230" x2="320" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="230" x2="320" y2="230" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="200" x2="320" y2="200" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="170" x2="320" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="320" y2="140" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="110" x2="320" y2="110" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="80" x2="320" y2="80" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="50" x2="320" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="320" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="170" x2="320" y2="170" stroke="#0f172a" stroke-width="1.4"/><line x1="110" y1="230" x2="110" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="327,170 318,166 318,174" fill="#0f172a"/><polygon points="110,13 106,22 114,22" fill="#0f172a"/><line x1="20" y1="50" x2="320" y2="50" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="20" y1="200" x2="320" y2="200" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5 4"/><polyline points="20,194.2 21.5,194.1 23,194 24.5,193.9 26,193.8 27.5,193.6 29,193.5 30.5,193.4 32,193.2 33.5,193.1 35,192.9 36.5,192.8 38,192.6 39.5,192.5 41,192.3 42.5,192.1 44,192 45.5,191.8 47,191.6 48.5,191.4 50,191.2 51.5,191 53,190.7 54.5,190.5 56,190.3 57.5,190 59,189.8 60.5,189.5 62,189.3 63.5,189 65,188.7 66.5,188.4 68,188.1 69.5,187.7 71,187.4 72.5,187 74,186.7 75.5,186.3 77,185.9 78.5,185.4 80,185 81.5,184.5 83,184.1 84.5,183.6 86,183 87.5,182.5 89,181.9 90.5,181.3 92,180.7 93.5,180 95,179.3 96.5,178.6 98,177.8 99.5,177 101,176.2 102.5,175.3 104,174.3 105.5,173.3 107,172.3 108.5,171.2 110,170 111.5,168.8 113,167.5 114.5,166.1 116,164.6 117.5,163.1 119,161.4 120.5,159.7 122,157.9 123.5,155.9 125,153.8 126.5,151.7 128,149.3 129.5,146.9 131,144.2 132.5,141.5 134,138.5 135.5,135.4 137,132.1 138.5,128.7 140,125 141.5,121.2 143,117.1 144.5,112.9 146,108.5 147.5,104 149,99.3 150.5,94.6 152,89.7 153.5,84.8 155,80 156.5,75.3 158,70.7 159.5,66.4 161,62.4 162.5,58.8 164,55.8 165.5,53.3 167,51.5 168.5,50.4 170,50 171.5,50.4 173,51.5 174.5,53.3 176,55.8 177.5,58.8 179,62.4 180.5,66.4 182,70.7 183.5,75.3 185,80 186.5,84.8 188,89.7 189.5,94.6 191,99.3 192.5,104 194,108.5 195.5,112.9 197,117.1 198.5,121.2 200,125 201.5,128.7 203,132.1 204.5,135.4 206,138.5 207.5,141.5 209,144.2 210.5,146.9 212,149.3 213.5,151.7 215,153.8 216.5,155.9 218,157.9 219.5,159.7 221,161.4 222.5,163.1 224,164.6 225.5,166.1 227,167.5 228.5,168.8 230,170 231.5,171.2 233,172.3 234.5,173.3 236,174.3 237.5,175.3 239,176.2 240.5,177 242,177.8 243.5,178.6 245,179.3 246.5,180 248,180.7 249.5,181.3 251,181.9 252.5,182.5 254,183 255.5,183.6 257,184.1 258.5,184.5 260,185 261.5,185.4 263,185.9 264.5,186.3 266,186.7 267.5,187 269,187.4 270.5,187.7 272,188.1 273.5,188.4 275,188.7 276.5,189 278,189.3 279.5,189.5 281,189.8 282.5,190 284,190.3 285.5,190.5 287,190.7 288.5,191 290,191.2 291.5,191.4 293,191.6 294.5,191.8 296,192 297.5,192.1 299,192.3 300.5,192.5 302,192.6 303.5,192.8 305,192.9 306.5,193.1 308,193.2 309.5,193.4 311,193.5 312.5,193.6 314,193.8 315.5,193.9 317,194 318.5,194.1 320,194.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="170" cy="50" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><line x1="170" y1="170" x2="170" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><text x="278" y="43" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 4</text><text x="278" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = −1</text><text x="50" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="170" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="230" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="290" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="104" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="104" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="102" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="320" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="121" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: definition
**Maximum, minimum** — f admet un **maximum** sur D en x₀ si x₀ appartient à D et f(x) ≤ f(x₀) pour tout x de D ; f(x₀) est la valeur de ce maximum. Elle y admet un **minimum** si f(x₀) ≤ f(x) pour tout x de D.
**Bornes** — f est **majorée** sur D s'il existe un réel M tel que f(x) ≤ M, **minorée** s'il existe un réel m tel que m ≤ f(x), **bornée** si elle est les deux. M est alors un **majorant** de f, m un **minorant**.
:::

::: exemple Encadrer f(x) = 5/(1 + (x − 2)²) − 1 sur ℝ

1. 1 + (x − 2)² ≥ 1, car un carré est positif ou nul.
2. Donc 0 < 5/(1 + (x − 2)²) ≤ 5, car l'inverse renverse l'ordre des réels strictement positifs.
3. En retirant 1 : −1 < f(x) ≤ 4. La fonction est bornée.
4. f(2) = 4, donc 4 est le maximum, atteint en 2.
5. −1 est un minorant jamais atteint. Et f n'a pas de minimum : plus x s'éloigne de 2, plus f(x) diminue, donc aucune valeur n'est la plus petite.

:::

> ⚠️ Piège classique : appeler maximum n'importe quel majorant. Ici 10 majore f, mais f ne vaut jamais 10. Un maximum est un majorant **atteint**.

::: propriete
**Ce qu'il faut savoir** — Un majorant n'est pas unique : tout réel plus grand majore aussi. Une fonction qui a un maximum est majorée, mais pas forcément bornée : x ↦ −x² a un maximum sur ℝ et n'est pas minorée.
:::

::: verifie À toi : borner un quotient
Encadre g(x) = 3/(|x| + 1) sur ℝ. Admet-elle un maximum ? un minimum ?

---

|x| + 1 ≥ 1, donc 0 < g(x) ≤ 3. Le maximum est 3, atteint en 0. Il n'y a pas de minimum : g(x) reste strictement positif et s'approche de 0.
:::

::: retenir
Majorant : au-dessus de toutes les images. Maximum : un majorant qui est lui-même une image.
:::

## 🌱 La fonction x ↦ √(u(x))

Un carré a pour aire u(x). Son côté vaut √(u(x)).
Quand l'aire augmente, le côté augmente-t-il aussi ?

::: propriete
**Racine d'une fonction** — Soit u une fonction définie et **positive** sur un intervalle I.
- Si u est croissante sur I, alors √u est croissante sur I.
- Si u est décroissante sur I, alors √u est décroissante sur I.
- Si u est majorée sur I, alors √u est majorée sur I.
:::

La fonction x ↦ √(u(x)) existe pour les x où u(x) existe **et** u(x) ≥ 0.

::: figure La courbe de √u monte et descend sur les mêmes intervalles que celle de u (en pointillés)
<svg viewBox="0 0 276 268"><title>Courbes de u(x) = x(4 − x) et de sa racine carrée sur [0, 4], maximales au même réel 2</title><line x1="20" y1="248" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="58" y1="248" x2="58" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="96" y1="248" x2="96" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="134" y1="248" x2="134" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="172" y1="248" x2="172" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="210" y1="248" x2="210" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="248" y1="248" x2="248" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="248" x2="248" y2="248" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="210" x2="248" y2="210" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="172" x2="248" y2="172" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="134" x2="248" y2="134" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="96" x2="248" y2="96" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="58" x2="248" y2="58" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="248" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="210" x2="248" y2="210" stroke="#0f172a" stroke-width="1.4"/><line x1="58" y1="248" x2="58" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="255,210 246,206 246,214" fill="#0f172a"/><polygon points="58,13 54,22 62,22" fill="#0f172a"/><polyline points="58,210 59.9,202.5 61.8,195.2 63.7,188.1 65.6,181.1 67.5,174.4 69.4,167.8 71.3,161.5 73.2,155.3 75.1,149.3 77,143.5 78.9,137.9 80.8,132.5 82.7,127.3 84.6,122.2 86.5,117.4 88.4,112.7 90.3,108.3 92.2,104 94.1,99.9 96,96 97.9,92.3 99.8,88.8 101.7,85.5 103.6,82.3 105.5,79.4 107.4,76.6 109.3,74.1 111.2,71.7 113.1,69.5 115,67.5 116.9,65.7 118.8,64.1 120.7,62.7 122.6,61.4 124.5,60.4 126.4,59.5 128.3,58.9 130.2,58.4 132.1,58.1 134,58 135.9,58.1 137.8,58.4 139.7,58.9 141.6,59.5 143.5,60.4 145.4,61.4 147.3,62.7 149.2,64.1 151.1,65.7 153,67.5 154.9,69.5 156.8,71.7 158.7,74.1 160.6,76.6 162.5,79.4 164.4,82.3 166.3,85.5 168.2,88.8 170.1,92.3 172,96 173.9,99.9 175.8,104 177.7,108.3 179.6,112.7 181.5,117.4 183.4,122.2 185.3,127.3 187.2,132.5 189.1,137.9 191,143.5 192.9,149.3 194.8,155.3 196.7,161.5 198.6,167.8 200.5,174.4 202.4,181.1 204.3,188.1 206.2,195.2 208.1,202.5 210,210" fill="none" stroke="#94a3b8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><polyline points="58,210 58.8,199.3 59.5,194.9 60.3,191.5 61,188.7 61.8,186.3 62.6,184.1 63.3,182.1 64.1,180.2 64.8,178.5 65.6,176.9 66.4,175.3 67.1,173.9 67.9,172.5 68.6,171.2 69.4,170 70.2,168.8 70.9,167.6 71.7,166.5 72.4,165.4 73.2,164.4 74,163.4 74.7,162.4 75.5,161.5 76.2,160.6 77,159.7 77.8,158.9 78.5,158.1 79.3,157.3 80,156.5 80.8,155.7 81.6,155 82.3,154.3 83.1,153.6 83.8,152.9 84.6,152.2 85.4,151.6 86.1,151 86.9,150.4 87.6,149.8 88.4,149.2 89.2,148.6 89.9,148.1 90.7,147.6 91.4,147 92.2,146.5 93,146 93.7,145.6 94.5,145.1 95.2,144.6 96,144.2 96.8,143.7 97.5,143.3 98.3,142.9 99,142.5 99.8,142.1 100.6,141.8 101.3,141.4 102.1,141 102.8,140.7 103.6,140.3 104.4,140 105.1,139.7 105.9,139.4 106.6,139.1 107.4,138.8 108.2,138.5 108.9,138.3 109.7,138 110.4,137.7 111.2,137.5 112,137.3 112.7,137 113.5,136.8 114.2,136.6 115,136.4 115.8,136.2 116.5,136 117.3,135.9 118,135.7 118.8,135.5 119.6,135.4 120.3,135.2 121.1,135.1 121.8,135 122.6,134.9 123.4,134.7 124.1,134.6 124.9,134.5 125.6,134.5 126.4,134.4 127.2,134.3 127.9,134.2 128.7,134.2 129.4,134.1 130.2,134.1 131,134.1 131.7,134 132.5,134 133.2,134 134,134 134.8,134 135.5,134 136.3,134 137,134.1 137.8,134.1 138.6,134.1 139.3,134.2 140.1,134.2 140.8,134.3 141.6,134.4 142.4,134.5 143.1,134.5 143.9,134.6 144.6,134.7 145.4,134.9 146.2,135 146.9,135.1 147.7,135.2 148.4,135.4 149.2,135.5 150,135.7 150.7,135.9 151.5,136 152.2,136.2 153,136.4 153.8,136.6 154.5,136.8 155.3,137 156,137.3 156.8,137.5 157.6,137.7 158.3,138 159.1,138.3 159.8,138.5 160.6,138.8 161.4,139.1 162.1,139.4 162.9,139.7 163.6,140 164.4,140.3 165.2,140.7 165.9,141 166.7,141.4 167.4,141.8 168.2,142.1 169,142.5 169.7,142.9 170.5,143.3 171.2,143.7 172,144.2 172.8,144.6 173.5,145.1 174.3,145.6 175,146 175.8,146.5 176.6,147 177.3,147.6 178.1,148.1 178.8,148.6 179.6,149.2 180.4,149.8 181.1,150.4 181.9,151 182.6,151.6 183.4,152.2 184.2,152.9 184.9,153.6 185.7,154.3 186.4,155 187.2,155.7 188,156.5 188.7,157.3 189.5,158.1 190.2,158.9 191,159.7 191.8,160.6 192.5,161.5 193.3,162.4 194,163.4 194.8,164.4 195.6,165.4 196.3,166.5 197.1,167.6 197.8,168.8 198.6,170 199.4,171.2 200.1,172.5 200.9,173.9 201.6,175.3 202.4,176.9 203.2,178.5 203.9,180.2 204.7,182.1 205.4,184.1 206.2,186.3 207,188.7 207.7,191.5 208.5,194.9 209.2,199.3 210,210" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="134" cy="58" r="4" fill="#94a3b8" stroke="#94a3b8" stroke-width="2"/><circle cx="134" cy="134" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="134" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="148" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">√u</text><text x="96" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="134" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="172" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="210" y="225" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="52" y="176" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="52" y="138" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="52" y="100" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="52" y="62" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="50" y="224" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="248" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="69" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Étudier m(x) = √(x(4 − x))

1. m(x) existe si x(4 − x) ≥ 0, c'est-à-dire sur [0, 4], d'après le signe du trinôme.
2. u(x) = x(4 − x) = 4 − (x − 2)² croît sur [0, 2] et décroît sur [2, 4].
3. u est positive, donc m croît sur [0, 2] et décroît sur [2, 4].
4. u est majorée par 4, donc m est majorée par √4 = 2, atteint en 2.

:::

> ⚠️ Piège classique : appliquer le théorème là où u est négative. √u n'y existe pas, même si u a de belles variations. Commence toujours par résoudre u(x) ≥ 0.

::: propriete
**Autres ensembles de définition** — Pour 1/√(u(x)), il faut u(x) > 0. Pour √(x²), tout réel convient. Pour √(1/x), il faut x > 0.
:::

::: verifie À toi : une racine décroissante
Donne l'ensemble de définition et les variations de p(x) = √(6 − 2x).

---

Il faut 6 − 2x ≥ 0, donc x ≤ 3. Sur ]−∞, 3], la fonction affine 6 − 2x est positive et décroissante : p est décroissante.
:::

::: retenir
√u existe quand u ≥ 0 et varie dans le même sens que u.
:::

## ➕ Opérations sur les fonctions

Une entreprise connaît sa recette r(x) et son coût c(x) pour x objets.
Comment nommer la fonction qui donne le bénéfice, ou le coût par objet ?

::: definition
**Opérations** — f et g définies sur un même ensemble D, λ un réel. On définit sur D : (f + g)(x) = f(x) + g(x), (fg)(x) = f(x)·g(x), (λf)(x) = λ·f(x). Si g(x) ≠ 0 sur D, on définit aussi 1/g et f/g.
:::

::: exemple Avec f(x) = x² − 4 et g(x) = x + 1

1. (f + g)(x) = x² + x − 3, sur ℝ.
2. (3g)(x) = 3x + 3, sur ℝ.
3. (fg)(x) = (x² − 4)(x + 1), sur ℝ.
4. (f/g)(x) = (x² − 4)/(x + 1), sur ℝ \ {−1}, car g s'annule en −1.
5. (g/f)(x) n'existe pas en −2 ni en 2, car f s'y annule.

:::

> ⚠️ Piège classique : « le produit de deux fonctions croissantes est croissant ». La fonction x ↦ x est croissante sur ℝ, mais son carré x ↦ x² ne l'est pas.

::: propriete
**Somme de fonctions de même sens** — Si f et g sont croissantes sur I, alors f + g est croissante sur I. Si elles sont décroissantes, f + g est décroissante. Si les sens sont contraires, on ne peut pas conclure avec cette règle.
:::

::: propriete
**Parité et opérations** — La somme de deux fonctions paires est paire, celle de deux impaires est impaire. Le produit de deux fonctions de même parité est pair ; le produit d'une paire par une impaire est impair. (f et g ont ici le même ensemble de définition.)
:::

::: verifie À toi : une somme décroissante
Quel est le sens de variation de s(x) = 1/x − 3x sur ]0, +∞[ ?

---

x ↦ 1/x et x ↦ −3x sont toutes deux décroissantes sur ]0, +∞[. Leur somme s est donc décroissante sur cet intervalle.
:::

::: retenir
On opère image par image ; un quotient exclut les zéros du dénominateur ; deux fonctions de même sens ont une somme de même sens.
:::

> 🏆 Tu sais lire, découper, encadrer et combiner des fonctions. Passe aux missions.
