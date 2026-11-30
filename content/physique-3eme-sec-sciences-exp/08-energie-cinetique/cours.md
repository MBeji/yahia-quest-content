# ⚡ Énergie cinétique — de la vitesse d'un solide au théorème qui la relie aux forces

> 💡 «Pour prévoir la vitesse d'une voiture au bas d'une pente, sa distance de freinage ou la force qui la retient dans un virage, il n'est pas nécessaire de suivre le mouvement seconde par seconde : il suffit de compter l'énergie cinétique et le travail des forces.»

Ce chapitre apporte un outil nouveau : au lieu de chercher la position à chaque date, on compare l'état du système au début et à la fin du trajet. Huit notions le construisent : l'énergie cinétique d'un point matériel, celle d'un solide en translation, le travail d'une force constante, la chute libre, le théorème de l'énergie cinétique, sa méthode en cinq étapes, la détermination d'une force de liaison et l'exploitation de mesures. Tu auras besoin du vecteur vitesse, de la composante normale de l'accélération (v²/r) et de la deuxième loi de Newton, vue dans les chapitres précédents. Partout, g = 9,8 m/s² et le référentiel est le référentiel terrestre, supposé galiléen.

## 🚗 L'énergie cinétique d'un point matériel

Une voiture de masse 1 000 kg roule à 36 km/h, puis à 72 km/h, puis à 108 km/h, et heurte à chaque fois un mur. Le choc à 72 km/h est-il deux fois plus violent que celui à 36 km/h ?
Il faut une grandeur qui mesure ce que le mouvement « contient », et qui dépende de la masse et de la vitesse.

::: definition
**Énergie cinétique d'un point matériel** — L'énergie cinétique d'un point matériel de masse m, animé à l'instant t de la vitesse de valeur v, est proportionnelle à sa masse et au carré de la valeur de sa vitesse :

$$ Ec = ½ m v² $$

m s'exprime en kg, v en m/s et Ec en joule (J). Comme la vitesse, l'énergie cinétique dépend du référentiel d'étude.
:::

::: figure Énergie cinétique d'une voiture de 1 000 kg (valeurs d'illustration) en fonction de sa vitesse : la courbe est une parabole, et Ec est multipliée par 4 quand v passe de 10 à 20 m/s
<svg viewBox="0 0 340 206"><title>Énergie cinétique d'une voiture de 1000 kg en fonction de sa vitesse : parabole passant par 50 kJ à 10 m/s, 200 kJ à 20 m/s et 450 kJ à 30 m/s</title><line x1="52" y1="172" x2="322" y2="172" stroke="#0f172a" stroke-width="1.6"/><polygon points="328,172 320,168.6 320,175.4" fill="#0f172a"/><line x1="52" y1="172" x2="52" y2="14" stroke="#0f172a" stroke-width="1.6"/><polygon points="52,8 48.6,16 55.4,16" fill="#0f172a"/><polyline points="52,172 56.3,172 60.6,171.8 64.9,171.6 69.2,171.3 73.5,171 77.8,170.5 82.1,170 86.4,169.3 90.7,168.6 95,167.8 99.3,167 103.6,166 107.9,165 112.2,163.8 116.5,162.6 120.8,161.3 125.1,160 129.4,158.5 133.7,157 138,155.3 142.3,153.6 146.6,151.8 150.9,150 155.2,148 159.5,146 163.8,143.8 168.1,141.6 172.4,139.3 176.7,137 181,134.5 185.3,132 189.6,129.3 193.9,126.6 198.2,123.8 202.5,121 206.8,118 211.1,115 215.4,111.8 219.7,108.6 224,105.3 228.3,102 232.6,98.5 236.9,95 241.2,91.3 245.5,87.6 249.8,83.8 254.1,80 258.4,76 262.7,72 267,67.8 271.3,63.6 275.6,59.3 279.9,55 284.2,50.5 288.5,46 292.8,41.3 297.1,36.6 301.4,31.8 305.7,27 310,22" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="138" y1="155.3" x2="138" y2="172" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="155.3" x2="138" y2="155.3" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="138" cy="155.3" r="4.2" fill="#0f6e56"/><text x="138" y="186" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="46" y="159.3" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><line x1="224" y1="105.3" x2="224" y2="172" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="105.3" x2="224" y2="105.3" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="224" cy="105.3" r="4.2" fill="#0f6e56"/><text x="224" y="186" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="46" y="109.3" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="310" y1="22" x2="310" y2="172" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="22" x2="310" y2="22" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="310" cy="22" r="4.2" fill="#0f6e56"/><text x="310" y="186" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="46" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">450</text><text x="46" y="186" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="318" y="204" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ec (kJ)</text></svg>
:::

Sur la courbe, les trois points marqués correspondent aux vitesses 10, 20 et 30 m/s, soit 36, 72 et 108 km/h : l'énergie cinétique passe de 50 kJ à 200 kJ, puis à 450 kJ.

::: exemple Calculer l'énergie cinétique d'une voiture à 36 km/h et à 72 km/h

Valeurs d'illustration : masse de la voiture 1 000 kg, mouvement étudié dans le référentiel terrestre.

1. Convertir les vitesses en m/s, car la formule l'exige : 36 km/h = 36 / 3,6 = 10 m/s et 72 km/h = 72 / 3,6 = 20 m/s.
2. Appliquer la définition à 36 km/h : Ec = ½ × 1 000 × 10² = 5,0·10⁴ J, avec la masse en kg et la vitesse en m/s, donc le résultat en J.
3. Appliquer la définition à 72 km/h : Ec = ½ × 1 000 × 20² = 2,0·10⁵ J.
4. Comparer : 2,0·10⁵ / 5,0·10⁴ = 4. La vitesse a doublé, mais l'énergie cinétique est multipliée par 2² = 4, car v est au carré. Vérification : 2,0·10⁵ J = 200 kJ est bien la valeur de la courbe à 20 m/s.

:::

::: piege
**Erreur : croire que Ec est proportionnelle à v, donc que « deux fois plus vite » donne « deux fois plus d'énergie ».** L'erreur tente, parce que la distance parcourue à vitesse constante double quand la vitesse double. Mais Ec contient v² : si v double, Ec est multipliée par 4 ; si v triple, par 9.
:::

> ⚠️ Pour une vitesse donnée en km/h, on convertit avant de calculer : en prenant 72 au lieu de 20 dans Ec = ½ m v², on obtient 2,6·10⁶ J, soit près de treize fois (3,6² ≈ 13) la bonne valeur.

::: propriete
**Ce qu'il faut savoir sur Ec** — Ec = ½ m v² est proportionnelle à m : à vitesse égale, une masse double donne une énergie double. Elle est toujours positive ou nulle, puisque v² ≥ 0. Cas limite : un corps au repos dans un référentiel a, dans ce référentiel, une énergie cinétique nulle.
:::

::: verifie
Un cycliste et son vélo, de masse totale 80 kg, roulent à 18 km/h. Quelle est leur énergie cinétique ?

---

On convertit d'abord, car la formule veut des m/s : 18 / 3,6 = 5,0 m/s. Puis Ec = ½ × 80 × 5,0² = 1,0·10³ J. La masse est en kg et la vitesse en m/s, donc le résultat est bien en joule.
:::

::: retenir
Ec = ½ m v² (m en kg, v en m/s, Ec en J) : proportionnelle à m et au carré de v, jamais négative, et relative au référentiel.
:::

## 🚛 L'énergie cinétique d'un solide en translation

Un camion de 30 tonnes roule à 80 km/h sur l'autoroute. Ce n'est pas un point : il est formé d'un nombre immense de points matériels.
Quelle masse et quelle vitesse faut-il mettre dans ½ m v² pour calculer son énergie cinétique ?

::: definition
**Énergie cinétique d'un système de points matériels** — L'énergie cinétique, à un instant donné, d'un système de n points matériels de masses mᵢ et de vitesses vᵢ par rapport à un même référentiel est la somme des énergies cinétiques de ses points :

$$ Ec = ½ Σ mᵢ vᵢ² $$

La somme porte sur i = 1, 2, …, n : on additionne les énergies, jamais les vitesses.
:::

::: figure Solide en translation : tous ses points, y compris le centre d'inertie G, ont le même vecteur vitesse v
<svg viewBox="0 0 340 172"><title>Un solide en translation : en chacun de ses points M1, M2, M3, M4 et au centre d'inertie G, le vecteur vitesse v est le même</title><rect x="64" y="38" width="176" height="92" rx="9" fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="2"/><line x1="84" y1="56" x2="128" y2="56" stroke="#0f172a" stroke-width="2.2"/><polygon points="136,56 128,59.4 128,52.6" fill="#0f172a"/><circle cx="84" cy="56" r="4.2" fill="#0f172a"/><text x="84" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M1</text><text x="146" y="60" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="170" y1="56" x2="214" y2="56" stroke="#0f172a" stroke-width="2.2"/><polygon points="222,56 214,59.4 214,52.6" fill="#0f172a"/><circle cx="170" cy="56" r="4.2" fill="#0f172a"/><text x="170" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M2</text><text x="232" y="60" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="84" y1="116" x2="128" y2="116" stroke="#0f172a" stroke-width="2.2"/><polygon points="136,116 128,119.4 128,112.6" fill="#0f172a"/><circle cx="84" cy="116" r="4.2" fill="#0f172a"/><text x="84" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M3</text><text x="146" y="120" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="170" y1="116" x2="214" y2="116" stroke="#0f172a" stroke-width="2.2"/><polygon points="222,116 214,119.4 214,112.6" fill="#0f172a"/><circle cx="170" cy="116" r="4.2" fill="#0f172a"/><text x="170" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M4</text><text x="232" y="120" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="127" y1="86" x2="171" y2="86" stroke="#0f6e56" stroke-width="2.2"/><polygon points="179,86 171,89.4 171,82.6" fill="#0f6e56"/><circle cx="127" cy="86" r="4.2" fill="#0f6e56"/><text x="127" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><text x="189" y="90" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="60" y1="144" x2="330" y2="144" stroke="#94a3b8" stroke-width="1.4"/><text x="195" y="162" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sol</text></svg>
:::

Sur la figure, les cinq flèches ont la même longueur, la même direction et le même sens : chaque point Mᵢ a la vitesse v de G.

::: exemple Calculer l'énergie cinétique d'un camion en translation

Valeurs d'illustration : camion de masse 30 t, vitesse de valeur 80 km/h, en translation rectiligne. Une voiture de 800 kg roule à la même vitesse.

1. Convertir les données : m = 30 t = 3,0·10⁴ kg et v = 80 / 3,6 = 22,2 m/s.
2. Tous les points ont la même vitesse v : en translation, Ec = ½ Σ mᵢ v² = ½ v² Σ mᵢ. Or Σ mᵢ est la masse totale m, donc Ec = ½ m v², comme pour un seul point de masse m.
3. Calculer : Ec = ½ × 3,0·10⁴ × 22,2² = 7,4·10⁶ J.
4. Comparer avec la voiture : Ec = ½ × 800 × 22,2² = 2,0·10⁵ J. Le rapport vaut 7,4·10⁶ / 2,0·10⁵ ≈ 37, soit 30 000 / 800 = 37,5 : à vitesse égale, Ec est proportionnelle à la masse.

:::

::: piege
**Erreur : parler de « l'énergie cinétique » d'un corps sans nommer le référentiel.** Un voyageur de 70 kg est assis dans un train qui roule à 72 km/h. Dans le référentiel du train, il est au repos et son énergie cinétique est nulle. Dans le référentiel terrestre, sa vitesse est 20 m/s et Ec = ½ × 70 × 20² = 1,4·10⁴ J. La même personne a deux valeurs, parce que la vitesse dépend du référentiel.
:::

::: propriete
**Solide en translation** — Pour un solide de masse m en translation, de centre d'inertie G animé de la vitesse de valeur v_G : Ec = ½ m v_G². La formule suppose que tous les points ont la même vitesse. Pour deux points de masses m₁ et m₂ et de vitesses différentes v₁ et v₂ : Ec = ½ m₁ v₁² + ½ m₂ v₂², et non ½ (m₁ + m₂)(v₁ + v₂)².
:::

::: verifie
Un wagonnet de 250 kg est en translation à 7,2 km/h. Quelle est son énergie cinétique ?

---

On convertit : 7,2 / 3,6 = 2,0 m/s. Comme le wagonnet est en translation, tous ses points ont cette vitesse : Ec = ½ × 250 × 2,0² = 500 J. Sans la conversion, on aurait mis 7,2 au lieu de 2,0 dans la formule et trouvé une valeur plus de douze fois trop grande.
:::

::: retenir
Pour un solide en translation, Ec = ½ m v_G² (m masse totale, v_G vitesse du centre d'inertie) ; pour un système de points, on additionne les ½ mᵢ vᵢ².
:::

## ➕ Le travail d'une force constante

Pour remonter une caisse le long d'une pente, on la tire. Le frottement la freine, le poids la retient, et le plan la soutient sans l'aider.
Comment mesurer ce que chacune de ces forces apporte ou retire au mouvement de la caisse ?

::: definition
**Travail d'une force constante** — Quand le point d'application d'une force constante F se déplace en ligne droite de A à B, le travail de la force est :

$$ W_AB(F) = F × AB × cosα $$

où α est l'angle entre le vecteur force et le vecteur déplacement AB. Le travail s'exprime en joule (J) : 1 J = 1 N × 1 m. Il est **moteur** si W > 0 (la force aide le mouvement), **résistant** si W < 0, et **nul** si α = 90°.
:::

::: figure Une caisse monte de A à B sur un plan incliné d'un angle α : la traction F est dans le sens du déplacement, le frottement f est opposé, la réaction normale Rn est perpendiculaire au plan et le poids P est vertical
<svg viewBox="0 0 340 210"><title>Une caisse monte de A à B sur un plan incliné d'un angle α : le poids P, la réaction normale Rn, la traction F et le frottement f sont appliqués à la caisse</title><polygon points="40,180 273.8,180 273.8,45" fill="#94a3b8" fill-opacity="0.18" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><g transform="translate(143.9 120) rotate(-30)"><rect x="-17.0" y="-22" width="34" height="22" fill="#0f6e56" fill-opacity="0.2" stroke="#0f172a" stroke-width="1.8"/></g><line x1="138.4" y1="110.5" x2="138.4" y2="161.3" stroke="#0f172a" stroke-width="2.2"/><polygon points="138.4,169.3 135.1,161.3 141.8,161.3" fill="#0f172a"/><text x="150.4" y="173.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="138.4" y1="110.5" x2="116.9" y2="73.2" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="112.9,66.3 119.8,71.6 114,74.9" fill="#1d4ed8"/><text x="98.9" y="62.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rn</text><line x1="138.4" y1="110.5" x2="170.5" y2="92" stroke="#0f6e56" stroke-width="2.2"/><polygon points="177.4,88 172.1,94.9 168.8,89.1" fill="#0f6e56"/><text x="187.4" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="138.4" y1="110.5" x2="135" y2="112.5" stroke="#b91c1c" stroke-width="2.2"/><polygon points="128,116.5 133.3,109.6 136.6,115.4" fill="#b91c1c"/><text x="116" y="120.5" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><circle cx="138.4" cy="110.5" r="3.2" fill="#0f172a"/><path d="M78,180 A38,38 0 0 0 72.9,161" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="90" y="174" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="40" cy="180" r="4.2" fill="#0f172a"/><text x="36" y="198" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="273.8" cy="45" r="4.2" fill="#0f172a"/><text x="283.8" y="41" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, F est dans le sens de AB (α = 0°, cosα = 1), f est opposé à AB (α = 180°, cosα = −1) et Rn est perpendiculaire à AB (α = 90°, cosα = 0).

::: exemple Calculer les travaux des quatre forces appliquées à la caisse

Valeurs d'illustration : caisse de masse 20 kg, plan incliné de α = 30°, trajet AB = 5,0 m, traction F = 150 N parallèle au plan, frottement f = 40 N.

1. Le poids : la caisse monte de h = AB sin30° = 2,5 m, donc W(P) = −m g h = −20 × 9,8 × 2,5 = −490 J. Le travail est négatif, car le poids est dirigé vers le bas alors que la caisse monte.
2. La réaction normale : elle est perpendiculaire au déplacement, donc W(Rn) = 0 (cos90° = 0).
3. La traction, dans le sens du déplacement : W(F) = 150 × 5,0 = +750 J.
4. Le frottement, opposé au déplacement : W(f) = −40 × 5,0 = −200 J.
5. Somme algébrique des travaux : −490 + 0 + 750 − 200 = +60 J. Vérification des signes : les deux forces qui gênent la montée ont un travail négatif, celle qui l'aide a un travail positif.

:::

::: piege
**Erreur : croire qu'une force perpendiculaire au déplacement travaille, parce qu'elle est grande.** La réaction normale du plan vaut ici environ 170 N (m g cos30°), mais elle ne fait ni avancer ni freiner la caisse : cosα = 0, donc W = 0. Il en est de même de la tension d'un fil dont l'objet décrit un cercle autour du point d'attache.
:::

> ⚠️ Le frottement s'oppose toujours au déplacement : son travail est donc négatif. Écrire W(f) = +40 × 5,0 revient à croire que le frottement aide la caisse à monter.

> ⚠️ Pour le poids, h est la dénivelée, jamais la longueur du trajet : sur la pente de 30°, AB = 5,0 m mais h = 2,5 m. Écrire W(P) = −20 × 9,8 × 5,0 = −980 J double la bonne valeur, −490 J.

::: propriete
**Travail du poids** — Entre deux positions du centre d'inertie séparées par une dénivelée h, W(P) = + m g h si le solide descend et W(P) = − m g h s'il monte. Il ne dépend que de h, jamais de la longueur du trajet. Cas limite : sur un déplacement horizontal, h = 0 et le poids ne travaille pas.
:::

::: verifie
Un seau de 5,0 kg est remonté de 3,0 m par une corde verticale qui exerce une force constante de 60 N. Calculer le travail du poids puis celui de la tension de la corde.

---

Le seau monte de h = 3,0 m, donc le poids a un travail résistant : W(P) = −5,0 × 9,8 × 3,0 = −147 J. La tension a le sens du déplacement : cosα = 1 et W(T) = 60 × 3,0 = +180 J. Moteur pour la corde, résistant pour le poids : les signes suivent le sens relatif de la force et du déplacement.
:::

::: retenir
W_AB(F) = F × AB × cosα, en joule : moteur si positif, résistant si négatif, nul si la force est perpendiculaire au déplacement ; W(P) = ± m g h.
:::

## 🪀 La chute libre : ΔEc = W(P)

Une bille lâchée sans vitesse tombe de plus en plus vite. Lancée vers le haut, elle ralentit, s'arrête, puis redescend.
Quelle grandeur explique que sa vitesse change, et de combien ?

::: definition
**Chute libre** — Un corps est en chute libre quand son poids est la seule force qui s'exerce sur lui, ou qu'il est pratiquement la seule (on néglige l'action de l'air). Le travail du poids est **moteur** quand le corps descend et **résistant** quand il monte.
:::

::: figure (a) À la descente de A à B, le poids P et le déplacement AB ont le même sens ; (b) à la montée de A à B, ils ont des sens opposés
<svg viewBox="0 0 340 205"><title>Bille entre A et B : (a) en descente, le poids P et le déplacement AB ont le même sens ; (b) en montée, ils ont des sens opposés</title><text x="90" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a)</text><line x1="90" y1="34" x2="90" y2="156" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="64" y1="55" x2="64" y2="127" stroke="#0f6e56" stroke-width="2.4"/><polygon points="64,135 60.6,127 67.4,127" fill="#0f6e56"/><text x="56" y="99" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB</text><circle cx="90" cy="55" r="5.5" fill="#ffffff"/><circle cx="90" cy="55" r="5.5" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="102" y="59" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="90" cy="135" r="5.5" fill="#0f172a"/><text x="102" y="139" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="90" y1="135" x2="90" y2="165" stroke="#0f172a" stroke-width="2.4"/><polygon points="90,173 86.6,165 93.4,165" fill="#0f172a"/><text x="102" y="173" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="255" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b)</text><line x1="255" y1="34" x2="255" y2="156" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="229" y1="135" x2="229" y2="63" stroke="#b91c1c" stroke-width="2.4"/><polygon points="229,55 232.4,63 225.6,63" fill="#b91c1c"/><text x="221" y="99" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB</text><circle cx="255" cy="135" r="5.5" fill="#ffffff"/><circle cx="255" cy="135" r="5.5" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="267" y="139" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="255" cy="55" r="5.5" fill="#0f172a"/><text x="267" y="59" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="255" y1="55" x2="255" y2="85" stroke="#0f172a" stroke-width="2.4"/><polygon points="255,93 251.6,85 258.4,85" fill="#0f172a"/><text x="267" y="93" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Sur la figure, en (a) le poids aide le mouvement donc W(P) > 0, en (b) il le gêne donc W(P) < 0 : c'est ce signe qui décide si la bille accélère ou ralentit.

::: exemple Calculer la vitesse d'une bille lâchée de 5,0 m de hauteur

Valeurs d'illustration : bille de masse 0,20 kg, lâchée sans vitesse initiale, qui tombe de h = 5,0 m ; on néglige l'air.

1. Choisir le système {bille} et le référentiel terrestre, supposé galiléen. Au départ, la bille est au repos : Ec₁ = 0. À l'arrivée, elle a la vitesse de valeur v : Ec₂ = ½ m v².
2. Le poids est la seule force, et la bille descend : W(P) = + m g h = 0,20 × 9,8 × 5,0 = 9,8 J.
3. Écrire que la variation d'énergie cinétique est égale au travail du poids : ½ m v² − 0 = m g h.
4. Isoler la vitesse : v = √(2 g h) = √(2 × 9,8 × 5,0) = √98 = 9,9 m/s. La masse a disparu de la formule.
5. Vérification : Ec = ½ × 0,20 × 98 = 9,8 J, égale à W(P) ; 9,9 m/s ≈ 36 km/h, valeur plausible pour une chute de 5 m.

:::

::: piege
**Erreur : croire qu'une bille plus lourde arrive plus vite au sol.** L'erreur tente, parce que le poids est plus grand. Mais l'énergie à fournir l'est aussi : m apparaît des deux côtés de ½ m v² = m g h et se simplifie. Sans frottement, deux billes de masses différentes lâchées de la même hauteur arrivent avec la même vitesse.
:::

> ⚠️ Le poids n'est pas toujours moteur : à la montée, il est résistant et W(P) = −m g h. Écrire W(P) = +m g h pour une balle qui monte annonce une énergie cinétique qui augmente, alors que la balle ralentit.

::: propriete
**Chute libre : variation de l'énergie cinétique** — Pour un solide en chute libre, le mouvement le long de l'axe vertical est uniformément varié, d'accélération g : v₂² − v₁² = 2 g (z₂ − z₁), l'axe étant orienté vers le bas. En multipliant par m / 2 : ½ m v₂² − ½ m v₁² = m g (z₂ − z₁). Le second membre est le travail du poids, donc :

$$ ΔEc = Ec(t₂) − Ec(t₁) = W(P) $$

Cas limite de la montée : W(P) = −m g h est négatif, donc Ec diminue. Au sommet, Ec = 0 et la hauteur atteinte vaut h = v₀² / (2 g) : pour v₀ = 8,0 m/s, h = 3,3 m.
:::

::: verifie
Une balle de 0,10 kg est lancée verticalement vers le haut à 12 m/s. Quelle hauteur maximale atteint-elle, l'air étant négligé ?

---

Entre le lancer (Ec₁ = ½ m v₀²) et le sommet (Ec₂ = 0), le poids est la seule force et il est résistant : 0 − ½ m v₀² = −m g h. D'où h = v₀² / (2 g) = 12² / (2 × 9,8) = 7,3 m. La masse se simplifie : la même hauteur est atteinte avec toute autre masse.
:::

::: retenir
En chute libre, ΔEc = W(P) : moteur à la descente (Ec augmente), résistant à la montée (Ec diminue) ; la vitesse atteinte ne dépend pas de la masse.
:::

## ⚖️ Le théorème de l'énergie cinétique

Un pendule est formé d'une bille suspendue à un fil. On écarte le fil d'un angle α de la verticale et on lâche la bille sans vitesse. Deux forces agissent : le poids et la tension du fil.
Quelle est la vitesse de la bille quand elle passe par la verticale ?

::: definition
**Théorème de l'énergie cinétique** — Dans un référentiel galiléen, entre deux instants t₁ et t₂, la variation de l'énergie cinétique d'un système, déformable ou non, est égale à la somme algébrique des travaux de toutes les forces, extérieures et intérieures, qui s'exercent sur lui :

$$ ΔEc(t₁ → t₂) = Ec(t₂) − Ec(t₁) = Σ W(F ext) + Σ W(F int) $$
:::

::: figure Pendule : la bille, lâchée en B1 avec le fil incliné de l'angle α, passe en B2 sur la verticale de O ; entre ces deux positions elle descend de la hauteur h
<svg viewBox="0 0 340 190"><title>Pendule : la bille, lâchée en B1 avec le fil incliné de l'angle α, passe en B2 sur la verticale de O ; elle a descendu de la hauteur h</title><line x1="122" y1="25" x2="218" y2="25" stroke="#0f172a" stroke-width="3"/><line x1="170" y1="25" x2="170" y2="155" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="170" y1="25" x2="57.4" y2="90" stroke="#0f172a" stroke-width="1.8"/><path d="M57.4,90 A130,130 0 0 0 170,155" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 3"/><path d="M170,61 A36,36 0 0 1 138.8,43" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="148" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="57.4" cy="90" r="9" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="155" r="9" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="1.8"/><text x="43.4" y="94" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B1</text><text x="184" y="173" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B2</text><text x="180" y="17" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="57.4" y1="90" x2="57.4" y2="124" stroke="#0f172a" stroke-width="2.2"/><polygon points="57.4,132 54.1,124 60.8,124" fill="#0f172a"/><text x="65.4" y="136" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="57.4" y1="90" x2="81.7" y2="76" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="88.6,72 83.3,78.9 80,73.1" fill="#1d4ed8"/><text x="98.6" y="76" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="105.7" y="51.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text><line x1="67.4" y1="90" x2="303" y2="90" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="180" y1="155" x2="303" y2="155" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="295" y1="91" x2="295" y2="147" stroke="#0f172a" stroke-width="1.6"/><polygon points="295,154 292.1,147 297.9,147" fill="#0f172a"/><line x1="295" y1="154" x2="295" y2="98" stroke="#0f172a" stroke-width="1.6"/><polygon points="295,91 297.9,98 292.1,98" fill="#0f172a"/><text x="303" y="126.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text></svg>
:::

Sur la figure, la bille est soumise en B1 à son poids P et à la tension T du fil, de longueur ℓ ; la hauteur h est la dénivelée entre B1 et B2.

::: exemple Calculer la vitesse de la bille au passage par la verticale

Valeurs d'illustration : bille de masse 0,20 kg, fil de longueur ℓ = 0,80 m, lâchée sans vitesse en B1 avec α = 60°.

1. Système {bille}, référentiel terrestre galiléen. Instant t₁ : lâcher en B1, Ec₁ = 0. Instant t₂ : passage en B2, Ec₂ = Ec.
2. La tension T est constamment perpendiculaire au déplacement, qui suit l'arc de cercle : W(T) = 0. Le poids travaille, car la bille descend de h = ℓ (1 − cosα) = 0,80 × (1 − 0,50) = 0,40 m : W(P) = m g h = 0,20 × 9,8 × 0,40 = 0,784 J.
3. Appliquer le théorème : Ec − 0 = W(P) + W(T) = 0,784 J.
4. Calculer la vitesse : v = √(2 Ec / m) = √(2 × 0,784 / 0,20) = √7,84 = 2,8 m/s.
5. Vérification : une chute libre de 0,40 m donnerait √(2 × 9,8 × 0,40) = 2,8 m/s. C'est normal : la tension ne travaille pas.

:::

::: piege
**Erreur : croire que les forces intérieures ne travaillent jamais.** L'erreur vient du cas du solide indéformable, où elles se compensent deux à deux. Mais dans un système déformable, comme deux chariots qui compriment un ressort, les forces que le ressort exerce sur eux sont intérieures et travaillent : ce sont elles qui mettent les chariots en mouvement.
:::

::: propriete
**Système indéformable ou déformable** — Dans un système indéformable, les forces intérieures s'annulent deux à deux et la somme de leurs travaux est nulle : seules les forces extérieures font varier Ec. Dans un système déformable, la somme des travaux des forces intérieures n'est pas nécessairement nulle. Exemple (valeurs d'illustration) : deux chariots de 0,50 kg et 1,0 kg sont écartés par un ressort sur une table horizontale sans frottement ; ils partent à 2,0 m/s et 1,0 m/s. Seules les forces intérieures du ressort travaillent, donc leur somme vaut ΔEc = ½ × 0,50 × 2,0² + ½ × 1,0 × 1,0² = 1,5 J. Le théorème n'est valable que dans un référentiel galiléen, car sa démonstration utilise la deuxième loi de Newton : de m a = F, on tire dEc/dt = F·v, la puissance de la somme des forces.
:::

::: verifie
La caisse de 20 kg de la notion précédente part du repos en A. La somme des travaux de ses quatre forces entre A et B vaut +60 J. Quelle est la valeur de sa vitesse en B ?

---

Système {caisse}, référentiel terrestre galiléen. Entre A et B : ½ m v² − 0 = ΣW = 60 J. D'où v = √(2 × 60 / 20) = √6 = 2,4 m/s. Le travail négatif du poids et du frottement est déjà compté dans la somme : il n'y a rien à retrancher une seconde fois.
:::

::: retenir
Dans un référentiel galiléen, ΔEc = Σ W de toutes les forces (extérieures et intérieures) ; indéformable : forces intérieures de travail total nul ; déformable : pas nécessairement.
:::

## 🧭 La méthode en cinq étapes

Un véhicule d'essai de 100 kg est lancé depuis le repos sur une piste inclinée à 30°. Le frottement vaut 100 N. Quelle force motrice doit fournir le moteur pour atteindre 20 m/s après 100 m, puis jusqu'où le véhicule continue-t-il quand le moteur est coupé ? Aucune date n'est donnée : le théorème va répondre sans elle.

::: figure Piste inclinée d'un angle α : le véhicule monte de A à B sous la force motrice F, puis continue jusqu'à C ; entre A et B il subit le poids P, la réaction normale Rn, la force motrice F et le frottement f
<svg viewBox="0 0 340 215"><title>Piste inclinée d'un angle α : le véhicule monte de A à B puis jusqu'à C ; entre A et B il subit le poids P, la réaction normale Rn, la force motrice F et le frottement f</title><polygon points="36,190 269.8,190 269.8,55" fill="#94a3b8" fill-opacity="0.18" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><g transform="translate(126.9 137.5) rotate(-30)"><rect x="-17.0" y="-22" width="34" height="22" fill="#0f6e56" fill-opacity="0.2" stroke="#0f172a" stroke-width="1.8"/></g><line x1="121.4" y1="128" x2="121.4" y2="166" stroke="#0f172a" stroke-width="2.2"/><polygon points="121.4,174 118.1,166 124.8,166" fill="#0f172a"/><text x="133.4" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="121.4" y1="128" x2="103.4" y2="96.8" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="99.4,89.9 106.3,95.1 100.5,98.5" fill="#1d4ed8"/><text x="85.4" y="85.9" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rn</text><line x1="121.4" y1="128" x2="161.3" y2="105" stroke="#0f6e56" stroke-width="2.2"/><polygon points="168.2,101 162.9,107.9 159.6,102.1" fill="#0f6e56"/><text x="178.2" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="121.4" y1="128" x2="109.3" y2="135" stroke="#b91c1c" stroke-width="2.2"/><polygon points="102.4,139 107.6,132.1 111,137.9" fill="#b91c1c"/><text x="90.4" y="143" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><circle cx="121.4" cy="128" r="3.2" fill="#0f172a"/><path d="M74,190 A38,38 0 0 0 68.9,171" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="86" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="36" cy="190" r="4.2" fill="#0f172a"/><text x="32" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="200.5" cy="95" r="4.2" fill="#0f172a"/><text x="208.5" y="113" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="259.4" cy="61" r="4.2" fill="#0f172a"/><text x="245.4" y="53" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text></svg>
:::

Sur la figure, F est parallèle à la piste dans le sens du mouvement et f est opposé : le poids P a une composante opposée au déplacement.

::: exemple Déterminer la force motrice, puis la distance parcourue moteur coupé

Données : m = 100 kg, α = 30°, frottement constant f = 100 N, AB = 100 m, vitesse nulle en A, v_B = 20 m/s.

1. Système {véhicule}, référentiel terrestre galiléen. État initial : G en A, Ec(A) = 0. État final : G en B, Ec(B) = ½ × 100 × 20² = 2,0·10⁴ J. Ces deux états fixent les bornes du calcul.
2. Travaux entre A et B : W(P) = −m g AB sinα = −100 × 9,8 × 100 × 0,50 = −4,9·10⁴ J ; W(Rn) = 0 ; W(F) = F × 100 ; W(f) = −100 × 100 = −1,0·10⁴ J. Le poids est résistant car le véhicule monte.
3. Théorème : 2,0·10⁴ − 0 = −4,9·10⁴ + 100 F − 1,0·10⁴, donc 100 F = 7,9·10⁴ et F = 790 N.
4. Vérification : F doit vaincre la composante du poids (490 N) et le frottement (100 N), soit 590 N, plus un excédent de 200 N qui fournit 200 × 100 = 2,0·10⁴ J à Ec ✓.
5. Moteur coupé, de B à C : Ec(B) = 2,0·10⁴ J et Ec(C) = 0. Les forces qui travaillent sont le poids et le frottement, tous deux résistants : 0 − 2,0·10⁴ = −(490 + 100) × BC. D'où BC = 2,0·10⁴ / 590 = 33,9 m.

:::

::: piege
**Erreur : oublier une force qui travaille dans le bilan, comme le poids sur une pente.** Traiter la piste comme un sol horizontal donne 100 F = 2,0·10⁴ + 1,0·10⁴, soit F = 300 N, au lieu de 790 N. Dès que G change d'altitude, le poids travaille. Le contrôle est simple : lister toutes les forces appliquées avant de calculer le moindre travail.
:::

::: methode Appliquer le théorème de l'énergie cinétique

1. Choisir le système.
2. Définir le référentiel d'étude, galiléen.
3. Définir clairement les deux instants, avec un schéma des deux états : l'énergie cinétique initiale n'est pas toujours nulle, on écrit toujours Ec(t₂) − Ec(t₁).
4. Dresser le bilan des forces appliquées et calculer leurs travaux entre les deux instants.
5. Écrire le théorème et en tirer l'inconnue : vitesse, distance, force de frottement, force motrice.

:::

::: verifie
Un skieur de 60 kg part du repos en haut d'une piste inclinée à 30° et parcourt 80 m avec un frottement constant de 30 N. Quelle est sa vitesse en bas ?

---

Système {skieur}, référentiel terrestre. Instants : départ au repos (Ec = 0) et arrivée en bas. Travaux : W(P) = +m g AB sin30° = 60 × 9,8 × 80 × 0,50 = 23 520 J, moteur car il descend ; W(Rn) = 0 ; W(f) = −30 × 80 = −2 400 J. Théorème : ½ × 60 × v² = 23 520 − 2 400 = 21 120 J, donc v² = 704 et v = 26,5 m/s.
:::

::: retenir
Cinq étapes : système, référentiel galiléen, deux instants, bilan des forces et de leurs travaux, théorème ; on liste toutes les forces avant de calculer.
:::

## 🔧 Déterminer une force de liaison

Un petit solide glisse sans frottement sur le dessus d'une gouttière en quart de cercle. Il part du sommet avec une vitesse nulle. Au début il reste plaqué contre la surface, mais plus bas il la quitte. Comment trouver la valeur de la réaction R du support, qu'aucun appareil ne mesure pendant le mouvement ?

::: figure Gouttière en quart de cercle de centre O et de rayon r : le solide, parti du sommet A, est en M, repéré par l'angle θ ; il subit son poids P et la réaction R, dirigée selon le rayon OM
<svg viewBox="0 0 340 215"><title>Gouttière en quart de cercle de centre O et de rayon r : le solide part du sommet A et se trouve en M, repéré par l'angle θ ; il subit son poids P et la réaction R</title><path d="M120,190 L120,50 A140,140 0 0 1 260,190 Z" fill="#94a3b8" fill-opacity="0.2" stroke="none"/><path d="M120,50 A140,140 0 0 1 260,190" fill="none" stroke="#0f172a" stroke-width="2.6"/><line x1="120" y1="190" x2="120" y2="50" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="120" y1="190" x2="210" y2="82.8" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M120,144 A46,46 0 0 1 149.6,154.8" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="134" y="138" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="120" cy="190" r="3.6" fill="#0f172a"/><text x="110" y="206" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="120" cy="50" r="4.2" fill="#0f172a"/><text x="110" y="54" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="210" cy="82.8" r="7" fill="#0f6e56" fill-opacity="0.35" stroke="#0f172a" stroke-width="1.8"/><line x1="210" y1="82.8" x2="210" y2="120.8" stroke="#0f172a" stroke-width="2.2"/><polygon points="210,128.8 206.6,120.8 213.4,120.8" fill="#0f172a"/><text x="218" y="134.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="210" y1="82.8" x2="230.6" y2="58.2" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="235.7,52.1 233.1,60.4 228,56.1" fill="#1d4ed8"/><text x="243.7" y="50.1" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="196" y="70.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="153" y="140.4" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text></svg>
:::

Sur la figure, la réaction R est perpendiculaire à la surface, donc dirigée selon le rayon OM ; l'angle θ repère M par rapport à OA.

::: exemple Calculer la réaction de la gouttière pour θ = 30°

Valeurs d'illustration : solide de masse 0,20 kg, rayon r = 0,50 m, départ de A sans vitesse, sans frottement.

1. Système {solide}, référentiel terrestre galiléen. Forces en M : le poids P et la réaction R, perpendiculaire à la surface.
2. Deuxième loi de Newton projetée sur la normale, vers O. L'accélération normale d'un mouvement circulaire est v² / r : m g cosθ − R = m v² / r. La réaction dépend donc de la vitesse v, encore inconnue.
3. Théorème entre A (Ec = 0) et M : W(R) = 0 car R est perpendiculaire au déplacement ; W(P) = m g r (1 − cosθ), car le solide descend de r (1 − cosθ). Donc ½ m v² = m g r (1 − cosθ), soit v² = 2 g r (1 − cosθ) = 2 × 9,8 × 0,50 × (1 − 0,866) = 1,313 m²/s², et v = 1,15 m/s. On n'a pas eu à intégrer l'équation horaire du mouvement.
4. Remplacer m v² / r par 2 m g (1 − cosθ) : R = m g cosθ − 2 m g (1 − cosθ) = m g (3 cosθ − 2) = 0,20 × 9,8 × (3 × 0,866 − 2) = 1,17 N.
5. Vérification avec les nombres de l'étape 3 : m g cosθ − m v² / r = 1,96 × 0,866 − 0,20 × 1,313 / 0,50 = 1,697 − 0,525 = 1,17 N ✓.

:::

::: piege
**Erreur : écrire R = m g cosθ, « la réaction compense la composante normale du poids ».** C'est vrai pour un solide immobile, où l'accélération est nulle. Mais ici le solide décrit un cercle : l'accélération normale v² / r n'est pas nulle, et le terme m v² / r retranche à R une part de m g cosθ. Avec R = m g cosθ, on trouverait 1,70 N au lieu de 1,17 N.
:::

::: propriete
**Réaction sur la gouttière et décollement** — Quel que soit le point M, R = m g (3 cosθ − 2) : la masse n'intervient que par le facteur m g, et le rayon n'apparaît pas. Cas limite au départ (θ = 0) : R = m g, car v = 0. Le contact cesse quand R s'annule : cosθ = 2/3, soit θ = 48,2°, quels que soient m et r. Tant que θ est inférieur à 48,2°, R reste positive et le solide reste en contact.
:::

::: verifie
Sur la même gouttière, avec r = 1,0 m et un solide de 0,10 kg, quelle est la réaction pour θ = 20° ?

---

On combine la deuxième loi de Newton et le théorème, comme dans l'exemple : R = m g (3 cosθ − 2) = 0,10 × 9,8 × (3 × 0,940 − 2) = 0,98 × 0,819 = 0,80 N. Le rayon r n'apparaît pas dans le résultat : il disparaît quand on remplace v² / r par 2 g (1 − cosθ).
:::

::: retenir
Pour une force de liaison, on projette la deuxième loi de Newton sur la normale, puis on remplace v² par le théorème ; sur la gouttière, R = m g (3 cosθ − 2) et le décollement a lieu à cosθ = 2/3.
:::

## 📉 Exploiter des mesures : relations linéaires et distance de freinage

Sur route sèche, quelle distance faut-il à une voiture pour s'arrêter depuis 90 km/h, comparée à 45 km/h : le double, ou davantage ? Les essais de sécurité routière donnent des tableaux de mesures, et le théorème permet de prévoir leur forme.

::: figure Distance de freinage d en fonction du carré de la vitesse (valeurs d'illustration) : les quatre points sont alignés sur une droite qui passe par l'origine
<svg viewBox="0 0 340 205"><title>Distance de freinage d en fonction du carré de la vitesse : les quatre points (100 ; 10), (225 ; 22,5), (400 ; 40) et (625 ; 62,5) sont alignés sur une droite passant par l'origine</title><line x1="56" y1="172" x2="326" y2="172" stroke="#0f172a" stroke-width="1.6"/><polygon points="332,172 324,168.6 324,175.4" fill="#0f172a"/><line x1="56" y1="172" x2="56" y2="14" stroke="#0f172a" stroke-width="1.6"/><polygon points="56,8 52.6,16 59.4,16" fill="#0f172a"/><line x1="56" y1="172" x2="315" y2="25" stroke="#0f6e56" stroke-width="2.2"/><line x1="130" y1="169" x2="130" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="130" y="188" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="204" y1="169" x2="204" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="204" y="188" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="278" y1="169" x2="278" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="278" y="188" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="53" y1="130" x2="59" y2="130" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="134" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="53" y1="88" x2="59" y2="88" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="92" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="53" y1="46" x2="59" y2="46" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="50" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="48" y="188" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><circle cx="93" cy="151" r="4.4" fill="#0f172a"/><circle cx="139.2" cy="124.8" r="4.4" fill="#0f172a"/><circle cx="204" cy="88" r="4.4" fill="#0f172a"/><circle cx="287.2" cy="40.8" r="4.4" fill="#0f172a"/><text x="322" y="202" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v² (m²/s²)</text><text x="64" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d (m)</text></svg>
:::

Sur la figure, d est en ordonnée et v² en abscisse ; l'alignement des points sur une droite passant par l'origine traduit la relation d = k v², où k est la pente de la droite.

::: exemple Prévoir la distance de freinage et interpréter la pente

Valeurs d'illustration : voiture de 1 000 kg, force de freinage constante F = 5 000 N, route horizontale, vitesses 10, 15, 20 et 25 m/s.

1. Système {voiture}, référentiel terrestre. Entre le début du freinage (vitesse v) et l'arrêt, le poids et la réaction normale ont un travail nul et la force de freinage est opposée au déplacement : 0 − ½ m v² = −F d.
2. En isolant d : d = m v² / (2 F) = k v², avec k = 1 000 / (2 × 5 000) = 0,10 s²/m. La distance est proportionnelle au carré de la vitesse.
3. On calcule pour chaque vitesse : 10 m/s donne d = 10 m, 15 m/s donne 22,5 m, 20 m/s donne 40 m, 25 m/s donne 62,5 m (v² = 100, 225, 400, 625 m²/s²).
4. Le rapport d / v² vaut 0,10 s²/m dans les quatre cas : les points sont alignés sur une droite passant par l'origine, de pente 0,10. Quand la vitesse double de 10 à 20 m/s, d est multipliée par 4 : 10 m devient 40 m.
5. Sens inverse : la pente donne la force de freinage, F = m / (2k) = 1 000 / 0,20 = 5 000 N ✓.

:::

::: piege
**Erreur : croire que la distance de freinage est proportionnelle à la vitesse.** L'erreur tente, parce qu'on a l'habitude de la proportionnalité. Mais d = m v² / (2 F) : de 10 m/s à 20 m/s, la distance passe de 10 m à 40 m, et non à 20 m. Sur la route, doubler la vitesse multiplie la distance de freinage par 4.
:::

::: propriete
**Relations linéaires issues du théorème** — Écrire le théorème sous la forme y = a x + b donne une droite dont la pente et l'ordonnée à l'origine sont des grandeurs physiques. Freinage : d en fonction de v² est une droite passant par l'origine, de pente m / (2F). Pendule lâché sans vitesse en α₀ : le théorème entre α₀ et α, comme dans l'exemple du pendule, donne Ec = m g ℓ (cosα − cosα₀), donc Ec en fonction de cosα est une droite de pente m g ℓ, qui s'annule pour cosα = cosα₀. Cas limite : une droite qui ne passe pas par l'origine, comme Ec(cosα), ne traduit pas une proportionnalité.
:::

::: verifie
Avec la même voiture, la même route et la même force de freinage, quelle est la distance d'arrêt à 108 km/h, sachant qu'elle est de 40 m à 72 km/h ?

---

La distance est proportionnelle à v². Le rapport des vitesses est 108 / 72 = 1,5, donc d est multipliée par 1,5² = 2,25 : 40 × 2,25 = 90 m. Vérification avec d = 0,10 v² et v = 30 m/s : 0,10 × 900 = 90 m ✓.
:::

::: retenir
d = m v² / (2 F) : la distance de freinage est proportionnelle à v², donc d en fonction de v² est une droite passant par l'origine, de pente m / (2F).
:::

> 🏆 Tu sais maintenant calculer l'énergie cinétique d'un solide, compter le travail de chaque force et en déduire une vitesse, une distance ou une force sans suivre le mouvement : le théorème de l'énergie cinétique est un outil que tu retrouveras dans les chapitres suivants, jusqu'aux mouvements dans les champs.
