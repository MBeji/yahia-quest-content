# 💧 Ionisation propre de l'eau pure — les ions cachés de l'eau

> 💡 «Même sans rien y dissoudre, l'eau n'est jamais tout à fait seule : quelques-unes de ses molécules se partagent un proton, et toute la chimie des acides et des bases repose sur ce partage.»

L'étiquette d'une bouteille d'eau minérale annonce du calcium, du magnésium, des hydrogénocarbonates : ce sont des ions, apportés par les sels dissous. Mais l'eau pure, sans aucun sel, contient-elle aussi des ions ? Sept notions répondent : la conductibilité de l'eau pure, son ionisation propre, l'équilibre dynamique qui la limite, le produit [H₃O⁺]·[OH⁻], le calcul d'une molarité à partir de l'autre, le caractère neutre, acide ou basique d'une solution, et l'exploitation d'une mesure. On suppose acquis l'électrolyte et sa solution, les électrolytes forts et faibles (chapitre 06), l'ion hydronium H₃O⁺ des solutions d'acide, qui fait virer le bleu de bromothymol (BBT) du vert au jaune, et l'ion hydroxyde OH⁻ des solutions de base, qui le fait virer au bleu (chapitres 09 et 10), ainsi que la précipitation de l'hydroxyde de fer (III) (chapitre 08) et les relations n = m / M et C = n / V.

## 🔌 L'eau pure conduit-elle le courant ?

On remplit un électrolyseur d'eau fraîchement distillée et on le place en série avec un générateur de tension continue G, un interrupteur K et un ampèremètre A. On ferme le circuit : il faut passer au plus petit calibre de l'ampèremètre pour détecter un courant, d'intensité voisine de 0,2 mA.
Un courant, même très faible, traverse donc l'eau pure : qu'est-ce qui le transporte ?

::: definition
**Conductibilité de l'eau pure** — L'eau pure conduit très faiblement le courant électrique : elle contient des porteurs de charges, des ions positifs **hydronium H₃O⁺** et des ions négatifs **hydroxyde OH⁻**, en très faible quantité.
:::

::: figure Le montage : générateur G, interrupteur K fermé, ampèremètre A et électrolyseur rempli d'eau pure, en série ; le courant doit traverser l'eau entre les deux électrodes
<svg viewBox="0 0 340 255"><title>Électrolyseur contenant de l'eau pure, en série avec un générateur, un interrupteur et un ampèremètre</title>
<path d="M140 145 V95 H40 V40 H300 V95 H200 V145" stroke="#0f172a" stroke-width="2" fill="none"/>
<rect x="111" y="170" width="118" height="61" fill="#e0f2fe" stroke="none"/>
<path d="M110 150 V225 Q110 232 117 232 H223 Q230 232 230 225 V150" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="135" y="140" width="10" height="80" fill="#475569"/>
<rect x="195" y="140" width="10" height="80" fill="#475569"/>
<rect x="26" y="52" width="28" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="155" cy="40" r="3.5" fill="#0f172a"/><circle cx="187" cy="40" r="3.5" fill="#0f172a"/>
<circle cx="300" cy="67" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="40" y="72">G</text><text x="171" y="28">K</text><text x="300" y="72">A</text><text x="170" y="249">eau pure</text>
</g>
</svg>
:::

Sur la figure, rien d'autre que l'eau ne relie les deux électrodes : c'est donc elle, et elle seule, qui laisse passer le courant détecté par l'ampèremètre A.

::: exemple Interpréter l'expérience pas à pas
Observation : avec de l'eau fraîchement distillée, l'ampèremètre détecte, sur son plus petit calibre, un courant d'intensité voisine de 0,2 mA.

1. Un courant traverse le liquide : il y a donc des porteurs de charges qui se déplacent entre les électrodes. Dans une solution, ce sont des ions, positifs et négatifs.
2. L'intensité est très faible, bien plus faible qu'avec une solution électrolytique dans le même montage : ces ions sont donc très peu nombreux.
3. L'eau pure ne contient aucun soluté : ces ions ne peuvent venir que des molécules d'eau elles-mêmes. Ce sont les ions H₃O⁺ et OH⁻.

:::

::: piege
**Erreur : conclure que l'eau pure est isolante, parce que l'aiguille ne dévie pas sur un grand calibre ou qu'une lampe ne s'allume pas.** La conclusion tente, car l'eau pure conduit si peu qu'aucun effet n'est visible sans un appareil sensible. Mais sur le plus petit calibre, l'ampèremètre détecte bien un courant : l'eau pure conduit très faiblement, elle n'est pas isolante.
:::

::: propriete
**L'eau pure, conducteur très faible.** L'eau pure conduit beaucoup moins bien qu'une solution électrolytique, mais sa conductibilité n'est pas nulle : elle contient des ions H₃O⁺ et OH⁻ en très faible quantité.
Cas limite : la valeur 0,2 mA est une donnée de cette expérience, avec ce montage et cette eau fraîchement distillée ; une eau encore plus pure conduirait encore moins. Ce n'est pas une constante de l'eau.
:::

::: verifie À toi : un élève pressé
Un élève règle l'ampèremètre sur son plus grand calibre, ne voit pas l'aiguille bouger et conclut : « l'eau distillée ne conduit pas le courant, elle ne contient aucun ion ». Que lui réponds-tu ?

---

Sur un grand calibre, un courant très faible ne fait pas dévier l'aiguille. Il faut passer au plus petit calibre : on y détecte un courant d'environ 0,2 mA. L'eau distillée conduit donc très faiblement : elle contient des ions H₃O⁺ et OH⁻, en très faible quantité.
:::

::: retenir
L'eau pure conduit très faiblement le courant électrique : elle contient des ions H₃O⁺ et OH⁻ en très faible quantité.
:::

## ⚗️ L'ionisation propre de l'eau

Dans une eau minérale, les ions proviennent des sels dissous, et dans une solution d'acide chlorhydrique, les ions H₃O⁺ proviennent du chlorure d'hydrogène qui cède un proton H⁺ à l'eau. L'eau pure, elle, ne contient ni sel ni acide.
D'où viennent alors ses ions H₃O⁺ et OH⁻ ?

::: definition
**Ionisation propre de l'eau** — Au cours des chocs entre molécules, une molécule d'eau cède un proton H⁺ à une autre molécule d'eau : il se forme un ion hydroxyde OH⁻ et un ion hydronium H₃O⁺.
:::

$$ H₂O + H₂O → H₃O⁺ + OH⁻ $$

::: figure La molécule d'eau de gauche cède le proton H⁺ (en jaune) à celle de droite : la première devient l'ion OH⁻, la seconde l'ion H₃O⁺
<svg viewBox="0 0 340 185"><title>Une molécule d'eau cède un proton H⁺ à une autre molécule d'eau, ce qui forme un ion hydroxyde et un ion hydronium</title>
<g stroke="#0f172a" stroke-width="2"><path d="M55 95 L28 122"/><path d="M55 95 L88 80"/><path d="M140 105 L118 135"/><path d="M140 105 L165 133"/><path d="M255 95 V130"/><path d="M305 95 L283 120"/><path d="M305 95 L327 120"/><path d="M305 95 V65"/></g>
<circle cx="55" cy="95" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="28" cy="122" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="88" cy="80" r="9" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="140" cy="105" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="118" cy="135" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="165" cy="133" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<path d="M95 70 Q118 50 133 84" stroke="#0f6e56" stroke-width="2.5" fill="none"/>
<polygon points="135,92 128,80 139,79" fill="#0f6e56"/>
<path d="M180 105 H212" stroke="#0f172a" stroke-width="2.5" fill="none"/>
<polygon points="222,105 210,98 210,112" fill="#0f172a"/>
<circle cx="255" cy="95" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="255" cy="130" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="305" cy="95" r="15" fill="#fca5a5" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="283" cy="120" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="327" cy="120" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<circle cx="305" cy="65" r="9" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>
<g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="55" y="170">H₂O</text><text x="97" y="170">+</text><text x="140" y="170">H₂O</text><text x="255" y="170">OH⁻</text><text x="280" y="170">+</text><text x="308" y="170">H₃O⁺</text><text x="112" y="44">H⁺</text>
</g>
</svg>
:::

Sur la figure, le proton jaune quitte la molécule de gauche, qui garde un seul atome H et devient OH⁻, et se fixe sur celle de droite, qui en compte alors trois et devient H₃O⁺ : c'est exactement ce qu'écrit l'équation.

::: exemple Lire l'équation d'ionisation propre
Équation : H₂O + H₂O → H₃O⁺ + OH⁻.

1. Conservation des atomes : à gauche 4 atomes H et 2 atomes O ; à droite 3 + 1 = 4 atomes H et 1 + 1 = 2 atomes O ✓.
2. Conservation des charges : 0 à gauche ; +1 − 1 = 0 à droite ✓. Le proton cédé n'est jamais libre : il passe directement d'une molécule d'eau à l'autre.
3. La molécule qui cède H⁺ se comporte comme le chlorure d'hydrogène face à l'eau : elle joue le rôle d'**acide**. Celle qui le reçoit et forme H₃O⁺ joue le rôle de **base**.
4. Chaque ionisation forme un ion H₃O⁺ et un ion OH⁻ : l'eau pure contient autant d'ions H₃O⁺ que d'ions OH⁻.

:::

::: piege
**Erreur : attribuer les ions de l'eau pure à des sels dissous, comme dans une eau minérale.** L'idée tente, car les ions qu'on a rencontrés jusqu'ici venaient tous d'un soluté. Mais l'eau pure n'en contient aucun : ses ions H₃O⁺ et OH⁻ naissent de ses propres molécules, par l'ionisation propre de l'eau.
:::

::: propriete
**L'eau, un amphotère acide-base.** Dans son ionisation propre, l'eau joue à la fois le rôle d'acide (la molécule qui cède H⁺) et le rôle de base (celle qui le capte) : on dit que c'est un **amphotère** acide-base, ou un **ampholyte**.
Cas limite : l'eau pure contient des ions, mais elle est électriquement neutre, car chaque ionisation crée une charge positive (H₃O⁺) et une charge négative (OH⁻).
:::

::: verifie À toi : la neutralité électrique
L'eau pure contient des ions. Explique pourquoi elle reste pourtant électriquement neutre.

---

Ses ions viennent tous de l'ionisation propre H₂O + H₂O → H₃O⁺ + OH⁻, qui forme à chaque fois un ion H₃O⁺, de charge +1, et un ion OH⁻, de charge −1. Il y a donc autant de charges positives que de charges négatives : l'eau pure est électriquement neutre.
:::

::: retenir
Une molécule d'eau cède un proton H⁺ à une autre : H₂O + H₂O → H₃O⁺ + OH⁻ ; l'eau, à la fois acide et base, est un amphotère (ampholyte).
:::

## ⇄ Un équilibre dynamique

Si chaque choc entre deux molécules d'eau formait des ions sans retour, l'eau pure finirait par contenir autant d'ions qu'une solution électrolytique, et elle conduirait bien le courant. Or l'expérience montre qu'elle conduit à peine.
Qu'est-ce qui empêche l'ionisation de l'eau d'aller loin ?

::: definition
**Équilibre chimique** — L'ionisation de l'eau et sa réaction inverse, H₃O⁺ + OH⁻ → H₂O + H₂O, se déroulent simultanément : on les représente par une seule équation écrite avec une double flèche. Quand les concentrations des ions H₃O⁺ et OH⁻ deviennent constantes, on dit qu'un **équilibre chimique** est atteint.
:::

$$ H₂O + H₂O ⇄ H₃O⁺ + OH⁻ $$

| Échelle | Ce qui se passe à l'équilibre |
| ------- | ----------------------------- |
| macroscopique (ce qu'on mesure) | les concentrations de H₃O⁺ et de OH⁻ restent constantes : aucune transformation n'est observée |
| microscopique (les molécules et les ions) | la réaction directe et la réaction inverse continuent, avec la même rapidité |

Dans l'équation, la flèche du haut de ⇄ est la réaction directe, qui forme les ions, et la flèche du bas la réaction inverse, qui les détruit ; le tableau dit ce que produit, à chaque échelle, leur compensation exacte.

::: exemple Pourquoi l'eau pure reste pauvre en ions
Situation : on suit, par la pensée, les ions qui se forment dans l'eau pure.

1. La réaction directe H₂O + H₂O → H₃O⁺ + OH⁻ forme des ions H₃O⁺ et OH⁻.
2. Dès qu'un ion H₃O⁺ rencontre un ion OH⁻, ils peuvent réagir et redonner deux molécules d'eau : c'est la réaction inverse, la même qui fait repasser le BBT du bleu au vert quand on ajoute un acide à une base.
3. Très vite, les ions disparaissent aussi vite qu'ils se forment : leurs concentrations deviennent constantes, et très faibles. L'ionisation de l'eau est donc partielle, très limitée par la réaction inverse.
4. À l'échelle microscopique, rien ne s'est arrêté : à chaque instant, autant de molécules s'ionisent que d'ions se recombinent. L'équilibre est **dynamique**.

:::

::: piege
**Erreur : croire qu'à l'équilibre les réactions s'arrêtent.** On le croit parce que, à l'œil et à la mesure, plus rien ne change. Mais la constance des concentrations vient de deux réactions qui continuent avec la même rapidité : l'une forme les ions que l'autre détruit. L'équilibre est dynamique, pas immobile.
:::

::: propriete
**Ionisation de l'eau, équilibre dynamique.** L'ionisation propre de l'eau et sa réaction inverse aboutissent à un équilibre chimique : à l'échelle macroscopique, les concentrations de H₃O⁺ et de OH⁻ sont constantes ; à l'échelle microscopique, les deux réactions continuent avec la même rapidité.
Cas limite : la double flèche ne signifie pas une réaction « totale dans les deux sens ». L'ionisation de l'eau est partielle : les ions restent très peu nombreux devant les molécules d'eau.
:::

::: verifie À toi : totale ou partielle ?
La réaction d'ionisation propre de l'eau est-elle totale ou partielle ? Justifie ta réponse à partir de la conductibilité de l'eau pure.

---

Elle est partielle. Si elle était totale, l'eau serait formée surtout d'ions et conduirait bien le courant ; or l'eau pure conduit très faiblement. L'ionisation est donc très limitée par la réaction inverse, et l'on écrit H₂O + H₂O ⇄ H₃O⁺ + OH⁻.
:::

::: retenir
L'ionisation de l'eau et sa réaction inverse aboutissent à un équilibre dynamique, noté H₂O + H₂O ⇄ H₃O⁺ + OH⁻ : concentrations constantes, réactions qui continuent à la même rapidité.
:::

## ✖️ Le produit [H₃O⁺]·[OH⁻] à 25 °C

On sait maintenant que l'eau pure contient autant d'ions H₃O⁺ que d'ions OH⁻, en très faible quantité. Des mesures précises, faites à 25 °C, permettent d'aller plus loin.
Quelle relation relie [H₃O⁺] et [OH⁻] à l'équilibre, et combien d'ions un litre d'eau pure contient-il ?

::: propriete
**Produit des molarités à 25 °C** — À 25 °C, les mesures montrent qu'à l'équilibre le produit des molarités des ions H₃O⁺ et OH⁻ vaut 10⁻¹⁴.

$$ [H₃O⁺]·[OH⁻] = 10⁻¹⁴ $$

:::

Comme l'ionisation de l'eau pure donne autant d'ions H₃O⁺ que d'ions OH⁻, chacune des deux molarités vaut, dans l'eau pure à 25 °C :

$$ [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ $$

| Dans 1 L d'eau pure à 25 °C | Quantité de matière |
| --------------------------- | ------------------- |
| ions H₃O⁺ | 10⁻⁷ mol |
| ions OH⁻ | 10⁻⁷ mol |
| molécules H₂O | environ 55,6 mol |

Le tableau met côte à côte ce que dit la formule, 10⁻⁷ mol de chaque ion, et ce que contient réellement le litre : des molécules d'eau en très grande quantité.

::: exemple Les ions sont-ils nombreux devant les molécules d'eau ?
Données : un litre d'eau a une masse de 1 000 g ; M(H₂O) = 18 g·mol⁻¹.

1. Vérification de la formule : 10⁻⁷ × 10⁻⁷ = 10⁻⁷⁻⁷ = 10⁻¹⁴ ✓, car on additionne les exposants dans un produit.
2. Quantité de molécules d'eau dans 1 L : n = m / M = 1 000 / 18 ≈ 55,6 mol.
3. Quantité d'ions H₃O⁺ dans 1 L : n = [H₃O⁺] × V = 10⁻⁷ × 1 = 10⁻⁷ mol.
4. Rapport : 55,6 / 10⁻⁷ ≈ 5,6·10⁸. Il y a environ un ion H₃O⁺ pour 556 millions de molécules d'eau : les ions sont extrêmement peu nombreux.

:::

::: piege
**Erreur : dire que l'eau pure contient 10⁻¹⁴ mol·L⁻¹ d'ions H₃O⁺.** Le nombre 10⁻¹⁴ est le premier qu'on retient, et on l'attribue à un ion. Mais 10⁻¹⁴ est la valeur du **produit** des deux molarités ; chacune vaut 10⁻⁷ mol·L⁻¹, et 10⁻⁷ × 10⁻⁷ redonne bien 10⁻¹⁴.
:::

::: propriete
**Un produit constant à température donnée.** À une température donnée, le produit [H₃O⁺]·[OH⁻] est constant ; il vaut 10⁻¹⁴ à 25 °C.
Cas limite : à une autre température, ce produit prend une autre valeur. Les valeurs 10⁻¹⁴ et 10⁻⁷ mol·L⁻¹ sont donc celles de 25 °C ; à toute température, l'eau pure garde en revanche [H₃O⁺] = [OH⁻], puisque son ionisation forme autant de chaque ion.
:::

::: verifie À toi : vrai ou faux ?
« Dans l'eau pure, on a toujours [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹. » Cette phrase est-elle vraie ou fausse ?

---

Fausse, à cause du mot « toujours ». L'égalité [H₃O⁺] = [OH⁻] est vraie à toute température, car l'ionisation forme autant de chaque ion ; mais la valeur 10⁻⁷ mol·L⁻¹ n'est valable qu'à 25 °C, où le produit vaut 10⁻¹⁴.
:::

::: retenir
À 25 °C, [H₃O⁺]·[OH⁻] = 10⁻¹⁴ ; dans l'eau pure, [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ ; le produit change avec la température.
:::

## 🧮 Dans toute solution aqueuse : calculer une molarité à partir de l'autre

Une solution de soude contient beaucoup d'ions OH⁻, apportés par la base. Mais elle est faite d'eau, et l'eau continue de s'ioniser.
Les ions H₃O⁺ de l'eau y sont-ils encore présents, et leur molarité reste-t-elle égale à 10⁻⁷ mol·L⁻¹ ?

::: propriete
**Les ions de l'eau dans toute solution aqueuse** — Toute solution aqueuse contient, en plus des ions apportés par l'électrolyte dissous, des ions H₃O⁺ et OH⁻ issus de l'ionisation propre de l'eau. L'ionisation propre et son inverse y aboutissent à un équilibre dynamique où, à 25 °C, on a encore [H₃O⁺]·[OH⁻] = 10⁻¹⁴.
:::

| Solution à 25 °C | Ce qui se passe | Conséquence |
| ---------------- | --------------- | ----------- |
| eau pure | autant de H₃O⁺ que de OH⁻ | [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ |
| solution d'acide | l'acide apporte des ions H₃O⁺ | [H₃O⁺] > 10⁻⁷ mol·L⁻¹, donc [OH⁻] < 10⁻⁷ mol·L⁻¹ |
| solution de base | la base apporte des ions OH⁻ | [OH⁻] > 10⁻⁷ mol·L⁻¹, donc [H₃O⁺] < 10⁻⁷ mol·L⁻¹ |

Dans chaque ligne du tableau, le produit des deux molarités reste 10⁻¹⁴ : si l'une augmente, l'autre diminue dans le même rapport.

::: exemple Une solution de [OH⁻] = 10⁻³ mol·L⁻¹ à 25 °C
Question : quelle est la molarité des ions H₃O⁺ dans cette solution ?

1. Toute solution aqueuse vérifie, à 25 °C, [H₃O⁺]·[OH⁻] = 10⁻¹⁴ : c'est la seule relation qui relie les deux molarités.
2. On isole l'inconnue : [H₃O⁺] = 10⁻¹⁴ / [OH⁻] = 10⁻¹⁴ / 10⁻³.
3. Dans un quotient, on soustrait les exposants : −14 − (−3) = −11, d'où [H₃O⁺] = **10⁻¹¹ mol·L⁻¹**.
4. Vérification : 10⁻¹¹ × 10⁻³ = 10⁻¹⁴ ✓. La base a fait monter [OH⁻] de 10⁻⁷ à 10⁻³, et [H₃O⁺] est descendue de 10⁻⁷ à 10⁻¹¹.

:::

::: piege
**Erreur : croire que [H₃O⁺] et [OH⁻] gardent la valeur 10⁻⁷ mol·L⁻¹ dans une solution d'acide ou de base.** On retient 10⁻⁷ mol·L⁻¹ comme « la molarité des ions de l'eau ». Mais seule la valeur du produit est imposée : dans la solution ci-dessus, [OH⁻] = 10⁻³ mol·L⁻¹, et [H₃O⁺] tombe à 10⁻¹¹ mol·L⁻¹ pour que le produit reste 10⁻¹⁴.
:::

::: methode
**Calculer une molarité à partir de l'autre, à 25 °C.**

1. Repérer la molarité connue, [H₃O⁺] ou [OH⁻].
2. Écrire [inconnue] = 10⁻¹⁴ / [connue].
3. Diviser le nombre placé devant la puissance de dix, puis soustraire les exposants.
4. Vérifier que le produit des deux molarités redonne 10⁻¹⁴.

Cas limite : si la molarité connue n'est pas une puissance de dix exacte, on divise aussi le nombre placé devant. Pour [OH⁻] = 2·10⁻³ mol·L⁻¹ : [H₃O⁺] = 10⁻¹⁴ / (2·10⁻³) = 0,5·10⁻¹¹ = 5·10⁻¹² mol·L⁻¹, et 5·10⁻¹² × 2·10⁻³ = 10·10⁻¹⁵ = 10⁻¹⁴ ✓.
:::

::: verifie À toi : dans l'autre sens
À 25 °C, une solution a [H₃O⁺] = 10⁻⁴ mol·L⁻¹. Calcule [OH⁻].

---

On isole [OH⁻] = 10⁻¹⁴ / [H₃O⁺] = 10⁻¹⁴ / 10⁻⁴. On soustrait les exposants : −14 − (−4) = −10, donc [OH⁻] = 10⁻¹⁰ mol·L⁻¹. Vérification : 10⁻⁴ × 10⁻¹⁰ = 10⁻¹⁴ ✓.
:::

::: retenir
Dans toute solution aqueuse à 25 °C, [H₃O⁺]·[OH⁻] = 10⁻¹⁴ : connaissant l'une des molarités, on calcule l'autre par [inconnue] = 10⁻¹⁴ / [connue].
:::

## 🎨 Acide, basique ou neutre : comparer [H₃O⁺] et [OH⁻]

Trois flacons sont préparés à 25 °C : dans (S₁), [OH⁻] = 10⁻⁴ mol·L⁻¹ ; dans (S₂), [H₃O⁺] = 10⁻⁵ mol·L⁻¹ ; dans (S₃), [H₃O⁺] = [OH⁻]. On dispose de BBT.
Comment savoir, à partir de ces molarités, si chaque solution est acide, basique ou neutre, et quelle teinte prendra le BBT ?

::: definition
**Solution neutre, acide, basique** — Toute solution aqueuse contient des ions H₃O⁺ et OH⁻ en proportions variables. Si [H₃O⁺] = [OH⁻], la solution est **neutre** ; si [H₃O⁺] > [OH⁻], elle est **acide** ; si [H₃O⁺] < [OH⁻], elle est **basique**.
:::

::: figure À 25 °C, les deux échelles se lisent ensemble : à chaque [H₃O⁺] du haut correspond, juste en dessous, la [OH⁻] qui donne un produit égal à 10⁻¹⁴ ; à gauche de 10⁻⁷ la solution est basique, à droite elle est acide
<svg viewBox="0 0 340 175"><title>Échelles de [H₃O⁺] et de [OH⁻] à 25 °C, avec les domaines basique, neutre et acide</title>
<rect x="30" y="62" width="140" height="56" fill="#dbeafe" stroke="none"/>
<rect x="170" y="62" width="140" height="56" fill="#fef3c7" stroke="none"/>
<path d="M22 60 H318" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="328,60 316,54 316,66" fill="#0f172a"/>
<path d="M18 120 H314" stroke="#0f172a" stroke-width="2" fill="none"/>
<polygon points="8,120 20,114 20,126" fill="#0f172a"/>
<g stroke="#0f172a" stroke-width="2"><path d="M30 54 V66"/><path d="M110 54 V66"/><path d="M230 54 V66"/><path d="M310 54 V66"/><path d="M30 114 V126"/><path d="M110 114 V126"/><path d="M230 114 V126"/><path d="M310 114 V126"/></g>
<path d="M170 48 V132" stroke="#0f6e56" stroke-width="2.5" stroke-dasharray="5 4" fill="none"/>
<g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="30" y="44">10⁻¹⁴</text><text x="110" y="44">10⁻¹⁰</text><text x="170" y="44">10⁻⁷</text><text x="230" y="44">10⁻⁴</text><text x="310" y="44">1</text>
<text x="30" y="146">1</text><text x="110" y="146">10⁻⁴</text><text x="170" y="146">10⁻⁷</text><text x="230" y="146">10⁻¹⁰</text><text x="310" y="146">10⁻¹⁴</text>
<text x="90" y="95">basique</text><text x="250" y="95">acide</text>
</g>
<g font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="6" y="18">[H₃O⁺] en mol·L⁻¹</text><text x="6" y="168">[OH⁻] en mol·L⁻¹</text><text x="178" y="95">neutre</text>
</g>
</svg>
:::

Sur la figure, quand on se déplace vers la droite, [H₃O⁺] augmente sur l'échelle du haut et [OH⁻] diminue sur celle du bas : la ligne pointillée de 10⁻⁷ mol·L⁻¹ est le seul endroit où les deux sont égales.

::: exemple Les trois flacons
Données : à 25 °C, [H₃O⁺]·[OH⁻] = 10⁻¹⁴ ; le BBT est jaune en milieu acide, vert en milieu neutre, bleu en milieu basique.

1. (S₁) : [H₃O⁺] = 10⁻¹⁴ / 10⁻⁴ = 10⁻¹⁰ mol·L⁻¹. Or 10⁻¹⁰ < 10⁻⁴, car −10 < −4 : [H₃O⁺] < [OH⁻], la solution est basique et le BBT y prend la teinte bleue.
2. (S₂) : [OH⁻] = 10⁻¹⁴ / 10⁻⁵ = 10⁻⁹ mol·L⁻¹. Or 10⁻⁵ > 10⁻⁹ : [H₃O⁺] > [OH⁻], la solution est acide et le BBT y prend la teinte jaune.
3. (S₃) : [H₃O⁺] = [OH⁻] et leur produit vaut 10⁻¹⁴, donc chacune vaut 10⁻⁷ mol·L⁻¹ : la solution est neutre et le BBT reste vert.

:::

::: piege
**Erreur : comparer deux puissances de dix négatives à l'envers, et juger 10⁻⁴ plus petit que 10⁻⁷ parce que 4 est plus petit que 7.** Le réflexe vient de la comparaison des nombres entiers. Mais 10⁻⁴ = 0,0001 et 10⁻⁷ = 0,0000001 : 10⁻⁴ est mille fois plus grand. Entre deux puissances de dix, la plus grande est celle dont l'exposant est le moins négatif.
:::

::: propriete
**À 25 °C, la comparaison à 10⁻⁷ mol·L⁻¹.** Une solution est acide si [H₃O⁺] > 10⁻⁷ mol·L⁻¹ > [OH⁻] ; neutre si [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹ ; basique si [H₃O⁺] < 10⁻⁷ mol·L⁻¹ < [OH⁻].
Cas limite : la comparaison à 10⁻⁷ mol·L⁻¹ ne vaut qu'à 25 °C ; à une autre température, seule la comparaison de [H₃O⁺] et de [OH⁻] décide.
:::

::: verifie À toi : une molarité trompeuse
À 25 °C, une solution a [H₃O⁺] = 10⁻⁸ mol·L⁻¹. Est-elle acide, basique ou neutre ?

---

[OH⁻] = 10⁻¹⁴ / 10⁻⁸ = 10⁻⁶ mol·L⁻¹. Comme −8 < −6, 10⁻⁸ < 10⁻⁶ : [H₃O⁺] < [OH⁻], et [H₃O⁺] < 10⁻⁷ mol·L⁻¹. La solution est basique, même si l'on ne connaissait au départ que sa molarité en ions H₃O⁺.
:::

::: retenir
Neutre si [H₃O⁺] = [OH⁻], acide si [H₃O⁺] > [OH⁻], basique si [H₃O⁺] < [OH⁻] ; à 25 °C, on compare aussi à 10⁻⁷ mol·L⁻¹.
:::

## 🔬 Exploiter une mesure : les ions d'une solution d'acide ou de base

Une solution d'iodure d'hydrogène HI de concentration C = 10⁻² mol·L⁻¹, à 25 °C, contient des ions I⁻, H₃O⁺ et OH⁻. Une mesure donne [H₃O⁺] = 10⁻² mol·L⁻¹.
D'où vient chacun de ces ions, et que nous apprend cette mesure sur l'ionisation de HI dans l'eau ?

::: definition
**Origine des ions d'une solution d'acide** — Les ions I⁻ et presque tous les ions H₃O⁺ proviennent de l'ionisation de l'acide dans l'eau, HI + H₂O → H₃O⁺ + I⁻. Les ions OH⁻, et les ions H₃O⁺ qui les accompagnent, proviennent de l'ionisation propre de l'eau.
:::

| Espèce dans la solution de HI | Origine | Molarité à 25 °C |
| ----------------------------- | ------- | ---------------- |
| H₃O⁺ | ionisation de HI (et, très peu, de l'eau) | 10⁻² mol·L⁻¹ (mesurée) |
| I⁻ | ionisation de HI | à déterminer |
| OH⁻ | ionisation propre de l'eau | à déterminer |
| H₂O | le solvant | très grande quantité |

Le tableau relie chaque ion à la réaction qui le forme : c'est ce lien qui permet de passer de la molarité mesurée aux deux molarités inconnues.

::: exemple La solution d'iodure d'hydrogène
Données : C = 10⁻² mol·L⁻¹ ; [H₃O⁺] mesurée = 10⁻² mol·L⁻¹ ; à 25 °C, [H₃O⁺]·[OH⁻] = 10⁻¹⁴.

1. [OH⁻] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol·L⁻¹.
2. [H₃O⁺] = 10⁻² mol·L⁻¹ > [OH⁻] = 10⁻¹² mol·L⁻¹ : la solution est acide.
3. [H₃O⁺] = C : chaque molécule HI dissoute a cédé un proton à l'eau (l'eau n'en apporte qu'une quantité négligeable). L'ionisation de HI est totale : HI est un électrolyte fort.
4. L'équation HI + H₂O → H₃O⁺ + I⁻ forme autant d'ions I⁻ que d'ions H₃O⁺ : [I⁻] = 10⁻² mol·L⁻¹.

:::

::: piege
**Erreur : oublier les ions OH⁻ dans une solution d'acide, ou les ions H₃O⁺ dans une solution de base.** On pense que l'acide « chasse » tous les ions OH⁻. Mais la solution reste faite d'eau, qui continue de s'ioniser : ici [OH⁻] = 10⁻¹² mol·L⁻¹, très petite mais non nulle. Toute solution aqueuse contient à la fois des ions H₃O⁺ et des ions OH⁻.
:::

::: methode
**Reconnaître une ionisation totale à partir d'une mesure, à 25 °C.**

1. Pour un acide, comparer la molarité [H₃O⁺] mesurée à la concentration C ; pour une base, calculer d'abord [OH⁻] = 10⁻¹⁴ / [H₃O⁺] et la comparer à C.
2. Si la molarité est égale à C, l'ionisation est totale : l'électrolyte est fort.
3. Déduire la molarité de l'autre ion de l'électrolyte à partir de son équation.

Cas limite : une solution de soude NaOH obtenue en dissolvant 0,04 g dans 1 L (M(NaOH) = 40 g·mol⁻¹) a C = 10⁻³ mol·L⁻¹ ; si l'on mesure [H₃O⁺] = 10⁻¹¹ mol·L⁻¹, alors [OH⁻] = 10⁻³ mol·L⁻¹ = C : NaOH est un électrolyte fort et [Na⁺] = 10⁻³ mol·L⁻¹. Si au contraire la molarité est plus petite que C, l'ionisation n'est que partielle : c'est le cas d'un électrolyte faible comme l'acide éthanoïque (chapitre 06).
:::

::: verifie À toi : l'acide chlorhydrique
Une solution de chlorure d'hydrogène HCl de concentration C = 10⁻³ mol·L⁻¹ a, à 25 °C, [H₃O⁺] = 10⁻³ mol·L⁻¹. Calcule [OH⁻], conclus sur l'ionisation de HCl et donne [Cl⁻].

---

[OH⁻] = 10⁻¹⁴ / 10⁻³ = 10⁻¹¹ mol·L⁻¹, plus petite que [H₃O⁺] : la solution est acide. [H₃O⁺] = C : chaque molécule HCl a cédé son proton, l'ionisation est totale et HCl est un électrolyte fort. L'équation HCl + H₂O → H₃O⁺ + Cl⁻ donne [Cl⁻] = [H₃O⁺] = 10⁻³ mol·L⁻¹.
:::

::: retenir
Les ions de l'électrolyte viennent de son ionisation, les ions OH⁻ d'une solution d'acide viennent de l'eau ; une molarité mesurée égale à C signe une ionisation totale.
:::

> 🏆 Tu as percé le secret de l'eau pure : quelques molécules qui se passent un proton, un équilibre qui ne s'arrête jamais et un produit qui vaut 10⁻¹⁴ à 25 °C, dans l'eau comme dans toute solution. Au chapitre suivant, une seule grandeur, le pH, résumera tout cela d'un nombre.
