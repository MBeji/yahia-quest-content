# 📈 Exemples d'étude de fonctions

> 💡 « Une courbe bien étudiée tient en quatre questions : où vit la fonction, comment elle varie, vers où elle part, et ce qu'elle répète. »

Tu sais calculer une limite, une dérivée et un tableau de variation. Ici, on assemble ces outils pour étudier et tracer des polynômes, des fractions rationnelles et des racines. Dans tout le cours, D est l'ensemble de définition de f et C sa courbe dans un repère orthogonal (O, i⃗, j⃗).

## 🪞 Axe de symétrie

La courbe de f(x) = x² − 6x + 5 est une parabole. On constate que f(1) = f(5) = 0 et que f(2) = f(4) = −3.
Les réels 1 et 5 sont à la même distance de 3 : est-ce vrai pour tous les couples de ce genre ?

::: propriete
**Axe de symétrie** — Le plan est muni d'un repère orthogonal. La droite Δ d'équation x = a est un axe de symétrie de C si et seulement si, pour tout x de D, le réel 2a − x appartient à D et f(2a − x) = f(x).
:::

::: figure Les points d'abscisses 1 et 5 ont la même ordonnée : la droite Δ d'équation x = 3 partage la courbe
<svg viewBox="0 0 290 282"><title>Parabole de f et son axe x = 3</title><line x1="20" y1="262" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="262" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="262" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="262" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="262" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="262" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="262" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="262" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="262" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="262" x2="260" y2="262" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="240" x2="260" y2="240" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="218" x2="260" y2="218" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="196" x2="260" y2="196" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="174" x2="260" y2="174" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="260" y2="152" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="130" x2="260" y2="130" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="108" x2="260" y2="108" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="86" x2="260" y2="86" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="64" x2="260" y2="64" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="42" x2="260" y2="42" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="260" y2="152" stroke="#0f172a" stroke-width="1.4"/><line x1="50" y1="262" x2="50" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,152 258,148 258,156" fill="#0f172a"/><polygon points="50,13 46,22 54,22" fill="#0f172a"/><line x1="140" y1="262" x2="140" y2="20" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="80" y1="152" x2="200" y2="152" stroke="#1d4ed8" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="50.0,42.0 56.9,71.3 63.8,98.2 70.8,122.8 77.7,145.1 84.6,165.0 91.5,182.6 98.5,197.8 105.4,210.7 112.3,221.3 119.2,229.5 126.2,235.3 133.1,238.8 140.0,240.0 146.9,238.8 153.8,235.3 160.8,229.5 167.7,221.3 174.6,210.7 181.5,197.8 188.5,182.6 195.4,165.0 202.3,145.1 209.2,122.8 216.2,98.2 223.1,71.3 230.0,42.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="152" r="4" fill="#0f172a"/><circle cx="200" cy="152" r="4" fill="#0f172a"/><text x="80" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="140" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="200" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="45" y="244" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−4</text><text x="45" y="46" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="42" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="153.5" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Δ</text><text x="243.5" y="68" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text></svg>
:::

::: exemple Un axe pour g(x) = 3/(x² − 4x + 5)
1. Le discriminant de x² − 4x + 5 est négatif : D = ℝ, donc 4 − x est toujours dans D.
2. (4 − x)² − 4(4 − x) + 5 = x² − 4x + 5.
3. Ainsi g(4 − x) = g(x) pour tout x : la droite x = 2 est un axe de symétrie.
4. On peut étudier g sur [2, +∞[ seulement, puis compléter par symétrie.
:::

> ⚠️ Piège classique : « pour l'axe x = a, je compare f(a − x) et f(x) ». L'image du réel x par rapport à a est 2a − x, car a est le milieu de x et de 2a − x.

Une fonction paire est le cas a = 0 : la droite est l'axe des ordonnées.

::: retenir
Axe x = a : D symétrique par rapport à a, et f(2a − x) = f(x).
:::

::: verifie À toi : un axe à gauche
La droite x = −1 est-elle un axe de symétrie de la courbe de h(x) = (x + 1)⁴ − 3 ?

---

h est définie sur ℝ et 2a − x = −2 − x. Comme h(−2 − x) = (−1 − x)⁴ − 3 = h(x), la réponse est oui.
:::

## 🔁 Centre de symétrie

Pour f(x) = x³ − 6x² + 9x + 1, on lit f(1) = 5, f(2) = 3 et f(3) = 1.
Les réels 1 et 3 entourent 2, et la moyenne de 5 et 1 est 3 : hasard ou symétrie ?

::: propriete
**Centre de symétrie** — Le plan est muni d'un repère orthogonal. Le point I(a, b) est un centre de symétrie de C si et seulement si, pour tout x de D, le réel 2a − x appartient à D et f(2a − x) = 2b − f(x).
:::

::: exemple Prouver que I(2, 3) est centre de symétrie
1. D = ℝ, donc 4 − x est dans D.
2. f(x) = (x − 2)³ − 3(x − 2) + 3 (on le vérifie en développant).
3. f(4 − x) = (2 − x)³ − 3(2 − x) + 3 = −(x − 2)³ + 3(x − 2) + 3.
4. On obtient f(4 − x) = 6 − f(x) : I(2, 3) est un centre de symétrie.
:::

> ⚠️ Piège classique : « centre I(a, b) signifie f(2a − x) = −f(x) ». C'est vrai seulement si b = 0. Sinon il faut f(2a − x) = 2b − f(x).

Une fonction impaire est le cas I = O. Avec un centre I(a, b), on étudie f sur les réels de D supérieurs à a, puis on complète par symétrie.

::: retenir
Centre I(a, b) : D symétrique par rapport à a, et f(x) + f(2a − x) = 2b.
:::

::: verifie À toi : une somme avec inverse
I(−1, 0) est-il centre de symétrie de la courbe de k(x) = x + 1 + 1/(x + 1) ?

---

D = ℝ \ {−1} est symétrique par rapport à −1. k(−2 − x) = −x − 1 − 1/(x + 1) = −k(x) : ici b = 0, donc oui.
:::

## 🧭 Plan d'étude et branche parabolique

La courbe de f(x) = x³ − 3x² + 2 monte sans limite quand x grandit.
Se rapproche-t-elle d'une droite, ou file-t-elle de plus en plus raide ?

::: methode
**Étudier une fonction** — Déterminer D, et le réduire si f est paire, impaire ou a une symétrie. Étudier la continuité et la dérivabilité, calculer f′ et son signe. Calculer les limites et dresser le tableau de variation. Tracer C avec ses asymptotes ou ses branches paraboliques.
:::

::: propriete
**Branche parabolique d'un polynôme** (admis en général) — Si f est un polynôme de degré n ≥ 2, alors f(x)/x tend vers l'infini quand x tend vers l'infini. On dit que C admet une branche parabolique de direction (O, j⃗) au voisinage de l'infini.
:::

::: figure La courbe de x³ − 3x² + 2 : le point I(1, 0) est son centre de symétrie
<svg viewBox="0 0 266 264"><title>Courbe de x³ − 3x² + 2 et son centre I(1, 0)</title><line x1="20" y1="244" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="56" y1="244" x2="56" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="92" y1="244" x2="92" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="128" y1="244" x2="128" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="164" y1="244" x2="164" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="244" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="236" y1="244" x2="236" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="244" x2="236" y2="244" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="216" x2="236" y2="216" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="188" x2="236" y2="188" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="160" x2="236" y2="160" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="132" x2="236" y2="132" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="104" x2="236" y2="104" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="76" x2="236" y2="76" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="48" x2="236" y2="48" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="236" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="132" x2="236" y2="132" stroke="#0f172a" stroke-width="1.4"/><line x1="92" y1="244" x2="92" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="243,132 234,128 234,136" fill="#0f172a"/><polygon points="92,13 88,22 96,22" fill="#0f172a"/><polyline points="48.8,245.3 54.9,195.9 61.0,156.3 67.1,125.6 73.2,103.0 79.3,87.8 85.4,79.0 91.4,76.0 97.5,77.9 103.6,83.8 109.7,93.0 115.8,104.7 121.9,117.9 128.0,132.0 134.1,146.1 140.2,159.3 146.3,171.0 152.4,180.2 158.5,186.1 164.6,188.0 170.6,185.0 176.7,176.2 182.8,161.0 188.9,138.4 195.0,107.7 201.1,68.1 207.2,18.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="128" cy="132" r="4" fill="#0f172a"/><circle cx="92" cy="76" r="4" fill="#0f172a"/><circle cx="164" cy="188" r="4" fill="#0f172a"/><text x="56" y="146" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="164" y="146" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="200" y="146" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="87" y="192" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><text x="87" y="80" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="84" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="138.8" y="123.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="219.8" y="43.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text></svg>
:::

::: exemple Étude de f(x) = x³ − 3x² + 2
1. D = ℝ ; f est dérivable et f′(x) = 3x(x − 2).
2. f croît sur ]−∞, 0], décroît sur [0, 2], puis croît sur [2, +∞[ ; f(0) = 2 et f(2) = −2.
3. f tend vers −∞ en −∞ et vers +∞ en +∞.
4. f(x)/x = x² − 3x + 2/x tend vers +∞ des deux côtés : deux branches paraboliques de direction (O, j⃗).
5. f(2 − x) = −f(x) : I(1, 0) est centre de symétrie.
:::

> ⚠️ Piège classique : « f tend vers l'infini, donc la branche parabolique a la direction (O, i⃗) ». On regarde f(x)/x : s'il tend vers l'infini, la courbe se redresse, et la direction est (O, j⃗).

::: retenir
D, symétries, dérivée, limites, tracé. Pour un polynôme de degré au moins 2 : direction (O, j⃗).
:::

::: verifie À toi : degré quatre
Que dire des branches infinies de la courbe de p(x) = x − 2x⁴ ?

---

p(x)/x = 1 − 2x³ tend vers l'infini en +∞ et en −∞ : branches paraboliques de direction (O, j⃗).
:::

## ➗ Fractions rationnelles : décomposer avec des limites

Sous la forme (3x + 1)/(x − 1), on voit mal les asymptotes.
Peut-on écrire cette fraction comme un nombre plus une fraction simple ?

::: methode
**Trouver les coefficients** — Pour f(x) = a + b/(x − c) : b est la limite en c de (x − c)f(x), et a la limite de f en +∞. Pour f(x) = ax + b + d/(x − c) : a est la limite de f(x)/x en +∞, d la limite en c de (x − c)f(x), et b se trouve avec une valeur comme f(0).
:::

::: exemple Deux décompositions
1. f(x) = (3x + 1)/(x − 1) : (x − 1)f(x) = 3x + 1 tend vers 4 en 1, et f tend vers 3 : f(x) = 3 + 4/(x − 1).
2. Asymptotes x = 1 et y = 3 ; f′(x) = −4/(x − 1)² est négative ; centre (1, 3).
3. g(x) = (x² + x − 5)/(x − 2) : g(x)/x tend vers 1, donc a = 1 ; (x − 2)g(x) tend vers 1, donc d = 1.
4. g(0) = 5/2 = b − 1/2 donne b = 3 : g(x) = x + 3 + 1/(x − 2).
:::

La même idée sert avec deux pôles : a + b/x + c/(x + 1). On calcule la limite de x·f(x) en 0 pour b, de (x + 1)f(x) en −1 pour c, puis de f à l'infini pour a.

> ⚠️ Piège classique : « dans 3 + 4/(x − 1), les asymptotes sont x = 3 et y = 1 ». La valeur interdite 1 donne la droite verticale x = 1 ; la limite 3 à l'infini donne la droite horizontale y = 3.

::: retenir
Une limite par coefficient ; ensuite les asymptotes se lisent.
:::

::: verifie À toi : lire les asymptotes
On a (x² + 3x + 1)/x = x + 3 + 1/x. Quelles sont les asymptotes de la courbe de cette fonction ?

---

La droite x = 0, car la limite en 0 est infinie, et la droite y = x + 3, car 1/x tend vers 0 à l'infini.
:::

## √ Courbes de racines : direction (O, i⃗) et demi-tangentes

f(x) = √(2x + 6) grandit sans limite, mais de moins en moins vite.
Et que fait la courbe à son point de départ, en −3 ?

::: propriete
**Racine d'une fonction affine** — Soit f(x) = √(ax + b) avec a ≠ 0. Alors f(x)/x tend vers 0 quand x tend vers l'infini : C admet une branche parabolique de direction (O, i⃗) au voisinage de l'infini.
:::

::: propriete
**Demi-tangente verticale** — Si le taux (f(x) − f(x₀))/(x − x₀) a une limite infinie d'un côté de x₀, f n'est pas dérivable de ce côté et C admet en (x₀, f(x₀)) une demi-tangente verticale.
:::

::: figure Au point A(−3, 0), la courbe part à la verticale ; au loin elle s'incline de plus en plus vers l'horizontale
<svg viewBox="0 0 350 232"><title>Courbe de la racine de 2x + 6 et demi-tangente verticale en −3</title><line x1="20" y1="212" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="212" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="212" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="212" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="212" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="212" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="212" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="212" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="212" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="290" y1="212" x2="290" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="320" y1="212" x2="320" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="212" x2="320" y2="212" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="180" x2="320" y2="180" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="148" x2="320" y2="148" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="116" x2="320" y2="116" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="84" x2="320" y2="84" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="52" x2="320" y2="52" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="320" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="180" x2="320" y2="180" stroke="#0f172a" stroke-width="1.4"/><line x1="140" y1="212" x2="140" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="327,180 318,176 318,184" fill="#0f172a"/><polygon points="140,13 136,22 144,22" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="96.8" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="50.0,180.0 51.4,170.3 52.8,166.3 54.2,163.2 55.5,160.6 56.9,158.3 58.3,156.2 59.7,154.3 61.1,152.5 62.5,150.8 63.8,149.3 65.2,147.8 66.6,146.3 68.0,144.9 69.4,143.6 70.8,142.3 72.2,141.1 73.5,139.9 74.9,138.8 76.3,137.6 77.7,136.5 79.1,135.4 80.5,134.4 81.8,133.4 83.2,132.4 84.6,131.4 86.0,130.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="86.0,130.4 95.0,124.6 104.0,119.3 113.0,114.4 122.0,109.9 131.0,105.6 140.0,101.6 149.0,97.8 158.0,94.1 167.0,90.6 176.0,87.3 185.0,84.0 194.0,80.9 203.0,77.8 212.0,74.8 221.0,72.0 230.0,69.1 239.0,66.4 248.0,63.7 257.0,61.1 266.0,58.6 275.0,56.1 284.0,53.6 293.0,51.2 302.0,48.8 311.0,46.5 320.0,44.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="180" r="4" fill="#0f172a"/><text x="50" y="194" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−3</text><text x="170" y="194" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="290" y="194" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="135" y="120" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="135" y="56" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="132" y="193" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="39.5" y="198.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="38.0" y="110.4" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">T</text><text x="305.0" y="68.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text></svg>
:::

::: exemple Étude de f(x) = √(2x + 6)
1. D = [−3, +∞[ et, sur ]−3, +∞[, f′(x) = 1/√(2x + 6) > 0 : f est croissante.
2. En −3 : f(x)/(x + 3) = √2/√(x + 3), qui tend vers +∞. Demi-tangente verticale dirigée vers le haut.
3. f tend vers +∞ et f(x)/x tend vers 0 : branche parabolique de direction (O, i⃗).
:::

> ⚠️ Piège classique : « la limite du taux est infinie, donc la tangente est horizontale ». Une pente qui grandit sans limite donne une demi-droite verticale. La tangente horizontale vient d'un taux qui tend vers 0.

::: methode
**Racine d'un trinôme** — Écris la forme canonique. Pour √(x² − 2x + 10) = √((x − 1)² + 9), la droite x = 1 est un axe de symétrie, y = x − 1 est asymptote en +∞ et y = 1 − x est asymptote en −∞.
:::

::: retenir
√(ax + b) : direction (O, i⃗). Taux infini au bord : demi-tangente verticale.
:::

::: verifie À toi : le bord droit
Que dire de la courbe de r(x) = √(5 − x) au point d'abscisse 5 ?

---

Pour x < 5, r(x)/(x − 5) = −1/√(5 − x) tend vers −∞ : demi-tangente verticale dirigée vers le haut.
:::

## 🧩 Courbes associées

Tu connais la courbe C de f.
Combien d'autres courbes peux-tu en tirer sans refaire d'étude ?

::: propriete
**Transformations de C** (repère orthogonal) :
- x ↦ −f(x) : symétrie d'axe (O, i⃗) ; x ↦ f(−x) : symétrie d'axe (O, j⃗).
- x ↦ f(x) + k : translation de vecteur k·j⃗ ; x ↦ f(x + a) : translation de vecteur −a·i⃗.
- x ↦ |f(x)| : la partie sous (O, i⃗) est symétrisée par rapport à cet axe.
- x ↦ f(|x|) : on garde la partie x ≥ 0 et on ajoute son symétrique par rapport à (O, j⃗) ; la fonction est paire.
- x ↦ f(−|x|) : même idée en gardant la partie x ≤ 0.
:::

Pour f(x) = x² − 2x − 3, voici les courbes de |f| et de x ↦ f(|x|). Sur la première, les tirets montrent la partie repliée.

::: figure x ↦ |f(x)| : seule la partie située sous l'axe des abscisses se replie
<svg viewBox="0 0 290 282"><title>Courbe de la valeur absolue de f, avec f(x) = x² − 2x − 3</title><line x1="20" y1="262" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="50" y1="262" x2="50" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="80" y1="262" x2="80" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="110" y1="262" x2="110" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="262" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="262" x2="170" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="262" x2="200" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="230" y1="262" x2="230" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="262" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="262" x2="260" y2="262" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="240" x2="260" y2="240" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="218" x2="260" y2="218" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="196" x2="260" y2="196" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="174" x2="260" y2="174" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="260" y2="152" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="130" x2="260" y2="130" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="108" x2="260" y2="108" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="86" x2="260" y2="86" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="64" x2="260" y2="64" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="42" x2="260" y2="42" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="260" y2="152" stroke="#0f172a" stroke-width="1.4"/><line x1="110" y1="262" x2="110" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,152 258,148 258,156" fill="#0f172a"/><polygon points="110,13 106,22 114,22" fill="#0f172a"/><line x1="110" y1="218" x2="110" y2="218" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="80" y1="152" x2="92.0" y2="183.7" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="104.0" y1="208.3" x2="116.0" y2="225.9" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="128.0" y1="236.5" x2="140.0" y2="240.0" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="152.0" y1="236.5" x2="164.0" y2="225.9" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><line x1="176.0" y1="208.3" x2="188.0" y2="183.7" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="50.0,42.0 51.2,47.0 52.3,52.0 53.5,56.9 54.6,61.8 55.8,66.6 56.9,71.3 58.1,75.9 59.2,80.5 60.4,85.1 61.5,89.5 62.7,93.9 63.8,98.2 65.0,102.5 66.2,106.7 67.3,110.8 68.5,114.9 69.6,118.9 70.8,122.8 71.9,126.7 73.1,130.5 74.2,134.3 75.4,137.9 76.5,141.6 77.7,145.1 78.8,148.6 80.0,152.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="80.0,152.0 84.6,139.0 89.2,127.0 93.8,116.1 98.5,106.2 103.1,97.3 107.7,89.5 112.3,82.7 116.9,77.0 121.5,72.3 126.2,68.7 130.8,66.1 135.4,64.5 140.0,64.0 144.6,64.5 149.2,66.1 153.8,68.7 158.5,72.3 163.1,77.0 167.7,82.7 172.3,89.5 176.9,97.3 181.5,106.2 186.2,116.1 190.8,127.0 195.4,139.0 200.0,152.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="200.0,152.0 201.2,148.6 202.3,145.1 203.5,141.6 204.6,137.9 205.8,134.3 206.9,130.5 208.1,126.7 209.2,122.8 210.4,118.9 211.5,114.9 212.7,110.8 213.8,106.7 215.0,102.5 216.2,98.2 217.3,93.9 218.5,89.5 219.6,85.1 220.8,80.5 221.9,75.9 223.1,71.3 224.2,66.6 225.4,61.8 226.5,56.9 227.7,52.0 228.8,47.0 230.0,42.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="80" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="140" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="200" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="105" y="244" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−4</text><text x="105" y="68" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="102" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="248.0" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">|f|</text></svg>
:::

::: figure x ↦ f(|x|) : on garde la partie où x ≥ 0 et on la reflète à gauche
<svg viewBox="0 0 310 282"><title>Courbe de f de la valeur absolue de x, avec f(x) = x² − 2x − 3</title><line x1="20" y1="262" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="46" y1="262" x2="46" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="72" y1="262" x2="72" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="98" y1="262" x2="98" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="124" y1="262" x2="124" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="150" y1="262" x2="150" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="176" y1="262" x2="176" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="202" y1="262" x2="202" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="228" y1="262" x2="228" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="254" y1="262" x2="254" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="280" y1="262" x2="280" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="262" x2="280" y2="262" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="240" x2="280" y2="240" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="218" x2="280" y2="218" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="196" x2="280" y2="196" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="174" x2="280" y2="174" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="280" y2="152" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="130" x2="280" y2="130" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="108" x2="280" y2="108" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="86" x2="280" y2="86" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="64" x2="280" y2="64" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="42" x2="280" y2="42" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="280" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="152" x2="280" y2="152" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="262" x2="150" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="287,152 278,148 278,156" fill="#0f172a"/><polygon points="150,13 146,22 154,22" fill="#0f172a"/><polyline points="46.0,42.0 50.0,61.8 54.0,80.5 58.0,98.2 62.0,114.9 66.0,130.5 70.0,145.1 74.0,158.6 78.0,171.1 82.0,182.6 86.0,193.0 90.0,202.4 94.0,210.7 98.0,218.0 102.0,224.2 106.0,229.5 110.0,233.6 114.0,236.7 118.0,238.8 122.0,239.9 126.0,239.9 130.0,238.8 134.0,236.7 138.0,233.6 142.0,229.5 146.0,224.2 150.0,218.0" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="150.0,218.0 154.0,224.2 158.0,229.5 162.0,233.6 166.0,236.7 170.0,238.8 174.0,239.9 178.0,239.9 182.0,238.8 186.0,236.7 190.0,233.6 194.0,229.5 198.0,224.2 202.0,218.0 206.0,210.7 210.0,202.4 214.0,193.0 218.0,182.6 222.0,171.1 226.0,158.6 230.0,145.1 234.0,130.5 238.0,114.9 242.0,98.2 246.0,80.5 250.0,61.8 254.0,42.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="72" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−3</text><text x="124" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="176" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="228" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="145" y="244" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−4</text><text x="145" y="68" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="142" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="268.3" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">f(|x|)</text></svg>
:::

::: exemple Deux expressions pour f(x) = x² − 2x − 3
1. |f(x)| vaut −x² + 2x + 3 sur [−1, 3], et f(x) ailleurs.
2. f(|x|) vaut f(x) si x ≥ 0 et x² + 2x − 3 si x < 0.
3. f(x + 1) = x² − 4 : la courbe de f a été translatée de −i⃗.
:::

> ⚠️ Piège classique : « x ↦ f(x + 2) translate la courbe de 2 vers la droite ». C'est vers la gauche : au réel 0, la nouvelle fonction prend la valeur f(2).

> ⚠️ Piège classique : « |f(x)| et f(|x|), c'est pareil ». La première change les ordonnées négatives ; la seconde remplace x par une valeur positive et ne change pas le signe des images.

::: retenir
Dehors (−f, |f|, f + k) : on agit sur les ordonnées. Dedans (f(−x), f(x + a), f(|x|)) : on agit sur les abscisses.
:::

::: verifie À toi : deux mouvements
Comment obtient-on la courbe de x ↦ f(x − 4) + 1 à partir de C ?

---

Par la translation de vecteur 4·i⃗ + j⃗.
:::

## 🎚️ Discuter f(x) = m

Une droite horizontale y = m monte le long de la courbe de u(x) = x⁴ − 2x² − 1.
Combien de points communs compte-t-elle selon sa hauteur ?

::: methode
**Discuter** — Les solutions de f(x) = m sont les abscisses des points communs à C et à la droite y = m. Sur le tableau de variation, compare m aux extrema et aux limites, intervalle par intervalle. Pour une fraction, on peut aussi écrire l'équation et étudier son discriminant.
:::

::: figure La droite y = −1,5, entre −2 et −1, coupe la courbe en quatre points
<svg viewBox="0 0 290 244"><title>Courbe de x⁴ − 2x² − 1 coupée par la droite y = −1,5</title><line x1="20" y1="224" x2="20" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="224" x2="60" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="100" y1="224" x2="100" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="224" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="180" y1="224" x2="180" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="220" y1="224" x2="220" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="224" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="224" x2="260" y2="224" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="190" x2="260" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="156" x2="260" y2="156" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="122" x2="260" y2="122" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="88" x2="260" y2="88" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="54" x2="260" y2="54" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="20" x2="260" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="20" y1="122" x2="260" y2="122" stroke="#0f172a" stroke-width="1.4"/><line x1="140" y1="224" x2="140" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,122 258,118 258,126" fill="#0f172a"/><polygon points="140,13 136,22 144,22" fill="#0f172a"/><line x1="20" y1="173.0" x2="260" y2="173.0" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/><polyline points="68.0,19.4 70.8,54.6 73.5,84.6 76.3,109.8 79.1,130.8 81.8,147.8 84.6,161.4 87.4,171.9 90.2,179.6 92.9,185.0 95.7,188.2 98.5,189.8 101.2,189.9 104.0,188.8 106.8,186.7 109.5,184.0 112.3,180.8 115.1,177.3 117.8,173.7 120.6,170.1 123.4,166.7 126.2,163.7 128.9,161.0 131.7,158.9 134.5,157.3 137.2,156.3 140.0,156.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="140.0,156.0 142.8,156.3 145.5,157.3 148.3,158.9 151.1,161.0 153.8,163.7 156.6,166.7 159.4,170.1 162.2,173.7 164.9,177.3 167.7,180.8 170.5,184.0 173.2,186.7 176.0,188.8 178.8,189.9 181.5,189.8 184.3,188.2 187.1,185.0 189.8,179.6 192.6,171.9 195.4,161.4 198.2,147.8 200.9,130.8 203.7,109.8 206.5,84.6 209.2,54.6 212.0,19.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="60" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><text x="100" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="180" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="220" y="136" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="135" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><text x="135" y="160" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1</text><text x="135" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="132" y="135" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="240.0" y="166.8" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">y = −1,5</text><text x="228.0" y="37.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text></svg>
:::

::: exemple Les solutions de u(x) = m
1. u est paire ; son maximum local est u(0) = −1 et son minimum est u(1) = u(−1) = −2.
2. Si m < −2 : aucune solution. Si m = −2 : deux solutions.
3. Si −2 < m < −1 : quatre solutions. Si m = −1 : trois solutions.
4. Si m > −1 : deux solutions.
:::

> ⚠️ Piège classique : « une solution par intervalle de monotonie ». Il faut vérifier que m est atteint sur cet intervalle, et ne pas compter deux fois un point commun à deux intervalles.

::: retenir
Compter les points de la droite y = m, en comparant m aux extrema et aux limites.
:::

::: verifie À toi : des valeurs exactes
Pour u(x) = x⁴ − 2x² − 1, donne les solutions de u(x) = −1.

---

u(x) = −1 équivaut à x²(x² − 2) = 0 : les solutions sont −√2, 0 et √2.
:::

## 📏 Encadrer une racine par des polynômes

La calculatrice affiche √1,002 ≈ 1,0009995.
Peut-on retrouver cette valeur avec des additions et des produits, et dire quelle erreur on fait ?

::: methode
**Comparer des courbes** — Pour prouver g(x) ≤ f(x) ≤ h(x) sur un intervalle, où les trois fonctions sont positives, compare g(x)², f(x)² et h(x)².
:::

::: exemple Autour de √(1 + x) sur [0, 1]
1. Posons g(x) = 1 + x/2 − x²/8, positive sur [0, 1].
2. g(x)² = 1 + x − x³/8 + x⁴/64, et x⁴/64 ≤ x³/8 : donc g(x) ≤ √(1 + x).
3. Avec h(x) = g(x) + x³/16, on obtient h(x)² = 1 + x + 5x⁴/64 − x⁵/64 + x⁶/256 ≥ 1 + x.
4. Pour x = 0,002 : g(x) = 1,0009995 et h(x) − g(x) = 0,000 000 000 5.
:::

> ⚠️ Piège classique : « g(x)² ≤ f(x)², donc g(x) ≤ f(x) », sans regarder les signes. La règle vaut pour des nombres positifs : (−3)² ≥ 2² alors que −3 < 2.

::: retenir
L'écart h − g donne la précision de la valeur approchée.
:::

::: verifie À toi : la précision
Pour x = 0,1, quel écart sépare les deux polynômes g et h de l'exemple ?

---

h(x) − g(x) = x³/16 = 0,001/16 = 0,0000625.
:::

> 🏆 Tu sais mener une étude complète, puis faire travailler une seule courbe pour plusieurs fonctions. Passe aux missions.
