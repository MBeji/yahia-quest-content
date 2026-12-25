# ⚙️ Les récepteurs actifs — moteur et électrolyseur

> 💡 «Un moteur chauffe, mais il fait bien plus que chauffer : tout ce chapitre tient dans ce « bien plus ».»

Un moteur entraîne une hélice, une cuve à électrolyse fait dégager des gaz : l'énergie électrique sert à autre chose qu'à chauffer. Ce chapitre répond à une question : quelle tension faut-il à ces appareils, et quelle part de l'énergie reçue est vraiment utile ? Huit notions : la définition, la caractéristique du moteur, la force contre électromotrice, l'électrolyseur, la loi d'Ohm, la détermination de E′ et r′, les puissances et le rendement. On suppose acquis 𝒫 = U·I, l'effet Joule (𝒫 = R·I²) et la loi d'Ohm d'un résistor.

## 🔥 Qu'est-ce qu'un récepteur actif ?

On mesure à l'ohmmètre la résistance des fils enroulés (les bobinages) d'un petit moteur de radiocassette : r′ = 6,8 Ω. En marche normale, il est traversé par I = 0,075 A sous U = 6 V.
Toute l'énergie reçue devient-elle de la chaleur dans ces fils ?

::: definition
**Récepteur actif** — On appelle récepteur actif tout récepteur qui consomme plus d'énergie électrique que n'en exige l'effet Joule seul dans les conducteurs parcourus par le courant qui le constituent.
:::

Pour le vérifier, on compare deux puissances : la puissance **reçue** 𝒫<sub>e</sub> = U·I et la puissance **Joule** 𝒫<sub>J</sub> = r′·I².

::: exemple Le petit moteur de la radiocassette
1. Puissance reçue : 𝒫<sub>e</sub> = U·I = 6 × 0,075 = 0,45 W, lue aussi avec un wattmètre.
2. Puissance Joule dans les bobinages : 𝒫<sub>J</sub> = r′·I² = 6,8 × 0,075² ≈ 0,038 W, soit environ 0,04 W.
3. On compare : 0,45 W est bien supérieur à 0,04 W, donc le moteur est un récepteur actif.
4. Le reste, environ 0,41 W, devient surtout de l'énergie mécanique (mouvement).
:::

Un **électrolyseur** (cuve d'eau acidulée avec deux électrodes en platine) vérifie aussi 𝒫<sub>e</sub> > 𝒫<sub>J</sub> : aux électrodes, les ions se transforment, des réactions chimiques se produisent, et une partie de l'énergie devient chimique.

::: piege
**Erreur : croire qu'un récepteur actif ne chauffe pas, ou que tout ce qui chauffe est actif.** « Actif » ne veut pas dire « sans chaleur » : l'effet Joule existe dans tout conducteur parcouru par un courant. Un fer à repasser chauffe et il est **passif** ; un moteur chauffe aussi, mais il fournit en plus du mouvement.
Ne confonds pas non plus avec le **dipôle actif** (chapitre 3), capable de fournir un courant : un moteur alimenté est un récepteur actif, ici il **reçoit** l'énergie.
:::

::: verifie À toi : un appareil inconnu
Valeurs d'illustration : un appareil reçoit 2,4 W ; il est traversé par 0,50 A et ses conducteurs ont une résistance de 2,0 Ω. Est-il actif ?

---

𝒫<sub>J</sub> = 2,0 × 0,50² = 0,50 W, plus petit que 2,4 W : il consomme plus que l'effet Joule n'exige, il est actif.
:::

::: retenir
Un récepteur est actif quand sa puissance reçue U·I dépasse la puissance Joule r′·I² dans ses conducteurs.
:::

## 🌀 La caractéristique d'un moteur

On alimente un moteur avec un générateur réglable et on fait varier l'intensité, en relevant la tension à ses bornes.
Quelle courbe obtient-on, et change-t-elle si le moteur ne peut pas tourner ?

::: figure Montage d'étude : ampèremètre en série, voltmètre en dérivation entre A et B, interrupteur K ; le courant entre dans le moteur M par A
<svg viewBox="0 0 340 224"><title>Montage d'étude d'un moteur : générateur réglable, interrupteur, ampèremètre en série, voltmètre en dérivation</title><path d="M50 190 V60 H320 V190 H50" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 60 V135 H270 V60" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="125" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="100" cy="60" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="160" y="182" width="42" height="16" fill="#ffffff" stroke="none"/><path d="M160 190 L196 177" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="160.0" cy="190.0" r="3" fill="#0f172a"/><circle cx="202.0" cy="190.0" r="3" fill="#0f172a"/><circle cx="210" cy="60" r="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="210" cy="135" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="150.0" cy="60.0" r="3" fill="#0f172a"/><circle cx="270.0" cy="60.0" r="3" fill="#0f172a"/><path d="M136.0 60.0 L127.0 64.5 L127.0 55.5 Z" fill="#0f6e56"/><path d="M250 100 L170 100" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M170.0 100.0 L179.0 95.5 L179.0 104.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="50.0" y="130.0" text-anchor="middle" fill="#0f172a">G</text><text x="100.0" y="65.0" text-anchor="middle" fill="#0f172a">A</text><text x="210.0" y="65.0" text-anchor="middle" fill="#0f172a">M</text><text x="210.0" y="140.0" text-anchor="middle" fill="#0f172a">V</text><text x="150.0" y="47.0" text-anchor="middle" fill="#0f172a">A</text><text x="270.0" y="47.0" text-anchor="middle" fill="#0f172a">B</text><text x="128.0" y="82.0" text-anchor="middle" fill="#0f6e56">I</text><text x="228.0" y="94.0" text-anchor="middle" fill="#0f6e56">U<tspan font-size="9" dy="3">AB</tspan></text><text x="30.0" y="105.0" text-anchor="middle" fill="#0f172a">+</text><text x="30.0" y="152.0" text-anchor="middle" fill="#0f172a">−</text><text x="181.0" y="212.0" text-anchor="middle" fill="#0f172a">K</text></g></svg>
:::

Le moteur est **chargé** par une hélice qui plonge dans l'eau (ou une hélice en carton) : cela maintient sa vitesse pratiquement constante à chaque mesure.

::: propriete
**Précaution.** Il faut éviter l'**emballement** du moteur, c'est-à-dire une vitesse exagérée : c'est ce qui arrive quand il tourne à vide, sans charge.
:::

::: figure Deux caractéristiques du même moteur (valeurs d'illustration) : en marche, la courbe I devient droite et son prolongement coupe l'axe en E′ ; bloqué, la droite II passe par l'origine avec la même pente
<svg viewBox="0 0 350 276"><title>Caractéristiques d'un moteur : en marche (I) et bloqué (II)</title><path d="M105.0 250.0 V26.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M155.0 250.0 V26.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M205.0 250.0 V26.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M255.0 250.0 V26.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M305.0 250.0 V26.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55.0 194.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55.0 138.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55.0 82.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55.0 26.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 250 H319.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M323.0 250.0 L314.0 254.5 L314.0 245.5 Z" fill="#0f172a"/><path d="M55 250 V16" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M55.0 12.0 L59.5 21.0 L50.5 21.0 Z" fill="#0f172a"/><path d="M61.0 250.0 C63.0 199.6 65.0 177.2 72.5 166.0 C82.5 153.4 95.0 148.1 105.0 143.6" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M105.0 143.6 L305.0 54.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M105.0 143.6 L55.0 166.0" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M55.0 250.0 L305.0 138.0" fill="none" stroke="#c2410c" stroke-width="2.4"/><circle cx="55.0" cy="166.0" r="3.5" fill="#0f6e56"/><circle cx="130.0" cy="132.4" r="3" fill="#0f172a"/><circle cx="180.0" cy="110.0" r="3" fill="#0f172a"/><circle cx="230.0" cy="87.6" r="3" fill="#0f172a"/><circle cx="280.0" cy="65.2" r="3" fill="#0f172a"/><circle cx="105.0" cy="227.6" r="3" fill="#0f172a"/><circle cx="155.0" cy="205.2" r="3" fill="#0f172a"/><circle cx="205.0" cy="182.8" r="3" fill="#0f172a"/><circle cx="255.0" cy="160.4" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="105.0" y="266.0" text-anchor="middle" fill="#0f172a">0,1</text><text x="155.0" y="266.0" text-anchor="middle" fill="#0f172a">0,2</text><text x="205.0" y="266.0" text-anchor="middle" fill="#0f172a">0,3</text><text x="255.0" y="266.0" text-anchor="middle" fill="#0f172a">0,4</text><text x="305.0" y="266.0" text-anchor="middle" fill="#0f172a">0,5</text><text x="47.0" y="198.0" text-anchor="end" fill="#0f172a">2</text><text x="47.0" y="142.0" text-anchor="end" fill="#0f172a">4</text><text x="47.0" y="86.0" text-anchor="end" fill="#0f172a">6</text><text x="47.0" y="30.0" text-anchor="end" fill="#0f172a">8</text><text x="63.0" y="18.0" text-anchor="start" fill="#0f172a">U (V)</text><text x="315.0" y="242.0" text-anchor="middle" fill="#0f172a">I (A)</text><text x="46.0" y="170.0" text-anchor="end" fill="#0f6e56">E′</text><text x="165.0" y="80.8" text-anchor="middle" fill="#0f6e56">I : en marche</text><text x="245.0" y="194.9" text-anchor="middle" fill="#c2410c">II : bloqué</text><text x="47.0" y="264.0" text-anchor="end" fill="#0f172a">0</text></g></svg>
:::

Sur la figure, les deux droites sont pratiquement parallèles : leur pente commune est la résistance interne r′, homogène à une résistance.

::: exemple Lire la figure
1. Aux très faibles intensités, le moteur tourne irrégulièrement, très lentement : la courbe I monte presque verticalement.
2. Elle s'incurve, puis devient pratiquement linéaire : c'est la **zone de fonctionnement normal**, limitée à droite par la tension et l'intensité maximales.
3. On prolonge la droite en pointillés jusqu'à I = 0 : elle coupe l'axe des tensions en E′ = 3,0 V.
4. Courbe II (moteur bloqué) : elle passe par l'origine ; pour I = 0,40 A, U = 3,2 V, donc r′ = 3,2 / 0,40 = 8,0 Ω. La courbe I a la même pente : (7,0 − 3,0) / 0,50 = 8,0 Ω.
:::

Moteur bloqué, U·I est pratiquement égal à r′·I² : toute l'énergie prise au générateur devient chaleur. **Un moteur bloqué se comporte comme un conducteur ohmique de résistance r′.**

::: piege
**Erreur : garder la même f.c.é.m. quand le moteur est bloqué.** E′ appartient au moteur qui tourne. Bloqué, sa caractéristique passe par l'origine : E′ = 0. Attention aussi à ne pas le laisser longtemps bloqué sous tension : il s'échauffe et peut se détériorer.
:::

::: verifie À toi : un moteur bloqué
Valeurs d'illustration : un moteur bloqué, sous 1,7 V, est traversé par 0,25 A. Quelle est sa résistance interne ?

---

Bloqué, il se comporte comme un résistor : r′ = U / I = 1,7 / 0,25 = 6,8 Ω.
:::

::: retenir
En marche normale, la caractéristique d'un moteur est une droite qui ne passe pas par l'origine ; bloqué, elle y passe.
:::

## ↩️ La force contre électromotrice E′

Sur l'arbre d'un moteur, on monte un grand disque, on lance le moteur, puis on ouvre l'interrupteur : le disque continue de tourner quelques secondes.
Que lit-on alors aux bornes du moteur ?

::: definition
**Force contre électromotrice (f.c.é.m.) E′** — C'est la tension qui reste aux bornes du récepteur au moment où le courant s'annule ; elle s'oppose à l'alimentation. Elle s'exprime en volt. C'est aussi l'ordonnée à l'origine de la partie linéaire prolongée de la caractéristique.
:::

::: exemple L'expérience du disque
1. L'interrupteur est ouvert : l'ampèremètre indique I = 0.
2. Pourtant le voltmètre indique une tension positive de quelques volts : le disque fait encore tourner le moteur.
3. On lit E′ **juste au moment** où I = 0, et on la compare à la valeur trouvée sur le graphique.
4. La tension diminue ensuite avec la vitesse, jusqu'à s'annuler quand le disque s'arrête.
:::

Le mot « contre » vient de là : le pôle (+) du moteur est relié au pôle (+) de l'alimentation, donc la tension E′ s'oppose à celle du générateur. D'où le nom de récepteur actif pour le dipôle.

::: piege
**Erreur : confondre E′ avec la tension d'alimentation.** E′ est lue quand le courant est nul ; en marche, la tension aux bornes du moteur est **plus grande** que E′, car il faut en plus faire passer le courant dans les fils du moteur.
:::

::: verifie À toi : quel signe ?
Pourquoi dit-on que E′ est une force « contre » électromotrice et pas simplement une force électromotrice ?

---

Le pôle (+) du dipôle est relié au pôle (+) de l'alimentation : E′ est opposée à la tension du générateur, elle la « contre ».
:::

::: retenir
La f.c.é.m. E′ d'un moteur en marche est la tension, opposée à l'alimentation, lue quand le courant s'annule.
:::

## 🧪 L'électrolyseur

Un électrolyseur à électrodes de platine plonge dans de l'eau acidulée. On augmente la tension à partir de zéro.
Le courant passe-t-il tout de suite ?

::: figure Électrolyseur à électrodes inattaquables : la courbe part de U₀, s'incurve puis devient droite, et le prolongement donne E′, plus grand que U₀
<svg viewBox="0 0 340 250"><title>Caractéristique d'un électrolyseur à électrodes inattaquables</title><path d="M55 220 H320" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M326.0 220.0 L317.0 224.5 L317.0 215.5 Z" fill="#0f172a"/><path d="M55 220 V24" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M55.0 18.0 L59.5 27.0 L50.5 27.0 Z" fill="#0f172a"/><path d="M55 160.0 C70.6 142.0 101.8 120.2 146.0 101.2" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M146.0 101.2 L302.0 48.4" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M146.0 101.2 L55.0 132.0" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M146.0 220 V40" fill="none" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="3 4"/><circle cx="55.0" cy="160.0" r="3.5" fill="#0f6e56"/><circle cx="55.0" cy="132.0" r="3.5" fill="#0f6e56"/><g font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="64.0" y="20.0" text-anchor="start" fill="#0f172a">U</text><text x="322.0" y="238.0" text-anchor="middle" fill="#0f172a">I</text><text x="46.0" y="168.0" text-anchor="end" fill="#0f172a">U<tspan font-size="9" dy="3">0</tspan></text><text x="46.0" y="131.0" text-anchor="end" fill="#0f172a">E′</text><text x="99.2" y="238.0" text-anchor="middle" fill="#0f172a">zone 1</text><text x="226.6" y="238.0" text-anchor="middle" fill="#0f172a">zone 2 : linéaire</text><text x="46.0" y="234.0" text-anchor="end" fill="#0f172a">0</text></g></svg>
:::

Sur la figure, la zone 1 correspond à un début de courant et la zone 2 au fonctionnement normal. Au-dessous de U₀, il n'y a aucun dégagement gazeux et I est pratiquement nul ; à partir de U₀, le gaz commence à se dégager et I croît. Dans la zone linéaire, le dégagement est d'autant plus important que I augmente.

::: figure Le symbole du moteur est un cercle marqué M, celui de l'électrolyseur un cercle à deux traits verticaux
<svg viewBox="0 0 320 100"><title>Symboles du moteur et de l'électrolyseur</title><path d="M20 45 H53 M87 45 H120" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="70" cy="45" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M200 45 H233 M267 45 H300" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="250" cy="45" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M245 36 V54 M255 36 V54" fill="none" stroke="#0f172a" stroke-width="2.2"/><g font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="70.0" y="50.0" text-anchor="middle" fill="#0f172a">M</text><text x="70.0" y="88.0" text-anchor="middle" fill="#0f172a">moteur</text><text x="250.0" y="88.0" text-anchor="middle" fill="#0f172a">électrolyseur</text></g></svg>
:::

::: exemple Comparer avec le moteur
1. On branche l'électrolyseur comme le moteur et on relève les couples (I, U).
2. Après quelques minutes, on ouvre l'interrupteur : I = 0 et le voltmètre indique une tension très proche de E′, qui diminue plus ou moins vite.
3. Comme pour le moteur, E′ est donc une f.c.é.m., et l'électrolyseur un récepteur actif.
:::

**Tous les électrolyseurs ne sont pas des récepteurs actifs.** Avec une solution de sulfate de cuivre et deux électrodes en cuivre (**anode soluble**), la caractéristique est une droite passant par l'origine : E′ = 0, mais r′ ≠ 0. C'est un dipôle passif ; l'anode est rongée et la cathode reçoit la même quantité de cuivre.

::: piege
**Erreur : prendre U₀ pour la f.c.é.m.** U₀ est la tension où le dégagement gazeux commence. E′ s'obtient en prolongeant la **partie linéaire** jusqu'à l'axe des tensions : elle est plus grande que U₀.
:::

::: verifie À toi : des électrodes en cuivre
Valeurs d'illustration : un électrolyseur à anode soluble est sous 1,5 V et traversé par 0,30 A. Que vaut sa résistance ?

---

Il est passif et E′ = 0 : il se comporte en résistor, r′ = U / I = 1,5 / 0,30 = 5,0 Ω.
:::

::: retenir
Électrodes inattaquables : E′ non nulle, récepteur actif ; anode soluble : E′ = 0, dipôle passif.
:::

## ⚖️ La loi d'Ohm d'un récepteur actif

La partie linéaire de la caractéristique est une droite affine, U = a·I + b.
Que signifient a et b, et quelle relation lie U et I ?

::: propriete
**Loi d'Ohm d'un récepteur actif (AB)** — La tension aux bornes d'un récepteur actif en fonctionnement normal est égale à sa f.c.é.m. E′ augmentée de la chute de tension r′·I<sub>AB</sub> dans sa résistance interne r′.
$$ U_AB = E′ + r′·I_AB $$
:::

Ainsi b = E′ (en V) et a = r′ (en Ω). Le produit r′·I<sub>AB</sub> = U<sub>AB</sub> − E′ est la **chute de tension**.

::: figure Schéma équivalent : un moteur idéal de f.c.é.m. E′ en série avec un résistor r′ ; les deux tensions s'ajoutent pour donner U_AB
<svg viewBox="0 0 350 168"><title>Schéma équivalent d'un moteur : moteur idéal en série avec un résistor, les deux tensions s'ajoutent</title><path d="M30 90 H94" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 90 H190" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M260 90 H320" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="111" cy="90" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="190" y="78" width="70" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="30.0" cy="90.0" r="3" fill="#0f172a"/><circle cx="320.0" cy="90.0" r="3" fill="#0f172a"/><path d="M58.0 90.0 L49.0 94.5 L49.0 85.5 Z" fill="#0f6e56"/><path d="M132 52 L90 52" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M90.0 52.0 L99.0 47.5 L99.0 56.5 Z" fill="#0f172a"/><path d="M262 52 L188 52" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M188.0 52.0 L197.0 47.5 L197.0 56.5 Z" fill="#0f172a"/><path d="M318 142 L32 142" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M32.0 142.0 L41.0 137.5 L41.0 146.5 Z" fill="#0f6e56"/><path d="M30 90 V150 M320 90 V150" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/><g font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="30.0" y="76.0" text-anchor="middle" fill="#0f172a">A</text><text x="320.0" y="76.0" text-anchor="middle" fill="#0f172a">B</text><text x="58.0" y="110.0" text-anchor="middle" fill="#0f6e56">I</text><text x="111.0" y="42.0" text-anchor="middle" fill="#0f172a">E′</text><text x="225.0" y="42.0" text-anchor="middle" fill="#0f172a">r′·I</text><text x="111.0" y="128.0" text-anchor="middle" fill="#0f172a">moteur idéal</text><text x="225.0" y="122.0" text-anchor="middle" fill="#0f172a">r′</text><text x="175.0" y="160.0" text-anchor="middle" fill="#0f6e56">U<tspan font-size="9" dy="3">AB</tspan></text><text x="111.0" y="95.0" text-anchor="middle" fill="#0f172a">M</text></g></svg>
:::

Sur la figure, les flèches E′ et r′·I mises bout à bout donnent la flèche U<sub>AB</sub> : c'est exactement la loi d'Ohm écrite plus haut.

::: exemple La f.c.é.m. du petit moteur
1. Données : U = 6 V, I = 0,075 A, r′ = 6,8 Ω.
2. Chute de tension : r′·I = 6,8 × 0,075 = 0,51 V.
3. Loi d'Ohm isolée : E′ = U − r′·I = 6 − 0,51 = 5,49 V, soit environ 5,5 V.
4. Vraisemblance : E′ est un peu plus petite que U, comme il se doit.
:::

::: piege
**Erreur : écrire E′ = U, ou retrancher la chute à E′.** La chute r′·I s'**ajoute** à E′ pour donner la tension : U = E′ + r′·I. On a E′ < U dès qu'un courant passe.
:::

::: propriete
**Condition de fonctionnement.** Comme r′·I ≥ 0, on a toujours U ≥ E′ : pour fonctionner normalement, un moteur (ou un électrolyseur) doit avoir à ses bornes une tension supérieure ou égale à E′.
Cas limite : un résistor est un récepteur passif, E′ = 0, et la relation redonne U = R·I. L'écriture U = E′ + r′·I est donc valable pour tout récepteur.
:::

::: verifie À toi : la tension à appliquer
Valeurs d'illustration : un moteur a E′ = 9,0 V et r′ = 2,0 Ω. Quelle tension pour I = 1,5 A ?

---

U = E′ + r′·I = 9,0 + 2,0 × 1,5 = 12 V : la chute de 3,0 V s'ajoute à la f.c.é.m.
:::

::: retenir
La loi d'Ohm d'un récepteur actif est U = E′ + r′·I, avec U ≥ E′.
:::

## 📏 Trouver E′ et r′ à partir des mesures

Un électrolyseur (A, B) à électrodes de carbone contient une solution de chlorure de sodium. Sous 2,5 V, il n'y a ni gaz ni courant. Au-delà, on relève :

| I (mA) | 2 | 5 | 10 | 19 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| ------ | - | - | -- | -- | -- | -- | -- | -- | -- | -- | -- | --- |
| U (V) | 2,75 | 2,85 | 2,95 | 3,10 | 3,20 | 3,27 | 3,35 | 3,42 | 3,50 | 3,56 | 3,63 | 3,70 |

Comment en tirer E′ et r′ ?

::: methode
**Méthode graphique** : tracer U en ordonnée, I en abscisse ; repérer la zone où les points sont alignés ; tracer la droite et la prolonger jusqu'à I = 0 : l'ordonnée à l'origine est E′ ; la pente, entre deux points **de la droite** bien éloignés, est r′ (en volt par ampère, donc en ohm).
:::

::: figure La courbe devient une droite à partir de P (30 mA) jusqu'à Q (100 mA) ; en pointillés, son prolongement coupe l'axe en E′ (l'axe des tensions commence ici à 2,4 V)
<svg viewBox="0 0 340 256"><title>Caractéristique de l'électrolyseur : les points de 30 à 100 mA sont alignés</title><path d="M105.0 230 V48.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M155.0 230 V48.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M205.0 230 V48.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M255.0 230 V48.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M305.0 230 V48.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 204.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 152.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 100.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 48.0 H305.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M55 230 H319.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M323.0 230.0 L314.0 234.5 L314.0 225.5 Z" fill="#0f172a"/><path d="M55 230 V38.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M55.0 34.0 L59.5 43.0 L50.5 43.0 Z" fill="#0f172a"/><path d="M60.0 184.5 L67.5 171.5 L80.0 158.5 L102.5 139.0 L130.0 126.0" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M130.0 126.0 L305.0 61.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M130.0 126.0 L55.0 153.9" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="60.0" cy="184.5" r="2.8" fill="#0f172a"/><circle cx="67.5" cy="171.5" r="2.8" fill="#0f172a"/><circle cx="80.0" cy="158.5" r="2.8" fill="#0f172a"/><circle cx="102.5" cy="139.0" r="2.8" fill="#0f172a"/><circle cx="130.0" cy="126.0" r="2.8" fill="#0f172a"/><circle cx="155.0" cy="116.9" r="2.8" fill="#0f172a"/><circle cx="180.0" cy="106.5" r="2.8" fill="#0f172a"/><circle cx="205.0" cy="97.4" r="2.8" fill="#0f172a"/><circle cx="230.0" cy="87.0" r="2.8" fill="#0f172a"/><circle cx="255.0" cy="79.2" r="2.8" fill="#0f172a"/><circle cx="280.0" cy="70.1" r="2.8" fill="#0f172a"/><circle cx="305.0" cy="61.0" r="2.8" fill="#0f172a"/><circle cx="55.0" cy="153.9" r="3.5" fill="#0f6e56"/><g font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="105.0" y="246.0" text-anchor="middle" fill="#0f172a">20</text><text x="155.0" y="246.0" text-anchor="middle" fill="#0f172a">40</text><text x="205.0" y="246.0" text-anchor="middle" fill="#0f172a">60</text><text x="255.0" y="246.0" text-anchor="middle" fill="#0f172a">80</text><text x="305.0" y="246.0" text-anchor="middle" fill="#0f172a">100</text><text x="47.0" y="208.0" text-anchor="end" fill="#0f172a">2,6</text><text x="47.0" y="156.0" text-anchor="end" fill="#0f172a">3,0</text><text x="47.0" y="104.0" text-anchor="end" fill="#0f172a">3,4</text><text x="47.0" y="52.0" text-anchor="end" fill="#0f172a">3,8</text><text x="64.0" y="38.0" text-anchor="start" fill="#0f172a">U (V)</text><text x="313.0" y="220.0" text-anchor="middle" fill="#0f172a">I (mA)</text><text x="134.0" y="146.0" text-anchor="middle" fill="#0f6e56">P</text><text x="305.0" y="51.0" text-anchor="middle" fill="#0f6e56">Q</text><text x="65.0" y="141.9" text-anchor="middle" fill="#0f6e56">E′</text></g></svg>
:::

Sur la figure, les points de faible intensité sont sous la droite prolongée : ils ne servent pas à déterminer E′ et r′.

::: exemple Exploiter le tableau
1. La zone linéaire va de 30 à 100 mA environ : on prend P (0,030 A ; 3,20 V) et Q (0,100 A ; 3,70 V).
2. r′ = (3,70 − 3,20) / (0,100 − 0,030) = 0,50 / 0,070 ≈ 7,1 Ω.
3. E′ = 3,20 − 7,1 × 0,030 ≈ 3,0 V.
4. Contrôle avec 80 mA : 3,0 + 7,1 × 0,080 ≈ 3,57 V, proche des 3,56 V mesurés.
:::

::: piege
**Erreur : lire r′ comme le quotient U / I d'un seul point.** Au point Q, U / I = 3,70 / 0,100 = 37 Ω, qui n'est pas r′ : la droite ne passe pas par l'origine. La pente se calcule avec une **différence** de tensions divisée par la différence d'intensités.
:::

::: verifie À toi : deux points de la droite
Valeurs d'illustration : deux points de la partie linéaire d'un récepteur sont (0,20 A ; 5,0 V) et (0,60 A ; 6,0 V). Trouve r′ puis E′.

---

r′ = (6,0 − 5,0) / (0,60 − 0,20) = 2,5 Ω ; E′ = 5,0 − 2,5 × 0,20 = 4,5 V.
:::

::: retenir
r′ est la pente de la partie linéaire et E′ l'ordonnée à l'origine de son prolongement.
:::

## 🔋 Puissances et énergies

Un moteur reçoit de l'énergie, et une partie seulement fait tourner son arbre.
Où passe le reste ?

::: propriete
En multipliant la loi d'Ohm par I, on obtient le bilan :
$$ 𝒫e = U·I = E′·I + r′·I² = 𝒫u + 𝒫J $$
**Puissance utile** 𝒫<sub>u</sub> = E′·I : la fraction transformée en une forme autre que la chaleur (mécanique pour le moteur, chimique pour l'électrolyseur). **Puissance Joule** 𝒫<sub>J</sub> = r′·I² : elle élève la température du récepteur.
:::

::: figure La puissance reçue se partage entre la puissance utile et la chaleur perdue par effet Joule
<svg viewBox="0 0 350 160"><title>Bilan de puissance d'un récepteur actif : la puissance reçue se partage en puissance utile et chaleur</title><rect x="120" y="50" width="100" height="56" rx="8" fill="#e2f0ec" stroke="#0f172a" stroke-width="1.8"/><path d="M20 78 H110" fill="none" stroke="#0f172a" stroke-width="6"/><path d="M120.0 78.0 L108.0 82.5 L108.0 73.5 Z" fill="#0f172a"/><path d="M220 66 L290 34" fill="none" stroke="#0f6e56" stroke-width="4"/><path d="M300.0 29.4 L291.0 38.5 L287.2 30.3 Z" fill="#0f6e56"/><path d="M220 90 L290 122" fill="none" stroke="#c2410c" stroke-width="3"/><path d="M300.0 126.6 L287.2 125.7 L291.0 117.5 Z" fill="#c2410c"/><g font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="170.0" y="83.0" text-anchor="middle" fill="#0f172a">récepteur</text><text x="65.0" y="66.0" text-anchor="middle" fill="#0f172a">𝒫<tspan font-size="9" dy="3">e</tspan></text><text x="65.0" y="100.0" text-anchor="middle" fill="#0f172a">reçue</text><text x="292.0" y="18.0" text-anchor="middle" fill="#0f6e56">𝒫<tspan font-size="9" dy="3">u</tspan><tspan dy="-3"> utile</tspan></text><text x="288.0" y="148.0" text-anchor="middle" fill="#c2410c">𝒫<tspan font-size="9" dy="3">J</tspan><tspan dy="-3"> chaleur</tspan></text></g></svg>
:::

Sur la figure, les deux flèches sortantes sont les deux termes E′·I et r′·I² de la somme. Pendant une durée Δt (en s), on multiplie par Δt : énergie reçue W<sub>e</sub> = 𝒫<sub>e</sub>·Δt, énergie utile E<sub>u</sub> = E′·I·Δt, énergie thermique E<sub>th</sub> = r′·I²·Δt.

::: exemple Une heure d'électrolyse
1. Données : E′ = 2,4 V, r′ = 10 Ω, I = 0,75 A, pendant 1 h = 3 600 s.
2. Tension : U = 2,4 + 10 × 0,75 = 9,9 V ; puissance reçue : 𝒫<sub>e</sub> = 9,9 × 0,75 ≈ 7,43 W.
3. Énergie reçue : W<sub>e</sub> ≈ 7,43 × 3 600 ≈ 26 730 J.
4. Énergie chimique : E<sub>u</sub> = 2,4 × 0,75 × 3 600 = 6 480 J ; thermique : E<sub>th</sub> = 10 × 0,75² × 3 600 = 20 250 J.
5. Contrôle : 6 480 + 20 250 = 26 730 J.
:::

::: piege
**Erreur : prendre E′·I pour la puissance reçue, ou U·I pour la puissance utile.** La puissance reçue se calcule avec la tension aux bornes, U ; la puissance utile avec la f.c.é.m., E′. Et la durée se convertit en secondes avant de calculer une énergie en joules.
:::

::: propriete
**Réduire les pertes Joule** : fils de gros diamètre pour le moteur ; pour l'électrolyseur, électrodes de grande surface et rapprochées, dans des solutions concentrées. C'est une manière de diminuer r′.
:::

::: verifie À toi : les deux parts
Valeurs d'illustration : un moteur avec E′ = 9,0 V et r′ = 2,0 Ω est traversé par 1,5 A. Que valent 𝒫<sub>u</sub> et 𝒫<sub>J</sub> ?

---

𝒫<sub>u</sub> = 9,0 × 1,5 = 13,5 W et 𝒫<sub>J</sub> = 2,0 × 1,5² = 4,5 W ; leur somme, 18 W, est la puissance reçue.
:::

::: retenir
La puissance reçue U·I est la somme de la puissance utile E′·I et de la puissance Joule r′·I².
:::

## 🏁 Le rendement

Deux appareils reçoivent la même puissance, l'un en perd davantage en chaleur.
Comment comparer leur efficacité ?

::: definition
**Rendement ρ** — C'est le rapport de la puissance utile à la puissance totale consommée. C'est un nombre sans unité.
$$ ρ = E′·I / (U·I) = E′ / (E′ + r′·I) $$
:::

Comme r′ n'est jamais nulle, ρ < 1 en marche. Les moteurs électriques ont l'un des meilleurs rendements des machines : 0,90 est une bonne valeur moyenne.

::: exemple Les deux rendements du chapitre
1. Petit moteur : ρ = E′ / U = 5,49 / 6 ≈ 0,92.
2. Électrolyseur à 80 mA : ρ = 3,0 / 3,56 ≈ 0,84.
3. Sous forme de pourcentage, on lit 92 % et 84 % de l'énergie reçue rendue utile.
:::

::: piege
**Erreur : croire que le rendement est une constante de l'appareil.** ρ = E′ / (E′ + r′·I) dépend de I : pour un même E′ et un même r′, une intensité plus grande augmente la chute de tension et la part perdue en chaleur.
:::

::: propriete
**Cas limite** : moteur bloqué, E′ = 0, donc ρ = 0 : tout devient chaleur.
:::

::: verifie À toi : le rendement du moteur précédent
Valeurs d'illustration : E′ = 9,0 V, r′ = 2,0 Ω, I = 1,5 A. Calcule ρ.

---

U = 9,0 + 2,0 × 1,5 = 12 V ; ρ = 9,0 / 12 = 0,75, soit 75 %.
:::

::: retenir
Le rendement d'un récepteur actif est ρ = 𝒫u / 𝒫e = E′ / U, toujours inférieur à 1.
:::

> 🏆 Tu sais maintenant lire un moteur et une cuve comme un technicien : sa f.c.é.m., sa résistance interne et ce qu'il fait vraiment de l'énergie reçue.
