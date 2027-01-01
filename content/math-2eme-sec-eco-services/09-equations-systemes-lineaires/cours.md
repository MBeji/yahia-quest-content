# 🕸️ Équations et systèmes linéaires : le carrefour des contraintes

> 💡 « Une seule contrainte laisse toute une droite de possibilités ; une deuxième, bien choisie, n'en garde qu'un point. »

## 🎒 Une équation, deux inconnues : toute une droite

Nadia dépense exactement 30 DT en cahiers à 2 DT et en classeurs à 5 DT. Elle achète x cahiers et y classeurs.
A-t-elle un seul choix possible ?

::: definition
L'équation ax + by = c, où a et b sont deux réels **non tous les deux nuls** et où x et y sont deux inconnues réelles, est une **équation linéaire du premier degré à deux inconnues**.

Un couple (x ; y) qui rend l'égalité vraie est une **solution** de l'équation.
:::

::: figure La droite 2x + 5y = 30 et les quatre achats possibles de Nadia
<svg viewBox="0 0 320 200"><title>Droite d&#x27;équation 2x + 5y = 30 et quatre points à coordonnées entières</title><line x1="16" y1="184" x2="304" y2="184" stroke="#0f172a" stroke-width="1.6"/><line x1="16" y1="184" x2="16" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,184 297,180.5 297,187.5" fill="#0f172a"/><polygon points="16,16 12.5,23 19.5,23" fill="#0f172a"/><line x1="103.3" y1="181" x2="103.3" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="103.3" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="190.5" y1="181" x2="190.5" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="190.5" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="277.8" y1="181" x2="277.8" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="277.8" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="13" y1="136" x2="19" y2="136" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="140" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="13" y1="88" x2="19" y2="88" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="92" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="13" y1="40" x2="19" y2="40" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="44" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="300" y="177" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="24" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,40 17.4,40.8 18.8,41.5 20.1,42.3 21.5,43 22.9,43.8 24.3,44.6 25.7,45.3 27,46.1 28.4,46.8 29.8,47.6 31.2,48.3 32.5,49.1 33.9,49.9 35.3,50.6 36.7,51.4 38.1,52.1 39.4,52.9 40.8,53.7 42.2,54.4 43.6,55.2 45,55.9 46.3,56.7 47.7,57.4 49.1,58.2 50.5,59 51.9,59.7 53.2,60.5 54.6,61.2 56,62 57.4,62.8 58.7,63.5 60.1,64.3 61.5,65 62.9,65.8 64.3,66.5 65.6,67.3 67,68.1 68.4,68.8 69.8,69.6 71.2,70.3 72.5,71.1 73.9,71.9 75.3,72.6 76.7,73.4 78.1,74.1 79.4,74.9 80.8,75.6 82.2,76.4 83.6,77.2 84.9,77.9 86.3,78.7 87.7,79.4 89.1,80.2 90.5,81 91.8,81.7 93.2,82.5 94.6,83.2 96,84 97.4,84.7 98.7,85.5 100.1,86.3 101.5,87 102.9,87.8 104.3,88.5 105.6,89.3 107,90.1 108.4,90.8 109.8,91.6 111.1,92.3 112.5,93.1 113.9,93.8 115.3,94.6 116.7,95.4 118,96.1 119.4,96.9 120.8,97.6 122.2,98.4 123.6,99.2 124.9,99.9 126.3,100.7 127.7,101.4 129.1,102.2 130.4,102.9 131.8,103.7 133.2,104.5 134.6,105.2 136,106 137.3,106.7 138.7,107.5 140.1,108.3 141.5,109 142.9,109.8 144.2,110.5 145.6,111.3 147,112 148.4,112.8 149.8,113.6 151.1,114.3 152.5,115.1 153.9,115.8 155.3,116.6 156.6,117.4 158,118.1 159.4,118.9 160.8,119.6 162.2,120.4 163.5,121.1 164.9,121.9 166.3,122.7 167.7,123.4 169.1,124.2 170.4,124.9 171.8,125.7 173.2,126.5 174.6,127.2 176,128 177.3,128.7 178.7,129.5 180.1,130.2 181.5,131 182.8,131.8 184.2,132.5 185.6,133.3 187,134 188.4,134.8 189.7,135.6 191.1,136.3 192.5,137.1 193.9,137.8 195.3,138.6 196.6,139.4 198,140.1 199.4,140.9 200.8,141.6 202.2,142.4 203.5,143.1 204.9,143.9 206.3,144.7 207.7,145.4 209,146.2 210.4,146.9 211.8,147.7 213.2,148.5 214.6,149.2 215.9,150 217.3,150.7 218.7,151.5 220.1,152.2 221.5,153 222.8,153.8 224.2,154.5 225.6,155.3 227,156 228.4,156.8 229.7,157.6 231.1,158.3 232.5,159.1 233.9,159.8 235.2,160.6 236.6,161.3 238,162.1 239.4,162.9 240.8,163.6 242.1,164.4 243.5,165.1 244.9,165.9 246.3,166.7 247.7,167.4 249,168.2 250.4,168.9 251.8,169.7 253.2,170.4 254.6,171.2 255.9,172 257.3,172.7 258.7,173.5 260.1,174.2 261.4,175 262.8,175.8 264.2,176.5 265.6,177.3 267,178 268.3,178.8 269.7,179.5 271.1,180.3 272.5,181.1 273.9,181.8 275.2,182.6 276.6,183.3" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="16" cy="40" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="103.3" cy="88" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="190.5" cy="136" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="277.8" cy="184" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="129.3" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(5 ; 4)</text><text x="218.5" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(10 ; 2)</text></svg>
:::

Chaque solution (x ; y) est un point de la droite. Les points orange sont ceux dont les coordonnées sont des entiers naturels.

::: exemple Les achats de Nadia

1. La dépense se traduit par 2x + 5y = 30.
2. On isole x pour essayer les valeurs de y : x = (30 − 5y)/2.
3. x est un entier naturel : 30 − 5y doit être pair et positif ou nul, donc y vaut 0, 2, 4 ou 6.
4. On obtient (15 ; 0), (10 ; 2), (5 ; 4) et (0 ; 6) : quatre achats. Si x et y étaient des réels quelconques, tous les points de la droite conviendraient.

:::

::: piege Échanger les deux nombres du couple
**Erreur : « (4 ; 5) est une solution ».** Cela tente car 4 et 5 sont les bons nombres. Mais le premier nombre remplace x, le second remplace y : 2 × 4 + 5 × 5 = 33. C'est (5 ; 4) qui convient.
:::

::: propriete
L'ensemble des points M(x ; y) tels que ax + by = c, avec a ≠ 0 ou b ≠ 0, est une **droite**. Elle représente graphiquement les solutions de l'équation.

- Si b ≠ 0 : y = −(a/b)x + c/b. Deux points suffisent pour la tracer.
- Cas limite b = 0 : x = c/a, droite parallèle à l'axe des ordonnées.
- Cas limite a = 0 : y = c/b, droite parallèle à l'axe des abscisses.

:::

::: verifie À toi : compléter un couple
Quel réel t faut-il choisir pour que (t ; 3) soit une solution de 4x − 3y = 7 ?

---

t prend la place de x et 3 celle de y : 4t − 9 = 7, donc 4t = 16 et t = 4. Le point (4 ; 3) est sur la droite.
:::

::: retenir
ax + by = c : une droite de solutions, et un couple se teste en remplaçant x puis y.
:::

## 📍 Trouver l'équation d'une droite qui passe par deux points

Un livreur demande 3 DT pour 1 km et 9 DT pour 5 km. Ses tarifs sont alignés sur une droite.
Quelle relation lie la distance x et le prix y, et que paie-t-on pour 35 km ?

::: definition
A et B sont deux points distincts. Le point M est sur la droite (AB) si et seulement s'il existe un réel k tel que AM⃗ = k AB⃗. La relation entre x et y que l'on obtient alors, sans k, est une **équation cartésienne** de la droite (AB).
:::

::: figure Les deux tarifs connus, A(1 ; 3) et B(5 ; 9), et la droite (AB)
<svg viewBox="0 0 300 230"><title>Droite passant par A(1 ; 3) et B(5 ; 9)</title><line x1="16" y1="194.5" x2="284" y2="194.5" stroke="#0f172a" stroke-width="1.6"/><line x1="51" y1="214" x2="51" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,194.5 277,191 277,198" fill="#0f172a"/><polygon points="51,16 47.5,23 54.5,23" fill="#0f172a"/><line x1="80.1" y1="191.5" x2="80.1" y2="197.5" stroke="#0f172a" stroke-width="1.3"/><text x="80.1" y="208.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="196.6" y1="191.5" x2="196.6" y2="197.5" stroke="#0f172a" stroke-width="1.3"/><text x="196.6" y="208.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="48" y1="145.8" x2="54" y2="145.8" stroke="#0f172a" stroke-width="1.3"/><text x="45" y="149.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="48" y1="48.5" x2="54" y2="48.5" stroke="#0f172a" stroke-width="1.3"/><text x="45" y="52.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><text x="280" y="187.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="59" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="21.8,194.5 22.9,193.6 24,192.7 25,191.9 26.1,191 27.1,190.1 28.2,189.2 29.3,188.3 30.3,187.4 31.4,186.5 32.5,185.6 33.5,184.8 34.6,183.9 35.6,183 36.7,182.1 37.8,181.2 38.8,180.3 39.9,179.4 41,178.5 42,177.6 43.1,176.8 44.2,175.9 45.2,175 46.3,174.1 47.3,173.2 48.4,172.3 49.5,171.4 50.5,170.5 51.6,169.6 52.7,168.8 53.7,167.9 54.8,167 55.9,166.1 56.9,165.2 58,164.3 59,163.4 60.1,162.5 61.2,161.6 62.2,160.8 63.3,159.9 64.4,159 65.4,158.1 66.5,157.2 67.5,156.3 68.6,155.4 69.7,154.5 70.7,153.7 71.8,152.8 72.9,151.9 73.9,151 75,150.1 76.1,149.2 77.1,148.3 78.2,147.4 79.2,146.5 80.3,145.7 81.4,144.8 82.4,143.9 83.5,143 84.6,142.1 85.6,141.2 86.7,140.3 87.7,139.4 88.8,138.5 89.9,137.7 90.9,136.8 92,135.9 93.1,135 94.1,134.1 95.2,133.2 96.3,132.3 97.3,131.4 98.4,130.5 99.4,129.7 100.5,128.8 101.6,127.9 102.6,127 103.7,126.1 104.8,125.2 105.8,124.3 106.9,123.4 108,122.6 109,121.7 110.1,120.8 111.1,119.9 112.2,119 113.3,118.1 114.3,117.2 115.4,116.3 116.5,115.4 117.5,114.6 118.6,113.7 119.6,112.8 120.7,111.9 121.8,111 122.8,110.1 123.9,109.2 125,108.3 126,107.4 127.1,106.6 128.2,105.7 129.2,104.8 130.3,103.9 131.3,103 132.4,102.1 133.5,101.2 134.5,100.3 135.6,99.4 136.7,98.6 137.7,97.7 138.8,96.8 139.8,95.9 140.9,95 142,94.1 143,93.2 144.1,92.3 145.2,91.5 146.2,90.6 147.3,89.7 148.4,88.8 149.4,87.9 150.5,87 151.5,86.1 152.6,85.2 153.7,84.3 154.7,83.5 155.8,82.6 156.9,81.7 157.9,80.8 159,79.9 160.1,79 161.1,78.1 162.2,77.2 163.2,76.3 164.3,75.5 165.4,74.6 166.4,73.7 167.5,72.8 168.6,71.9 169.6,71 170.7,70.1 171.7,69.2 172.8,68.3 173.9,67.5 174.9,66.6 176,65.7 177.1,64.8 178.1,63.9 179.2,63 180.3,62.1 181.3,61.2 182.4,60.4 183.4,59.5 184.5,58.6 185.6,57.7 186.6,56.8 187.7,55.9 188.8,55 189.8,54.1 190.9,53.2 191.9,52.4 193,51.5 194.1,50.6 195.1,49.7 196.2,48.8 197.3,47.9 198.3,47 199.4,46.1 200.5,45.2 201.5,44.4 202.6,43.5 203.6,42.6 204.7,41.7 205.8,40.8 206.8,39.9 207.9,39 209,38.1 210,37.2 211.1,36.4 212.1,35.5 213.2,34.6 214.3,33.7 215.3,32.8 216.4,31.9 217.5,31 218.5,30.1 219.6,29.3 220.7,28.4 221.7,27.5 222.8,26.6 223.8,25.7 224.9,24.8 226,23.9 227,23 228.1,22.1 229.2,21.3 230.2,20.4 231.3,19.5 232.4,18.6 233.4,17.7 234.5,16.8" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><line x1="80.1" y1="194.5" x2="80.1" y2="145.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="51" y1="145.8" x2="80.1" y2="145.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="196.6" y1="194.5" x2="196.6" y2="48.5" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="51" y1="48.5" x2="196.6" y2="48.5" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="80.1" cy="145.8" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="90.1" y="157.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="196.6" cy="48.5" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="206.6" y="60.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Un trajet de x km payé y DT est un point M(x ; y) de cette droite.

::: exemple De deux points à une équation

1. AM⃗ a pour composantes (x − 1 ; y − 3) et AB⃗ a pour composantes (4 ; 6) : on retranche les coordonnées de A.
2. AM⃗ = k AB⃗ donne x − 1 = 4k et y − 3 = 6k.
3. On fait disparaître k : 6(x − 1) = 24k et 4(y − 3) = 24k, donc 6(x − 1) = 4(y − 3).
4. On réduit puis on divise par 2 : 3x − 2y + 3 = 0.
5. Pour x = 35 : 105 − 2y + 3 = 0, donc y = 54. On paie 54 DT.

:::

::: piege Contrôler un seul des deux points
**Erreur : « 2x + y = 5 convient, car A(1 ; 3) la vérifie ».** Cela tente car 2 + 3 = 5. Mais une infinité de droites passent par A. Avec B, on trouve 10 + 9 = 19, pas 5 : il faut contrôler **les deux** points.
:::

::: propriete
Une droite a plusieurs équations : 3x − 2y + 3 = 0, 3x − 2y = −3 et 6x − 4y = −6 décrivent la même droite, car on passe de l'une à l'autre en déplaçant un terme ou en multipliant les deux membres par un même réel non nul.

Cas limite : si A et B ont la même abscisse p, la droite a pour équation x = p.
:::

::: verifie À toi : un point est-il sur la droite ?
Le point E(−3 ; −2) est-il sur la droite 3x − 2y + 3 = 0 ?

---

On remplace x par −3 et y par −2 : −9 + 4 + 3 = −2. Ce n'est pas 0, donc E n'est pas sur la droite. Pour l'abscisse −3, l'ordonnée devrait être −3.
:::

::: retenir
Équation de (AB) : écrire AM⃗ = k AB⃗, éliminer k, puis contrôler avec A et avec B.
:::

## 🔄 Deux équations : résoudre par substitution

Une pizza coûte 2 DT de plus que trois boissons. Deux pizzas et cinq boissons coûtent 37 DT.
Quel est le prix de chacune ?

::: definition
Un **système** de deux équations linéaires à deux inconnues réunit deux équations :

$$ ax + by = c $$

$$ a′x + b′y = c′ $$

Le résoudre, c'est trouver tous les couples (x ; y) qui vérifient **les deux égalités à la fois**.
:::

::: exemple Le menu de la pizzeria

1. On note x le prix d'une pizza et y celui d'une boisson, en DT : x = 3y + 2 et 2x + 5y = 37.
2. x est déjà isolé : on le remplace par 3y + 2 dans **l'autre** équation, 2(3y + 2) + 5y = 37.
3. Il reste une seule inconnue : 11y + 4 = 37, donc y = 3.
4. On revient à x : x = 3 × 3 + 2 = 11. La pizza coûte 11 DT et la boisson 3 DT.
5. Contrôle dans les deux : 11 = 9 + 2 et 22 + 15 = 37.

:::

::: piege S'arrêter au contrôle d'une équation
**Erreur : « x = 8 et y = 2, car 8 = 3 × 2 + 2 ».** Cela tente car la première phrase est respectée. Mais 2 × 8 + 5 × 2 = 26, pas 37. Un couple est une solution du système s'il vérifie les deux équations.
:::

::: methode Substitution

1. Dans une équation, exprimer une inconnue en fonction de l'autre ; choisir de préférence une inconnue de coefficient 1 ou −1.
2. Porter cette expression, **entre parenthèses**, dans l'autre équation. Dans la même équation, on trouverait 0 = 0, qui n'apprend rien.
3. Résoudre l'équation à une inconnue, puis calculer la seconde inconnue.

Cas limite : sans coefficient 1, la méthode marche encore, avec des fractions. Pour 2x + 3y = 2 et 4x − 6y = 1 : x = (2 − 3y)/2, puis 2(2 − 3y) − 6y = 1, donc y = 1/4 et x = 5/8.
:::

::: verifie À toi : isoler puis remplacer
Résous le système 5x − y = 13 et 3x + 2y = 0.

---

y a pour coefficient −1 : y = 5x − 13. On remplace dans l'autre équation : 3x + 2(5x − 13) = 0, donc 13x = 26 et x = 2. Alors y = 10 − 13 = −3. Contrôle : 10 + 3 = 13 et 6 − 6 = 0. La solution est (2 ; −3).
:::

::: retenir
Substitution : isoler, remplacer dans l'autre équation, résoudre, revenir, contrôler deux fois.
:::

## ➕ Résoudre par combinaison linéaire

Un électricien a deux bons de commande : 4 lampes et 3 rallonges pour 96 DT ; 6 lampes et 5 rallonges pour 148 DT.
Aucun coefficient ne vaut 1 : comment éviter les fractions ?

::: definition
Faire une **combinaison linéaire** de deux équations, c'est multiplier chacune par un nombre, puis les additionner **membre à membre**. On choisit ces nombres pour que les coefficients d'une inconnue soient opposés : cette inconnue est alors **éliminée**.
:::

::: exemple Les deux bons de commande

1. Avec x le prix d'une lampe et y celui d'une rallonge : 4x + 3y = 96 et 6x + 5y = 148.
2. On veut éliminer x. 12 est un multiple de 4 et de 6 : on multiplie la première équation par 3 et la seconde par −2.
3. On obtient 12x + 9y = 288 et −12x − 10y = −296.
4. On additionne membre à membre : −y = −8, donc y = 8.
5. On revient à la première : 4x + 24 = 96, donc x = 18. Lampe : 18 DT ; rallonge : 8 DT. Contrôle : 108 + 40 = 148.

:::

::: piege Oublier le second membre
**Erreur : « trois fois 4x + 3y = 96, c'est 12x + 9y = 96 ».** Cela tente car on ne regarde que les inconnues. Mais trois bons identiques coûtent 288 DT : on multiplie **tous** les termes, à gauche et à droite du signe =.
:::

::: methode Combinaison linéaire

1. Choisir l'inconnue à éliminer et rendre ses coefficients opposés, en multipliant si nécessaire.
2. Additionner membre à membre, puis résoudre l'équation à une inconnue.
3. Remplacer dans une équation de départ pour trouver l'autre inconnue.

Cas limite : si une inconnue a déjà le même coefficient dans les deux équations, il suffit de multiplier l'une par −1, c'est-à-dire de soustraire.
:::

::: verifie À toi : une seule multiplication
Résous le système 7x + 2y = 3 et 5x − 6y = 17.

---

Les coefficients 2 et −6 de y deviennent opposés si l'on multiplie la première équation par 3 : 21x + 6y = 9. En additionnant : 26x = 26, donc x = 1. Puis 7 + 2y = 3 donne y = −2. Contrôle : 5 + 12 = 17. La solution est (1 ; −2).
:::

::: retenir
Combinaison : coefficients opposés, addition membre à membre, et le second membre suit toujours.
:::

## ✂️ Combien de solutions ? Lire la position des droites

Un client a payé 12 DT pour 2 cafés et 3 croissants. Avec un second ticket, peut-on toujours retrouver les deux prix ?
Essayons trois seconds tickets (valeurs d'illustration).

::: figure La droite D : 2x + 3y = 12, la droite D′ : 2x − y = 4 et la droite en tirets D₁ : 4x + 6y = 20
<svg viewBox="0 0 320 240"><title>La droite D coupée par D&#x27; et parallèle à D1</title><line x1="16" y1="190.5" x2="304" y2="190.5" stroke="#0f172a" stroke-width="1.6"/><line x1="44.1" y1="224" x2="44.1" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,190.5 297,187 297,194" fill="#0f172a"/><polygon points="44.1,16 40.6,23 47.6,23" fill="#0f172a"/><line x1="79.2" y1="187.5" x2="79.2" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="79.2" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="114.3" y1="187.5" x2="114.3" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="114.3" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="149.5" y1="187.5" x2="149.5" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="149.5" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="184.6" y1="187.5" x2="184.6" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="184.6" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="219.7" y1="187.5" x2="219.7" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="219.7" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="254.8" y1="187.5" x2="254.8" y2="193.5" stroke="#0f172a" stroke-width="1.3"/><text x="254.8" y="204.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="41.1" y1="156.9" x2="47.1" y2="156.9" stroke="#0f172a" stroke-width="1.3"/><text x="38.1" y="160.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="41.1" y1="123.4" x2="47.1" y2="123.4" stroke="#0f172a" stroke-width="1.3"/><text x="38.1" y="127.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="41.1" y1="89.8" x2="47.1" y2="89.8" stroke="#0f172a" stroke-width="1.3"/><text x="38.1" y="93.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="41.1" y1="56.3" x2="47.1" y2="56.3" stroke="#0f172a" stroke-width="1.3"/><text x="38.1" y="60.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="300" y="183.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="52.1" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,38.4 17.4,39.3 18.8,40.2 20.2,41 21.6,41.9 23,42.8 24.4,43.7 25.8,44.6 27.2,45.5 28.6,46.4 30,47.3 31.5,48.2 32.9,49.1 34.3,50 35.7,50.9 37.1,51.8 38.5,52.7 39.9,53.6 41.3,54.5 42.7,55.4 44.1,56.3 45.5,57.2 46.9,58 48.3,58.9 49.7,59.8 51.1,60.7 52.5,61.6 53.9,62.5 55.3,63.4 56.7,64.3 58.1,65.2 59.6,66.1 61,67 62.4,67.9 63.8,68.8 65.2,69.7 66.6,70.6 68,71.5 69.4,72.4 70.8,73.3 72.2,74.2 73.6,75 75,75.9 76.4,76.8 77.8,77.7 79.2,78.6 80.6,79.5 82,80.4 83.4,81.3 84.8,82.2 86.2,83.1 87.6,84 89.1,84.9 90.5,85.8 91.9,86.7 93.3,87.6 94.7,88.5 96.1,89.4 97.5,90.3 98.9,91.1 100.3,92 101.7,92.9 103.1,93.8 104.5,94.7 105.9,95.6 107.3,96.5 108.7,97.4 110.1,98.3 111.5,99.2 112.9,100.1 114.3,101 115.7,101.9 117.2,102.8 118.6,103.7 120,104.6 121.4,105.5 122.8,106.4 124.2,107.3 125.6,108.1 127,109 128.4,109.9 129.8,110.8 131.2,111.7 132.6,112.6 134,113.5 135.4,114.4 136.8,115.3 138.2,116.2 139.6,117.1 141,118 142.4,118.9 143.8,119.8 145.2,120.7 146.7,121.6 148.1,122.5 149.5,123.4 150.9,124.2 152.3,125.1 153.7,126 155.1,126.9 156.5,127.8 157.9,128.7 159.3,129.6 160.7,130.5 162.1,131.4 163.5,132.3 164.9,133.2 166.3,134.1 167.7,135 169.1,135.9 170.5,136.8 171.9,137.7 173.3,138.6 174.8,139.5 176.2,140.4 177.6,141.2 179,142.1 180.4,143 181.8,143.9 183.2,144.8 184.6,145.7 186,146.6 187.4,147.5 188.8,148.4 190.2,149.3 191.6,150.2 193,151.1 194.4,152 195.8,152.9 197.2,153.8 198.6,154.7 200,155.6 201.4,156.5 202.8,157.4 204.3,158.2 205.7,159.1 207.1,160 208.5,160.9 209.9,161.8 211.3,162.7 212.7,163.6 214.1,164.5 215.5,165.4 216.9,166.3 218.3,167.2 219.7,168.1 221.1,169 222.5,169.9 223.9,170.8 225.3,171.7 226.7,172.6 228.1,173.5 229.5,174.3 230.9,175.2 232.4,176.1 233.8,177 235.2,177.9 236.6,178.8 238,179.7 239.4,180.6 240.8,181.5 242.2,182.4 243.6,183.3 245,184.2 246.4,185.1 247.8,186 249.2,186.9 250.6,187.8 252,188.7 253.4,189.6 254.8,190.5 256.2,191.3 257.6,192.2 259,193.1 260.4,194 261.9,194.9 263.3,195.8 264.7,196.7 266.1,197.6 267.5,198.5 268.9,199.4 270.3,200.3 271.7,201.2 273.1,202.1 274.5,203 275.9,203.9 277.3,204.8 278.7,205.7 280.1,206.6 281.5,207.4 282.9,208.3 284.3,209.2 285.7,210.1 287.1,211 288.5,211.9 290,212.8 291.4,213.7 292.8,214.6 294.2,215.5 295.6,216.4 297,217.3" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,60.7 17.3,61.5 18.5,62.3 19.8,63.1 21.1,64 22.3,64.8 23.6,65.6 24.9,66.4 26.1,67.2 27.4,68 28.6,68.8 29.9,69.6 31.2,70.4 32.4,71.2 33.7,72 35,72.8 36.2,73.6 37.5,74.4 38.8,75.2 40,76 41.3,76.8 42.6,77.6 43.8,78.4 45.1,79.2 46.3,80.1 47.6,80.9 48.9,81.7 50.1,82.5 51.4,83.3 52.7,84.1 53.9,84.9 55.2,85.7 56.5,86.5 57.7,87.3 59,88.1 60.3,88.9 61.5,89.7 62.8,90.5 64,91.3 65.3,92.1 66.6,92.9 67.8,93.7 69.1,94.5 70.4,95.4 71.6,96.2 72.9,97 74.2,97.8 75.4,98.6 76.7,99.4 78,100.2 79.2,101 80.5,101.8 81.7,102.6 83,103.4 84.3,104.2 85.5,105 86.8,105.8 88.1,106.6 89.3,107.4 90.6,108.2 91.9,109 93.1,109.8 94.4,110.7 95.7,111.5 96.9,112.3 98.2,113.1 99.4,113.9 100.7,114.7 102,115.5 103.2,116.3 104.5,117.1 105.8,117.9 107,118.7 108.3,119.5 109.6,120.3 110.8,121.1 112.1,121.9 113.4,122.7 114.6,123.5 115.9,124.3 117.2,125.1 118.4,125.9 119.7,126.8 120.9,127.6 122.2,128.4 123.5,129.2 124.7,130 126,130.8 127.3,131.6 128.5,132.4 129.8,133.2 131.1,134 132.3,134.8 133.6,135.6 134.9,136.4 136.1,137.2 137.4,138 138.6,138.8 139.9,139.6 141.2,140.4 142.4,141.2 143.7,142.1 145,142.9 146.2,143.7 147.5,144.5 148.8,145.3 150,146.1 151.3,146.9 152.6,147.7 153.8,148.5 155.1,149.3 156.3,150.1 157.6,150.9 158.9,151.7 160.1,152.5 161.4,153.3 162.7,154.1 163.9,154.9 165.2,155.7 166.5,156.5 167.7,157.4 169,158.2 170.3,159 171.5,159.8 172.8,160.6 174,161.4 175.3,162.2 176.6,163 177.8,163.8 179.1,164.6 180.4,165.4 181.6,166.2 182.9,167 184.2,167.8 185.4,168.6 186.7,169.4 188,170.2 189.2,171 190.5,171.8 191.8,172.6 193,173.5 194.3,174.3 195.5,175.1 196.8,175.9 198.1,176.7 199.3,177.5 200.6,178.3 201.9,179.1 203.1,179.9 204.4,180.7 205.7,181.5 206.9,182.3 208.2,183.1 209.5,183.9 210.7,184.7 212,185.5 213.2,186.3 214.5,187.1 215.8,187.9 217,188.8 218.3,189.6 219.6,190.4 220.8,191.2 222.1,192 223.4,192.8 224.6,193.6 225.9,194.4 227.2,195.2 228.4,196 229.7,196.8 230.9,197.6 232.2,198.4 233.5,199.2 234.7,200 236,200.8 237.3,201.6 238.5,202.4 239.8,203.2 241.1,204 242.3,204.9 243.6,205.7 244.9,206.5 246.1,207.3 247.4,208.1 248.6,208.9 249.9,209.7 251.2,210.5 252.4,211.3 253.7,212.1 255,212.9 256.2,213.7 257.5,214.5 258.8,215.3 260,216.1 261.3,216.9 262.6,217.7 263.8,218.5 265.1,219.3 266.3,220.2 267.6,221 268.9,221.8" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><polyline points="96.8,224 97.3,223 97.8,222 98.4,221 98.9,220 99.4,219 99.9,218 100.5,217 101,215.9 101.5,214.9 102,213.9 102.6,212.9 103.1,211.9 103.6,210.9 104.2,209.9 104.7,208.9 105.2,207.9 105.7,206.9 106.3,205.9 106.8,204.9 107.3,203.9 107.8,202.9 108.4,201.9 108.9,200.9 109.4,199.8 110,198.8 110.5,197.8 111,196.8 111.5,195.8 112.1,194.8 112.6,193.8 113.1,192.8 113.6,191.8 114.2,190.8 114.7,189.8 115.2,188.8 115.7,187.8 116.3,186.8 116.8,185.8 117.3,184.7 117.9,183.7 118.4,182.7 118.9,181.7 119.4,180.7 120,179.7 120.5,178.7 121,177.7 121.5,176.7 122.1,175.7 122.6,174.7 123.1,173.7 123.6,172.7 124.2,171.7 124.7,170.7 125.2,169.7 125.8,168.6 126.3,167.6 126.8,166.6 127.3,165.6 127.9,164.6 128.4,163.6 128.9,162.6 129.4,161.6 130,160.6 130.5,159.6 131,158.6 131.6,157.6 132.1,156.6 132.6,155.6 133.1,154.6 133.7,153.5 134.2,152.5 134.7,151.5 135.2,150.5 135.8,149.5 136.3,148.5 136.8,147.5 137.3,146.5 137.9,145.5 138.4,144.5 138.9,143.5 139.5,142.5 140,141.5 140.5,140.5 141,139.5 141.6,138.5 142.1,137.4 142.6,136.4 143.1,135.4 143.7,134.4 144.2,133.4 144.7,132.4 145.2,131.4 145.8,130.4 146.3,129.4 146.8,128.4 147.4,127.4 147.9,126.4 148.4,125.4 148.9,124.4 149.5,123.4 150,122.3 150.5,121.3 151,120.3 151.6,119.3 152.1,118.3 152.6,117.3 153.2,116.3 153.7,115.3 154.2,114.3 154.7,113.3 155.3,112.3 155.8,111.3 156.3,110.3 156.8,109.3 157.4,108.3 157.9,107.3 158.4,106.2 158.9,105.2 159.5,104.2 160,103.2 160.5,102.2 161.1,101.2 161.6,100.2 162.1,99.2 162.6,98.2 163.2,97.2 163.7,96.2 164.2,95.2 164.7,94.2 165.3,93.2 165.8,92.2 166.3,91.1 166.8,90.1 167.4,89.1 167.9,88.1 168.4,87.1 169,86.1 169.5,85.1 170,84.1 170.5,83.1 171.1,82.1 171.6,81.1 172.1,80.1 172.6,79.1 173.2,78.1 173.7,77.1 174.2,76.1 174.8,75 175.3,74 175.8,73 176.3,72 176.9,71 177.4,70 177.9,69 178.4,68 179,67 179.5,66 180,65 180.5,64 181.1,63 181.6,62 182.1,61 182.7,59.9 183.2,58.9 183.7,57.9 184.2,56.9 184.8,55.9 185.3,54.9 185.8,53.9 186.3,52.9 186.9,51.9 187.4,50.9 187.9,49.9 188.4,48.9 189,47.9 189.5,46.9 190,45.9 190.6,44.9 191.1,43.8 191.6,42.8 192.1,41.8 192.7,40.8 193.2,39.8 193.7,38.8 194.2,37.8 194.8,36.8 195.3,35.8 195.8,34.8 196.4,33.8 196.9,32.8 197.4,31.8 197.9,30.8 198.5,29.8 199,28.7 199.5,27.7 200,26.7 200.6,25.7 201.1,24.7 201.6,23.7 202.1,22.7" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><line x1="149.5" y1="190.5" x2="149.5" y2="123.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="149.5" cy="123.4" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="162.5" y="123.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="76.7" y="63.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="82.2" y="121.5" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₁</text><text x="209.1" y="40.1" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text></svg>
:::

x est le prix d'un café et y celui d'un croissant : chaque renseignement est une droite, et une solution du système est un point commun aux deux.

::: exemple Trois seconds renseignements

1. « Deux cafés coûtent 4 DT de plus qu'un croissant » : 2x − y = 4. D et D′ sont **sécantes** en I(3 ; 2). Une seule solution : café 3 DT, croissant 2 DT.
2. « 4 cafés et 6 croissants coûtent 20 DT » : 4x + 6y = 20. Le double de la première équation est 4x + 6y = 24. Les deux égalités se contredisent : D et D₁ sont **strictement parallèles**, il n'y a aucune solution.
3. « 4 cafés et 6 croissants coûtent 24 DT » : c'est le double de la première équation. Les droites sont **confondues** : il y a une infinité de solutions, tous les couples qui vérifient 2x + 3y = 12. Ce ticket n'apprend rien.

:::

::: propriete
D et D′ représentent ax + by = c et a′x + b′y = c′.

- Si ab′ ≠ a′b, les droites sont sécantes : le système a **une solution unique**, le couple des coordonnées de leur point commun.
- Si ab′ = a′b, les droites sont parallèles. Strictement parallèles : **aucune** solution. Confondues : les solutions du système sont celles de **l'une des deux équations**.

Lorsque k varie, les droites d'équation ax + by = k sont toutes parallèles.
:::

::: piege Conclure trop vite quand ab′ = a′b
**Erreur : « ab′ = a′b, donc pas de solution ».** Cela tente car on pense à des rails qui ne se touchent pas. Mais les droites peuvent être confondues : il faut encore comparer les seconds membres.
:::

::: exemple Décider sans tracer

1. 6x − 4y = 10 et −9x + 6y = −14 : ab′ = 6 × 6 = 36 et a′b = −9 × (−4) = 36. Les droites sont parallèles.
2. On passe de 6 à −9 en multipliant par −1,5. Or 10 × (−1,5) = −15, et non −14 : strictement parallèles, aucune solution.
3. Cas limite : avec −15 au second membre, les droites seraient confondues.

:::

::: verifie À toi : le coefficient qui change tout
Pour quel réel m le système 3x + my = 5 et 2x − 4y = 1 n'a-t-il PAS une solution unique ? Que se passe-t-il alors ?

---

Il faut ab′ = a′b : 3 × (−4) = 2m, donc m = −6. La seconde équation multipliée par 1,5 donne 3x − 6y = 1,5, alors que la première dit 3x − 6y = 5. Les droites sont strictement parallèles : aucune solution.
:::

::: retenir
ab′ ≠ a′b : une solution. ab′ = a′b : aucune, ou toute une droite ; les seconds membres décident. Un graphique donne une lecture, le calcul la confirme.
:::

## 🧴 Trois inconnues : la substitution

Une parapharmacie vend des savons, des dentifrices et des crèmes. Trois tickets de caisse sont connus, mais aucun prix.
Comment se ramener à ce que l'on sait déjà faire ?

::: definition
Un système du premier degré à trois inconnues x, y, z réunit trois équations, notées (E₁), (E₂), (E₃). Une solution est un **triplet** (x ; y ; z) qui vérifie **les trois** équations.
:::

| Ticket | Savons | Dentifrices | Crèmes | Total |
| ------ | ------ | ----------- | ------ | ----- |
| (E₁)   | 1      | 1           | 1      | 20 DT |
| (E₂)   | 4      | 2           | 1      | 34 DT |
| (E₃)   | 3      | 1           | 2      | 38 DT |

Chaque ligne du tableau est une équation : la première s'écrit x + y + z = 20.

::: exemple Les trois tickets

1. Avec (E₁), on exprime z : z = 20 − x − y. Son coefficient est 1, donc pas de fraction.
2. On remplace z dans (E₂) : 4x + 2y + (20 − x − y) = 34, soit 3x + y = 14.
3. On remplace z dans (E₃) : 3x + y + 2(20 − x − y) = 38, soit x − y = −2.
4. On résout ce système à deux inconnues. En additionnant : 4x = 12, donc x = 3, puis y = 5.
5. On revient à z = 20 − 3 − 5 = 12. Le triplet est (3 ; 5 ; 12), et 9 + 5 + 24 = 38 le confirme dans (E₃).

:::

::: piege Remplacer sans parenthèses
**Erreur : avec z = 20 − x − y, écrire x − z = x − 20 − x − y.** Cela tente car on recopie l'expression telle quelle. Mais le signe − porte sur tout z : x − (20 − x − y) = x − 20 + x + y.
:::

::: methode Substitution à trois inconnues

1. Exprimer une inconnue en fonction des deux autres dans l'une des équations.
2. La remplacer dans **les deux autres** équations : on obtient un système à deux inconnues.
3. Résoudre ce système, puis revenir à l'inconnue isolée.

Cas limite : une équation qui ne contient pas l'inconnue isolée reste telle quelle, le travail est plus court.
:::

::: verifie À toi : finir le calcul
Dans un système, on a isolé z = 4 − 3x + y, puis trouvé x = 2 et y = −1. Donne le triplet et contrôle-le dans 5x + 2y + 3z = −1.

---

z = 4 − 6 + (−1) = −3 : le triplet est (2 ; −1 ; −3), dans l'ordre x, y, z. Contrôle : 10 − 2 − 9 = −1, l'équation est vérifiée. Il faudrait aussi contrôler les autres équations du système.
:::

::: retenir
Isoler une inconnue, la remplacer deux fois, résoudre à deux inconnues, puis remonter.
:::

## 🪜 La méthode du pivot de Gauss

Un gestionnaire a tiré trois équations de trois relevés. Isoler une inconnue l'oblige à la réécrire partout, et les parenthèses se multiplient.
Peut-il éliminer les inconnues une à une, par de simples additions, comme avec deux équations ?

::: definition
L₁, L₂, L₃ sont les trois équations. **aL₁ + bL₂** désigne l'équation obtenue en multipliant L₁ par a et L₂ par b, puis en additionnant membre à membre : c'est une **combinaison linéaire** de L₁ et L₂.

La **méthode du pivot de Gauss** élimine une même inconnue dans deux équations, puis une deuxième inconnue dans l'une de ces deux-là.
:::

::: exemple Trois équations, deux éliminations
L₁ : 2x + 3y − z = −2 ; L₂ : 3x − 2y + 2z = 14 ; L₃ : 4x + y + 3z = 16.

1. On élimine x de L₂ : 2L₂ − 3L₁ donne L′₂ : −13y + 7z = 34.
2. On élimine x de L₃ : L₃ − 2L₁ donne −5y + 5z = 20. On divise par 5 et on note L′₃ : −y + z = 4.
3. On élimine z entre ces deux équations : L′₂ − 7L′₃ donne −6y = 6, donc y = −1.
4. On remonte : −(−1) + z = 4, donc z = 3 ; puis 2x − 3 − 3 = −2, donc x = 2.
5. Le triplet est (2 ; −1 ; 3). Contrôle dans L₂ : 6 + 2 + 6 = 14, et dans L₃ : 8 − 1 + 9 = 16.

:::

::: piege Éliminer deux inconnues différentes
**Erreur : éliminer x entre L₁ et L₂, puis z entre L₁ et L₃.** Cela tente car on a bien deux équations à deux inconnues. Mais l'une contient y et z, l'autre x et y : à elles deux, elles ont encore trois inconnues. Il faut éliminer **la même** inconnue les deux fois.
:::

::: methode Pivot de Gauss

1. Garder une équation ; avec elle, éliminer la même inconnue dans les deux autres.
2. Éliminer une deuxième inconnue entre les deux équations obtenues.
3. Trouver la dernière inconnue, puis remonter vers les autres.

Cas limites : si une combinaison donne une égalité fausse, comme 0 = 5, le système n'a aucune solution. Si elle donne 0 = 0, l'une des équations n'apprend rien de plus que les autres : le système n'a pas une solution unique.
:::

::: exemple Un système impossible
L₁ : x − y + 2z = 4 ; L₂ : 3x + y − z = 1 ; L₃ : 4x + z = 7.

1. y a pour coefficients −1 et 1 : L₁ + L₂ donne 4x + z = 5.
2. Or L₃ dit 4x + z = 7. En soustrayant : 0 = 2, ce qui est faux pour tous les réels. Aucun triplet ne convient.

:::

::: verifie À toi : choisir la combinaison
L₁ : 5x + 2y − 3z = 1 et L₂ : 2x − 7y + 4z = 6. Quelle combinaison élimine z, et que donne-t-elle ?

---

Les coefficients de z sont −3 et 4 ; on les rend opposés avec 12 : 4L₁ + 3L₂. On obtient 20x + 8y + 6x − 21y = 4 + 18, soit 26x − 13y = 22.
:::

::: retenir
Pivot : même inconnue éliminée deux fois, puis une deuxième, puis on remonte.
:::

## 🧾 Du problème au système

Une entreprise partage une prime de 5 000 DT entre 6 ouvriers et 2 chefs d'équipe. Chaque chef reçoit 300 DT de plus qu'un ouvrier.
Combien reçoit chacun ?

::: exemple La prime

1. On nomme les inconnues, avec leur unité : x est la part d'un ouvrier et y celle d'un chef, en DT.
2. « Partage de 5 000 DT » : 6x + 2y = 5 000. « 300 DT de plus » : y = x + 300.
3. Substitution : 6x + 2(x + 300) = 5 000, donc 8x = 4 400 et x = 550, puis y = 850.
4. Contrôle dans le texte : 6 × 550 + 2 × 850 = 3 300 + 1 700 = 5 000 et 850 − 550 = 300.

:::

::: piege Traduire « de plus » à l'envers
**Erreur : « 300 de plus » écrit y + 300 = x.** Cela tente car on suit l'ordre des mots. Mais c'est le chef qui reçoit le plus : pour obtenir y, on ajoute 300 à x. Contrôle avec deux nombres simples : ouvrier 100, chef 400.
:::

::: methode Mettre en système

1. Nommer chaque inconnue, avec son unité.
2. Traduire chaque renseignement par une équation : deux inconnues, deux équations ; trois inconnues, trois équations.
3. Résoudre, puis contrôler dans l'énoncé et répondre par une phrase.

Cas limite : si l'inconnue compte des personnes ou des objets, la solution doit être un entier naturel. Si l'on trouve 6,5 tables, le problème n'a pas de solution, même si le système en a une.
:::

::: exemple Un placement en trois parts
50 000 DT sont placés pour un an en trois parts a, b et c, à 4 %, 5 % et 8 %. La troisième part est la somme des deux autres. L'intérêt total est 3 100 DT (valeurs d'illustration).

1. Le système : a + b + c = 50 000 ; c = a + b ; 0,04a + 0,05b + 0,08c = 3 100.
2. On remplace a + b par c dans la première : 2c = 50 000, donc c = 25 000 et a + b = 25 000.
3. La troisième devient 0,04a + 0,05b = 3 100 − 2 000 = 1 100. Avec b = 25 000 − a : −0,01a + 1 250 = 1 100, donc a = 15 000.
4. Les parts sont 15 000 DT, 10 000 DT et 25 000 DT. Contrôle des intérêts : 600 + 500 + 2 000 = 3 100.

:::

::: verifie À toi : deux loyers
Les loyers de Rim et de Sami font 900 DT par mois à eux deux. Il manque 60 DT au loyer de Rim pour être le double de celui de Sami. Quel est chaque loyer ?

---

Avec x le loyer de Sami et y celui de Rim, en DT : x + y = 900 et y + 60 = 2x, car c'est Rim qui est en dessous du double. Donc y = 2x − 60, puis 3x − 60 = 900 et x = 320. Sami paie 320 DT et Rim 580 DT. Contrôle : 580 + 60 = 640 = 2 × 320.
:::

::: retenir
Nommer, traduire chaque renseignement, résoudre, contrôler dans l'énoncé, répondre par une phrase.
:::

> 🏆 Le carrefour est à toi : deux droites qui se croisent, trois lignes qui s'éliminent, et les prix cachés sortent un par un.
