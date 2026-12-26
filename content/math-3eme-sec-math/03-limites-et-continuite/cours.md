# 🎯 Limites et continuité

> 💡 « S'approcher d'un point sans jamais y mettre le pied : voilà ce que mesure une limite. »

Ce chapitre étudie les valeurs de f(x) quand x s'approche d'un réel a, sans forcément prendre la valeur a. Le plan est muni d'un repère. I désigne un intervalle et a un réel.

## 🔭 Limite finie en un réel

La fonction f(x) = (x − 2)²/|x − 2| + 1 n'existe pas en 2. Que valent pourtant ses images près de 2 ?
On a f(1,99) = 1,01 et f(2,01) = 1,01 : elles s'approchent de 1.

::: definition
**Limite en a** — Soit f définie sur un intervalle **ouvert** I, sauf peut-être en un réel a de I. f(x) **tend vers le réel L** quand x tend vers a si, pour tout β > 0, il existe α > 0 tel que : si x appartient à I et 0 < |x − a| < α, alors |f(x) − L| < β.
:::

On écrit lim x→a f(x) = L, et on dit que f admet pour limite L en a. La condition 0 < |x − a| écarte x = a.

::: propriete
**Unicité (admise)** — Soit f définie sur un intervalle I, sauf peut-être en un réel a de I. Si f admet une limite en a, alors cette limite est unique.
:::

::: figure Le point d'abscisse 2 est exclu, mais la courbe s'approche de la hauteur 1
<svg viewBox="0 0 300 236"><title>Deux demi-droites qui se rejoignent en un point exclu (2, 1)</title><line x1="24.0" y1="214.0" x2="24.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="62.4" y1="214.0" x2="62.4" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="100.8" y1="214.0" x2="100.8" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="139.2" y1="214.0" x2="139.2" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="177.6" y1="214.0" x2="177.6" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="216.0" y1="214.0" x2="216.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="254.4" y1="214.0" x2="254.4" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="214.0" x2="254.4" y2="214.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="175.6" x2="254.4" y2="175.6" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="137.2" x2="254.4" y2="137.2" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="98.8" x2="254.4" y2="98.8" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="60.4" x2="254.4" y2="60.4" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="22.0" x2="254.4" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="175.6" x2="259.4" y2="175.6" stroke="#0f172a" stroke-width="1.4"/><line x1="62.4" y1="214.0" x2="62.4" y2="17.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="263.4,175.6 254.39999999999998,171.6 254.39999999999998,179.6" fill="#0f172a"/><polygon points="62.4,13.0 58.4,22.0 66.4,22.0" fill="#0f172a"/><line x1="139.2" y1="175.6" x2="139.2" y2="137.2" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="62.4" y1="137.2" x2="139.2" y2="137.2" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><polyline points="24.0,22.0 139.2,137.2 254.4,22.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="139.2" cy="137.2" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><text x="139.2" y="190.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="51.4" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="53.4" y="190.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="263.4" y="167.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="73.4" y="22.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

::: exemple Trouver α pour f(x) = (x − 2)²/|x − 2| + 1
1. Pour x ≠ 2, f(x) = |x − 2| + 1.
2. L'écart avec 1 vaut |f(x) − 1| = |x − 2|.
3. Pour β = 0,1, on prend α = 0,1. Pour un β quelconque, α = β convient.
4. Donc lim x→2 f(x) = 1.
:::

> ⚠️ Piège classique : « f n'est pas définie en a, donc elle n'a pas de limite en a ». Faux : la figure montre le contraire.

::: verifie À toi : choisir α
Soit g(x) = (3x² − 3x)/(x − 1). Vers quel réel tend g en 1 ? Donne un α qui convient pour β = 0,06.

---

Pour x ≠ 1, g(x) = 3x. La limite est 3. L'écart |3x − 3| vaut 3 × |x − 1| : α = 0,02 convient.
:::

::: retenir
La limite en a décrit f(x) pour x proche de a et différent de a.
:::

## 🔗 Limite et continuité

Au chapitre précédent, la continuité en a s'écrivait avec β et α. Qu'a-t-elle à voir avec la limite ?
Les deux définitions se ressemblent, avec L remplacé par f(a).

::: propriete
**Théorème** — Soit f définie sur un intervalle ouvert I et a un réel de I. f est continue en a **si et seulement si** lim x→a f(x) = f(a).
:::

Ainsi, pour une fonction continue en a, on calcule la limite en remplaçant x par a.

::: exemple Limite en 2 de f(x) = √(x² + 5)
1. x² + 5 est un polynôme strictement positif : f est continue en 2.
2. La limite est donc f(2).
3. lim x→2 f(x) = √9 = 3.
:::

> ⚠️ Piège classique : écrire que la limite vaut f(a) sans la continuité. Si f(x) = x pour x ≠ 1 et f(1) = 5, la limite en 1 vaut 1, pas 5.

::: verifie À toi : remplacer à bon droit
Calcule la limite en 3 de x³ − 4x + 1 et justifie.

---

C'est un polynôme, continu en 3. La limite vaut 27 − 12 + 1 = 16.
:::

::: retenir
Continue en a : limite en a = f(a).
:::

## 🧮 Calculer quand on ne peut pas remplacer

En −2, le quotient (x³ + 8)/(x + 2) donne 0/0. Ce n'est pas un résultat. Comment avancer ?
On cherche une fonction continue en a, égale à la nôtre partout ailleurs.

::: propriete
**Théorème** — Soit f définie sur un intervalle ouvert I, sauf peut-être en un réel a de I, et g définie sur I. Si g est continue en a et si g(x) = f(x) pour tout x ≠ a de I, alors lim x→a f(x) = g(a).
:::

Quatre gestes fournissent souvent g : factoriser, réduire au même dénominateur, multiplier par l'expression conjuguée, ôter une valeur absolue.

::: exemple Factoriser : (x³ + 8)/(x + 2) en −2
1. x³ + 8 = (x + 2)(x² − 2x + 4).
2. Pour x ≠ −2, le quotient vaut g(x) = x² − 2x + 4.
3. g est un polynôme : la limite est g(−2) = 12.
:::

::: exemple Conjuguer : (√(x + 4) − 2)/x en 0
1. On multiplie en haut et en bas par √(x + 4) + 2.
2. Le numérateur devient (x + 4) − 4 = x.
3. Pour x ≠ 0 et x ≥ −4, le quotient vaut 1/(√(x + 4) + 2).
4. La limite en 0 est 1/4.
:::

> ⚠️ Piège classique : répondre 0, 1 ou « pas de limite » devant 0/0. On transforme d'abord l'écriture pour x ≠ a.

::: verifie À toi : factoriser
Calcule la limite en 3 de (x² − x − 6)/(x − 3).

---

x² − x − 6 = (x − 3)(x + 2). Pour x ≠ 3, le quotient vaut x + 2 : la limite est 5.
:::

::: retenir
Devant 0/0 : simplifier pour x ≠ a, puis utiliser la continuité.
:::

## 🩹 Prolongement par continuité

La courbe de x ↦ (x² + x − 6)/(x − 2) est une droite avec un trou. Peut-on le boucher ?
Il suffit de donner à la fonction, en 2, la valeur de sa limite.

::: definition
**Théorème et définition** — Soit f définie sur un intervalle ouvert I, sauf en un réel a de I, et admettant une limite L en a. La fonction F définie par F(x) = f(x) si x ≠ a et F(a) = L est continue en a. F est le **prolongement par continuité** de f en a. On dit aussi que f est **prolongeable par continuité** en a.
:::

::: exemple Prolonger f(x) = (x² + x − 6)/(x − 2) en 2
1. f n'est pas définie en 2.
2. x² + x − 6 = (x − 2)(x + 3), donc f(x) = x + 3 pour x ≠ 2.
3. La limite en 2 vaut 5.
4. On pose F(2) = 5 et F(x) = f(x) sinon. Alors F(x) = x + 3 pour tout x.
:::

> ⚠️ Piège classique : boucher le trou avec 0 parce que le numérateur s'annule. La valeur à donner est la limite.

::: verifie À toi : boucher un trou
f(x) = (x² − 1)/(x + 1). Quelle valeur donner en −1 ?

---

Pour x ≠ −1, f(x) = x − 1. La limite en −1 vaut −2 : on pose F(−1) = −2.
:::

::: retenir
Prolonger en a : garder f(x) pour x ≠ a et poser F(a) = limite.
:::

## ➕ Opérations sur les limites

Faut-il tout recalculer pour la somme de deux fonctions dont on connaît les limites ?
Non : les limites finies se combinent.

::: propriete
**Opérations** — f et g définies sur un intervalle ouvert I, sauf peut-être en a, de limites finies L et L' en a. Alors, en a : f + g tend vers L + L' ; k × f vers k × L (k réel) ; f × g vers L × L' ; |f| vers |L|. Si L ≠ 0, 1/f tend vers 1/L. Si L' ≠ 0, f/g tend vers L/L'.
:::

::: exemple h(x) = |(x² − 1)/(x − 1)| + 1/(x + 1) en 1
1. Pour x ≠ 1, (x² − 1)/(x − 1) = x + 1, de limite 2.
2. La valeur absolue a donc pour limite 2.
3. x + 1 tend vers 2 ≠ 0, donc 1/(x + 1) tend vers 1/2.
4. Par somme, h tend vers 2,5.
:::

> ⚠️ Piège classique : appliquer le quotient quand le dénominateur tend vers 0. Le théorème exige L' ≠ 0.

::: verifie À toi : combiner
En a, f tend vers −4 et g tend vers 2. Quelle est la limite de f × g + |f| ?

---

f × g tend vers −8 et |f| vers 4. La somme tend vers −4.
:::

::: retenir
Somme, produit, valeur absolue : toujours. Inverse et quotient : limite du dénominateur non nulle.
:::

## ⚖️ Limite et ordre

Si toutes les valeurs de f sont positives près de a, la limite peut-elle être négative ?
Non : des nombres positifs ne peuvent pas s'approcher d'un nombre négatif.

::: propriete
**Signe** — f définie sur un intervalle ouvert I, sauf peut-être en a, de limite L en a. Si f(x) est positif pour tout x ≠ a, alors L ≥ 0. Si f(x) est négatif pour tout x ≠ a, alors L ≤ 0.
:::

::: propriete
**Racine carrée** — Sous les mêmes hypothèses, si f(x) est positif pour tout x ≠ a, alors lim x→a √(f(x)) = √L.
:::

Ici, « positif » et « négatif » sont au sens large.

::: exemple Limite en 3 de √((x³ − 3x²)/(x − 3))
1. Pour x ≠ 3, le quotient vaut x².
2. x² est positif, de limite 9 en 3.
3. La racine tend vers √9 = 3.
:::

> ⚠️ Piège classique : « f(x) > 0, donc L > 0 ». Faux : x² > 0 pour tout x ≠ 0, mais sa limite en 0 vaut 0.

::: verifie À toi : le signe
f(x) < 0 pour tout x ≠ a, et f a une limite L en a. L peut-elle valoir 2 ? Peut-elle valoir 0 ?

---

Elle ne peut pas valoir 2, car L ≤ 0. Elle peut valoir 0, comme pour f(x) = −x² en 0.
:::

::: retenir
La limite garde le signe au sens large.
:::

## ↔️ Limite à droite, limite à gauche

La fonction x ↦ |2x − 6|/(x − 3) vaut 2 d'un côté de 3 et −2 de l'autre. Que dire de sa limite ?
On regarde chaque côté séparément.

::: definition
**Un seul côté** — f définie sur un intervalle ouvert I, sauf peut-être en a. f admet pour limite L **à droite** en a si, pour tout β > 0, il existe α > 0 tel que : x dans I et 0 < x − a < α entraînent |f(x) − L| < β. **À gauche**, on remplace 0 < x − a < α par 0 < a − x < α.
:::

On écrit lim x→a⁺ f(x) pour la droite (x > a) et lim x→a⁻ f(x) pour la gauche (x < a).

::: propriete
**Théorème (admis)** — f définie sur un intervalle ouvert I, sauf peut-être en a. lim x→a f(x) = L si et seulement si lim x→a⁺ f(x) = lim x→a⁻ f(x) = L.
:::

::: figure De part et d'autre de 3, la courbe s'approche de deux hauteurs différentes
<svg viewBox="0 0 300 236"><title>Courbe en deux morceaux, limites différentes à gauche et à droite de 3</title><line x1="24.0" y1="214.0" x2="24.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="56.0" y1="214.0" x2="56.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="88.0" y1="214.0" x2="88.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="120.0" y1="214.0" x2="120.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="152.0" y1="214.0" x2="152.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="184.0" y1="214.0" x2="184.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="216.0" y1="214.0" x2="216.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="248.0" y1="214.0" x2="248.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="214.0" x2="248.0" y2="214.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="182.0" x2="248.0" y2="182.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="150.0" x2="248.0" y2="150.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="118.0" x2="248.0" y2="118.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="86.0" x2="248.0" y2="86.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="54.0" x2="248.0" y2="54.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="22.0" x2="248.0" y2="22.0" stroke="#e2e8f0" stroke-width="1"/><line x1="24.0" y1="118.0" x2="253.0" y2="118.0" stroke="#0f172a" stroke-width="1.4"/><line x1="56.0" y1="214.0" x2="56.0" y2="17.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="257.0,118.0 248.0,114.0 248.0,122.0" fill="#0f172a"/><polygon points="56.0,13.0 52.0,22.0 60.0,22.0" fill="#0f172a"/><line x1="152.0" y1="182.0" x2="152.0" y2="54.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="56.0" y1="54.0" x2="152.0" y2="54.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="56.0" y1="182.0" x2="152.0" y2="182.0" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><polyline points="24.0,182.0 152.0,182.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="152.0,54.0 248.0,54.0" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="152.0" cy="182.0" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="152.0" cy="54.0" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><text x="152.0" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="45.0" y="58.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="47.0" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="257.0" y="110.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="67.0" y="22.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="12" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text></svg>
:::

::: exemple f(x) = |2x − 6|/(x − 3) en 3
1. Si x > 3, |2x − 6| = 2x − 6, donc f(x) = 2.
2. Si x < 3, |2x − 6| = 6 − 2x, donc f(x) = −2.
3. La limite à droite vaut 2, la limite à gauche −2.
4. Elles sont différentes : f n'a pas de limite en 3.
:::

> ⚠️ Piège classique : calculer un seul côté et annoncer la limite en a. Il faut les deux, et elles doivent être égales.

> ⚠️ Piège classique : simplifier |x − a|/(x − a) en 1. Ce quotient vaut 1 si x > a, et −1 si x < a.

::: verifie À toi : deux côtés
f(x) = x + 4 si x < 1 et f(x) = 6 − x si x > 1. f a-t-elle une limite en 1 ?

---

À gauche, f tend vers 5. À droite, f tend vers 5. Les deux sont égales : la limite en 1 vaut 5.
:::

::: retenir
Limite en a : limite à droite = limite à gauche.
:::

## 🚪 Continuité d'un seul côté et raccords

Comment vérifier, avec des limites, qu'une fonction définie par morceaux se raccorde bien ?
On compare chaque limite à la valeur prise au point.

::: propriete
**Théorème** — f définie sur un intervalle I et a un réel de I. f est continue à droite en a si et seulement si lim x→a⁺ f(x) = f(a). Elle est continue à gauche en a si et seulement si lim x→a⁻ f(x) = f(a).
:::

::: propriete
**Avec une fonction auxiliaire** — f définie sur [a, b[, sauf peut-être en a, et g définie sur un intervalle contenant [a, b[. Si g est continue à droite en a et g(x) = f(x) sur ]a, b[, alors lim x→a⁺ f(x) = g(a). De même en b, à gauche, pour f sur ]a, b].
:::

::: exemple Trouver c : f(x) = (x² − 4)/(x − 2) si x > 2, et f(x) = cx si x ≤ 2
1. Pour x > 2, f(x) = x + 2 : la limite à droite est 4.
2. À gauche, x ↦ cx est continue et f(2) = 2c.
3. f est continue en 2 si 2c = 4, donc si c = 2.
:::

> ⚠️ Piège classique : oublier la valeur au point. Deux limites égales ne suffisent pas : f(a) doit leur être égale.

::: verifie À toi : la valeur au point
f(x) = x + 1 si x < 0, f(0) = 3, et f(x) = 2x + 1 si x > 0. f a-t-elle une limite en 0 ? Est-elle continue en 0 ?

---

Les deux limites valent 1 : la limite en 0 est 1. Mais f(0) = 3 ≠ 1 : f n'est pas continue en 0.
:::

::: retenir
Continue en a : limite à gauche = f(a) = limite à droite.
:::
