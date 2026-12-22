# ⚙️ Solide en mouvement de rotation — des angles aux moments

> 💡 «En translation, on suit une distance ; en rotation, on suit un angle. Et ce qui résiste au changement n'est plus seulement la masse.»

Après la translation, voici la rotation autour d'un axe fixe (Δ) : d'abord le mouvement, puis sa cause. Huit notions jalonnent le chapitre. On suppose acquis les vecteurs, la deuxième loi de Newton, le repère de Frenet et les mouvements rectilignes uniformément variés. Dans tout le chapitre, les fils sont inextensibles, de masse négligeable et ne glissent pas. Dans tous les calculs, g = 9,8 m/s² et le référentiel terrestre est supposé galiléen.

## 🧭 Repérer une rotation

Les pales d'une éolienne font 15 tours par minute. Un capteur est fixé à 30 m de l'axe, un autre à 10 m.
Les deux capteurs vont-ils à la même vitesse ?

::: definition
**Abscisses et vitesses** — Un point M décrit un cercle de centre O et de rayon R, orienté. L'**abscisse angulaire** θ est l'angle orienté entre l'axe Ox et OM⃗, en radians. L'**abscisse curviligne** s est la mesure algébrique de l'arc AM, en mètres. La **vitesse angulaire** θ' = dθ/dt est en rad/s.

$$ s = R θ $$

$$ v = R θ' $$
:::

::: figure L'arc s (orange) et l'angle θ (vert) repèrent la même position M ; la vitesse v est tangente au cercle
<svg viewBox="0 0 300 240"><title>Point M sur un cercle de centre O : angle theta depuis l'axe Ox, arc s depuis A, vitesse tangente en M</title><circle cx="130.0" cy="135.0" r="90.0" fill="none" stroke="#94a3b8" stroke-width="1.6"/><line x1="130.0" y1="135.0" x2="246.0" y2="135.0" stroke="#0f172a" stroke-width="2.4"/><polygon points="255.0,135.0 246.0,139.0 246.0,131.0" fill="#0f172a"/><line x1="130.0" y1="135.0" x2="190.2" y2="68.1" stroke="#0f6e56" stroke-width="2.4"/><polyline points="162.0,135.0 162.0,134.3 162.0,133.7 161.9,133.0 161.9,132.3 161.8,131.7 161.7,131.0 161.7,130.3 161.6,129.7 161.4,129.0 161.3,128.3 161.2,127.7 161.0,127.0 160.8,126.4 160.6,125.8 160.4,125.1 160.2,124.5 160.0,123.8 159.8,123.2 159.5,122.6 159.2,122.0 159.0,121.4 158.7,120.8 158.4,120.2 158.0,119.6 157.7,119.0 157.4,118.4 157.0,117.9 156.7,117.3 156.3,116.7 155.9,116.2 155.5,115.7 155.1,115.1 154.7,114.6 154.2,114.1 153.8,113.6 153.3,113.1 152.9,112.6 152.4,112.1 151.9,111.7 151.4,111.2" fill="none" stroke="#0f6e56" stroke-width="2"/><polyline points="220.0,135.0 220.0,133.1 219.9,131.2 219.8,129.3 219.7,127.5 219.5,125.6 219.3,123.7 219.0,121.9 218.7,120.0 218.4,118.1 218.0,116.3 217.6,114.4 217.2,112.6 216.7,110.8 216.2,109.0 215.6,107.2 215.0,105.4 214.4,103.6 213.7,101.9 213.0,100.1 212.2,98.4 211.4,96.7 210.6,95.0 209.8,93.3 208.9,91.6 207.9,90.0 207.0,88.4 206.0,86.8 205.0,85.2 203.9,83.6 202.8,82.1 201.7,80.6 200.5,79.1 199.3,77.6 198.1,76.2 196.9,74.8 195.6,73.4 194.3,72.0 193.0,70.7 191.6,69.4 190.2,68.1" fill="none" stroke="#c2410c" stroke-width="3.5"/><line x1="190.2" y1="68.1" x2="158.3" y2="39.3" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="151.6,33.3 160.9,36.4 155.6,42.3" fill="#1d4ed8"/><circle cx="130.0" cy="135.0" r="3.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="220.0" cy="135.0" r="4.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="190.2" cy="68.1" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="2"/><text x="119.0" y="149.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="229.0" y="128.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="252.0" y="151.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="202.2" y="70.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="171.1" y="116.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><text x="225.5" y="96.4" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="143.6" y="31.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Sur la figure, s et θ grandissent ensemble : le rayon R fait passer de l'un à l'autre, pourvu que θ soit en radians.

Un **solide en rotation** autour d'un axe fixe (Δ) a tous ses points, hors de l'axe, en mouvement circulaire dans des plans perpendiculaires à (Δ). Ils balaient le même angle pendant la même durée : θ' est la même pour tout le solide. Un tour vaut 2π rad.

::: exemple Les deux capteurs de la pale

1. 15 tours par minute font 0,25 tour par seconde, car une minute vaut 60 s.
2. θ' = 2π × 0,25 = 1,57 rad/s, la même pour les deux capteurs : ils sont sur la même pale.
3. Chacun a sa vitesse v = R θ' : 30 × 1,57 = 47,1 m/s et 10 × 1,57 = 15,7 m/s.
4. Vérification : le capteur trois fois plus loin va trois fois plus vite.

:::

::: piege
**Erreur : donner la même vitesse à tous les points d'un solide qui tourne.** C'est tentant, car ils font un tour dans la même durée. Mais le point éloigné parcourt un cercle plus long : seuls l'angle balayé et θ' sont communs, v = R θ' change avec R.
:::

::: propriete
**Commun ou non** — Angle balayé Δθ, vitesse angulaire θ' et accélération angulaire θ'' (notion suivante) : communs à tous les points. Chemin parcouru et v : proportionnels à R. Cas limite : un point de l'axe (R = 0) reste immobile.
:::

::: verifie À toi : la molette
Une molette de rayon 4,0 cm tourne de 3,0 rad. Quel arc parcourt un point de son bord ?

---

s = R θ = 0,040 × 3,0 = 0,12 m, soit 12 cm : θ est déjà en radians.
:::

::: retenir
Solide en rotation : même θ' pour tous les points, et v = R θ' pour chacun.
:::

## 🎯 L'accélération d'un point

Sur un disque en train d'accélérer, un point à 0,50 m de l'axe a, à un instant, θ' = 4,0 rad/s et θ'' = 6,0 rad/s².
Vers où pointe son accélération, et que vaut-elle ?

::: definition
**Accélération angulaire** — θ'' = dθ'/dt, en rad/s². Dans le repère de Frenet (M, T⃗, N⃗), T⃗ étant tangent au cercle dans le sens positif et N⃗ dirigé vers O :

$$ a⃗ = R θ'' T⃗ + R θ'² N⃗ $$
:::

::: figure Pour θ' = 4 rad/s et θ'' = 6 rad/s², a⃗ est la somme de a_T (tangente) et de a_N (vers O), tracées à la même échelle
<svg viewBox="0 0 340 240"><title>Point M d'un disque : acceleration tangentielle, acceleration normale vers O et leur somme, a la meme echelle</title><polyline points="304.9,118.6 300.6,113.7 296.1,108.9 291.3,104.4 286.4,100.1 281.3,96.0 276.0,92.1 270.6,88.5 265.0,85.1 259.3,81.9 253.4,79.1 247.4,76.4 241.3,74.0 235.1,71.9 228.8,70.1 222.5,68.6 216.0,67.3 209.6,66.3 203.1,65.6 196.5,65.1 190.0,65.0 183.5,65.1 176.9,65.6 170.4,66.3 164.0,67.3 157.5,68.6 151.2,70.1 144.9,71.9 138.7,74.0 132.6,76.4 126.6,79.1 120.7,81.9 115.0,85.1 109.4,88.5 104.0,92.1 98.7,96.0 93.6,100.1 88.7,104.4 83.9,108.9 79.4,113.7 75.1,118.6" fill="none" stroke="#94a3b8" stroke-width="1.6"/><line x1="151.0" y1="65.0" x2="151.0" y2="169.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="190.0" y1="169.0" x2="151.0" y2="169.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="190.0" y1="169.0" x2="190.0" y2="215.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="190.0" y1="65.0" x2="160.0" y2="65.0" stroke="#c2410c" stroke-width="2.4"/><polygon points="151.0,65.0 160.0,61.0 160.0,69.0" fill="#c2410c"/><line x1="190.0" y1="65.0" x2="190.0" y2="160.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="190.0,169.0 186.0,160.0 194.0,160.0" fill="#1d4ed8"/><line x1="190.0" y1="65.0" x2="154.2" y2="160.6" stroke="#0f172a" stroke-width="2.4"/><polygon points="151.0,169.0 150.4,159.2 157.9,162.0" fill="#0f172a"/><circle cx="190.0" cy="215.0" r="3.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="190.0" cy="65.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="2"/><text x="203.0" y="220.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="194.0" y="55.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="139.0" y="61.0" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_T</text><text x="208.0" y="169.0" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_N</text><text x="141.0" y="175.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><polyline points="290.9,70.8 289.7,70.0 288.4,69.1 287.1,68.2 285.9,67.4 284.6,66.6 283.3,65.7 282.0,64.9 280.6,64.1 279.3,63.4 278.0,62.6 276.7,61.8 275.3,61.1 274.0,60.3 272.6,59.6 271.3,58.9 269.9,58.2 268.5,57.5 267.2,56.8 265.8,56.1 264.4,55.5 263.0,54.8 261.6,54.2 260.2,53.6 258.8,53.0 257.4,52.4 255.9,51.8 254.5,51.2 253.1,50.7 251.6,50.1 250.2,49.6 248.8,49.1 247.3,48.6 245.8,48.1 244.4,47.6 242.9,47.1 241.5,46.7 240.0,46.2 238.5,45.8 237.0,45.4 235.6,45.0" fill="none" stroke="#0f6e56" stroke-width="2"/><polygon points="233.6,44.5 244.3,43.3 242.2,51.0" fill="#0f6e56"/><text x="279.2" y="47.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens +</text></svg>
:::

Sur la figure, la flèche a_N est plus longue que a_T, dans le rapport 8 à 3 des valeurs calculées ci-dessous.

::: exemple Le point du disque

1. Composante tangentielle : a_T = R θ'' = 0,50 × 6,0 = 3,0 m/s², elle fait varier la valeur de v.
2. Composante normale : a_N = R θ'² = 0,50 × 4,0² = 8,0 m/s², elle fait tourner le vecteur v⃗.
3. Les composantes sont perpendiculaires : a = √(3,0² + 8,0²) = 8,5 m/s².
4. Direction : tan β = a_T/a_N = 0,375, soit β ≈ 21° avec la direction du centre.

:::

::: piege
**Erreur : oublier a_N parce que la question parle d'accélération angulaire.** Seule a_T dépend de θ''. La composante R θ'² existe dès que le point tourne, même à θ' constante.
:::

::: methode
**Étude dynamique d'un point** — On écrit ΣF⃗ = m a⃗, puis on projette : sur T⃗, ΣF_T = m R θ'' ; sur N⃗ (vers le centre), ΣF_N = m R θ'². Les forces du bilan sont celles exercées par des corps réels. Cas limite : si le cercle est horizontal, l'accélération n'a pas de composante verticale : les composantes verticales des forces se compensent.
:::

::: exemple Une bille au bout d'un fil de 0,40 m, qui décrit un cercle horizontal, le fil faisant 45° avec la verticale

1. Deux forces agissent sur la bille : son poids et la tension T du fil, dirigée le long du fil.
2. Verticale : T cos 45° = m g, car l'accélération est horizontale.
3. Vers le centre : T sin 45° = m R θ'², avec R = 0,40 × sin 45°, le rayon réellement décrit.
4. On simplifie : T = m × 0,40 × θ'², puis θ'² = 9,8/(0,40 × cos 45°) = 34,6, soit θ' = 5,9 rad/s.

:::

::: verifie À toi : le pignon
Un point a, à un instant, a_T = 6,0 m/s² et a_N = 8,0 m/s². Que vaut a ?

---

Les deux composantes sont perpendiculaires : a = √(6,0² + 8,0²) = 10 m/s², et non leur somme.
:::

::: retenir
a⃗ = R θ'' T⃗ + R θ'² N⃗ : la tangente porte θ'', la normale porte θ'².
:::

## 🔁 La rotation uniforme

Un disque dur tourne sans à-coups à 5400 tours par minute.
Combien de temps dure un tour, et comment s'écrit sa loi horaire ?

::: definition
**Rotation uniforme** — θ' est constante, donc θ'' = 0. Avec θ₀ l'abscisse angulaire à t = 0 :

$$ θ = θ' t + θ₀ $$

La **fréquence** N est le nombre de tours par seconde (en hertz) ; la **période** T = 1/N est la durée d'un tour.
:::

::: exemple Le disque dur

1. N = 5400/60 = 90 Hz, car la fréquence se compte par seconde.
2. T = 1/90 = 0,0111 s, soit 11,1 ms.
3. θ' = 2π N = 2π × 90 ≈ 565 rad/s.
4. Loi horaire, avec θ₀ = 0 : θ = 565 t (rad, s).

:::

::: piege
**Erreur : conclure que l'accélération d'un point est nulle.** C'est tentant, car rien ne change au compteur. Mais la direction de v⃗ change sans cesse : a⃗ = R θ'² N⃗, centripète, de valeur constante.
:::

::: propriete
**Ce qui caractérise la rotation uniforme** — θ'' = 0, θ' constante, θ = θ' t + θ₀, T = 1/N = 2π/θ'. Cas limite : doubler N double v mais quadruple l'accélération d'un point.
:::

::: verifie À toi : le retour
Un repère suit θ = 4π t + 1,0 (rad, s). Au bout de quelle durée revient-il pour la première fois à sa place de départ ?

---

Il doit balayer un tour, 2π rad : 4π t = 2π, donc t = 0,50 s, qui est la période.
:::

::: retenir
Rotation uniforme : θ = θ' t + θ₀ avec θ' = 2π N, et une accélération centripète non nulle.
:::

## 📈 La rotation uniformément variée

Un tambour tourne à 10 rad/s. Un moteur lui donne une accélération angulaire constante de 2,0 rad/s² pendant 5,0 s.
Quelle vitesse atteint-il, et de quel angle a-t-il tourné ?

::: definition
**Rotation uniformément variée** — θ'' est constante. Avec θ'₀ et θ₀ les valeurs à t = 0 :

$$ θ' = θ'' t + θ'₀ $$

$$ θ = ½ θ'' t² + θ'₀ t + θ₀ $$

$$ θ'₂² − θ'₁² = 2 θ'' (θ₂ − θ₁) $$
:::

La troisième relation s'obtient en éliminant t : de θ' = θ'' t + θ'₀ on tire t = (θ' − θ'₀)/θ'', puis on reporte dans θ.

::: figure Sur le diagramme θ'(t), la pente est θ'' : la droite monte pendant le démarrage (accéléré), puis descend pendant le freinage (retardé)
<svg viewBox="0 0 340 190"><title>Vitesse angulaire en fonction du temps : hausse de 10 a 20 rad/s entre 0 et 5 s, puis baisse jusqu'a zero a 9 s</title><line x1="50.0" y1="160.0" x2="329.0" y2="160.0" stroke="#0f172a" stroke-width="2.4"/><polygon points="338.0,160.0 329.0,164.0 329.0,156.0" fill="#0f172a"/><line x1="50.0" y1="160.0" x2="50.0" y2="31.0" stroke="#0f172a" stroke-width="2.4"/><polygon points="50.0,22.0 54.0,31.0 46.0,31.0" fill="#0f172a"/><line x1="50.0" y1="40.0" x2="190.0" y2="40.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="190.0" y1="40.0" x2="190.0" y2="160.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="50.0,100.0 190.0,40.0" fill="none" stroke="#0f6e56" stroke-width="2.8"/><polyline points="190.0,40.0 302.0,160.0" fill="none" stroke="#c2410c" stroke-width="2.8"/><text x="36.0" y="104.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="36.0" y="44.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="50.0" y="175.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="190.0" y="175.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="302.0" y="175.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><text x="330.0" y="178.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="58.0" y="21.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ' (rad/s)</text><text x="139.6" y="88.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">accéléré</text><text x="282.4" y="88.0" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">retardé</text></svg>
:::

Sur la figure, la première droite a pour pente (20 − 10)/5 = 2 rad/s², la valeur de θ'' dans l'exemple.

::: exemple Le tambour

1. θ' = 2,0 × 5,0 + 10 = 20 rad/s, avec la loi de la vitesse.
2. θ − θ₀ = ½ × 2,0 × 5,0² + 10 × 5,0 = 75 rad, avec la loi horaire.
3. Vérification : 20² − 10² = 300 et 2 × 2,0 × 75 = 300 ✓.
4. θ' θ'' est positif : le mouvement est accéléré.

:::

::: piege
**Erreur : dire « retardé » dès que θ'' est négative.** Seul le signe du produit θ' θ'' décide : avec θ' < 0 et θ'' < 0, le solide tourne de plus en plus vite dans le sens négatif.
:::

::: propriete
**Critère** — θ'' constante : θ' θ'' > 0, uniformément accéléré ; θ' θ'' < 0, uniformément retardé. Cas limite : à l'instant où θ' = 0, le produit est nul et le solide peut repartir en sens inverse.
:::

::: verifie À toi : le freinage
Un rotor passe de 20 rad/s à 8,0 rad/s en tournant de 42 rad, avec θ'' constante. Que vaut θ'' ?

---

Sans la date, on utilise les carrés : θ'' = (8,0² − 20²)/(2 × 42) = −4,0 rad/s². Négative avec θ' positive : retardé.
:::

::: retenir
θ'' constante : θ' = θ'' t + θ'₀, θ = ½ θ'' t² + θ'₀ t + θ₀, et θ'₂² − θ'₁² = 2 θ'' Δθ.
:::

## 🪨 Le moment d'inertie

Sur une tige légère qui tourne autour de son milieu, on place deux petites masses de 0,30 kg à 0,20 m de l'axe.
Qu'est-ce qui mesure la résistance de cet ensemble à la mise en rotation ?

::: definition
**Moment d'inertie** — Pour un point matériel de masse m à la distance r de l'axe, c'est m r². Pour un solide, on additionne sur tous ses points :

$$ J = Σ m_i r_i² $$

J s'exprime en kg·m².
:::

::: figure Les deux masses sont à la même distance d de l'axe : chacune apporte m d²
<svg viewBox="0 0 320 150"><title>Tige legere tournant autour d'un axe en son milieu, avec une masse a chaque extremite, a la distance d de l'axe</title><line x1="40.0" y1="70.0" x2="280.0" y2="70.0" stroke="#94a3b8" stroke-width="5"/><line x1="160.0" y1="25.0" x2="160.0" y2="115.0" stroke="#0f172a" stroke-width="2" stroke-dasharray="6 4"/><circle cx="40.0" cy="70.0" r="16.0" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="280.0" cy="70.0" r="16.0" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="160.0" cy="70.0" r="4.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="40.0" y="74.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m</text><text x="280.0" y="74.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m</text><text x="160.0" y="17.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(Δ)</text><line x1="40.0" y1="128.0" x2="160.0" y2="128.0" stroke="#0f172a" stroke-width="1.2"/><line x1="160.0" y1="128.0" x2="280.0" y2="128.0" stroke="#0f172a" stroke-width="1.2"/><line x1="40.0" y1="122.0" x2="40.0" y2="134.0" stroke="#0f172a" stroke-width="2"/><line x1="160.0" y1="122.0" x2="160.0" y2="134.0" stroke="#0f172a" stroke-width="2"/><line x1="280.0" y1="122.0" x2="280.0" y2="134.0" stroke="#0f172a" stroke-width="2"/><text x="100.0" y="144.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text><text x="220.0" y="144.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, seule la distance à l'axe compte dans la somme, et elle y est au carré.

| Solide homogène, axe de symétrie | J |
| --- | --- |
| Jante circulaire, rayon R | m R² |
| Disque ou cylindre plein, rayon R | ½ m R² |
| Barreau de longueur l, axe au milieu, perpendiculaire | (1/12) m l² |
| Sphère pleine, rayon R, autour d'un diamètre | (2/5) m R² |

::: exemple La tige aux deux masses

1. Chaque masse apporte m d² = 0,30 × 0,20² = 0,012 kg·m².
2. La tige étant de masse négligeable, J = 2 × 0,012 = 0,024 kg·m².
3. Placées deux fois plus loin, les masses donneraient un J quatre fois plus grand.

:::

::: piege
**Erreur : appliquer J = m R² à n'importe quel solide.** C'est la formule d'un point, valable pour une jante dont toute la masse est à la distance R. Un disque plein a une partie de sa masse près de l'axe : J = ½ m R².
:::

::: propriete
**Règles** — J dépend de la masse et de sa répartition autour de l'axe ; les moments d'inertie de parties solidaires s'ajoutent. Cas limite : un disque de 2,0 kg et R = 0,25 m a J = 0,0625 kg·m², la jante de même masse 0,125 kg·m².
:::

::: verifie À toi : la boule
Calcule J d'une sphère pleine de 2,0 kg et de rayon 10 cm autour d'un diamètre.

---

J = (2/5) m R² = 0,4 × 2,0 × 0,10² = 8,0×10⁻³ kg·m².
:::

::: retenir
J = Σ m r² : plus la masse est loin de l'axe, plus le solide résiste à la mise en rotation.
:::

## ⚖️ La relation fondamentale de la dynamique de rotation

Un disque de 4,0 kg et de rayon 30 cm, immobile, est tiré tangentiellement par une corde avec une force de 3,0 N.
Quelle accélération angulaire prend-il ?

::: definition
**Moment d'une force** — Pour une force située dans un plan perpendiculaire à (Δ), la valeur du moment est F × d, d étant la distance de l'axe à la droite d'action (bras de levier). Son signe est + si elle tend à faire tourner dans le sens positif. Un **couple** est un ensemble de forces de somme nulle qui tend à faire tourner le solide ; on le caractérise par son moment, compté avec le même signe.
:::

::: propriete
**Relation fondamentale** — Pour un solide mobile autour d'un axe fixe (Δ) passant par son centre d'inertie, la somme algébrique des moments des forces extérieures vérifie :

$$ ΣM = J θ'' $$
:::

La démonstration additionne, sur tous les points, F_T × r = m r² θ'' : les forces intérieures ont, deux à deux, un moment total nul.

::: figure La corde exerce F tangente au bord : son bras de levier est le rayon R
<svg viewBox="0 0 300 200"><title>Disque d'axe O tire par une force F tangente a son bord ; le bras de levier est le rayon R</title><circle cx="130.0" cy="105.0" r="70.0" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="130.0" y1="105.0" x2="130.0" y2="35.0" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="130.0" y1="35.0" x2="206.0" y2="35.0" stroke="#c2410c" stroke-width="2.4"/><polygon points="215.0,35.0 206.0,39.0 206.0,31.0" fill="#c2410c"/><circle cx="130.0" cy="105.0" r="4.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="130.0" cy="35.0" r="4.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><polyline points="172.0,32.3 173.4,33.1 174.8,34.0 176.2,34.9 177.6,35.8 178.9,36.7 180.3,37.7 181.6,38.7 182.9,39.7 184.1,40.8 185.4,41.8 186.6,42.9 187.8,44.1 189.0,45.2 190.2,46.4 191.3,47.6 192.4,48.8 193.5,50.0 194.6,51.3 195.6,52.6 196.6,53.9 197.6,55.2 198.6,56.5 199.5,57.9 200.4,59.3 201.3,60.6 202.2,62.1 203.0,63.5 203.8,64.9 204.6,66.4 205.3,67.8 206.1,69.3 206.7,70.8 207.4,72.3 208.0,73.9 208.6,75.4 209.2,77.0 209.7,78.5 210.2,80.1 210.7,81.7 211.1,83.3" fill="none" stroke="#0f6e56" stroke-width="2"/><polygon points="211.7,85.2 205.0,76.7 212.7,74.4" fill="#0f6e56"/><text x="117.0" y="110.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="140.0" y="74.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="200.0" y="26.0" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="210.3" y="48.8" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text></svg>
:::

Sur la figure, la droite d'action de F passe à la distance R de l'axe, et la force tend à faire tourner dans le sens +.

::: exemple Le disque et la corde

1. Système : le disque. Le poids et la réaction de l'axe coupent (Δ) : leurs moments sont nuls.
2. J = ½ m R² = 0,5 × 4,0 × 0,30² = 0,18 kg·m².
3. Moment de la corde : F R = 3,0 × 0,30 = 0,90 N·m.
4. θ'' = ΣM/J = 0,90/0,18 = 5,0 rad/s² (frottements négligés).

:::

::: piege
**Erreur : croire qu'une rotation à vitesse constante demande un moment résultant.** C'est tentant, car il faut laisser le moteur allumé. Mais θ'' = 0 donne ΣM = 0 : le moteur ne fait que compenser les frottements.
:::

::: propriete
**Ce que dit la relation** — ΣM fixe θ'', pas θ'. ΣM = 0 : rotation uniforme ou repos ; ΣM constante non nulle : rotation uniformément variée. Cas limite : au démarrage θ' = 0, mais θ'' peut déjà être grande.
:::

::: verifie À toi : le cylindre
Un cylindre (J = 0,20 kg·m²) est tiré par une corde tangente à 15 cm de l'axe avec 8,0 N, frottements négligés. Que vaut θ'' ?

---

ΣM = F R = 8,0 × 0,15 = 1,2 N·m, donc θ'' = 1,2/0,20 = 6,0 rad/s².
:::

::: retenir
ΣM = J θ'' : le moment résultant impose l'accélération angulaire.
:::

## 🛑 Mesurer un couple de frottement

Un disque de 100 g et de rayon 5,0 cm tourne à 3600 tours par minute. On coupe l'entraînement : il s'arrête en 3 min.
Quel est le moment du couple de frottement, supposé constant ?

::: methode
**Débrayer et observer** — (1) Sens positif : celui de la rotation. (2) Après débrayage, seul le couple de frottement a un moment : M_f = J θ'', donc θ'' est constante. (3) On calcule θ'' avec les lois du mouvement uniformément varié. (4) On en tire M_f, négatif.
:::

::: exemple Le disque de 100 g

1. θ'₀ = 2π × 3600/60 = 377 rad/s, et θ' = 0 à t = 180 s.
2. θ'' = (0 − 377)/180 = −2,09 rad/s² : négative avec θ' > 0, le mouvement est retardé.
3. J = ½ × 0,100 × 0,050² = 1,25×10⁻⁴ kg·m².
4. M_f = J θ'' = −2,6×10⁻⁴ N·m.
5. Tours effectués : Δθ = θ'₀ t/2 = 3,39×10⁴ rad, soit 5400 tours.

:::

::: piege
**Erreur : laisser le moment de frottement positif.** Le frottement s'oppose au mouvement : avec le sens positif pris dans le sens de la rotation, son moment est négatif, et θ'' aussi.
:::

::: propriete
**Ce qu'il faut mesurer** — J, la vitesse initiale, et la durée ou le nombre de tours jusqu'à l'arrêt. Cas limite : sans frottement, le solide garderait θ' indéfiniment.
:::

::: verifie À toi : le diagramme
Pendant le freinage sous un couple constant, à quoi ressemble la courbe θ'(t) ?

---

M_f constant impose θ'' = M_f/J constante : θ'(t) est une droite descendante, de pente θ''.
:::

::: retenir
Couple de frottement : M_f = J θ'', avec θ'' déduite du mouvement de ralentissement.
:::

## 🪢 Poulie, fil et solide suspendu

Un solide de 0,60 kg pend à un fil enroulé sur une poulie de rayon 10 cm et de moment d'inertie 2,0×10⁻³ kg·m². On lâche.
Tombe-t-il avec l'accélération g ?

::: definition
**Liaison par un fil** — Un fil inextensible, de masse négligeable, qui ne glisse pas sur la gorge de rayon r impose au solide suspendu le chemin, la vitesse et l'accélération d'un point de la gorge ; sa tension a la même valeur du solide à la poulie :

$$ a = r θ'' $$

De même x = r θ et v = r θ'.
:::

::: figure Le fil tire S vers le haut avec la tension T ; S descend en accélérant, donc T est plus petite que le poids P
<svg viewBox="0 0 300 230"><title>Poulie d'axe O ; le fil enroule porte le solide S : poids P vers le bas, tension T vers le haut, sens positif celui de la descente</title><circle cx="120.0" cy="60.0" r="42.0" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="120.0" cy="60.0" r="4.0" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><line x1="162.0" y1="60.0" x2="162.0" y2="148.0" stroke="#0f172a" stroke-width="2"/><rect x="143.0" y="148.0" width="38.0" height="30.0" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="162.0" y1="163.0" x2="162.0" y2="218.0" stroke="#c2410c" stroke-width="2.4"/><polygon points="162.0,227.0 158.0,218.0 166.0,218.0" fill="#c2410c"/><line x1="162.0" y1="148.0" x2="162.0" y2="140.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="162.0,132.0 166.0,140.0 158.0,140.0" fill="#1d4ed8"/><polyline points="86.6,20.2 87.9,19.1 89.3,18.1 90.6,17.1 92.1,16.1 93.5,15.3 95.0,14.4 96.5,13.6 98.0,12.9 99.6,12.2 101.2,11.5 102.7,10.9 104.4,10.4 106.0,9.9 107.6,9.5 109.3,9.1 111.0,8.8 112.7,8.5 114.3,8.3 116.0,8.2 117.7,8.0 119.4,8.0 121.1,8.0 122.8,8.1 124.5,8.2 126.2,8.4 127.9,8.6 129.6,8.9 131.3,9.2 132.9,9.6 134.6,10.1 136.2,10.6 137.8,11.1 139.4,11.7 140.9,12.4 142.5,13.1 144.0,13.9 145.5,14.7 147.0,15.5 148.4,16.5 149.8,17.4" fill="none" stroke="#0f6e56" stroke-width="2"/><polygon points="151.5,18.5 140.9,16.5 145.2,9.8" fill="#0f6e56"/><text x="176.0" y="224.0" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="176.0" y="138.0" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="152.0" y="167.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="107.0" y="65.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="158.0" y="22.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text></svg>
:::

Sur la figure, les deux forces verticales agissent sur S ; la même tension, de sens opposé, fait tourner la poulie.

::: exemple Le solide et la poulie (frottements négligés)

1. Solide, axe vers le bas : m g − T = m a.
2. Poulie : T r = J θ'' = J a/r, donc T = (J/r²) a.
3. J/r² = 2,0×10⁻³/0,10² = 0,20 kg, et m g = (m + J/r²) a.
4. a = 0,60 × 9,8/0,80 = 7,35 m/s², donc θ'' = a/r = 73,5 rad/s².
5. Vérification : T = 0,20 × 7,35 = 1,47 N, bien inférieure au poids 5,88 N.

:::

::: exemple Deux solides, un à chaque brin (m₁ = 0,20 kg, m₂ = 0,30 kg, J = 1,0×10⁻³ kg·m², r = 10 cm)

1. Sens positif : S₂ descend et S₁ monte, avec la même accélération a = r θ''.
2. S₂ : m₂ g − T₂ = m₂ a. S₁ : T₁ − m₁ g = m₁ a.
3. Poulie : les deux tensions ont des moments de signes contraires, donc T₂ r − T₁ r = J a/r.
4. En additionnant : (m₂ − m₁) g = (m₁ + m₂ + J/r²) a, soit a = 0,98/0,60 = 1,63 m/s².
5. Vérification : T₂ = 2,45 N et T₁ = 2,29 N ; leur écart, 0,16 N, vaut bien (J/r²) a.

:::

Si la poulie a deux gorges de rayons R₁ et R₂, θ'' reste commune, mais a₁ = R₁ θ'' et a₂ = R₂ θ'', et chaque tension a son propre bras de levier. Au départ, le côté qui descend est celui du plus grand des moments m₁ g R₁ et m₂ g R₂.

::: piege
**Erreur : prendre la tension égale au poids suspendu.** C'est vrai à l'équilibre, ou à vitesse constante, mais pas quand le solide accélère : dans le premier exemple, T vaut un quart du poids.
:::

::: methode
**Système fil et poulie** — Choisir un sens positif commun ; écrire ΣF⃗ = m a⃗ pour chaque solide suspendu et ΣM = J θ'' pour la poulie ; lier par a = r θ'' ; résoudre. Pour mesurer J : partir du repos, relever θ et t ; comme θ = ½ θ'' t², le graphe θ = f(t²) est une droite de pente θ''/2.
:::

::: verifie À toi : le contrepoids
Le solide de 0,60 kg descend maintenant à vitesse constante, des frottements sur l'axe compensant son action. Que vaut la tension ?

---

a = 0, donc m g − T = 0 : T = 0,60 × 9,8 = 5,88 N. Ce n'est que dans ce cas qu'elle égale le poids.
:::

::: retenir
Une équation par solide, une équation de moments pour la poulie, et a = r θ'' pour les lier.
:::

---

> 🏆 Passe le quiz, puis les missions : rotation, moments et poulies sont à toi.
