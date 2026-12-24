# 🔊 L'A.L.I. en régime linéaire

> 💡 « Un téléphone ne fait pas trembler un haut-parleur tout seul : entre les deux, il faut un circuit qui agrandit le signal sans le déformer. »

Le support du manuel est une **enceinte Bluetooth** : le signal audio reçu est trop faible, un **amplificateur** l'augmente avant de l'envoyer au haut-parleur. Le composant qui réalise ce genre de traitement est l'**Amplificateur Linéaire Intégré** (**A.L.I.**, ou ampli op, AOP). On l'emploie aussi pour adapter le signal d'un capteur ou pour calculer sur des tensions (additionner, soustraire, multiplier par un coefficient).

> 🗡️ Dans tout le chapitre, l'A.L.I. est supposé **idéal**. Le manuel est un manuel d'**activités** sans corrigé : les nombres des exemples sont des **valeurs d'illustration**.

## 🔌 Reconnaître un A.L.I. et l'alimenter

Sur la carte, l'A.L.I. est un petit boîtier à 8 pattes. Pour le câbler, il faut savoir quelle patte fait quoi.

Quelles sont ses bornes, et jusqu'où sa sortie peut-elle monter ?

::: definition Les bornes de l'A.L.I.
Un A.L.I. a une entrée **non inverseuse** (e+), une entrée **inverseuse** (e−), une **sortie** (S) et deux bornes d'alimentation (**+V** et **−V**). La **tension différentielle** est la différence entre les potentiels des deux entrées :
:::

$$ Vd = V(e+) − V(e−) $$

::: figure Le symbole triangulaire : deux entrées à gauche, la sortie à la pointe, les alimentations en haut et en bas
<svg viewBox="-60 0 400 190"><title>Symbole de l’A.L.I. et tension différentielle Vd</title><polygon points="130 68 130 132 190 100" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="140" y="87" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="140" y="123" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="60 82 130 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 118 130 118" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="190 100 260 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="158 81 158 35" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="158 119 158 165" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="55" y="86" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">e− (inverseuse)</text><text x="55" y="122" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">e+ (non inverseuse)</text><text x="265" y="104" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S (sortie)</text><text x="158" y="27" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">+V</text><text x="158" y="180" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">−V</text><polyline points="100 92 100 110" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="100 112 96 104 104 104" fill="#b91c1c"/><text x="92" y="104" font-size="11" font-weight="700" text-anchor="end" fill="#b91c1c">Vd</text></svg>
:::

Le **symbole rectangulaire** (un rectangle marqué ▷ ∞) a les mêmes bornes. Le circuit le plus courant est le **µA741** :

::: figure Brochage du µA741 vu de dessus : les broches 2, 3, 4, 6 et 7 sont celles que l'on câble
<svg viewBox="0 0 340 185"><title>Brochage du µA741, boîtier 8 broches</title><rect x="120" y="30" width="100" height="140" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/><path d="M 158 30 a 12 12 0 0 0 24 0" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="170" y="105" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">µA741</text><polyline points="100 55 120 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="220 55 240 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="59" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">1</text><text x="212" y="59" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">8</text><text x="95" y="59" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">offset</text><text x="245" y="59" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">NC</text><polyline points="100 85 120 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="220 85 240 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="89" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">2</text><text x="212" y="89" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">7</text><text x="95" y="89" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">e−</text><text x="245" y="89" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">+V</text><polyline points="100 115 120 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="220 115 240 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="119" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">3</text><text x="212" y="119" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">6</text><text x="95" y="119" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">e+</text><text x="245" y="119" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S</text><polyline points="100 145 120 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="220 145 240 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="149" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">4</text><text x="212" y="149" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">5</text><text x="95" y="149" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−V</text><text x="245" y="149" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">offset</text></svg>
:::

Les broches 1 et 5 (« offset ») ne sont pas utilisées dans ce chapitre et la broche 8 n'est pas connectée.

::: figure Polarisation symétrique (deux sources, point milieu à la masse) et asymétrique (une seule source)
<svg viewBox="0 0 350 195"><title>Polarisation symétrique et asymétrique</title><text x="90" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">symétrique</text><text x="280" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">asymétrique</text><polyline points="90 40 90 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="78 70 102 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="84 76 96 76" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><text x="72" y="77" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vcc</text><polyline points="90 76 90 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="78 130 102 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="84 136 96 136" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><text x="72" y="137" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vcc</text><polyline points="90 136 90 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="103" r="2.5" fill="#0f172a"/><polyline points="90 103 120 103 120 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="111 110 129 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="114 114 126 114" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="117 118 123 118" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 40 140 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 170 140 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="145" y="44" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">+V</text><text x="145" y="174" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">−V</text><polyline points="250 40 250 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="238 100 262 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="244 106 256 106" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><text x="232" y="107" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vcc</text><polyline points="250 106 250 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 40 300 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 170 300 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="305" y="44" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">+V</text><text x="305" y="174" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">−V</text><circle cx="280" cy="170" r="2.5" fill="#0f172a"/><polyline points="280 170 280 180" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="271 180 289 180" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="274 184 286 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="277 188 283 188" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

En **symétrique**, +V = +Vcc et −V = −Vcc. En **asymétrique**, +V = +Vcc et −V = 0 (la masse).

::: propriete La sortie est bornée
La tension de sortie Vs ne peut pas dépasser les tensions d'alimentation (A.L.I. idéal) : −V ≤ Vs ≤ +V. Quand elle bute sur l'une de ces limites, l'A.L.I. est **saturé**. Sans aucune liaison entre la sortie et les entrées (boucle ouverte), il est saturé presque tout le temps : Vs = +V si Vd > 0, et Vs = −V si Vd < 0.
:::

::: exemple Un A.L.I. en boucle ouverte, alimenté entre +12 V et −12 V
1. **Lire** : e+ est à 2 V et e− à 3 V.
2. **Calculer** : Vd = 2 − 3 = −1 V, donc Vd < 0.
3. **Conclure** : la sortie prend la limite basse, **Vs = −12 V**.

:::

::: piege Oublier que la limite basse dépend de l'alimentation
En alimentation asymétrique, la sortie ne descend pas sous 0 V : la limite basse est −V, qui vaut ici la masse. La borne « −Vcc » n'existe que si on l'a réellement câblée.
:::

::: retenir
Deux entrées, une sortie, deux alimentations : Vs reste entre −V et +V.
:::

::: verifie
Un A.L.I. est alimenté en asymétrique avec une seule source de 9 V. Entre quelles valeurs sa sortie peut-elle évoluer ?
---
+V = 9 V et −V = 0 : la sortie reste entre **0 et 9 V**.
:::

## ⚖️ L'A.L.I. idéal en régime linéaire

Pour que l'enceinte reproduise le son, la sortie doit suivre l'entrée, sans se bloquer contre +V ou −V.

Comment obliger l'A.L.I. à rester dans la zone où la sortie suit l'entrée ?

::: definition A.L.I. idéal et réaction négative
Un A.L.I. **idéal** a une impédance d'entrée **infinie** (les courants d'entrée sont **nuls** : i+ = i− = 0), une impédance de sortie **nulle** et une amplification différentielle **infinie**. Une **réaction négative** (ou contre-réaction) est une liaison de la sortie vers l'**entrée inverseuse** : elle ramène l'A.L.I. en **régime linéaire**, et alors :
:::

$$ Vd = 0 , c'est-à-dire V(e+) = V(e−) $$

La méthode pour établir Vs est toujours la même.

::: methode Établir l'expression de Vs
1. **Vérifier** que la sortie est reliée à e− (réaction négative).
2. **Calculer** le potentiel de l'entrée reliée aux sources, souvent par le **diviseur de tension** (aucun courant n'entre dans l'A.L.I.).
3. **Écrire** Vd = 0 : les deux entrées ont le même potentiel.
4. **Appliquer** la loi des nœuds (le courant d'une résistance continue dans la suivante) et la loi des mailles.
5. **Vérifier** que Vs reste entre −V et +V.

:::

::: exemple Le potentiel de e− quand e+ reçoit un diviseur
1. **Montage** : e+ est le point milieu de deux résistances en série, 3 kΩ côté source de 8 V et 1 kΩ côté masse ; la sortie est reliée à e−.
2. **Diviseur** : i+ = 0, donc V(e+) = 8 × 1 / (3 + 1) = 2 V.
3. **Vd = 0** : V(e−) = 2 V aussi.

:::

::: piege Écrire Vd = 0 sans regarder le bouclage
La relation Vd = 0 ne vaut que si la sortie est reliée à e− **et** si la sortie n'est pas saturée. En boucle ouverte, ou avec un retour sur e+, Vd n'est pas nul en général : ces montages sont étudiés au chapitre suivant.
:::

::: retenir
A.L.I. idéal avec réaction négative non saturé : i+ = i− = 0 et V(e+) = V(e−).
:::

::: verifie
Dans un A.L.I. idéal avec réaction négative, une résistance amène 0,2 mA vers le nœud de e−, qui est aussi relié à la sortie par une seconde résistance. Quel courant traverse la seconde ?
---
i− = 0 : tout le courant continue, soit **0,2 mA** dans la seconde résistance (loi des nœuds).
:::

## 🔁 L'amplificateur inverseur

Le manuel applique un signal sur une résistance R1 = 1 kΩ reliée à e−, avec une résistance R2 = 2 kΩ en réaction et e+ à la masse.

Quelle relation lie alors la sortie à l'entrée ?

::: figure L'entrée attaque e− à travers R1 ; R2 ramène la sortie sur e− ; e+ est à la masse
<svg viewBox="0 0 350 185"><title>Amplificateur inverseur</title><polygon points="180 78 180 142 240 110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="97" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="190" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="45 92 180 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="82" y="85" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="80" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><circle cx="150" cy="92" r="2.5" fill="#0f172a"/><polyline points="150 92 150 45 270 45 270 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="192" y="38" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="210" y="33" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><circle cx="270" cy="110" r="2.5" fill="#0f172a"/><polyline points="180 128 162 128 162 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="153 160 171 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="156 164 168 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="159 168 165 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="240 110 310 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="96" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><text x="315" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple R1 = 1 kΩ, R2 = 2 kΩ, Ve = 1,5 V
1. **Masse virtuelle** : V(e+) = 0 et Vd = 0, donc V(e−) = 0 V.
2. **Courant dans R1** : i = Ve / R1 = 1,5 mA.
3. **Nœud** : i− = 0, donc ce courant traverse R2.
4. **Maille** : Vs = V(e−) − R2 · i = 0 − 2 kΩ × 1,5 mA = **−3 V**, deux fois Ve et de signe opposé.

:::

::: propriete Relation de l'inverseur
Vs est en opposition de phase avec Ve. Le montage **amplifie** si R2 > R1, **inverse seulement** si R2 = R1, **atténue** si R2 < R1.
:::

$$ Vs = −(R2 / R1) · Ve $$

$$ Av = Vs / Ve = −R2 / R1 $$

La caractéristique Vs = f(Ve) montre les deux zones : une droite de pente Av, puis deux paliers de saturation.

::: figure Inverseur de gain −2 alimenté sous ±12 V : au-delà de |Ve| = 6 V, la sortie reste bloquée
<svg viewBox="0 0 350 215"><title>Caractéristique Vs = f(Ve) d’un inverseur de gain −2</title><polyline points="40 110 322 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="180 200 180 18" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="326" y="106" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve (V)</text><text x="186" y="22" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs (V)</text><polyline points="40 38 96 38 264 182 320 182" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="96 38 96 110" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="264 182 264 110" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="180 38 96 38" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="180 182 264 182" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="96" y="124" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">−6</text><text x="264" y="102" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">6</text><text x="188" y="42" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">+12</text><text x="172" y="186" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−12</text><text x="68" y="30" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">saturation</text><text x="292" y="198" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">saturation</text><text x="230" y="142" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">linéaire</text></svg>
:::

La droite de la figure est la zone où la formule est vraie ; les paliers sont la zone où elle cesse de l'être.

::: piege Garder la formule au-delà de la saturation
Avec Ve = 7 V, la formule donnerait Vs = −14 V, impossible sous ±12 V : la sortie vaut **−12 V** et le montage n'est plus linéaire.
:::

::: retenir
Inverseur : Av = −R2/R1, à condition que Vs reste entre −V et +V.
:::

::: verifie
Un inverseur a R1 = 4 kΩ, R2 = 1 kΩ et reçoit Ve = 2 V. Que vaut Vs, et quel est le rôle du montage ?
---
Vs = −(1/4) × 2 = **−0,5 V** : R2 < R1, le montage **atténue** (et inverse).
:::

## ➡️ Le non inverseur et le suiveur

Dans le module qui protège une batterie de véhicule électrique, un capteur LM35 délivre 10 mV par degré. Une tension de 0,35 V est trop petite pour être exploitée.

Comment l'agrandir sans changer son signe ?

::: figure Le signal entre sur e+ ; le pont R2 et R1 ramène une fraction de la sortie sur e−
<svg viewBox="0 0 350 215"><title>Amplificateur non inverseur</title><polygon points="180 53 180 117 240 85" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="72" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="190" y="108" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><polyline points="45 67 180 67" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="71" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><polyline points="180 103 150 103 150 140" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="150" cy="140" r="2.5" fill="#0f172a"/><polyline points="150 140 270 140 270 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="192" y="133" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="210" y="162" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><circle cx="270" cy="85" r="2.5" fill="#0f172a"/><polyline points="150 140 150 198" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="143" y="150" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="138" y="172" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R1</text><polyline points="141 198 159 198" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="144 202 156 202" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="147 206 153 206" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="240 85 310 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="315" y="89" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple Amplifier la tension du LM35 à 35 °C, avec R1 = 1 kΩ et R2 = 9 kΩ
1. **Entrée** : V(e+) = Ve = 35 × 10 mV = 0,35 V.
2. **Vd = 0** : V(e−) = 0,35 V.
3. **Diviseur** : i− = 0, donc V(e−) = Vs × R1 / (R1 + R2) = Vs / 10.
4. **Conclure** : Vs = 10 × 0,35 = **3,5 V**, de même signe que Ve.

:::

::: propriete Relation du non inverseur
Le gain Av = Vs/Ve est au moins égal à 1 : ce montage n'atténue pas.
:::

$$ Vs = (1 + R2 / R1) · Ve $$

Le **suiveur** est le cas limite : la sortie est reliée **directement** à e−.

::: figure Suiveur : aucune résistance, la sortie recopie l'entrée
<svg viewBox="0 0 330 150"><title>Suiveur de tension</title><polygon points="150 48 150 112 210 80" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="160" y="67" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="160" y="103" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><polyline points="60 62 150 62" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="55" y="66" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><polyline points="150 98 125 98 125 135 235 135 235 80" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="235" cy="80" r="2.5" fill="#0f172a"/><polyline points="210 80 285 80" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="290" y="84" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

$$ Vs = Ve , soit Av = 1 $$

Comme i+ = 0, le suiveur ne prélève aucun courant à la source : il sert d'intermédiaire entre un capteur et la suite du circuit.

::: piege Recopier la formule de l'inverseur
Écrire Vs = −(R2/R1) · Ve pour un signal appliqué sur e+ est faux deux fois : le signe reste celui de Ve, et il faut ajouter 1 au rapport.
:::

::: retenir
Non inverseur : Av = 1 + R2/R1 ; suiveur : Av = 1.
:::

::: verifie
Un non inverseur a R1 = 2 kΩ, R2 = 6 kΩ et Ve = 0,5 V. Que vaut Vs ?
---
Av = 1 + 6/2 = 4, donc Vs = 4 × 0,5 = **2 V**.
:::

## ➕ Les sommateurs

Le manuel ajoute une seconde tension sur l'entrée du montage, comme on mélange deux sources audio.

Comment additionner deux tensions avec un seul A.L.I. ?

::: figure Sommateur inverseur : chaque entrée arrive sur e− par sa propre résistance
<svg viewBox="0 0 350 185"><title>Sommateur inverseur</title><polygon points="190 78 190 142 250 110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="200" y="97" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="200" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="45 92 190 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="82" y="85" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="114" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><polyline points="45 55 150 55 150 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="82" y="48" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="43" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><circle cx="150" cy="92" r="2.5" fill="#0f172a"/><circle cx="170" cy="92" r="2.5" fill="#0f172a"/><polyline points="170 92 170 32 280 32 280 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="207" y="25" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="225" y="20" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><circle cx="280" cy="110" r="2.5" fill="#0f172a"/><polyline points="190 128 175 128 175 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="166 160 184 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="169 164 181 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="172 168 178 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 110 315 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="59" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve1</text><text x="40" y="96" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve2</text><text x="320" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple R1 = R2 = 1 kΩ, Ve1 = 1 V, Ve2 = 2 V
1. **Masse virtuelle** : V(e−) = 0.
2. **Deux courants** : 1 mA venant de Ve1 et 2 mA venant de Ve2.
3. **Nœud** : 1 + 2 = 3 mA traversent R2.
4. **Sortie** : Vs = −1 kΩ × 3 mA = **−3 V**.

:::

Avec deux résistances d'entrée égales à R1 :

$$ Vs = −(R2 / R1) · (Ve1 + Ve2) $$

Si R2 = R1, Vs = −(Ve1 + Ve2). Avec des résistances d'entrée **différentes** (Ra pour Ve1, Rb pour Ve2), la loi des nœuds donne un poids différent à chaque entrée :

$$ Vs = −(R2 / Ra) · Ve1 − (R2 / Rb) · Ve2 $$

Le **sommateur non inverseur** reçoit Ve1 et Ve2 par deux résistances R égales sur e+ ; e− porte le pont R1, R2.

::: figure Sommateur non inverseur : e+ reçoit la moyenne des deux entrées
<svg viewBox="0 0 350 230"><title>Sommateur non inverseur</title><polygon points="190 68 190 132 250 100" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="200" y="87" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="200" y="123" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><polyline points="45 82 190 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="87" y="75" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="105" y="104" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R</text><polyline points="45 45 160 45 160 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="87" y="38" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="105" y="33" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R</text><circle cx="160" cy="82" r="2.5" fill="#0f172a"/><polyline points="190 118 170 118 170 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="155" r="2.5" fill="#0f172a"/><polyline points="170 155 280 155 280 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="207" y="148" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="225" y="177" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><circle cx="280" cy="100" r="2.5" fill="#0f172a"/><polyline points="170 155 170 213" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="163" y="165" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="158" y="187" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R1</text><polyline points="161 213 179 213" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="164 217 176 217" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="167 221 173 221" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 100 315 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="49" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve1</text><text x="40" y="86" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve2</text><text x="320" y="104" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: propriete Relation du sommateur non inverseur
Comme i+ = 0, V(e+) = (Ve1 + Ve2) / 2 : le montage amplifie cette moyenne par 1 + R2/R1. Si R2 = R1, Vs = Ve1 + Ve2.
:::

$$ Vs = ((R2 + R1) / (2 · R1)) · (Ve1 + Ve2) $$

::: piege Oublier la moyenne
Traiter le sommateur non inverseur comme un non inverseur d'entrée Ve1 + Ve2 donne un résultat deux fois trop grand : e+ est à la **moitié** de la somme.
:::

::: retenir
Sommateur inverseur : −(R2/R1)(Ve1 + Ve2) ; non inverseur : ((R2 + R1)/(2·R1))(Ve1 + Ve2).
:::

::: verifie
Sommateur non inverseur avec R1 = 1 kΩ, R2 = 3 kΩ, Ve1 = 1 V et Ve2 = 0,5 V. Que vaut Vs ?
---
V(e+) = (1 + 0,5)/2 = 0,75 V, et 1 + 3/1 = 4 : Vs = **3 V**.
:::

## ➖ L'amplificateur différentiel

Souvent, ce qui compte est l'**écart** entre deux tensions, par exemple entre un capteur et une référence.

Comment obtenir une sortie proportionnelle à la différence Ve2 − Ve1 ?

::: figure Ve1 attaque e−, Ve2 attaque e+ ; les mêmes valeurs R1 et R2 sont utilisées des deux côtés
<svg viewBox="0 0 355 210"><title>Amplificateur différentiel</title><polygon points="190 78 190 142 250 110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="200" y="97" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="200" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="45 92 190 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="82" y="85" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="80" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><circle cx="160" cy="92" r="2.5" fill="#0f172a"/><polyline points="160 92 160 42 280 42 280 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="202" y="35" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="220" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><circle cx="280" cy="110" r="2.5" fill="#0f172a"/><polyline points="45 128 190 128" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="82" y="121" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="150" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><circle cx="160" cy="128" r="2.5" fill="#0f172a"/><polyline points="160 128 160 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="153" y="142" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="148" y="164" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R2</text><polyline points="151 190 169 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="154 194 166 194" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="157 198 163 198" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 110 315 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="96" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve1</text><text x="40" y="132" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve2</text><text x="320" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple R1 = 1 kΩ, R2 = 3 kΩ, Ve1 = 1 V, Ve2 = 2 V
1. **Diviseur sur e+** : V(e+) = Ve2 × R2 / (R1 + R2) = 2 × 3/4 = 1,5 V.
2. **Vd = 0** : V(e−) = 1,5 V.
3. **Courant dans R1** (de Ve1 vers e−) : (1 − 1,5) / 1 kΩ = −0,5 mA.
4. **Maille** : Vs = 1,5 − 3 kΩ × (−0,5 mA) = **3 V**, soit 3 × (2 − 1).

:::

$$ Vs = (R2 / R1) · (Ve2 − Ve1) $$

Si R2 = R1, Vs = Ve2 − Ve1 : le montage est un **soustracteur**.

::: piege Inverser l'ordre de la soustraction
La tension soustraite est celle qui passe par **e−**. Écrire Ve1 − Ve2 change le signe du résultat.
:::

::: retenir
Différentiel : (R2/R1) · (Ve de l'entrée e+ − Ve de l'entrée e−), si les deux paires de résistances sont identiques.
:::

::: verifie
Un soustracteur (R2 = R1) reçoit Ve1 = 5 V côté e− et Ve2 = 3 V côté e+. Que vaut Vs sous ±12 V ?
---
Vs = Ve2 − Ve1 = 3 − 5 = **−2 V**, entre −12 et +12 V : la sortie n'est pas saturée.
:::

## 🔋 Le convertisseur courant-tension

Certains montages fournissent un **courant** et non une tension : c'est le cas du capteur de courant d'un disjoncteur électronique (bac 2014, contrôle). La suite du circuit, elle, attend une tension.

Comment transformer ce courant en tension ?

::: figure Le courant Ie arrive sur e− et ne peut passer que par la résistance de réaction R
<svg viewBox="0 0 350 185"><title>Convertisseur courant-tension</title><polygon points="190 78 190 142 250 110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="200" y="97" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="200" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="80 92 190 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="120" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><polyline points="80 92 80 106" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="80 134 80 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="71 160 89 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="74 164 86 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="77 168 83 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="80 130 80 111" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="80 108 76 116 84 116" fill="#0f172a"/><polygon points="140 92 132 88 132 96" fill="#b91c1c"/><text x="134" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">Ie</text><circle cx="165" cy="92" r="2.5" fill="#0f172a"/><polyline points="165 92 165 45 280 45 280 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="204" y="38" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="222" y="33" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R</text><circle cx="280" cy="110" r="2.5" fill="#0f172a"/><polyline points="190 128 172 128 172 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="163 160 181 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="166 164 178 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="169 168 175 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 110 315 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="320" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple R = 10 kΩ et Ie = 0,3 mA vers le nœud de e−
1. **Masse virtuelle** : V(e−) = 0.
2. **Nœud** : i− = 0, donc les 0,3 mA traversent R.
3. **Sortie** : Vs = −10 kΩ × 0,3 mA = **−3 V**.

:::

$$ Vs = −R · Ie $$

La résistance fixe la sensibilité : plus R est grande, plus un même courant produit une tension importante, tant que Vs reste entre −V et +V.

::: piege Choisir R trop grande
Avec R = 100 kΩ et Ie = 0,3 mA, la formule annonce −30 V : sous ±12 V, l'A.L.I. est saturé à −12 V.
:::

::: retenir
Convertisseur courant-tension : Vs = −R · Ie.
:::

::: verifie
Avec R = 4,7 kΩ, on mesure Vs = −2,35 V. Quel est le courant Ie ?
---
Ie = −Vs / R = 2,35 / 4,7 = **0,5 mA**.
:::

> 🏆 Tu sais maintenant lire un montage à A.L.I. bouclé : deux règles (courants nuls, potentiels égaux), une loi des nœuds, et le dernier contrôle contre la saturation.
