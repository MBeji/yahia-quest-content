# 🎡 Solide en mouvement de rotation — des angles aux moments

> 💡 «Quand un solide tourne, ses points n'ont pas la même vitesse : ils ont pourtant le même angle. Toute la rotation se lit sur cet angle.»

Le chapitre de cinématique a décrit la translation ; ici, le solide tourne autour d'un axe fixe (Δ). Huit notions suffisent. On suppose acquis : le repère de Frenet, a_t = dv/dt et a_n = v²/r, la deuxième loi de Newton, les primitives et le moment d'une force par rapport à un axe. Dans tous les calculs, g = 9,8 m/s² et le référentiel terrestre est supposé galiléen.

## 🧭 Abscisse angulaire, vitesse angulaire et vitesse d'un point

Sur un manège, deux chevaux sont fixés à 2,0 m et à 3,0 m de l'axe. En 3,0 s, à allure constante, le plateau fait un quart de tour.
Les deux chevaux vont-ils à la même vitesse, et quelle grandeur ont-ils en commun ?

::: definition
**Abscisses et vitesses** — Un point M décrit un cercle de centre O et de rayon R, orienté. Son **abscisse angulaire** θ = (Ox⃗, OM⃗) est un angle orienté, en radians. Son **abscisse curviligne** s = arc AM est la longueur algébrique de l'arc depuis l'origine A, prise sur l'axe Ox, en mètres. Sa **vitesse angulaire** θ' = dθ/dt s'exprime en rad/s.

$$ s = R θ $$

$$ v = R θ' $$
:::

::: figure Le point M est repéré soit par l'angle θ, soit par l'arc s compté à partir de A dans le sens +
<svg viewBox="0 0 300 230"><title>Point M sur un cercle de centre O : angle theta entre l'axe Ox et OM, arc s depuis A</title><circle cx="120" cy="120" r="90" fill="none" stroke="#94a3b8" stroke-width="1.6"/><line x1="120" y1="120" x2="241" y2="120" stroke="#0f172a" stroke-width="2.4"/><polygon points="250,120 241,124 241,116" fill="#0f172a"/><text x="252" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="120" y1="120" x2="177.9" y2="51.1" stroke="#0f6e56" stroke-width="2.4"/><polyline points="154,120 154,119 153.9,118 153.9,117 153.8,116.1 153.6,115.1 153.5,114.1 153.3,113.1 153.1,112.2 152.8,111.2 152.6,110.2 152.3,109.3 151.9,108.4 151.6,107.4 151.2,106.5 150.8,105.6 150.4,104.7 149.9,103.9 149.4,103 148.9,102.2 148.4,101.3 147.9,100.5 147.3,99.7 146.7,98.9 146,98.1 145.4,97.4 144.7,96.7 144,96 143.3,95.3 142.6,94.6 141.9,94" fill="none" stroke="#0f6e56" stroke-width="2"/><line x1="144" y1="96" x2="148.5" y2="100" stroke="#0f6e56" stroke-width="2"/><polygon points="141.9,94 151.2,97.1 145.8,103" fill="#0f6e56"/><text x="163.5" y="99.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><polyline points="210,120 210,117.4 209.8,114.8 209.7,112.2 209.4,109.6 209,107 208.6,104.4 208.1,101.8 207.6,99.2 206.9,96.7 206.2,94.2 205.4,91.7 204.6,89.2 203.6,86.8 202.6,84.4 201.6,82 200.4,79.6 199.2,77.3 197.9,75 196.6,72.8 195.2,70.5 193.7,68.4 192.2,66.3 190.6,64.2 188.9,62.1 187.2,60.2 185.5,58.2 183.6,56.4 181.8,54.5 179.8,52.8 177.9,51.1" fill="none" stroke="#c2410c" stroke-width="3.5"/><text x="214.4" y="71.9" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><polyline points="165.6,22.1 163.9,21.3 162.2,20.6 160.5,19.9 158.7,19.2 156.9,18.5 155.2,17.9 153.4,17.3 151.6,16.7 149.8,16.2 148,15.7 146.1,15.2 144.3,14.8 142.5,14.4 140.6,14 138.8,13.6 136.9,13.3 135,13.1 133.2,12.8 131.3,12.6 129.4,12.4 127.5,12.3 125.7,12.1 123.8,12.1 121.9,12 120,12 118.1,12 116.2,12.1 114.3,12.1 112.5,12.3 110.6,12.4" fill="none" stroke="#1d4ed8" stroke-width="2"/><line x1="116.2" y1="12.1" x2="119.6" y2="11.9" stroke="#1d4ed8" stroke-width="2"/><polygon points="110.6,12.4 119.3,7.9 119.8,15.9" fill="#1d4ed8"/><text x="91.9" y="7.4" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="120" cy="120" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="210" cy="120" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="177.9" cy="51.1" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="2"/><text x="108" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="220" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="189.9" y="45.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

Sur la figure, l'angle vert et l'arc orange décrivent la même position : la relation s = R θ n'est valable qu'avec θ en radians. Un tour complet vaut 2π rad.

Un **solide en rotation** autour d'un axe fixe (Δ) est un solide dont tous les points hors de l'axe décrivent des cercles centrés sur (Δ), dans des plans perpendiculaires à (Δ). Pendant une même durée, ils balaient tous le même angle : ils ont la même θ' et la même accélération angulaire. Les points de l'axe, eux, restent immobiles.

::: figure A et B appartiennent au même disque ; B, deux fois plus loin de l'axe que A, a une vitesse deux fois plus grande
<svg viewBox="0 0 300 250"><title>Disque en rotation : points A et B sur un meme rayon, vitesses perpendiculaires au rayon, celle de B deux fois plus longue</title><circle cx="150" cy="135" r="110" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="150" y1="135" x2="150" y2="35" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="150" y1="85" x2="124" y2="85" stroke="#0f6e56" stroke-width="2.4"/><polygon points="115,85 124,81 124,89" fill="#0f6e56"/><line x1="150" y1="35" x2="89" y2="35" stroke="#0f6e56" stroke-width="2.4"/><polygon points="80,35 89,31 89,39" fill="#0f6e56"/><circle cx="150" cy="135" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="85" r="4.5" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><circle cx="150" cy="35" r="4.5" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><text x="163" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="163" y="89" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="163" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="108" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v_A</text><text x="74" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v_B</text><polyline points="112.4,148.7 113.3,150.8 114.3,153 115.4,155 116.6,157 117.9,158.9 119.4,160.7 120.9,162.4 122.6,164.1 124.3,165.6 126.1,167.1 128,168.4 130,169.6 132,170.7 134.2,171.7 136.3,172.6 138.5,173.3 140.8,173.9 143.1,174.4 145.4,174.7 147.7,174.9 150,175 152.3,174.9 154.6,174.7 156.9,174.4 159.2,173.9 161.5,173.3 163.7,172.6 165.8,171.7 168,170.7 170,169.6" fill="none" stroke="#1d4ed8" stroke-width="2"/><line x1="163.7" y1="172.6" x2="161.8" y2="173.4" stroke="#1d4ed8" stroke-width="2"/><polygon points="170,169.6 163.5,177.1 160.2,169.8" fill="#1d4ed8"/><text x="130.8" y="187.6" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ'</text></svg>
:::

::: exemple Les deux chevaux

1. Un quart de tour vaut 2π/4 = π/2 rad, pour les deux chevaux, car ils sont liés au même plateau.
2. L'allure est constante, donc θ' = Δθ/Δt = (π/2)/3,0 = 0,524 rad/s, commune aux deux.
3. Chaque cheval a sa vitesse linéaire v = R θ' : 2,0 × 0,524 = 1,05 m/s et 3,0 × 0,524 = 1,57 m/s.
4. Vérification : le rapport des vitesses, 1,5, est bien celui des rayons.

:::

::: piege
**Erreur : donner la même vitesse linéaire à tous les points d'un solide qui tourne.** L'erreur tente parce que tout tourne « ensemble ». Ensemble veut dire même angle, donc même θ' ; la vitesse v = R θ' croît avec la distance à l'axe.
:::

::: propriete
**Passer des tours aux radians** — n tours correspondent à Δθ = 2π n radians ; une rotation de N tours par seconde a pour vitesse angulaire θ' = 2π N. Une vitesse donnée en tours par minute se divise d'abord par 60. Cas limite : sur l'axe, R = 0, donc v = 0.
:::

::: verifie À toi : la poulie
Une poulie tourne à 120 tours par minute. Quelle est sa vitesse angulaire, et quel angle balaie-t-elle en 3,0 s ?

---

120 tours par minute font 2,0 tours par seconde, donc θ' = 2π × 2,0 = 4π ≈ 12,6 rad/s. En 3,0 s : Δθ = 12,6 × 3,0 ≈ 37,7 rad, soit 6 tours.
:::

::: retenir
Tous les points d'un solide en rotation ont la même θ' ; chacun a sa vitesse v = R θ', avec θ en radians.
:::

## 🎢 L'accélération d'un point du solide

Le manège démarre : à un instant, le cheval extérieur (R = 3,0 m) voit la vitesse angulaire du plateau valoir 0,40 rad/s et augmenter de 0,30 rad/s chaque seconde.
Que vaut son accélération, et vers où pointe-t-elle ?

::: definition
**Accélération angulaire** — θ'' = dθ'/dt = d²θ/dt², en rad/s². Dans le repère de Frenet (M, T⃗, N⃗), où T⃗ est tangent au cercle dans le sens du mouvement et N⃗ dirigé vers le centre, le mouvement se faisant ici dans le sens positif :

$$ a⃗ = R θ'' T⃗ + R θ'² N⃗ $$
:::

La composante tangentielle vient de v = R θ' dérivée : a_t = R θ''. La composante normale vient de a_n = v²/R = R θ'².

::: figure a⃗ est la somme de la composante tangentielle a_t T⃗ et de la composante normale a_n N⃗ dirigée vers O
<svg viewBox="0 0 300 220"><title>Point M sur un arc de cercle : acceleration tangentielle, acceleration normale vers O et leur somme</title><polyline points="262.8,149 259.6,141.2 256,133.7 251.8,126.4 247.1,119.5 241.9,112.9 236.3,106.6 230.3,100.8 223.9,95.4 217.1,90.5 210,86.1 202.6,82.1 195,78.7 187.1,75.9 179,73.6 170.8,71.8 162.5,70.7 154.2,70.1 145.8,70.1 137.5,70.7 129.2,71.8 121,73.6 112.9,75.9 105,78.7 97.4,82.1 90,86.1 82.9,90.5 76.1,95.4 69.7,100.8 63.7,106.6 58.1,112.9" fill="none" stroke="#94a3b8" stroke-width="1.6"/><line x1="150" y1="190" x2="210" y2="86.1" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="132.1" y1="41.1" x2="108.1" y2="82.6" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="186" y1="127.6" x2="108.1" y2="82.6" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="210" y1="86.1" x2="139.9" y2="45.6" stroke="#c2410c" stroke-width="2.4"/><polygon points="132.1,41.1 141.9,42.1 137.9,49" fill="#c2410c"/><line x1="210" y1="86.1" x2="190.5" y2="119.9" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="186,127.6 187,117.9 194,121.9" fill="#1d4ed8"/><line x1="210" y1="86.1" x2="117.1" y2="82.9" stroke="#0f172a" stroke-width="2.4"/><polygon points="108.1,82.6 117.2,79 116.9,86.9" fill="#0f172a"/><circle cx="150" cy="190" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="210" cy="86.1" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="2"/><text x="150" y="206" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="223" y="82.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="130.1" y="33.1" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_t</text><text x="200" y="135.6" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a_n</text><text x="98.1" y="88.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text></svg>
:::

Sur la figure, a⃗ penche à l'intérieur du cercle : l'angle β qu'elle fait avec N⃗ vérifie tan β = |a_t|/a_n = |θ''|/θ'², où le rayon a disparu.

::: exemple Le cheval extérieur au démarrage

1. Composante tangentielle : a_t = R θ'' = 3,0 × 0,30 = 0,90 m/s², car la vitesse augmente.
2. Composante normale : a_n = R θ'² = 3,0 × 0,40² = 0,48 m/s², car la direction de v⃗ change.
3. Les deux composantes sont perpendiculaires : a = √(0,90² + 0,48²) = 1,02 m/s².
4. Direction : tan β = 0,90/0,48 = 1,875, soit β ≈ 62° avec la direction du centre.

:::

::: piege
**Erreur : écrire la composante normale R θ'' au lieu de R θ'².** L'erreur tente parce que les deux symboles se ressemblent et que les deux produits sont en m/s² : l'unité ne t'alerte pas. Teste une rotation à vitesse constante : R θ'' y est nulle, alors que la direction de v⃗ change. C'est donc R θ'², avec θ' au carré, qui est normale.
:::

::: propriete
**Les deux composantes** — a_t = R θ'' change la valeur de la vitesse ; a_n = R θ'² change sa direction. La valeur est a = √(a_t² + a_n²), jamais a_t + a_n. Cas limite : à un démarrage, θ' = 0, donc a⃗ est purement tangentielle.
:::

::: verifie À toi : la roue
Un point à 0,20 m de l'axe d'une roue a, à un instant, θ' = 5,0 rad/s et θ'' = 0. Que vaut a⃗ ?

---

a_t = R θ'' = 0 et a_n = R θ'² = 0,20 × 25 = 5,0 m/s² : a⃗ = 5,0 N⃗, dirigée vers l'axe.
:::

::: retenir
a⃗ = R θ'' T⃗ + R θ'² N⃗ : la tangente porte θ'', la normale porte θ'².
:::

## 🔁 Le mouvement de rotation uniforme

Une meule tourne sans à-coups à 300 tours par minute. Un grain collé à 15 cm de l'axe ne change jamais de vitesse.
Son accélération est-elle pour autant nulle ?

::: definition
**Rotation uniforme** — La vitesse angulaire θ' est constante, donc θ'' = 0. La loi horaire est

$$ θ = θ' t + θ₀ $$

où θ₀ est l'abscisse angulaire à t = 0. La **fréquence** N est le nombre de tours par seconde (en hertz) et la **période** T = 1/N la durée d'un tour.
:::

::: exemple Le grain de la meule

1. 300 tours par minute font N = 5,0 Hz, donc T = 1/5,0 = 0,20 s et θ' = 2π N = 31,4 rad/s.
2. θ'' = 0 entraîne a_t = 0 : la valeur de la vitesse ne change pas.
3. La direction de v⃗ change sans cesse : a_n = R θ'² = 0,15 × 31,4² ≈ 148 m/s².
4. Vérification : l'accélération vaut environ 15 fois g, ce qui explique que les grains mal collés soient éjectés.

:::

::: piege
**Erreur : conclure a⃗ = 0⃗ parce que la vitesse angulaire est constante.** L'erreur tente à cause du mouvement rectiligne uniforme, où a⃗ est bien nulle. Sur un cercle, v⃗ tourne : a⃗ = R θ'² N⃗ n'est pas nulle.
:::

::: propriete
**Caractériser la rotation uniforme** — θ'' = 0, θ' constante, θ = θ' t + θ₀, et pour chaque point a⃗ = R θ'² N⃗ : centripète, de valeur constante, mais de direction variable. Cas limite : un point de l'axe a une accélération nulle.
:::

::: verifie À toi : le ventilateur
La loi horaire d'une pale est θ = 50 t + 1,0 (rad, s). Donne θ', la période et le nombre de tours faits en 10 s.

---

θ' = 50 rad/s, T = 2π/50 ≈ 0,126 s. En 10 s, Δθ = 500 rad, soit 500/(2π) ≈ 80 tours.
:::

::: retenir
Rotation uniforme : θ = θ' t + θ₀, T = 1/N = 2π/θ', accélération centripète R θ'² (non nulle).
:::

## 📈 Le mouvement uniformément varié

Un volant tourne à 12 rad/s dans le sens négatif. Un moteur lui donne alors une accélération angulaire constante de +3,0 rad/s².
S'arrête-t-il, et que fait-il ensuite ?

::: definition
**Rotation uniformément variée** — θ'' est constante. Deux intégrations donnent, avec θ'₀ et θ₀ les valeurs à t = 0 :

$$ θ' = θ'' t + θ'₀ $$

$$ θ = ½ θ'' t² + θ'₀ t + θ₀ $$
:::

En éliminant t entre deux instants, comme pour le mouvement rectiligne, on obtient la relation des carrés :

$$ θ'₂² − θ'₁² = 2 θ'' (θ₂ − θ₁) $$

Démonstration : θ'₂² − θ'₁² = (θ'₂ − θ'₁)(θ'₂ + θ'₁). Or θ'₂ − θ'₁ = θ'' Δt et θ₂ − θ₁ = Δt (θ'₁ + θ'₂)/2, ce qui donne le résultat.

::: figure Le volant ralentit jusqu'à l'arrêt à t = 4 s puis repart dans l'autre sens ; l'aire entre la droite et l'axe mesure l'angle balayé
<svg viewBox="0 0 340 210"><title>Droite de la vitesse angulaire de -12 rad/s a 6 rad/s en 6 s, nulle a 4 s</title><line x1="50" y1="110" x2="311" y2="110" stroke="#0f172a" stroke-width="2.4"/><polygon points="320,110 311,114 311,106" fill="#0f172a"/><line x1="50" y1="200" x2="50" y2="23" stroke="#0f172a" stroke-width="2.4"/><polygon points="50,14 54,23 46,23" fill="#0f172a"/><text x="318" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="60" y="16" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ' (rad/s)</text><line x1="130" y1="107" x2="130" y2="113" stroke="#0f172a" stroke-width="2"/><text x="130" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="210" y1="107" x2="210" y2="113" stroke="#0f172a" stroke-width="2"/><text x="210" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="290" y1="107" x2="290" y2="113" stroke="#0f172a" stroke-width="2"/><text x="290" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="47" y1="182" x2="53" y2="182" stroke="#0f172a" stroke-width="2"/><text x="33" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−12</text><line x1="47" y1="74" x2="53" y2="74" stroke="#0f172a" stroke-width="2"/><text x="33" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><polygon points="50,110 50,182 210,110" fill="#c2410c" opacity="0.14"/><polygon points="210,110 290,74 290,110" fill="#0f6e56" opacity="0.18"/><line x1="50" y1="182" x2="290" y2="74" stroke="#0f6e56" stroke-width="2.6"/><circle cx="210" cy="110" r="4.5" fill="#c2410c" stroke="#c2410c" stroke-width="2"/><text x="110" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">retardé</text><text x="262" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">accéléré</text></svg>
:::

Sur la figure, la droite a pour pente θ''. L'aire sous l'axe compte négativement dans θ₂ − θ₁, l'aire au-dessus positivement.

::: exemple Le volant à contresens

1. θ' = 3,0 t − 12 : la vitesse s'annule à t = 4,0 s, date du **rebroussement**.
2. Avant 4,0 s, θ' < 0 et θ'' > 0 : θ' θ'' < 0, le mouvement est retardé.
3. Après, θ' et θ'' sont positifs : θ' θ'' > 0, le mouvement est accéléré.
4. Angle balayé jusqu'à l'arrêt : 0² − (−12)² = 2 × 3,0 × Δθ, donc Δθ = −24 rad, comme l'aire orange (4,0 × 12/2).

:::

::: piege
**Erreur : déclarer le mouvement retardé parce que θ'' est négative.** L'erreur tente par le mot « négatif ». Seul le signe du produit θ' θ'' décide : deux grandeurs négatives donnent un mouvement accéléré. Autre faute : écrire la relation sans les carrés.
:::

::: propriete
**Critère** — θ'' constante et θ' θ'' > 0 : mouvement uniformément accéléré ; θ' θ'' < 0 : uniformément retardé. Cas limite : à l'instant où θ' = 0, le produit est nul et le mobile peut rebrousser chemin ; l'angle net θ₂ − θ₁ diffère alors de l'angle total balayé.
:::

::: verifie À toi : le plateau
Un plateau part du repos avec θ'' = 2,0 rad/s². Quelle vitesse angulaire atteint-il après avoir tourné de 25 rad ?

---

θ'² − 0 = 2 × 2,0 × 25 = 100, donc θ' = 10 rad/s (le sens de rotation est pris positif).
:::

::: retenir
θ'' constante : θ' = θ'' t + θ'₀, θ = ½ θ'' t² + θ'₀ t + θ₀, θ'₂² − θ'₁² = 2 θ'' (θ₂ − θ₁) ; accéléré si θ' θ'' > 0.
:::

## 🌀 La deuxième loi de Newton en mouvement circulaire

Sur une tige horizontale qui tourne autour d'un axe vertical, un corps de 0,20 kg coulisse sans frottement, retenu par un ressort (k = 80 N/m, longueur à vide ℓ₀ = 30 cm).
La tige tournant à 10 rad/s, quelle longueur prend le ressort ?

::: definition
**Projection sur la normale** — Pour un point en mouvement circulaire uniforme, ΣF⃗ = m a⃗ avec a⃗ = R θ'² N⃗. La somme des forces est donc dirigée vers le centre du cercle :

$$ ΣF_N = m R θ'² $$

R est le rayon réellement décrit par le point.
:::

::: figure La seule force horizontale sur A est la tension F⃗ du ressort, dirigée vers l'axe ; le rayon du cercle est la longueur ℓ du ressort tendu
<svg viewBox="0 0 320 170"><title>Tige horizontale tournant autour d'un axe vertical, ressort entre l'axe et le corps A, tension dirigee vers l'axe</title><line x1="40" y1="20" x2="40" y2="150" stroke="#0f172a" stroke-width="2" stroke-dasharray="6 4"/><line x1="40" y1="90" x2="300" y2="90" stroke="#94a3b8" stroke-width="4"/><polyline points="40,90 48,90 55.2,82 69.6,98 84,82 98.4,98 112.8,82 127.2,98 141.6,82 156,98 170.4,82 184.8,98 192,90 200,90" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="200" y="76" width="28" height="28" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="214" y1="90" x2="159" y2="90" stroke="#c2410c" stroke-width="2.4"/><polygon points="150,90 159,86 159,94" fill="#c2410c"/><text x="168" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><polyline points="25,29.5 24.4,31.5 24.1,33.5 24,35.6 24.2,37.6 24.7,39.6 25.4,41.5 26.3,43.3 27.5,45 28.9,46.5 30.4,47.8 32.2,48.9 34,49.8 35.9,50.5 38,50.9 40,51 42,50.9 44.1,50.5 46,49.8 47.8,48.9 49.6,47.8 51.1,46.5 52.5,45 53.7,43.3 54.6,41.5 55.3,39.6 55.8,37.6 56,35.6 55.9,33.5 55.6,31.5 55,29.5" fill="none" stroke="#1d4ed8" stroke-width="2"/><line x1="56" y1="35.6" x2="56.4" y2="38.4" stroke="#1d4ed8" stroke-width="2"/><polygon points="55,29.5 60.4,37.8 52.5,39" fill="#1d4ed8"/><text x="72" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ'</text><text x="26" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="214" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="40" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(Δ)</text><line x1="40" y1="130" x2="214" y2="130" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="127" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text></svg>
:::

::: exemple Le ressort sur la tige

1. Système A, référentiel terrestre. Forces : poids, réaction de la tige (ils se compensent verticalement) et tension F⃗, de valeur F = k (ℓ − ℓ₀).
2. Le rayon du cercle est R = ℓ. Projection sur N⃗ : k (ℓ − ℓ₀) = m ℓ θ'².
3. On isole ℓ : ℓ = k ℓ₀/(k − m θ'²) = 80 × 0,30/(80 − 20) = 0,40 m.
4. Vérification : allongement 10 cm, F = 8,0 N, et m ℓ θ'² = 0,20 × 0,40 × 100 = 8,0 N.
:::

::: exemple Deux billes en file sur une table horizontale sans frottement (O, A, B alignés ; fils OA et AB ; θ' = 6,0 rad/s)

1. A (0,10 kg) est à 0,30 m de l'axe et B (0,20 kg) à 0,50 m : chacune a son propre rayon, mesuré depuis O.
2. Bille B : seul le fil AB la tire, vers O. F₂ = m_B × OB × θ'² = 0,20 × 0,50 × 36 = 3,6 N.
3. Bille A : le fil OA la tire vers O, le fil AB vers l'extérieur. F₁ − F₂ = m_A × OA × θ'² = 0,10 × 0,30 × 36 = 1,08 N.
4. Donc F₁ = 3,6 + 1,08 ≈ 4,7 N : le fil intérieur est le plus tendu. Avec des ressorts, on écrit les deux mêmes équations, chaque tension valant k (ℓ − ℓ₀).

:::

Même méthode pour le **pendule conique** : une bille au bout d'un fil de longueur L décrit un cercle horizontal, le fil faisant l'angle α avec la verticale.

::: figure La bille B décrit un cercle horizontal de centre H et de rayon L sin α ; la somme du poids P⃗ et de la tension F⃗ est dirigée de B vers H
<svg viewBox="0 0 300 235"><title>Pendule conique : bille B au bout du fil SB, cercle horizontal de centre H, poids P vertical et tension F dirigee de B vers S</title><line x1="110" y1="8" x2="110" y2="205" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="6 4"/><ellipse cx="110" cy="167.2" rx="85" ry="13" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="110" y1="20" x2="195" y2="167.2" stroke="#0f172a" stroke-width="1.6"/><polyline points="110.0,56.0 111.3,56.0 112.5,55.9 113.8,55.8 115.0,55.6 116.3,55.5 117.5,55.2 118.7,54.9 119.9,54.6 121.1,54.2 122.3,53.8 123.5,53.4 124.6,52.9 125.8,52.4 126.9,51.8 128.0,51.2" fill="none" stroke="#0f6e56" stroke-width="2"/><line x1="195" y1="167.2" x2="173.5" y2="130" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="169,122.2 177,128 170,132" fill="#1d4ed8"/><line x1="195" y1="167.2" x2="195" y2="203.2" stroke="#c2410c" stroke-width="2.4"/><polygon points="195,212.2 191,203.2 199,203.2" fill="#c2410c"/><circle cx="195" cy="167.2" r="6" fill="#0f172a"/><text x="98" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="122" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="155" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="190" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="210" y="208" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="212" y="171" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="98" y="171" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text></svg>
:::

::: exemple Pendule conique de longueur 0,60 m, α = 30°

1. Deux forces : le poids P⃗ (vertical) et la tension F⃗ du fil, dirigée de B vers S.
2. Verticale : F cos α = m g, car l'accélération est horizontale.
3. Normale (de B vers H) : F sin α = m R θ'², avec R = L sin α.
4. On remplace : F = m L θ'², puis cos α = g/(L θ'²), soit θ' = √(g/(L cos α)) = √(9,8/(0,60 × 0,866)) = 4,34 rad/s.

:::

::: piege
**Erreur : ajouter une force « centrifuge » qui équilibrerait la tension.** L'erreur tente parce que, sur un manège, on se sent tiré dehors. Dans le référentiel terrestre, aucun corps n'exerce cette force : la tension n'est compensée par rien, elle crée l'accélération.
:::

::: propriete
**Méthode** — Système, bilan des forces réelles, projection sur la verticale (accélération nulle) puis sur N⃗ (ΣF_N = m R θ'²), avec le bon rayon. Cas limite du ressort : si m θ'² approche k, la longueur calculée devient immense ; le modèle n'est plus valable.
:::

::: verifie À toi : la bille sur la table
Sur une table horizontale sans frottement, une bille de 0,10 kg tourne à 6,0 rad/s au bout d'un fil de 0,50 m. Quelle est la tension ?

---

Poids et réaction se compensent ; F = m R θ'² = 0,10 × 0,50 × 36 = 1,8 N.
:::

::: retenir
En rotation uniforme, ΣF⃗ = m R θ'² N⃗ : on projette des forces réelles, avec le rayon réellement décrit.
:::

## 🔩 Moment d'une force et moment d'inertie

Pour lancer un tourniquet, on pousse sur son bord. Pousser vers l'axe ne le fait pas bouger ; et le même tourniquet chargé d'enfants au bord démarre plus mollement.
Qu'est-ce qui fait tourner, et qu'est-ce qui résiste ?

::: definition
**Moment et moment d'inertie** — Le **moment** ℳ(F⃗) d'une force par rapport à (Δ) mesure son effet de rotation ; pour une force située dans un plan perpendiculaire à (Δ), |ℳ| = F × d, où d est la distance de l'axe à la droite d'action. Le signe est + si la force tend à faire tourner dans le sens positif. Le **moment d'inertie** d'un solide est la somme, sur ses points matériels :

$$ J = Σ m_i r_i² $$

J s'exprime en kg·m².
:::

::: figure F⃗₁, tangente au bord, a pour bras de levier r ; la droite d'action de F⃗₂ passe par l'axe, son moment est nul
<svg viewBox="0 0 330 210"><title>Disque d'axe O : force F1 tangente au bord, force F2 dirigee vers l'axe</title><circle cx="150" cy="110" r="80" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="150" y1="110" x2="150" y2="30" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="150" y1="30" x2="221" y2="30" stroke="#0f6e56" stroke-width="2.4"/><polygon points="230,30 221,34 221,26" fill="#0f6e56"/><line x1="230" y1="110" x2="189" y2="110" stroke="#c2410c" stroke-width="2.4"/><polygon points="180,110 189,106 189,114" fill="#c2410c"/><circle cx="150" cy="110" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="30" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="230" cy="110" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="138" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="222" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₁</text><text x="208" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><text x="140" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text></svg>
:::

D'où vient J ? Pour un seul point matériel de masse m à la distance R, la composante tangentielle F_t = m R θ'' a pour moment F_t R = m R² θ'' (la composante normale coupe l'axe). On additionne ces égalités sur tous les points.

| Solide homogène, axe de symétrie      | J              |
| ------------------------------------- | -------------- |
| Jante circulaire, rayon R             | m R²           |
| Disque ou cylindre plein, rayon R     | ½ m R²         |
| Sphère pleine, rayon R                | (2/5) m R²     |
| Barreau de longueur l, axe au milieu  | (1/12) m l²    |

::: exemple Une tige de masse négligeable avec deux masselottes de 0,20 kg à 0,25 m de l'axe

1. Chaque masselotte est un point matériel : m r² = 0,20 × 0,25² = 0,0125 kg·m².
2. Les moments d'inertie s'ajoutent : J = 2 × 0,0125 = 0,025 kg·m².
3. À 0,50 m, J serait quatre fois plus grand, car r est au carré.

:::

::: piege
**Erreur : écrire J = m R² pour n'importe quel solide.** L'erreur tente parce que c'est la formule du point. Elle ne vaut que si toute la masse est à la distance R (jante) ; un disque plein a la moitié, car une partie de sa masse est près de l'axe.
:::

::: propriete
**Règles** — J dépend de la masse **et** de sa répartition autour de l'axe ; les moments d'inertie de parties solidaires s'ajoutent. Une force dont la droite d'action coupe l'axe, ou lui est parallèle, a un moment nul.
:::

::: verifie À toi : le volant
Une jante de 3,0 kg et de rayon 0,40 m est mise en rotation par une force tangente de 15 N. Calcule J et le moment de la force.

---

J = m R² = 3,0 × 0,16 = 0,48 kg·m². ℳ = F R = 15 × 0,40 = 6,0 N·m.
:::

::: retenir
ℳ = F × bras de levier ; J = Σ m r², et sa valeur dépend de la forme.
:::

## ⚙️ La relation fondamentale de la dynamique de rotation

Une meule de moment d'inertie 0,050 kg·m² tourne à 40 rad/s. On coupe le moteur : elle s'arrête après 8 tours.
Quel est le moment des frottements, supposé constant ?

::: definition
**Relation fondamentale** — Pour un solide mobile autour d'un axe fixe (Δ) passant par son centre d'inertie, la somme algébrique des moments des forces extérieures est :

$$ Σℳ = J θ'' $$

Les forces intérieures ne comptent pas. Le poids et la réaction de l'axe ont un moment nul.
:::

::: exemple La meule débrayée

1. Sens positif : celui de la rotation. Seul le couple de frottement, de moment ℳf, a un moment non nul.
2. Σℳ = J θ'' donne ℳf = J θ'' : θ'' est constante, le mouvement est uniformément varié.
3. 8 tours font Δθ = 16π rad ; 0 − 40² = 2 θ'' × 16π, d'où θ'' = −15,9 rad/s².
4. ℳf = 0,050 × (−15,9) = −0,80 N·m : négatif, car il s'oppose à la rotation.

:::

::: piege
**Erreur : croire qu'il faut un moment résultant pour entretenir une rotation uniforme.** L'erreur tente parce qu'on doit laisser le moteur allumé. Le moteur ne fait que compenser les frottements : θ' constante signifie θ'' = 0, donc Σℳ = 0.
:::

::: propriete
**Ce que dit la relation** — Σℳ fixe θ'', pas θ'. Σℳ = 0 : rotation uniforme ou repos ; Σℳ constant non nul : rotation uniformément variée. Cas limite : au démarrage (θ' = 0), θ'' peut déjà être grande.
:::

::: verifie À toi : le moteur
Un moteur de moment 2,0 N·m entraîne un cylindre (J = 0,40 kg·m²) sans frottement, à partir du repos. Quelle est θ' après 3,0 s ?

---

θ'' = 2,0/0,40 = 5,0 rad/s², donc θ' = 5,0 × 3,0 = 15 rad/s.
:::

::: retenir
Σℳ = J θ'' ; un couple de frottement a un moment négatif si le sens positif est celui de la rotation.
:::

## 🪢 Poulie, fil et solides suspendus

Un solide S de 0,50 kg pend à un fil enroulé sur une poulie assimilée à un disque de 2,0 kg et de rayon 10 cm. On lâche.
Tombe-t-il avec l'accélération g ?

::: definition
**Liaison par un fil** — Un fil inextensible qui ne glisse pas sur la gorge de rayon r impose à un solide suspendu la vitesse et l'accélération d'un point de la gorge :

$$ x = r θ $$

$$ a = r θ'' $$
:::

::: figure Le fil tire S vers le haut avec la tension F⃗, plus petite que le poids P⃗ quand S accélère vers le bas ; le sens + est celui de la descente
<svg viewBox="0 0 300 215"><title>Poulie d'axe O avec un fil portant le solide S : poids P vers le bas, tension F vers le haut, sens positif celui de la descente</title><circle cx="130" cy="60" r="40" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="130" cy="60" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><line x1="170" y1="60" x2="170" y2="140" stroke="#0f172a" stroke-width="1.8"/><rect x="152" y="140" width="36" height="30" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="170" y1="155" x2="170" y2="196" stroke="#c2410c" stroke-width="2.4"/><polygon points="170,205 166,196 174,196" fill="#c2410c"/><line x1="170" y1="140" x2="170" y2="109" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="170,100 174,109 166,109" fill="#1d4ed8"/><polyline points="96.6,20.2 98.3,18.7 100.2,17.4 102.1,16.1 104,15 106,13.9 108,12.9 110.1,12 112.2,11.1 114.4,10.4 116.5,9.8 118.7,9.2 121,8.8 123.2,8.4 125.5,8.2 127.7,8 130,8 132.3,8 134.5,8.2 136.8,8.4 139,8.8 141.3,9.2 143.5,9.8 145.6,10.4 147.8,11.1 149.9,12 152,12.9 154,13.9 156,15 157.9,16.1 159.8,17.4" fill="none" stroke="#0f6e56" stroke-width="2"/><line x1="154" y1="13.9" x2="152.1" y2="12.7" stroke="#0f6e56" stroke-width="2"/><polygon points="159.8,17.4 150.1,16.2 154.2,9.3" fill="#0f6e56"/><text x="96" y="14" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="192" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="184" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="142" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="118" y="65" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: exemple La poulie et le solide

1. Pour S : m g − F = m a (axe vers le bas).
2. Pour la poulie, la tension du fil, de valeur F, a le moment F r : F r = J θ'' = J a/r, soit F = J a/r².
3. On additionne : m g = (m + J/r²) a. Ici J = ½ × 2,0 × 0,10² = 0,010 kg·m², donc J/r² = 1,0 kg.
4. a = 0,50 × 9,8/(0,50 + 1,0) = 3,27 m/s², θ'' = a/r = 32,7 rad/s².
5. Vérification : F = J a/r² = 3,27 N, plus petite que le poids 4,9 N.

:::

::: exemple Deux solides, un à chaque brin (m₁ = 0,30 kg, m₂ = 0,50 kg, J = 5,0×10⁻³ kg·m², r = 0,10 m)

1. Sens + commun : S₂ descend, S₁ monte. Les deux ont la même accélération a = r θ''.
2. S₂ : m₂ g − F₂ = m₂ a. S₁ : F₁ − m₁ g = m₁ a.
3. Poulie : les deux tensions la font tourner en sens contraires, donc F₂ r − F₁ r = J θ'' = J a/r.
4. On divise la ligne 3 par r et on additionne : (m₂ − m₁) g = (m₁ + m₂ + J/r²) a, soit a = 0,20 × 9,8/(0,80 + 0,50) = 1,51 m/s².
5. Vérification : F₂ = 0,50 × (9,8 − 1,51) = 4,15 N et F₁ = 0,30 × (9,8 + 1,51) = 3,39 N. Elles diffèrent : c'est cet écart qui accélère la poulie.

Si la poulie a deux gorges de rayons R₁ et R₂, θ'' reste commune, mais chaque solide a sa propre accélération, a₁ = R₁ θ'' et a₂ = R₂ θ'', et chaque tension son propre bras de levier. Le sens de rotation au départ est celui du plus grand des moments m₁ g R₁ et m₂ g R₂.
:::

::: piege
**Erreur : prendre la tension du fil égale au poids suspendu.** L'erreur tente parce que c'est vrai au repos. Ici S accélère : m g − F = m a, donc F < m g à la descente.
:::

::: methode
**Système poulie et solides** — Choisir un sens positif commun ; écrire ΣF⃗ = m a⃗ pour chaque solide suspendu et Σℳ = J θ'' pour la poulie ; lier les accélérations par a = r θ'' ; résoudre.
Pour mesurer J : on relève θ et t à partir du repos. Comme θ = ½ θ'' t², le graphe θ = f(t²) est une droite de pente θ''/2 ; puis J = (m g − m r θ'') r/θ''.
:::

::: verifie À toi : poulie de masse négligeable
Même montage avec J = 0. Que valent a et F ?

---

F = J a/r² = 0, donc a = g et le solide est en chute libre : la tension n'est nulle que parce que la poulie n'oppose aucune inertie.
:::

::: retenir
Une équation par solide, une équation de moments pour la poulie, et a = r θ'' pour les lier.
:::

---

> ⚔️ Passe le quiz, puis les missions : rotation, moments et poulies sont à toi.
