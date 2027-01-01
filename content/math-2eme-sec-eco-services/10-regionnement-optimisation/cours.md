# 🗺️ Régionnement et optimisation : la carte des choix possibles

> 💡 « Une équation trace une frontière ; une inéquation ouvre un territoire. Le meilleur choix se cherche à l'intérieur. »

## 🏺 Une inéquation, deux inconnues

Un potier dispose de 24 kg d'argile. Un vase demande 3 kg, un plat 2 kg. Il fabrique x vases et y plats.
Peut-il faire 5 vases et 4 plats ? Et 6 vases et 5 plats ?

::: definition
3x + 2y ≤ 24 est une **inéquation du premier degré à deux inconnues**. Un couple (x ; y) qui rend l'inégalité vraie est une **solution**.
:::

::: figure P et R sont des productions possibles ; Q demande trop d'argile
<svg viewBox="0 0 320 220"><title>Droite d&#x27;équation 3x + 2y = 24 et trois productions</title><line x1="24" y1="196" x2="296" y2="196" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="196" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,196 289,192.5 289,199.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="78.4" y1="193" x2="78.4" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="132.8" y1="193" x2="132.8" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="132.8" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="187.2" y1="193" x2="187.2" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="187.2" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="241.6" y1="193" x2="241.6" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="241.6" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="21" y1="156.3" x2="27" y2="156.3" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="160.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="21" y1="116.6" x2="27" y2="116.6" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="120.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="76.9" x2="27" y2="76.9" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="80.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="21" y1="37.2" x2="27" y2="37.2" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="41.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="292" y="189" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="24" y1="37.2" x2="241.6" y2="196" stroke="#0f6e56" stroke-width="2.2"/><circle cx="160" cy="143.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="151" y="153.1" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><circle cx="187.2" cy="129.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="196.2" y="125.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text><circle cx="132.8" cy="116.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="141.8" y="110.6" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="68.6" y="45.2" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3x + 2y = 24</text></svg>
:::

La droite 3x + 2y = 24 correspond à « toute l'argile est utilisée ». R est dessus, P au-dessous, Q au-dessus.

::: exemple Trois productions à tester

1. « Il dispose de 24 kg » : on peut en utiliser moins, ou tout. On écrit donc ≤, et l'inéquation est 3x + 2y ≤ 24.
2. P(5 ; 4) : 15 + 8 = 23, et 23 ≤ 24. C'est possible, il reste 1 kg.
3. Q(6 ; 5) : 18 + 10 = 28, et 28 > 24. C'est impossible.
4. R(4 ; 6) : 12 + 12 = 24. C'est possible, car ≤ accepte l'égalité : toute l'argile est utilisée.

:::

::: piege Confondre « au plus » et « moins de »
**Erreur : traduire « moins de 24 kg » par ≤ 24.** Cela tente car les deux phrases se ressemblent. Mais « moins de 24 » **exclut** 24 : le couple (4 ; 6), qui donne exactement 24, ne serait plus une solution.
:::

| La phrase dit…                      | On écrit |
| ----------------------------------- | -------- |
| au plus, au maximum, sans dépasser  | ≤        |
| moins de, inférieur à (strictement) | <        |
| au moins, au minimum                | ≥        |
| plus de, dépasse                    | >        |

::: propriete
Une inéquation à deux inconnues a une infinité de couples de **réels** solutions. Si x et y comptent des objets, on ne garde que les couples d'**entiers naturels**.
:::

::: verifie À toi : « au moins »
Un yaourt apporte 6 g de protéines et un œuf 7 g. On veut au moins 40 g avec x yaourts et y œufs. Écris l'inéquation, puis teste (3 ; 3) et (2 ; 4).

---

« Au moins 40 » s'écrit ≥ 40 : 6x + 7y ≥ 40. Pour (3 ; 3) : 18 + 21 = 39, c'est insuffisant. Pour (2 ; 4) : 12 + 28 = 40, l'égalité est acceptée, le couple est une solution.
:::

::: retenir
Traduire la phrase par ≤, <, ≥ ou >, puis tester un couple en remplaçant x et y.
:::

## 🌓 Le demi-plan des solutions

Un stand gagne 3 DT par sandwich vendu et perd 2 DT par sandwich jeté. Sa location coûte 6 DT par heure.
Pour quels couples (x vendus ; y jetés) par heure gagne-t-il de l'argent, c'est-à-dire 3x − 2y > 6 ?

::: figure La droite en tirets partage le plan ; la partie coloriée contient M, pas N ni O
<svg viewBox="0 0 320 220"><title>Droite en tirets d&#x27;équation 3x − 2y = 6 et demi-plan colorié au-dessous</title><polygon points="64.3,196 296,196 296,24 265.8,24" fill="#cfe9df"/><line x1="24" y1="127.2" x2="296" y2="127.2" stroke="#0f172a" stroke-width="1.6"/><line x1="84.4" y1="196" x2="84.4" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,127.2 289,123.7 289,130.7" fill="#0f172a"/><polygon points="84.4,24 80.9,31 87.9,31" fill="#0f172a"/><line x1="24" y1="124.2" x2="24" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="54.2" y1="124.2" x2="54.2" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="54.2" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="114.7" y1="124.2" x2="114.7" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="144.9" y1="124.2" x2="144.9" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="144.9" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="175.1" y1="124.2" x2="175.1" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="175.1" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="205.3" y1="124.2" x2="205.3" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="205.3" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="235.6" y1="124.2" x2="235.6" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="235.6" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="265.8" y1="124.2" x2="265.8" y2="130.2" stroke="#0f172a" stroke-width="1.3"/><text x="265.8" y="141.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="81.4" y1="196" x2="87.4" y2="196" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="200" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="81.4" y1="178.8" x2="87.4" y2="178.8" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="182.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="81.4" y1="161.6" x2="87.4" y2="161.6" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="165.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="81.4" y1="144.4" x2="87.4" y2="144.4" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="148.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="81.4" y1="110" x2="87.4" y2="110" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="81.4" y1="92.8" x2="87.4" y2="92.8" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="96.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="81.4" y1="75.6" x2="87.4" y2="75.6" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="79.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="81.4" y1="58.4" x2="87.4" y2="58.4" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="62.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="81.4" y1="41.2" x2="87.4" y2="41.2" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="45.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="292" y="120.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="92.4" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="64.3" y1="196" x2="265.8" y2="24" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="7 4"/><circle cx="265.8" cy="92.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="274.8" y="87.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><circle cx="114.7" cy="75.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="123.7" y="70.6" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="76.4" y="122.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="179.2" y="48.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3x − 2y = 6</text><text x="241.6" y="166.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3x − 2y &gt; 6</text></svg>
:::

Fixons x et montons : y augmente, donc 3x − 2y diminue. D'un côté de la droite 3x − 2y dépasse 6, de l'autre il reste plus petit que 6.

::: exemple Colorier les solutions de 3x − 2y > 6

1. On trace la **frontière** 3x − 2y = 6 avec deux points : (2 ; 0) et (4 ; 3).
2. Le signe est > : les points de la frontière ne sont pas solutions. On la trace en tirets.
3. On teste un point hors de la droite. O(0 ; 0) est le plus simple : 0 > 6 est faux.
4. O n'est pas une solution : on colorie le demi-plan qui **ne contient pas** O. Contrôle avec M(6 ; 2) : 18 − 4 = 14 > 6.

Pour le stand, seuls comptent les points de cette zone dont les coordonnées sont des entiers naturels.
:::

::: propriete Les trois parties du plan
Δ est la droite d'équation ax + by = c, avec a et b non tous les deux nuls. Elle partage le plan en trois parties :

- la droite Δ, ensemble des points M(x ; y) tels que ax + by = c ;
- un demi-plan P₁ de frontière Δ, ne contenant pas Δ, ensemble des points tels que ax + by < c ;
- un demi-plan P₂ de frontière Δ, ne contenant pas Δ, ensemble des points tels que ax + by > c.

Avec ≤ ou ≥, on ajoute la droite Δ au demi-plan.
:::

::: piege Lire « > » comme « au-dessus »
**Erreur : « 3x − 2y > 6, donc la zone est au-dessus de la droite ».** Cela tente car > fait penser à « plus haut ». Mais en isolant y : −2y > −3x + 6, puis on divise par −2 et le sens **s'inverse** : y < 1,5x − 3. La zone est au-dessous. Le test d'un point évite cette erreur.
:::

::: methode Représenter une inéquation

1. Tracer la frontière : trait plein si elle est comprise (≤, ≥), tirets si elle est exclue (<, >).
2. Tester un point qui n'est pas sur la frontière : O si c ≠ 0.
3. Si le test est vrai, colorier le côté de ce point ; sinon, l'autre côté.

Cas limites : si c = 0, la droite passe par O et O ne décide rien ; on teste un autre point. Pour 3x + 4y ≤ 0, (1 ; 0) donne 3 ≤ 0, faux : on colorie l'autre côté. Si une inconnue manque, la frontière est parallèle à un axe : x ≤ 4 est le demi-plan à gauche de la droite x = 4, bord compris.
:::

::: verifie À toi : tracer et choisir
Décris l'ensemble des points M(x ; y) tels que 5x + 2y < 10.

---

La frontière passe par (2 ; 0) et (0 ; 5), en tirets car < exclut l'égalité. O donne 0 < 10, vrai : les solutions forment le demi-plan qui contient O, sans sa frontière.
:::

::: retenir
Frontière, test d'un point, coloriage ; la frontière n'est comprise qu'avec ≤ ou ≥.
:::

## 🧩 Plusieurs inéquations : la région commune

Un club achète x ballons à 4 DT et y cordes à 2 DT. Il dépense au plus 24 DT et veut strictement plus de cordes que de ballons.
Quels achats respectent les deux conditions ?

::: definition
Un **système d'inéquations** réunit plusieurs inéquations. Un couple est une solution du système s'il les vérifie **toutes**.
:::

::: figure La partie coloriée est du bon côté des deux droites à la fois
<svg viewBox="0 0 320 240"><title>Partie commune aux deux conditions</title><polygon points="24,216 160,156.9 24,38.8" fill="#cfe9df"/><line x1="24" y1="216" x2="296" y2="216" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="216" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,216 289,212.5 289,219.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="92" y1="213" x2="92" y2="219" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="230" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="160" y1="213" x2="160" y2="219" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="230" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="228" y1="213" x2="228" y2="219" stroke="#0f172a" stroke-width="1.3"/><text x="228" y="230" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="186.5" x2="27" y2="186.5" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="190.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="21" y1="156.9" x2="27" y2="156.9" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="160.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="21" y1="127.4" x2="27" y2="127.4" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="131.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="97.8" x2="27" y2="97.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="101.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="21" y1="68.3" x2="27" y2="68.3" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="72.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="21" y1="38.8" x2="27" y2="38.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="42.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="292" y="209" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="24" y1="38.8" x2="228" y2="216" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="216" x2="296" y2="97.8" stroke="#b45309" stroke-width="2.2" stroke-dasharray="7 4"/><circle cx="92" cy="142.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="101" y="137.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="194" cy="186.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="203" y="181.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="160" cy="156.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="171" y="160.9" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="78.2" y="65.4" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2x + y = 12</text><text x="240.4" y="112.5" text-anchor="end" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = x</text></svg>
:::

La dépense donne 4x + 2y ≤ 24, soit 2x + y ≤ 12 (trait plein). La seconde condition donne y > x (tirets).

::: exemple Trois achats à tester

1. A(2 ; 5) : 4 + 5 = 9 ≤ 12 et 5 > 2. Les deux conditions sont vraies : A est une solution.
2. B(5 ; 2) : 10 + 2 = 12 ≤ 12, mais 2 > 5 est faux. Une seule condition ne suffit pas.
3. C(4 ; 4), point commun aux deux frontières : 8 + 4 = 12 ≤ 12, mais 4 > 4 est faux. C n'est pas une solution, car la frontière y = x est exclue.

:::

::: piege S'arrêter à la première condition
**Erreur : « B(5 ; 2) convient, car la dépense est bien de 24 DT ».** Cela tente car le calcul tombe juste. Mais une solution du système vérifie **toutes** les inéquations : il faut continuer les tests.
:::

::: methode Représenter un système

1. Représenter chaque inéquation par son demi-plan, sur la même figure.
2. Garder la partie **commune** à tous les demi-plans : c'est la région des solutions.
3. Contrôler avec un point de cette région.

Cas limites : le point commun à deux frontières n'est une solution que si les deux frontières sont comprises. La région peut aussi être vide : aucun couple ne vérifie à la fois x + y ≤ 2 et x + y ≥ 5.
:::

::: verifie À toi : trois couples
Soit le système x ≥ 1 et 2x + 3y < 12. Teste (1 ; 3), (3 ; 2) et (0 ; 1).

---

(1 ; 3) : 1 ≥ 1 et 2 + 9 = 11 < 12, c'est une solution. (3 ; 2) : 6 + 6 = 12, et 12 < 12 est faux. (0 ; 1) : 0 ≥ 1 est faux. Seul (1 ; 3) convient.
:::

::: retenir
Solution d'un système d'inéquations = point de la partie commune à tous les demi-plans.
:::

## 🔍 Retrouver le système à partir de la figure

Un logiciel colorie les commandes qu'il accepte, mais personne n'a noté les règles.
Peut-on les retrouver à partir du dessin ?

::: figure La zone acceptée est à gauche, entre la droite pleine D et la droite en tirets D′
<svg viewBox="0 0 320 240"><title>Zone coloriée à gauche, entre deux droites</title><polygon points="190.2,134.4 74.4,24 24,24 24,187.2" fill="#cfe9df"/><line x1="24" y1="216" x2="24" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="54.2" y1="216" x2="54.2" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="84.4" y1="216" x2="84.4" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="114.7" y1="216" x2="114.7" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="144.9" y1="216" x2="144.9" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175.1" y1="216" x2="175.1" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="205.3" y1="216" x2="205.3" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="235.6" y1="216" x2="235.6" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="265.8" y1="216" x2="265.8" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="296" y1="216" x2="296" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="216" x2="296" y2="216" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="196.8" x2="296" y2="196.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="177.6" x2="296" y2="177.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="158.4" x2="296" y2="158.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="139.2" x2="296" y2="139.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="120" x2="296" y2="120" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="100.8" x2="296" y2="100.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="81.6" x2="296" y2="81.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="62.4" x2="296" y2="62.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="43.2" x2="296" y2="43.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="24" x2="296" y2="24" stroke="#cbd5e1" stroke-width="0.8"/><line x1="24" y1="177.6" x2="296" y2="177.6" stroke="#0f172a" stroke-width="1.6"/><line x1="114.7" y1="216" x2="114.7" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,177.6 289,174.1 289,181.1" fill="#0f172a"/><polygon points="114.7,24 111.2,31 118.2,31" fill="#0f172a"/><line x1="54.2" y1="174.6" x2="54.2" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="54.2" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="84.4" y1="174.6" x2="84.4" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="84.4" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="144.9" y1="174.6" x2="144.9" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="144.9" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="175.1" y1="174.6" x2="175.1" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="175.1" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="205.3" y1="174.6" x2="205.3" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="205.3" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="235.6" y1="174.6" x2="235.6" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="235.6" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="265.8" y1="174.6" x2="265.8" y2="180.6" stroke="#0f172a" stroke-width="1.3"/><text x="265.8" y="191.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="111.7" y1="196.8" x2="117.7" y2="196.8" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="200.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="111.7" y1="158.4" x2="117.7" y2="158.4" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="162.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="111.7" y1="139.2" x2="117.7" y2="139.2" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="143.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="111.7" y1="120" x2="117.7" y2="120" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="124" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="111.7" y1="100.8" x2="117.7" y2="100.8" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="104.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="111.7" y1="81.6" x2="117.7" y2="81.6" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="85.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="111.7" y1="62.4" x2="117.7" y2="62.4" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="66.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="111.7" y1="43.2" x2="117.7" y2="43.2" stroke="#0f172a" stroke-width="1.3"/><text x="108.7" y="47.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><text x="292" y="170.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="122.7" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="74.4" y1="24" x2="275.9" y2="216" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="187.2" x2="296" y2="100.8" stroke="#b45309" stroke-width="2.2" stroke-dasharray="7 4"/><circle cx="114.7" cy="62.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="235.6" cy="177.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="114.7" cy="158.4" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="235.6" cy="120" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="175.1" y="89.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="265.8" y="101.4" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text></svg>
:::

Chaque droite donne une équation ; un point pris **dans** la zone donne le sens de chaque inégalité.

::: exemple Lire les deux règles

1. D passe par (0 ; 6) et (4 ; 0). On cherche ax + by = c : 6b = c et 4a = c. Avec c = 12 : a = 3 et b = 2, donc D : 3x + 2y = 12.
2. D′ passe par (0 ; 1) et (4 ; 3). Elle monte de 2 quand x augmente de 4 : y = (1/2)x + 1, soit x − 2y = −2.
3. On choisit un point dans la zone, hors des droites : (0 ; 3).
4. Pour D : 0 + 6 = 6, et 6 < 12. Le trait est plein : 3x + 2y ≤ 12.
5. Pour D′ : 0 − 6 = −6, et −6 < −2. Le trait est en tirets : x − 2y < −2.

:::

::: piege Tester O par habitude
**Erreur : « O donne 0 > −2, donc x − 2y > −2 ».** Cela tente car O sert souvent de test. Mais O **n'est pas** dans la zone coloriée. Ici, le point testé doit appartenir à la zone : c'est lui qui vérifie les règles cherchées.
:::

::: methode De la région au système

1. Trouver l'équation de chaque frontière à partir de deux de ses points.
2. Calculer ax + by pour un point de la zone, puis comparer à c.
3. Trait plein : ≤ ou ≥. Tirets : < ou >.

Cas limite : si l'énoncé parle de « l'intérieur » d'une figure, les bords sont exclus et toutes les inégalités sont strictes.
:::

::: verifie À toi : une seule frontière
Une droite en trait plein passe par (2 ; 0) et (0 ; −4). La zone coloriée contient le point (1 ; 1). Quelle inéquation représente-t-elle ?

---

La droite monte de 4 quand x augmente de 2 : y = 2x − 4, soit 2x − y = 4. Pour (1 ; 1) : 2 − 1 = 1, et 1 < 4. Le trait est plein, donc l'inéquation est 2x − y ≤ 4.
:::

::: retenir
Équation de chaque bord, puis un point de la zone pour le sens, puis le trait pour l'égalité.
:::

## 🧼 Écrire les contraintes d'une production

Une savonnerie prépare des coffrets A et B avec 120 savons et 130 bougies en stock.

| Pour un coffret | Savons | Bougies |
| --------------- | ------ | ------- |
| A               | 4      | 2       |
| B               | 3      | 5       |

Peut-elle préparer 20 coffrets A et 12 coffrets B ? Et avec 12 coffrets A, combien de coffrets B au plus ?

::: definition
Les **contraintes** sont les conditions que les quantités doivent respecter. Chaque stock limité donne une inéquation.
:::

::: figure La région des productions permises ; la droite x = 12 rencontre d'abord la limite des bougies
<svg viewBox="0 0 320 220"><title>Région des productions permises</title><polygon points="24,196 228,196 126,88.5 24,56.2" fill="#cfe9df"/><line x1="24" y1="196" x2="296" y2="196" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="196" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,196 289,192.5 289,199.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="92" y1="193" x2="92" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="160" y1="193" x2="160" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="228" y1="193" x2="228" y2="199" stroke="#0f172a" stroke-width="1.3"/><text x="228" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="21" y1="142.2" x2="27" y2="142.2" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="146.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="21" y1="88.5" x2="27" y2="88.5" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="92.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="21" y1="34.8" x2="27" y2="34.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="38.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="292" y="189" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="64.8" y1="24" x2="228" y2="196" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="56.2" x2="296" y2="142.2" stroke="#b45309" stroke-width="2.2"/><line x1="105.6" y1="196" x2="105.6" y2="29.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><text x="111.6" y="34.8" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 12</text><circle cx="160" cy="131.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="151" y="143.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="92" cy="67" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="83" y="62" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="223.8" y="174.5" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">savons</text><text x="234.8" y="115.4" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bougies</text></svg>
:::

x est le nombre de coffrets A, y celui de coffrets B. E est dans la région, F n'y est pas.

::: exemple La savonnerie

1. Savons : 4x + 3y ≤ 120. Bougies : 2x + 5y ≤ 130. De plus x ≥ 0 et y ≥ 0, avec x et y entiers.
2. E(20 ; 12) : 80 + 36 = 116 savons et 40 + 60 = 100 bougies. Les deux stocks suffisent : c'est possible.
3. F(10 ; 24) : 40 + 72 = 112 savons, mais 20 + 120 = 140 bougies. C'est impossible.
4. Si x = 12, les savons donnent 48 + 3y ≤ 120, donc y ≤ 24 ; les bougies donnent 24 + 5y ≤ 130, donc y ≤ 21,2.
5. Il faut respecter les deux limites et y est entier : au plus 21 coffrets B.

:::

::: piege Garder la limite la plus grande
**Erreur : « 24 coffrets B, car les savons le permettent ».** Cela tente car le calcul des savons est juste. Mais 24 coffrets B demandent 24 + 120 = 144 bougies. C'est la limite **la plus petite** qui commande, arrondie à l'entier inférieur.
:::

::: methode Mettre un problème en contraintes

1. Nommer x et y, avec leur unité.
2. Écrire une inéquation par ressource : quantité utilisée ≤ quantité disponible, dans la **même unité**.
3. Ajouter x ≥ 0 et y ≥ 0, et préciser si x et y sont entiers.

On peut diviser une inéquation par un nombre positif. Exemple : 10 min par A, 25 min par B et 5 h disponibles donnent 10x + 25y ≤ 300, car 5 h = 300 min, puis 2x + 5y ≤ 60.
:::

::: verifie À toi : fixer les coffrets B
La savonnerie décide de préparer 16 coffrets B. Combien de coffrets A au plus ?

---

Savons : 4x + 48 ≤ 120, donc x ≤ 18. Bougies : 2x + 80 ≤ 130, donc x ≤ 25. La limite la plus petite commande : au plus 18 coffrets A.
:::

::: retenir
Une ressource, une inéquation ; une production est possible si toutes les contraintes sont respectées.
:::

## 🚚 Choisir le mode d'achat le moins cher

Une salle des fêtes achète x chaises et y tables. Deux fournisseurs, Nord et Sud, font chacun payer un transport, quelle que soit la quantité.

| Fournisseur | Chaise | Table | Transport |
| ----------- | ------ | ----- | --------- |
| Nord        | 30 DT  | 80 DT | 50 DT     |
| Sud         | 35 DT  | 70 DT | 90 DT     |

Faut-il tout acheter à Nord, tout à Sud, ou payer deux transports pour profiter des deux meilleurs prix ?

::: figure Chaque région indique le mode d'achat le moins cher
<svg viewBox="0 0 320 230"><title>Trois régions, trois modes d&#x27;achat</title><polygon points="24,206 296,206 296,115 137.3,115 24,165.6" fill="#cfe9df"/><polygon points="137.3,24 24,24 24,165.6 137.3,115" fill="#dbe7fb"/><polygon points="296,115 296,24 137.3,24 137.3,115" fill="#fbe7cf"/><line x1="24" y1="206" x2="296" y2="206" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="206" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,206 289,202.5 289,209.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="80.7" y1="203" x2="80.7" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="80.7" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="137.3" y1="203" x2="137.3" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="137.3" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="194" y1="203" x2="194" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="194" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="250.7" y1="203" x2="250.7" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="250.7" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="21" y1="175.7" x2="27" y2="175.7" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="179.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="21" y1="145.3" x2="27" y2="145.3" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="149.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="115" x2="27" y2="115" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="119" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="21" y1="84.7" x2="27" y2="84.7" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="88.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="21" y1="54.3" x2="27" y2="54.3" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="58.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><text x="292" y="199" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="24" y1="165.6" x2="137.3" y2="115" stroke="#0f6e56" stroke-width="2"/><line x1="137.3" y1="115" x2="296" y2="115" stroke="#0f6e56" stroke-width="2"/><line x1="137.3" y1="115" x2="137.3" y2="24" stroke="#0f6e56" stroke-width="2"/><text x="160" y="165.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tout à Nord</text><text x="80.7" y="74.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tout à Sud</text><text x="216.7" y="64.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">chaises à Nord</text><text x="216.7" y="79.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tables à Sud</text><circle cx="137.3" cy="115" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/></svg>
:::

Un achat est un point (x ; y) : sa région donne le mode à choisir.

::: exemple Du tableau aux régions

1. Tout à Nord : d₁ = 30x + 80y + 50. Tout à Sud : d₂ = 35x + 70y + 90.
2. Chaises à Nord et tables à Sud : d₃ = 30x + 70y + 140, car on paie **deux** transports, 50 + 90.
3. d₁ ≤ d₂ donne −5x + 10y ≤ 40, soit x − 2y ≥ −8. On a divisé par −5 : le sens change.
4. d₁ ≤ d₃ donne 10y ≤ 90, soit y ≤ 9. Et d₂ ≤ d₃ donne 5x ≤ 50, soit x ≤ 10.
5. Tout à Nord est donc le meilleur de ces trois modes si x − 2y ≥ −8 et y ≤ 9. Tout à Sud l'est si x − 2y ≤ −8 et x ≤ 10. Le troisième l'est si x ≥ 10 et y ≥ 9.

Le quatrième mode, chaises à Sud et tables à Nord, coûte 35x + 80y + 140 : toujours plus que d₁.
:::

::: piege Acheter chaque produit là où il est le moins cher
**Erreur : « chaises à Nord, tables à Sud, c'est toujours le mieux ».** Cela tente car chaque prix est le plus bas. Mais pour 20 chaises et 5 tables, d₃ = 1 090 DT et d₁ = 1 050 DT : le second transport coûte plus que les 50 DT gagnés sur les tables.
:::

::: methode Comparer des modes d'achat

1. Écrire la dépense de chaque mode, transport compris.
2. Comparer les dépenses deux à deux : chaque comparaison donne une inéquation.
3. Représenter les régions, puis placer le point (x ; y) de l'achat.

Cas limite : sur la frontière entre deux régions, les deux modes coûtent le même prix.
:::

::: verifie À toi : 16 chaises
La salle achète 16 chaises. Quel mode choisir suivant le nombre y de tables ?

---

16 ≥ 10, donc tout à Sud n'est pas le meilleur mode. Si y ≤ 9, tout acheter à Nord : 16 − 2y ≥ −8 est alors vrai. Si y ≥ 9, chaises à Nord et tables à Sud. Pour y = 9, les deux coûtent 1 250 DT.
:::

::: retenir
Une dépense par mode, une inéquation par comparaison, une région par mode gagnant.
:::

## 📈 Rendre un bénéfice maximal

La savonnerie vend tous ses coffrets. Elle gagne 5 DT par coffret A et 6 DT par coffret B. Ses contraintes restent 4x + 3y ≤ 120 et 2x + 5y ≤ 130.
Quelle production rapporte le plus ?

::: definition
Le bénéfice est b = 5x + 6y. La droite Δ_b d'équation 5x + 6y = b réunit toutes les productions qui rapportent b dinars. Quand b varie, ces droites sont **parallèles**.
:::

::: figure La droite Δ_b glisse : b = 90 traverse la région, b = 195 la touche encore, b = 240 la manque
<svg viewBox="0 0 320 230"><title>Droites parallèles 5x + 6y = b et région</title><polygon points="24,206 187.2,206 105.6,98.9 24,66.8" fill="#cfe9df"/><line x1="24" y1="206" x2="296" y2="206" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="206" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,206 289,202.5 289,209.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="78.4" y1="203" x2="78.4" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="132.8" y1="203" x2="132.8" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="132.8" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="187.2" y1="203" x2="187.2" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="187.2" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="241.6" y1="203" x2="241.6" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="241.6" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="21" y1="152.5" x2="27" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="156.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="21" y1="98.9" x2="27" y2="98.9" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="102.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="21" y1="45.4" x2="27" y2="45.4" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="49.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="292" y="199" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polygon points="24,206 187.2,206 105.6,98.9 24,66.8" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linejoin="round"/><line x1="24" y1="125.7" x2="121.9" y2="206" stroke="#b45309" stroke-width="1.8" stroke-dasharray="7 4"/><line x1="24" y1="32" x2="236.2" y2="206" stroke="#b45309" stroke-width="1.8" stroke-dasharray="7 4"/><line x1="63.2" y1="24" x2="285.1" y2="206" stroke="#b45309" stroke-width="1.8" stroke-dasharray="7 4"/><circle cx="105.6" cy="98.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="112.6" y="89.9" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="67.7" y="173" text-anchor="end" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">90</text><text x="211.5" y="181.2" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">195</text><text x="254" y="175" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">240</text></svg>
:::

Le nombre écrit près de chaque droite est sa valeur de b. Plus la droite Δ_b s'éloigne de O, plus le bénéfice est grand.

::: exemple Faire glisser la droite

1. On trace Δ₉₀ avec (18 ; 0) et (0 ; 15). Elle traverse la région : 90 DT est possible, et on peut faire mieux.
2. On la fait glisser parallèlement à elle-même, du côté où b augmente. Δ₂₄₀ ne rencontre plus la région : 240 DT est impossible.
3. Le dernier point rencontré est S, commun aux deux frontières : 4x + 3y = 120 et 2x + 5y = 130 donnent x = 15 et y = 20.
4. Ces nombres sont entiers : le bénéfice maximal est 75 + 120 = 195 DT, pour 15 coffrets A et 20 coffrets B.

:::

::: piege Ne fabriquer que l'objet qui rapporte le plus
**Erreur : « B rapporte 6 DT, donc on ne fait que des B ».** Cela tente car 6 > 5. Mais les bougies limitent à 26 coffrets B, soit 156 DT. C'est moins que 195 DT : il faut regarder aussi ce que chaque coffret consomme.
:::

::: methode Chercher un maximum

1. Écrire les contraintes et représenter la région.
2. Écrire la quantité ax + by à rendre maximale et tracer une droite ax + by = k.
3. La faire glisser du côté où k augmente, jusqu'au dernier point de la région, puis calculer.

Cas limite : si la droite qui glisse est parallèle à une frontière, plusieurs productions peuvent donner le même maximum. Avec 4 DT par coffret A et 3 DT par coffret B, (15 ; 20) et (30 ; 0) rapportent toutes les deux 120 DT.
:::

::: verifie À toi : d'autres bénéfices
Les coffrets A rapportent maintenant 9 DT et les B 3 DT, avec les mêmes stocks. Compare 15 A et 20 B, 30 A et 0 B, 0 A et 26 B.

---

135 + 60 = 195 DT ; 270 DT ; 78 DT. La meilleure des trois est (30 ; 0). Les contraintes n'ont pas changé, mais la droite 9x + 3y = k est plus inclinée : elle quitte la région en un autre point.
:::

::: retenir
Contraintes, région, droites parallèles : le maximum est au dernier point rencontré.
:::

## 🪑 Quand le croisement n'est pas entier

Un menuisier a 34 h et 17 panneaux. Une étagère demande 5 h et 1 panneau, une table basse 2 h et 2 panneaux ; elles rapportent 30 DT et 40 DT.
Les frontières se coupent en un point dont les coordonnées ne sont pas entières : que fabriquer ?

::: propriete
Si x et y comptent des objets, le dernier point **utile** est un couple d'entiers de la région. Quand la droite qui glisse quitte la région au croisement des frontières, ce croisement donne une valeur à ne pas dépasser, mais son arrondi n'est pas toujours le meilleur choix.
:::

::: figure Chaque point plein est une production possible ; T est la meilleure, et le croisement I n'en est pas une
<svg viewBox="0 0 320 250"><title>Couples d&#x27;entiers de la région près du croisement</title><polygon points="24,226 255.2,226 168.5,97.2 24,54.3" fill="#cfe9df"/><line x1="24" y1="226" x2="296" y2="226" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="226" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,226 289,222.5 289,229.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="58" y1="223" x2="58" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="58" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="92" y1="223" x2="92" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="126" y1="223" x2="126" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="126" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="160" y1="223" x2="160" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="194" y1="223" x2="194" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="194" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="228" y1="223" x2="228" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="228" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="262" y1="223" x2="262" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="262" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="21" y1="185.6" x2="27" y2="185.6" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="189.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="21" y1="145.2" x2="27" y2="145.2" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="149.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="21" y1="104.8" x2="27" y2="104.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="108.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="64.4" x2="27" y2="64.4" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="68.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="292" y="219" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="119.2" y1="24" x2="255.2" y2="226" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="54.3" x2="296" y2="135.1" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="39.2" x2="296" y2="160.4" stroke="#b45309" stroke-width="1.8" stroke-dasharray="7 4"/><circle cx="24" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="125" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="104.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="84.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="24" cy="64.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="125" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="104.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="84.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="58" cy="64.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="125" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="104.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="92" cy="84.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="125" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="104.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="84.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="125" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="104.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="165.4" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="145.2" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="228" cy="226" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="228" cy="205.8" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="228" cy="185.6" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="126" cy="84.6" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="131" y="75.6" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><circle cx="168.5" cy="97.2" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><text x="178.5" y="97.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="160" cy="104.8" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="151" y="118.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text></svg>
:::

La droite en tirets réunit les points qui rapportent 370 DT.

::: exemple Le menuisier

1. Contraintes : 5x + 2y ≤ 34 et x + 2y ≤ 17. Les frontières se coupent en I(4,25 ; 6,375) : on ne fabrique pas un quart d'étagère.
2. En I, b = 30x + 40y vaudrait 382,5. Aucune production ne peut donc rapporter plus.
3. Près de I, T(3 ; 7) est sur une frontière et donne 90 + 280 = 370 DT.
4. Tous les bénéfices sont des multiples de 10 : il reste à tester 380, soit 3x + 4y = 38. Les couples d'entiers naturels sont (2 ; 8), (6 ; 5) et (10 ; 2), tous hors de la région.
5. Le maximum est 370 DT, pour 3 étagères et 7 tables basses.

:::

::: piege Arrondir le croisement et s'arrêter là
**Erreur : « I est proche de U(4 ; 6), donc le maximum est 120 + 240 = 360 DT ».** Cela tente car U est réalisable et tout près de I. Mais T rapporte 10 DT de plus : il faut comparer avec les autres couples d'entiers proches des frontières.
:::

::: methode Chercher parmi les entiers

1. Calculer la quantité au croisement : aucun couple de la région ne fait mieux, si la droite qui glisse quitte la région en ce point.
2. Tester les couples d'entiers voisins, en contrôlant **chaque** contrainte.
3. Garder le meilleur, puis vérifier qu'aucune valeur plus grande n'est possible.

Cas limite : s'il y a peu de valeurs de x, on prend pour chacune le plus grand y permis, et on compare.
:::

::: verifie À toi : trois voisins
Les contraintes sont x + 3y ≤ 14 et 3x + y ≤ 14, et le bénéfice est 20x + 30y, en DT. Les frontières se coupent en (3,5 ; 3,5). Compare (3 ; 3), (2 ; 4) et (4 ; 3).

---

(3 ; 3) : 12 ≤ 14 deux fois, et 60 + 90 = 150 DT. (2 ; 4) : 14 ≤ 14 et 10 ≤ 14, et 40 + 120 = 160 DT. (4 ; 3) rapporterait 170 DT, mais 3 × 4 + 3 = 15 dépasse 14 : impossible. Le meilleur des trois est (2 ; 4).
:::

::: retenir
Croisement non entier : chercher le meilleur couple d'entiers de la région, sans se fier à l'arrondi.
:::

## 📉 Rendre un coût minimal, ou une chute minimale

Une cantine a besoin d'au moins 22 kg de riz et 18 kg de lentilles. Le lot Nord contient 5 kg de riz et 3 kg de lentilles, pour 45 DT. Le lot Sud contient 2 kg de riz et 3 kg de lentilles, pour 35 DT. Il reste 5 lots Nord et 4 lots Sud.
Quelle commande coûte le moins ?

::: figure Les huit commandes possibles, et la droite des commandes à 250 DT
<svg viewBox="0 0 320 250"><title>Commandes possibles et droite de dépense 250 DT</title><polygon points="119.2,125 137.3,158.7 194,200.8 194,125" fill="#cfe9df"/><line x1="24" y1="226" x2="296" y2="226" stroke="#0f172a" stroke-width="1.6"/><line x1="24" y1="226" x2="24" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,226 289,222.5 289,229.5" fill="#0f172a"/><polygon points="24,24 20.5,31 27.5,31" fill="#0f172a"/><line x1="58" y1="223" x2="58" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="58" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="92" y1="223" x2="92" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="126" y1="223" x2="126" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="126" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="160" y1="223" x2="160" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="194" y1="223" x2="194" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="194" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="228" y1="223" x2="228" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="228" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="262" y1="223" x2="262" y2="229" stroke="#0f172a" stroke-width="1.3"/><text x="262" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="21" y1="200.8" x2="27" y2="200.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="204.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="21" y1="175.5" x2="27" y2="175.5" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="179.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="21" y1="150.2" x2="27" y2="150.2" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="154.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="21" y1="125" x2="27" y2="125" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="129" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="21" y1="99.8" x2="27" y2="99.8" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="103.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="21" y1="74.5" x2="27" y2="74.5" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="78.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="21" y1="49.2" x2="27" y2="49.2" stroke="#0f172a" stroke-width="1.3"/><text x="18" y="53.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><text x="292" y="219" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="32" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="64.8" y1="24" x2="173.6" y2="226" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="74.5" x2="228" y2="226" stroke="#0f6e56" stroke-width="2.2"/><line x1="24" y1="45.6" x2="212.9" y2="226" stroke="#b45309" stroke-width="1.8" stroke-dasharray="7 4"/><line x1="194" y1="226" x2="194" y2="24" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="24" y1="125" x2="296" y2="125" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="126" cy="125" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="175.5" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="150.2" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="125" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="200.8" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="175.5" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="150.2" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="125" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="160" cy="175.5" r="4" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="169" y="173.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text></svg>
:::

x est le nombre de lots Nord, y celui de lots Sud. Les pointillés marquent les stocks : x ≤ 5 et y ≤ 4.

::: exemple La commande de la cantine

1. Riz : 5x + 2y ≥ 22. Lentilles : 3x + 3y ≥ 18, soit x + y ≥ 6. Stocks : x ≤ 5 et y ≤ 4.
2. On dénombre les couples d'entiers : (3 ; 4), puis (4 ; 2), (4 ; 3), (4 ; 4), puis (5 ; 1), (5 ; 2), (5 ; 3), (5 ; 4). Il y a huit commandes possibles.
3. Le coût est d = 45x + 35y. On fait glisser la droite **vers O**, car on veut diminuer d.
4. Le dernier couple d'entiers rencontré est K(4 ; 2) : 180 + 70 = 250 DT. Les voisins (5 ; 1) et (3 ; 4) coûtent 260 DT et 275 DT.

:::

::: piege Arrondir vers le bas quand il faut « au moins »
**Erreur : les frontières se coupent près de (3,3 ; 2,7), donc « 3 Nord et 3 Sud, pour 240 DT ».** Cela tente car c'est l'arrondi, et c'est moins cher. Mais 15 + 6 = 21 kg de riz : il en manque 1 kg. Après un arrondi, on contrôle toujours les contraintes.
:::

Autre minimum : on coupe dans une barre de 10 m des morceaux de 2,1 m et de 1,2 m. Comment jeter le moins possible ?

::: exemple La plus petite chute

1. Avec x grands morceaux et y petits : 2,1x + 1,2y ≤ 10. La **chute** est 10 − 2,1x − 1,2y.
2. Le plus petit écart est près de la droite 2,1x + 1,2y = 10. Pour chaque x, on prend le plus grand y possible.
3. On obtient (0 ; 8), (1 ; 6), (2 ; 4), (3 ; 3), (4 ; 1). Les chutes sont, dans l'ordre, 0,4 m, 0,7 m, 1 m, 0,1 m et 0,4 m.
4. La chute minimale est 0,1 m, avec 3 grands morceaux et 3 petits.

:::

::: methode Chercher un minimum

1. Mêmes étapes que pour un maximum, mais la droite glisse du côté où la quantité **diminue**.
2. Ne pas oublier les quantités disponibles : elles ajoutent des contraintes.

Cas limite : si peu de couples d'entiers conviennent, on peut les dénombrer tous et comparer.
:::

::: verifie À toi : une autre livraison
Pour la même cantine, les lots Nord passent à 60 DT et les lots Sud à 20 DT. Compare les commandes (3 ; 4), (4 ; 2) et (5 ; 1).

---

180 + 80 = 260 DT ; 240 + 40 = 280 DT ; 300 + 20 = 320 DT. La moins chère est maintenant (3 ; 4). Les commandes possibles sont les mêmes ; seule l'inclinaison de la droite de coût a changé.
:::

::: retenir
Pour un minimum, la droite glisse dans l'autre sens ; un arrondi se contrôle dans chaque contrainte.
:::

> 🏆 La carte est complète : tu sais tracer les frontières, lire les territoires et trouver le point qui rapporte le plus ou qui coûte le moins.
