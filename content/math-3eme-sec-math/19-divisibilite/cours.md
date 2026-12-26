# 🔐 Divisibilité dans ℕ

> 💡 « La mathématique est la reine des Sciences, mais la théorie des nombres est la reine des sciences mathématiques. » (Gauss)

Dans ce chapitre, on travaille avec les **entiers naturels** : ℕ = {0, 1, 2, …}, et ℕ* désigne ℕ privé de 0. On apprend à prouver un résultat pour tous les entiers, puis à comparer les diviseurs et les multiples de deux nombres.

## 🪜 Le principe de récurrence

Pour n = 0, 1, 2, 3, les nombres 6ⁿ + 4 valent 5, 10, 40 et 220 : tous divisibles par 5.
Comment le prouver pour **tous** les entiers, alors qu'on ne peut pas les essayer un par un ?

::: propriete
**Principe de récurrence** — Soit n₀ un entier naturel et Pₙ une propriété dépendant d'un entier naturel n ≥ n₀. Si les deux conditions suivantes sont vérifiées :
- P(n₀), la propriété au rang n₀, est vraie (initialisation),
- si Pₙ est vraie alors Pₙ₊₁ est vraie (hérédité),

alors Pₙ est vraie pour tout n ≥ n₀.
:::

::: exemple Pour tout n de ℕ, 5 divise 6ⁿ + 4

1. On note Pₙ : « 5 divise 6ⁿ + 4 ». P₀ est vraie, car 6⁰ + 4 = 5.
2. On suppose Pₙ vraie pour un entier n.
3. On a 6ⁿ⁺¹ + 4 = 6(6ⁿ + 4) − 20.
4. 5 divise 6ⁿ + 4 et 5 divise 20, donc 5 divise 6ⁿ⁺¹ + 4 : Pₙ₊₁ est vraie.
5. Par récurrence, 5 divise 6ⁿ + 4 pour tout n de ℕ.

:::

> ⚠️ Piège classique : oublier l'initialisation. « 2 divise 2n + 1 » est héréditaire, car on ajoute 2 en passant de n à n + 1. Pourtant cette propriété est fausse pour tout n.

::: retenir
Deux étapes et une conclusion : un premier rang vrai, puis le passage d'un rang quelconque au suivant.
:::

::: verifie À toi : une somme
Montre que pour tout n de ℕ*, 2 + 4 + 6 + … + 2n = n(n + 1).

---

Au rang 1, les deux membres valent 2. Si l'égalité est vraie au rang n, on ajoute 2(n + 1) : la somme vaut n(n + 1) + 2(n + 1) = (n + 1)(n + 2). C'est l'égalité au rang n + 1.
:::

## 🔍 Diviseurs, multiples et critères

On veut ranger 40 cartes en rangées égales, sans reste.
Quelles largeurs de rangée sont possibles ?

::: definition
**Divisibilité** — Soit a et d deux entiers naturels avec d non nul. a est **divisible par d** s'il existe un entier naturel k tel que a = dk. On dit aussi que d **divise** a, que d est un **diviseur** de a et que a est un **multiple** de d.
:::

::: propriete
**Premières propriétés** — Pour a, b et c dans ℕ, avec a et b non nuls :
- 1 divise a et a divise a ;
- si a divise b et b divise a, alors a = b ;
- si a divise b et b divise c, alors a divise c.

Et si d (non nul) divise a, alors d divise ab pour tout entier naturel b.
:::

Elles viennent de l'égalité a = dk. Par exemple, si a = bk et b = ak′, alors a = akk′, donc kk′ = 1 et a = b.

**Critères de divisibilité** (on lit le nombre en base dix) :

| Diviseur | L'entier est divisible si et seulement si |
| --- | --- |
| 2 ; 5 | son chiffre des unités donne un multiple de 2 ; de 5 |
| 4 ; 8 | le nombre formé par ses 2 ; 3 derniers chiffres est divisible par 4 ; 8 |
| 3 ; 9 | la somme de ses chiffres est divisible par 3 ; 9 |
| 11 | l'écart entre les deux sommes de chiffres pris de deux en deux est divisible par 11 |
| 6 ; 15 | il est divisible par 2 et 3 ; par 3 et 5 |

Les critères de 3, 8, 9 et 11 ont été vus en 2ᵉ année : on les admet ici. Le critère de 4 vient de n = 100q + r : 4 divise 100q, donc tout dépend de r, formé par les deux derniers chiffres. Les critères de 6 et 15 sont justifiés avec le lemme de Gauss.

::: exemple Les diviseurs de 40

1. On cherche les produits égaux à 40 : 1 × 40, 2 × 20, 4 × 10, 5 × 8.
2. L'ensemble des diviseurs de 40 est {1, 2, 4, 5, 8, 10, 20, 40}.
3. Pour 11 et 3 927 : (7 + 9) − (2 + 3) = 11, donc 11 divise 3 927.

:::

> ⚠️ Piège classique : « divisible par 2 et par 6, donc par 12 ». C'est faux : 18 le contredit. Il faut deux diviseurs sans facteur commun.

::: retenir
a = dk avec d ≠ 0 : d divise a. Tout entier non nul divise 0, mais 0 n'est le diviseur d'aucun entier.
:::

::: verifie À toi : un produit
Trouve tous les couples (m, n) de ℕ tels que mn = 49.

---

m divise 49, donc m vaut 1, 7 ou 49. Les couples sont (1, 49), (7, 7) et (49, 1).
:::

## ➕ Les combinaisons linéaires

On sait que 13 divise 1 300 et 39.
Que peut-on dire de 1 339, ou de 1 261, sans calculer le quotient ?

::: propriete
**Combinaisons linéaires** — Soit a, b dans ℕ et c dans ℕ*. Si c divise a et b, alors c divise a + b, a − b (lorsque a ≥ b) et αa + βb, pour tous entiers naturels α et β.

Si c divise a et ne divise pas b, alors c ne divise pas a + b.
:::

Preuve : si a = ck et b = ck′, alors αa + βb = c(αk + βk′), et a − b = c(k − k′) lorsque a ≥ b. Enfin, si c divisait a + b et a, il diviserait la différence b.

::: exemple Trouver les n de ℕ* qui divisent 3n + 14

1. n divise n, donc n divise 3n.
2. Si n divise 3n + 14, il divise la différence (3n + 14) − 3n = 14.
3. Réciproquement, si n divise 14, il divise 3n + 14.
4. Les valeurs cherchées sont 1, 2, 7 et 14.

:::

> ⚠️ Piège classique : « c divise a + b, donc c divise a et b ». C'est faux : 4 divise 3 + 5, mais ni 3 ni 5.

::: retenir
Un diviseur commun de a et b divise leurs sommes, leurs différences et leurs multiples. La réciproque est fausse.
:::

::: verifie À toi : éliminer l'inconnue
Soit n dans ℕ. Un entier d divise 5n + 12 et 2n + 3. Quelles valeurs d peut-il prendre ?

---

d divise 2(5n + 12) − 5(2n + 3) = 9. Donc d vaut 1, 3 ou 9. Pour n = 3, les deux nombres sont 27 et 9 : les trois valeurs sont atteintes.
:::

## ➗ La division euclidienne et les restes

Avec 500 jetons, on fait des piles de 37.
Combien de piles complètes, et combien de jetons restent ?

::: propriete
**Division euclidienne** (admise) — Soit a et b dans ℕ avec b ≠ 0. Il existe un **unique** couple (q, r) d'entiers naturels tel que a = bq + r avec 0 ≤ r < b. q est le **quotient** et r le **reste**.
:::

Les seuls restes possibles par b sont 0, 1, …, b − 1. On peut donc raisonner **cas par cas**.

::: exemple Deux usages

1. 500 = 37 × 13 + 19, avec 19 < 37 : 13 piles, il reste 19 jetons.
2. Reste de n² par 4 : si n = 2k, n² = 4k² (reste 0).
3. Si n = 2k + 1, n² = 4(k² + k) + 1 (reste 1).
4. Un carré d'entier n'a donc jamais pour reste 2 ou 3 par 4.

:::

> ⚠️ Piège classique : écrire 500 = 37 × 12 + 56. L'égalité est vraie, mais 56 ≥ 37 : ce n'est pas la division euclidienne.

::: retenir
a = bq + r et 0 ≤ r < b. Les deux conditions vont ensemble.
:::

::: verifie À toi : le reste d'un carré
Le reste de n par 8 est 5. Quel est le reste de n² par 8 ?

---

n = 8q + 5, donc n² = 64q² + 80q + 25 = 8(8q² + 10q + 3) + 1. Le reste est 1.
:::

## 🧱 PGCD et algorithme d'Euclide

On veut paver un rectangle de 33 sur 12 avec des carrés identiques, les plus grands possibles.
Quel côté choisir ?

::: definition
**PGCD** — Soit a et b dans ℕ*. Leur plus grand commun diviseur, noté a ∧ b, est l'entier d qui divise a et b et tel que tout diviseur commun k de a et b vérifie k ≤ d.
:::

::: propriete
**Propriétés du PGCD** — Soit a et b dans ℕ*.
- Si b divise a, alors a ∧ b = b.
- Si a = bq + r avec 0 < r < b, alors a ∧ b = b ∧ r.
- Un entier divise a et b si, et seulement si, il divise a ∧ b.
- Pour tout k de ℕ*, (ka) ∧ (kb) = k(a ∧ b).
:::

La première propriété est immédiate. La deuxième vient des combinaisons linéaires : un diviseur de b et r divise bq + r = a, et un diviseur de a et b divise a − bq = r. En répétant les divisions, les restes décroissent strictement : l'un d'eux finit par être nul. Les deux dernières propriétés en découlent : les diviseurs communs restent les mêmes d'une division à la suivante, et multiplier a et b par k multiplie chaque reste par k.

::: propriete
**Algorithme d'Euclide** — a ∧ b est le **dernier reste non nul** de la suite des divisions euclidiennes (si b divise a, c'est b).
:::

::: figure Carrés de côté 12, puis 9, puis 3 : les divisions 33 = 12 × 2 + 9, 12 = 9 × 1 + 3 et 9 = 3 × 3 donnent 33 ∧ 12 = 3
<svg viewBox="0 0 351 148"><title>Rectangle de 33 sur 12 découpé en carrés de côtés 12, 9 et 3</title><rect x="14" y="26" width="108" height="108" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="68" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">12</text><rect x="122" y="26" width="108" height="108" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><text x="176" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">12</text><rect x="230" y="26" width="81" height="81" fill="#fef3c7" stroke="#0f172a" stroke-width="1.6"/><text x="270.5" y="70.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">9</text><rect x="230" y="107" width="27" height="27" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6"/><text x="243.5" y="124.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">3</text><rect x="257" y="107" width="27" height="27" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6"/><text x="270.5" y="124.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">3</text><rect x="284" y="107" width="27" height="27" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6"/><text x="297.5" y="124.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">3</text><text x="162.5" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">33</text><text x="319" y="84" font-size="12" font-weight="700" fill="#0f172a">12</text></svg>
:::

::: exemple Calculer 1 260 ∧ 588

1. 1 260 = 588 × 2 + 84.
2. 588 = 84 × 7 + 0.
3. Le dernier reste non nul est 84, donc 1 260 ∧ 588 = 84.

:::

> ⚠️ Piège classique : répondre par le dernier quotient, ou par le reste nul. On garde le dernier reste non nul.

::: retenir
a ∧ b = b ∧ r. On remplace le grand couple par un plus petit, jusqu'au reste nul.
:::

::: verifie À toi : diviseurs communs
Calcule 286 ∧ 130, puis donne les diviseurs communs de 286 et 130.

---

286 = 130 × 2 + 26 et 130 = 26 × 5. Le PGCD est 26. Les diviseurs communs sont ceux de 26 : 1, 2, 13 et 26.
:::

## 🗝️ Entiers premiers entre eux et lemme de Gauss

Les nombres 9 et 10 ont pour seul diviseur commun 1.
Si 9 divise 10c, que peut-on dire de c ?

::: definition
**Entiers premiers entre eux** — a et b, dans ℕ*, sont premiers entre eux si a ∧ b = 1. Une fraction a/b est alors **irréductible**.
:::

::: propriete
**Réduire par le PGCD** — Soit a, b dans ℕ* et d = a ∧ b. Les entiers a′ et b′ tels que a = da′ et b = db′ sont premiers entre eux.

**Lemme de Gauss** — Soit a, b, c dans ℕ*. Si a ∧ b = 1 et si a divise bc, alors a divise c.
:::

Preuve de la réduction : d = (da′) ∧ (db′) = d(a′ ∧ b′), donc a′ ∧ b′ = 1.

Preuve du lemme : (ac) ∧ (bc) = c × (a ∧ b) = c. Or a divise ac et bc, donc a divise c. Si c = 0, la conclusion reste vraie, car a divise 0. On peut donc appliquer le lemme avec c dans ℕ.

Conséquence : si a et b divisent c et si a ∧ b = 1, alors ab divise c. En effet c = ak et b divise ak, donc b divise k. Cela justifie les critères de 6 et de 15.

::: exemple Deux équations

1. Couples (a, b) de ℕ tels que 10a = 14b : on simplifie, 5a = 7b.
2. 7 divise 5a et 7 ∧ 5 = 1, donc a = 7k, puis b = 5k, avec k dans ℕ.
3. Couples (a, b) de ℕ* tels que a + b = 72 et a ∧ b = 12 : a = 12a′, b = 12b′, a′ + b′ = 6, a′ ∧ b′ = 1.
4. Les couples (a′, b′) sont (1, 5) et (5, 1). On trouve (12, 60) et (60, 12).

:::

> ⚠️ Piège classique : appliquer Gauss sans a ∧ b = 1. On a 6 divise 4 × 9 = 36 sans que 6 divise 9. Vérifie d'abord que les deux entiers sont premiers entre eux.

::: retenir
Simplifie par le PGCD, puis applique Gauss aux quotients premiers entre eux.
:::

::: verifie À toi : une équation décalée
Trouve les couples (a, b) de ℕ tels que 4a = 9(b + 1).

---

9 divise 4a et 9 ∧ 4 = 1, donc a = 9k. Puis b + 1 = 4k, d'où b = 4k − 1. Comme b ≥ 0, on prend k dans ℕ*.
:::

## 🔁 Le PPCM

Deux voyants s'allument ensemble. L'un se rallume toutes les 84 s, l'autre toutes les 126 s.
Quand se rallumeront-ils ensemble ?

::: definition
**PPCM** — Soit a et b dans ℕ*. Leur plus petit commun multiple, noté a ∨ b, est le plus petit entier non nul qui est multiple de a et de b.
:::

::: propriete
**Propriétés** — Soit a et b dans ℕ*.
- Si b divise a, alors a ∨ b = a.
- Pour tout k de ℕ*, (ka) ∨ (kb) = k(a ∨ b).
- Les multiples communs de a et b sont les multiples de a ∨ b.
- **(a ∧ b) × (a ∨ b) = ab.**
:::

Preuve des deux dernières : on pose d = a ∧ b, a = da′ et b = db′. Un multiple commun s'écrit ak. Comme b divise ak, b′ divise a′k. Or a′ ∧ b′ = 1, donc b′ divise k. Réciproquement, da′b′ = ab′ = ba′ est un multiple commun. Les multiples communs sont donc les multiples de da′b′ : a ∨ b = da′b′, et d × da′b′ = ab. Les deux premières en découlent, avec les propriétés du PGCD.

::: exemple Les deux voyants

1. 126 = 84 × 1 + 42 et 84 = 42 × 2, donc 84 ∧ 126 = 42.
2. 84 ∨ 126 = (84 × 126) ÷ 42 = 252.
3. Les voyants se rallument ensemble au bout de 252 s.

:::

> ⚠️ Piège classique : confondre a ∧ b et a ∨ b. Le PGCD est au plus égal au plus petit nombre, le PPCM au moins égal au plus grand.

::: retenir
Un PPCM se calcule à partir du PGCD : a ∨ b = ab ÷ (a ∧ b).
:::

::: verifie À toi : retrouver le second nombre
On a a = 28, a ∧ b = 7 et a ∨ b = 84. Calcule b.

---

ab = 7 × 84 = 588, donc b = 588 ÷ 28 = 21.
:::

## 🔢 La numération en base a

Un compteur n'utilise que les chiffres 0, 1, 2 et 3.
Comment écrit-il les nombres plus grands que 3 ?

::: definition
**Base a** — Soit a un entier naturel, a ≥ 2. Les chiffres en base a sont 0, 1, …, a − 1. Avec des chiffres x, y, z, w, l'écriture xyzw en base a désigne le nombre x × a³ + y × a² + z × a + w.
:::

Pour a > 10, on ajoute des symboles : par exemple α, β, γ désignent dix, onze et douze.

::: propriete
**Passer en base a** — On divise l'entier par a, puis on divise chaque quotient par a, jusqu'à un quotient inférieur à a. L'écriture se lit : dernier quotient, puis les restes du dernier au premier.
:::

::: exemple Dans les deux sens

1. 1203 en base 4 vaut 1 × 64 + 2 × 16 + 0 × 4 + 3 = 99.
2. Pour écrire 150 en base 7 : 150 = 7 × 21 + 3, puis 21 = 7 × 3 + 0.
3. Le dernier quotient est 3, les restes sont 0 puis 3 : 150 s'écrit 303 en base 7.

:::

> ⚠️ Piège classique : donner les puissances dans le mauvais sens. Le chiffre le plus à droite est celui des unités.

::: retenir
De la base a vers dix : les puissances de a. De dix vers la base a : des divisions successives.
:::

::: verifie À toi : en base 2
Écris 45 en base 2.

---

45 = 32 + 8 + 4 + 1, soit 101101 en base 2.
:::
