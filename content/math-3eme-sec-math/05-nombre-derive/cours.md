# 📐 Nombre dérivé

> 💡 « Zoome sur une courbe lisse : de près, elle ressemble à une droite. »

Ce chapitre mesure la pente d'une courbe en un point. Il sert pour la vitesse, la tangente et le calcul approché. Dans tout le cours, les figures et les droites sont rapportées à un repère (O, i⃗, j⃗).

## 🚗 De la vitesse moyenne au nombre dérivé

Une bille parcourt d(t) = 2t² mètres en t secondes. Entre 3 s et 3 + h secondes (h ≠ 0), sa **vitesse moyenne** est la distance parcourue divisée par la durée.
Quelle est sa vitesse à l'instant 3 exactement ?

::: figure Les sécantes (AM₁) puis (AM₂) se rapprochent de la tangente T quand le point M se rapproche de A
<svg viewBox="0 0 300 250"><title>Parabole, deux sécantes (AM₁) et (AM₂) en pointillés et la tangente T au point A</title><line x1="70" y1="220" x2="70" y2="26.8" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="220" x2="140" y2="26.8" stroke="#e2e8f0" stroke-width="1"/><line x1="210" y1="220" x2="210" y2="26.8" stroke="#e2e8f0" stroke-width="1"/><line x1="280" y1="220" x2="280" y2="26.8" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="220" x2="280" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="178" x2="280" y2="178" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="136" x2="280" y2="136" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="94" x2="280" y2="94" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="52" x2="280" y2="52" stroke="#e2e8f0" stroke-width="1"/><line x1="28" y1="220" x2="280" y2="220" stroke="#0f172a" stroke-width="1.4"/><line x1="70" y1="220" x2="70" y2="26.8" stroke="#0f172a" stroke-width="1.4"/><polygon points="287,220 278,216 278,224" fill="#0f172a"/><polygon points="70,19.8 66,28.8 74,28.8" fill="#0f172a"/><text x="140" y="235" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="210" y="235" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="280" y="235" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="63" y="182" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="63" y="140" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="63" y="98" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="63" y="56" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="62" y="235" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="70.0,220.0 73.5,219.9 77.0,219.8 80.5,219.5 84.0,219.2 87.5,218.7 91.0,218.1 94.5,217.4 98.0,216.6 101.5,215.7 105.0,214.8 108.5,213.6 112.0,212.4 115.5,211.1 119.0,209.7 122.5,208.2 126.0,206.6 129.5,204.8 133.0,203.0 136.5,201.0 140.0,199.0 143.5,196.8 147.0,194.6 150.5,192.2 154.0,189.8 157.5,187.2 161.0,184.5 164.5,181.7 168.0,178.8 171.5,175.8 175.0,172.8 178.5,169.5 182.0,166.2 185.5,162.8 189.0,159.3 192.5,155.7 196.0,152.0 199.5,148.1 203.0,144.2 206.5,140.1 210.0,136.0 213.5,131.7 217.0,127.4 220.5,122.9 224.0,118.4 227.5,113.7 231.0,108.9 234.5,104.0 238.0,99.0 241.5,93.9 245.0,88.8 248.5,83.4 252.0,78.0 255.5,72.5 259.0,66.9 262.5,61.2 266.0,55.4 269.5,49.4 273.0,43.4 276.5,37.2 280.0,31.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><line x1="98" y1="246.88" x2="276.5" y2="43.39" stroke="#64748b" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="98" y1="236.8" x2="220.5" y2="126.55" stroke="#64748b" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="91" y1="228.4" x2="280" y2="115" stroke="#b45309" stroke-width="2.4"/><circle cx="140" cy="199" r="4" fill="#0f172a"/><circle cx="266" cy="55.36" r="4" fill="#0f172a"/><text x="252" y="53.36" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><circle cx="210" cy="136" r="4" fill="#0f172a"/><text x="196" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><text x="144" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="276" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text></svg>
:::

::: definition
**Nombre dérivé** — Soit f définie sur un intervalle ouvert I et a un réel de I. f est **dérivable en a** s'il existe un réel ℓ tel que la limite de (f(a + h) − f(a))/h, quand h tend vers 0, vaut ℓ. De façon équivalente, (f(x) − f(a))/(x − a) tend vers ℓ quand x tend vers a. Ce réel ℓ est le **nombre dérivé** de f en a, noté f′(a).
:::

La **vitesse instantanée** à l'instant t₀ est la limite de la vitesse moyenne entre t₀ et t₀ + h, quand h tend vers 0. De même, pour une quantité produite q(t), le **taux de production instantané** est la limite du taux moyen (q(t₀ + h) − q(t₀))/h.

::: exemple La vitesse de la bille à l'instant 3

1. d(3 + h) − d(3) = 2(3 + h)² − 18 = 12h + 2h².
2. La vitesse moyenne vaut (12h + 2h²)/h = 12 + 2h.
3. Quand h tend vers 0, elle tend vers 12. La vitesse instantanée est d′(3) = 12 m/s.

:::

> ⚠️ Piège classique : remplacer h par 0 dès le début. On obtient 0/0, qui ne dit rien. On simplifie d'abord par h, puis on passe à la limite.

::: retenir
f′(a) est la limite du taux (f(a + h) − f(a))/h. La limite doit être un nombre réel.
:::

::: verifie À toi : un taux à simplifier
Soit f(x) = x². Simplifie (f(5 + h) − f(5))/h, puis donne f′(5).

---

f(5 + h) − f(5) = 10h + h². Le taux vaut 10 + h, donc f′(5) = 10.
:::

## 📏 La tangente

On connaît le point A(a, f(a)) de la courbe et le nombre f′(a).
Quelle droite suit le mieux la courbe près de A ?

::: propriete
**Tangente** — Soit f définie sur un intervalle ouvert I et a un réel de I. f est dérivable en a si et seulement si sa courbe admet au point A(a, f(a)) une tangente de pente un nombre réel. Son équation est y = f′(a)(x − a) + f(a). Le vecteur u⃗(1 ; f′(a)) la dirige.
:::

::: exemple Tangente à la courbe de f(x) = x² − 2x + 3 au point d'abscisse 2

1. f(2) = 3.
2. f(2 + h) − f(2) = 2h + h², donc f′(2) = 2.
3. La tangente a pour équation y = 2(x − 2) + 3, soit y = 2x − 1.

:::

> ⚠️ Piège classique : échanger f(a) et f′(a). f(a) est l'ordonnée du point de contact ; f′(a) est la pente de la tangente.

> ⚠️ Piège classique : écrire y = f′(a)x + f(a). La pente s'applique à l'écart x − a, pas à x.

::: retenir
Tangente en a : y = f′(a)(x − a) + f(a). Deux tangentes parallèles ont le même nombre dérivé.
:::

::: verifie À toi : lire une équation
On admet que la courbe de x ↦ 1/x a, au point d'abscisse 2, une pente égale à −1/4. Écris l'équation de la tangente.

---

Le point de contact est (2, 1/2). Donc y = −(1/4)(x − 2) + 1/2, soit y = −x/4 + 1.
:::

## 🔍 Approximation affine et continuité

Comment estimer (2,01)³ sans calculatrice ?
Près de 2, la courbe de x ↦ x³ et sa tangente sont presque confondues.

::: definition
**Approximation affine** — Si f est dérivable en a, alors f(a) + f′(a)h est une approximation affine de f(a + h). On écrit f(a + h) ≃ f(a) + f′(a)h, pour h voisin de 0.
:::

::: exemple Estimer (2,01)³

1. On pose f(x) = x³, a = 2 et h = 0,01.
2. f(2) = 8 et f′(2) = 12 (le taux vaut 12 + 6h + h²).
3. (2,01)³ ≃ 8 + 12 × 0,01 = 8,12. La valeur exacte est 8,120601.

:::

::: propriete
**Dérivable implique continue** — Soit f définie sur un intervalle ouvert I et a un réel de I. Si f est dérivable en a, alors f est continue en a.
:::

> ⚠️ Piège classique : croire la réciproque vraie. La fonction x ↦ |x| est continue en 0, mais elle n'y est pas dérivable.

::: retenir
f(a + h) ≃ f(a) + f′(a)h pour h petit. Dérivable en a entraîne continue en a, pas l'inverse.
:::

::: verifie À toi : estimer un inverse
On admet que la pente de x ↦ 1/x en 2 vaut −1/4. Estime 1/2,04.

---

1/2,04 ≃ 1/2 − (1/4) × 0,04 = 0,49.
:::

## 📚 Les nombres dérivés usuels

Faut-il refaire la limite à chaque fois ?
Non : on établit une fois pour toutes les résultats des fonctions courantes.

::: propriete
**Fonctions usuelles** — Les résultats suivants sont à connaître.

| Fonction f | f′(a) | Condition sur a |
| --- | --- | --- |
| x ↦ β | 0 | a réel |
| x ↦ αx + β | α | a réel |
| x ↦ (x − α)² + β | 2(a − α) | a réel |
| x ↦ 1/(αx + β) (α ≠ 0) | −α/(αa + β)² | a ≠ −β/α |
| x ↦ √(x + α) | 1/(2√(a + α)) | a > −α |
| x ↦ (αx + β)/(λx + γ) (λ ≠ 0) | (αγ − λβ)/(λa + γ)² | a ≠ −γ/λ |

:::

Lu à l'envers, un nombre dérivé donne une limite : quand x tend vers 4, (√x − 2)/(x − 4) tend vers f′(4) = 1/4, avec f(x) = √x.

::: exemple Appliquer le tableau

1. f(x) = (x − 1)² + 4 en 3 : f′(3) = 2 × (3 − 1) = 4.
2. g(x) = 1/(2x − 1) en 2 : g′(2) = −2/(2 × 2 − 1)² = −2/9.

:::

> ⚠️ Piège classique : appliquer la formule hors de sa condition. La fonction x ↦ √(x + α) est définie en −α, mais la formule ne vaut que pour a > −α.

::: retenir
Avant d'appliquer une ligne du tableau, vérifie que a respecte sa condition.
:::

::: verifie À toi : une racine
Soit f(x) = √(x + 3). Calcule f′(6).

---

6 > −3, donc f′(6) = 1/(2√9) = 1/6.
:::

## ➕ Opérations et racine carrée

On connaît f′(a) et g′(a).
Que vaut le nombre dérivé de la somme, du produit ou du quotient ?

::: propriete
**Opérations** — Soit f et g définies sur un intervalle ouvert I et dérivables en a ∈ I, α et β deux réels.

| Fonction | Nombre dérivé en a |
| --- | --- |
| f + g | f′(a) + g′(a) |
| αf + βg | αf′(a) + βg′(a) |
| fg | f′(a)g(a) + g′(a)f(a) |
| fᵏ (k entier, k > 1) | k·f′(a)·(f(a))ᵏ⁻¹ |
| 1/f, si f(a) ≠ 0 | −f′(a)/(f(a))² |
| g/f, si f(a) ≠ 0 | (g′(a)f(a) − g(a)f′(a))/(f(a))² |

Un polynôme f(x) = b₀ + b₁x + b₂x² + … + bₖxᵏ est dérivable en a, et f′(a) = b₁ + 2b₂a + … + k·bₖaᵏ⁻¹.
:::

::: propriete
**Racine carrée** (admis) — Soit f définie et positive sur un intervalle ouvert I, et a ∈ I. Si f est dérivable en a et si f(a) > 0, alors √f est dérivable en a et (√f)′(a) = f′(a)/(2√f(a)).
:::

::: exemple Avec f(x) = x² + x et g(x) = x³, en a = 1

1. f(1) = 2, f′(1) = 3, g(1) = 1 et g′(1) = 3.
2. (fg)′(1) = 3 × 1 + 3 × 2 = 9.
3. (g/f)′(1) = (3 × 2 − 1 × 3)/4 = 3/4.
4. (√f)′(1) = 3/(2√2).

:::

> ⚠️ Piège classique : dériver un produit ou un quotient terme à terme. En général, (fg)′(a) n'est pas f′(a) × g′(a).

> ⚠️ Piège classique : oublier le facteur f′(a) dans une puissance ou une racine.

::: retenir
Produit : f′g + g′f. Quotient g/f : (g′f − gf′)/f². Puissance et racine : n'oublie pas f′(a).
:::

::: verifie À toi : une puissance
f est dérivable en a, avec f(a) = 2 et f′(a) = 5. Calcule (f³)′(a).

---

3 × 5 × 2² = 60.
:::

## ↔️ Dériver à droite, dériver à gauche

La courbe de x ↦ |x − 3| forme une pointe au point d'abscisse 3.
La pente dépend-elle du côté d'où l'on arrive ?

::: definition
**Nombre dérivé d'un côté** — Si f est définie sur [a, b[ et si (f(a + h) − f(a))/h a une limite finie quand h tend vers 0 par valeurs positives, f est **dérivable à droite** en a ; cette limite est f′_d(a). Si f est définie sur ]b, a] et si la limite est finie quand h tend vers 0 par valeurs négatives, f est **dérivable à gauche** en a ; on la note f′_g(a).
:::

::: propriete
**Les deux côtés** — Soit f définie sur un intervalle ouvert I et a ∈ I. f est dérivable en a si et seulement si elle est dérivable à droite et à gauche en a avec f′_g(a) = f′_d(a). Alors f′(a) est leur valeur commune.
:::

::: exemple La fonction f(x) = |x − 3| en 3

1. Pour h > 0, le taux vaut |h|/h = 1 : f′_d(3) = 1.
2. Pour h < 0, le taux vaut |h|/h = −1 : f′_g(3) = −1.
3. Les deux nombres diffèrent : f n'est pas dérivable en 3.

:::

> ⚠️ Piège classique : conclure à la dérivabilité avec un seul côté, ou parce que les deux côtés existent. Il faut qu'ils soient égaux.

::: retenir
Dérivable en a : droite et gauche existent et sont égales.
:::

::: verifie À toi : un raccord
f(x) = x² + 1 si x ≤ 0 et f(x) = x³ + x + 1 si x > 0. f est-elle dérivable en 0 ?

---

À gauche, le taux vaut h : f′_g(0) = 0. À droite, il vaut h² + 1 : f′_d(0) = 1. f n'est pas dérivable en 0.
:::

## ↗️ Demi-tangentes

Quand la pente n'est pas la même des deux côtés, la courbe a une **demi-droite** tangente de chaque côté.

::: figure Au point anguleux A, la courbe de x ↦ |x² − 2x| a une demi-tangente à droite et une autre à gauche
<svg viewBox="0 0 320 200"><title>Courbe de x ↦ |x² − 2x| avec ses deux demi-tangentes au point anguleux A d’abscisse 2</title><line x1="60" y1="186" x2="60" y2="25" stroke="#e2e8f0" stroke-width="1"/><line x1="130" y1="186" x2="130" y2="25" stroke="#e2e8f0" stroke-width="1"/><line x1="200" y1="186" x2="200" y2="25" stroke="#e2e8f0" stroke-width="1"/><line x1="270" y1="186" x2="270" y2="25" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="165" x2="298" y2="165" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="130" x2="298" y2="130" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="95" x2="298" y2="95" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="60" x2="298" y2="60" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="25" x2="298" y2="25" stroke="#e2e8f0" stroke-width="1"/><line x1="32" y1="130" x2="298" y2="130" stroke="#0f172a" stroke-width="1.4"/><line x1="60" y1="186" x2="60" y2="25" stroke="#0f172a" stroke-width="1.4"/><polygon points="305,130 296,126 296,134" fill="#0f172a"/><polygon points="60,18 56,27 64,27" fill="#0f172a"/><text x="130" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="200" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="270" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="53" y="99" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="53" y="64" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="53" y="169" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><text x="52" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="35.5,101.2 37.5,103.9 39.6,106.6 41.6,109.2 43.7,111.8 45.7,114.2 47.8,116.7 49.8,119.0 51.8,121.4 53.9,123.6 55.9,125.8 58.0,127.9 60.0,130.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60.0,130.0 62.8,127.3 65.6,124.6 68.4,122.1 71.2,119.7 74.0,117.4 76.8,115.2 79.6,113.1 82.4,111.2 85.2,109.3 88.0,107.6 90.8,106.0 93.6,104.5 96.4,103.1 99.2,101.8 102.0,100.6 104.8,99.5 107.6,98.6 110.4,97.7 113.2,97.0 116.0,96.4 118.8,95.9 121.6,95.5 124.4,95.2 127.2,95.1 130.0,95.0 132.8,95.1 135.6,95.2 138.4,95.5 141.2,95.9 144.0,96.4 146.8,97.0 149.6,97.7 152.4,98.6 155.2,99.5 158.0,100.6 160.8,101.8 163.6,103.1 166.4,104.5 169.2,106.0 172.0,107.6 174.8,109.3 177.6,111.2 180.4,113.1 183.2,115.2 186.0,117.4 188.8,119.7 191.6,122.1 194.4,124.6 197.2,127.3 200.0,130.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="200.0,130.0 202.6,127.4 205.1,124.7 207.7,121.9 210.3,119.0 212.8,116.0 215.4,112.9 218.0,109.7 220.5,106.5 223.1,103.1 225.7,99.6 228.2,96.1 230.8,92.4 233.4,88.7 235.9,84.8 238.5,80.9 241.1,76.9 243.6,72.8 246.2,68.6 248.8,64.2 251.3,59.8 253.9,55.3 256.5,50.8 259.0,46.1 261.6,41.3 264.2,36.4 266.7,31.5 269.3,26.4 271.9,21.2 274.4,16.0 277.0,10.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><line x1="200" y1="130" x2="252.5" y2="77.5" stroke="#b45309" stroke-width="2.6"/><line x1="200" y1="130" x2="147.5" y2="77.5" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="255.3,74.7 250.8,84.3 245.7,79.2" fill="#b45309"/><polygon points="144.7,74.7 154.3,79.2 149.2,84.3" fill="#1d4ed8"/><circle cx="200" cy="130" r="4" fill="#0f172a"/><text x="203" y="161" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="280" y="85.5" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">droite</text><text x="143.5" y="67.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">gauche</text></svg>
:::

::: propriete
**Demi-tangentes** — Soit f définie sur un intervalle ouvert I et a ∈ I. f est dérivable à droite en a si et seulement si la courbe admet en A(a, f(a)) la demi-tangente y = f′_d(a)(x − a) + f(a), x ≥ a, dirigée par u⃗_d(1 ; f′_d(a)). f est dérivable à gauche en a si et seulement si la courbe admet en A la demi-tangente y = f′_g(a)(x − a) + f(a), x ≤ a, dirigée par u⃗_g(−1 ; −f′_g(a)).
:::

::: propriete
**Demi-tangente verticale** (repère orthogonal) — Si f est continue en a du côté étudié et si le taux (f(a + h) − f(a))/h tend vers +∞ ou vers −∞ quand h tend vers 0 d'un côté, la courbe admet au point d'abscisse a une demi-tangente verticale. À droite, avec +∞, elle part vers le haut ; avec −∞, vers le bas. À gauche, c'est l'inverse.
:::

::: figure La courbe de la racine carrée part de l'origine le long d'une demi-tangente verticale
<svg viewBox="0 0 280 190"><title>Courbe de la fonction racine carrée et sa demi-tangente verticale à l’origine, dirigée vers le haut</title><line x1="40" y1="175" x2="40" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="90" y1="175" x2="90" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="140" y1="175" x2="140" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="190" y1="175" x2="190" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="240" y1="175" x2="240" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="15" y1="150" x2="260" y2="150" stroke="#e2e8f0" stroke-width="1"/><line x1="15" y1="100" x2="260" y2="100" stroke="#e2e8f0" stroke-width="1"/><line x1="15" y1="50" x2="260" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="15" y1="150" x2="260" y2="150" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="175" x2="40" y2="20" stroke="#0f172a" stroke-width="1.4"/><polygon points="267,150 258,146 258,154" fill="#0f172a"/><polygon points="40,13 36,22 44,22" fill="#0f172a"/><text x="90" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="140" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="190" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="240" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="33" y="104" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="33" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="32" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="40.0,150.0 40.1,148.3 40.2,146.6 40.5,144.9 40.9,143.2 41.5,141.5 42.1,139.8 42.9,138.0 43.7,136.3 44.7,134.6 45.8,132.9 47.1,131.2 48.4,129.5 49.9,127.8 51.4,126.1 53.1,124.4 54.9,122.7 56.9,121.0 58.9,119.2 61.1,117.5 63.3,115.8 65.7,114.1 68.3,112.4 70.9,110.7 73.6,109.0 76.5,107.3 79.5,105.6 82.6,103.9 85.8,102.2 89.1,100.5 92.5,98.8 96.1,97.0 99.8,95.3 103.6,93.6 107.5,91.9 111.5,90.2 115.6,88.5 119.9,86.8 124.3,85.1 128.8,83.4 133.4,81.7 138.1,80.0 143.0,78.3 147.9,76.5 153.0,74.8 158.2,73.1 163.5,71.4 168.9,69.7 174.5,68.0 180.1,66.3 185.9,64.6 191.8,62.9 197.8,61.2 204.0,59.5 210.2,57.8 216.6,56.0 223.0,54.3 229.6,52.6 236.4,50.9 243.2,49.2 250.1,47.5" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><line x1="40" y1="150" x2="40" y2="70" stroke="#b45309" stroke-width="4"/><polygon points="40.0,66.0 43.6,76.0 36.4,76.0" fill="#b45309"/><circle cx="40" cy="150" r="4" fill="#0f172a"/><text x="210" y="47.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = √x</text><text x="78" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">verticale</text></svg>
:::

::: exemple La racine carrée en 0

1. Pour h > 0, (√h − 0)/h = 1/√h.
2. Quand h tend vers 0, ce taux tend vers +∞ : la fonction n'est pas dérivable à droite en 0.
3. La courbe a en O une demi-tangente verticale, dirigée vers le haut.

:::

> ⚠️ Piège classique : dire « il n'y a pas de tangente, donc rien à tracer » quand le taux tend vers l'infini. Il y a une demi-tangente verticale.

::: retenir
Taux fini d'un côté : demi-tangente de pente ce nombre. Fonction continue et taux infini : demi-tangente verticale.
:::

::: verifie À toi : une demi-tangente
Soit f(x) = √(x − 1) sur [1, +∞[. Qu'observe-t-on au point d'abscisse 1 ?

---

Pour h > 0, le taux vaut 1/√h et tend vers +∞ : demi-tangente verticale vers le haut.
:::

## 🗺️ Dérivable sur un intervalle

Une fonction est souvent étudiée sur tout un intervalle.
Que demande-t-on aux bornes ?

::: definition
**Dérivabilité sur un intervalle** — f est dérivable sur ]a, b[ (a et b finis ou infinis) si elle est dérivable en tout réel de ]a, b[. Elle est dérivable sur [a, b[ si elle l'est sur ]a, b[ et à droite en a ; sur ]a, b], si elle l'est sur ]a, b[ et à gauche en b ; sur [a, b], si elle l'est sur ]a, b[, à droite en a et à gauche en b.
:::

::: exemple f(x) = √(x² + 2x + 5) sur ℝ

1. u(x) = x² + 2x + 5 est un polynôme, dérivable en tout réel.
2. Son discriminant vaut −16, donc u(x) > 0 pour tout x.
3. Par le théorème de la racine, f est dérivable sur ℝ.

:::

> ⚠️ Piège classique : étendre aux bornes un résultat obtenu à l'intérieur. En une borne, on étudie le taux d'un seul côté.

::: retenir
Intérieur d'abord, puis chaque borne fermée avec son côté.
:::

::: verifie À toi : un segment
Pourquoi x ↦ −2x + 7 est-elle dérivable sur [1, 4] ?

---

Une fonction affine est dérivable en tout réel : elle l'est sur ]1, 4[, à droite en 1 et à gauche en 4.
:::
