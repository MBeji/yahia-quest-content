# 🔋 Les accumulateurs — la pile qu'on recharge

> 💡 «Décharger, c'est laisser la réaction aller d'elle-même ; recharger, c'est l'obliger à revenir sur ses pas.»

Les deux chapitres précédents t'ont donné deux dispositifs opposés : la pile, où une réaction spontanée fournit du courant, et l'électrolyseur, où un générateur impose une réaction. L'accumulateur est les deux à la fois, l'un après l'autre. Huit notions : ce qu'est un accumulateur, l'accumulateur au plomb (sa constitution, sa décharge, sa charge, son usure), les accumulateurs cadmium-nickel et nickel-métal hydrure, puis le bilan quantitatif d'une charge ou d'une décharge. On suppose acquis : dans une pile qui débite, l'anode est le siège de l'oxydation et la borne − ; dans une électrolyse, l'anode est reliée au pôle + du générateur ; et la relation n_S = Q / (n × F), avec Q = I × t.

## 🔋 L'accumulateur : une pile que l'on recharge

Une pile alcaline de télécommande, une fois usée, part au bac de collecte. La batterie d'une voiture, elle, fournit le courant du démarrage, puis se recharge pendant que le moteur tourne, et cela pendant des années.
Qu'est-ce qui permet à l'une de retrouver ses réactifs, et pourquoi pas à l'autre ?

::: definition
Un **accumulateur** est une pile rechargeable : une fois que sa réaction d'oxydoréduction a consommé tout ou partie des réactifs, on peut, en lui fournissant de l'énergie électrique, refabriquer ces réactifs.
Pendant la **décharge**, il transforme de l'énergie chimique en énergie électrique : il fonctionne en **générateur**, siège d'une réaction spontanée. Pendant la **charge**, il transforme de l'énergie électrique en énergie chimique : il fonctionne en **électrolyseur**, branché sur un générateur de tension continue, siège d'une réaction imposée.
:::

::: exemple Pourquoi une pile ordinaire ne se recharge pas

1. Une pile usée a consommé une partie de ses réactifs : dans la pile Leclanché, du zinc et du dioxyde de manganèse.
2. Recharger, ce serait reformer ces réactifs par électrolyse, en imposant la réaction inverse grâce à un générateur : en théorie, c'est toujours envisageable.
3. En pratique, dans la plupart des piles du commerce, cette électrolyse ne redonne pas le système de départ : elle fournit d'autres produits, inutilisables par la pile.
4. Elle peut aussi dégager des gaz, du dihydrogène et du dioxygène, qui gonflent l'enveloppe et peuvent la détruire. Seul un accumulateur est conçu pour que l'électrolyse reforme exactement ses réactifs, cycle après cycle.

:::

::: piege
**Erreur : croire que la charge remplit l'accumulateur d'électrons, comme on remplit un réservoir.** On le pense à cause du mot « charger ». Mais pendant la charge, chaque électron qui entre par un pôle est compensé par un électron qui sort par l'autre : l'accumulateur ne gagne aucune charge électrique. Ce qu'il accumule, ce sont des réactifs chimiques reformés, c'est-à-dire de l'énergie chimique.
:::

::: propriete
**Un cycle en deux phases.** Décharge : l'accumulateur est un générateur, sa réaction est spontanée. Charge : il est un électrolyseur, sa réaction, imposée, est la réaction inverse de la réaction de décharge.
Cas limite : pour reformer les réactifs, il faut lui fournir une énergie électrique au moins égale à celle qu'il a cédée pendant la décharge.
:::

::: verifie À toi : « ne pas recharger »
Une pile saline Leclanché porte la mention « ne pas recharger ». Avec le vocabulaire du chapitre, explique ce que ferait un chargeur branché sur elle, et pourquoi on ne l'appelle pas un accumulateur.

---

Le chargeur imposerait une électrolyse, donc une réaction imposée. Dans cette pile, l'électrolyse ne reforme pas le zinc et le dioxyde de manganèse consommés : elle donne d'autres produits, inutilisables, et peut dégager du dihydrogène et du dioxygène qui déforment l'enveloppe. Les réactifs initiaux n'étant pas reconstitués, la pile n'est pas rechargeable : ce n'est pas un accumulateur.
:::

::: retenir
Un accumulateur est une pile rechargeable : générateur pendant la décharge (réaction spontanée), électrolyseur pendant la charge (réaction imposée, inverse de la décharge).
:::

## 🚗 L'accumulateur au plomb : constitution

Sous le capot d'une voiture, la batterie est un bloc de plastique qui porte deux bornes, marquées + et −, et l'inscription « 12 V ». Pourtant, un seul élément au plomb ne donne qu'environ 2 V.
Que contient ce bloc, et comment obtient-on 12 V ?

::: definition
Un élément d'**accumulateur au plomb** (ou plomb-acide), de tension nominale 2 V, contient :

- au **pôle positif**, des grilles en alliage de plomb dont les trous sont remplis d'une pâte de **dioxyde de plomb** PbO₂ ;
- au **pôle négatif**, des grilles en alliage de plomb garnies de **plomb spongieux** Pb ;
- un bac en plastique rempli d'**acide sulfurique** H₂SO₄ concentré (environ 6 à 7 mol·L⁻¹), et des **séparateurs** en isolant poreux, qui laissent passer les ions.

Une **batterie** est une association d'éléments en série. L'Essentiel du manuel désigne les couples de cet accumulateur par PbO₂/Pb et PbSO₄/Pb, et le représente par le symbole Pb | PbSO₄ || PbO₂ | Pb, le pôle − à gauche ; la section suivante montre ce qui se passe réellement à l'électrode +.
:::

| batterie        | éléments en série | tension nominale |
| --------------- | ----------------- | ---------------- |
| petite batterie | 3                 | 6 V              |
| voiture         | 6                 | 12 V             |

Dans chaque ligne, la tension nominale vaut le nombre d'éléments multiplié par 2 V : c'est la mise en série qui additionne les tensions.

::: exemple Lire une batterie de voiture

1. La batterie affiche 12 V et chaque élément donne 2 V : elle contient 12 / 2 = 6 éléments associés en série.
2. Dans chaque élément, les grilles garnies de PbO₂, reliées entre elles, forment le pôle + ; celles garnies de plomb spongieux, reliées entre elles, forment le pôle −.
3. Les séparateurs empêchent les deux sortes de grilles de se toucher, ce qui ferait un court-circuit, tout en laissant les ions de l'acide circuler entre elles.

:::

::: piege
**Erreur : croire que les deux pôles, faits tous deux de grilles en plomb, sont identiques.** On le pense parce que le même alliage porte les deux électrodes. Mais la grille n'est qu'un support conducteur : c'est ce qu'elle porte qui fixe le pôle, PbO₂ au pôle +, plomb spongieux au pôle −.
:::

::: verifie À toi : la batterie du camion
Combien d'éléments au plomb compte une batterie de 24 V, et quelle matière active garnit les grilles reliées à sa borne − ?

---

Chaque élément donnant 2 V, une batterie de 24 V en associe 24 / 2 = 12 en série. Les grilles reliées à la borne − sont garnies de plomb spongieux ; celles de la borne + portent la pâte de dioxyde de plomb.
:::

::: retenir
Élément au plomb : PbO₂ au pôle +, plomb spongieux au pôle −, acide sulfurique concentré, 2 V ; une batterie de 12 V en associe 6 en série.
:::

## ⚡ La décharge de l'accumulateur au plomb : une pile

On allume les phares, moteur arrêté : la batterie débite dans les lampes. Les deux électrodes se couvrent alors peu à peu d'un solide, le sulfate de plomb PbSO₄, et l'acide s'appauvrit.
Quelle électrode joue le rôle d'anode, et que se passe-t-il à chacune ?

::: exemple Les réactions pendant la décharge

1. L'accumulateur débite : c'est une pile. Comme dans toute pile, l'anode est le siège de l'oxydation et la borne − ; la cathode est le siège de la réduction et la borne +.
2. Pôle −, l'anode : le plomb est oxydé, et les ions Pb²⁺ formés s'associent aux ions sulfate de l'acide, Pb + SO₄²⁻ → PbSO₄ + 2 e⁻.
3. Pôle +, la cathode : le dioxyde de plomb est réduit, et le plomb y finit lui aussi en sulfate, PbO₂ + SO₄²⁻ + 4 H₃O⁺ + 2 e⁻ → PbSO₄ + 6 H₂O. Contrôle : charge −2 + 4 − 2 = 0 à gauche, 0 à droite ✓.
4. Les deux demi-équations échangent 2 électrons ; on les additionne : PbO₂ + Pb + 4 H₃O⁺ + 2 SO₄²⁻ → 2 PbSO₄ + 6 H₂O. C'est la réaction spontanée de décharge, notée (1).

:::

> ⚠️ **Ton manuel écrit autrement l'électrode +.** À la page 97, la réduction du dioxyde de plomb va jusqu'au plomb : PbO₂ + 4 H₃O⁺ + 4 e⁻ → Pb + 6 H₂O, d'où les couples PbO₂/Pb et PbSO₄/Pb qu'il cite ; cette même page appelle aussi « cathode » l'électrode de plomb et « anode » celle de PbO₂, à l'inverse de la définition (l'oxydation a lieu à l'anode). Les deux écritures conduisent à la même équation (1), mais pas au même nombre d'électrons : en réalité le dioxyde de plomb se transforme directement en sulfate de plomb, et chaque réaction (1) n'échange que 2 électrons. C'est l'écriture de ce cours qu'on utilise dans les calculs avec Q = I × t.

$$ PbO₂ + Pb + 4 H₃O⁺ + 2 SO₄²⁻ → 2 PbSO₄ + 6 H₂O   (1) $$

Dans l'équation (1), les ions H₃O⁺ et SO₄²⁻ de l'acide sulfurique figurent parmi les réactifs : la décharge consomme l'acide, et l'électrolyte s'appauvrit en ions hydronium.

::: piege
**Erreur : écrire au pôle − la demi-équation Pb + SO₄²⁻ + 2 e⁻ → PbSO₄.** On le fait en plaçant les électrons à gauche par habitude. Mais les charges ne seraient pas conservées (−4 à gauche, 0 à droite) : le plomb s'oxyde, il cède ses électrons, qui s'écrivent parmi les produits, Pb + SO₄²⁻ → PbSO₄ + 2 e⁻.
:::

::: propriete
**Décharge d'un accumulateur.** L'accumulateur qui débite est une pile : son pôle − est l'anode, où le réducteur s'oxyde ; son pôle + est la cathode, où l'oxydant se réduit. Dans les fils, les électrons vont du pôle − vers le pôle +.
Pour le plomb : anode Pb (pôle −), cathode PbO₂ (pôle +), réaction (1), acide consommé.
Le sulfate de plomb formé, solide, se dépose sur l'électrode et y reste accroché, à une petite part près (la sulfatation, plus loin) : si tout reste fixé, chaque mole de plomb oxydée au pôle − alourdit l'électrode de la masse d'une mole de groupes SO₄, 32,1 + 4 × 16,0 = 96,1 g ; l'électrode garde son plomb, sous forme de PbSO₄.
Cas limite : la décharge s'arrête quand l'un des réactifs de (1), plomb, dioxyde de plomb ou acide, est épuisé ; il faut alors recharger.
:::

::: verifie À toi : le sens des électrons
Pendant que la batterie alimente les phares, dans quel sens les électrons parcourent-ils les fils, et quelle électrode s'appauvrit en plomb métallique ?

---

L'accumulateur fonctionne en pile : les électrons naissent à l'anode, le pôle − en plomb spongieux, où Pb + SO₄²⁻ → PbSO₄ + 2 e⁻, traversent les lampes et arrivent à la cathode, le pôle + en PbO₂. C'est donc l'électrode du pôle − qui perd son plomb métallique, transformé en sulfate de plomb.
:::

::: retenir
Décharge = pile : pôle − en plomb, anode, Pb + SO₄²⁻ → PbSO₄ + 2 e⁻ ; pôle + en PbO₂, cathode ; réaction (1) spontanée, l'acide est consommé.
:::

## 🔌 La charge : les noms des électrodes s'échangent

La batterie est à plat. On branche un chargeur, un générateur de tension continue : pince rouge (+) sur la borne + de la batterie, pince noire (−) sur sa borne −.
Le pôle − en plomb, qui était l'anode pendant la décharge, l'est-il encore pendant la charge ?

::: figure Le même élément au plomb en décharge puis en charge : le pôle − reste le pôle −, mais il est l'anode quand l'accumulateur débite dans R et la cathode quand le générateur G le recharge ; les électrons e⁻ changent de sens dans les fils
<svg viewBox="0 0 360 262"><title>Élément au plomb en décharge (pile) et en charge (électrolyseur) : anode et cathode s'échangent, les pôles restent</title>
<path d="M180 8 L180 250" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4" fill="none"/>
<rect x="68" y="16" width="40" height="24" rx="3" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="88" y="33" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">R</text>
<path d="M40 84 L40 28 L68 28" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M108 28 L135 28 L135 84" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<polygon points="16,118 159,118 159,199 16,199" fill="#dbeafe" stroke="none"/>
<path d="M15 100 L15 200 L160 200 L160 100" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="32" y="84" width="16" height="100" fill="#475569" stroke="#0f172a" stroke-width="1.4"/>
<rect x="127" y="84" width="16" height="100" fill="#7c2d12" stroke="#0f172a" stroke-width="1.4"/>
<text x="40" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Pb</text>
<text x="135" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">PbO₂</text>
<path d="M28 74 L28 50" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="28,42 23,51 33,51" fill="#0f6e56" stroke="none"/>
<text x="22" y="66" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<path d="M147 46 L147 70" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="147,78 142,69 152,69" fill="#0f6e56" stroke="none"/>
<text x="153" y="66" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<text x="40" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">anode (−)</text>
<text x="40" y="236" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">oxydation</text>
<text x="135" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cathode (+)</text>
<text x="135" y="236" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">réduction</text>
<text x="88" y="256" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">décharge : pile</text>
<rect x="253" y="16" width="40" height="24" rx="3" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="261" y="33" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−</text>
<text x="273" y="33" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">G</text>
<text x="285" y="33" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text>
<path d="M225 84 L225 28 L253 28" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M293 28 L320 28 L320 84" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<polygon points="201,118 344,118 344,199 201,199" fill="#dbeafe" stroke="none"/>
<path d="M200 100 L200 200 L345 200 L345 100" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="217" y="84" width="16" height="100" fill="#475569" stroke="#0f172a" stroke-width="1.4"/>
<rect x="312" y="84" width="16" height="100" fill="#7c2d12" stroke="#0f172a" stroke-width="1.4"/>
<text x="225" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Pb</text>
<text x="320" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">PbO₂</text>
<path d="M213 46 L213 70" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="213,78 208,69 218,69" fill="#0f6e56" stroke="none"/>
<text x="207" y="66" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<path d="M332 74 L332 50" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" fill="none"/><polygon points="332,42 327,51 337,51" fill="#0f6e56" stroke="none"/>
<text x="338" y="66" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">e⁻</text>
<text x="225" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cathode (−)</text>
<text x="225" y="236" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">réduction</text>
<text x="320" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">anode (+)</text>
<text x="320" y="236" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">oxydation</text>
<text x="272" y="256" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">charge : électrolyseur</text>
</svg>
:::

Sur la figure, l'électrode de plomb porte le signe − dans les deux phases ; seuls changent son nom et le sens des flèches e⁻. À gauche, les électrons quittent le plomb ; à droite, le générateur G les y renvoie. Le tableau résume ce qui reste et ce qui s'inverse.

| phase    | rôle          | réaction      | électrode Pb (pôle −) | électrode PbO₂ (pôle +) |
| -------- | ------------- | ------------- | --------------------- | ----------------------- |
| décharge | générateur    | spontanée (1) | anode : oxydation     | cathode : réduction     |
| charge   | électrolyseur | imposée (−1)  | cathode : réduction   | anode : oxydation       |

::: exemple Les réactions pendant la charge

1. Le chargeur impose la réaction inverse de (1) : 2 PbSO₄ + 6 H₂O → PbO₂ + Pb + 4 H₃O⁺ + 2 SO₄²⁻, notée (−1).
2. Le pôle − de la batterie est relié au pôle − du générateur : comme dans toute électrolyse, c'est la cathode, siège d'une réduction, PbSO₄ + 2 e⁻ → Pb + SO₄²⁻. Le plomb spongieux se reforme.
3. Le pôle + de la batterie est relié au pôle + du générateur : c'est l'anode, siège d'une oxydation, PbSO₄ + 6 H₂O → PbO₂ + SO₄²⁻ + 4 H₃O⁺ + 2 e⁻. Le dioxyde de plomb se reforme.
4. Des ions H₃O⁺ et SO₄²⁻ apparaissent parmi les produits : pendant la charge, l'électrolyte s'enrichit en ions hydronium et l'acide se reconstitue.

:::

::: piege
**Erreur : continuer d'appeler « anode » l'électrode de plomb pendant la charge.** On le fait parce que le nom semble attaché à l'électrode, comme son signe. Mais le nom dépend de la réaction qui s'y produit : pendant la charge, le plomb se reforme par réduction, sur l'électrode reliée au pôle − du chargeur ; c'est donc la cathode. Le signe d'un pôle ne change pas, son nom d'anode ou de cathode, si.
:::

::: propriete
**Charge d'un accumulateur.** On relie le pôle + de l'accumulateur au pôle + du générateur, et son pôle − au pôle −. L'accumulateur est alors un électrolyseur : son pôle + devient l'anode (oxydation) et son pôle − la cathode (réduction) ; la réaction imposée est l'inverse de la réaction de décharge, et les électrons circulent dans les fils en sens inverse.
Cas limite : branché à l'envers, pôle + du chargeur sur le pôle − de la batterie, le générateur ne pousserait pas les électrons dans le sens de la charge : la réaction (−1) ne serait pas imposée, et la batterie ne se rechargerait pas.
:::

::: verifie À toi : la recharge par l'alternateur
Moteur en marche, l'alternateur recharge la batterie. Pendant ce temps, quelle électrode est l'anode, et quelle demi-équation s'y produit ?

---

Pendant la recharge, l'accumulateur est un électrolyseur : l'anode est l'électrode reliée au pôle + du générateur, donc l'électrode en PbO₂, le pôle + de la batterie. L'oxydation y reforme le dioxyde de plomb : PbSO₄ + 6 H₂O → PbO₂ + SO₄²⁻ + 4 H₃O⁺ + 2 e⁻. Les électrons libérés partent dans les fils vers le générateur.
:::

::: retenir
En charge, l'accumulateur devient électrolyseur : les pôles gardent leur signe, mais le pôle + devient l'anode et le pôle − la cathode, et la réaction s'inverse.
:::

## 🛠️ Usage et usure de la batterie au plomb

Une batterie au plomb fait démarrer la voiture, puis l'alternateur la recharge pendant que le moteur tourne. Elle alimente aussi l'éclairage, et sert dans les camions, les bus et les bateaux. Pourtant, après quelques années, elle ne parvient plus à lancer le moteur, même juste après une recharge.
Si la charge reforme les réactifs, pourquoi la batterie finit-elle par s'user ?

::: definition
La **sulfatation** est le détachement d'une partie du sulfate de plomb PbSO₄ formé pendant la décharge : séparé des grilles, ce sulfate ne peut plus être retransformé pendant la charge.
:::

::: exemple Deux causes d'usure, pas à pas

1. En théorie, chaque charge reforme exactement ce que la décharge a consommé : une batterie au plomb pourrait enchaîner les cycles sans fin.
2. Sulfatation : à chaque décharge, un peu du PbSO₄ formé se détache des électrodes. La charge suivante ne peut plus le reconvertir : il y a de moins en moins de réactifs actifs, et la batterie emmagasine de moins en moins d'énergie.
3. Oxydation des électrodes : une utilisation intensive ou une forte chaleur font baisser le niveau de l'électrolyte. Les électrodes découvertes entrent en contact avec l'air et s'oxydent.
4. Dans les deux cas, le phénomène est irréversible : la capacité de la batterie à emmagasiner de l'énergie diminue, jusqu'à sa détérioration.

:::

::: piege
**Erreur : croire qu'il suffit de remettre de l'électrolyte pour rendre à une batterie toute sa capacité.** On le pense parce que le niveau trop bas est la cause visible. Mais les électrodes déjà oxydées au contact de l'air le restent : même avec un niveau ajusté, la capacité de la batterie reste diminuée.
:::

::: propriete
**Usure d'une batterie au plomb.** Des phénomènes irréversibles, la sulfatation et l'oxydation des électrodes, réduisent peu à peu la capacité de la batterie à emmagasiner de l'énergie électrique et finissent par la détériorer.
Cas limite : la sulfatation progresse même quand le niveau de l'électrolyte est parfaitement entretenu, puisqu'elle vient du sulfate formé à chaque décharge.
:::

::: verifie À toi : le taxi de l'été
Pendant un été très chaud, un taxi roule jour et nuit ; son conducteur ne contrôle jamais le niveau de l'électrolyte. Quel phénomène menace la batterie, et pourquoi refaire le niveau à la rentrée ne suffira pas forcément ?

---

La chaleur et l'usage intensif font baisser le niveau de l'électrolyte ; les électrodes découvertes s'oxydent au contact de l'air. Cette oxydation est irréversible : refaire le niveau arrête le phénomène mais ne rend pas aux électrodes oxydées leur capacité, qui reste diminuée.
:::

::: retenir
Une batterie au plomb s'use par sulfatation (PbSO₄ détaché, non retransformé) et par oxydation des électrodes découvertes : deux phénomènes irréversibles.
:::

## 📻 L'accumulateur cadmium-nickel

Un vieux téléphone sans fil fonctionne avec un bloc d'accumulateurs marqué « Ni-Cd 1,2 V ». À l'intérieur, une seule borne est reliée au cadmium.
Laquelle, et quelles réactions s'y produisent ?

::: definition
Un élément d'**accumulateur cadmium-nickel** (Cd-Ni), de tension nominale 1,2 V, contient :

- au **pôle négatif**, des toiles en acier recouvertes de **cadmium** Cd ;
- au **pôle positif**, des toiles en acier recouvertes d'**oxyde de nickel hydraté** NiOOH ;
- une solution d'hydroxyde de potassium KOH (potasse) à 5 mol·L⁻¹, et des séparateurs en feutre synthétique.

Il met en jeu les couples Cd(OH)₂/Cd et NiOOH/Ni(OH)₂.
:::

::: exemple Les réactions pendant la décharge

1. L'accumulateur débite : le pôle − est l'anode. Le cadmium s'oxyde en ions Cd²⁺, qui précipitent avec les ions hydroxyde de la potasse : Cd + 2 OH⁻ → Cd(OH)₂ + 2 e⁻.
2. Le pôle + est la cathode : l'oxyde de nickel hydraté est réduit en dihydroxyde de nickel, NiOOH + H₂O + e⁻ → Ni(OH)₂ + OH⁻.
3. Le cadmium cède 2 électrons, NiOOH n'en capte qu'un : on multiplie la demi-équation du nickel par 2, puis on additionne.
4. Les 2 OH⁻ s'éliminent : 2 NiOOH + Cd + 2 H₂O → 2 Ni(OH)₂ + Cd(OH)₂, réaction spontanée notée (2). Contrôle : 6 O et 6 H de chaque côté, charge nulle ✓.

:::

::: piege
**Erreur : additionner les deux demi-équations sans les égaliser, et écrire NiOOH + Cd + H₂O → Ni(OH)₂ + Cd(OH)₂.** On le fait parce que l'addition semble directe. Mais le cadmium cède 2 électrons quand NiOOH n'en capte qu'un : l'écriture ne conserve ni l'hydrogène (3 à gauche, 4 à droite) ni l'oxygène. Il faut 2 NiOOH par atome de cadmium.
:::

::: propriete
**Charge d'un Cd-Ni et bilan d'usage.** En charge, chaque demi-équation s'écrit dans l'autre sens et la réaction imposée est l'inverse de (2), Cd(OH)₂ + 2 Ni(OH)₂ → Cd + 2 NiOOH + 2 H₂O, notée (−2) : on reforme NiOOH et Cd. Ces accumulateurs se rechargent vite et simplement, supportent un grand nombre de cycles et sont bon marché ; mais le cadmium est un métal toxique et polluant.
Cas limite : les ions OH⁻ consommés au pôle − sont restitués au pôle +, si bien qu'ils n'apparaissent pas dans l'équation (2) : la quantité d'ions hydroxyde de l'électrolyte ne change pas.
:::

::: verifie À toi : recharger le bloc Ni-Cd
Pendant la recharge du bloc, un élève affirme : « les toiles au cadmium restent l'anode, puisqu'elles sont toujours au pôle − ». Corrige-le, et écris la demi-équation qui se produit sur ces toiles.

---

Le nom d'une électrode dépend de la réaction qui s'y produit, pas de son signe. Pendant la charge, les toiles au cadmium, pôle − de l'accumulateur, sont reliées au pôle − du chargeur : elles sont le siège d'une réduction, donc la cathode. Le cadmium s'y reforme : Cd(OH)₂ + 2 e⁻ → Cd + 2 OH⁻.
:::

::: retenir
Cd-Ni : pôle − en cadmium, pôle + en NiOOH, potasse, 1,2 V ; décharge 2 NiOOH + Cd + 2 H₂O → 2 Ni(OH)₂ + Cd(OH)₂, charge inverse ; cadmium toxique.
:::

## 🎧 L'accumulateur nickel-métal hydrure, et le choix d'un accumulateur

Les piles rechargeables d'un jouet ou d'une radio portent souvent l'inscription « Ni-MH 1,2 V ». Elles remplacent peu à peu les Cd-Ni, à la même tension.
Qu'ont-elles changé, et pourquoi les préférer ?

::: definition
Un élément d'**accumulateur nickel-métal hydrure** (Ni-MH), de tension nominale 1,2 V, contient :

- au **pôle positif**, comme le Cd-Ni, des toiles en acier recouvertes de NiOOH ;
- au **pôle négatif**, des toiles en **alliage hydrurable**, à base de lanthane et de nickel (du type LaNi₅), capable de stocker de l'hydrogène atomique ; on note M l'alliage et MH l'alliage chargé d'hydrogène, le **métal hydrure** ;
- une solution de potasse KOH.

Il met en jeu les couples NiOOH/Ni(OH)₂ et M/MH.
:::

| accumulateur | pôle −                | pôle + | électrolyte      | tension |
| ------------ | --------------------- | ------ | ---------------- | ------- |
| plomb-acide  | plomb spongieux Pb    | PbO₂   | acide sulfurique | 2 V     |
| Cd-Ni        | cadmium Cd            | NiOOH  | potasse KOH      | 1,2 V   |
| Ni-MH        | alliage hydrurable MH | NiOOH  | potasse KOH      | 1,2 V   |

Le tableau montre que le Ni-MH ne change que le pôle − du Cd-Ni : le cadmium y est remplacé par l'alliage hydrurable.

::: exemple Les réactions pendant la décharge

1. Pôle +, la cathode : la même réduction que dans le Cd-Ni, NiOOH + H₂O + e⁻ → Ni(OH)₂ + OH⁻.
2. Pôle −, l'anode : l'alliage chargé cède son hydrogène et un électron, MH + OH⁻ → M + H₂O + e⁻.
3. Chaque demi-équation échange 1 électron : on les additionne sans les multiplier. H₂O et OH⁻ figurent des deux côtés et s'éliminent : NiOOH + MH → Ni(OH)₂ + M, réaction spontanée de décharge.
4. En charge, ce sont les transformations inverses qui se produisent aux électrodes : la réaction imposée est Ni(OH)₂ + M → NiOOH + MH.

:::

::: piege
**Erreur : écrire le couple de l'alliage MH/M, en prenant l'hydrure pour la forme oxydée.** On le fait parce que MH contient « quelque chose de plus ». Mais MH cède un électron pendant la décharge : c'est le réducteur. La forme oxydée, qui s'écrit en premier, est l'alliage M : le couple est M/MH.
:::

::: propriete
**Choisir un accumulateur.** Par rapport au Cd-Ni, le Ni-MH ne contient pas de cadmium, donc pollue moins ; il emmagasine 20 à 30 % d'énergie électrique de plus et dure plus longtemps. Les piles usées sont des déchets dangereux, car elles rejettent des métaux lourds toxiques (mercure, plomb, cadmium, nickel, zinc) : quand on ne peut pas se passer de piles, on choisit des accumulateurs, de préférence Ni-MH, et on les dépose à la collecte pour recyclage.
Cas limite : même un Ni-MH usé contient du nickel, l'un des métaux lourds cités : lui aussi se dépose à la collecte, pas avec les ordures ménagères.
:::

::: verifie À toi : le fabricant de jouets
Un fabricant hésite, à tension égale, entre des éléments Cd-Ni et Ni-MH. Donne deux arguments du cours en faveur du Ni-MH. Puis, pendant la décharge, quelle quantité d'hydrure MH s'oxyde quand 0,010 mol de NiOOH est réduit ?

---

Le Ni-MH ne contient pas de cadmium, métal toxique et polluant ; il emmagasine 20 à 30 % d'énergie de plus et dure plus longtemps. Chaque demi-équation échange un seul électron : NiOOH + H₂O + e⁻ → Ni(OH)₂ + OH⁻ et MH + OH⁻ → M + H₂O + e⁻, donc NiOOH et MH réagissent mole pour mole : 0,010 mol de MH.
:::

::: retenir
Ni-MH : pôle + en NiOOH, pôle − en alliage hydrurable M/MH, potasse, 1,2 V ; NiOOH + MH → Ni(OH)₂ + M ; plus de capacité, sans cadmium.
:::

## 🧮 Le bilan quantitatif d'une charge ou d'une décharge

Un bloc Cd-Ni de téléphone se recharge sous un courant constant de 0,40 A pendant 1 h 30 min.
Quelle masse de cadmium cette charge reforme-t-elle, et combien de NiOOH ?

::: exemple Ce que reforme une charge
Données : I = 0,40 A ; t = 1 h 30 min ; M(Cd) = 112,4 g·mol⁻¹ ; F = 96 500 C·mol⁻¹.

1. t = 1,5 × 3 600 = 5 400 s, car Q = I × t demande des secondes ; Q = 0,40 × 5 400 = 2 160 C.
2. Pendant la charge, l'accumulateur est un électrolyseur : la relation n_S = Q / (n × F) s'applique à chaque électrode. n(e⁻) = 2 160 / 96 500 = 2,24 × 10⁻² mol.
3. Cathode, au pôle − : Cd(OH)₂ + 2 e⁻ → Cd + 2 OH⁻, soit n = 2 : n(Cd) = 2,24 × 10⁻² / 2 = 1,12 × 10⁻² mol, et m(Cd) = 1,12 × 10⁻² × 112,4 = 1,26 g.
4. Anode, au pôle + : Ni(OH)₂ + OH⁻ → NiOOH + H₂O + e⁻, soit n = 1 : n(NiOOH) = 2,24 × 10⁻² mol, deux fois plus que de cadmium, comme l'annoncent les coefficients de (2).

:::

::: piege
**Erreur : diviser aussi par 2 pour le NiOOH, et trouver autant de NiOOH que de cadmium.** On le fait en appliquant à toute l'électrolyse le n = 2 du cadmium. Mais la demi-équation du nickel n'échange qu'un électron, et l'équation (2) associe 2 NiOOH à 1 Cd : ignorer ce coefficient donne une quantité de NiOOH deux fois trop petite.
:::

::: propriete
**Bilan d'une charge ou d'une décharge.** Dans les deux phases, les électrons qui traversent le circuit extérieur sont ceux qu'échangent les électrodes. Sous un courant constant, Q = I × t, avec t en secondes, et chaque électrode forme ou consomme n_S = Q / (n × F) moles, n étant le nombre d'électrons de sa demi-équation.
Cas : en décharge, l'accumulateur est une pile, mais la même relation s'applique, puisque les mêmes électrons parcourent les fils.
Cas : dans une batterie de N éléments en série, le même courant traverse chaque élément ; chacun transforme donc la même quantité de matière, et la batterie entière N fois plus.
Cas limite : une charge ne peut pas reformer plus de cadmium que la décharge n'en a transformé ; tant qu'il reste du Cd(OH)₂, la masse reformée croît avec Q.
:::

::: verifie À toi : l'élément qui alimente les phares
Un élément d'accumulateur au plomb débite un courant constant de 2,5 A pendant 64 min 20 s. Quelle masse de plomb a été transformée en sulfate de plomb au pôle − ? M(Pb) = 207,2 g·mol⁻¹.

---

t = 64 × 60 + 20 = 3 860 s, d'où Q = 2,5 × 3 860 = 9 650 C et n(e⁻) = 9 650 / 96 500 = 0,100 mol. Au pôle −, l'anode de la décharge, Pb + SO₄²⁻ → PbSO₄ + 2 e⁻ : 2 électrons par atome de plomb, donc n(Pb) = 0,100 / 2 = 0,0500 mol et m = 0,0500 × 207,2 = 10,4 g.
:::

::: retenir
Charge ou décharge : Q = I × t (t en secondes), puis n_S = Q / (n × F) à chaque électrode, n lu dans sa demi-équation (2 pour Cd et Pb, 1 pour NiOOH).
:::

> 🏆 Tu sais maintenant suivre un accumulateur dans tout son cycle : pile quand il débite, électrolyseur quand on le recharge, avec des pôles qui gardent leur signe et des électrodes qui échangent leurs noms. Plomb, cadmium-nickel ou nickel-métal hydrure, tu sais écrire leurs réactions, expliquer leur usure, choisir le moins polluant et calculer ce que reforme une charge. Le thème de l'électrochimie est bouclé : place à la chimie organique et aux alcools.
