# ➰ Continuité

> 💡 « Une petite variation de x ne doit provoquer qu'une petite variation de f(x). »

Ce chapitre précise ce que veut dire « tracer une courbe sans saut », puis s'en sert pour résoudre des équations de la forme f(x) = k. Le plan est muni d'un repère. On note D l'ensemble de définition de la fonction étudiée.

## 🎯 Continuité en un réel

Une machine fabrique une pièce de longueur f(x) = 3x − 1, où x est le réglage choisi.
Au réglage 2, la longueur vaut 5. Jusqu'où le réglage peut-il s'écarter de 2 pour que la longueur reste à moins de 0,06 de 5 ?

::: definition
**Continuité en a** — Soit f définie sur un intervalle **ouvert** I, et a un réel de I. f est **continue en a** si, pour tout réel β > 0, il existe un réel α > 0 tel que : si x appartient à I et |x − a| < α, alors |f(x) − f(a)| < β.
:::

Ici β est l'écart permis sur f(x), et α l'écart qui suffit sur x. Une fonction non continue en a est **discontinue** en a.

::: exemple Trouver α pour f(x) = 3x − 1 en a = 2
1. On calcule f(2) = 5.
2. On simplifie l'écart : |f(x) − 5| = |3x − 6| = 3 × |x − 2|.
3. Pour β = 0,06, il suffit que 3 × |x − 2| < 0,06, donc que |x − 2| < 0,02.
4. On prend α = 0,02. Pour un β quelconque, α = β/3 convient : f est continue en 2.
:::

Un tracé sans saut sur un intervalle ouvert I indique que f est continue en tout réel de I. Une discontinuité se voit souvent par un **saut**.

::: figure En x = 2 la courbe saute : près de 2, à gauche, f(x) reste loin de f(2) = 4
<svg viewBox="0 0 300 240"><title>Courbe en deux morceaux avec un saut au point d'abscisse 2</title><line x1="24.0" y1="216.0" x2="24.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="66.0" y1="216.0" x2="66.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="108.0" y1="216.0" x2="108.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="150.0" y1="216.0" x2="150.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="192.0" y1="216.0" x2="192.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="234.0" y1="216.0" x2="234.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="276.0" y1="216.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="216.0" x2="276.0" y2="216.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="184.0" x2="276.0" y2="184.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="152.0" x2="276.0" y2="152.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="120.0" x2="276.0" y2="120.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="88.0" x2="276.0" y2="88.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="56.0" x2="276.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="24.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="184.0" x2="276.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/><line x1="66.0" y1="216.0" x2="66.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="283.0,184.0 274.0,180.0 274.0,188.0" fill="#0f172a"/><polygon points="66.0,17.0 62.0,26.0 70.0,26.0" fill="#0f172a"/><polyline points="24.0,184.0 26.1,183.2 28.2,182.4 30.3,181.6 32.4,180.8 34.5,180.0 36.6,179.2 38.7,178.4 40.8,177.6 42.9,176.8 45.0,176.0 47.1,175.2 49.2,174.4 51.3,173.6 53.4,172.8 55.5,172.0 57.6,171.2 59.7,170.4 61.8,169.6 63.9,168.8 66.0,168.0 68.1,167.2 70.2,166.4 72.3,165.6 74.4,164.8 76.5,164.0 78.6,163.2 80.7,162.4 82.8,161.6 84.9,160.8 87.0,160.0 89.1,159.2 91.2,158.4 93.3,157.6 95.4,156.8 97.5,156.0 99.6,155.2 101.7,154.4 103.8,153.6 105.9,152.8 108.0,152.0 110.1,151.2 112.2,150.4 114.3,149.6 116.4,148.8 118.5,148.0 120.6,147.2 122.7,146.4 124.8,145.6 126.9,144.8 129.0,144.0 131.1,143.2 133.2,142.4 135.3,141.6 137.4,140.8 139.5,140.0 141.6,139.2 143.7,138.4 145.8,137.6 147.9,136.8 150.0,136.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="150.0,56.0 152.1,56.8 154.2,57.6 156.3,58.4 158.4,59.2 160.5,60.0 162.6,60.8 164.7,61.6 166.8,62.4 168.9,63.2 171.0,64.0 173.1,64.8 175.2,65.6 177.3,66.4 179.4,67.2 181.5,68.0 183.6,68.8 185.7,69.6 187.8,70.4 189.9,71.2 192.0,72.0 194.1,72.8 196.2,73.6 198.3,74.4 200.4,75.2 202.5,76.0 204.6,76.8 206.7,77.6 208.8,78.4 210.9,79.2 213.0,80.0 215.1,80.8 217.2,81.6 219.3,82.4 221.4,83.2 223.5,84.0 225.6,84.8 227.7,85.6 229.8,86.4 231.9,87.2 234.0,88.0 236.1,88.8 238.2,89.6 240.3,90.4 242.4,91.2 244.5,92.0 246.6,92.8 248.7,93.6 250.8,94.4 252.9,95.2 255.0,96.0 257.1,96.8 259.2,97.6 261.3,98.4 263.4,99.2 265.5,100.0 267.6,100.8 269.7,101.6 271.8,102.4 273.9,103.2 276.0,104.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="150.0" cy="136.0" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="150.0" cy="56.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="150.0" y="198.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="234.0" y="198.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="56.0" y="156.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="56.0" y="60.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="57.0" y="198.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="276.0" y="175.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="77.0" y="28.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

> ⚠️ Piège classique : « f(a) existe, donc f est continue en a ». Sur la figure, f(2) existe et vaut 4. Pourtant f(x) reste proche de 1,5 quand x s'approche de 2 par la gauche. Il faut que f(x) s'approche de f(a).

::: propriete
**Signe conservé** — Si f est continue en a et f(a) > 0, alors f(x) reste strictement positive sur un intervalle ]a − h, a + h[. Pourquoi ? On prend β = f(a)/2 : près de a, on a f(x) > f(a) − β = f(a)/2 > 0. De même, si f(a) < 0, alors f reste négative près de a.
:::

::: verifie À toi : un autre écart
Avec f(x) = 3x − 1 en a = 2, donne un α qui convient pour β = 0,3.

---

Il suffit que 3 × |x − 2| < 0,3, donc que |x − 2| < 0,1. On prend α = 0,1. Tout réel strictement positif plus petit convient aussi.
:::

::: retenir
Continue en a : f(x) est aussi proche qu'on veut de f(a), dès que x est assez proche de a.
:::

## 📚 Les fonctions usuelles et la valeur absolue

Faut-il refaire le travail avec β et α pour chaque fonction ?
Non : quelques résultats généraux suffisent, et on les applique directement.

::: propriete
**Théorème (admis)** — Les fonctions constantes, linéaires, affines, x ↦ x², les polynômes sont continus en tout réel. Les fonctions rationnelles sont continues en tout réel où elles sont définies. x ↦ 1/x est continue en tout réel a ≠ 0. x ↦ √x est continue en tout réel a **strictement** positif.
:::

::: propriete
**Valeur absolue** — Soit f définie sur un intervalle ouvert I, et a un réel de I. Si f est continue en a, alors |f| est continue en a.
:::

La raison tient en une inégalité : pour tous réels c et d, ||c| − |d|| ≤ |c − d|. L'écart entre |f(x)| et |f(a)| n'est donc jamais plus grand que l'écart entre f(x) et f(a).

::: exemple Justifier la continuité de h(x) = |x³ − 4x + 1| en a = 2
1. u(x) = x³ − 4x + 1 est un polynôme : u est continue en 2.
2. h = |u|, donc h est continue en 2 par le théorème sur la valeur absolue.
3. On n'a pas besoin de connaître le signe de u.
:::

> ⚠️ Piège classique : « |f| est continue en a, donc f l'est aussi ». Faux. Si f(x) = 1 pour x ≥ 0 et f(x) = −1 pour x < 0, alors |f| est constante, mais f saute en 0.

::: verifie À toi : nommer le bon théorème
Pourquoi g(x) = |2x + 7| est-elle continue en −5 ?

---

u(x) = 2x + 7 est affine, donc continue en −5. Alors g = |u| est continue en −5.
:::

::: retenir
f continue en a entraîne |f| continue en a. La réciproque est fausse.
:::

## ➗ Opérations et racine carrée

La fonction x ↦ √(x² + 3)/(x − 1) n'est pas dans la liste des fonctions usuelles. Comment conclure ?
On la découpe en fonctions plus simples, puis on recolle les morceaux.

::: propriete
**Opérations (admis)** — f et g définies sur un intervalle ouvert I, a dans I, k réel. Si f et g sont continues en a, alors f + g, f × g et k × f sont continues en a. Si de plus g(a) ≠ 0, alors f/g est continue en a. En particulier, si f est continue en a et f(a) ≠ 0, alors 1/f est continue en a.
:::

::: propriete
**Racine carrée** — Soit f définie et **positive** sur un intervalle ouvert I, et a dans I. Si f est continue en a, alors √f est continue en a.
:::

::: exemple Continuité de h(x) = √(x² + 3)/(x − 1) en a = 2
1. u(x) = x² + 3 est un polynôme, positif sur ℝ : √u est continue en 2.
2. v(x) = x − 1 est affine, donc continue en 2.
3. On vérifie v(2) = 1 ≠ 0.
4. h = √u/v est continue en 2 par le théorème du quotient.
:::

> ⚠️ Piège classique : appliquer le quotient sans regarder le dénominateur. On vérifie toujours g(a) ≠ 0 avant de conclure.

::: verifie À toi : enchaîner les théorèmes
Justifie que x ↦ √((x + 4)/(x − 1)) est continue en 5.

---

u(x) = (x + 4)/(x − 1) est rationnelle et définie près de 5 : elle est continue en 5. Elle est positive sur ]1, +∞[, intervalle ouvert qui contient 5. Donc √u est continue en 5.
:::

::: retenir
Somme, produit, quotient (dénominateur non nul) et racine d'une fonction positive gardent la continuité.
:::

## ↔️ Continuité à droite et à gauche

La fonction x ↦ √x n'existe pas à gauche de 0. Peut-on tout de même parler de continuité en 0 ?
On ne regarde alors les valeurs de x que d'un seul côté du point.

::: definition
**Un seul côté** — f définie sur un intervalle I, a dans I. f est **continue à droite en a** si, pour tout β > 0, il existe α > 0 tel que : si x est dans I et 0 ≤ x − a < α, alors |f(x) − f(a)| < β. Pour la **continuité à gauche**, on remplace 0 ≤ x − a < α par 0 ≤ a − x < α.
:::

::: propriete
**Lien** — f définie sur un intervalle ouvert contenant a. f est continue en a si et seulement si f est continue à droite **et** à gauche en a.
:::

Pour √f, avec f positive sur I : si f est continue à droite (ou à gauche) en a, alors √f l'est aussi (admis). La fonction x ↦ √x est ainsi continue à droite en 0.

::: exemple g(x) = x + 2 si x < 1, et g(x) = x² si x ≥ 1
1. g(1) = 1² = 1.
2. À droite, g coïncide avec x ↦ x², continue en 1 : g est continue à droite en 1.
3. À gauche, g(x) = x + 2 s'approche de 3, et 3 ≠ g(1).
4. g n'est donc pas continue à gauche en 1 : elle est discontinue en 1.
:::

La partie entière E saute à chaque entier. Près de 2, E(x) = 2 pour 2 ≤ x < 3, mais E(x) = 1 pour 1 ≤ x < 2 : E est continue à droite en 2, et pas à gauche.

> ⚠️ Piège classique : vérifier un seul côté et annoncer la continuité. Il faut les deux.

::: verifie À toi : un raccord
On pose p(x) = 5 − x si x < 3 et p(x) = x − 1 si x ≥ 3. p est-elle continue en 3 ?

---

p(3) = 2. À droite, x − 1 est affine et vaut 2 en 3. À gauche, 5 − x s'approche aussi de 2. Les deux côtés conviennent : p est continue en 3.
:::

::: retenir
Continue en a = continue à droite et continue à gauche en a.
:::

## 📏 Continuité sur un intervalle

La fonction x ↦ √(6 − 2x) vit sur ]−∞, 3]. Que veut dire « continue » sur tout cet intervalle, borne comprise ?
À l'intérieur, on regarde les deux côtés ; à la borne 3, seule la gauche existe.

::: definition
**Sur un intervalle** — f est continue sur ]a, b[ si elle est continue en tout réel de ]a, b[ (a et b finis ou infinis). Sur ]a, b] : continue sur ]a, b[ et à gauche en b. Sur [a, b[ : continue sur ]a, b[ et à droite en a. Sur [a, b] : continue sur ]a, b[, à droite en a et à gauche en b.
:::

::: propriete
**Conséquences** — Une fonction continue sur un intervalle I l'est sur tout intervalle inclus dans I. Un polynôme est continu sur tout intervalle de ℝ. Une fonction rationnelle est continue sur tout intervalle inclus dans son ensemble de définition.
:::

::: exemple f(x) = √(6 − 2x) sur ]−∞, 3]
1. u(x) = 6 − 2x est positive sur ]−∞, 3].
2. Pour a < 3, u est positive près de a et continue en a : √u est continue en a.
3. En 3, u est continue à gauche, donc √u aussi.
4. f est continue sur ]−∞, 3].
:::

> ⚠️ Piège classique : « 1/x est continue sur [−1, 1] puisqu'elle est rationnelle ». Faux : elle n'est pas définie en 0, donc cet intervalle n'est pas inclus dans D.

::: verifie À toi : lire les bornes
Sur quel intervalle x ↦ √(2x − 8) est-elle continue ?

---

2x − 8 ≥ 0 donne x ≥ 4. La fonction est continue sur [4, +∞[ : à droite seulement en 4.
:::

::: retenir
Aux bornes d'un intervalle, un seul côté suffit : à droite en la borne inférieure, à gauche en la borne supérieure.
:::

## 🗺️ Image d'un intervalle

Quand x parcourt [−1, 2], quelles valeurs prend f(x) = x² − 2 ?
On rassemble toutes ces images dans un seul ensemble, que l'on va nommer.

::: definition
**Image d'un ensemble** — f définie sur D et A une partie de D : f(A) = {f(x) ; x ∈ A}, l'ensemble des images des réels de A.
:::

::: figure Sur [−1, 2], la courbe descend jusqu'à −2 puis monte jusqu'à 2
<svg viewBox="0 0 300 240"><title>Parabole y = x² − 2 sur [−1, 2], image de cet intervalle</title><line x1="24.0" y1="216.0" x2="24.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="66.0" y1="216.0" x2="66.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="108.0" y1="216.0" x2="108.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="150.0" y1="216.0" x2="150.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="192.0" y1="216.0" x2="192.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="234.0" y1="216.0" x2="234.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="276.0" y1="216.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="216.0" x2="276.0" y2="216.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="184.0" x2="276.0" y2="184.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="152.0" x2="276.0" y2="152.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="120.0" x2="276.0" y2="120.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="88.0" x2="276.0" y2="88.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="56.0" x2="276.0" y2="56.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="24.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="120.0" x2="276.0" y2="120.0" stroke="#0f172a" stroke-width="1.4"/><line x1="150.0" y1="216.0" x2="150.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="283.0,120.0 274.0,116.0 274.0,124.0" fill="#0f172a"/><polygon points="150.0,17.0 146.0,26.0 154.0,26.0" fill="#0f172a"/><line x1="108.0" y1="120.0" x2="108.0" y2="152.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="234.0" y1="120.0" x2="234.0" y2="56.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="150.0" y1="56.0" x2="234.0" y2="56.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><polyline points="108.0,152.0 110.1,155.1 112.2,158.1 114.3,160.9 116.4,163.5 118.5,166.0 120.6,168.3 122.7,170.5 124.8,172.5 126.9,174.3 129.0,176.0 131.1,177.5 133.2,178.9 135.3,180.1 137.4,181.1 139.5,182.0 141.6,182.7 143.7,183.3 145.8,183.7 147.9,183.9 150.0,184.0 152.1,183.9 154.2,183.7 156.3,183.3 158.4,182.7 160.5,182.0 162.6,181.1 164.7,180.1 166.8,178.9 168.9,177.5 171.0,176.0 173.1,174.3 175.2,172.5 177.3,170.5 179.4,168.3 181.5,166.0 183.6,163.5 185.7,160.9 187.8,158.1 189.9,155.1 192.0,152.0 194.1,148.7 196.2,145.3 198.3,141.7 200.4,137.9 202.5,134.0 204.6,129.9 206.7,125.7 208.8,121.3 210.9,116.7 213.0,112.0 215.1,107.1 217.2,102.1 219.3,96.9 221.4,91.5 223.5,86.0 225.6,80.3 227.7,74.5 229.8,68.5 231.9,62.3 234.0,56.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="108.0" cy="152.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="234.0" cy="56.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="150.0" cy="184.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="108" y="113" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="234.0" y="134.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="162" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="140.0" y="60.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="141.0" y="134.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="276.0" y="111.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="161.0" y="28.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple f(x) = x² − 2 et A = [−1, 2]
1. Sur [−1, 0], f décroît de f(−1) = −1 à f(0) = −2.
2. Sur [0, 2], f croît de −2 à f(2) = 2.
3. On lit f([−1, 2]) = [−2, 2].
4. Sur ]−1, 2], la borne −1 est exclue, mais son image −1 est encore atteinte en x = 1 : l'image reste [−2, 2].
:::

::: propriete
**Théorème (admis)** — L'image d'un intervalle par une fonction continue est un intervalle.
:::

> ⚠️ Piège classique : prendre [f(−1), f(2)] = [−1, 2]. Les images des bornes ne suffisent pas : il faut suivre les variations.

Sans continuité, l'image peut ne pas être un intervalle.

::: verifie À toi : une fonction décroissante
f(x) = 4 − 3x est continue et décroissante sur ℝ. Que vaut f([0, 2]) ?

---

f(0) = 4 et f(2) = −2. La fonction décroît, donc f([0, 2]) = [−2, 4].
:::

::: retenir
f continue sur un intervalle I : f(I) est un intervalle. Pour le trouver, on lit les variations.
:::

## 🔍 Équations f(x) = k

L'équation x³ − 3x − 1 = 0 n'a pas de formule au programme. Peut-on au moins savoir qu'elle a des solutions ?
On compare les valeurs de la fonction aux deux bouts d'un intervalle.

::: propriete
**Théorème (admis)** — f définie et **continue sur un intervalle I**, a et b dans I avec a < b. Pour tout réel k compris entre f(a) et f(b), l'équation f(x) = k possède **au moins une** solution dans [a, b].
:::

::: figure Ici k = 0 : la courbe coupe trois fois l'axe des abscisses, et « au moins une » ne dit pas combien
<svg viewBox="0 0 300 240"><title>Courbe continue de x³ − 3x − 1 qui coupe trois fois l'axe des abscisses</title><line x1="24.0" y1="216.0" x2="24.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="66.0" y1="216.0" x2="66.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="108.0" y1="216.0" x2="108.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="150.0" y1="216.0" x2="150.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="192.0" y1="216.0" x2="192.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="234.0" y1="216.0" x2="234.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="276.0" y1="216.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="216.0" x2="276.0" y2="216.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="192.0" x2="276.0" y2="192.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="168.0" x2="276.0" y2="168.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="144.0" x2="276.0" y2="144.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="120.0" x2="276.0" y2="120.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="96.0" x2="276.0" y2="96.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="72.0" x2="276.0" y2="72.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="48.0" x2="276.0" y2="48.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="24.0" x2="276.0" y2="24.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="120.0" x2="276.0" y2="120.0" stroke="#0f172a" stroke-width="1.4"/><line x1="150.0" y1="216.0" x2="150.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="283.0,120.0 274.0,116.0 274.0,124.0" fill="#0f172a"/><polygon points="150.0,17.0 146.0,26.0 154.0,26.0" fill="#0f172a"/><polyline points="61.8,215.1 64.8,198.2 67.8,182.9 70.8,169.0 73.8,156.5 76.8,145.4 79.9,135.5 82.9,126.9 85.9,119.5 88.9,113.2 91.9,107.9 94.9,103.7 97.9,100.5 100.9,98.2 103.9,96.7 107.0,96.0 110.0,96.2 113.0,97.0 116.0,98.4 119.0,100.5 122.0,103.1 125.0,106.2 128.0,109.8 131.0,113.7 134.0,118.0 137.1,122.5 140.1,127.3 143.1,132.2 146.1,137.3 149.1,142.4 152.1,147.6 155.1,152.7 158.1,157.7 161.1,162.6 164.1,167.3 167.2,171.8 170.2,175.9 173.2,179.7 176.2,183.1 179.2,186.0 182.2,188.4 185.2,190.2 188.2,191.4 191.2,192.0 194.2,191.8 197.2,190.8 200.3,189.0 203.3,186.4 206.3,182.7 209.3,178.1 212.3,172.5 215.3,165.7 218.3,157.8 221.3,148.7 224.3,138.4 227.3,126.7 230.4,113.7 233.4,99.2 236.4,83.3 239.4,65.9 242.4,46.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="85.7" cy="120.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="135.4" cy="120.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><circle cx="228.9" cy="120.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="66.0" y="134.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="234.0" y="134.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="140.0" y="196.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><text x="140.0" y="100.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="160" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="276.0" y="111.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="161.0" y="28.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Les solutions de x³ − 3x − 1 = 0
1. f(x) = x³ − 3x − 1 est un polynôme, donc continue sur ℝ.
2. f(−2) = −3, f(−1) = 1, f(0) = −1 et f(2) = 1.
3. 0 est entre les images aux bornes de [−2, −1], de [−1, 0] et de [0, 2].
4. −1 et 0 ne sont pas solutions : les trois solutions trouvées sont distinctes. Un polynôme de degré 3 en a au plus trois : il y en a exactement trois.
:::

> ⚠️ Piège classique : « f(a) et f(b) ont le même signe, donc pas de solution ». Faux : le théorème ne dit alors rien. La courbe peut traverser l'axe deux fois entre a et b.

::: verifie À toi : localiser
Montre que x³ + 2x − 7 = 0 a une solution dans [1, 2].

---

f(x) = x³ + 2x − 7 est continue sur ℝ. f(1) = −4 et f(2) = 5, et 0 est entre −4 et 5. Il y a au moins une solution dans [1, 2].
:::

::: retenir
Continuité + k entre f(a) et f(b) : au moins une solution dans [a, b].
:::

## ✂️ Encadrer une solution

On sait que x³ + x − 3 = 0 a une solution α dans [1, 2]. Comment serrer cet encadrement ?
L'idée est de garder à chaque pas un intervalle où f change de signe.

::: methode
**Dichotomie** — f est continue sur [a, b], et f(a) et f(b) sont de signes contraires. 1. On calcule le signe de f au milieu m de [a, b]. 2. Si f(a) et f(m) sont de signes contraires, on garde [a, m]. 3. Sinon, on garde [m, b] (et si f(m) = 0, m est une solution). 4. On recommence. La longueur est divisée par 2 à chaque pas.
:::

::: exemple f(x) = x³ + x − 3 sur [1, 2]
1. f(1) = −1 et f(2) = 7 : il y a une solution dans [1, 2].
2. f(1,5) = 1,875 > 0 : on garde [1 ; 1,5].
3. f(1,25) ≈ 0,203 > 0 : on garde [1 ; 1,25].
:::

Une autre méthode est le **balayage** : on calcule f de 0,1 en 0,1 et on repère le changement de signe. Si f(a) et f(a + 0,1) sont de signes contraires, a est une **valeur approchée de α à 0,1 près par défaut**, et a + 0,1 une valeur approchée **par excès**. Pour x³ + x − 3, f(1,2) = −0,072 et f(1,3) = 0,497 : 1,2 approche α à 0,1 près par défaut, et 1,3 par excès.

> ⚠️ Piège classique : garder la moitié où f ne change pas de signe. Le théorème ne garantit une solution que sur la moitié où le signe change.

::: verifie À toi : le pas suivant
Avec f(x) = x³ + x − 3, on a α dans [1 ; 1,25]. Fais un pas de plus.

---

Le milieu est 1,125. f(1,125) ≈ −0,451 < 0. Le signe change entre 1,125 et 1,25 : α est dans [1,125 ; 1,25].
:::

::: retenir
Dichotomie : on coupe en deux et on garde la moitié où f change de signe.
:::
