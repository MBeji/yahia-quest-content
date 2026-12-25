# 🔢 Suites réelles

> 💡 « Une suite, c'est une liste numérotée : à chaque rang n, un seul nombre. »

En deuxième année, tu as étudié les suites arithmétiques et géométriques. Ce chapitre étudie des suites quelconques : leurs points, leur sens de variation, leurs bornes et les suites définies de proche en proche.

## 🏷️ Définir une suite

Une association compte ses adhérents chaque année. On obtient un nombre pour l'année 0, un pour l'année 1, un pour l'année 2.
Comment décrire toute cette liste avec une seule notation ?

::: definition
**Suite numérique** — Une suite numérique u est une fonction de ℕ dans ℝ, définie à partir d'un certain rang n₀. L'image de l'entier n est notée uₙ. Le terme u d'indice n₀ est le **premier terme** ; uₙ est le **terme d'indice n**. La suite se note (uₙ).
:::

::: exemple Premier rang et termes de uₙ = √(n − 3)/(n − 5)

1. La racine exige n ≥ 3 et le dénominateur exige n ≠ 5.
2. À partir d'un certain rang sans interruption : la suite est définie pour n ≥ 6.
3. Son premier terme est u₆ = √3.
4. On remplace n par n + 1 : uₙ₊₁ = √(n − 2)/(n − 4).

:::

> ⚠️ Piège classique : confondre uₙ₊₁ et uₙ + 1. Le premier est le terme suivant : on remplace n par n + 1 partout. Le second ajoute 1 à la valeur du terme. De même, u₂ₙ n'est pas 2uₙ.

::: retenir
L'indice dit le rang, le terme dit la valeur. Avant tout calcul, cherche à partir de quel rang la formule a un sens.
:::

::: verifie À toi : le rang de départ
On pose wₙ = 1/(n − 2). À partir de quel rang la suite est-elle définie ? Écris w₂ₙ.

---

Le dénominateur s'annule pour n = 2, donc la suite est définie pour n ≥ 3. On remplace n par 2n : w₂ₙ = 1/(2n − 2).
:::

## 📍 Représenter une suite

Un élève note chaque mois la taille d'une plante et veut la montrer sur un graphique.
Que voit-on quand on place les termes d'une suite dans un repère ?

::: definition
**Représentation graphique** — C'est l'ensemble des points Aₙ(n, uₙ). Ce sont des points isolés : on ne les relie pas. Si uₙ = f(n), ces points sont sur la courbe de la fonction f.
:::

::: figure Les points de la suite uₙ = 4n/(n + 2) sont sur la courbe (pointillés) de x ↦ 4x/(x + 2)
<svg viewBox="0 0 320 210"><title>Points A(n, 4n/(n + 2)) pour n de 0 à 8, placés sur la courbe en pointillés de la fonction x ↦ 4x/(x + 2)</title><line x1="66" y1="182" x2="66" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="98" y1="182" x2="98" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="130" y1="182" x2="130" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="162" y1="182" x2="162" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="194" y1="182" x2="194" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="226" y1="182" x2="226" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="258" y1="182" x2="258" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="290" y1="182" x2="290" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="142" x2="290" y2="142" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="102" x2="290" y2="102" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="62" x2="290" y2="62" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="22" x2="290" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="182" x2="301.2" y2="182" stroke="#0f172a" stroke-width="1.4"/><line x1="34" y1="182" x2="34" y2="8.0" stroke="#0f172a" stroke-width="1.4"/><text x="98" y="197" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="162" y="197" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">4</text><text x="226" y="197" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">6</text><text x="290" y="197" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">8</text><text x="27" y="146" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">1</text><text x="27" y="106" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="27" y="66" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">3</text><text x="27" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">4</text><text x="27" y="197" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">O</text><text x="308" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">n</text><text x="44" y="13" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u</text><polyline points="34.0,182.0 42.0,164.2 50.0,150.0 58.0,138.4 66.0,128.7 74.0,120.5 82.0,113.4 90.0,107.3 98.0,102.0 106.0,97.3 114.0,93.1 122.0,89.4 130.0,86.0 138.0,83.0 146.0,80.2 154.0,77.7 162.0,75.3 170.0,73.2 178.0,71.2 186.0,69.4 194.0,67.7 202.0,66.1 210.0,64.7 218.0,63.3 226.0,62.0 234.0,60.8 242.0,59.6 250.0,58.6 258.0,57.6 266.0,56.6 274.0,55.7 282.0,54.8 290.0,54.0" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="5 4" stroke-linejoin="round"/><circle cx="34" cy="182.0" r="4" fill="#0f6e56"/><circle cx="66" cy="128.7" r="4" fill="#0f6e56"/><circle cx="98" cy="102.0" r="4" fill="#0f6e56"/><circle cx="130" cy="86.0" r="4" fill="#0f6e56"/><circle cx="162" cy="75.3" r="4" fill="#0f6e56"/><circle cx="194" cy="67.7" r="4" fill="#0f6e56"/><circle cx="226" cy="62.0" r="4" fill="#0f6e56"/><circle cx="258" cy="57.6" r="4" fill="#0f6e56"/><circle cx="290" cy="54.0" r="4" fill="#0f6e56"/><text x="258" y="45.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">y = 4x/(x + 2)</text></svg>
:::

::: exemple Lire la représentation de uₙ = 4n/(n + 2)

1. A₀ est l'origine, car u₀ = 0.
2. A₂ a pour ordonnée 8/4 = 2.
3. A₆ a pour ordonnée 24/8 = 3.
4. Les points montent de gauche à droite et restent sous la droite d'équation y = 4.

:::

> ⚠️ Piège classique : tracer une ligne continue. Il n'existe pas de terme d'indice 2,5 : seuls les points d'abscisse entière appartiennent à la représentation.

::: retenir
Représentation d'une suite : un nuage de points (n, uₙ).
:::

::: verifie À toi : quatre points
Donne les points d'indices 0 à 3 de la suite uₙ = cos(nπ).

---

A₀(0, 1), A₁(1, −1), A₂(2, 1) et A₃(3, −1). Les ordonnées alternent entre 1 et −1.
:::

## 📈 Sens de variation

Le coût d'un atelier baisse puis remonte d'un mois à l'autre.
Comment décrire le sens d'une suite ?

::: definition
**Suite monotone** — Soit (uₙ) définie pour n ≥ n₀. Elle est **croissante** si uₙ₊₁ ≥ uₙ pour tout n ≥ n₀, **décroissante** si uₙ₊₁ ≤ uₙ pour tout n ≥ n₀. Elle est **monotone** si elle est croissante ou décroissante.
:::

::: propriete
**Trois méthodes**
- Étudier le signe de uₙ₊₁ − uₙ.
- Si tous les termes sont strictement positifs, comparer uₙ₊₁/uₙ à 1.
- Si uₙ = f(n) avec f croissante (ou décroissante) sur [0, +∞[, la suite est croissante (ou décroissante).

Une suite arithmétique de raison r vérifie uₙ₊₁ − uₙ = r : elle est croissante si r > 0, décroissante si r < 0, constante si r = 0.
Rappel de deuxième année : la somme de termes consécutifs d'une suite arithmétique vaut (nombre de termes) × (premier + dernier)/2.
:::

::: exemple Deux méthodes

1. Pour uₙ = n² + 4n : uₙ₊₁ − uₙ = 2n + 5 > 0, donc (uₙ) est croissante.
2. Pour vₙ = 5ⁿ/(n + 1), les termes sont strictement positifs.
3. vₙ₊₁/vₙ = 5(n + 1)/(n + 2).
4. Or 5n + 5 ≥ n + 2, donc ce quotient dépasse 1 : (vₙ) est croissante.

:::

> ⚠️ Piège classique : conclure sur les premiers termes. La suite (n − 10)² décroît jusqu'au rang 10, puis croît. Des exemples ne prouvent rien : il faut un calcul valable pour tout n.

::: retenir
Sens de variation : différence, quotient (termes strictement positifs) ou fonction. Une suite peut n'être ni croissante ni décroissante.
:::

::: verifie À toi : avec une fonction
Étudie le sens de variation de uₙ = 3/(n + 1) sur les entiers naturels.

---

La fonction x ↦ 3/(x + 1) est décroissante sur [0, +∞[. La suite (uₙ) est donc décroissante.
:::

## 📦 Suites majorées, minorées, bornées

La température d'une boisson posée dans une pièce ne sort pas d'un certain intervalle.
Comment le dire pour une suite ?

::: definition
**Bornes** — Soit (uₙ) définie pour n ≥ p. Elle est **majorée** s'il existe un réel M tel que uₙ ≤ M pour tout n ≥ p. Elle est **minorée** s'il existe un réel m tel que uₙ ≥ m pour tout n ≥ p. Elle est **bornée** si elle est majorée et minorée.
:::

La définition imprimée dans le manuel, pour « minorée », contient une coquille : il faut bien lire uₙ ≥ m.

::: propriete
**Avec une fonction** — Si uₙ = f(n) et si f est majorée (ou minorée) sur [0, +∞[, alors (uₙ) est majorée (ou minorée).
:::

::: exemple La suite uₙ = 5 − 4/(n + 1)

1. Pour tout entier naturel n, 0 < 4/(n + 1) ≤ 4.
2. On en déduit 1 ≤ uₙ < 5.
3. La suite est minorée par 1 et majorée par 5.
4. Elle est donc bornée.

:::

> ⚠️ Piège classique : dire « bornée » avec une seule inégalité. La suite (n²) est minorée par 0, mais elle n'est pas majorée : elle n'est pas bornée.

::: retenir
Bornée = majorée et minorée. Un majorant n'est pas forcément un terme de la suite.
:::

::: verifie À toi : encadrer
Montre que vₙ = 2 cos n − 1 est bornée.

---

Pour tout n, −1 ≤ cos n ≤ 1, donc −3 ≤ 2 cos n − 1 ≤ 1. La suite est bornée.
:::

## ✖️ Variations d'une suite géométrique

Une somme placée à intérêts augmente, un médicament dans le sang diminue.
Que décide la raison ?

::: propriete
**Rappel de deuxième année** — Si (uₙ) est géométrique de raison q et de premier terme u₀, alors uₙ = u₀ × qⁿ. Si q ≠ 1, u₀ + u₁ + … + uₙ = u₀ × (1 − qⁿ⁺¹)/(1 − q).
:::

::: propriete
**Variations et bornes** (u₀ ≠ 0)
- u₀ > 0 : croissante si q > 1, décroissante si 0 < q < 1.
- u₀ < 0 : décroissante si q > 1, croissante si 0 < q < 1.
- q = 1 : constante. q < 0 : ni croissante ni décroissante.
- Si |q| ≤ 1, la suite est bornée, car |uₙ| ≤ |u₀|.
:::

::: exemple La suite géométrique u₀ = −12, q = 1/2

1. uₙ = −12 × (1/2)ⁿ.
2. uₙ₊₁ − uₙ = 6 × (1/2)ⁿ > 0, donc la suite est croissante.
3. Comme |q| ≤ 1, elle est bornée.
4. Plus précisément, −12 ≤ uₙ < 0.

:::

> ⚠️ Piège classique : lire les variations sur la seule raison. Avec 0 < q < 1, la suite est croissante si u₀ < 0. Avec q < 0, les signes alternent.

::: retenir
Regarde la raison **et** le signe de u₀.
:::

::: verifie À toi : raison négative
On pose uₙ = 3 × (−2)ⁿ. La suite est-elle monotone ?

---

Non : u₀ = 3, u₁ = −6 et u₂ = 12. Elle descend puis remonte, car la raison est strictement négative.
:::

## 🪜 Suites récurrentes

Chaque terme se calcule à partir du précédent.
Comment voir ces termes sans tout calculer ?

::: definition
**Suite récurrente** — Elle est donnée par son premier terme et une relation uₙ₊₁ = f(uₙ).
:::

::: propriete
**Construction avec la droite y = x** — On place u₀ sur l'axe des abscisses. On monte jusqu'à la courbe de f : l'ordonnée est u₁. On va horizontalement jusqu'à la droite y = x, puis on lit u₁ en abscisse. On recommence.
:::

::: figure L'escalier construit u₁ et u₂ à partir de u₀ = 1, avec f(x) = x/2 + 3
<svg viewBox="0 0 302 288"><title>Construction en escalier des premiers termes avec la courbe de f et la droite y = x, à partir de u₀</title><line x1="68" y1="260" x2="68" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="102" y1="260" x2="102" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="136" y1="260" x2="136" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="170" y1="260" x2="170" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="204" y1="260" x2="204" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="238" y1="260" x2="238" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="272" y1="260" x2="272" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="226" x2="272" y2="226" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="192" x2="272" y2="192" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="158" x2="272" y2="158" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="124" x2="272" y2="124" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="90" x2="272" y2="90" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="56" x2="272" y2="56" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="22" x2="272" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="34" y1="260" x2="283.9" y2="260" stroke="#0f172a" stroke-width="1.4"/><line x1="34" y1="260" x2="34" y2="10.1" stroke="#0f172a" stroke-width="1.4"/><text x="27" y="275" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">O</text><text x="290" y="264" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">x</text><text x="44" y="13" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">y</text><line x1="34" y1="260" x2="272" y2="22" stroke="#94a3b8" stroke-width="1.8"/><polyline points="34,158 272,39.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><polyline points="68,260 68,141.0 153.0,141.0 153.0,98.5 195.5,98.5 195.5,77.2 216.8,77.2" fill="none" stroke="#d97706" stroke-width="1.8" stroke-linejoin="round"/><line x1="68" y1="260" x2="68" y2="260" stroke="#d97706" stroke-width="1" stroke-dasharray="4 3"/><text x="68" y="275" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u₀</text><line x1="153.0" y1="260" x2="153.0" y2="141.0" stroke="#d97706" stroke-width="1" stroke-dasharray="4 3"/><text x="153.0" y="275" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u₁</text><line x1="195.5" y1="260" x2="195.5" y2="98.5" stroke="#d97706" stroke-width="1" stroke-dasharray="4 3"/><text x="195.5" y="275" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u₂</text><text x="243.1" y="83.2" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">y = x</text><text x="78.2" y="101.9" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56">y = f(x)</text></svg>
:::

::: exemple Prouver une propriété pour tout n : u₀ = 1, uₙ₊₁ = uₙ/2 + 3

1. Au départ, u₀ = 1 vérifie uₙ ≤ 6.
2. Si uₙ ≤ 6 pour un entier n, alors uₙ₊₁ ≤ 6/2 + 3 = 6.
3. La propriété passe de chaque rang au suivant : uₙ ≤ 6 pour tout n.
4. Alors uₙ₊₁ − uₙ = 3 − uₙ/2 ≥ 0 : la suite est croissante.

:::

> ⚠️ Piège classique : remplacer n au lieu de uₙ. Dans uₙ₊₁ = f(uₙ), la fonction s'applique au terme précédent, pas au rang.

::: retenir
Vraie au premier rang et transmise d'un rang au suivant : la propriété est vraie pour tout n.
:::

::: verifie À toi : rester positif
On pose u₀ = 2 et uₙ₊₁ = uₙ² + 1. Montre que tous les termes sont positifs.

---

u₀ = 2 est positif. Si uₙ est positif, alors uₙ² + 1 est positif. Donc tous les termes sont positifs.
:::

## 🗝️ La suite auxiliaire

Un stock perd chaque mois une part fixe, puis reçoit une livraison : uₙ₊₁ = auₙ + b avec a ≠ 1.
Peut-on trouver uₙ sans calculer tous les termes précédents ?

::: propriete
**Méthode** — Soit c le réel tel que c = ac + b. La suite vₙ = uₙ − c est géométrique de raison a, car vₙ₊₁ = auₙ + b − ac − b = a × vₙ. Donc uₙ = c + (u₀ − c) × aⁿ.
:::

::: propriete
**Variations quand a > 0** — uₙ₊₁ − uₙ = a(uₙ − uₙ₋₁). Cette différence garde le signe de u₁ − u₀ : la suite est croissante si u₁ ≥ u₀, décroissante si u₁ ≤ u₀.
:::

::: exemple u₀ = 1 et uₙ₊₁ = 3uₙ − 1

1. c = 3c − 1 donne c = 1/2.
2. vₙ = uₙ − 1/2 est géométrique de raison 3, avec v₀ = 1/2.
3. Donc uₙ = 1/2 + (1/2) × 3ⁿ.
4. Comme u₁ = 2 ≥ u₀, la suite est croissante.

:::

> ⚠️ Piège classique : s'arrêter à vₙ. La question porte sur uₙ : il faut ajouter c à la fin.

::: retenir
Chercher c, poser vₙ = uₙ − c, écrire vₙ, puis revenir à uₙ = vₙ + c.
:::

::: verifie À toi : une autre suite auxiliaire
On pose u₀ = 7 et uₙ₊₁ = 0,2uₙ + 4. Exprime uₙ en fonction de n.

---

c = 0,2c + 4 donne c = 5. La suite uₙ − 5 est géométrique de raison 0,2 et de premier terme 2. Donc uₙ = 5 + 2 × 0,2ⁿ.
:::
