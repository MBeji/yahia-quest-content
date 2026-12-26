# 🚀 Limites et comportements asymptotiques

> 💡 « Une asymptote est un rendez-vous que la courbe approche d'aussi près qu'on veut. »

Au chapitre précédent, x s'approchait d'un réel et f(x) tendait vers un réel. Ici, x ou f(x) peut devenir aussi grand qu'on veut. Dans tout le cours, C désigne la courbe de f dans un repère (O, i⃗, j⃗).

## Limites infinies à l'infini

Un carré de côté x mètres a pour aire x². On choisit x de plus en plus grand : 10, puis 1000, puis un million.
L'aire finit-elle par dépasser n'importe quel nombre, même un milliard ?

::: definition
**Limite infinie en +∞** — f est définie sur [a, +∞[. lim x→+∞ f(x) = +∞ si, pour tout A > 0, il existe B > 0 tel que si x ≥ a et x > B, alors f(x) > A.
lim x→+∞ f(x) = −∞ si, pour tout A < 0, il existe B > 0 tel que si x ≥ a et x > B, alors f(x) < A.
:::

En −∞, f est définie sur ]−∞, a]. On cherche alors B < 0 tel que si x ≤ a et x < B, alors f(x) > A, avec A > 0 (limite +∞), ou f(x) < A, avec A < 0 (limite −∞).

::: figure En −∞, la courbe de x² monte et celle de x³ descend
<svg viewBox="0 0 216 320"><title>Courbes de x au carré et x au cube</title><line x1="20" y1="300" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="48" y1="300" x2="48" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="76" y1="300" x2="76" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="104" y1="300" x2="104" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="132" y1="300" x2="132" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="160" y1="300" x2="160" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="188" y1="300" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="300" x2="188" y2="300" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="272" x2="188" y2="272" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="244" x2="188" y2="244" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="216" x2="188" y2="216" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="188" x2="188" y2="188" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="160" x2="188" y2="160" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="132" x2="188" y2="132" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="188" y2="104" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="76" x2="188" y2="76" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="48" x2="188" y2="48" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="160" x2="188" y2="160" stroke="#0f172a" stroke-width="1.4"/><line x1="104" y1="300" x2="104" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="195,160 186,156 186,164" fill="#0f172a"/><polygon points="104,13 100,22 108,22" fill="#0f172a"/><polyline points="41.6,20.8 44.6,34.2 48.8,51.3 55.8,77.2 60,91 64.2,103.5 68.4,114.8 72.6,124.9 76.8,133.7 81,141.2 83.8,145.5 88,150.9 92.2,155.1 96.4,158 100.1,159.5 102.9,160 105.1,160 107.1,159.7 111.6,158 115.8,155.1 120,150.9 124.2,145.5 127,141.2 131.2,133.7 135.4,124.9 139.6,114.8 143.8,103.5 148,91 152.2,77.2 159.2,51.3 163.4,34.2 166.4,20.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="56.4,297.6 58.6,279 61.4,258.3 65.6,232 68.4,217.4 71.2,204.8 74,194.3 76.8,185.6 79.6,178.4 82.4,172.8 85.5,168 89.4,163.9 92.5,161.9 95.3,160.8 99.2,160.1 107.4,160 110.4,159.7 114.4,158.6 116.9,157.3 119.7,155.1 122.8,151.6 125.6,147.2 128.4,141.6 132.3,131.2 135.4,120.7 138.2,109.2 141,95.6 143.8,79.8 146.6,61.7 149.4,41 151.6,22.4" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="48" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="160" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="98" y="276" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><text x="98" y="52" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="96" y="174" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="39.2" y="36.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x²</text><text x="51.8" y="286" text-anchor="end" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x³</text></svg>
:::

::: exemple Prouver que (x − 3)² tend vers +∞ en +∞
1. On se donne A = 10 000 (on veut dépasser ce seuil).
2. Pour x > 103, on a x − 3 > 100 (on retranche 3).
3. Donc (x − 3)² > 10 000 (100 et x − 3 sont positifs : le carré conserve l'ordre).
4. Le même raisonnement marche pour tout A > 0, avec B = 3 + √A.
:::

> ⚠️ Piège classique : « en −∞, x³ tend vers +∞ parce qu'il devient très grand ». C'est faux : le cube d'un nombre négatif est négatif. La parité de l'exposant décide du signe.

::: propriete
**Limites de référence** — a est un réel et n un entier naturel non nul.
En +∞ : (x − a)ⁿ et √(x − a) tendent vers +∞.
En −∞ : √(a − x) et (x − a)²ⁿ tendent vers +∞, mais (x − a)²ⁿ⁻¹ tend vers −∞.
Si f tend vers +∞, alors f(x) > 0 pour x assez loin ; si f tend vers −∞, alors f(x) < 0.
:::

Étudier f au voisinage de +∞, c'est étudier f(x) quand x est positif et très grand. De même au voisinage de −∞, avec x négatif et |x| très grand.

::: verifie À toi : un autre seuil
Trouve un réel B tel que x > B entraîne 2x − 7 > 1000.

---

2x − 7 > 1000 équivaut à x > 503,5. On peut prendre B = 503,5, ou tout réel plus grand.
:::

::: retenir
Limite infinie : f(x) dépasse tout seuil dès que x est assez loin ; en −∞, regarde la parité de l'exposant.
:::

## Limite finie à l'infini et asymptote horizontale

Imprimer x affiches coûte 30 + 2x dinars. Une affiche revient donc à 2 + 30/x dinars : 5 dinars si x = 10, 2,3 dinars si x = 100.
Vers quel prix unitaire va-t-on pour une très grosse commande ?

::: definition
**Limite finie en +∞** — f est définie sur [a, +∞[. lim x→+∞ f(x) = L si, pour tout β > 0, il existe B > 0 tel que si x ≥ a et x > B, alors |f(x) − L| < β.
En −∞, f est définie sur ]−∞, a] et l'on cherche B < 0, avec x < B. Une telle limite est unique (théorème admis).
:::

::: exemple Le prix d'une affiche
1. On veut un prix à moins de 0,1 dinar de 2 : |f(x) − 2| = 30/x.
2. 30/x < 0,1 équivaut à x > 300 (car x > 0).
3. Plus généralement, x > 30/β suffit : la limite est 2.
:::

::: propriete
**L'inverse d'une limite infinie** (admis) — Si f tend vers +∞ ou vers −∞ (en +∞ ou en −∞), alors 1/f tend vers 0.
Ainsi 1/(x − a)ⁿ tend vers 0 en +∞ et en −∞ ; 1/√(x − a) tend vers 0 en +∞ ; 1/√(a − x) tend vers 0 en −∞ (n entier naturel non nul).
:::

::: definition
**Asymptote horizontale** — Si lim x→+∞ f(x) = L, la droite d'équation y = L est une asymptote horizontale à C au voisinage de +∞. La même définition vaut en −∞.
:::

La distance entre le point de C et le point de la droite, à la même abscisse x, tend alors vers 0. La courbe peut couper la droite : rien ne l'interdit.

::: verifie À toi : loin à gauche
Quelle droite est asymptote en −∞ à la courbe de f(x) = −4 + 1/(x − 2) ?

---

1/(x − 2) tend vers 0 en −∞, donc f(x) tend vers −4 : c'est la droite y = −4.
:::

::: retenir
lim f = L à l'infini : la droite horizontale y = L est asymptote.
:::

## Limites infinies en un réel et asymptote verticale

Pour f(x) = 2 + 1/(x − 1), on lit f(1,001) = 1002 et f(0,999) = −998. Le réel 1 n'est pas dans l'ensemble de définition, et les valeurs deviennent énormes tout près de lui.
Que se passe-t-il quand x se rapproche de 1 ?

::: definition
**Limite infinie en a** — f est définie sur un intervalle ouvert I, sauf en a.
lim x→a⁺ f(x) = +∞ si, pour tout A > 0, il existe α > 0 tel que si x ∈ I et 0 < x − a < α, alors f(x) > A.
À gauche, la condition devient 0 < a − x < α. f tend vers −∞ d'un côté quand −f tend vers +∞ de ce côté.
On écrit lim x→a f(x) = +∞ (ou −∞) quand les deux côtés donnent la même limite infinie.
:::

::: figure La courbe se colle à la verticale x = 1 près de 1, et à l'horizontale y = 2 au loin
<svg viewBox="0 0 288 280"><title>Courbe de f avec ses deux asymptotes en pointillés</title><line x1="20" y1="260" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="44" y1="260" x2="44" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="68" y1="260" x2="68" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="92" y1="260" x2="92" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="116" y1="260" x2="116" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="260" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="164" y1="260" x2="164" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="188" y1="260" x2="188" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="212" y1="260" x2="212" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="236" y1="260" x2="236" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="260" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="260" x2="260" y2="260" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="236" x2="260" y2="236" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="212" x2="260" y2="212" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="188" x2="260" y2="188" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="164" x2="260" y2="164" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="140" x2="260" y2="140" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="116" x2="260" y2="116" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="92" x2="260" y2="92" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="68" x2="260" y2="68" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="44" x2="260" y2="44" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="188" x2="260" y2="188" stroke="#0f172a" stroke-width="1.4"/><line x1="116" y1="260" x2="116" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,188 258,184 258,192" fill="#0f172a"/><polygon points="116,13 112,22 120,22" fill="#0f172a"/><line x1="20" y1="140" x2="260" y2="140" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="140" y1="260" x2="140" y2="20" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="20,144.8 39.8,145.7 58.3,147 74.2,148.7 85.4,150.5 95.2,152.8 101.5,154.9 104.8,156.3 109.3,158.7 112,160.5 114.7,162.7 117.4,165.4 119.5,168 121.6,171.2 123.7,175.2 126.4,182.2 129.1,192.6 131.2,205.1 132.7,218.4 134.2,238.6 135.2,259.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="144.8,20.6 145.8,41.4 147.3,61.6 148.8,74.9 150.9,87.4 153.6,97.8 156.3,104.8 158.4,108.8 160.5,112 162.6,114.6 165.3,117.3 168,119.5 170.7,121.3 175.2,123.7 178.5,125.1 184.8,127.2 194.6,129.5 205.8,131.3 221.7,133 240.2,134.3 260,135.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="68" y="203" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="188" y="203" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="236" y="203" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="110" y="240" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="110" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="110" y="48" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="147" y="203" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="110" y="135" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="108" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="236" y="157" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 2</text><text x="148" y="236" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 1</text></svg>
:::

::: propriete
**Références en a** — Pour n entier naturel non nul : 1/(x − a)²ⁿ tend vers +∞ en a ; 1/(x − a)²ⁿ⁻¹ tend vers −∞ à gauche de a et vers +∞ à droite de a.
:::

::: definition
**Asymptote verticale** — Si la limite de f à droite ou à gauche en a est infinie, la droite d'équation x = a est une asymptote verticale à C, de ce côté.
:::

::: exemple Les deux côtés de 1
1. À droite de 1, x − 1 est positif et tend vers 0 : 1/(x − 1) tend vers +∞, donc f aussi.
2. À gauche de 1, x − 1 est négatif : f(x) tend vers −∞.
3. La droite x = 1 est asymptote verticale ; la droite y = 2 est asymptote horizontale, car 1/(x − 1) tend vers 0 à l'infini.
:::

> ⚠️ Piège classique : « 1/(x − 1) tend vers +∞ en 1 ». On a oublié le côté gauche. Étudie toujours le signe du dénominateur de chaque côté.

> ⚠️ Piège classique : « la limite en 1 est infinie, donc y = 1 est asymptote ». C'est la droite verticale x = 1. Une droite y = L vient d'une limite finie à l'infini.

::: verifie À toi : un exposant pair
Que vaut la limite en −3 de g(x) = −1/(x + 3)² ?

---

(x + 3)² est positif des deux côtés et tend vers 0, donc 1/(x + 3)² tend vers +∞. Avec le signe moins, g tend vers −∞.
:::

::: retenir
Limite infinie en a : droite verticale x = a ; le signe se lit côté par côté.
:::

## Opérations sur les limites

On connaît les limites de x² et de 1/x en +∞. Faut-il refaire la preuve pour x² + 1/x ?

Les résultats suivants sont admis, en un réel comme à l'infini. L et L' sont des réels.

| lim f | lim g | lim (f + g) |
| ----- | ----- | ----------- |
| L     | L'    | L + L'      |
| L     | +∞    | +∞          |
| −∞    | L'    | −∞          |
| +∞    | +∞    | +∞          |
| −∞    | −∞    | −∞          |

| lim f | lim g  | lim (f × g) |
| ----- | ------ | ----------- |
| L     | L'     | L × L'      |
| +∞    | L' > 0 | +∞          |
| +∞    | L' < 0 | −∞          |
| +∞    | +∞     | +∞          |
| +∞    | −∞     | −∞          |
| −∞    | −∞     | +∞          |

| lim f | lim g  | lim f/g                     |
| ----- | ------ | --------------------------- |
| L     | L' ≠ 0 | L/L'                        |
| +∞    | L' > 0 | +∞                          |
| +∞    | L' < 0 | −∞                          |
| L     | +∞     | 0                           |
| L     | −∞     | 0                           |
| L ≠ 0 | 0      | infinie, règle des signes   |

Dans le dernier cas, étudie le signe du dénominateur à gauche, puis à droite.

Pour la valeur absolue : si f tend vers L, |f| tend vers |L| ; si f tend vers +∞ ou −∞, |f| tend vers +∞.

::: exemple Deux calculs directs
1. En +∞, x² tend vers +∞ et 1/x − 4 vers −4 : x² + 1/x − 4 tend vers +∞ (somme).
2. En 3⁺, x + 1 tend vers 4 et x − 3 vers 0 en restant positif.
3. Donc (x + 1)/(x − 3) tend vers +∞ (quotient et règle des signes).
:::

> ⚠️ Piège classique : « +∞ et −∞ se compensent, la somme tend vers 0 ». Or (x + 5) − x tend vers 5 et 2x − x tend vers +∞. Les tableaux ne concluent pas : transforme l'expression. Il en va de même pour 0 × ∞, ∞/∞ et 0/0.

::: verifie À toi : un produit
Que vaut la limite en +∞ de (1/x − 3)(x + 2) ?

---

1/x − 3 tend vers −3, réel négatif, et x + 2 tend vers +∞ : le produit tend vers −∞.
:::

::: retenir
Applique le tableau ; s'il ne contient pas ton cas, transforme d'abord l'expression.
:::

## Polynômes et fractions rationnelles à l'infini

En +∞, dans −x⁴ + 4x + 1, le terme −x⁴ tire vers le bas et 4x tire vers le haut. Qui gagne ?

On factorise par la plus grande puissance : −x⁴ + 4x + 1 = −x⁴(1 − 4/x³ − 1/x⁴). La parenthèse tend vers 1.

::: propriete
À l'infini, un polynôme non nul a la même limite que son terme de plus haut degré. Une fraction rationnelle a la même limite que le quotient des termes de plus haut degré de son numérateur et de son dénominateur.
:::

::: exemple Trois limites
1. −x⁴ + 4x + 1 a la limite de −x⁴ : −∞ en +∞ et en −∞.
2. (6x² − x)/(2x² + 5) a la limite de 6x²/(2x²) : 3.
3. (x³ + 1)/(4 − x²) a la limite de x³/(−x²) = −x : +∞ en −∞.
:::

Cette règle ne vaut qu'à l'infini. En un réel, on utilise tout le polynôme : x³ + x vaut 2 en 1, et non 1.

::: verifie À toi : des degrés différents
Que vaut la limite en −∞ de (5x + 1)/(x² − 3) ?

---

C'est la limite de 5x/x² = 5/x, c'est-à-dire 0.
:::

::: retenir
À l'infini : terme dominant (polynôme) ou quotient des termes dominants (fraction).
:::

## Limites de √f et expression conjuguée

√(x² + 8x) et x deviennent tous deux très grands quand x grandit.
Leur différence grandit-elle aussi, ou reste-t-elle proche d'un nombre ?

::: propriete
(Admis.) f est une fonction positive, a est un réel ou l'infini, L un réel. Si f tend vers L en a, alors √f tend vers √L. Si f tend vers +∞, alors √f tend vers +∞.
:::

::: exemple La différence avec x, en +∞
1. √(x² + 8x) − x = 8x/(√(x² + 8x) + x) (on multiplie par l'expression conjuguée).
2. Pour x > 0, √(x² + 8x) = x·√(1 + 8/x) (car √(x²) = x).
3. Le quotient devient 8/(√(1 + 8/x) + 1) (on simplifie par x).
4. √(1 + 8/x) tend vers 1 : la limite est 4.
:::

> ⚠️ Piège classique : « √(4x² + 1) = x·√(4 + 1/x²), même en −∞ ». Pour x < 0, √(x²) = −x. On a donc √(4x² + 1)/x = −√(4 + 1/x²), qui tend vers −2 en −∞.

::: verifie À toi : une racine d'une fraction
Que vaut la limite en +∞ de √((x + 2)/(25x − 1)) ?

---

La fraction tend vers 1/25, donc sa racine tend vers 1/5.
:::

::: retenir
La limite passe sous la racine ; pour une différence avec une racine, pense au conjugué, et √(x²) = |x|.
:::

## Asymptotes obliques et position relative

Pour x très grand, f(x) = x + 1 + 2/(x − 2) ressemble à x + 1 : l'écart 2/(x − 2) vaut 0,02 pour x = 102.
Comment dire cette ressemblance avec une limite ?

::: definition
**Asymptote oblique** — Si lim x→+∞ (f(x) − (αx + β)) = 0, la droite d'équation y = αx + β est une asymptote oblique à C au voisinage de +∞. La même définition vaut en −∞.
:::

::: figure La courbe C suit la droite Δ d'équation y = x + 1 ; les deux asymptotes se coupent en I
<svg viewBox="0 0 268 304"><title>Courbe C, droite Δ en pointillés et point I</title><line x1="20" y1="284" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="42" y1="284" x2="42" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="64" y1="284" x2="64" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="86" y1="284" x2="86" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="108" y1="284" x2="108" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="130" y1="284" x2="130" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="152" y1="284" x2="152" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="174" y1="284" x2="174" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="196" y1="284" x2="196" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="218" y1="284" x2="218" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="240" y1="284" x2="240" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="284" x2="240" y2="284" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="262" x2="240" y2="262" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="240" x2="240" y2="240" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="218" x2="240" y2="218" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="196" x2="240" y2="196" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="174" x2="240" y2="174" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="240" y2="152" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="130" x2="240" y2="130" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="108" x2="240" y2="108" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="86" x2="240" y2="86" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="64" x2="240" y2="64" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="42" x2="240" y2="42" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="240" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="218" x2="240" y2="218" stroke="#0f172a" stroke-width="1.4"/><line x1="86" y1="284" x2="86" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="247,218 238,214 238,222" fill="#0f172a"/><polygon points="86,13 82,22 90,22" fill="#0f172a"/><line x1="20" y1="262" x2="240" y2="42" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="130" y1="284" x2="130" y2="20" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="20,270.8 35.9,256.3 50.5,243.6 62.7,233.6 73.3,225.7 79.5,221.6 83.6,219.2 90.1,216.1 93.4,215 96.1,214.4 98,214.2 100.8,214.3 102.7,214.7 104.9,215.6 107.1,217.1 108.9,218.9 110.9,221.7 112.5,224.7 115.1,231.7 117.3,240.7 119.1,251.4 121,268.1 122.2,284" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="137.8,20 139,35.9 140.9,52.6 142.7,63.3 144.9,72.3 147.5,79.3 149.1,82.3 151.1,85.1 152.9,86.9 155.1,88.4 157.3,89.3 159.2,89.7 162,89.8 163.9,89.6 166.6,89 169.9,87.9 172.7,86.7 177.8,84 186.7,78.3 197.3,70.4 209.5,60.4 224.1,47.7 240,33.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="130" cy="152" r="4" fill="#0f172a"/><text x="140" y="157" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="174" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="218" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="80" y="134" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="80" y="46" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="122" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="95" y="234" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="230" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text><text x="190" y="63.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text></svg>
:::

::: exemple Étudier f(x) = (x² − x)/(x − 2)
1. On fait apparaître x − 2 au numérateur : x² − x = (x − 2)(x + 1) + 2. Donc, pour x ≠ 2, f(x) = x + 1 + 2/(x − 2).
2. f(x) − (x + 1) = 2/(x − 2) tend vers 0 à l'infini : Δ est asymptote en +∞ et en −∞.
3. Pour x > 2, l'écart est positif : C est au-dessus de Δ.
4. Pour x < 2, l'écart est négatif : C est au-dessous de Δ.
:::

> ⚠️ Piège classique : « l'écart f(x) − (x + 1) est positif, donc la droite est au-dessus ». C'est l'inverse : f(x) est alors plus grand que l'ordonnée de la droite, la courbe est au-dessus.

::: methode
**Situer C** — Étudie le signe de f(x) − (αx + β). Avec une racine, comme √(x² + 4x + 3), écris la forme canonique (x + 2)² − 1 : la droite y = x + 2 convient en +∞ et la droite y = −x − 2 en −∞. En effet, f(x) − (x + 2) = −1/(f(x) + x + 2) tend vers 0 en +∞.
:::

On compare de même deux courbes : si f(x) − g(x) tend vers 0, la courbe de g est asymptote à C et g est une approximation de f au loin. Par exemple, x² + 3/x approche x².

::: verifie À toi : au-dessus ou au-dessous ?
h(x) = 2x − 3/x², pour x ≠ 0. Situe la courbe de h par rapport à la droite y = 2x.

---

h(x) − 2x = −3/x² est négatif : la courbe est au-dessous de la droite. Cet écart tend vers 0 à l'infini, donc la droite est asymptote.
:::

::: retenir
Écart avec la droite : sa limite 0 donne l'asymptote, son signe donne la position.
:::

## Centre de symétrie

Sur la figure précédente, les deux branches semblent se répondre autour de I(2, 3). Comment le prouver ?

La symétrie de centre I(a, b), notée S_I, envoie M(x, y) sur N(2a − x, 2b − y).

::: propriete
I(a, b) est un centre de symétrie de C si, pour tout x de D, le réel 2a − x est dans D et f(2a − x) = 2b − f(x).
:::

::: exemple Le point I(2, 3)
1. Ici D = ℝ \ {2} : si x ≠ 2, alors 4 − x ≠ 2.
2. f(4 − x) = 5 − x + 2/(2 − x) = 5 − x − 2/(x − 2).
3. 6 − f(x) = 5 − x − 2/(x − 2).
4. Les deux expressions sont égales : I est un centre de symétrie de C.
:::

::: verifie À toi : le point image
Quelle est l'image de M(5, −1) par la symétrie de centre I(2, 3) ?

---

N a pour coordonnées (4 − 5, 6 − (−1)), soit (−1, 7).
:::

::: retenir
Centre I(a, b) : D symétrique par rapport à a, et f(2a − x) + f(x) = 2b.
:::

> 🏆 Tu sais décrire une courbe jusqu'à ses bords. Passe aux missions.
