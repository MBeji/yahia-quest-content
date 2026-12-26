# 🔑 Les nombres premiers

> 💡 Ce sont les briques de tous les entiers : on les multiplie pour fabriquer les autres.

Dans ce chapitre, on travaille dans ℕ. On utilise le PGCD (noté a ∧ b), le PPCM (noté a ∨ b) et le lemme de Gauss.

## 🧱 Nombres premiers et entiers composés

Avec 12 carreaux, on peut former des rectangles de 2 sur 6 ou de 3 sur 4. Avec 13 carreaux, seule la bande de 1 sur 13 est possible.
Qu'est-ce qui distingue 13 de 12 ?

::: definition
**Nombre premier** — Un entier naturel p ≥ 2 est **premier** si ses seuls diviseurs sont 1 et p.

**Entier composé** — Un entier naturel, distinct de 1, qui n'est pas premier est dit **composé**. On l'emploie ici pour les entiers n ≥ 2.
:::

L'entier 1 n'a qu'un seul diviseur : il n'est ni premier ni composé. Un nombre pair n ≥ 4 est divisible par 1, 2 et n : il est composé. Donc **2 est le seul nombre premier pair**.

::: propriete
**Diviseur premier** — Tout entier naturel différent de 1 admet au moins un diviseur premier. Si n ≥ 2, le plus petit diviseur de n distinct de 1 est premier.
:::

Preuve pour n ≥ 2 : soit p le plus petit diviseur de n distinct de 1. Un diviseur d de p, avec 1 < d < p, diviserait aussi n : c'est impossible. Donc p est premier. Quant à 0, il est divisible par 2.

::: exemple Pour quels entiers naturels n le nombre n² + 2n − 8 est-il premier ?

1. On factorise : n² + 2n − 8 = (n − 2)(n + 4).
2. Pour n ≤ 2, le nombre est négatif ou nul : il n'est pas premier.
3. Pour n = 3, il vaut 1 × 7 = 7, qui est premier.
4. Pour n ≥ 4, les deux facteurs dépassent 1 : le nombre est composé.
5. La seule valeur est n = 3.

:::

> ⚠️ Piège classique : écrire que 1 est premier. Un nombre premier a exactement deux diviseurs distincts.

::: retenir
Premier : deux diviseurs, 1 et lui-même. Tout entier n ≥ 2 a un diviseur premier.
:::

::: verifie À toi : la forme d'un premier impair
Montre qu'un nombre premier impair s'écrit 4m + 1 ou 4m + 3, avec m dans ℕ. La réciproque est-elle vraie ?

---

Les restes par 4 sont 0, 1, 2 ou 3. Les restes 0 et 2 donnent un nombre pair : il reste 1 et 3. La réciproque est fausse : 9 = 4 × 2 + 1 n'est pas premier.
:::

## 🔎 Tester jusqu'à la racine carrée

Le nombre 397 est-il premier ?
Essayer tous les diviseurs de 2 à 396 serait bien long.

::: propriete
**Critère** — Un entier naturel n > 1 est composé si, et seulement si, il admet un diviseur premier p tel que p ≤ √n.
:::

Preuve : si n est composé, soit p son plus petit diviseur distinct de 1 : il est premier. On écrit n = pm. On a m > 1, et m divise n, donc m ≥ p. Ainsi p² ≤ pm = n. Réciproquement, un tel p vérifie 1 < p ≤ √n < n : n est composé.

Le **crible d'Ératosthène** utilise cette idée. On écrit les entiers à partir de 2. On garde le premier nombre non barré et on barre ses autres multiples, puis on recommence. Jusqu'à 50, il suffit de traiter 2, 3, 5 et 7, car √50 < 8.

::: figure Le crible jusqu'à 50 : les cases vertes sont les nombres premiers, les cases barrées les nombres composés
<svg viewBox="0 0 384 214"><title>Crible d’Ératosthène des entiers de 2 à 50</title><rect x="48" y="8" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="66" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">2</text><rect x="84" y="8" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="102" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">3</text><rect x="120" y="8" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="138" y="30" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">4</text><line x1="127" y1="35" x2="149" y2="15" stroke="#b91c1c" stroke-width="1.2"/><rect x="156" y="8" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="174" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">5</text><rect x="192" y="8" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="210" y="30" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">6</text><line x1="199" y1="35" x2="221" y2="15" stroke="#b91c1c" stroke-width="1.2"/><rect x="228" y="8" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="246" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">7</text><rect x="264" y="8" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="282" y="30" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">8</text><line x1="271" y1="35" x2="293" y2="15" stroke="#b91c1c" stroke-width="1.2"/><rect x="300" y="8" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="318" y="30" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">9</text><line x1="307" y1="35" x2="329" y2="15" stroke="#b91c1c" stroke-width="1.2"/><rect x="336" y="8" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="354" y="30" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">10</text><line x1="343" y1="35" x2="365" y2="15" stroke="#b91c1c" stroke-width="1.2"/><rect x="12" y="42" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="30" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">11</text><rect x="48" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="66" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">12</text><line x1="55" y1="69" x2="77" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="84" y="42" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="102" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">13</text><rect x="120" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="138" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">14</text><line x1="127" y1="69" x2="149" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="156" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="174" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">15</text><line x1="163" y1="69" x2="185" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="192" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="210" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">16</text><line x1="199" y1="69" x2="221" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="228" y="42" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="246" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">17</text><rect x="264" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="282" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">18</text><line x1="271" y1="69" x2="293" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="300" y="42" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="318" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">19</text><rect x="336" y="42" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="354" y="64" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">20</text><line x1="343" y1="69" x2="365" y2="49" stroke="#b91c1c" stroke-width="1.2"/><rect x="12" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="30" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">21</text><line x1="19" y1="103" x2="41" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="48" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="66" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">22</text><line x1="55" y1="103" x2="77" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="84" y="76" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="102" y="98" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">23</text><rect x="120" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="138" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">24</text><line x1="127" y1="103" x2="149" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="156" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="174" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">25</text><line x1="163" y1="103" x2="185" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="192" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="210" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">26</text><line x1="199" y1="103" x2="221" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="228" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="246" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">27</text><line x1="235" y1="103" x2="257" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="264" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="282" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">28</text><line x1="271" y1="103" x2="293" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="300" y="76" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="318" y="98" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">29</text><rect x="336" y="76" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="354" y="98" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">30</text><line x1="343" y1="103" x2="365" y2="83" stroke="#b91c1c" stroke-width="1.2"/><rect x="12" y="110" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="30" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">31</text><rect x="48" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="66" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">32</text><line x1="55" y1="137" x2="77" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="84" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="102" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">33</text><line x1="91" y1="137" x2="113" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="120" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="138" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">34</text><line x1="127" y1="137" x2="149" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="156" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="174" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">35</text><line x1="163" y1="137" x2="185" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="192" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="210" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">36</text><line x1="199" y1="137" x2="221" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="228" y="110" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="246" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">37</text><rect x="264" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="282" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">38</text><line x1="271" y1="137" x2="293" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="300" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="318" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">39</text><line x1="307" y1="137" x2="329" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="336" y="110" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="354" y="132" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">40</text><line x1="343" y1="137" x2="365" y2="117" stroke="#b91c1c" stroke-width="1.2"/><rect x="12" y="144" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="30" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">41</text><rect x="48" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="66" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">42</text><line x1="55" y1="171" x2="77" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="84" y="144" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="102" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">43</text><rect x="120" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="138" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">44</text><line x1="127" y1="171" x2="149" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="156" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="174" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">45</text><line x1="163" y1="171" x2="185" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="192" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="210" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">46</text><line x1="199" y1="171" x2="221" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="228" y="144" width="36" height="34" fill="#dcfce7" stroke="#94a3b8" stroke-width="1"/><text x="246" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">47</text><rect x="264" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="282" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">48</text><line x1="271" y1="171" x2="293" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="300" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="318" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">49</text><line x1="307" y1="171" x2="329" y2="151" stroke="#b91c1c" stroke-width="1.2"/><rect x="336" y="144" width="36" height="34" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/><text x="354" y="166" text-anchor="middle" font-size="13" font-weight="400" fill="#64748b">50</text><line x1="343" y1="171" x2="365" y2="151" stroke="#b91c1c" stroke-width="1.2"/></svg>
:::

::: exemple Le nombre 397 est-il premier ?

1. 20² = 400, donc √397 < 20.
2. Les premiers à essayer sont 2, 3, 5, 7, 11, 13, 17 et 19.
3. Aucun d'eux ne divise 397.
4. Donc 397 est premier.

:::

> ⚠️ Piège classique : s'arrêter à 2, 3, 5 et 7. Le nombre 121 = 11 × 11 n'est divisible par aucun d'eux.

::: retenir
Essaie les nombres premiers p tels que p² ≤ n. Si aucun ne divise n, alors n est premier.
:::

::: verifie À toi : un nombre à tester
437 est-il premier ?

---

21² = 441, donc on essaie les premiers jusqu'à 19. On trouve 437 = 19 × 23 : il est composé.
:::

## ♾️ Il y a une infinité de nombres premiers

Plus on avance, plus les nombres premiers semblent rares.
La liste finit-elle par s'arrêter ?

::: propriete
**Théorème d'Euclide** — Il existe une infinité de nombres premiers.
:::

Preuve par l'absurde. Suppose que p₁, p₂, …, pₖ soient **tous** les nombres premiers. Pose N = p₁ × p₂ × … × pₖ + 1. Comme N ≥ 2, N a un diviseur premier q, qui est l'un des pᵢ. Alors q divise le produit et divise N, donc q divise leur différence 1. C'est impossible.

::: exemple Avec les six premiers nombres premiers

1. N = 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30 031.
2. Chacun de ces six nombres laisse le reste 1 : aucun ne divise N.
3. Pourtant 30 031 = 59 × 509 : N n'est pas premier.
4. Ses diviseurs premiers 59 et 509 sont absents de la liste de départ.

:::

> ⚠️ Piège classique : croire que « produit + 1 » est toujours premier. On sait seulement que ses diviseurs premiers sont hors de la liste.

::: retenir
Aucune liste finie ne contient tous les nombres premiers : le produit de la liste, plus 1, en révèle un autre.
:::

::: verifie À toi : au-delà de 10
Explique pourquoi tout diviseur premier de 10! + 1 est strictement supérieur à 10.

---

Un nombre premier q ≤ 10 divise 10!. S'il divisait aussi 10! + 1, il diviserait 1. C'est impossible, donc q > 10.
:::

## 🧬 La décomposition en facteurs premiers

L'entier 2 520 s'écrit 40 × 63, puis 8 × 5 × 9 × 7.
Jusqu'où peut-on casser les facteurs ?

::: propriete
**Existence** — Tout entier naturel n ≥ 2 se décompose en un produit fini de nombres premiers.

**Décomposition canonique** (unicité admise) — Pour tout n ≥ 2, il existe des nombres premiers p₁ < p₂ < … < pₖ et des entiers naturels non nuls a₁, …, aₖ tels que n = p₁^a₁ × p₂^a₂ × … × pₖ^aₖ. Cette écriture est unique.
:::

Preuve de l'existence, par récurrence : 2 est premier. Suppose la propriété vraie pour tous les entiers de 2 à n. Si n + 1 est premier, c'est fini. Sinon n + 1 = pm, avec p premier et 2 ≤ m ≤ n, et m se décompose.

Si d divise a, alors a = dk : par unicité, les facteurs premiers de d se retrouvent dans a, avec des exposants au moins égaux. On en tire le PGCD et le PPCM.

::: exemple PGCD et PPCM de 360 et 1 500

1. 360 = 2³ × 3² × 5 et 1 500 = 2² × 3 × 5³.
2. Un diviseur commun ne dépasse pas les exposants 2 (pour 2), 1 (pour 3) et 1 (pour 5) : 360 ∧ 1 500 = 2² × 3 × 5 = 60.
3. Un multiple commun atteint au moins les exposants 3, 2 et 3 : 360 ∨ 1 500 = 2³ × 3² × 5³ = 9 000.

:::

::: propriete
**Carré parfait** — Un entier naturel est un carré parfait lorsque sa racine carrée est un entier naturel. Un entier n ≥ 2 est un carré parfait si, et seulement si, tous les exposants de sa décomposition sont pairs.
:::

En effet, élever m au carré double tous ses exposants. Réciproquement, des exposants pairs se partagent en deux moitiés égales : 1 764 = 2² × 3² × 7² = 42².

> ⚠️ Piège classique : laisser un facteur non premier, comme dans 360 = 2³ × 45. La décomposition n'est finie que si chaque base est première.

::: retenir
Une seule décomposition canonique. Exposants pairs : carré parfait.
:::

::: verifie À toi : fabriquer un carré
Quel est le plus petit entier non nul par lequel il faut multiplier 540 pour obtenir un carré parfait ?

---

540 = 2² × 3³ × 5. Les exposants impairs sont ceux de 3 et de 5 : on multiplie par 15, et 8 100 = 90².
:::

## 🗂️ Les diviseurs à partir de la décomposition

L'entier 72 s'écrit 2³ × 3².
Comment écrire tous ses diviseurs sans en oublier ?

::: propriete
**Puissance d'un nombre premier** — Soit p premier et a dans ℕ. Les diviseurs de pᵃ sont 1, p, p², …, pᵃ : il y en a a + 1. Leur somme vaut (pᵃ⁺¹ − 1)/(p − 1).

**Deux nombres premiers** — Soit p et q premiers distincts, a et b dans ℕ. Les diviseurs de pᵃ × qᵇ sont les pⁱ × qʲ, avec 0 ≤ i ≤ a et 0 ≤ j ≤ b. Il y en a (a + 1)(b + 1), et leur somme est le produit des sommes relatives à pᵃ et à qᵇ.
:::

La liste vient de l'unicité de la décomposition. Pour la somme S = 1 + p + … + pᵃ, on calcule pS − S = pᵃ⁺¹ − 1. Pour pᵃ × qᵇ, on développe (1 + p + … + pᵃ)(1 + q + … + qᵇ) : chaque diviseur pⁱ × qʲ apparaît une seule fois.

::: figure Les diviseurs de 72 : une puissance de 2 (colonne) multipliée par une puissance de 3 (ligne)
<svg viewBox="0 0 330 170"><title>Grille des diviseurs de 72, produits d’une puissance de 2 par une puissance de 3</title><text x="110" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">1</text><text x="166" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">2</text><text x="222" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">4</text><text x="278" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">8</text><text x="50" y="63" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">1</text><rect x="82" y="38" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="63" text-anchor="middle" font-size="13" fill="#0f172a">1</text><rect x="138" y="38" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="166" y="63" text-anchor="middle" font-size="13" fill="#0f172a">2</text><rect x="194" y="38" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="222" y="63" text-anchor="middle" font-size="13" fill="#0f172a">4</text><rect x="250" y="38" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="278" y="63" text-anchor="middle" font-size="13" fill="#0f172a">8</text><text x="50" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">3</text><rect x="82" y="78" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="103" text-anchor="middle" font-size="13" fill="#0f172a">3</text><rect x="138" y="78" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="166" y="103" text-anchor="middle" font-size="13" fill="#0f172a">6</text><rect x="194" y="78" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="222" y="103" text-anchor="middle" font-size="13" fill="#0f172a">12</text><rect x="250" y="78" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="278" y="103" text-anchor="middle" font-size="13" fill="#0f172a">24</text><text x="50" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">9</text><rect x="82" y="118" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="143" text-anchor="middle" font-size="13" fill="#0f172a">9</text><rect x="138" y="118" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="166" y="143" text-anchor="middle" font-size="13" fill="#0f172a">18</text><rect x="194" y="118" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="222" y="143" text-anchor="middle" font-size="13" fill="#0f172a">36</text><rect x="250" y="118" width="56" height="40" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.2"/><text x="278" y="143" text-anchor="middle" font-size="13" fill="#0f172a">72</text><text x="50" y="24" text-anchor="middle" font-size="13" fill="#0f172a">×</text></svg>
:::

::: exemple Les diviseurs de 2⁴ × 7²

1. Ce sont les 2ⁱ × 7ʲ, avec i de 0 à 4 et j de 0 à 2.
2. Il y en a 5 × 3 = 15.
3. La somme des puissances de 2 est 31, celle des puissances de 7 est 57.
4. La somme de tous les diviseurs vaut 31 × 57 = 1 767.

:::

> ⚠️ Piège classique : compter a × b diviseurs. L'exposant 0 est permis, il y a donc a + 1 choix pour i.

::: retenir
Pour pᵃ : a + 1 diviseurs. Pour pᵃ × qᵇ : (a + 1)(b + 1).
:::

::: verifie À toi : compter et additionner
Combien l'entier 3³ × 11 a-t-il de diviseurs, et quelle est leur somme ?

---

Il y en a 4 × 2 = 8. La somme vaut (1 + 3 + 9 + 27) × (1 + 11) = 40 × 12 = 480.
:::

## ✂️ Un nombre premier divise un produit

On sait que 7 divise 35 × 12.
Peut-on dire lequel des deux facteurs est divisible par 7 ?

::: propriete
**Lemme d'Euclide** — Soit a et b dans ℕ et p un nombre premier qui divise ab. Si p ne divise pas a, alors p divise b.
:::

Preuve : p ∧ a est un diviseur de p, donc vaut 1 ou p. Comme p ne divise pas a, il vaut 1. Le lemme de Gauss donne : p divise b (le cas b = 0 est évident). En particulier, si p divise a², alors p divise a.

Cette propriété sert à chercher les racines **rationnelles** d'un polynôme à coefficients entiers.

::: exemple Les racines rationnelles positives de f(x) = 5x³ − 2x² + 5x − 2

1. Soit a/b une racine, avec a et b dans ℕ* et a ∧ b = 1.
2. En multipliant par b³ : 5a³ − 2a²b + 5ab² − 2b³ = 0.
3. a divise 2b³. Un premier commun à a et b³ diviserait b : impossible. Donc a ∧ b³ = 1 et a divise 2.
4. De même, b divise 5a³, donc b divise 5.
5. Parmi 1, 2, 1/5 et 2/5, seul 2/5 annule f.

:::

> ⚠️ Piège classique : garder la règle pour un diviseur composé. 4 divise 6 × 6 = 36, mais 4 ne divise pas 6.

::: retenir
Un premier qui divise ab divise a ou b. Pour une racine a/b irréductible : a divise le terme constant, b le coefficient dominant.
:::

::: verifie À toi : un diviseur commun
Soit p premier, a et b dans ℕ*. Montre que si p divise a et b², alors p divise a ∧ b.

---

p divise b × b, donc p divise b. Comme p divise a et b, il divise a ∧ b.
:::

## 🔐 Le cryptage affine

Pour cacher un message, on remplace chaque lettre par une autre selon un calcul.
Ce calcul permet-il toujours de retrouver le message ?

::: definition
**Cryptage affine** — On numérote les lettres de A = 0 à Z = 25 et on fixe a dans ℕ* et b dans ℕ. La lettre de rang x est remplacée par la lettre dont le rang y est le reste de la division euclidienne de ax + b par 26.
:::

::: propriete
**Quand peut-on décrypter ?** — Deux lettres distinctes sont cryptées par deux lettres distinctes si, et seulement si, a ∧ 26 = 1.
:::

Preuve. Si a ∧ 26 = 1 et si x ≥ x′ donnent la même lettre, 26 divise a(x − x′). Par Gauss, 26 divise x − x′, compris entre 0 et 25 : x = x′. Si d = a ∧ 26 > 1, pose k = 26/d. Alors 26 divise ak : les lettres de rangs 0 et k sont cryptées pareil.

::: exemple Crypter BAC avec a = 5 et b = 8

1. B a le rang 1 : 5 × 1 + 8 = 13, c'est la lettre N.
2. A a le rang 0 : on obtient 8, la lettre I.
3. C a le rang 2 : on obtient 18, la lettre S.
4. BAC devient NIS.

:::

> ⚠️ Piège classique : croire qu'il suffit que a soit impair. Comme 26 = 2 × 13, a ne doit pas non plus être un multiple de 13.

::: retenir
On calcule ax + b, on prend le reste par 26. Le message se retrouve quand a ∧ 26 = 1.
:::

::: verifie À toi : une mauvaise clé
Avec a = 4 et b = 3, trouve deux lettres cryptées de la même façon.

---

4 ∧ 26 = 2 et k = 13 : A (rang 0) donne 3, et N (rang 13) donne 55 = 2 × 26 + 3. Les deux deviennent D.
:::

## 🏛️ Le petit théorème de Fermat

Calcule 2⁵ − 2, 3⁵ − 3 et 4⁵ − 4 : tu trouves 30, 240 et 1 020.
Pourquoi ces nombres sont-ils tous divisibles par 5 ?

On note Cₚᵏ le nombre de combinaisons de k éléments parmi p.

::: propriete
**Coefficients binomiaux** — Si p est premier, alors p divise Cₚᵏ pour tout k tel que 1 ≤ k ≤ p − 1.

**Petit théorème de Fermat** — Soit p un nombre premier et a un entier naturel. Alors p divise aᵖ − a.

**Conséquence** — Si de plus p ne divise pas a, alors p divise aᵖ⁻¹ − 1.
:::

Preuves. On a k × Cₚᵏ = p × Cₚ₋₁ᵏ⁻¹ ; p divise ce nombre et ne divise pas k, donc p divise Cₚᵏ. Pour Fermat, récurrence sur a : c'est vrai pour a = 0. La formule du binôme montre que (a + 1)ᵖ − (a + 1) est la somme de aᵖ − a et de termes Cₚᵏaᵏ, tous divisibles par p. Enfin, aᵖ − a = a(aᵖ⁻¹ − 1) donne la conséquence.

::: exemple Le reste de 2¹⁰⁰ par 13

1. 13 est premier et ne divise pas 2 : 2¹² = 13q + 1.
2. 100 = 12 × 8 + 4, donc 2¹⁰⁰ = (13q + 1)⁸ × 16.
3. Par le binôme, (13q + 1)⁸ = 13m + 1.
4. Donc 2¹⁰⁰ = 13 × 16m + 16 = 13(16m + 1) + 3 : le reste est 3.

:::

> ⚠️ Piège classique : oublier les hypothèses. Avec 4, qui n'est pas premier, 3⁴ − 3 = 78 n'est pas divisible par 4. Et 5 ne divise pas 10⁴ − 1.

::: retenir
p premier : p divise aᵖ − a. Si p ne divise pas a : p divise aᵖ⁻¹ − 1.
:::

::: verifie À toi : un grand reste
Quel est le reste de 3⁵⁰ dans la division euclidienne par 7 ?

---

7 divise 3⁶ − 1. Comme 50 = 6 × 8 + 2, 3⁵⁰ et 3² = 9 ont le même reste : 2.
:::
