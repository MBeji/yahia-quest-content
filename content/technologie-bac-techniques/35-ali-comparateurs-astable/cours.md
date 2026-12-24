# 🎚️ L'A.L.I. en comparateur et l'astable

> 💡 « Un capteur mesure, un comparateur décide : au-dessus ou en dessous du seuil, la sortie n'hésite pas. »

Dans le module de gestion thermique d'une batterie, la tension du capteur est comparée à deux tensions de référence pour commander des relais. Ici, l'**A.L.I.** ne sert plus à agrandir un signal : sa sortie prend **deux valeurs** seulement. Tu verras comment il compare, comment il évite d'hésiter près du seuil, comment il fabrique un signal carré, et comment un microcontrôleur fait la même comparaison.

> 🗡️ L'A.L.I. est supposé **idéal**. Dans tout le chapitre, pour le comparateur à hystérésis et l'astable, **R2 relie la sortie à e+** ; R1 est l'autre résistance reliée à e+. Les nombres des exemples sont des **valeurs d'illustration**.

## ⚡ Le régime saturé

Un A.L.I. est câblé sans aucune liaison entre sa sortie et son entrée e−. Sa sortie ne suit plus l'entrée : elle reste collée à une limite.

Qu'est-ce qui décide alors de la limite choisie ?

::: definition Le régime saturé
La sortie ne prend que deux valeurs, **+Vsat** ou **−Vsat**. On l'obtient en **boucle ouverte** (aucun retour) ou avec une **réaction positive** (retour de la sortie sur **e+**). La **tension différentielle** est la différence entre les deux entrées :
:::

$$ Vd = V(e+) − V(e−) $$

$$ Vd > 0 ⟹ Vs = +Vsat , Vd < 0 ⟹ Vs = −Vsat $$

La sortie bascule quand Vd change de signe, c'est-à-dire en passant par Vd = 0. Idéalement, **Vsat** est égale à la tension d'alimentation ; en polarisation **asymétrique** (+Vcc et masse), les deux valeurs deviennent **+Vcc** et **0**.

::: figure En boucle ouverte, la sortie ne prend qu'une des deux limites imposées par l'alimentation
<svg viewBox="0 0 330 140"><title>Comparateur en boucle ouverte</title><polygon points="150 38 150 102 210 70" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="160" y="57" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="160" y="93" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><polyline points="60 52 150 52" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 88 150 88" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="210 70 270 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="55" y="56" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">V1</text><text x="55" y="92" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">V2</text><text x="275" y="74" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple Un A.L.I. alimenté en ±12 V, avec e+ à 3 V et e− à 2 V
1. **Calculer** Vd = 3 − 2 = 1 V, donc Vd > 0.
2. **Choisir la limite** : la limite haute, **Vs = +12 V**.
3. **Échanger les tensions** (e+ à 2 V, e− à 3 V) donne Vd = −1 V et **Vs = −12 V**.

:::

::: piege Écrire Vd = 0 en boucle ouverte
La relation V(e+) = V(e−) vaut en régime linéaire, avec un retour sur e−. En régime saturé, Vd est en général différent de 0 : il ne s'annule qu'à l'instant du basculement.
:::

::: retenir
Saturé : boucle ouverte ou retour sur e+ ; le signe de Vd donne la sortie.
:::

::: verifie
Un A.L.I. est alimenté en asymétrique sous 9 V. On a V(e+) = 1 V et V(e−) = 4 V. Que vaut Vs ?
---
Vd = 1 − 4 = −3 V < 0 : la sortie prend la limite basse, la masse, **Vs = 0 V**.
:::

## ⚖️ Le comparateur à un seuil

Le manuel applique sur une entrée un signal sinusoïdal d'amplitude 10 V, sur l'autre une tension continue de 5 V, avec une alimentation ±12 V. La sortie est un créneau.

À quelle valeur de Ve la sortie change-t-elle d'état ?

::: definition Comparateur à simple seuil
L'A.L.I. est en boucle ouverte et compare **Ve** à une **tension de référence** Vref, appelée **seuil**. Il est **non inverseur** si Ve est sur e+, **inverseur** si Ve est sur e−.
:::

| Montage | Vd | Vs = +Vsat quand | Vs = −Vsat quand |
| --- | --- | --- | --- |
| Non inverseur (Ve sur e+, Vref sur e−) | Ve − Vref | Ve > Vref | Ve < Vref |
| Inverseur (Ve sur e−, Vref sur e+) | Vref − Ve | Ve < Vref | Ve > Vref |

La **caractéristique de transfert** trace Vs en fonction de Ve : une marche, placée à Ve = Vref.

::: figure Non inverseur : la marche monte quand Ve franchit le seuil
<svg viewBox="0 0 340 200"><title>Caractéristique d'un comparateur non inverseur</title><polyline points="30 100 315 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="170 190 170 15" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="318" y="94" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><text x="176" y="18" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text><polyline points="40 160 220 160 220 40 305 40" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="225" y="115" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vref</text><text x="164" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+Vsat</text><text x="164" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−Vsat</text></svg>
:::

::: figure Inverseur : la marche descend quand Ve franchit le seuil
<svg viewBox="0 0 340 200"><title>Caractéristique d'un comparateur inverseur</title><polyline points="30 100 315 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="170 190 170 15" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="318" y="94" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><text x="176" y="18" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text><polyline points="40 40 220 40 220 160 305 160" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="225" y="115" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vref</text><text x="164" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+Vsat</text><text x="164" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−Vsat</text></svg>
:::

::: exemple Le montage du manuel : Ve sur e+, Vref = 5 V, ±12 V
1. **Écrire** Vd = Ve − 5.
2. **Chercher le basculement** : Vd = 0 donne Ve = 5 V, le seuil.
3. **Conclure** : Vs = +12 V tant que Ve > 5 V, et −12 V tant que Ve < 5 V.
4. **Alimentation (+12 V, 0)** : la valeur basse devient 0, le seuil ne change pas.

:::

::: piege Prendre « inverseur » pour « sortie négative »
Le mot désigne l'entrée où arrive Ve. Un comparateur inverseur donne bien +Vsat : quand Ve est **plus petit** que Vref.
:::

::: retenir
Un seuil unique : Ve = Vref. Le sens de la marche dit sur quelle entrée arrive Ve.
:::

::: verifie
Un comparateur inverseur alimenté en ±12 V a Vref = 2 V sur e+ et Ve = 3,5 V sur e−. Que vaut Vs ?
---
Vd = 2 − 3,5 = −1,5 V < 0 : **Vs = −12 V**.
:::

## 🌡️ Fabriquer la référence, lire un capteur

Une référence de 3 V ne demande pas une deuxième alimentation. Un capteur de température, lui, n'est parfois qu'une résistance qui change avec la chaleur.

Comment obtenir une tension à partir de résistances ?

::: methode Le diviseur de tension
1. **Repérer** les deux résistances en série entre +Vcc et la masse : Rh (haut) et Rb (bas).
2. **Utiliser** le point milieu : aucun courant n'entre dans l'A.L.I.
3. **Calculer** la tension aux bornes de la résistance du bas.

:::

$$ V = Vcc · Rb / (Rh + Rb) $$

Une **thermistance** est une résistance qui varie avec la température. Celle du bac 2015 (principale) suit R_Th = R · (1 + k · θ) : elle **augmente** quand la température monte. Placée en bas du diviseur, elle fait **monter** V avec la température ; placée en haut, elle la fait descendre.

::: figure Le point milieu entre les deux résistances donne la tension V
<svg viewBox="0 0 300 175"><title>Pont diviseur</title><polyline points="120 30 170 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="115" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vcc</text><polyline points="170 30 170 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="163" y="47" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="158" y="69" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Rh</text><rect x="163" y="107" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="158" y="129" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Rb</text><polyline points="161 160 179 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="164 164 176 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="167 168 173 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="95" r="2.5" fill="#0f172a"/><polyline points="170 95 235 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="240" y="99" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">V</text></svg>
:::

::: exemple Une référence, puis une thermistance (en bas ; 10 kΩ en haut, Vcc = 10 V, R = 10 kΩ, k = 0,01 par °C)
1. **Référence** : Rh = 9 kΩ, Rb = 3 kΩ sous 12 V donnent V = 12 × 3/12 = **3 V**.
2. **À 0 °C**, elle vaut 10 kΩ : V = 10 × 10/20 = **5 V**.
3. **À 50 °C**, elle vaut 15 kΩ : V = 10 × 15/25 = **6 V**.
4. **Conclure** : la tension monte avec la température, un comparateur peut la surveiller.

:::

Avec une chaîne de résistances, on obtient **plusieurs références** : un comparateur par référence, tous reçoivent le même Ve. Plus Ve est grand, plus il y a de sorties actives : c'est un indicateur de niveau à LED.

::: figure Échelle de comparateurs : trois références étagées, un seul signal Ve sur les entrées +
<svg viewBox="0 0 320 245"><title>Échelle de trois comparateurs</title><text x="62" y="22" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vcc</text><polyline points="68 18 80 18 80 230" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="73" y="27" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="68" y="49" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R</text><rect x="73" y="77" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="68" y="99" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R</text><rect x="73" y="127" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="68" y="149" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R</text><rect x="73" y="177" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="68" y="199" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R</text><polyline points="71 230 89 230" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="74 234 86 234" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="77 238 83 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="155 30 155 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="155" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Ve</text><polygon points="200 58 200 98 240 78" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="208" y="72" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="208" y="92" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="80 70 120 70 120 68 200 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="70" r="2.5" fill="#0f172a"/><polyline points="155 88 200 88" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="240 78 275 78" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="64" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">V3</text><text x="280" y="82" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S3</text><polygon points="200 108 200 148 240 128" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="208" y="122" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="208" y="142" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="80 120 120 120 120 118 200 118" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="120" r="2.5" fill="#0f172a"/><polyline points="155 138 200 138" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="240 128 275 128" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">V2</text><text x="280" y="132" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S2</text><polygon points="200 158 200 198 240 178" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="208" y="172" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="208" y="192" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="80 170 120 170 120 168 200 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="170" r="2.5" fill="#0f172a"/><polyline points="155 188 200 188" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="240 178 275 178" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="128" y="164" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">V1</text><text x="280" y="182" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S1</text><circle cx="155" cy="88" r="2.5" fill="#0f172a"/><circle cx="155" cy="138" r="2.5" fill="#0f172a"/></svg>
:::

Ici Ve arrive sur e+ et la référence sur e− : chaque sortie passe à l'état haut quand Ve dépasse sa référence.

::: piege Mettre la mauvaise résistance au numérateur
La tension V est aux bornes de **Rb**, celle qui touche la masse. Écrire Rh au numérateur donne la tension aux bornes de l'autre résistance.
:::

::: retenir
Diviseur : Vcc × Rb/(Rh + Rb) ; un capteur résistif placé dans le diviseur donne une tension.
:::

::: verifie
Quatre résistances de 1 kΩ sont en série entre 8 V et la masse. Quelles sont les trois tensions intermédiaires ? Si Ve = 5 V, combien dépasse-t-il de références ?
---
Les tensions sont **6 V, 4 V et 2 V** ; Ve = 5 V dépasse **deux** références.
:::

## 🔌 Commander un relais avec la sortie

La sortie d'un A.L.I. ne fournit pas assez de courant pour alimenter un moteur ou une résistance chauffante. Dans le module de gestion thermique, elle pilote un **transistor**, qui commande la bobine d'un **relais**.

Que se passe-t-il pour le relais à chaque état de la sortie ?

::: definition Transistor en commutation
Le transistor NPN se comporte comme un interrupteur : **saturé** (S, fermé) quand sa base reçoit un courant à travers Rb, **bloqué** (B, ouvert) quand la tension de base est nulle ou négative. La diode **D**, dite de roue libre, protège le transistor à l'ouverture de la bobine.
:::

::: figure La sortie Vs attaque la base ; la bobine du relais K est en série avec le transistor
<svg viewBox="0 0 320 180"><title>Transistor et relais commandés par la sortie</title><text x="35" y="104" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vs</text><polyline points="40 100 60 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="62" y="93" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="80" y="87" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Rb</text><polyline points="98 100 150 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 82 150 118" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 92 180 72 180 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 108 180 128 180 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="171 160 189 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="174 164 186 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="177 168 183 168" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="177 126 167 124 172 117" fill="#0f172a"/><text x="195" y="104" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">transistor NPN</text><rect x="166" y="30" width="28" height="25" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="180" y="47" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">K</text><polyline points="180 30 180 15" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="180" y="11" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">+12 V</text><polyline points="180 22 240 22 240 62 180 62" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="180" cy="22" r="2.5" fill="#0f172a"/><circle cx="180" cy="62" r="2.5" fill="#0f172a"/><polygon points="233 48 247 48 240 36" fill="#0f172a"/><polyline points="233 36 247 36" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="252" y="45" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">D</text></svg>
:::

::: exemple Une sortie qui vaut +12 V ou −12 V
1. **Vs = +12 V** : un courant entre dans la base, le transistor est **saturé**.
2. **La bobine** K est alimentée : le relais **ferme** son contact, la charge est alimentée.
3. **Vs = −12 V** : la base n'est plus attaquée, le transistor est **bloqué** et le relais revient au repos.

:::

::: piege Confondre la bobine et le contact
La bobine est dans le circuit de commande (12 V) ; le contact est dans le circuit de puissance, qui peut être en 230 V. Ils ne sont pas reliés électriquement.
:::

::: retenir
Sortie haute : transistor saturé, bobine alimentée. Sortie basse : bloqué, bobine au repos.
:::

::: verifie
La sortie d'un comparateur alimenté entre +12 V et 0 reste à 0. Dans quel état sont le transistor et le relais ?
---
Aucun courant de base : transistor **bloqué**, relais **au repos**.
:::

## 🔁 Le comparateur à hystérésis inverseur

Une température oscille autour du seuil, et le relais claque sans arrêt. Le manuel modifie le montage : la sortie revient sur e+ par R2, et R1 relie e+ à la masse ; Ve arrive sur e−.

Pourquoi ce retour donne-t-il **deux** seuils ?

::: figure Inverseur à hystérésis : Ve sur e−, R2 ramène la sortie sur e+, R1 est à la masse
<svg viewBox="0 0 340 205"><title>Comparateur inverseur à hystérésis</title><polygon points="170 38 170 102 230 70" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="180" y="57" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="180" y="93" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="60 52 170 52" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="55" y="56" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><polyline points="170 88 140 88 140 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="140" cy="130" r="2.5" fill="#0f172a"/><polyline points="140 130 260 130 260 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="182" y="123" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="200" y="152" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><polyline points="140 130 140 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="133" y="142" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="128" y="164" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R1</text><polyline points="131 190 149 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="134 194 146 194" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="137 198 143 198" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="260" cy="70" r="2.5" fill="#0f172a"/><polyline points="230 70 295 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="300" y="74" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: propriete Les deux seuils de l'inverseur
La sortie est reliée à e+ : la référence V(e+) dépend de Vs, elle change donc avec l'état de la sortie.
:::

$$ V(e+) = Vs · R1 / (R1 + R2) $$

$$ Vh = +Vsat · R1 / (R1 + R2) , Vb = −Vsat · R1 / (R1 + R2) $$

**Vh** est le seuil haut (Ve monte), **Vb** le seuil bas (Ve descend). Avec une alimentation symétrique, les deux seuils sont **symétriques** par rapport à zéro.

::: exemple R1 = 1 kΩ, R2 = 2 kΩ, ±12 V, Ve sinusoïdal d'amplitude 8 V
1. **Calculer** R1/(R1 + R2) = 1/3, donc Vh = **+4 V** et Vb = **−4 V**.
2. **Partir** de Ve = −8 V : Ve < V(e+), la sortie vaut +12 V et e+ est à +4 V.
3. **Faire monter** Ve : à **+4 V**, Vd change de signe, Vs tombe à −12 V et e+ passe à −4 V.
4. **Faire descendre** Ve : rien ne change à +4 V ; il faut atteindre **−4 V** pour revenir à +12 V.

:::

La caractéristique est un **cycle d'hystérésis**, parcouru dans le sens indiqué par les flèches.

::: figure Cycle inverseur : le saut descendant se fait en Vh, le saut montant en Vb
<svg viewBox="0 0 340 200"><title>Cycle d'hystérésis inverseur</title><polyline points="30 100 315 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="170 190 170 15" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="318" y="94" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><text x="176" y="18" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text><polyline points="40 40 225 40 225 160 305 160" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="225 160 115 160 115 40" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polygon points="201 40 191 35 191 45" fill="#1d4ed8"/><polygon points="225 81 220 71 230 71" fill="#1d4ed8"/><polygon points="139 160 149 155 149 165" fill="#1d4ed8"/><polygon points="115 119 110 129 120 129" fill="#1d4ed8"/><text x="110" y="115" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vb</text><text x="230" y="115" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vh</text><text x="164" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+Vsat</text><text x="164" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−Vsat</text></svg>
:::

::: piege Croire que Ve entre les deux seuils fixe la sortie
Entre Vb et Vh, la sortie **garde son état précédent** : elle dépend du chemin suivi (effet de mémoire). Il faut savoir d'où l'on vient.
:::

::: retenir
Inverseur : ±Vsat · R1/(R1 + R2) ; Vh fait tomber la sortie, Vb la fait remonter.
:::

::: verifie
Un inverseur à hystérésis a R1 = 2 kΩ, R2 = 8 kΩ (sortie vers e+) et ±15 V. Calculer Vh et Vb.
---
R1/(R1 + R2) = 0,2 : **Vh = +3 V** et **Vb = −3 V**.
:::

## 🔃 Le comparateur à hystérésis non inverseur

On garde le retour par R2, mais Ve arrive maintenant sur **e+** à travers R1, et e− est à la masse.

Quelles valeurs de Ve font alors basculer la sortie ?

::: figure Non inverseur à hystérésis : Ve entre par R1 sur e+, R2 ramène la sortie, e− est à la masse
<svg viewBox="0 0 345 170"><title>Comparateur non inverseur à hystérésis</title><polygon points="180 68 180 132 240 100" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="87" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="190" y="123" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><polyline points="55 82 180 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="77" y="75" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="95" y="69" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R1</text><text x="50" y="86" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><circle cx="150" cy="82" r="2.5" fill="#0f172a"/><polyline points="150 82 150 35 270 35 270 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="192" y="28" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="210" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><polyline points="180 118 160 118 160 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="151 150 169 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="154 154 166 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="157 158 163 158" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="270" cy="100" r="2.5" fill="#0f172a"/><polyline points="240 100 305 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="310" y="104" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

Le potentiel de e+ est la moyenne pondérée de Ve et de Vs, par superposition. Le basculement a lieu quand il vaut 0.

$$ V(e+) = (R2 · Ve + R1 · Vs) / (R1 + R2) $$

$$ Vh = +Vsat · R1 / R2 , Vb = −Vsat · R1 / R2 $$

::: exemple R1 = 1 kΩ, R2 = 3 kΩ, ±12 V
1. **Seuils** : R1/R2 = 1/3, donc Vh = **+4 V** et Vb = **−4 V**.
2. **Ve croît** depuis −8 V : Vs vaut −12 V puis passe à **+12 V** quand Ve atteint +4 V.
3. **Ve décroît** depuis +8 V : Vs vaut +12 V puis revient à **−12 V** quand Ve atteint −4 V.

:::

::: figure Cycle non inverseur : le saut montant se fait en Vh, le saut descendant en Vb
<svg viewBox="0 0 340 200"><title>Cycle d'hystérésis non inverseur</title><polyline points="30 100 315 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="170 190 170 15" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="318" y="94" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ve</text><text x="176" y="18" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text><polyline points="40 160 225 160 225 40 305 40" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="225 40 115 40 115 160" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polygon points="201 160 191 155 191 165" fill="#1d4ed8"/><polygon points="225 69 220 79 230 79" fill="#1d4ed8"/><polygon points="139 40 149 35 149 45" fill="#1d4ed8"/><polygon points="115 131 110 121 120 121" fill="#1d4ed8"/><text x="110" y="115" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vb</text><text x="230" y="115" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vh</text><text x="164" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+Vsat</text><text x="164" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−Vsat</text></svg>
:::

| | Inverseur | Non inverseur |
| --- | --- | --- |
| Ve arrive sur | e− | e+, à travers R1 |
| Seuils | ±Vsat · R1/(R1 + R2) | ±Vsat · R1/R2 |
| En Vh (Ve croît), Vs passe à | −Vsat | +Vsat |

L'**hystérésis** évite les basculements répétés quand le signal tremble près du seuil, par exemple en régulation de température : on chauffe jusqu'à une température, puis on ne recommence qu'en dessous d'une autre, plus basse.

::: piege Appliquer la formule de l'inverseur au non inverseur
Le non inverseur a R1/R2, pas R1/(R1 + R2). Avec 1 kΩ et 3 kΩ, confondre les deux donnerait 3 V au lieu de 4 V.
:::

::: retenir
Non inverseur : ±Vsat · R1/R2 ; l'écart Vh − Vb est la largeur de l'hystérésis.
:::

::: verifie
Un non inverseur a R1 = 5 kΩ, R2 = 20 kΩ et ±12 V. Calculer Vh, Vb et la largeur de l'hystérésis.
---
R1/R2 = 0,25 : **Vh = +3 V**, **Vb = −3 V**, largeur **6 V**.
:::

## ⏱️ Le multivibrateur astable

Le manuel ajoute à l'inverseur à hystérésis un condensateur entre e− et la masse, et une résistance R entre la sortie et e−. Il n'y a plus de signal d'entrée, et pourtant la sortie oscille.

D'où vient ce créneau ?

::: definition Astable
Un montage **astable** n'a **aucun état stable** : il fournit seul un signal périodique rectangulaire. Il associe un comparateur à hystérésis et un circuit R, C, avec une alimentation symétrique.
:::

::: figure Astable : la sortie charge C à travers R ; e+ reçoit le pont R2, R1
<svg viewBox="0 0 340 228"><title>Multivibrateur astable</title><polygon points="170 63 170 127 230 95" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="180" y="82" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="180" y="118" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="90 77 170 77" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="130" cy="77" r="2.5" fill="#0f172a"/><polyline points="130 77 130 30 265 30 265 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="177" y="23" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="195" y="17" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R</text><polyline points="90 77 90 105" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="78 105 102 105" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="78 113 102 113" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 113 90 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="81 135 99 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="84 139 96 139" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="87 143 93 143" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="73" y="113" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">C</text><text x="100" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">Vc</text><polyline points="170 113 150 113 150 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="150" cy="160" r="2.5" fill="#0f172a"/><polyline points="150 160 265 160 265 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="187" y="153" width="36" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="205" y="182" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">R2</text><polyline points="150 160 150 212" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="143" y="170" width="14" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="138" y="192" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">R1</text><polyline points="141 212 159 212" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="144 216 156 216" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="147 220 153 220" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="265" cy="95" r="2.5" fill="#0f172a"/><polyline points="230 95 300 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="305" y="99" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

La tension Vc du condensateur joue le rôle de Ve sur e−. Les seuils sont ceux de l'inverseur : ±Vsat · R1/(R1 + R2).

::: methode Le cycle
1. **Vs = +Vsat** : C se **charge** à travers R, Vc monte vers +Vsat.
2. **Vc atteint Vh** : la sortie bascule à −Vsat.
3. **Vs = −Vsat** : C se **décharge** (puis se charge en sens inverse), Vc descend.
4. **Vc atteint Vb** : la sortie revient à +Vsat, et le cycle recommence.

:::

::: figure Vc oscille entre Vb et Vh pendant que Vs saute entre −12 V et +12 V
<svg viewBox="0 0 345 205"><title>Chronogrammes de Vc et de Vs d'un astable</title><polyline points="45 100 325 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="45 195 45 10" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="330" y="95" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">t</text><polyline points="45 52 315 52" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="45 148 315 148" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="45 28 110 28 110 172 175 172 175 28 240 28 240 172 305 172" fill="none" stroke="#b91c1c" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="45 148 47.5 140.8 50 134 52.5 127.7 55 121.7 57.5 116.1 60 110.8 62.5 105.8 65 101.1 67.5 96.7 70 92.6 72.5 88.7 75 85.1 77.5 81.7 80 78.4 82.5 75.4 85 72.6 87.5 69.9 90 67.4 92.5 65 95 62.8 97.5 60.7 100 58.7 102.5 56.9 105 55.2 107.5 53.5 110 52 110 52 112.5 59.2 115 66 117.5 72.3 120 78.3 122.5 83.9 125 89.2 127.5 94.2 130 98.9 132.5 103.3 135 107.4 137.5 111.3 140 114.9 142.5 118.3 145 121.6 147.5 124.6 150 127.4 152.5 130.1 155 132.6 157.5 135 160 137.2 162.5 139.3 165 141.3 167.5 143.1 170 144.8 172.5 146.5 175 148 175 148 177.5 140.8 180 134 182.5 127.7 185 121.7 187.5 116.1 190 110.8 192.5 105.8 195 101.1 197.5 96.7 200 92.6 202.5 88.7 205 85.1 207.5 81.7 210 78.4 212.5 75.4 215 72.6 217.5 69.9 220 67.4 222.5 65 225 62.8 227.5 60.7 230 58.7 232.5 56.9 235 55.2 237.5 53.5 240 52 240 52 242.5 59.2 245 66 247.5 72.3 250 78.3 252.5 83.9 255 89.2 257.5 94.2 260 98.9 262.5 103.3 265 107.4 267.5 111.3 270 114.9 272.5 118.3 275 121.6 277.5 124.6 280 127.4 282.5 130.1 285 132.6 287.5 135 290 137.2 292.5 139.3 295 141.3 297.5 143.1 300 144.8 302.5 146.5 305 148" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="32" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+12</text><text x="40" y="56" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">+8</text><text x="40" y="152" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−8</text><text x="40" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">−12</text><text x="318" y="30" font-size="11" font-weight="700" text-anchor="start" fill="#b91c1c">Vs</text><text x="318" y="66" font-size="11" font-weight="700" text-anchor="start" fill="#1d4ed8">Vc</text><polyline points="45 182 110 182" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="45 178 45 186" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 178 110 186" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><text x="77.5" y="197" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">TH</text><polyline points="110 182 175 182" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 178 110 186" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="175 178 175 186" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><text x="142.5" y="197" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">TL</text></svg>
:::

**TH** est la durée de l'état haut, **TL** celle de l'état bas. La période et la fréquence se lisent sur le chronogramme :

$$ T = TH + TL , f = 1 / T $$

::: exemple R1 = 10 kΩ, R2 = 5 kΩ, ±12 V ; on lit TH = TL = 2 ms
1. **Seuils** : R1/(R1 + R2) = 2/3, donc Vc oscille entre **−8 V et +8 V**.
2. **Période** : T = 2 + 2 = **4 ms**.
3. **Fréquence** : f = 1/0,004 = **250 Hz**.

:::

Un **potentiomètre** à la place de R règle la vitesse : R plus grande, C se charge plus lentement, **T augmente** ; les seuils ne changent pas. Le manuel ne donne pas de formule de la période : quand un sujet en fournit une, on l'applique.

::: piege Faire charger C jusqu'à Vsat
La charge est **interrompue** dès que Vc atteint Vh : la sortie bascule avant. Vc reste entre Vb et Vh.
:::

::: retenir
Astable : Vs rectangulaire, Vc entre Vb et Vh ; T = TH + TL.
:::

::: verifie
Sur un astable, on lit TH = 0,6 ms et TL = 1,4 ms. Que valent T et f ?
---
T = 0,6 + 1,4 = **2 ms**, f = 1/0,002 = **500 Hz**.
:::

## 💻 Le comparateur du PIC16F876A

Au lieu d'un boîtier à A.L.I., le microcontrôleur possède deux **comparateurs analogiques** intégrés. Le manuel compare une sinusoïde à une tension réglable.

Comment dire au PIC quelles broches comparer ?

::: definition Le registre CMCON
Chaque comparateur met sa sortie à 1 quand **VIN+ > VIN−** (sortie non inversée). Le registre **CMCON** choisit le mode et les inversions.
:::

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 à 0 |
| --- | --- | --- | --- | --- | --- |
| C2OUT | C1OUT | C2INV | C1INV | CIS | CM2 CM1 CM0 |

- C1OUT et C2OUT : états des sorties (lecture) ;
- C1INV et C2INV : à 1, la sortie correspondante est inversée ;
- CIS : multiplexage des entrées RA0/RA3 et RA1/RA2 ;
- CM2 à CM0 : choix du mode. **010** : deux comparateurs indépendants, sans sortie sur broche ; **011** : les mêmes, avec sorties sur **RA4** (C1) et **RA5** (C2) (document constructeur du PIC16F87XA).

::: figure Le comparateur C2 du PIC : VIN+ sur RA2, VIN− sur RA1, sortie sur RA5
<svg viewBox="0 0 345 155"><title>Comparateur C2 du PIC16F876A</title><rect x="100" y="20" width="160" height="120" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/><text x="180" y="36" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">PIC16F876A</text><polyline points="45 65 100 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="106" y="69" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">RA2</text><polyline points="45 115 100 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="106" y="119" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">RA1</text><text x="40" y="69" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Ue</text><text x="40" y="119" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Vref</text><polygon points="160 55 160 125 220 90" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="169" y="75" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><text x="169" y="113" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">−</text><text x="188" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">C2</text><polyline points="135 65 150 65 150 71 160 71" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="135 115 150 115 150 109 160 109" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="220 90 232 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="256" y="94" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RA5</text><polyline points="260 90 310 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="315" y="94" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vs</text></svg>
:::

::: exemple Comparer Ue (sur RA2) à Vref (sur RA1), sortie sur RA5
1. **Choisir le mode** avec sortie sur broche : CM = 011.
2. **Laisser** C2INV, C1INV et CIS à 0 : CMCON = 0x03.
3. **Régler** TRISA : RA0 à RA3 en entrées (1), RA4 et RA5 en sorties (0), soit 0x0F.

:::

```c
void main()
{
  TRISA = 0x0F;    // RA0 à RA3 en entrée, RA4 et RA5 en sortie
  CMCON = 0x03;    // deux comparateurs indépendants, sorties sur RA4 et RA5
  while (1) { }    // le comparateur travaille seul
}
```

En MikroPascal, le langage des sujets d'examen, la même configuration s'écrit : `TRISA:=$0F; CMCON:=$03;`.

::: piege Choisir le mode sans sortie sur broche
Avec CM = 010, la comparaison a lieu mais **aucune broche** ne recopie le résultat : on ne la lit que dans les bits C1OUT et C2OUT.
:::

::: retenir
CMCON : 0x03 pour deux comparateurs avec sorties RA4, RA5 ; un bit C_INV à 1 inverse la sortie.
:::

::: verifie
Comment obtenir un comparateur **inverseur** sur C2 sans toucher au câblage, avec sortie sur RA5 ?
---
Mettre C2INV (bit 5) à 1 en gardant CM = 011 : **CMCON = 0x23**.
:::

> 🏆 Tu sais lire un comparateur, calculer ses seuils, piloter un relais et fabriquer un signal carré : le signe de Vd décide de tout.
