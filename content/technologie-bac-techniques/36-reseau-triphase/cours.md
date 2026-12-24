# ⚡ Le réseau triphasé

> 💡 « Trois tensions qui se relaient sans jamais tomber ensemble : voilà ce qui arrive à l'atelier par quatre fils. »

L'énergie électrique est produite puis transportée en **triphasé** : un transformateur élève la tension, une ligne la transporte, un autre transformateur l'abaisse près des usines et des maisons. Au laboratoire comme à l'atelier, on dispose de ce réseau sur une prise à plusieurs bornes.

## 🔌 Phases, neutre : deux sortes de tensions

Au tableau du laboratoire, on voit quatre conducteurs. Un voltmètre branché entre deux d'entre eux affiche 230 V, entre deux autres 400 V.

Pourquoi deux valeurs différentes sur la même arrivée ?

::: definition Tension simple et tension composée
Le réseau comporte trois fils de **phase** (L1, L2, L3, parfois notés R, S, T) et un fil **neutre** (N). La **tension simple** se mesure entre une phase et le neutre : v1, v2, v3 (valeur efficace **V**). La **tension composée** se mesure entre deux phases : u12, u23, u31 (valeur efficace **U**).
:::

::: figure Le premier voltmètre touche le neutre, le second relie deux phases
<svg viewBox="0 0 350 165"><title>Trois phases, un neutre et deux voltmètres</title><polyline points="50 30 330 30" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="38" y="34" font-size="13" font-weight="700" text-anchor="end" fill="#0f172a">L1</text><polyline points="50 65 330 65" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="38" y="69" font-size="13" font-weight="700" text-anchor="end" fill="#0f172a">L2</text><polyline points="50 100 330 100" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="38" y="104" font-size="13" font-weight="700" text-anchor="end" fill="#0f172a">L3</text><polyline points="50 145 330 145" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="38" y="149" font-size="13" font-weight="700" text-anchor="end" fill="#0f172a">N</text><polyline points="120 30 120 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="30" r="2.5" fill="#0f172a"/><circle cx="120" cy="145" r="2.5" fill="#0f172a"/><circle cx="120" cy="122" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="120" y="126" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V</text><text x="138" y="126" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">mesure V1</text><polyline points="240 30 240 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="240" cy="30" r="2.5" fill="#0f172a"/><circle cx="240" cy="65" r="2.5" fill="#0f172a"/><circle cx="240" cy="47.5" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="240" y="51.5" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V</text><text x="258" y="51" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">mesure U12</text></svg>
:::

Sur la figure, le voltmètre de gauche relie L1 à N : il lit V1. Celui de droite relie L1 à L2 : il lit U12.

::: exemple Lire les relevés du laboratoire
1. **Repérer** le neutre : un branchement phase et neutre donne une tension simple.
2. **Lire** V1 = V2 = V3 = 230 V : les trois tensions simples ont la même valeur efficace.
3. **Lire** U12 = U23 = U31 = 400 V : les trois tensions composées aussi.

:::

::: piege Confondre « trois phases » et « trois fils en tout »
Le réseau qui offre les deux tensions a **quatre** fils. Sans le neutre, on ne dispose que des tensions composées entre les trois phases.
:::

::: verifie
On branche un voltmètre entre L3 et N, puis entre L2 et L3. Nommer chaque tension mesurée.
---
L3 et N : une phase et le neutre, donc la tension **simple** v3. L2 et L3 : deux phases, donc la tension **composée** u23.
:::

## 📏 Valeur efficace, valeur maximale, fréquence

Le voltmètre affiche 230 V, mais l'oscilloscope montre une sinusoïde qui monte bien plus haut.

Quelle est la hauteur de la crête, et à quel rythme revient-elle ?

::: definition Valeur efficace et valeur maximale
La valeur **efficace** (V ou U) est celle qu'indique le voltmètre. La valeur **maximale** (Vmax ou Umax) est la crête de la sinusoïde :
:::

$$ Vmax = V × √2 et Umax = U × √2 $$

En Tunisie, la **fréquence** est f = 50 Hz. La **période** vaut T = 1/f et la pulsation ω = 2πf = 100π rad/s.

Un réseau se désigne par **V / U** : 230 V / 400 V (Tunisie), 127 V / 220 V, 380 V / 660 V.

::: exemple La crête de la tension simple tunisienne
1. **Relever** la valeur efficace : V = 230 V.
2. **Multiplier** par √2 pour obtenir la crête : Vmax = 230 × √2 ≈ **325 V**.
3. **Calculer** la durée d'un cycle : T = 1/50 = 0,02 s = 20 ms.

:::

::: piege Écrire la valeur efficace devant le sinus
Dans v(t) = … sin(ωt), le nombre placé devant le sinus est la crête. Écrire 230 sin(100πt) donne une tension trop faible : il faut 230√2 sin(100πt).
:::

::: verifie
Sur le réseau 230 V / 400 V, quelle est la valeur maximale d'une tension composée ?
---
La composée a pour valeur efficace 400 V, donc Umax = 400 × √2 ≈ **566 V**.
:::

## 🌀 Les trois tensions simples

Les trois voies de l'oscilloscope montrent trois sinusoïdes de même hauteur, qui n'arrivent pas à leur crête en même temps.

Comment écrire ce décalage ?

::: figure Chaque courbe reproduit la précédente avec un retard d'un tiers de période
<svg viewBox="0 0 440 212"><title>Trois sinusoïdes décalées d’un tiers de période</title><polyline points="40 110 425 110" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="425 110 416.7 113.5 416.7 106.5" fill="#0f172a"/><polyline points="40 200 40 22" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="40 22 43.5 30.3 36.5 30.3" fill="#0f172a"/><text x="425" y="126" font-size="12" font-weight="500" text-anchor="end" fill="#0f172a">ωt</text><text x="34" y="114" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">0</text><polyline points="160 30 160 190" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><text x="160" y="204" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">2π/3</text><polyline points="280 30 280 190" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><text x="280" y="204" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">4π/3</text><polyline points="400 30 400 190" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><text x="400" y="204" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">2π</text><polyline points="40 110 45 103.9 50 97.8 55 91.9 60 86.1 65 80.4 70 75 75 69.8 80 65 85 60.5 90 56.4 95 52.7 100 49.4 105 46.6 110 44.2 115 42.4 120 41.1 125 40.3 130 40 135 40.3 140 41.1 145 42.4 150 44.2 155 46.6 160 49.4 165 52.7 170 56.4 175 60.5 180 65 185 69.8 190 75 195 80.4 200 86.1 205 91.9 210 97.8 215 103.9 220 110 225 116.1 230 122.2 235 128.1 240 133.9 245 139.6 250 145 255 150.2 260 155 265 159.5 270 163.6 275 167.3 280 170.6 285 173.4 290 175.8 295 177.6 300 178.9 305 179.7 310 180 315 179.7 320 178.9 325 177.6 330 175.8 335 173.4 340 170.6 345 167.3 350 163.6 355 159.5 360 155 365 150.2 370 145 375 139.6 380 133.9 385 128.1 390 122.2 395 116.1 400 110" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 170.6 45 173.4 50 175.8 55 177.6 60 178.9 65 179.7 70 180 75 179.7 80 178.9 85 177.6 90 175.8 95 173.4 100 170.6 105 167.3 110 163.6 115 159.5 120 155 125 150.2 130 145 135 139.6 140 133.9 145 128.1 150 122.2 155 116.1 160 110 165 103.9 170 97.8 175 91.9 180 86.1 185 80.4 190 75 195 69.8 200 65 205 60.5 210 56.4 215 52.7 220 49.4 225 46.6 230 44.2 235 42.4 240 41.1 245 40.3 250 40 255 40.3 260 41.1 265 42.4 270 44.2 275 46.6 280 49.4 285 52.7 290 56.4 295 60.5 300 65 305 69.8 310 75 315 80.4 320 86.1 325 91.9 330 97.8 335 103.9 340 110 345 116.1 350 122.2 355 128.1 360 133.9 365 139.6 370 145 375 150.2 380 155 385 159.5 390 163.6 395 167.3 400 170.6" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 3"/><polyline points="40 49.4 45 52.7 50 56.4 55 60.5 60 65 65 69.8 70 75 75 80.4 80 86.1 85 91.9 90 97.8 95 103.9 100 110 105 116.1 110 122.2 115 128.1 120 133.9 125 139.6 130 145 135 150.2 140 155 145 159.5 150 163.6 155 167.3 160 170.6 165 173.4 170 175.8 175 177.6 180 178.9 185 179.7 190 180 195 179.7 200 178.9 205 177.6 210 175.8 215 173.4 220 170.6 225 167.3 230 163.6 235 159.5 240 155 245 150.2 250 145 255 139.6 260 133.9 265 128.1 270 122.2 275 116.1 280 110 285 103.9 290 97.8 295 91.9 300 86.1 305 80.4 310 75 315 69.8 320 65 325 60.5 330 56.4 335 52.7 340 49.4 345 46.6 350 44.2 355 42.4 360 41.1 365 40.3 370 40 375 40.3 380 41.1 385 42.4 390 44.2 395 46.6 400 49.4" fill="none" stroke="#15803d" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="2 3"/><text x="130" y="32" font-size="13" font-weight="700" text-anchor="middle" fill="#b91c1c">v1</text><text x="250" y="32" font-size="13" font-weight="700" text-anchor="middle" fill="#1d4ed8">v2</text><text x="370" y="32" font-size="13" font-weight="700" text-anchor="middle" fill="#15803d">v3</text></svg>
:::

La courbe v2 passe par zéro en montant à ωt = 2π/3, et v3 à ωt = 4π/3 : ces angles sont les retards écrits dans les formules.

::: propriete Système triphasé équilibré
Les trois tensions ont la même fréquence, la même valeur efficace et sont déphasées de **2π/3** (120°) les unes par rapport aux autres :
:::

$$ v1(t) = V√2 sin(ωt) $$

$$ v2(t) = V√2 sin(ωt − 2π/3) $$

$$ v3(t) = V√2 sin(ωt − 4π/3) $$

À **chaque instant**, leur somme est nulle : v1 + v2 + v3 = 0.

::: exemple Les trois tensions à l'instant t = 0 sur le réseau 230 V / 400 V
1. **v1** : 230√2 sin(0) = 0 V.
2. **v2** : 230√2 sin(−2π/3) ≈ −282 V, car v2 est en retard sur v1.
3. **v3** : 230√2 sin(−4π/3) ≈ +282 V.
4. **Somme** : 0 − 282 + 282 = 0, comme prévu.

:::

::: piege Additionner les valeurs efficaces
La somme nulle porte sur les valeurs **instantanées** (ou sur les vecteurs). Les valeurs efficaces sont toutes positives : 230 + 230 + 230 ne vaut pas 0.
:::

::: verifie
À un instant donné, un système équilibré présente v1 = +150 V et v2 = −50 V. Que vaut v3 ?
---
La somme est nulle à chaque instant, donc v3 = −(150 − 50) = **−100 V**.
:::

## 🔗 Les tensions composées et la loi des mailles

Le voltmètre entre L1 et L2 ne touche pas le neutre.

Comment relier sa mesure aux tensions simples ?

La tension u12 va de la phase 2 vers la phase 1. La **loi des mailles** dans la boucle L1, L2, N donne u12 + v2 − v1 = 0, donc :

$$ u12 = v1 − v2 $$

De même u23 = v2 − v3 et u31 = v3 − v1. Les mesures montrent que le rapport U/V vaut √3 ≈ 1,732 :

$$ U = √3 × V $$

::: propriete Expressions des tensions composées
Les tensions composées forment aussi un système équilibré (déphasées de 2π/3). Chacune est en **avance de π/6** sur la tension simple de même premier indice :
:::

$$ u12(t) = U√2 sin(ωt + π/6) $$

$$ u23(t) = U√2 sin(ωt − π/2) $$

$$ u31(t) = U√2 sin(ωt − 7π/6) $$

::: exemple Du réseau 127 V à sa tension composée
1. **Partir** de la tension simple : V = 127 V.
2. **Multiplier** par √3 : U = √3 × 127 ≈ **220 V**.
3. **Écrire** u12(t) = 220√2 sin(100πt + π/6), en avance de π/6 sur v1.

:::

::: piege Écrire U = 2 × V
u12 est la différence de deux tensions décalées dans le temps : leurs crêtes ne s'ajoutent pas au même instant. Le rapport est √3, et non 2.
:::

::: verifie
Un réseau a une tension composée U = 660 V. Quelle est sa tension simple ?
---
On isole V dans U = √3 × V : V = 660/√3 ≈ **381 V** (réseau noté 380 V / 660 V).
:::

## 🧭 La représentation de Fresnel

Comparer trois sinusoïdes sur un même graphe devient vite confus.

Comment voir d'un coup d'œil les amplitudes et les déphasages ?

::: methode Placer les vecteurs
1. **Choisir** V1 comme référence, horizontal ; le sens positif est le sens trigonométrique.
2. **Tracer** V2 à −2π/3 et V3 à −4π/3 (soit +2π/3), de même longueur.
3. **Construire** U12 = V1 + (−V2) : ajouter à V1 l'opposé de V2.

:::

::: figure La somme de V1 et de l'opposé de V2 donne U12, plus long et en avance sur V1
<svg viewBox="0 0 300 225"><title>Construction de U12 à partir de V1 et de moins V2</title><polyline points="130 130 205 130" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="205 130 196.7 133.5 196.7 126.5" fill="#b91c1c"/><polyline points="130 130 92.5 195" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="92.5 195 93.6 186 99.7 189.5" fill="#1d4ed8"/><polyline points="130 130 92.5 65" fill="none" stroke="#15803d" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="92.5 65 99.7 70.5 93.6 74" fill="#15803d"/><polyline points="130 130 167.5 65" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 3"/><polygon points="167.5 65 166.4 74 160.3 70.5" fill="#1d4ed8"/><polyline points="130 130 242.5 65" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="242.5 65 237.1 72.2 233.6 66.2" fill="#0f172a"/><polyline points="205 130 242.5 65 167.5 65" fill="none" stroke="#64748b" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><text x="220" y="134" font-size="13" font-weight="700" text-anchor="middle" fill="#b91c1c">V1</text><text x="85" y="211.9" font-size="13" font-weight="700" text-anchor="middle" fill="#1d4ed8">V2</text><text x="85" y="56.1" font-size="13" font-weight="700" text-anchor="middle" fill="#15803d">V3</text><text x="175" y="56.1" font-size="13" font-weight="700" text-anchor="middle" fill="#1d4ed8">−V2</text><text x="258.2" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">U12</text><path d="M 170 130 A 40 40 0 0 0 164.6 110" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="184" y="124" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">π/6</text></svg>
:::

La longueur d'un vecteur représente la valeur efficace, son angle avec V1 représente le déphasage.

::: exemple Construire U12 sur le réseau 230 V / 400 V
1. **Longueur** de V1 et de V2 : 230 V, avec 2π/3 entre eux.
2. **Retourner** V2 pour obtenir −V2 : il fait alors π/3 avec V1.
3. **Additionner** : la diagonale fait π/6 avec V1 et mesure environ 400 V.

:::

::: piege Tracer V1 + V2 à la place de V1 − V2
La loi des mailles donne une **différence**. La somme V1 + V2 est égale à −V3 : elle a la longueur d'une tension simple, pas 400 V.
:::

::: verifie
Comment construit-on U31, et de combien est-il en avance sur V3 ?
---
u31 = v3 − v1, donc U31 = V3 + (−V1). Comme toute tension composée par rapport à la simple de même premier indice, il est en avance de **π/6** sur V3.
:::

## 🔺 Brancher trois récepteurs identiques : étoile ou triangle

Un four possède trois résistances identiques. On peut les raccorder au réseau de deux façons.

Quelle tension reçoit chacune, et quel courant passe dans la ligne ?

::: definition Courant de ligne et courant d'enroulement
Le courant **de ligne** I circule dans un fil du réseau. Le courant **J** traverse un récepteur (résistance ou enroulement).
:::

::: figure En étoile les trois récepteurs partagent un point N, en triangle chacun relie deux phases
<svg viewBox="0 0 440 190"><title>Trois résistances identiques en étoile puis en triangle</title><text x="100" y="18" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Étoile</text><text x="330" y="18" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Triangle</text><polyline points="40 40 40 80 100 120" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 40 100 120" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="160 40 160 80 100 120" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="93" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(33.7 70 100)"/><rect x="82" y="71" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(90 100 78)"/><rect x="112" y="93" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(-33.7 130 100)"/><circle cx="100" cy="120" r="2.5" fill="#0f172a"/><text x="100" y="138" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">N</text><text x="40" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L1</text><text x="100" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L2</text><text x="160" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L3</text><polyline points="40 44 40 66" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="40 66 36.5 57.7 43.5 57.7" fill="#b91c1c"/><text x="32" y="60" font-size="13" font-weight="700" text-anchor="end" fill="#b91c1c">I</text><text x="52" y="118" font-size="13" font-weight="700" text-anchor="middle" fill="#b91c1c">J = I</text><polyline points="330 70 265 170 395 170 330 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="330 40 330 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="245 40 245 170 265 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="415 40 415 170 395 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="330" cy="70" r="2.5" fill="#0f172a"/><circle cx="265" cy="170" r="2.5" fill="#0f172a"/><circle cx="395" cy="170" r="2.5" fill="#0f172a"/><rect x="279.5" y="113" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(-57 297.5 120)"/><rect x="312" y="163" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(0 330 170)"/><rect x="344.5" y="113" width="36" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" transform="rotate(57 362.5 120)"/><text x="345" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L1</text><text x="245" y="34" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L2</text><text x="415" y="34" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L3</text><polyline points="330 43 330 62" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="330 62 326.5 53.7 333.5 53.7" fill="#b91c1c"/><text x="322" y="57" font-size="13" font-weight="700" text-anchor="end" fill="#b91c1c">I</text><polyline points="342 89 352 104" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="352 104 344.5 99 350.3 95.2" fill="#b91c1c"/><text x="358" y="95" font-size="13" font-weight="700" text-anchor="start" fill="#b91c1c">J</text></svg>
:::

Sur la figure, en étoile le fil L1 ne mène qu'à une résistance (J = I) ; en triangle il se partage entre deux côtés.

| Couplage | Tension aux bornes d'un récepteur | Courants |
|---|---|---|
| Étoile | V | I = J |
| Triangle | U | I = √3 × J |

Ces relations supposent les trois récepteurs identiques. La puissance active totale s'écrit, pour les deux couplages :

$$ P = √3 × U × I × cos φ $$

Pour des résistances, cos φ = 1, et P est trois fois la puissance d'une résistance.

On la mesure avec des **wattmètres**. Avec le neutre, un seul suffit : P = 3 × P1. Sans neutre, on en place deux : P = P1 + P2.

::: exemple Trois résistances de 46 Ω en étoile sur 230 V / 400 V
1. **Tension** d'une résistance : en étoile, V = 230 V.
2. **Courant** : J = 230/46 = 5 A, et I = J = 5 A.
3. **Puissance** : P = √3 × 400 × 5 × 1 ≈ 3 450 W.
4. **Wattmètres** (sans neutre) : le manuel donne Q = √3 (P1 − P2) ; des résistances n'ont pas de puissance réactive, donc P1 = P2 ≈ 1 725 W.

:::

::: piege Appliquer √3 au courant en étoile
En étoile, le fil de ligne et la résistance sont en série : le courant est le même. Le facteur √3 entre courants n'existe qu'en **triangle**.
:::

::: retenir
Étoile : tension V, I = J. Triangle : tension U, I = √3 J. Dans les deux cas P = √3 U I cos φ.
:::

::: verifie
Trois résistances de 80 Ω sont en triangle sur U = 400 V. Calculer J puis I.
---
En triangle chaque résistance reçoit U : J = 400/80 = **5 A**, puis I = √3 × 5 ≈ **8,66 A**.
:::

Le moteur asynchrone triphasé, avec ses trois enroulements, reprend ces deux couplages : il est étudié à partir du chapitre 37.

> 🏆 Tu sais lire un réseau triphasé, l'écrire, le dessiner et y brancher une charge.
