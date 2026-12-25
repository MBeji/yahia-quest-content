# 🔌 Les récepteurs passifs — quand la tension et le courant se répondent

> 💡 «Des anneaux de couleur sur un petit cylindre : pour qui sait les lire, ils disent à l'avance comment le courant va se comporter.»

Une carte électronique porte de nombreux **résistors** marqués d'anneaux colorés ; un sèche-cheveux chauffe grâce à une « résistance ». Ce chapitre répond à une question : comment un dipôle relie-t-il la tension à ses bornes et l'intensité qui le traverse ? Huit notions : les dipôles, le montage d'étude, la caractéristique, la symétrie et la diode, la loi d'Ohm, la mesure de R, le code des couleurs et la puissance dissipée. On suppose acquis l'intensité (en ampère), la tension (en volt), l'ampèremètre, le voltmètre et la puissance électrique 𝒫 = U·I.

## 🔋 Dipôles actifs et dipôles passifs

On branche un voltmètre aux bornes d'objets qui ne sont reliés à aucun circuit. Aux bornes d'un ensemble de deux piles rechargeables, il affiche 3,74 V. Aux bornes d'une lampe à incandescence, il n'affiche aucune tension, même sur son plus petit calibre.
Qu'est-ce qui sépare ces deux objets à deux bornes ?

::: definition
**Dipôle** — On appelle dipôle tout appareil, composant électronique ou montage électrique possédant deux pôles ou bornes.
Un **dipôle actif** est capable de fournir un courant électrique dans un circuit extérieur ; un **dipôle passif** n'en est pas capable.
:::

| Dipôle isolé | Tension lue au voltmètre | Famille |
| ------------ | ------------------------ | ------- |
| pile, batterie, alimentation stabilisée en marche | non nulle | actif |
| cellule photovoltaïque, génératrice de bicyclette | non nulle | actif |
| lampe à incandescence, diode LED, fer à repasser | nulle | passif |
| haut-parleur, rhéostat | nulle | passif |

Un dipôle est de plus **élémentaire** s'il se réduit à un seul composant (électrolyseur, lampe, diode LED) et **composé** s'il en comprend plusieurs (guirlande lumineuse, sèche-cheveux).

::: exemple Classer une guirlande et une génératrice de vélo
1. On compte les composants : la guirlande en réunit plusieurs, c'est un dipôle composé.
2. Isolée, elle n'affiche aucune tension : elle ne peut pas fournir de courant, elle est passive.
3. La génératrice de bicyclette en marche affiche une tension à ses bornes : elle peut fournir un courant, elle est active.
:::

::: piege
**Erreur : croire qu'un appareil qui éclaire ou qui chauffe est « actif ».** Le mot tente, car l'appareil fait quelque chose de visible. Mais, pour un dipôle, « actif » ne décrit pas l'effet produit : il dit que le dipôle peut **fournir un courant** à un circuit extérieur. Une lampe qui brille reçoit le courant, elle ne le fournit pas.
:::

::: propriete
**Tous les générateurs sont des dipôles actifs.**
Attention, le mot a deux emplois. **Dipôle actif** (ici) : il peut fournir un courant à un circuit extérieur. **Récepteur actif** (chapitre 1) : il transforme l'énergie électrique reçue en une autre forme que la chaleur ou la lumière, comme un moteur. Le chapitre 5 étudiera deux récepteurs actifs.
:::

::: verifie À toi : une cellule photovoltaïque et un fer à repasser
Une cellule photovoltaïque éclairée et un fer à repasser débranché : lequel est actif ?

---

La cellule éclairée affiche une tension et peut fournir un courant à un circuit : elle est active. Le fer débranché n'affiche aucune tension : il est passif.
:::

::: retenir
Un dipôle actif peut fournir un courant à un circuit extérieur, un dipôle passif ne le peut pas.
:::

## 🔬 Étudier un dipôle : grandeurs, montage, point de fonctionnement

On veut connaître le comportement d'une lampe D, branchée entre deux bornes A et B.
Que faut-il mesurer, et comment brancher les appareils ?

Deux grandeurs suffisent : la tension **U<sub>AB</sub>** entre les bornes, mesurée par un voltmètre **en dérivation**, et l'intensité **I**, la même en tout point du circuit, mesurée par un ampèremètre **en série**.

::: definition
**Point de fonctionnement** — On appelle point de fonctionnement d'un dipôle le couple de valeurs (I, U) de l'intensité du courant qui le traverse et de la tension mesurée entre ses bornes dans un état de fonctionnement donné.
:::

::: figure Ampèremètre en série avant A, voltmètre en dérivation entre A et B : la flèche U_AB va de B vers A, le courant I de A vers B
<svg viewBox="0 0 340 210"><title>Montage d'étude d'un dipôle D : ampèremètre en série, voltmètre en dérivation</title><path d="M50 190 V60 H320 V190 H50" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M140 60 V135 H270 V60" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="125" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="100" cy="60" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="170" y="48" width="70" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="205" cy="135" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="140" cy="60" r="3" fill="#0f172a"/><circle cx="270" cy="60" r="3" fill="#0f172a"/><path d="M134 60 L125.0 64.5 L125.0 55.5 Z" fill="#0f6e56"/><path d="M248 108 L162 108" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M162 108 L171.0 103.5 L171.0 112.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="50" y="130">G</text><text x="100" y="65">A</text><text x="205" y="65">D</text><text x="205" y="140">V</text><text x="140" y="48">A</text><text x="270" y="48">B</text><text x="128" y="80">I</text><text x="205" y="101">U<tspan font-size="9" dy="3">AB</tspan></text><text x="30" y="105">+</text><text x="30" y="152">−</text></g></svg>
:::

La figure traduit les notations : I est compté de A vers B, U<sub>AB</sub> est représentée par une flèche dirigée de B vers A.

Pour obtenir plusieurs points, il faut faire varier l'alimentation du dipôle. On peut placer un rhéostat **en série** (on règle alors I), ou utiliser un générateur de tension stabilisée réglable. Le montage ci-dessous, dit **potentiométrique**, règle la tension aux bornes de D.

::: figure Le rhéostat Rh a ses deux extrémités reliées au générateur ; le curseur alimente le dipôle D, et déplacer le curseur change la tension
<svg viewBox="0 0 340 230"><title>Montage potentiométrique : le curseur du rhéostat règle la tension aux bornes du dipôle D</title><path d="M40 50 H110 V70" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M40 50 V210 H320 V70 H290" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M110 170 V210" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="98" y="70" width="24" height="100" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M122 120 H150 V70 H220" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M123 120 L132.0 115.5 L132.0 124.5 Z" fill="#0f172a"/><circle cx="40" cy="130" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="175" cy="70" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="220" y="58" width="70" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M208 70 V140 H305 V70" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="256" cy="140" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="208" cy="70" r="3" fill="#0f172a"/><circle cx="305" cy="70" r="3" fill="#0f172a"/><circle cx="110" cy="210" r="3" fill="#0f172a"/><path d="M204 70 L195.0 74.5 L195.0 65.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="40" y="135">G</text><text x="175" y="75">A</text><text x="255" y="75">D</text><text x="256" y="145">V</text><text x="208" y="56">A</text><text x="305" y="56">B</text><text x="196" y="92">I</text><text x="84" y="124">Rh</text><text x="20" y="108">+</text><text x="20" y="160">−</text></g></svg>
:::

Sur cette figure, D n'est relié qu'au curseur et à la borne négative : la position du curseur fixe la tension U<sub>AB</sub> appliquée, de 0 (curseur à l'extrémité reliée à la borne −) à la tension du générateur (curseur à l'autre extrémité). Avec un rhéostat en série, on ne peut pas descendre jusqu'à 0.

::: exemple Relever un point de fonctionnement
1. On ferme l'interrupteur et on règle le curseur.
2. L'ampèremètre indique 300 mA, soit I = 0,30 A : on convertit avant tout calcul.
3. Le voltmètre indique U<sub>AB</sub> = 3,11 V.
4. Le point de fonctionnement est le couple (0,30 A ; 3,11 V), dans cet ordre.
:::

::: piege
**Erreur : brancher le voltmètre en série et l'ampèremètre en dérivation.** Les deux appareils se ressemblent, et l'on croit pouvoir les intervertir. Le voltmètre compare deux points : il se place aux bornes du dipôle. L'ampèremètre compte le courant qui passe : il se place sur le chemin de ce courant.
:::

::: methode
**Pour relever les points d'un dipôle** : faire valider le schéma et le montage par le professeur avant toute mise sous tension ; ampèremètre en série, voltmètre en dérivation ; régler ; noter I et U avec leurs unités ; recommencer pour au moins six réglages.
:::

::: verifie À toi : un autre réglage
On lit 50 mA et 0,25 V. Quel est le point de fonctionnement, avec I en ampère ?

---

50 mA = 0,050 A : le point de fonctionnement est (0,050 A ; 0,25 V), l'intensité en premier.
:::

::: retenir
Le point de fonctionnement est le couple (I, U) relevé avec l'ampèremètre en série et le voltmètre en dérivation.
:::

## 📈 La caractéristique d'un dipôle

On relève, pour une lampe à incandescence, les points de fonctionnement suivants (I compté de A vers B).

| I (mA) | 50 | 200 | 300 | 400 | 500 |
| ------ | -- | --- | --- | --- | --- |
| U (V) | 0,25 | 1,65 | 3,11 | 5,00 | 7,31 |

Recommencés dans les mêmes conditions, les relevés redonnent toujours les mêmes points. Comment représenter tout le comportement de la lampe d'un seul coup d'œil ?

::: definition
**Caractéristique** — La courbe U = f(I), avec I en abscisse, est la **caractéristique intensité-tension** du dipôle. La courbe I = g(U), avec U en abscisse, est sa **caractéristique tension-intensité**.
:::

On retourne ensuite la lampe, pour que le courant la traverse de B vers A, et l'on refait les mesures : on obtient des valeurs négatives. Avec cette convention, U<sub>BA</sub> = −U<sub>AB</sub> et I<sub>BA</sub> = −I<sub>AB</sub>.

::: figure La caractéristique intensité-tension de la lampe : les points noirs sont les mesures (dans les deux sens), la courbe les relie et passe par l'origine
<svg viewBox="0 0 340 280"><title>Caractéristique intensité-tension de la lampe, symétrique par rapport à l'origine</title><path d="M20 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M70 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M120 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M220 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M270 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M320 20 V260" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 260 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 230 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 200 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 170 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 110 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 80 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 50 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M20 20 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M14 140 L330 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M330 140 L321.0 144.5 L321.0 135.5 Z" fill="#0f172a"/><path d="M170 268 L170 12" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M170 12 L174.5 21.0 L165.5 21.0 Z" fill="#0f172a"/><path d="M45.0 249.6 C49.2 243.9 61.7 225.5 70.0 215.0 C78.3 204.5 86.7 195.0 95.0 186.7 C103.3 178.3 109.6 171.9 120.0 164.8 C130.4 157.6 149.2 147.9 157.5 143.8 C165.8 139.6 165.8 141.2 170.0 140.0 C174.2 138.8 174.2 140.4 182.5 136.2 C190.8 132.1 209.6 122.4 220.0 115.2 C230.4 108.1 236.7 101.7 245.0 93.3 C253.3 85.0 261.7 75.5 270.0 65.0 C278.3 54.5 290.8 36.1 295.0 30.4" fill="none" stroke="#0f6e56" stroke-width="2.4"/><circle cx="45" cy="249.65" r="3.2" fill="#0f172a"/><circle cx="70" cy="215" r="3.2" fill="#0f172a"/><circle cx="95" cy="186.65" r="3.2" fill="#0f172a"/><circle cx="120" cy="164.75" r="3.2" fill="#0f172a"/><circle cx="157.5" cy="143.75" r="3.2" fill="#0f172a"/><circle cx="182.5" cy="136.25" r="3.2" fill="#0f172a"/><circle cx="220" cy="115.25" r="3.2" fill="#0f172a"/><circle cx="245" cy="93.35" r="3.2" fill="#0f172a"/><circle cx="270" cy="65" r="3.2" fill="#0f172a"/><circle cx="295" cy="30.35" r="3.2" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="20" y="154">−0,6</text><text x="70" y="154">−0,4</text><text x="120" y="154">−0,2</text><text x="220" y="154">0,2</text><text x="270" y="154">0,4</text><text x="320" y="154">0,6</text><text x="157" y="264">−8</text><text x="157" y="204">−4</text><text x="157" y="84">4</text><text x="157" y="24">8</text><text x="318" y="131">I (A)</text><text x="196" y="18">U (V)</text><text x="178" y="154">0</text></g></svg>
:::

Sur la figure, chaque point noir est un couple (I, U) du tableau, ou son opposé obtenu après retournement ; la courbe les joint.

::: exemple Construire la caractéristique de la lampe
1. On place I en abscisse, en ampère (0,05 ; 0,20 ; 0,30 ; 0,40 ; 0,50), et U en ordonnée, en volt.
2. On marque les cinq points, puis les points obtenus lampe retournée, de signes opposés.
3. On joint les points par une courbe régulière passant par (0 ; 0) : sans courant, pas de tension.
4. Vraisemblance : l'intensité et la tension augmentent ensemble, sans valeur isolée.
:::

::: piege
**Erreur : échanger les deux axes, puis lire la courbe comme si de rien n'était.** Les deux courbes d'un même dipôle contiennent les mêmes points, mais pas dans le même ordre : sur U = f(I) on lit (I ; U), sur I = g(U) on lit (U ; I). Regarde les légendes des axes avant de lire.
:::

::: propriete
**Deux précautions.** Une caractéristique est reconstituée en joignant un nombre limité de points expérimentaux. Le constructeur fixe un domaine d'utilisation (valeur maximale de I, de U ou de 𝒫) qu'il ne faut pas dépasser.
:::

::: verifie À toi : lire le tableau
Quelle tension aux bornes de cette lampe pour une intensité de 400 mA comptée de B vers A ?

---

Lampe retournée, à 400 mA correspond la même valeur de 5,00 V, comptée de B vers A : U<sub>BA</sub> = 5,00 V, donc U<sub>AB</sub> = −5,00 V.
:::

::: retenir
La caractéristique intensité-tension est le graphe U = f(I) de tous les points de fonctionnement d'un dipôle.
:::

## ↔️ Dipôles symétriques et diode

On trace la caractéristique d'autres dipôles passifs. Celle d'un fil résistant, comme celle de la lampe, a la même allure des deux côtés de l'origine ; celle d'une diode, pas du tout.
Le sens du courant compte-t-il ?

::: definition
**Dipôle symétrique** — Un dipôle dont la caractéristique est symétrique par rapport à l'origine est un **dipôle symétrique** ; il se comporte de la même façon que le courant le traverse dans un sens ou dans l'autre. La lampe, le fil résistant et la varistance sont symétriques.
La **diode** ne l'est pas : elle conduit bien quand son **anode** est du côté du pôle (+) du générateur (**sens direct** ou passant), et bloque pratiquement le courant dans l'autre sens (**sens inverse** ou non passant).
:::

::: figure La même diode dans les deux sens : dans le sens passant le courant circule, retournée elle le bloque
<svg viewBox="0 0 340 186"><title>Diode en sens passant puis en sens non passant</title><path d="M25 50 H140 V140 H25 V50" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="25" cy="95" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M71 40 L91 50 L71 60 Z" fill="#0f172a"/><path d="M91 39 V61" fill="none" stroke="#0f172a" stroke-width="2.4"/><rect x="57" y="129" width="50" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M100 35 L130 35" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M130 35 L121.0 39.5 L121.0 30.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="25" y="100">G</text><text x="8" y="76">+</text><text x="8" y="122">−</text><text x="82" y="145">R</text><text x="115" y="27">I</text><text x="82" y="176">passant</text></g><path d="M200 50 H315 V140 H200 V50" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="200" cy="95" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M268 40 L248 50 L268 60 Z" fill="#0f172a"/><path d="M248 39 V61" fill="none" stroke="#0f172a" stroke-width="2.4"/><rect x="232" y="129" width="50" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="200" y="100">G</text><text x="183" y="76">+</text><text x="183" y="122">−</text><text x="257" y="145">R</text><text x="257" y="27">I = 0</text><text x="257" y="176">non passant</text></g></svg>
:::

Sur la figure, la pointe du triangle indique le sens dans lequel le courant peut passer, et le trait marque la cathode.

::: figure Allure de la caractéristique tension-intensité d'une diode : courant nul à gauche, montée presque verticale vers 0,8 V
<svg viewBox="0 0 340 232"><title>Allure de la caractéristique tension-intensité d'une diode</title><path d="M14 200 L325 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M325 200 L316.0 204.5 L316.0 195.5 Z" fill="#0f172a"/><path d="M120 225 L120 14" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M120 14 L124.5 23.0 L115.5 23.0 Z" fill="#0f172a"/><path d="M40 196 V204" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M200 196 V204" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M280 196 V204" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M116 115 H124" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M116 30 H124" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M20 200 H230 C256 200 264 179.6 270 132 L280 30" fill="none" stroke="#0f6e56" stroke-width="2.6"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="40" y="218">−0,4</text><text x="200" y="218">0,4</text><text x="280" y="218">0,8</text><text x="98" y="119">500</text><text x="94" y="34">1000</text><text x="312" y="188">U (V)</text><text x="154" y="18">I (mA)</text><text x="108" y="214">0</text></g></svg>
:::

Cette courbe est tracée en I = g(U) : la partie plate, à gauche, correspond au courant bloqué.

La **diode idéale** est un dipôle dissymétrique équivalent à une résistance nulle dans le sens passant (interrupteur fermé) et infinie dans le sens non passant (interrupteur ouvert). En réalité, quelques microampères passent en inverse, et il ne faut pas dépasser la tension inverse maximale (400 V couramment).

::: exemple Décider si une diode idéale laisse passer
1. On repère le pôle (+) du générateur et le côté de la diode qui lui fait face.
2. Si c'est l'anode, la diode est passante : elle équivaut à un interrupteur fermé, le courant circule.
3. Si c'est la cathode, elle est non passante : interrupteur ouvert, I = 0.
4. Contrôle : en retournant seulement la diode, on passe d'un cas à l'autre, ce qui n'arrive pas avec une lampe.
:::

::: piege
**Erreur : juger la symétrie sur un seul côté de la courbe.** Une courbe qui passe par l'origine peut très bien être dissymétrique, comme celle de la diode. Il faut que, pour chaque point (I ; U), le point (−I ; −U) soit aussi sur la courbe.
:::

::: propriete
**Conséquence.** Le sens du courant n'a aucun effet sur le fonctionnement d'un dipôle symétrique : on peut le brancher dans les deux sens. Une diode se branche dans un sens précis.
:::

::: verifie À toi : une varistance
La caractéristique d'une varistance passe par le point (30 mA ; 11 V), valeur approchée. Quel autre point en déduit-on, et pourquoi ?

---

La varistance est symétrique : la courbe passe aussi par (−30 mA ; −11 V). Le point opposé par rapport à l'origine change les deux signes à la fois.
:::

::: retenir
Un dipôle symétrique fonctionne pareil dans les deux sens ; une diode conduit dans le sens direct et bloque dans le sens inverse.
:::

## ⚖️ Le conducteur ohmique et la loi d'Ohm

Parmi ces caractéristiques, celle d'un fil résistant a une allure remarquable : c'est un segment de droite qui passe par l'origine.
Que dit cette droite sur le lien entre U et I ?

::: definition
**Conducteur ohmique (résistor)** — Un dipôle dont la caractéristique est un segment de droite passant par l'origine est appelé **conducteur ohmique** ou **résistor**. Le quotient constant U<sub>AB</sub> / I<sub>AB</sub> est sa **résistance** R.
:::

::: figure Fil résistant : la droite passe par l'origine et par le point (0,2 A ; 10 V), dont le quotient 10 / 0,2 donne 50 Ω
<svg viewBox="0 0 340 255"><title>Caractéristique d'un conducteur ohmique de résistance 50 ohms</title><path d="M70 25 V235" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M120 25 V235" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M220 25 V235" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M270 25 V235" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M40 205 H300" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M40 167.5 H300" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M40 92.5 H300" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M40 55 H300" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M25 130 L325 130" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M325 130 L316.0 134.5 L316.0 125.5 Z" fill="#0f172a"/><path d="M170 248 L170 14" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M170 14 L174.5 23.0 L165.5 23.0 Z" fill="#0f172a"/><path d="M45 223.75 L295 36.25" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M270 130 V55 H170" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="270" cy="55" r="3" fill="#0f172a"/><circle cx="70" cy="205" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="70" y="145">−0,2</text><text x="120" y="145">−0,1</text><text x="220" y="145">0,1</text><text x="270" y="145">0,2</text><text x="155" y="59">10</text><text x="155" y="96.5">5</text><text x="188" y="209">−10</text><text x="186" y="171.5">−5</text><text x="318" y="120">I (A)</text><text x="196" y="20">U (V)</text><text x="179" y="144">0</text></g></svg>
:::

La figure le montre : quand I double, U double aussi. U et I sont proportionnelles et toujours de même signe, et R = 50 Ω est le coefficient directeur de la droite.

**Loi d'Ohm relative à un conducteur ohmique** : la tension U<sub>AB</sub> aux bornes d'un conducteur ohmique est égale au produit de sa résistance R par l'intensité I<sub>AB</sub> qui le traverse de A vers B.

$$ U_{AB} = R × I_{AB} $$

U en volt (V), R en ohm (Ω), I en ampère (A). L'**ohm** est la résistance d'un conducteur qui, soumis à une tension de 1 V, est traversé par une intensité de 1 A.

::: figure Les deux symboles du résistor (rectangle et ligne brisée) et les flèches : U_AB va de B vers A quand I va de A vers B
<svg viewBox="0 0 340 212"><title>Deux symboles du résistor et flèches des conventions</title><path d="M20 70 H110 M190 70 H320" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="110" y="58" width="80" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="55" cy="70" r="3" fill="#0f172a"/><circle cx="255" cy="70" r="3" fill="#0f172a"/><path d="M92 70 L83.0 74.5 L83.0 65.5 Z" fill="#0f6e56"/><path d="M225 110 L75 110" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M75 110 L84.0 105.5 L84.0 114.5 Z" fill="#0f6e56"/><g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="55" y="56">A</text><text x="255" y="56">B</text><text x="150" y="75">R</text><text x="90" y="52">I</text><text x="150" y="130">U<tspan font-size="9" dy="3">AB</tspan><tspan dy="-3"> = R · I</tspan></text></g><path d="M20 170 H105 L112 158 L126 182 L140 158 L154 182 L168 158 L182 182 L189 170 H320" fill="none" stroke="#0f172a" stroke-width="1.8"/><g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="150" y="200">R</text></g></svg>
:::

Sur le schéma du haut, le courant va de A vers B : la formule s'applique telle quelle avec U<sub>AB</sub> et I<sub>AB</sub>.

::: exemple Trois situations, trois raisonnements
1. R = 5 Ω, courant de 1,5 A de M vers N : U<sub>MN</sub> = R·I<sub>MN</sub> = 5 × 1,5 = 7,5 V.
2. R = 5 Ω, courant de 2,5 A de B vers A : U<sub>BA</sub> = R·I<sub>BA</sub> = 5 × 2,5 = 12,5 V, donc U<sub>AB</sub> = −12,5 V.
3. R = 6 Ω, U<sub>CD</sub> = −18 V : la tension est négative, le courant circule donc de D vers C, avec I<sub>DC</sub> = U<sub>DC</sub> / R = 18 / 6 = 3 A.
:::

::: piege
**Erreur : appliquer U = R·I avec une seule valeur de R à la lampe.** Ses quotients U / I valent 5 ; 8,25 ; environ 10,4 ; 12,5 ; environ 14,6 Ω : ils changent d'un point à l'autre. La lampe n'est pas un conducteur ohmique ; sa courbe n'est pas une droite.
:::

::: methode
**Reconnaître un conducteur ohmique** : la caractéristique doit être à la fois une **droite** et passer par **l'origine**. Une droite qui coupe l'axe des tensions ailleurs qu'en 0 ne convient pas.
On en déduit U = R·I et R = U / I ; et, pour trouver l'intensité, I = U / R.
:::

::: verifie À toi : un résistor de 33 Ω
Un courant de 200 mA traverse un résistor de 33 Ω de B vers A. Que vaut U<sub>AB</sub> ? (valeurs d'illustration)

---

I<sub>BA</sub> = 0,200 A, donc U<sub>BA</sub> = 33 × 0,200 = 6,6 V. Comme U<sub>AB</sub> = −U<sub>BA</sub>, on a U<sub>AB</sub> = −6,6 V.
:::

::: retenir
Pour un conducteur ohmique, U<sub>AB</sub> = R·I<sub>AB</sub> : sa caractéristique est une droite passant par l'origine.
:::

## 📏 Déterminer la valeur d'une résistance

On a devant soi un résistor inconnu.
Comment obtenir R, avec ou sans générateur ?

Trois voies existent : la **mesure directe** à l'ohmmètre, la **mesure indirecte** par un couple (U, I), et la **lecture directe** (inscription en clair ou code des couleurs, notion suivante).

::: definition
**Mesure indirecte** — Elle consiste à relever un couple (U, I), puis à calculer R = U / I.
:::

| Couple relevé | R calculée |
| ------------- | ---------- |
| 12 V et 150 mA | 80 Ω |
| 15 V et 185 mA | environ 81,1 Ω |

::: exemple Combiner deux mesures
1. On convertit : 150 mA = 0,150 A et 185 mA = 0,185 A.
2. R = 12 / 0,150 = 80 Ω.
3. R' = 15 / 0,185 ≈ 81,1 Ω.
4. L'écart vient de l'imprécision des mesures : on prend la moyenne, (80 + 81,1) / 2 ≈ 80,5 Ω.
:::

À l'ohmmètre, la valeur s'affiche directement. À l'intérieur, une pile de l'appareil fait passer un courant dans la résistance à mesurer, et l'appareil traduit l'intensité en ohm.

::: piege
**Erreur : mesurer à l'ohmmètre un résistor resté sous tension ou en dérivation sur d'autres circuits.** Cela paraît plus rapide que de le retirer. L'appareil affiche alors une valeur qui n'est pas celle du résistor, et il peut être abîmé. On coupe le courant et on isole le résistor.
:::

::: methode
**Choisir** : à l'ohmmètre, sur un résistor hors tension et isolé ; par R = U / I, avec plusieurs couples et une moyenne ; sur un graphique, par le coefficient directeur de la droite U = f(I). Sur une courbe I = g(U), la pente vaut I / U : R en est l'inverse.
:::

::: verifie À toi : un seul couple
Un résistor est parcouru par 40 mA sous 3,0 V. Calcule R. (valeurs d'illustration)

---

40 mA = 0,040 A, donc R = U / I = 3,0 / 0,040 = 75 Ω. La conversion précède la division.
:::

::: retenir
R se mesure à l'ohmmètre hors tension, ou se calcule par R = U / I à partir d'un couple (I, U).
:::

## 🌈 Le code des couleurs

Sur un résistor à cinq anneaux, on voit : rouge, jaune, rouge, marron, puis un anneau marron un peu écarté.
Que vaut sa résistance ?

::: definition
**Code des couleurs** — Les premiers anneaux donnent les chiffres significatifs, le suivant le **multiplicateur**, et le dernier, écarté, la **tolérance** (l'écart permis, en pourcentage).
:::

| Couleur | Chiffre | Multiplicateur | Tolérance |
| ------- | ------- | -------------- | --------- |
| noir | 0 | × 1 | |
| marron | 1 | × 10 | 1 % |
| rouge | 2 | × 10² | 2 % |
| orangé | 3 | × 10³ | |
| jaune | 4 | × 10⁴ | |
| vert | 5 | × 10⁵ | |
| bleu | 6 | × 10⁶ | |
| violet | 7 | | |
| gris | 8 | | |
| blanc | 9 | | |
| doré | | × 10⁻¹ | 5 % |
| argenté | | × 10⁻² | 10 % |

Sans anneau de tolérance, la tolérance est de 20 %. Les résistors les plus courants n'ont que **4 anneaux** : deux chiffres, un multiplicateur, une tolérance.

::: figure Les trois premiers anneaux donnent les chiffres 2, 4, 2 ; le quatrième multiplie par 10 ; le dernier, écarté, donne la tolérance
<svg viewBox="0 0 340 160"><title>Résistor à cinq anneaux : rouge, jaune, rouge, marron, marron</title><path d="M15 80 H75 M265 80 H325" fill="none" stroke="#0f172a" stroke-width="2.4"/><rect x="75" y="50" width="190" height="60" rx="14" fill="#f5e0b7" stroke="#0f172a" stroke-width="1.8"/><rect x="95" y="51" width="13" height="58" fill="#dc2626"/><rect x="120" y="51" width="13" height="58" fill="#facc15"/><rect x="145" y="51" width="13" height="58" fill="#dc2626"/><rect x="170" y="51" width="13" height="58" fill="#78350f"/><rect x="230" y="51" width="13" height="58" fill="#78350f"/><path d="M101.5 110 V132" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M126.5 110 V132" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M151.5 110 V132" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M176.5 110 V132" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M236.5 110 V132" fill="none" stroke="#94a3b8" stroke-width="1"/><g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="101.5" y="147">2</text><text x="126.5" y="147">4</text><text x="151.5" y="147">2</text><text x="176.5" y="147">×10</text><text x="236.5" y="147">1 %</text></g><path d="M95 40 V34 H158 V40" fill="none" stroke="#0f172a" stroke-width="1.2"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="126" y="26">chiffres</text><text x="196" y="44">multiplicateur</text><text x="262" y="26">tolérance</text></g><path d="M236 32 V49 M181 46 V49" fill="none" stroke="#94a3b8" stroke-width="1"/></svg>
:::

Sur la figure, l'anneau de tolérance est à part : il indique dans quel sens lire.

::: exemple Décoder rouge, jaune, rouge, marron, marron
1. Chiffres significatifs : rouge 2, jaune 4, rouge 2, soit 242.
2. Multiplicateur marron : × 10, donc R = 242 × 10 = 2420 Ω.
3. Tolérance marron : 1 % de 2420, soit environ 24 Ω.
4. R = (2420 ± 24) Ω : la valeur réelle est comprise entre 2396 Ω et 2444 Ω.
:::

::: piege
**Erreur : lire le multiplicateur comme un chiffre de plus.** Avec rouge, rouge, rouge, on écrit « 222 », alors que le troisième anneau d'un résistor à 4 anneaux multiplie : 22 × 10² = 2200 Ω.
:::

::: methode
**Lire** : placer l'anneau de tolérance à droite ; écrire les chiffres ; appliquer le multiplicateur ; calculer l'intervalle permis. Cas limite : l'anneau noir en multiplicateur ne change rien (× 1).
:::

::: verifie À toi : un résistor à quatre anneaux
Anneaux : bleu, gris, marron, doré. Donne R et l'intervalle permis. (valeurs d'illustration)

---

Bleu 6, gris 8, multiplicateur marron × 10 : R = 680 Ω. Doré : 5 %, soit 34 Ω ; R est entre 646 Ω et 714 Ω.
:::

::: retenir
Chiffres, puis multiplicateur, puis tolérance : le code des couleurs donne R et son intervalle.
:::

## 🔥 La puissance dissipée par effet Joule

Un résistor parcouru par un courant chauffe.
Quelle puissance dissipe-t-il, et jusqu'où peut-on aller sans l'abîmer ?

Dans un conducteur ohmique, la puissance électrique 𝒫 = U·I est **intégralement dissipée par effet Joule**.

::: definition
**Puissance dissipée** — En remplaçant U par R·I, ou I par U / R, on obtient trois écritures équivalentes.

$$ 𝒫 = U × I = R × I² = U² / R $$

𝒫 en watt (W), U en volt, I en ampère, R en ohm. 𝒫 doit rester inférieure à la **puissance maximale admissible** donnée par le constructeur.
:::

::: exemple Un résistor de 100 Ω, 1 W
1. Sous U = 5 V : 𝒫 = U² / R = 25 / 100 = 0,25 W, inférieure à 1 W : pas de danger.
2. La limite est atteinte quand R·I² = 1 W, soit I² = 1 / 100 = 0,01 et I = 0,1 A = 100 mA.
3. La tension correspondante est U = R·I = 100 × 0,1 = 10 V.
4. Contrôle : U·I = 10 × 0,1 = 1 W.
:::

::: figure Sur la droite U = 100 × I, la partie pleine est permise ; au-delà de 100 mA et 10 V, le résistor dépasse 1 W
<svg viewBox="0 0 340 225"><title>Zone de fonctionnement permise d'un résistor de 100 ohms et 1 watt</title><path d="M145 30 V200" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M245 30 V200" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M45 140 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M45 80 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M45 20 H320" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M45 200 L328 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M328 200 L319.0 204.5 L319.0 195.5 Z" fill="#0f172a"/><path d="M45 200 L45 14" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M45 14 L49.5 23.0 L40.5 23.0 Z" fill="#0f172a"/><rect x="45" y="80" width="200" height="120" fill="#0f6e56" opacity="0.12"/><path d="M45 200 L245 80" fill="none" stroke="#0f6e56" stroke-width="2.8"/><path d="M245 80 L305 44" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/><circle cx="245" cy="80" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="145" y="216">50</text><text x="245" y="216">100</text><text x="32" y="144">5</text><text x="32" y="84">10</text><text x="32" y="24">15</text><text x="312" y="188">I (mA)</text><text x="70" y="18">U (V)</text><text x="34" y="214">0</text><text x="279" y="90">1 W</text></g></svg>
:::

Sur la figure, la zone ombrée marque les limites 100 mA et 10 V ; le résistor fonctionne sur la partie pleine de la droite.

Un résistor sert aussi à **protéger** un composant : en série avec une diode LED rouge (1,8 V ; 20 mA) sur un générateur de 6 V, il supporte 6 − 1,8 = 4,2 V. La résistance qui donnerait exactement 20 mA est 4,2 / 0,020 = 210 Ω ; on prend 220 Ω, un peu plus grande, pour ne pas dépasser 20 mA.

::: piege
**Erreur : écrire 𝒫 = R·I.** Le produit R·I est la tension U, en volt. La puissance est U·I, donc R·I × I = R·I² : le carré est indispensable.
:::

::: methode
**Vérifier un résistor** : choisir l'écriture qui utilise les données (U et R : U² / R ; R et I : R·I²) ; convertir ; comparer à la puissance maximale. Les valeurs limites sont I = √(𝒫 max / R) et U = √(𝒫 max × R). En électronique, cet échauffement est un effet secondaire nuisible.
:::

::: verifie À toi : un résistor de 50 Ω sous 10 V
Quelle puissance dissipe-t-il ? Un modèle de 1 W convient-il ? (valeurs d'illustration)

---

𝒫 = U² / R = 10² / 50 = 100 / 50 = 2,0 W. Elle dépasse 1 W : ce modèle ne convient pas.
:::

::: retenir
Un résistor dissipe 𝒫 = U·I = R·I² = U²/R, à garder sous la puissance maximale admissible.
:::

> 🏆 Tu sais désormais lire une caractéristique, appliquer la loi d'Ohm, décoder des anneaux et protéger un résistor. Prochaine étape : les assembler.
