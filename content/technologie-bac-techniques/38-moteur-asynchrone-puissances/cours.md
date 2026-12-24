# ⚙️ Le moteur asynchrone : puissances et caractéristiques

> 💡 « Ce que le moteur prend au réseau n'arrive jamais en entier sur son arbre. »

Au banc d'essai du manuel, un moteur asynchrone entraîne un frein : on mesure ce qu'il absorbe au réseau, puis ce que rend son arbre. Ce chapitre suit l'énergie entre les deux et lit les courbes du moteur. La vitesse, le glissement et le couplage sont au chapitre 37 ; le démarrage et la protection, au chapitre 39.

Valeurs d'illustration : le moteur des exemples est alimenté sous U = 400 V entre phases, à 50 Hz, et possède 4 pôles (ns = 1500 tr/min).

## ⚡ La puissance absorbée au réseau

Un moteur en marche appelle du courant sur les trois phases. Une partie de ce qu'il demande devient travail et chaleur, une autre ne sert qu'à entretenir le champ magnétique.

Comment chiffrer chacune de ces parts ?

::: definition Puissances active, réactive et apparente
La puissance **active** Pa (en W) est consommée ; la puissance **réactive** Q (en VAR) entretient le champ ; la puissance **apparente** S (en VA) est ce que la ligne doit transporter.
:::

$$ Pa = √3 × U × I × cos φ $$

$$ Q = √3 × U × I × sin φ $$

$$ S = √3 × U × I $$

U est la tension entre deux phases, I le courant dans un fil de ligne, cos φ le **facteur de puissance**. Ces formules valent en étoile comme en triangle.

::: figure La puissance apparente est l'hypoténuse : S² = Pa² + Q²
<svg viewBox="0 0 340 190"><title>Triangle des puissances</title><polyline points="40 150 260 150 260 40 40 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="248" y="138" width="12" height="12" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="150" y="170" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">P en W (active)</text><text x="266" y="98" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">Q en VAR</text><text x="122" y="84" font-size="12" font-weight="700" text-anchor="end" fill="#0f172a">S en VA</text><polyline points="80 150 77 132" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="96" y="142" font-size="14" font-weight="700" text-anchor="middle" fill="#1d4ed8">φ</text></svg>
:::

::: exemple Retrouver cos φ à partir de Pa
1. **Mesures** : U = 400 V, I = 6 A, Pa = 3400 W.
2. **Apparente** : S = √3 × 400 × 6 ≈ 4157 VA, car on ne regarde encore que U et I.
3. **Facteur** : cos φ = Pa / S = 3400 / 4157 ≈ **0,82**.

:::

::: piege Oublier le √3 ou prendre la tension simple
Écrire Pa = U × I × cos φ donne une puissance trois fois trop faible dans le rapport √3 ; U est toujours la tension **entre phases** dans cette formule.
:::

À vide, le moteur ne fournit rien à l'arbre : son cos φ est faible (souvent autour de 0,2), alors qu'il est élevé en charge.

::: verifie
Sous 400 V, un moteur absorbe I = 4 A avec cos φ = 0,75. Que vaut Pa ?
---
Pa = √3 × 400 × 4 × 0,75 ≈ **2078 W**.
:::

## 📟 Mesurer avec un ou deux wattmètres

Au laboratoire, on veut lire la puissance absorbée par le moteur avec des wattmètres.

Combien d'appareils faut-il, et comment les brancher ?

::: definition Méthodes de mesure
**Un seul wattmètre** (fil neutre présent, récepteur équilibré) : il lit le courant d'une phase et la tension entre cette phase et le neutre, P1 ; alors P = 3 × P1. **Deux wattmètres** (sans neutre) : on additionne leurs indications.
:::

$$ Pa = P1 + P2 $$

$$ Q = √3 × (P1 − P2) $$

::: figure Les circuits tension des deux wattmètres reviennent tous deux sur la phase T
<svg viewBox="0 0 360 200"><title>Branchement de deux wattmètres</title><text x="18" y="44" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">R</text><text x="18" y="94" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">S</text><text x="18" y="144" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">T</text><polyline points="30 40 86 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="114 40 290 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="30 90 146 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="174 90 290 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="30 140 290 140" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="100" cy="40" r="14" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="100" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W1</text><circle cx="160" cy="90" r="14" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W2</text><polyline points="100 54 100 140" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="160 104 160 140" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="100" cy="140" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="160" cy="140" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><rect x="290" y="25" width="56" height="130" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="318" y="94" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">M 3~</text><text x="180" y="178" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">W1 : courant de R, tension R-T</text><text x="180" y="194" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">W2 : courant de S, tension S-T</text></svg>
:::

::: exemple Lire un essai en charge à deux wattmètres
1. **Indications** : P1 = 2390 W, P2 = 1010 W.
2. **Active** : Pa = 2390 + 1010 = **3400 W**.
3. **Réactive** : Q = √3 × (2390 − 1010) ≈ 2390 VAR, car la différence des lectures mesure le décalage courant-tension.

:::

::: piege Additionner sans regarder le signe
À vide, un des wattmètres peut dévier **en sens inverse** : son indication se compte alors **négative** dans la somme et dans la différence. Avec P1 = 250 W et une lecture inversée de 30 W, Pa = 250 − 30 = 220 W, et non 280 W.
:::

Une fois Pa et Q connues, on retrouve le facteur de puissance : cos φ = Pa / √(Pa² + Q²).

::: verifie
Un wattmètre unique, avec neutre, indique 640 W. Que vaut la puissance absorbée ?
---
Pa = 3 × 640 = **1920 W**.
:::

## 🔥 Les pertes par effet Joule au stator

Le courant échauffe les trois enroulements. À l'ohmmètre, on ne peut pas toucher un enroulement seul : on mesure entre deux bornes du stator.

Comment passer de cette mesure aux pertes ?

::: definition R et r
**R** est la résistance mesurée **entre deux bornes** (entre deux phases) du stator. **r** est la résistance d'**un enroulement**. Avec I le courant de ligne et J le courant dans un enroulement :
:::

$$ pjs = 3/2 × R × I² $$

$$ pjs = 3 × r × J² $$

La première formule vaut en étoile et en triangle, la deuxième aussi. En étoile (J = I), on peut aussi écrire pjs = 3 r I² ; en triangle (I = √3 J), pjs = r I².

::: figure Entre A et B, l'ohmmètre voit deux enroulements en série, ou un enroulement en parallèle avec les deux autres
<svg viewBox="0 0 360 190"><title>Résistance entre deux bornes en étoile et en triangle</title><text x="85" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Étoile</text><polyline points="85 90 40 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="85 90 130 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="85 90 85 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="78" y="48" width="14" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="102" y="66" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><rect x="51" y="104" width="14" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="42" y="112" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><rect x="105" y="104" width="14" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="128" y="112" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><circle cx="40" cy="145" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="130" cy="145" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="85" cy="40" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="85" y="170" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">R = 2r</text><text x="28" y="161" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">A</text><text x="142" y="161" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">B</text><text x="265" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Triangle</text><polyline points="265 40 215 140 315 140 265 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="233" y="76" width="14" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="226" y="80" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><rect x="283" y="76" width="14" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="306" y="80" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><rect x="250" y="133" width="30" height="14" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="265" y="128" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">r</text><circle cx="215" cy="140" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="315" cy="140" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="265" cy="40" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="265" y="170" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">R = 2r / 3</text><text x="203" y="156" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">A</text><text x="327" y="156" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">B</text></svg>
:::

::: exemple Calculer les pertes en charge
1. **Mesure** : R = 4 Ω entre deux phases ; courant de ligne I = 6 A.
2. **Formule** : on a R, donc pjs = 3/2 × R × I², sans se soucier du couplage.
3. **Calcul** : pjs = 1,5 × 4 × 36 = **216 W**.

:::

::: piege Prendre R pour r
Avec R entre deux phases, « 3 R I² » double les pertes d'une étoile (R = 2r). Toujours dire quelle résistance on a mesurée avant de choisir la formule.
:::

::: verifie
Un stator en étoile a des enroulements de r = 1,5 Ω et absorbe I = 8 A en ligne. Que vaut pjs ?
---
En étoile, J = I = 8 A : pjs = 3 × 1,5 × 64 = **288 W**.
:::

## 🌬️ L'essai à vide : les pertes constantes

On fait tourner le moteur sans rien entraîner. Il absorbe pourtant de la puissance.

Où part-elle ?

::: definition Pertes constantes
Les **pertes constantes** pc regroupent les **pertes fer** dans le stator pfs et les **pertes mécaniques** pm (frottements, ventilation). Elles sont supposées les mêmes à vide et en charge. À vide, g ≈ 0 : les pertes Joule du rotor sont négligeables.
:::

$$ pc = Pa0 − pjs0 $$

::: figure La puissance à vide se partage en pertes Joule du stator et pertes constantes
<svg viewBox="0 0 340 130"><title>Répartition de la puissance absorbée à vide</title><rect x="20" y="40" width="300" height="34" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><rect x="20" y="40" width="40" height="34" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><rect x="60" y="40" width="130" height="34" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="190" y="40" width="130" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="170" y="24" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">Pa0 : tout ce que le moteur absorbe à vide</text><text x="40" y="61" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">pjs0</text><text x="125" y="61" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">pfs</text><text x="255" y="61" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">pm</text><polyline points="60 82 60 90 320 90 320 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="190" y="108" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">pc = pfs + pm = Pa0 − pjs0</text></svg>
:::

::: exemple Exploiter un essai à vide
1. **Mesures** : Pa0 = 324 W, I0 = 2 A, R = 4 Ω entre deux phases.
2. **Joule à vide** : pjs0 = 1,5 × 4 × 2² = 24 W, car le courant à vide échauffe quand même les enroulements.
3. **Pertes constantes** : pc = 324 − 24 = 300 W.
4. **Partage** : le manuel les suppose égales, pfs = pm = **150 W**.

:::

Si l'énoncé donne pm (ou pfs) à part, on ne partage pas : pfs = pc − pm.

::: verifie
Un essai à vide donne pc = 180 W, avec pm = 110 W. Que valent les pertes fer ?
---
pfs = 180 − 110 = **70 W**.
:::

## 📊 Le bilan des puissances en charge

Le moteur entraîne maintenant le frein. La puissance entre par le stator, franchit l'entrefer grâce au champ tournant, puis sort par l'arbre.

Que reste-t-il à chaque étage ?

::: definition Puissances du bilan
**Ptr** (ou Pem) : puissance transmise au rotor. **P′** : puissance mécanique du rotor. **Pu** : puissance utile sur l'arbre.
:::

$$ Ptr = Pa − (pjs + pfs) $$

$$ pjr = g × Ptr $$

$$ P′ = Ptr × (1 − g) $$

$$ Pu = P′ − pm $$

::: figure La puissance rétrécit à chaque étage : les flèches rouges sortent du moteur
<svg viewBox="0 0 380 170"><title>Bilan des puissances du moteur asynchrone</title><text x="18" y="56" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">Pa</text><polyline points="6 64 38 64" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="44,64 36,60 36,68" fill="#0f172a"/><rect x="44" y="44" width="58" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="73" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">stator</text><polyline points="102 64 142 64" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="148,64 140,60 140,68" fill="#0f172a"/><text x="125" y="56" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">Ptr</text><rect x="148" y="44" width="58" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="177" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">rotor</text><polyline points="206 64 246 64" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="252,64 244,60 244,68" fill="#0f172a"/><text x="229" y="56" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">P′</text><rect x="252" y="44" width="58" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="281" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">arbre</text><polyline points="310 64 366 64" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="372,64 364,60 364,68" fill="#0f172a"/><text x="345" y="56" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">Pu</text><polyline points="73 84 73 116" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="73,122 69,114 77,114" fill="#b91c1c"/><polyline points="177 84 177 116" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="177,122 173,114 181,114" fill="#b91c1c"/><polyline points="281 84 281 116" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="281,122 277,114 285,114" fill="#b91c1c"/><text x="73" y="138" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">pjs + pfs</text><text x="177" y="138" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">pjr = g·Ptr</text><text x="281" y="138" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">pm</text><text x="190" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">champ tournant : Ptr passe du stator au rotor</text></svg>
:::

::: exemple Le bilan du moteur à 1440 tr/min
1. **Entrée** : Pa = 3400 W ; pjs = 216 W ; pfs = pm = 150 W.
2. **Au rotor** : Ptr = 3400 − 216 − 150 = 3034 W, ce que le champ tournant transmet.
3. **Glissement** : g = (1500 − 1440) / 1500 = 0,04, donc pjr = 0,04 × 3034 ≈ 121 W.
4. **Mécanique** : P′ = 3034 − 121 = 2913 W.
5. **Utile** : Pu = 2913 − 150 ≈ **2763 W**, les frottements sont prélevés en dernier.

:::

::: piege Multiplier le glissement par Pa
g s'applique à la puissance **transmise au rotor**, pas à la puissance absorbée : pjr = g × Ptr.
:::

La relation inverse sert aussi : Ptr = P′ / (1 − g), avec P′ = Pu + pm.

::: verifie
Ptr = 1800 W et g = 0,05. Que valent pjr et P′ ?
---
pjr = 0,05 × 1800 = **90 W** ; P′ = 1800 − 90 = **1710 W**.
:::

## 🎯 Couples et rendement

Le frein du banc affiche un couple en N·m, pas une puissance.

Comment relier les deux ?

::: definition Couples et rendement
Une puissance vaut le couple multiplié par la vitesse angulaire, en rad/s. Le couple **électromagnétique** Tem se calcule avec la vitesse du champ Ωs, le couple **utile** Tu avec la vitesse du rotor Ω. Le **rendement** η compare l'utile à l'absorbé.
:::

$$ Ω = 2π × n / 60 $$

$$ Tem = Ptr / Ωs $$

$$ Tu = Pu / Ω $$

$$ η = Pu / Pa $$

Ici n est en tr/min ; avec n en tr/s, Ω = 2πn.

::: exemple Couples et rendement du même moteur
1. **Vitesses** : Ωs = 2π × 1500 / 60 ≈ 157,1 rad/s ; Ω = 2π × 1440 / 60 ≈ 150,8 rad/s.
2. **Électromagnétique** : Tem = 3034 / 157,1 ≈ 19,3 N·m, avec la vitesse du champ.
3. **Utile** : Tu = 2763 / 150,8 ≈ 18,3 N·m, un peu plus faible.
4. **Rendement** : η = 2763 / 3400 ≈ 0,813, soit **81,3 %**.

:::

Si l'énoncé néglige toutes les pertes sauf celles du rotor, Ptr = Pa et Pu = Ptr × (1 − g) : le rendement vaut alors 1 − g.

::: piege Diviser Pu par Ωs
Tu s'obtient avec la vitesse **réelle** de l'arbre. La vitesse du champ Ωs est réservée à Tem.
:::

::: verifie
Un arbre fournit Pu = 942 W à 1500 tr/min. Que vaut Tu ?
---
Ω = 2π × 25 ≈ 157,1 rad/s, donc Tu = 942 / 157,1 ≈ **6,0 N·m**.
:::

## 📈 La caractéristique mécanique et le point de fonctionnement

En serrant le frein du banc, on note pour chaque réglage la vitesse et le couple, puis on reporte les points.

Quelle courbe obtient-on, et où le moteur s'installe-t-il avec une charge donnée ?

::: definition Caractéristique mécanique
La courbe **Tu = f(n)** part du couple de démarrage (n = 0), passe par un maximum, puis redescend presque en ligne droite jusqu'à Tu = 0 à n ≈ ns. Le manuel l'appelle sur cette partie **Tu = a × n + b**, avec a négatif. La courbe I = f(n) (électromécanique) se trace de la même façon.
:::

::: figure Le moteur s'installe où sa courbe croise celle de la charge
<svg viewBox="0 0 380 200"><title>Caractéristique mécanique et point de fonctionnement</title><polyline points="40 160 360 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 160 40 20" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="34" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Tu (N·m)</text><text x="366" y="176" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">n</text><polyline points="40.0 94.0 100.0 100.0 160.0 88.0 220.0 64.0 260.0 46.0 290.0 37.0 310.0 46.0 324.0 88.0 328.0 106.0 340.0 160.0" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40.0 160 340.0 103.75" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="328.0" cy="106" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="338.0" y="104" font-size="13" font-weight="700" text-anchor="start" fill="#0f172a">N</text><circle cx="340.0" cy="160" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="350.0" y="152" font-size="13" font-weight="700" text-anchor="start" fill="#0f172a">V</text><text x="160.0" y="78" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">Tu du moteur</text><text x="160.0" y="159.5" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">Tr de la charge</text><text x="340.0" y="176" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ns</text><text x="40" y="176" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text></svg>
:::

**V** est le point à vide (n ≈ ns, Tu ≈ 0), **N** le point nominal (I = In), sur la partie droite. Avec une charge de couple résistant Tr, le **point de fonctionnement** est l'intersection Tu = Tr.

::: exemple Trouver le point de fonctionnement
1. **Moteur** : sur la partie droite, Tu = −0,3 n + 450 (n en tr/min).
2. **Charge** : Tr = 0,0125 × n, qui monte avec la vitesse.
3. **Équilibre** : −0,3 n + 450 = 0,0125 n, car en régime établi les couples s'égalisent.
4. **Résultat** : n = 450 / 0,3125 = **1440 tr/min**, et Tu = 18 N·m.

:::

Quand la charge augmente, n baisse un peu et le courant monte ; le point se déplace de V vers N.

::: piege Lire le point de fonctionnement au maximum de la courbe
Le maximum de Tu n'est pas l'endroit où le moteur tourne : c'est l'intersection avec Tr qui fixe la vitesse.
:::

::: verifie
Sur sa partie droite, un moteur suit Tu = −0,25 n + 250 et entraîne une charge Tr = 10 N·m constant. À quelle vitesse tourne-t-il ?
---
−0,25 n + 250 = 10 donne n = **960 tr/min**.
:::

::: retenir
Pa = √3 U I cos φ = P1 + P2 ; pjs = 3/2 R I² (R entre deux phases) ; à vide pc = Pa0 − pjs0 ; Ptr = Pa − pjs − pfs ; pjr = g Ptr ; Pu = Ptr (1 − g) − pm ; Tu = Pu / Ω ; η = Pu / Pa ; point de fonctionnement : Tu = Tr.
:::

> 🏆 Tu sais suivre la puissance du réseau jusqu'à l'arbre, et dire où le moteur s'installe.
