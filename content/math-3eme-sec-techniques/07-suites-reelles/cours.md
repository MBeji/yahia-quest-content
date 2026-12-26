# ⚔️ Suites réelles — la règle du pas suivant

> 💡 «Une mesure par seconde, un palier par étage, une cellule de plus dans un circuit : la suite raconte ce qui change à chaque pas.»

Tu connais les suites arithmétiques et géométriques depuis la 2ème année, et les limites de fonctions depuis ce début d'année. Ce chapitre apprend à démontrer ce qu'une suite fait pour tous les rangs, puis à deviner et calculer où elle va.

## 🔢 Deux façons de définir une suite

Une plaque sort du four à 90 °C. Une sonde relève ensuite sa température toutes les minutes.
Comment décrire tous les relevés à la fois, sans en faire la liste ?

::: definition
Une suite U associe à chaque entier n d'un ensemble I un réel Uₙ, son **terme de rang n**. On la définit :
par une **formule explicite** : Uₙ s'exprime directement avec n ;
par **récurrence** : on donne le premier terme et une relation Uₙ₊₁ = f(Uₙ).
La relation peut aussi faire intervenir n. La suite est **finie** si I a un nombre fini d'éléments, **infinie** sinon.
:::

::: exemple La plaque qui refroidit

1. La température perd chaque minute un dixième de son écart avec l'air à 20 °C : U₀ = 90 et Uₙ₊₁ = 0,9Uₙ + 2. C'est une définition par récurrence.
2. U₁ = 0,9 × 90 + 2 = 83 : on remplace Uₙ par le terme précédent, et non par le rang.
3. U₂ = 0,9 × 83 + 2 = 76,7. Pour atteindre U₃₀ par cette voie, il faut passer par tous les termes.
4. Dans un tableur, on met les rangs en colonne A, 90 en B2, puis =0,9*B2+2 en B3 ; la recopie vers le bas donne la suite.

:::

::: piege
**Erreur : remplacer Uₙ par le rang n.** Pour U₀ = 90 et Uₙ₊₁ = 0,9Uₙ + 2, écrire U₂ = 0,9 × 1 + 2 = 2,9 mélange les deux modes. Seule une formule explicite reçoit le rang ; ici il faut U₁ = 83.
:::

::: verifie À toi : avec le rang dans la relation
V₀ = 4 et Vₙ₊₁ = 3Vₙ − 2n. Calculer V₂.

---

Pour n = 0 : V₁ = 3 × 4 − 0 = 12. Pour n = 1 : V₂ = 3 × 12 − 2 = 34. La valeur de n est celle du rang du terme que l'on utilise.
:::

::: retenir
Une formule explicite donne Uₙ à partir de n ; une récurrence donne chaque terme à partir du précédent et d'un premier terme.
:::

## 🧱 Arithmétiques et géométriques : l'essentiel

Un foret a déjà percé 15 mm à la 3ᵉ passe et avance de 6 mm par passe.
Peut-on obtenir la profondeur à la 10ᵉ passe sans repartir du début ?

::: propriete
**Arithmétique** de raison r : Uₙ₊₁ = Uₙ + r, Uₙ = Uₚ + (n − p)r.
**Géométrique** de raison q ≠ 0 : Uₙ₊₁ = qUₙ, Uₙ = qⁿ⁻ᵖUₚ.
**Somme** de m termes consécutifs : arithmétique, m × (premier + dernier)/2 ; géométrique avec q ≠ 1, premier × (1 − qᵐ)/(1 − q).
**Notation** : la somme U₀ + U₁ + … + Uₙ s'écrit Σ (k = 0 → n) Uₖ, « somme des Uₖ, k allant de 0 à n » ; elle a n + 1 termes.
**Formes explicites** : U est arithmétique si et seulement si Uₙ = an + b ; si Uₙ = aⁿb avec a et b non nuls, U est géométrique de raison a.
:::

::: exemple Le foret

1. Uₙ est arithmétique de raison 6, avec U₃ = 15.
2. U₁₀ = U₃ + (10 − 3) × 6 = 57 : il y a 7 passes d'écart entre les deux rangs.
3. De U₃ à U₁₀, on compte 10 − 3 + 1 = 8 termes. Leur somme vaut 8 × (15 + 57)/2 = 288.

:::

::: piege
**Erreur : compter n − p termes.** De U₃ à U₁₀, l'écart des rangs vaut 7, mais la somme contient 8 termes : les deux bouts comptent.
:::

::: verifie À toi : deux raisons possibles
U est géométrique avec U₂ = 5 et U₄ = 45. Trouver q.

---

U₄ = q²U₂ donne q² = 9. Un écart de rangs pair laisse deux raisons : q = 3 ou q = −3.
:::

::: retenir
On passe d'un terme à un autre par l'écart des rangs, et l'on compte les deux bouts d'une somme.
:::

## 🪜 Le raisonnement par récurrence

Sur une échelle, on sait monter sur le premier barreau, et passer d'un barreau quelconque au suivant.
Que peut-on en conclure sur tous les barreaux ?

::: methode Démontrer Pₙ pour tout n ≥ n₀

1. **Initialisation** : vérifier que Pₙ₀ est vraie.
2. **Hérédité** : supposer Pₙ vraie pour un rang n ≥ n₀, puis démontrer Pₙ₊₁.
3. **Conclusion** : Pₙ est vraie pour tout n ≥ n₀.

:::

::: exemple Une inégalité

1. U₀ = 2 et Uₙ₊₁ = Uₙ/4 + 9. On note Pₙ : Uₙ < 12. P₀ est vraie, car 2 < 12.
2. Supposons Uₙ < 12. Diviser par 4 puis ajouter 9 conserve l'ordre : Uₙ₊₁ < 3 + 9 = 12.
3. Donc Uₙ < 12 pour tout entier naturel n.

:::

::: exemple Une divisibilité

1. Pₙ : 7ⁿ − 1 est un multiple de 6. Pour n = 0, 7⁰ − 1 = 0 = 6 × 0.
2. Supposons 7ⁿ − 1 = 6k. Alors 7ⁿ = 6k + 1, et 7ⁿ⁺¹ − 1 = 7(6k + 1) − 1 = 6(7k + 1).
3. Pₙ₊₁ est vraie : la propriété est vraie pour tout n.

:::

La même marche démontre une égalité : on part du membre de gauche au rang n + 1 et l'on y injecte l'hypothèse.

::: piege
**Erreur : oublier l'initialisation.** Pour « 10ⁿ + 1 est un multiple de 9 », l'hérédité est juste, car 10ⁿ⁺¹ + 1 = 9 × 10ⁿ + (10ⁿ + 1). Pourtant la propriété est fausse : 10⁰ + 1 = 2. Sans premier barreau, on ne monte nulle part.
:::

::: verifie À toi : l'hérédité d'une égalité
Pₙ : 1 + 3 + … + (2n − 1) = n². Passer de Pₙ à Pₙ₊₁.

---

On ajoute le terme suivant, 2n + 1, aux deux membres : la somme devient n² + 2n + 1 = (n + 1)². C'est Pₙ₊₁. Il reste à vérifier P₁ : 1 = 1².
:::

::: retenir
Une récurrence exige l'initialisation et l'hérédité ; l'une sans l'autre ne prouve rien.
:::

## 📈 Sens de variation d'une suite

La vitesse d'un moteur après n réglages, en milliers de tours par minute, est modélisée par Uₙ = (3n + 1)/(n + 2).
Monte-t-elle à chaque réglage, même au millième ?

::: figure Les points montent d'un rang à l'autre sous la droite y = 3
<svg viewBox="0 0 340 215"><title>Les points de la suite Uₙ = (3n + 1)/(n + 2) montent sans atteindre la droite y = 3</title><line x1="36.0" y1="190.0" x2="322.0" y2="190.0" stroke="#0f172a" stroke-width="1.4"/><line x1="46.0" y1="200.0" x2="46.0" y2="14.0" stroke="#0f172a" stroke-width="1.4"/><text x="326.0" y="183.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="60.0" y="18.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Uₙ</text><line x1="46.0" y1="25.0" x2="322.0" y2="25.0" stroke="#d97706" stroke-width="1.4" stroke-dasharray="6 4"/><text x="38.0" y="29.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="38.0" y="194.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><circle cx="58.0" cy="162.5" r="3.6" fill="#0f6e56"/><text x="58.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><circle cx="98.0" cy="116.7" r="3.6" fill="#0f6e56"/><text x="98.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><circle cx="138.0" cy="93.8" r="3.6" fill="#0f6e56"/><text x="138.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><circle cx="178.0" cy="80.0" r="3.6" fill="#0f6e56"/><text x="178.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><circle cx="218.0" cy="70.8" r="3.6" fill="#0f6e56"/><text x="218.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><circle cx="258.0" cy="64.3" r="3.6" fill="#0f6e56"/><text x="258.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><circle cx="298.0" cy="59.4" r="3.6" fill="#0f6e56"/><text x="298.0" y="206.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text></svg>
:::

::: definition
Sur I = {n ∈ ℕ ; n ≥ n₀}, U est **croissante** si Uₙ₊₁ ≥ Uₙ pour tout n de I, **décroissante** si Uₙ₊₁ ≤ Uₙ ; **strictement** avec > ou <.
U est **constante** si Uₙ₊₁ = Uₙ, **stationnaire** si ses termes sont tous égaux à partir d'un certain rang, **monotone** si elle est croissante ou décroissante.
:::

::: exemple Le moteur

1. Uₙ₊₁ − Uₙ = (3n + 4)/(n + 3) − (3n + 1)/(n + 2) : on étudie le signe de la différence.
2. Au même dénominateur, le numérateur est (3n + 4)(n + 2) − (3n + 1)(n + 3) = 5.
3. Donc Uₙ₊₁ − Uₙ = 5/((n + 2)(n + 3)) > 0 : U est strictement croissante, comme sur la figure.

:::

::: piege
**Erreur : conclure sur les premiers termes.** Uₙ = n² − 20n commence par 0, −19, −36 : elle descend. Pourtant U₁₁ = −99 est supérieur à U₁₀ = −100. Il faut un argument valable pour tout n.
:::

::: methode Quatre outils

1. Le signe de Uₙ₊₁ − Uₙ.
2. Le rapport Uₙ₊₁/Uₙ comparé à 1, termes non nuls de même signe : s'ils sont négatifs, le sens s'inverse.
3. La récurrence : pour Uₙ₊₁ = f(Uₙ) avec f croissante, l'ordre entre U₀ et U₁ se transmet à tous les rangs.
4. Les variations de f si Uₙ = f(n).

:::

Pour Vₙ = aⁿ sur ℕ (avec a⁰ = 1) : strictement croissante si a > 1, constante si a = 1, strictement décroissante si 0 < a < 1. Si a = 0, les termes sont 1, 0, 0, … : décroissante et stationnaire. Si a < 0, les signes alternent : V n'est pas monotone.

::: verifie À toi : avec le rapport
Uₙ = 5ⁿ/(n + 1). Étudier le sens de variation.

---

Les termes sont positifs. Uₙ₊₁/Uₙ = 5(n + 1)/(n + 2), et 5n + 5 > n + 2 : le rapport dépasse 1, donc U est strictement croissante.
:::

::: retenir
Un sens de variation se prouve pour tous les rangs : différence, rapport, récurrence ou fonction.
:::

## 🧭 Limite d'une suite

La résistance mesurée après n minutes est Uₙ = (8n + 3)/(2n + 1), en ohms.
Vers quoi va-t-elle quand la mesure dure très longtemps ?

::: definition
La limite d'une suite s'étudie quand n tend vers +∞. Une suite de limite finie ℓ est **convergente**. Sinon elle est **divergente** : elle tend vers +∞ ou −∞, ou n'a pas de limite.
:::

::: propriete
Si Uₙ = f(n) et si lim x→+∞ f(x) = ℓ, alors lim n→+∞ Uₙ = ℓ.
Pour a réel et p entier **non nul** : a/√n et a/nᵖ tendent vers 0 ; √n et nᵖ tendent vers +∞.
Une suite arithmétique de raison r tend vers +∞ si r > 0, vers −∞ si r < 0.
Les règles de somme, produit et quotient des fonctions restent valables.
:::

::: exemple La résistance

1. Pour n ≥ 1, Uₙ = (8 + 3/n)/(2 + 1/n) : on a mis n en facteur en haut et en bas.
2. 3/n et 1/n tendent vers 0.
3. lim Uₙ = 8/2 = 4 : la suite converge vers 4 Ω.

:::

::: piege
**Erreur : écrire +∞ − ∞ = 0.** Pour Vₙ = n² − 3n, les deux morceaux tendent vers +∞, mais Vₙ = n(n − 3) tend vers +∞. Une forme indéterminée se transforme avant de conclure.
:::

Une suite sans limite : (−1)ⁿ saute sans fin entre 1 et −1, donc elle diverge.

::: verifie À toi : une différence
Déterminer la limite de Wₙ = √n − n.

---

Wₙ = √n(1 − √n). Le premier facteur tend vers +∞ et le second vers −∞ : Wₙ tend vers −∞.
:::

::: retenir
Converger, c'est avoir une limite finie ; les limites de suites se calculent comme celles des fonctions en +∞.
:::

## ♾️ Limite de qⁿ et sommes sans fin

Une vibration change de sens à chaque demi-période et garde 70 % de son amplitude.
Que deviennent les amplitudes (−0,7)ⁿ ?

::: figure Les valeurs changent de signe et se resserrent vers 0
<svg viewBox="0 0 340 225"><title>Les points (n ; (−0,7)ⁿ) alternent autour de l’axe et se resserrent vers 0</title><line x1="30.0" y1="115.0" x2="326.0" y2="115.0" stroke="#0f172a" stroke-width="1.4"/><line x1="40.0" y1="215.0" x2="40.0" y2="12.0" stroke="#0f172a" stroke-width="1.4"/><text x="330.0" y="108.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="56.0" y="16.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">qⁿ</text><line x1="36.0" y1="25.0" x2="44.0" y2="25.0" stroke="#0f172a" stroke-width="1.4"/><text x="31.0" y="29.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="36.0" y1="205.0" x2="44.0" y2="205.0" stroke="#0f172a" stroke-width="1.4"/><text x="31.0" y="209.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><polyline points="52.0,25.0 88.0,52.0 124.0,70.9 160.0,84.1 196.0,93.4 232.0,99.9 268.0,104.4 304.0,107.6" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="52.0,205.0 88.0,178.0 124.0,159.1 160.0,145.9 196.0,136.6 232.0,130.1 268.0,125.6 304.0,122.4" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52.0" y1="115.0" x2="52.0" y2="25.0" stroke="#0f6e56" stroke-width="1.6"/><circle cx="52.0" cy="25.0" r="3.6" fill="#0f6e56"/><line x1="88.0" y1="115.0" x2="88.0" y2="178.0" stroke="#0f6e56" stroke-width="1.6"/><circle cx="88.0" cy="178.0" r="3.6" fill="#0f6e56"/><line x1="124.0" y1="115.0" x2="124.0" y2="70.9" stroke="#0f6e56" stroke-width="1.6"/><circle cx="124.0" cy="70.9" r="3.6" fill="#0f6e56"/><line x1="160.0" y1="115.0" x2="160.0" y2="145.9" stroke="#0f6e56" stroke-width="1.6"/><circle cx="160.0" cy="145.9" r="3.6" fill="#0f6e56"/><line x1="196.0" y1="115.0" x2="196.0" y2="93.4" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196.0" cy="93.4" r="3.6" fill="#0f6e56"/><line x1="232.0" y1="115.0" x2="232.0" y2="130.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="232.0" cy="130.1" r="3.6" fill="#0f6e56"/><line x1="268.0" y1="115.0" x2="268.0" y2="104.4" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268.0" cy="104.4" r="3.6" fill="#0f6e56"/><line x1="304.0" y1="115.0" x2="304.0" y2="122.4" stroke="#0f6e56" stroke-width="1.6"/><circle cx="304.0" cy="122.4" r="3.6" fill="#0f6e56"/></svg>
:::

::: propriete
**Théorème admis**, q réel non nul : si −1 < q < 1, qⁿ tend vers 0 ; si q > 1, qⁿ tend vers +∞ ; si q < −1, qⁿ n'a pas de limite.
Cas q = 1 : la suite vaut toujours 1. Cas q = −1 : elle alterne et n'a pas de limite.
Si −1 < q < 1, la somme Sₙ d'une suite géométrique tend vers **premier terme/(1 − q)**.
:::

::: exemple Un développement périodique

1. x = 0,454545… est la limite de Sₙ = 0,45 + 0,0045 + …, somme de n termes.
2. Le premier terme est 45/100 et la raison 1/100, comprise entre −1 et 1.
3. x = (45/100)/(1 − 1/100) = 45/99 = 5/11.

:::

::: piege
**Erreur : appliquer premier/(1 − q) quand q ≥ 1.** Pour 1 + 2 + 4 + …, la formule donnerait −1, pour une somme de termes positifs. Ici q = 2 : la somme tend vers +∞.
:::

::: verifie À toi : deux puissances
Déterminer la limite de (3ⁿ + 1)/(4ⁿ − 2).

---

On divise en haut et en bas par 4ⁿ : ((3/4)ⁿ + (1/4)ⁿ)/(1 − 2 × (1/4)ⁿ). Les puissances tendent vers 0, donc la limite est 0/1 = 0.
:::

::: retenir
La limite de qⁿ dépend de la place de q par rapport à −1 et 1 ; la somme infinie n'est finie que si −1 < q < 1.
:::

## 🔁 Les suites Uₙ₊₁ = aUₙ + b

Un bac contient 1 L de solution ; chaque cycle en vide la moitié, puis ajoute 3 L : Uₙ₊₁ = 0,5Uₙ + 3.
Le volume se stabilise-t-il, et à quelle valeur ?

Sur l'axe des abscisses, on part de U₀, on monte à la droite D : y = 0,5x + 3, puis l'on rejoint Δ : y = x pour reporter U₁. On recommence.

::: figure L'escalier avance vers l'abscisse α du point commun aux deux droites
<svg viewBox="0 0 340 260"><title>Escalier pour Uₙ₊₁ = 0,5Uₙ + 3 avec U₀ = 1</title><line x1="24.0" y1="236.0" x2="316.0" y2="236.0" stroke="#0f172a" stroke-width="1.4"/><line x1="34.0" y1="246.0" x2="34.0" y2="10.0" stroke="#0f172a" stroke-width="1.4"/><text x="322.0" y="229.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="46.0" y="14.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="34.0" y1="236.0" x2="252.0" y2="18.0" stroke="#2563eb" stroke-width="1.8"/><line x1="34.0" y1="138.5" x2="294.0" y2="8.5" stroke="#0f6e56" stroke-width="2.2"/><path d="M66.5 236.0 V122.2 H147.8 V81.6 H188.4 V61.3 H208.7 V51.2 H218.8 V46.1 H223.9" fill="none" stroke="#d97706" stroke-width="1.8"/><line x1="229.0" y1="41.0" x2="229.0" y2="236.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="229.0" cy="41.0" r="3.6" fill="#0f172a"/><line x1="66.5" y1="233.0" x2="66.5" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="66.5" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₀</text><line x1="147.8" y1="233.0" x2="147.8" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="147.8" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₁</text><line x1="188.4" y1="233.0" x2="188.4" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="188.4" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₂</text><text x="229.0" y="252.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="265.0" y="20.0" text-anchor="start" font-size="13" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text><text x="294.0" y="34.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Quand D monte (a > 0), le tracé est un escalier. Quand D descend (a < 0), il tourne autour du point commun : c'est la spirale, ou toile d'araignée.

::: figure La spirale pour Uₙ₊₁ = −0,7Uₙ + 8,5 : les termes passent d'un côté à l'autre de α
<svg viewBox="0 0 340 260"><title>Spirale pour Uₙ₊₁ = −0,7Uₙ + 8,5 avec U₀ = 1</title><line x1="24.0" y1="236.0" x2="316.0" y2="236.0" stroke="#0f172a" stroke-width="1.4"/><line x1="34.0" y1="246.0" x2="34.0" y2="10.0" stroke="#0f172a" stroke-width="1.4"/><text x="322.0" y="229.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="46.0" y="14.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="34.0" y1="236.0" x2="252.0" y2="18.0" stroke="#2563eb" stroke-width="1.8"/><line x1="34.0" y1="15.0" x2="294.0" y2="197.0" stroke="#0f6e56" stroke-width="2.2"/><path d="M60.0 236.0 V33.2 H236.8 V157.0 H113.0 V70.3 H199.7 V131.0 H139.0 V88.5 H181.5 V118.2 H151.8" fill="none" stroke="#d97706" stroke-width="1.8"/><line x1="164.0" y1="106.0" x2="164.0" y2="236.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><circle cx="164.0" cy="106.0" r="3.6" fill="#0f172a"/><line x1="60.0" y1="233.0" x2="60.0" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="60.0" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₀</text><line x1="236.8" y1="233.0" x2="236.8" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="236.8" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₁</text><line x1="113.0" y1="233.0" x2="113.0" y2="239.0" stroke="#0f172a" stroke-width="1.4"/><text x="113.0" y="252.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₂</text><text x="164.0" y="252.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="265.0" y="20.0" text-anchor="start" font-size="13" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ</text><text x="294.0" y="181.0" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: methode Pour a ≠ 1

1. Résoudre ax + b = x ; on note α la solution.
2. Poser Vₙ = Uₙ − α : (Vₙ) est géométrique de raison a.
3. Écrire Vₙ = aⁿV₀, puis revenir à Uₙ = Vₙ + α et passer à la limite.

:::

::: exemple Le bac

1. 0,5x + 3 = x donne α = 6.
2. Vₙ = Uₙ − 6 vérifie Vₙ₊₁ = 0,5Uₙ + 3 − 6 = 0,5(Uₙ − 6) = 0,5Vₙ.
3. V₀ = 1 − 6 = −5, donc Uₙ = 6 − 5 × 0,5ⁿ.
4. 0,5ⁿ tend vers 0 : le volume tend vers 6 L.

:::

::: piege
**Erreur : donner la limite de Vₙ pour celle de Uₙ.** Vₙ tend vers 0, mais Uₙ = Vₙ + 6 tend vers 6.
:::

::: verifie À toi : une raison négative
U₀ = 1 et Uₙ₊₁ = −0,2Uₙ + 12. Trouver la limite.

---

−0,2x + 12 = x donne α = 10. Vₙ = Uₙ − 10 est géométrique de raison −0,2, donc tend vers 0 : la limite de Uₙ est 10.
:::

::: retenir
Pour aUₙ + b, on retranche la solution de ax + b = x : il reste une suite géométrique.
:::

## ⚡ Les suites homographiques

On construit un réseau cellule après cellule. Une cellule place 1 Ω en série avec l'ensemble formé par 6 Ω en parallèle sur le réseau déjà construit.
Vers quelle résistance va-t-on ?

::: figure Une cellule de plus transforme Rₙ en Rₙ₊₁
<svg viewBox="0 0 340 195"><title>Une cellule ajoutée devant le réseau Rₙ : 1 Ω en série avec 6 Ω en parallèle sur Rₙ</title><line x1="20.0" y1="40.0" x2="200.0" y2="40.0" stroke="#0f172a" stroke-width="1.4"/><line x1="20.0" y1="160.0" x2="200.0" y2="160.0" stroke="#0f172a" stroke-width="1.4"/><circle cx="20.0" cy="40.0" r="3" fill="#0f172a"/><circle cx="20.0" cy="160.0" r="3" fill="#0f172a"/><rect x="60" y="30" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="85.0" y="22.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 Ω</text><line x1="150.0" y1="40.0" x2="150.0" y2="160.0" stroke="#0f172a" stroke-width="1.4"/><rect x="140" y="75" width="20" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="132.0" y="105.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6 Ω</text><rect x="200" y="25" width="110" height="150" rx="8" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="6 4"/><text x="255.0" y="96.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">réseau</text><text x="255.0" y="116.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rₙ</text></svg>
:::

Les lois des associations donnent Rₙ₊₁ = 1 + 6Rₙ/(6 + Rₙ) = (7Rₙ + 6)/(Rₙ + 6).

::: definition
Une suite **homographique** vérifie Uₙ₊₁ = (aUₙ + b)/(cUₙ + d), avec c ≠ 0. On l'étudie avec une suite auxiliaire V, donnée par l'énoncé, qui est géométrique ou arithmétique.
:::

::: exemple Le réseau, avec R₀ = 0

1. On pose Vₙ = (Rₙ − 3)/(Rₙ + 2), défini car Rₙ ≥ 0.
2. Numérateur de Vₙ₊₁, mis au dénominateur Rₙ + 6 : 7Rₙ + 6 − 3(Rₙ + 6) = 4(Rₙ − 3).
3. Dénominateur : 7Rₙ + 6 + 2(Rₙ + 6) = 9(Rₙ + 2). Donc Vₙ₊₁ = (4/9)Vₙ.
4. V₀ = −3/2, donc Vₙ = −(3/2)(4/9)ⁿ, qui tend vers 0.
5. De Vₙ(Rₙ + 2) = Rₙ − 3, on tire Rₙ = (3 + 2Vₙ)/(1 − Vₙ) : la limite est 3 Ω.

:::

::: piege
**Erreur : confondre Rₙ₊₁ et Rₙ + 1.** Vₙ₊₁ vaut (Rₙ₊₁ − 3)/(Rₙ₊₁ + 2) : on remplace Rₙ₊₁ par la relation, et non par Rₙ + 1.
:::

::: verifie À toi : une auxiliaire arithmétique
U₀ = 5, Uₙ₊₁ = (5Uₙ − 9)/(Uₙ − 1), avec Uₙ > 3, et Vₙ = 1/(Uₙ − 3). Exprimer Uₙ.

---

Uₙ₊₁ − 3 = 2(Uₙ − 3)/(Uₙ − 1), donc Vₙ₊₁ = (Uₙ − 1)/(2(Uₙ − 3)) = 1/2 + Vₙ : V est arithmétique de raison 1/2 avec V₀ = 1/2. Ainsi Vₙ = (n + 1)/2 et Uₙ = 3 + 2/(n + 1).
:::

::: retenir
On calcule Vₙ₊₁ en fonction de Uₙ, on reconnaît la nature de V, puis on revient à Uₙ.
:::

> 🏆 Tu sais maintenant décrire une suite, prouver une propriété à tous les rangs, suivre son sens de variation et trouver sa limite.
