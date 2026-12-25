# 🔗 Associer les résistors — la loi de Joule entre en scène

> 💡 «Un résistor de 350 Ω n'existe pas dans le commerce. Qu'à cela ne tienne : on le fabrique avec deux autres.»

Une guirlande de petites lampes et un lustre brillent côte à côte. Si une lampe grille, que se passe-t-il dans chacun des deux ? La réponse dépend de la façon dont les lampes sont **reliées** : en file, ou côte à côte. Ce chapitre répond à une question : comment remplacer plusieurs résistors par un seul, et quelle chaleur dégagent-ils ? Huit notions : les dipôles équivalents, la série, les valeurs qu'on fabrique, la parallèle, l'association mixte, la puissance, la loi de Joule et la précision d'une mesure. On suppose acquise la loi d'Ohm U = R·I et la puissance 𝒫 = U·I.

## 🔁 Les dipôles équivalents

Dans un appareil, on veut remplacer un dipôle D<sub>1</sub> par un autre D<sub>2</sub>, sans que rien ne change dans le reste du circuit.
Quand peut-on le faire ?

::: definition
**Dipôles équivalents** — Deux dipôles sont dits équivalents (on dit aussi interchangeables) lorsque, quelle que soit la tension U à laquelle ils sont soumis, ils sont traversés chacun par la même intensité I.
:::

::: figure À gauche, les deux courbes (trait plein et pointillé blanc) sont confondues partout ; à droite, elles ne coïncident que sur une partie
<svg viewBox="0 0 340 234"><title>Caractéristiques confondues et caractéristiques partiellement confondues</title><path d="M22 190 L162 190" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M162 190 L153 194.5 L153 185.5 Z" fill="#0f172a"/><path d="M22 190 L22 30" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M22 30 L26.5 39 L17.5 39 Z" fill="#0f172a"/><path d="M22.0 190.0 L34.5 154.0 L47.0 130.6 L72.0 107.2 L97.0 91.0 L122.0 78.4 L147.0 67.6" fill="none" stroke="#0f6e56" stroke-width="4.5"/><path d="M22.0 190.0 L34.5 154.0 L47.0 130.6 L72.0 107.2 L97.0 91.0 L122.0 78.4 L147.0 67.6" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-dasharray="6 5"/><text x="154" y="208" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (mA)</text><text x="30" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text><text x="92" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">équivalents</text><path d="M190 190 L330 190" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M330 190 L321 194.5 L321 185.5 Z" fill="#0f172a"/><path d="M190 190 L190 30" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M190 30 L194.5 39 L185.5 39 Z" fill="#0f172a"/><path d="M190.0 190.0 L202.5 154.0 L215.0 130.6 L240.0 107.2 L265.0 91.0 L290.0 78.4 L315.0 67.6" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M190.0 190.0 L202.5 175.6 L215.0 157.6 L240.0 107.2 L265.0 91.0 L290.0 60.4 L315.0 38.8" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="6 4"/><text x="322" y="208" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (mA)</text><text x="198" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text><text x="260" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">non équivalents</text></svg>
:::

La figure le montre : l'équivalence se lit sur les **caractéristiques intensité-tension**, qui doivent être identiques.

::: exemple Comparer deux dipôles point par point
On compare un dipôle X et un dipôle Y (valeurs d'illustration).
1. À 2 V, X et Y sont traversés par 8 mA : les points coïncident.
2. À 4 V, X est traversé par 16 mA et Y par 16 mA : encore confondus.
3. À 6 V, X est traversé par 24 mA et Y par 19 mA : ils divergent.
4. Conclusion : X et Y ne sont pas équivalents, même si les premiers points coïncidaient.
:::

::: piege
**Erreur : déclarer deux dipôles équivalents après une seule mesure.** Un point commun est tentant, car il « colle ». Mais deux courbes différentes peuvent se croiser. Il faut comparer les caractéristiques entières ; l'équivalence peut n'être qu'approximative sur un petit intervalle, là où les courbes se superposent presque.
:::

::: verifie À toi : un résistor à la place d'un dipôle
La caractéristique d'un dipôle est la droite passant par l'origine et par le point (50 mA ; 5 V). Un résistor de 100 Ω lui est-il équivalent ? (valeurs d'illustration)

---

Le résistor donne aussi U = 100 × 0,050 = 5 V à 50 mA, et sa caractéristique est la droite passant par l'origine. Les deux caractéristiques sont identiques : il est équivalent.
:::

::: retenir
Deux dipôles sont équivalents quand leurs caractéristiques intensité-tension sont identiques.
:::

## ⛓️ L'association en série

On branche R<sub>1</sub> = 47 Ω et R<sub>2</sub> = 33 Ω à la suite l'un de l'autre, sur un générateur réglable.
Quel résistor unique pourrait les remplacer ?

::: definition
**Association en série** — Deux résistors sont en série lorsqu'ils sont à la suite, sans dérivation entre eux : le même courant les traverse l'un après l'autre.
:::

::: figure Le même courant I traverse R1 puis R2 ; les tensions U1 et U2 s'ajoutent pour donner U_AB
<svg viewBox="0 0 344 200"><title>Deux résistors en série : même intensité, tensions qui s’ajoutent</title><path d="M40 50 L330 50 L330 190 L40 190 L40 50" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="120" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="20" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="20" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><circle cx="85" cy="50" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="85" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><rect x="145" y="40" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">1</tspan></text><rect x="235" y="40" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">2</tspan></text><circle cx="125" cy="50" r="3" fill="#0f172a"/><circle cx="305" cy="50" r="3" fill="#0f172a"/><circle cx="215" cy="50" r="3" fill="#0f172a"/><text x="125" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="215" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="305" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M125 50 L125 150 L305 150 L305 50" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="215" cy="150" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="215" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><path d="M116 50 L107 54.5 L107 45.5 Z" fill="#0f6e56"/><text x="108" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><path d="M210 92 L130 92" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M130 92 L139 87.5 L139 96.5 Z" fill="#0f6e56"/><text x="170" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U<tspan font-size="9" dy="3">1</tspan></text><path d="M300 92 L220 92" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M220 92 L229 87.5 L229 96.5 Z" fill="#0f6e56"/><text x="260" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U<tspan font-size="9" dy="3">2</tspan></text><path d="M300 122 L130 122" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M130 122 L139 117.5 L139 126.5 Z" fill="#0f6e56"/><text x="262" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U<tspan font-size="9" dy="3">AB</tspan></text></svg>
:::

On relève des couples (I<sub>AB</sub>, U<sub>AB</sub>) et l'on trace aussi les droites U = R<sub>1</sub>·I et U = R<sub>2</sub>·I.

::: figure Pour I = 0,06 A, U1 ≈ 2,8 V et U2 ≈ 2,0 V : leur somme 4,8 V est la tension de l'association
<svg viewBox="0 0 348 236"><title>Caractéristiques de R1, R2 et de leur association en série</title><path d="M102 212 V30" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M152 212 V30" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M202 212 V30" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M252 212 V30" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M302 212 V30" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M52 160 H302" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M52 108 H302" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M52 56 H302" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M52 212 L330 212" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M330 212 L321 216.5 L321 207.5 Z" fill="#0f172a"/><path d="M52 212 L52 18" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M52 18 L56.5 27 L47.5 27 Z" fill="#0f172a"/><path d="M52 212 L270.8 30.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><text x="274.75" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">80 Ω</text><path d="M52 212 L302.0 89.8" fill="none" stroke="#0f172a" stroke-width="2.4"/><text x="306" y="86.8" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">47 Ω</text><path d="M52 212 L302.0 126.2" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-dasharray="6 4"/><text x="306" y="123.2" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">33 Ω</text><path d="M202 212 V87.2" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="202" cy="160.52" r="3.2" fill="#0f172a"/><path d="M52 160.5 H202" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="46" y="164.52" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,98</text><circle cx="202" cy="138.68" r="3.2" fill="#0f172a"/><path d="M52 138.7 H202" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="46" y="142.68" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,82</text><circle cx="202" cy="87.2" r="3.2" fill="#0f172a"/><path d="M52 87.2 H202" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="46" y="91.2" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,8</text><text x="102" y="228" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,02</text><text x="152" y="228" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,04</text><text x="202" y="228" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,06</text><text x="252" y="228" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,08</text><text x="302" y="228" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,10</text><text x="318" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (A)</text><text x="60" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text></svg>
:::

La droite de l'association passe aussi par l'origine : la paire se comporte comme un seul résistor de pente plus grande.

::: exemple Trouver la résistance équivalente
1. Le même courant I traverse R<sub>1</sub> et R<sub>2</sub>.
2. Les tensions s'ajoutent : U<sub>AB</sub> = U<sub>AC</sub> + U<sub>CB</sub> = R<sub>1</sub>·I + R<sub>2</sub>·I = (R<sub>1</sub> + R<sub>2</sub>)·I.
3. Avec I = 0,06 A : U = 47 × 0,06 + 33 × 0,06 = 2,82 + 1,98 = 4,8 V.
4. Donc R = U / I = 4,8 / 0,06 = 80 Ω = 47 + 33. ✓
:::

::: propriete
**Association en série** — R = R<sub>1</sub> + R<sub>2</sub>, et de même pour n résistors : R = R<sub>1</sub> + R<sub>2</sub> + … + R<sub>n</sub>. La résistance équivalente est toujours **supérieure à la plus grande** des résistances associées.
:::

On peut aussi lire la **part** de chaque résistor : U<sub>AC</sub> = R<sub>1</sub> / (R<sub>1</sub> + R<sub>2</sub>) × U<sub>AB</sub>. C'est le **diviseur de tension** : le plus grand résistor prend la plus grande part de la tension.

::: exemple Le diviseur de tension sur les mêmes résistors
Sous U<sub>AB</sub> = 8,0 V, avec 47 Ω et 33 Ω (tension d'illustration) :
1. La somme vaut 80 Ω, donc I = 8,0 / 80 = 0,10 A.
2. U<sub>AC</sub> = 47 / 80 × 8,0 = 4,7 V, et U<sub>CB</sub> = 3,3 V.
3. Contrôle : 4,7 + 3,3 = 8,0 V.
:::

::: piege
**Erreur : croire que le courant « s'use » en traversant R<sub>1</sub> et qu'il en reste moins pour R<sub>2</sub>.** L'image du courant consommé est tentante. En série, l'intensité est la même dans R<sub>1</sub> et dans R<sub>2</sub> ; c'est la **tension** qui se partage.
:::

::: verifie À toi : 1,0 kΩ et 470 Ω
Ils sont en série et parcourus par 2,0 mA (valeurs d'illustration). Que valent R et la tension totale ?

---

1,0 kΩ = 1000 Ω, donc R = 1000 + 470 = 1470 Ω. U = R·I = 1470 × 0,0020 = 2,94 V.
:::

::: retenir
En série : même intensité, les tensions s'ajoutent, et R = R<sub>1</sub> + R<sub>2</sub> + … + R<sub>n</sub>.
:::

## 🧩 Fabriquer la valeur dont on a besoin

Il te faut 350 Ω. Or les résistors sont fabriqués par **séries de valeurs normalisées** (par exemple 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, répétées à chaque décade), et le chiffre 35 ne figure dans aucune.
Comment s'en approcher ?

::: definition
**Rhéostat** — Un rhéostat est un résistor réglable : ses spires sont autant de résistors identiques mis en série en plus ou moins grand nombre selon la position du curseur.
:::

::: figure Le curseur C, relié à la borne B, met en court-circuit le reste du fil : seuls les résistors entre A et C comptent
<svg viewBox="0 0 340 166"><title>Un rhéostat vu comme des résistors identiques en série ; le curseur C relié à B</title><circle cx="20" cy="90" r="3" fill="#0f172a"/><text x="20" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="320" cy="90" r="3" fill="#0f172a"/><text x="320" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M20 90 L47 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="47" y="81" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M83 90 L99 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="99" y="81" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M135 90 L151 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="151" y="81" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M187 90 L203 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="203" y="81" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M239 90 L255 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="255" y="81" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M291 90 L320 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M195 90 L195 45 L320 45 L320 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M195 80 L190.5 71 L199.5 71 Z" fill="#0f172a"/><circle cx="195" cy="90" r="3" fill="#0f172a"/><text x="195" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><path d="M20 128 V138 H195 V128" fill="none" stroke="#0f6e56" stroke-width="1.8"/><text x="108" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3 résistors entre A et C</text></svg>
:::

La figure le montre : en déplaçant le curseur, on change le nombre de résistors en série, donc la résistance. Une **boîte de résistances** fait la même chose par valeurs discrètes, avec des commutateurs Ω×100, Ω×10, Ω×1.

::: exemple Approcher 350 Ω avec deux résistors
1. On cherche une somme proche de 350 : la série ajoute les résistances.
2. 330 + 18 = 348 Ω ; il manque 2 Ω.
3. 330 + 22 = 352 Ω ; il y a 2 Ω de trop.
4. Les deux conviennent aussi bien : chacun s'écarte de 2 Ω de 350 Ω.
:::

::: piege
**Erreur : dépasser l'intensité inscrite sur une boîte de résistances.** La boîte « laisse régler » n'importe quelle valeur, on croit donc pouvoir tout brancher. Chaque résistor a une intensité maximale, généralement inscrite sur la face avant ; la dépasser peut le détruire.
:::

::: methode
**Choisir un montage pour une valeur voulue** : en série pour obtenir une résistance plus grande que chacune ; en parallèle pour en obtenir une plus petite que chacune. On vérifie ensuite que chaque composant supporte le courant prévu.
:::

::: verifie À toi : lire une boîte
On règle Ω×100 sur 2, Ω×10 sur 4 et Ω×1 sur 7. Quelle résistance présente la boîte ? (valeurs d'illustration)

---

Les trois commutateurs sont en série : R = 2 × 100 + 4 × 10 + 7 × 1 = 247 Ω.
:::

::: retenir
Le rhéostat et la boîte de résistances associent des résistors en série pour choisir la valeur.
:::

## ⫴ L'association en parallèle

On branche maintenant R<sub>1</sub> = 33 Ω et R<sub>2</sub> = 67 Ω entre les deux mêmes points A et B.
La résistance équivalente sera-t-elle plus grande ou plus petite ?

::: definition
**Association en parallèle** — Deux résistors sont en parallèle (en dérivation) lorsqu'ils sont branchés entre les deux mêmes points : ils sont soumis à la même tension U<sub>AB</sub>.
:::

::: figure Le courant principal I se partage en I1 et I2 au nœud A, et se reforme au nœud B
<svg viewBox="0 0 340 200"><title>Deux résistors en parallèle : même tension, le courant principal se partage</title><path d="M40 40 L40 190 L320 190 L320 110 L300 110" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M40 40 L100 40 L100 110 L140 110" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="120" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="20" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="20" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><circle cx="75" cy="40" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="75" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M140 70 L300 70 L300 150 L140 150 L140 70" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="195" y="60" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="220" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">1</tspan></text><rect x="195" y="140" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="220" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">2</tspan></text><circle cx="140" cy="110" r="3" fill="#0f172a"/><circle cx="300" cy="110" r="3" fill="#0f172a"/><text x="128" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="312" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M124 110 L115 114.5 L115 105.5 Z" fill="#0f6e56"/><text x="116" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><path d="M178 70 L169 74.5 L169 65.5 Z" fill="#0f6e56"/><text x="172" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">1</tspan></text><path d="M178 150 L169 154.5 L169 145.5 Z" fill="#0f6e56"/><text x="172" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">2</tspan></text><path d="M286 110 L158 110" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M154 110 L163 105.5 L163 114.5 Z" fill="#0f6e56"/><text x="222" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U<tspan font-size="9" dy="3">AB</tspan></text></svg>
:::

Sur la figure, le voltmètre lirait la même tension U<sub>AB</sub> sur R<sub>1</sub> et sur R<sub>2</sub>.

::: figure Au point U = 3 V : I ≈ 0,136 A est bien I1 ≈ 0,091 A plus I2 ≈ 0,045 A
<svg viewBox="0 0 348 250"><title>À 3 V, l’intensité de l’association en parallèle est la somme des deux autres</title><path d="M129 212 V32" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M214 212 V32" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M299 212 V32" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M44 172 H324.5" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M44 132 H324.5" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M44 92 H324.5" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M44 52 H324.5" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M44 212 L332 212" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M332 212 L323 216.5 L323 207.5 Z" fill="#0f172a"/><path d="M44 212 L44 18" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M44 18 L48.5 27 L39.5 27 Z" fill="#0f172a"/><path d="M44 212 L153.1 40.0" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-dasharray="6 4"/><text x="156.104" y="35" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">67 Ω</text><path d="M44 212 L265.5 40.0" fill="none" stroke="#0f172a" stroke-width="2.4"/><text x="268.515" y="35" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">33 Ω</text><path d="M44 212 L316.0 70.5" fill="none" stroke="#0f6e56" stroke-width="2.4"/><text x="319" y="65.496" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">22 Ω</text><path d="M44 92 H274.7" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="120.119" cy="92" r="3.2" fill="#0f172a"/><path d="M120.1 92 V212" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><circle cx="198.545" cy="92" r="3.2" fill="#0f172a"/><path d="M198.5 92 V212" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><circle cx="274.665" cy="92" r="3.2" fill="#0f172a"/><path d="M274.7 92 V212" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><text x="120.119" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">2</tspan></text><text x="198.545" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">1</tspan></text><text x="274.665" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="34" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="34" y="176" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="318" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (A)</text><text x="52" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text><text x="120" y="242" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,045</text><text x="198.5" y="242" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,091</text><text x="274.7" y="242" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,136</text></svg>
:::

La droite de l'association est **moins raide** que les deux autres : à tension égale, il passe plus de courant.

::: exemple Calculer la résistance équivalente
1. Loi des nœuds en A : I = I<sub>1</sub> + I<sub>2</sub>.
2. Loi d'Ohm : I<sub>1</sub> = U / R<sub>1</sub> et I<sub>2</sub> = U / R<sub>2</sub>, donc I = (1/R<sub>1</sub> + 1/R<sub>2</sub>)·U.
3. Comme U = R·I, on a 1/R = 1/33 + 1/67, soit R = 33 × 67 / (33 + 67) = 2211 / 100 ≈ 22 Ω.
4. Contrôle : 22 Ω est inférieur à 33 Ω et à 67 Ω. ✓
:::

::: propriete
**Association en parallèle** — 1/R = 1/R<sub>1</sub> + 1/R<sub>2</sub> + … + 1/R<sub>n</sub>, et pour deux résistors R = R<sub>1</sub>·R<sub>2</sub> / (R<sub>1</sub> + R<sub>2</sub>). La résistance équivalente est toujours **inférieure à la plus petite**. Deux résistors identiques R en parallèle valent R/2. On note R<sub>1</sub> // R<sub>2</sub> le groupement de R<sub>1</sub> et R<sub>2</sub> en parallèle.
:::

Intérêt : obtenir une petite résistance entre deux points. L'ampèremètre **shunté**, par exemple, a un résistor (le shunt) en parallèle avec son galvanomètre.

Et nos lampes ? Dans une guirlande classique, elles sont en série : une lampe grillée coupe le seul chemin du courant, tout s'éteint. Dans le lustre, elles sont en parallèle : les autres restent allumées.

::: piege
**Erreur : additionner les résistances comme en série, ou oublier d'inverser.** La somme 1/R<sub>1</sub> + 1/R<sub>2</sub> est l'**inverse** de R, et non R. Avec 33 Ω et 67 Ω, répondre 100 Ω contredit la règle : R doit être plus petite que 33 Ω.
:::

::: verifie À toi : 12 Ω et 36 Ω
Quelle est la résistance équivalente de ces deux résistors en parallèle ? (valeurs d'illustration)

---

R = 12 × 36 / (12 + 36) = 432 / 48 = 9 Ω, bien inférieure à 12 Ω.
:::

::: retenir
En parallèle : même tension, les intensités s'ajoutent, et les inverses des résistances s'ajoutent.
:::

## 🗺️ L'association mixte

Un montage réel mêle souvent les deux : des branches avec des résistors en série, elles-mêmes en parallèle avec d'autres.
Comment trouver la résistance unique entre A et B ?

::: definition
**Association mixte** — Dipôle composé uniquement de conducteurs ohmiques, les uns en série, les autres en parallèle. Son dipôle équivalent est un conducteur ohmique, dont la résistance se calcule **de proche en proche**.
:::

::: figure Les valeurs sont des valeurs d'illustration : la branche du haut contient R1 en série avec R2 et (R3 + R4) en parallèle
<svg viewBox="0 0 340 198"><title>Association mixte : R1 en série avec R2 en parallèle sur R3 et R4, le tout en parallèle avec R5</title><circle cx="20" cy="110" r="3" fill="#0f172a"/><text x="20" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="320" cy="110" r="3" fill="#0f172a"/><text x="330" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M20 110 L45 110 L45 60 L70 60" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M45 110 L45 180 L150 180" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="70" y="50" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="95" y="65" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10 Ω</text><path d="M120 60 L150 60 L150 35 L172 35" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 60 L150 90 L160 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="200" y="25" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="225" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">60 Ω</text><path d="M250 35 L295 35 L295 90 L285 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="160" y="80" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="185" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20 Ω</text><path d="M210 90 L235 90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="235" y="80" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10 Ω</text><path d="M172 35 L200 35" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M295 60 L315 60 L315 180 L200 180" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="150" y="170" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="175" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">60 Ω</text><text x="95" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">1</tspan></text><text x="225" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">2</tspan></text><text x="185" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">3</tspan></text><text x="260" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">4</tspan></text><text x="175" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">5</tspan></text><path d="M315 110 L320 110" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="150" cy="60" r="3" fill="#0f172a"/><circle cx="295" cy="60" r="3" fill="#0f172a"/><circle cx="45" cy="110" r="3" fill="#0f172a"/><circle cx="315" cy="110" r="3" fill="#0f172a"/></svg>
:::

On repère les groupes les plus simples : ce qui est le plus « à l'intérieur » se réduit d'abord.

::: exemple Réduire de l'intérieur vers l'extérieur
Valeurs d'illustration : R<sub>1</sub> = 10 Ω, R<sub>2</sub> = 60 Ω, R<sub>3</sub> = 20 Ω, R<sub>4</sub> = 10 Ω, R<sub>5</sub> = 60 Ω.
1. R<sub>3</sub> et R<sub>4</sub> sont en série : 20 + 10 = 30 Ω.
2. Ces 30 Ω sont en parallèle avec R<sub>2</sub> : 60 × 30 / 90 = 20 Ω.
3. Ce groupe est en série avec R<sub>1</sub> : 10 + 20 = 30 Ω.
4. Enfin 30 Ω en parallèle avec R<sub>5</sub> : 30 × 60 / 90 = 20 Ω. C'est la résistance entre A et B.
:::

::: piege
**Erreur : additionner R<sub>2</sub> à R<sub>3</sub> et R<sub>4</sub> parce qu'ils sont dessinés l'un près de l'autre.** La proximité sur le dessin ne dit rien. Deux résistors sont en série si le même courant les traverse ; en parallèle s'ils sont entre les deux mêmes points.
:::

::: propriete
**Et les autres réseaux ?** Certains montages (un losange avec deux diagonales, par exemple) ne se réduisent pas avec ces deux seules lois. On admet que leur dipôle équivalent reste un conducteur ohmique ; son calcul n'est pas au programme ici.
:::

::: verifie À toi : un petit montage mixte
Un résistor de 20 Ω est en série avec deux résistors de 40 Ω en parallèle. Quelle est la résistance équivalente ? (valeurs d'illustration)

---

Les deux 40 Ω en parallèle valent 20 Ω ; en série avec 20 Ω, on obtient 40 Ω.
:::

::: retenir
On réduit une association mixte pas à pas, du groupe intérieur vers l'ensemble.
:::

## 🔥 La puissance dissipée par une association

Deux résistors chauffent ensemble, en série ou en parallèle.
Le résistor équivalent « consomme-t-il » la même puissance que les deux réunis ?

En série, avec le même courant I : 𝒫 = 𝒫<sub>1</sub> + 𝒫<sub>2</sub> = (U<sub>1</sub> + U<sub>2</sub>)·I = U·I = R·I². En parallèle, sous la même tension U : 𝒫 = U²/R<sub>1</sub> + U²/R<sub>2</sub> = U²/R.

::: definition
**Puissance d'un réseau de résistors** — Soumis à une tension U entre deux points A et B, un réseau de conducteurs ohmiques dissipe à chaque instant la puissance 𝒫<sub>J</sub> = U²/R, où R est la résistance équivalente du dipôle (AB).
:::

::: exemple Additionner, puis contrôler avec le résistor équivalent
R<sub>1</sub> = 20 Ω et R<sub>2</sub> = 30 Ω en parallèle sous 6,0 V (valeurs d'illustration).
1. 𝒫<sub>1</sub> = 6,0² / 20 = 36 / 20 = 1,8 W.
2. 𝒫<sub>2</sub> = 6,0² / 30 = 36 / 30 = 1,2 W ; la somme vaut 3,0 W.
3. Équivalent : R = 20 × 30 / 50 = 12 Ω, et U²/R = 36 / 12 = 3,0 W. ✓
4. Ici le plus petit résistor chauffe le plus, car la tension est la même pour les deux.
:::

::: piege
**Erreur : dire « le plus grand résistor chauffe toujours le plus ».** Cela dépend de ce qui est commun. En série (même I), 𝒫 = R·I² : le plus grand dissipe le plus. En parallèle (même U), 𝒫 = U²/R : c'est le plus petit.
:::

::: propriete
**Choisir la bonne écriture** : 𝒫 = R·I² quand l'intensité est commune, 𝒫 = U²/R quand la tension est commune. Le résultat vaut pour toute association de résistors.
:::

::: verifie À toi : un réseau de 24 Ω
Un réseau de résistors dont la résistance équivalente est 24 Ω est soumis à 12 V. Quelle puissance dissipe-t-il ? (valeurs d'illustration)

---

𝒫 = U²/R = 12² / 24 = 144 / 24 = 6,0 W, quel que soit le câblage intérieur.
:::

::: retenir
La puissance dissipée par un réseau de résistors est U²/R, avec R la résistance équivalente.
:::

## ♨️ La loi de Joule

Un radiateur chauffe la pièce, et le fil d'un appareil s'échauffe aussi.
Quelle énergie dégage un résistor pendant une durée donnée ?

Dans un conducteur ohmique, l'énergie électrique reçue W<sub>e</sub> se dégage **intégralement** sous forme de chaleur, notée E<sub>th</sub>.

::: definition
**Loi de Joule** — Dans un conducteur de résistance R parcouru durant Δt par un courant d'intensité I, l'énergie dégagée par effet Joule est proportionnelle au carré de l'intensité et à la durée du courant : E<sub>th</sub> = R·I²·Δt.
:::

$$ E_{th} = R × I^2 × Δt = 𝒫_J × Δt = U × I × Δt = U^2 × Δt / R $$

E<sub>th</sub> en joule (J), 𝒫<sub>J</sub> en watt (W), U en volt (V), I en ampère (A), Δt en seconde (s), R en ohm (Ω).

::: exemple Un radiateur de 44 Ω sur le secteur
Valeurs d'illustration : R = 44 Ω sous 220 V, pendant 3 h.
1. I = U / R = 220 / 44 = 5,0 A.
2. 𝒫<sub>J</sub> = R·I² = 44 × 25 = 1100 W.
3. Δt = 3 × 3600 = 10 800 s, donc E<sub>th</sub> = 1100 × 10 800 = 11 880 000 J, soit environ 1,2 × 10⁷ J.
4. En kilowattheure : 1,1 kW × 3 h = 3,3 kWh. ✓
:::

::: piege
**Erreur : laisser la durée en minute ou en heure.** La formule donne des joules seulement si Δt est en seconde. L'oubli du carré de I est l'autre erreur fréquente : doubler I multiplie l'énergie par **quatre**, à durée égale.
:::

::: propriete
**Sécurité.** Le **fusible** fond quand le courant devient trop fort et coupe le circuit (vu au chapitre 1). Les fils en cuivre reçoivent une **section suffisante**, donc une résistance assez faible : un conducteur mal calculé s'échauffe exagérément et peut provoquer un incendie. Un résistor a de même une puissance maximale, d'où I<sub>max</sub> = √(𝒫<sub>max</sub>/R) et U<sub>max</sub> = √(𝒫<sub>max</sub>·R).
:::

::: verifie À toi : 10 Ω pendant une minute
Un résistor de 10 Ω est traversé par 2,0 A pendant 1 min. Quelle énergie dégage-t-il ? (valeurs d'illustration)

---

Δt = 60 s, donc E<sub>th</sub> = R·I²·Δt = 10 × 4,0 × 60 = 2400 J.
:::

::: retenir
E<sub>th</sub> = R·I²·Δt : elle croît avec le carré de l'intensité et avec la durée.
:::

## 📏 La précision d'une mesure

On mesure à l'ohmmètre dix résistors d'un même lot, marqués 1 kΩ à 5 % : on ne trouve pas dix fois le même nombre.
Comment écrire honnêtement la valeur de R ?

::: definition
**Écrire une mesure** — On note R = valeur moyenne ± ΔR, où ΔR est l'**incertitude** ; ici, on convient de prendre pour ΔR le plus grand écart à la moyenne (d'autres conventions existent). Le quotient ΔR / R est l'**incertitude relative**, souvent donnée en pourcentage.
:::

::: figure Dix mesures (valeurs d'illustration) : la moyenne est 1000 Ω, toutes restent entre 996 et 1004 Ω
<svg viewBox="0 0 340 212"><title>Diagramme en bâtons de dix mesures de résistance groupées par valeur</title><path d="M50 170 H320" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M320 170 L311 174.5 L311 165.5 Z" fill="#0f172a"/><path d="M50 170 V20" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M50 20 L54.5 29 L45.5 29 Z" fill="#0f172a"/><path d="M50 140 H305" fill="none" stroke="#94a3b8" stroke-width="0.6"/><text x="42" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M50 110 H305" fill="none" stroke="#94a3b8" stroke-width="0.6"/><text x="42" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M50 80 H305" fill="none" stroke="#94a3b8" stroke-width="0.6"/><text x="42" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M50 50 H305" fill="none" stroke="#94a3b8" stroke-width="0.6"/><text x="42" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><rect x="81" y="140" width="18" height="30" fill="#0f6e56"/><text x="90" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">996</text><rect x="127" y="110" width="18" height="60" fill="#0f6e56"/><text x="136" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">998</text><rect x="173" y="50" width="18" height="120" fill="#0f6e56"/><text x="182" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1000</text><rect x="219" y="110" width="18" height="60" fill="#0f6e56"/><text x="228" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1002</text><rect x="265" y="140" width="18" height="30" fill="#0f6e56"/><text x="274" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1004</text><text x="316" y="204" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R (Ω)</text><text x="58" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">effectif</text></svg>
:::

La figure montre la **distribution** : les valeurs se groupent autour de la moyenne.

::: exemple Traiter un lot
1. Les mesures vont de 996 à 1004 Ω, avec la moyenne 1000 Ω.
2. Le plus grand écart à la moyenne est de 4 Ω : on écrit ici R = 1000 ± 4 Ω.
3. Incertitude relative : 4 / 1000 = 0,4 %.
4. On compare à la tolérance 5 % : le fabricant garantit de 950 à 1050 Ω ; le lot est largement à l'intérieur.
:::

::: propriete
**En série ou en parallèle.** Deux résistors de 1 kΩ à 5 % donnent : en série, 1900 à 2100 Ω (2000 ± 100 Ω) ; en parallèle, 475 à 525 Ω (500 ± 25 Ω). Dans les deux cas, l'incertitude relative reste **5 %** : les tolérances ne s'ajoutent pas.
:::

::: piege
**Erreur : ajouter les pourcentages de deux résistors, « 5 % + 5 % = 10 % ».** Les écarts en ohm s'ajoutent en série, mais la résistance aussi : le quotient ΔR / R ne change pas quand les deux tolérances sont égales.
:::

::: verifie À toi : un résistor de 470 Ω à 10 %
Entre quelles valeurs doit se trouver sa résistance ? (valeurs d'illustration)

---

10 % de 470 Ω vaut 47 Ω : la résistance est comprise entre 470 − 47 = 423 Ω et 470 + 47 = 517 Ω.
:::

::: retenir
Une mesure s'écrit valeur ± incertitude ; l'incertitude relative se compare à la tolérance du fabricant.
:::

> 🏆 Tu sais désormais réduire un réseau de résistors, calculer ce qu'il chauffe et juger une mesure. Prochaine étape : les récepteurs actifs.
