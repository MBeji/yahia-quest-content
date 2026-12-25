# 🔋 Le dipôle générateur — ce qu'il promet à vide, ce qu'il donne en charge

> 💡 «Une pile marquée 4,5 V ne livre pas 4,5 V à tous les coups : ce qu'elle promet et ce qu'elle donne, c'est toute une histoire.»

Devant un champ d'éoliennes, une question se pose : que fait chaque machine, et comment les réunir pour alimenter des habitations ? Ce chapitre étudie le **générateur** en courant continu en huit notions : sa fonction, les modèles idéaux, la caractéristique d'une pile, la loi d'Ohm, le bilan d'énergie, puis les associations en série, en parallèle et en opposition. On suppose acquis l'intensité, la tension, la puissance électrique, l'effet Joule et la loi d'Ohm d'un résistor.

## ⚡ Un convertisseur d'énergie et sa force électromotrice

On ouvre une pile plate épuisée : ses cylindres de zinc sont rongés et laissent échapper un liquide. La pile a consommé du zinc dans des réactions chimiques.
Que contenait-elle donc : de l'électricité en réserve, ou autre chose ?

::: definition
**Générateur électrique** — Un générateur électrique est un convertisseur d'énergie qui transforme en énergie électrique une autre forme d'énergie.
En courant continu, on appelle **force électromotrice E (f.é.m.)** d'un générateur la tension positive mesurée entre ses bornes lorsqu'il ne débite aucun courant.
:::

Un dipôle générateur a deux bornes : **P** (+) et **N** (−). La tension **U<sub>PN</sub>** est représentée par une flèche dirigée de N vers P.

::: figure Le symbole du générateur : le trait court et épais est la borne N (−), le trait long et fin la borne P (+) ; la flèche de U_PN va de N vers P
<svg viewBox="0 0 340 120"><title>Symbole d'un générateur à courant continu et flèche U_PN</title><path d="M40 55 H166 M174 55 H300" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M166 47 V63" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M174 35 V75" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="55" r="3" fill="#0f172a"/><circle cx="270" cy="55" r="3" fill="#0f172a"/><path d="M95 98 L245 98" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M245 98 L236.0 102.5 L236.0 93.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="70" y="40">N (−)</text><text x="270" y="40">P (+)</text><text x="170" y="115">U<tspan font-size="9" dy="3">PN</tspan></text></g></svg>
:::

| Générateur | Énergie convertie en énergie électrique |
| ---------- | --------------------------------------- |
| pile, batterie d'accumulateurs | chimique |
| génératrice de bicyclette, éolienne | mécanique |
| panneau photovoltaïque | rayonnante (solaire) |

On distingue les générateurs à **courant continu** (pile, batterie) et à **courant alternatif** (génératrice de bicyclette, prise du secteur). La suite ne traite que du courant continu. Une pile ordinaire usée ne se recharge pas : on la confie à la récupération. Un **accumulateur**, lui, est rechargeable, car ses réactions chimiques sont réversibles : « recharger », c'est régénérer de l'énergie chimique, non entasser des charges électriques.

::: exemple Lire ce que dit un voltmètre (valeurs d'illustration)
1. On branche un voltmètre seul aux bornes d'une pile neuve : il affiche 4,6 V. Aucun courant n'est débité.
2. Cette tension est donc la f.é.m. : E = 4,6 V.
3. On relie une lampe : le voltmètre affiche 3,9 V. La pile débite ; cette valeur n'est pas E.
:::

::: piege
**Erreur : croire qu'une pile est un réservoir d'électricité.** Le mot « charge » y pousse. Une pile est un réservoir d'**énergie chimique**, qu'elle convertit en énergie électrique pendant qu'elle débite.
:::

::: propriete
**Vocabulaire.** Un générateur est un **dipôle actif** : il peut fournir un courant à un circuit. Ne le confonds pas avec un **récepteur actif** (moteur, électrolyseur), qui reçoit l'énergie électrique et en transforme une partie autrement qu'en chaleur.
:::

::: verifie À toi : une batterie au repos puis en service (valeurs d'illustration)
Une batterie reliée seulement à un voltmètre donne 12,6 V ; phares allumés, elle donne 12,1 V. Que vaut sa f.é.m. ?

---

E = 12,6 V : c'est la tension mesurée quand la batterie ne débite aucun courant.
:::

::: retenir
Un générateur convertit une autre forme d'énergie en énergie électrique ; sa f.é.m. est sa tension à vide.
:::

## 🎯 Les deux générateurs idéaux

On alimente une lampe par une alimentation stabilisée, puis on ferme une seconde branche contenant un rhéostat : l'éclat de la lampe ne change pratiquement pas.
La tension dépend-elle alors de l'intensité débitée ?

::: definition
**Générateur de tension idéal** — sa tension aux bornes reste constante et égale à sa f.é.m. E quelle que soit l'intensité qu'il débite : **U<sub>PN</sub> = E**, et sa résistance interne est nulle.
**Générateur de courant (idéal)** — il fournit une intensité constante **I₀** quel que soit le récepteur : **I = I₀**, et sa résistance interne est infinie.
:::

::: figure En repère U = f(I), le générateur de tension idéal donne une droite horizontale à l'ordonnée E, le générateur de courant idéal une droite verticale à l'abscisse I₀
<svg viewBox="0 0 340 185"><title>Caractéristiques U = f(I) d'un générateur de tension idéal et d'un générateur de courant idéal</title><path d="M30 150 L160 150" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M160 150 L151.0 154.5 L151.0 145.5 Z" fill="#0f172a"/><path d="M30 150 L30 25" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M30 25 L34.5 34.0 L25.5 34.0 Z" fill="#0f172a"/><path d="M200 150 L330 150" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M330 150 L321.0 154.5 L321.0 145.5 Z" fill="#0f172a"/><path d="M200 150 L200 25" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M200 25 L204.5 34.0 L195.5 34.0 Z" fill="#0f172a"/><path d="M30 70 H140" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M280 150 V40" fill="none" stroke="#0f6e56" stroke-width="2.6"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="17" y="74">E</text><text x="280" y="168">I<tspan font-size="9" dy="3">0</tspan></text><text x="152" y="166">I</text><text x="322" y="166">I</text><text x="42" y="22">U</text><text x="212" y="22">U</text><text x="22" y="166">0</text><text x="192" y="166">0</text><text x="95" y="182">tension idéale</text><text x="260" y="182">courant idéal</text></g></svg>
:::

L'alimentation stabilisée et la batterie d'accumulateurs peuvent être considérées comme des générateurs de tension idéaux, tant que l'intensité reste inférieure à une limite I<sub>max</sub>. Le générateur de courant, lui, n'est utilisable que tant que la tension reste inférieure à U<sub>max</sub>. Sur les schémas, le générateur de tension est un cercle traversé par le trait du circuit ; le générateur de courant, un cercle barré d'un trait perpendiculaire au circuit.

::: exemple Comparer les deux sous une même charge qui change (valeurs d'illustration)
1. Générateur de tension idéal, E = 9,0 V, sur un résistor de 30 Ω : U = 9,0 V et I = 9,0 / 30 = 0,30 A.
2. Avec 90 Ω : U reste 9,0 V, et I devient 9,0 / 90 = 0,10 A.
3. Générateur de courant, I₀ = 0,30 A, sur 30 Ω : I = 0,30 A et U = 30 × 0,30 = 9,0 V.
4. Le même sur 90 Ω : I reste 0,30 A et U devient 90 × 0,30 = 27 V. Il faut que U<sub>max</sub> dépasse 27 V.
:::

::: piege
**Erreur : croire qu'un « générateur » donne toujours la même intensité.** Un générateur de tension idéal impose la tension ; l'intensité dépend alors du récepteur. C'est le générateur de courant qui impose I.
:::

::: propriete
**Modèle, pas objet parfait.** « Idéal » est valable dans un domaine : I < I<sub>max</sub> pour la tension, U < U<sub>max</sub> pour le courant.
:::

::: verifie À toi : une alimentation réglée sur 6,0 V
Considérée comme idéale, elle débite 0,20 A puis 0,80 A (valeurs d'illustration). Quelles tensions mesure-t-on ?

---

6,0 V dans les deux cas : la tension d'un générateur de tension idéal ne dépend pas de l'intensité débitée.
:::

::: retenir
Générateur de tension idéal : U = E ; générateur de courant idéal : I = I₀.
:::

## 📉 La caractéristique d'un générateur réel

Une pile plate neuve donne 4,52 V à vide. Une lampe branchée, on lit 3,6 V ; une seconde branche fermée, l'éclat faiblit et la tension baisse encore.
Comment la tension suit-elle l'intensité ?

::: definition
**Générateur de tension réel** — sa tension disponible aux bornes U<sub>PN</sub> est inférieure à la f.é.m. E et diminue quand l'intensité qu'il débite augmente.
La pente de la partie droite de sa caractéristique, prise en valeur absolue, est homogène à une résistance : c'est la **résistance interne r** (en Ω).
:::

On relève la caractéristique avec le montage ci-dessous, en faisant varier l'intensité au rhéostat.

::: figure Le voltmètre est aux bornes du générateur ; l'ampèremètre, le rhéostat Rh, la lampe L et l'interrupteur K₂ sont en série
<svg viewBox="0 0 340 210"><title>Montage d'étude : voltmètre aux bornes du générateur, ampèremètre, rhéostat, lampe et interrupteur en série</title><path d="M40 50 H305 V170 H190 M160 170 H40 V50" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M110 50 V170" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="32" y="98" width="16" height="24" fill="#ffffff"/><path d="M26 103 H54" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M33 117 H47" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="110" cy="110" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="160" cy="50" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="200" y="39" width="58" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M205 72 L254 28" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M254 28 L250.3 37.4 L244.3 30.7 Z" fill="#0f172a"/><circle cx="305" cy="110" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M295.8 100.8 L314.2 119.2 M295.8 119.2 L314.2 100.8" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="160" cy="170" r="3" fill="#0f172a"/><circle cx="190" cy="170" r="3" fill="#0f172a"/><path d="M160 170 L186 154" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="50" r="3" fill="#0f172a"/><circle cx="110" cy="170" r="3" fill="#0f172a"/><path d="M64 160 L64 62" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M64 62 L68.5 71.0 L59.5 71.0 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="18" y="95">P</text><text x="18" y="130">N</text><text x="110" y="115">V</text><text x="160" y="55">A</text><text x="229" y="92">Rh</text><text x="280" y="115">L</text><text x="175" y="192">K₂</text><text x="81" y="115">U<tspan font-size="9" dy="3">PN</tspan></text></g></svg>
:::

::: figure Caractéristique d'une pile (valeurs d'illustration) : droite décroissante MN, puis courbe NH ; le pointillé prolonge la droite jusqu'à l'axe des intensités
<svg viewBox="0 0 340 246"><title>Caractéristique d'une pile : partie droite MN puis partie courbe NH</title><path d="M115 30 V220" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M180 30 V220" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M245 30 V220" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M310 30 V220" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 182 H310" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 144 H310" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 106 H310" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 68 H310" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 30 H310" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M50 220 L326 220" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M326 220 L317.0 224.5 L317.0 215.5 Z" fill="#0f172a"/><path d="M50 220 L50 14" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M50 14 L54.5 23.0 L45.5 23.0 Z" fill="#0f172a"/><path d="M50 49.0 L180 140.2" fill="none" stroke="#0f6e56" stroke-width="2.8"/><path d="M180 140.2 Q219 167.6 245 220" fill="none" stroke="#0f6e56" stroke-width="2.8"/><path d="M180 140.2 L293.75 220" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="50" cy="49.0" r="3" fill="#0f172a"/><circle cx="180" cy="140.2" r="3" fill="#0f172a"/><circle cx="245" cy="220" r="3" fill="#0f172a"/><circle cx="293.75" cy="220" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="62" y="40">M</text><text x="188" y="131">N</text><text x="255" y="212">H</text><text x="36" y="186">1</text><text x="36" y="148">2</text><text x="36" y="110">3</text><text x="36" y="72">4</text><text x="32" y="51">4,5</text><text x="115" y="236">1</text><text x="180" y="236">2</text><text x="239" y="236">I<tspan font-size="9" dy="3">max</tspan></text><text x="293.75" y="236">I<tspan font-size="9" dy="3">cc</tspan></text><text x="40" y="236">0</text><text x="318" y="208">I (A)</text><text x="78" y="20">U (V)</text></g></svg>
:::

Sur la figure, la partie **MN** est une droite partant de M, où U = E : un générateur dont on ne considère qu'une portion de droite affine est un **générateur linéaire**, caractérisé par le couple (E, r). Au-delà de N, la caractéristique n'est plus linéaire et la pile chauffe excessivement. Ordres de grandeur de r : 0,5 à 3 Ω pour une pile ordinaire, 0,01 Ω pour une batterie d'accumulateurs, de l'ordre du millième d'ohm pour une alimentation stabilisée.

::: exemple Exploiter la droite de la figure (valeurs d'illustration)
1. On choisit deux points de MN : (0 A ; 4,5 V) et (2,0 A ; 2,1 V).
2. r = |(U₂ − U₁) / (I₂ − I₁)| = |(2,1 − 4,5) / (2,0 − 0)| = 2,4 / 2,0 = 1,2 Ω.
3. E est l'ordonnée à l'origine : E = 4,5 V.
4. Vraisemblance : 1,2 Ω est bien dans la fourchette d'une pile ordinaire.
:::

::: piege
**Erreur : calculer r en divisant U par I en un seul point.** Au point N, U / I = 2,1 / 2,0 ≈ 1,05 Ω : ce n'est pas r. La droite ne passe pas par l'origine, il faut deux points et une **différence**.
:::

::: propriete
**Domaine.** Le couple (E, r) ne décrit que la partie droite : on ne l'applique pas à la partie courbe NH.
:::

::: verifie À toi : deux relevés d'une pile (valeurs d'illustration)
Partie droite : (0,20 A ; 4,3 V) et (1,0 A ; 3,5 V). Que valent r et E ?

---

r = (4,3 − 3,5) / (1,0 − 0,20) = 0,8 / 0,8 = 1,0 Ω. Puis E = 4,3 + 1,0 × 0,20 = 4,5 V.
:::

::: retenir
Un générateur réel linéaire a pour caractéristique une droite décroissante : ordonnée à l'origine E, pente −r.
:::

## 🧮 La loi d'Ohm du générateur et le court-circuit

La droite de la caractéristique a pour équation U = −a·I + E.
Que devient cette équation avec r à la place de a, et que se passe-t-il si la tension tombe à zéro ?

::: definition
**Loi d'Ohm relative à un générateur** — La tension aux bornes d'un générateur réel qui débite une intensité I est égale à sa force électromotrice E diminuée de la **chute de tension ohmique** r·I dans sa résistance interne : **U<sub>PN</sub> = E − r·I** (V, V, Ω, A).
**Intensité de court-circuit** — c'est l'abscisse I<sub>cc</sub> où la droite prolongée coupe l'axe des intensités : U<sub>PN</sub> = 0 donne **I<sub>cc</sub> = E / r**.
:::

::: figure Schéma équivalent : la résistance r puis le générateur idéal E, en série entre N et P ; le courant I va de N vers P à l'intérieur
<svg viewBox="0 0 340 130"><title>Générateur réel : résistance r en série avec un générateur de tension idéal E</title><path d="M30 55 H310" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="85" y="43" width="60" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="225" cy="55" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M208 55 H242" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="30" cy="55" r="3" fill="#0f172a"/><circle cx="176" cy="55" r="3" fill="#0f172a"/><circle cx="310" cy="55" r="3" fill="#0f172a"/><path d="M64 55 L55.0 59.5 L55.0 50.5 Z" fill="#0f6e56"/><path d="M45 104 L295 104" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M295 104 L286.0 108.5 L286.0 99.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="30" y="40">N</text><text x="176" y="40">M</text><text x="310" y="40">P</text><text x="115" y="85">r</text><text x="225" y="28">E</text><text x="200" y="46">−</text><text x="250" y="46">+</text><text x="64" y="40">I</text><text x="170" y="122">U<tspan font-size="9" dy="3">PN</tspan><tspan dy="-3"> = E − r·I</tspan></text></g></svg>
:::

Le générateur réel équivaut à un générateur de tension idéal E en série avec r. En additionnant les tensions de la figure, on retrouve U<sub>PN</sub> = −r·I + E.

::: exemple La batterie d'une voiture au démarrage
Données : E = 12 V, r ≈ 0,01 Ω ; le démarreur est traversé par 80 A.
1. Chute de tension : r·I = 0,01 × 80 = 0,80 V.
2. Tension fournie : U<sub>PN</sub> = 12 − 0,80 = 11,2 V.
3. Court-circuit théorique : I<sub>cc</sub> = 12 / 0,01 = 1200 A, un courant énorme.
4. Contrôle : 80 A reste très inférieur à 1200 A, la tension baisse donc peu.
:::

::: piege
**Erreur : écrire U = E + r·I pour un générateur qui débite.** La résistance interne « consomme » une part de la f.é.m. : la tension aux bornes est **plus petite** que E.
:::

::: methode
**Danger.** On ne mesure jamais I<sub>cc</sub> avec un ampèremètre branché aux bornes : sa résistance est pratiquement nulle, il court-circuite le générateur. I<sub>cc</sub> se calcule ou se lit sur le graphe prolongé ; l'intensité réelle de court-circuit I<sub>max</sub> est d'ailleurs en général inférieure à I<sub>cc</sub>.
:::

::: verifie À toi : retrouver l'intensité (valeurs d'illustration)
Une pile (4,5 V ; 1,5 Ω) présente 3,9 V à ses bornes. Quelle intensité débite-t-elle ?

---

r·I = E − U = 4,5 − 3,9 = 0,60 V, donc I = 0,60 / 1,5 = 0,40 A.
:::

::: retenir
Un générateur qui débite : U<sub>PN</sub> = E − r·I ; prolongée à U = 0, la droite donne I<sub>cc</sub> = E / r.
:::

## 🔥 Bilan énergétique et rendement

Une pile alimente un moteur et une lampe. La pile elle-même tiédit.
Où va toute l'énergie que la réaction chimique produit ?

::: definition
**Puissance utile** — la puissance disponible aux bornes : 𝒫<sub>u</sub> = U<sub>PN</sub>·I = E·I − r·I².
**Rendement ρ** — le rapport de la puissance utile à la puissance totale E·I générée : **ρ = 𝒫<sub>u</sub> / (E·I) = (E − r·I) / E = 1 − r·I / E**. Il n'a pas d'unité, et il est inférieur à 1 pour un générateur réel.
:::

Pendant une durée Δt, la conservation de l'énergie s'écrit : **E·I·Δt = 𝒫<sub>u</sub>·Δt + r·I²·Δt**. Le premier terme est l'énergie électrique totale engendrée ; r·I²·Δt est l'énergie dissipée par effet Joule dans la pile, qui l'échauffe.

::: figure La puissance totale E·I se partage : une partie utile vers le circuit, une perte r·I² dans le générateur
<svg viewBox="0 0 340 170"><title>Bilan : la puissance totale E·I se partage entre la puissance utile et la perte par effet Joule</title><rect x="8" y="30" width="92" height="44" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="236" y="30" width="96" height="44" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="122" y="118" width="96" height="38" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M100 52 L236 52" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M236 52 L227.0 56.5 L227.0 47.5 Z" fill="#0f6e56"/><path d="M170 52 L170 118" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M170 118 L165.5 109.0 L174.5 109.0 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="54" y="49">totale</text><text x="54" y="66">E·I</text><text x="284" y="49">utile</text><text x="284" y="66">U<tspan font-size="9" dy="3">PN</tspan><tspan dy="-3">·I</tspan></text><text x="170" y="135">perte Joule</text><text x="170" y="150">r·I²</text><text x="170" y="22">générateur réel</text></g></svg>
:::

::: exemple Un générateur et un moteur (exercice du manuel)
Un générateur (E = 12 V ; r = 5 Ω) alimente un moteur (f.c.é.m. E′ = 9 V ; résistance interne r′ = 10 Ω).
1. Le moteur reçoit 𝒫<sub>m</sub> = E′·I + r′·I² ; le générateur fournit 𝒫<sub>u</sub> = E·I − r·I².
2. 𝒫<sub>u</sub> = 𝒫<sub>m</sub>, puis on divise par I : E − E′ = (r + r′)·I.
3. I = (12 − 9) / (5 + 10) = 3 / 15 = 0,2 A.
4. Contrôle : U = 12 − 5 × 0,2 = 11 V côté générateur, 9 + 10 × 0,2 = 11 V côté moteur.
:::

::: piege
**Erreur : prendre E·I pour la puissance disponible dans le circuit.** E·I est ce que le générateur produit ; une part r·I² reste dans le générateur. Seule U<sub>PN</sub>·I arrive au circuit.
:::

::: propriete
**Ce qui fait chuter le rendement** est essentiellement la résistance interne ; un générateur de tension idéal (r = 0) aurait un rendement de 100 %.
:::

::: verifie À toi : le rendement du générateur précédent
Avec E = 12 V et U<sub>PN</sub> = 11 V, que vaut ρ ?

---

ρ = 𝒫<sub>u</sub> / (E·I) = U<sub>PN</sub> / E = 11 / 12 ≈ 0,92, soit 92 %.
:::

::: retenir
E·I = U<sub>PN</sub>·I + r·I², et ρ = U<sub>PN</sub> / E = 1 − r·I / E.
:::

## 🔗 Associer des générateurs en série

Une pile plate de 4,5 V, débarrassée de son carton, montre trois éléments identiques : le plot (+) de chacun est relié à l'enveloppe (−) du suivant.
Que vaut l'ensemble ?

::: definition
**Association en série** — le pôle (+) d'un générateur est relié au pôle (−) du suivant. n générateurs ainsi associés équivalent à un seul générateur de **E = E₁ + E₂ + … + Eₙ** et **r = r₁ + r₂ + … + rₙ**. Ses pôles sont les pôles restés libres du premier et du dernier.
:::

::: figure À gauche G₁ et G₂ en série de A à C ; à droite les mêmes en parallèle, pôles (+) réunis en A et pôles (−) en B
<svg viewBox="0 0 340 215"><title>Deux générateurs associés en série puis en parallèle</title><path d="M20 45 H150" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="55" y="42" width="10" height="6" fill="#ffffff"/><path d="M64 31 V59" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M56 38 V52" fill="none" stroke="#0f172a" stroke-width="5"/><rect x="107" y="42" width="10" height="6" fill="#ffffff"/><path d="M116 31 V59" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M108 38 V52" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="20" cy="45" r="3" fill="#0f172a"/><circle cx="86" cy="45" r="3" fill="#0f172a"/><circle cx="150" cy="45" r="3" fill="#0f172a"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="20" y="30">A</text><text x="86" y="30">B</text><text x="150" y="30">C</text><text x="60" y="78">G<tspan font-size="9" dy="3">1</tspan></text><text x="112" y="78">G<tspan font-size="9" dy="3">2</tspan></text><text x="85" y="205">série</text></g><path d="M200 100 H215 M215 60 V140 M215 60 H300 M215 140 H300 M300 60 V140 M300 100 H320" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="253" y="57" width="10" height="6" fill="#ffffff"/><path d="M254 46 V74" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M262 53 V67" fill="none" stroke="#0f172a" stroke-width="5"/><rect x="253" y="137" width="10" height="6" fill="#ffffff"/><path d="M254 126 V154" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M262 133 V147" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="215" cy="100" r="3" fill="#0f172a"/><circle cx="300" cy="100" r="3" fill="#0f172a"/><circle cx="200" cy="100" r="3" fill="#0f172a"/><circle cx="320" cy="100" r="3" fill="#0f172a"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="200" y="88">A</text><text x="322" y="88">B</text><text x="258" y="37">G<tspan font-size="9" dy="3">1</tspan></text><text x="258" y="176">G<tspan font-size="9" dy="3">2</tspan></text><text x="240" y="52">+</text><text x="240" y="132">+</text><text x="258" y="205">parallèle</text></g></svg>
:::

Sur le montage série, U<sub>BA</sub> = E₁ − r₁·I et U<sub>CB</sub> = E₂ − r₂·I ; en ajoutant, U<sub>CA</sub> = (E₁ + E₂) − (r₁ + r₂)·I. À intensité égale, la puissance disponible U<sub>CA</sub>·I dépasse celle d'un seul élément.

::: exemple La pile plate et la batterie
1. Trois éléments de 1,5 V en série : E = 1,5 + 1,5 + 1,5 = 4,5 V.
2. Avec r₁ = 0,5 Ω par élément (valeurs d'illustration), r = 3 × 0,5 = 1,5 Ω.
3. Un élément d'accumulateur au plomb donne environ 2 V : une batterie de 12 V en compte 6, une batterie de 24 V (poids lourds) en compte 12.
4. Vraisemblance : la f.é.m. totale grandit, la résistance interne aussi.
:::

::: piege
**Erreur : additionner les f.é.m. mais garder une seule résistance interne.** En série, le courant traverse toutes les résistances internes l'une après l'autre : elles s'ajoutent.
:::

::: propriete
**Condition.** Les formules ci-dessus supposent les générateurs reliés (+) à (−), tous dans le même sens.
:::

::: verifie À toi : deux piles différentes (valeurs d'illustration)
On met en série (4,5 V ; 1,5 Ω) et (1,5 V ; 0,5 Ω), dans le même sens. Que vaut l'ensemble ?

---

E = 4,5 + 1,5 = 6,0 V et r = 1,5 + 0,5 = 2,0 Ω.
:::

::: retenir
En série (+ à −), les f.é.m. s'ajoutent et les résistances internes aussi.
:::

## 🔀 Associer des générateurs en parallèle

On réunit entre eux les pôles (+) de deux piles identiques, et entre eux leurs pôles (−).
La tension à vide double-t-elle ?

::: definition
**Association en parallèle** — elle n'est étudiée ici que pour des générateurs de **même f.é.m. E**, branchés dans le même sens. Le générateur équivalent a la f.é.m. **E** et une résistance interne r égale à la résistance équivalente des résistances internes en parallèle : **1/r = 1/r₁ + 1/r₂ + …**. Ses pôles (+) et (−) sont ceux des générateurs.
:::

Entre A et B, U<sub>AB</sub> = E − r₁·I₁ = E − r₂·I₂, et le courant total est I = I₁ + I₂. En posant 1/r = 1/r₁ + 1/r₂, on obtient U<sub>AB</sub> = E − r·I. Pour n générateurs identiques, r = r₁ / n.

::: exemple Deux piles identiques (valeurs d'illustration)
Chacune : 4,5 V ; 1,2 Ω. Le courant débité par l'ensemble est 0,50 A.
1. E équivalente = 4,5 V (à vide, la tension ne change pas).
2. r = 1,2 / 2 = 0,60 Ω.
3. U<sub>AB</sub> = 4,5 − 0,60 × 0,50 = 4,2 V.
4. Une seule pile débitant 0,50 A donnerait 4,5 − 1,2 × 0,50 = 3,9 V : l'association est meilleure.
:::

::: piege
**Erreur : ajouter les f.é.m. en parallèle.** Les bornes (+) sont réunies, les bornes (−) aussi : la tension à vide reste celle d'un seul générateur.
:::

::: propriete
**Intérêt.** Même f.é.m. et résistance interne plus faible : on obtient des intensités plus élevées dans le circuit extérieur et, pour une même intensité débitée, un meilleur rendement.
:::

::: verifie À toi : deux piles de 1,5 V (valeurs d'illustration)
Chacune a r = 0,80 Ω. Que vaut l'ensemble en parallèle ?

---

E = 1,5 V et r = 0,80 / 2 = 0,40 Ω.
:::

::: retenir
En parallèle (f.é.m. égales), E ne change pas et les inverses des résistances internes s'ajoutent.
:::

## ⚔️ L'opposition et la charge d'un accumulateur

On relie par leurs pôles (+) une pile neuve de 4,5 V et une pile usagée de 3,5 V : le voltmètre ne lit qu'environ 1 V.
Que devient la pile la plus faible quand on ferme le circuit ?

::: definition
**Générateurs en opposition** — reliés en série par des pôles de même signe. La f.é.m. de l'association vaut **E = |E₁ − E₂|**, et le générateur de plus grande f.é.m. impose le sens du courant.
Un générateur (E, r) monté en opposition et traversé par un courant allant de sa borne (+) vers sa borne (−) se comporte comme un **récepteur actif** de f.c.é.m. E et de résistance interne r.
:::

Les deux résistances internes restent traversées par le même courant : r = r₁ + r₂. Le récepteur reçoit 𝒫 = U<sub>PN</sub>·I = E·I + r·I², donc sa tension est **U<sub>PN</sub> = E + r·I**. Pendant Δt, r·I²·Δt part en chaleur et E·I·Δt est transformée en énergie chimique : c'est la **recharge**.

::: figure Charge d'une pile rechargeable G₂ : l'alimentation G₁, son pôle (+) relié au pôle (+) de G₂, force le courant à entrer par ce pôle
<svg viewBox="0 0 340 215"><title>Charge d'une pile : alimentation stabilisée, diode, ampèremètre, pile G2 et rhéostat, pôle plus contre pôle plus</title><path d="M45 45 H300 V170 H45 V45" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M230 45 H230 V170" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="45" cy="107" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M45 90 V124" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="86" y="35" width="24" height="20" fill="#ffffff" stroke="none" stroke-width="1.8"/><path d="M88 35 L108 45 L88 55 Z" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><path d="M108 34 V56" fill="none" stroke="#0f172a" stroke-width="2.4"/><circle cx="165" cy="45" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="292" y="100" width="16" height="14" fill="#ffffff"/><path d="M286 103 H314" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M293 111 H307" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="230" cy="107" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="135" y="159" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M140 194 L190 148" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M190 148 L186.4 157.4 L180.3 150.8 Z" fill="#0f172a"/><circle cx="230" cy="45" r="3" fill="#0f172a"/><circle cx="230" cy="170" r="3" fill="#0f172a"/><path d="M246 32 L278 32" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M278 32 L269.0 36.5 L269.0 27.5 Z" fill="#0f6e56"/><g font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="16" y="111">G<tspan font-size="9" dy="3">1</tspan></text><text x="34" y="82">+</text><text x="34" y="142">−</text><text x="98" y="74">D</text><text x="165" y="50">A</text><text x="230" y="112">V</text><text x="326" y="112">G<tspan font-size="9" dy="3">2</tspan></text><text x="315" y="92">+</text><text x="315" y="130">−</text><text x="165" y="210">Rh</text><text x="262" y="24">I</text></g></svg>
:::

Sur la figure, la diode D protège l'alimentation d'une inversion du courant et le rhéostat Rh protège la pile d'une intensité excessive. Le courant ne passe que si l'alimentation délivre une tension U<sub>PN</sub> > E. La quantité d'électricité **Q = I·Δt** se donne en coulomb (C) ou en **ampère-heure** (A·h) : 1 A·h = 3600 C.

::: exemple Recharger un accumulateur (valeurs d'illustration)
E = 12 V, r = 0,10 Ω, courant de charge 5,0 A pendant 2,0 h.
1. Tension aux bornes : U = E + r·I = 12 + 0,10 × 5,0 = 12,5 V.
2. Quantité d'électricité : Q = I·Δt = 5,0 × 2,0 = 10 A·h, soit 36 000 C.
3. Énergie transformée en énergie chimique : E·Q = 12 × 36 000 = 432 000 J.
4. Énergie perdue en chaleur : r·I²·Δt = 0,10 × 25 × 7200 = 18 000 J. La somme vaut 450 000 J = 12,5 × 36 000.
:::

::: piege
**Erreur : prendre pour f.é.m. de l'opposition la somme, ou la plus grande des deux.** Les deux f.é.m. se contrarient : on les **soustrait**.
:::

::: methode
**Piles non rechargeables.** Il ne faut pas les faire fonctionner en récepteur pendant plusieurs minutes : des gaz d'électrolyse s'accumulent, il y a risque d'explosion.
:::

::: verifie À toi : une quantité d'électricité (valeurs d'illustration)
Une batterie est chargée sous 1,5 A pendant 3,0 h. Que vaut Q, en A·h puis en C ?

---

Q = 1,5 × 3,0 = 4,5 A·h, soit 4,5 × 3600 = 16 200 C.
:::

::: retenir
En opposition, E = |E₁ − E₂| ; le plus faible, traversé de (+) vers (−), se charge avec U<sub>PN</sub> = E + r·I.
:::

> 🏆 Tu sais désormais lire un générateur, calculer son rendement et combiner des piles. Prochaine étape : adapter un générateur à un récepteur.
