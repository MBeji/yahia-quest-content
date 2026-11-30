# 🎯 Mouvement d'un projectile — la parabole née de la pesanteur

> 💡 «Une fois lancé, un projectile n'a plus qu'un seul maître : son poids. Tout le reste de son vol s'en déduit.»

Le chapitre précédent a mesuré l'énergie d'un solide en mouvement ; celui-ci prédit sa trajectoire. Huit notions suffisent : l'accélération d'un projectile, les équations horaires d'un lancer oblique, l'équation de la trajectoire, le sommet et la flèche, la portée et la durée du vol, le tir horizontal et le lancer depuis une hauteur, la chute libre verticale, puis la lecture des graphes de vitesse. Tu auras besoin de la deuxième loi de Newton, des projections sur des axes et de g = 9,8 m/s². L'air est toujours négligé.

## 🧲 Le projectile : un seul poids, une seule accélération

Les gouttes d'un jet d'eau, un caillou éjecté par le pneu d'un camion, une fléchette sortie du pistolet : plus rien ne les pousse une fois lancés, et pourtant ils continuent leur route en courbe.
Quelle force agit sur eux pendant le vol, et quelle est leur accélération ?

::: definition
**Projectile, chute libre** — Un projectile est un solide lancé, dont on étudie le centre d'inertie G. Il est en **chute libre** quand son poids P⃗ est la seule force qui s'exerce sur lui (l'action de l'air est négligée). Dans le référentiel terrestre, supposé galiléen, la deuxième loi de Newton donne alors :

$$ P⃗ = m a⃗ ⟹ a⃗ = g⃗ $$

Le vecteur accélération est le champ de pesanteur g⃗ : vertical, dirigé vers le bas, de valeur g = 9,8 m/s² (champ supposé uniforme).
:::

::: figure Trois positions du projectile : en chacune, le poids P est la seule force, vertical et dirigé vers le bas
<svg viewBox="0 0 340 170"><title>Trois positions d'un projectile sur sa trajectoire : à chacune, la seule force est le poids P, vertical vers le bas</title><line x1="20" y1="140" x2="320" y2="140" stroke="#94a3b8" stroke-width="1.2"/><polyline points="40,140 44.4,136.7 48.8,133.6 53.2,130.6 57.6,127.7 62,124.8 66.4,122.1 70.9,119.6 75.3,117.1 79.7,114.7 84.1,112.4 88.5,110.3 92.9,108.3 97.3,106.3 101.7,104.5 106.1,102.8 110.5,101.2 114.9,99.7 119.3,98.3 123.8,97.1 128.2,95.9 132.6,94.9 137,93.9 141.4,93.1 145.8,92.4 150.2,91.8 154.6,91.3 159,90.9 163.4,90.6 167.8,90.5 172.2,90.4 176.7,90.5 181.1,90.6 185.5,90.9 189.9,91.3 194.3,91.8 198.7,92.4 203.1,93.1 207.5,93.9 211.9,94.9 216.3,95.9 220.7,97.1 225.1,98.3 229.6,99.7 234,101.2 238.4,102.8 242.8,104.5 247.2,106.3 251.6,108.3 256,110.3 260.4,112.4 264.8,114.7 269.2,117.1 273.6,119.6 278,122.1 282.4,124.8 286.9,127.7 291.3,130.6 295.7,133.6 300.1,136.7 304.5,140" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="72.4" y1="118.7" x2="72.4" y2="142.7" stroke="#c2410c" stroke-width="2.4"/><polygon points="72.4,150.7 69.2,142.7 75.6,142.7" fill="#c2410c"/><circle cx="72.4" cy="118.7" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="82.4" y="148.7" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="172.3" y1="90.4" x2="172.3" y2="114.4" stroke="#c2410c" stroke-width="2.4"/><polygon points="172.3,122.4 169.1,114.4 175.5,114.4" fill="#c2410c"/><circle cx="172.3" cy="90.4" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="182.3" y="120.4" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="272.2" y1="118.7" x2="272.2" y2="142.7" stroke="#c2410c" stroke-width="2.4"/><polygon points="272.2,150.7 269,142.7 275.4,142.7" fill="#c2410c"/><circle cx="272.2" cy="118.7" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="282.2" y="148.7" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Sur la figure, le poids P est dessiné identique en chaque point de la trajectoire : c'est lui seul qui agit en vol, et c'est pour cela que l'accélération ne change pas au cours du mouvement.

::: exemple Deux balles, une même accélération

Valeurs d'illustration : deux balles lancées par la même main, de masses m₁ = 0,50 kg et m₂ = 2,0 kg ; g = 9,8 N/kg.

1. Système : la balle, assimilée à son centre d'inertie, dans le référentiel terrestre supposé galiléen. Une fois la balle partie de la main, aucune force de contact ne s'exerce plus sur elle.
2. Bilan des forces : le poids P⃗ = m g⃗ seul, car l'air est négligé.
3. Deuxième loi de Newton : P⃗ = m a⃗, soit m g⃗ = m a⃗ ; la masse se simplifie et a⃗ = g⃗, soit 9,8 m/s² vers le bas.
4. Vérification balle par balle : P₁ = 0,50 × 9,8 = 4,9 N et a₁ = 4,9 / 0,50 = 9,8 m/s² ; P₂ = 2,0 × 9,8 = 19,6 N et a₂ = 19,6 / 2,0 = 9,8 m/s².
5. Conclusion : le poids de la balle lourde est quatre fois plus grand, mais sa masse aussi : les deux accélérations sont égales.

:::

::: piege
**Erreur : croire que la force du lancer continue d'agir en vol.** L'erreur tente parce que la balle avance, et qu'on associe « avancer » à « être poussé ». Mais la poussée de la main cesse au lâcher : en vol, la seule force est le poids, et l'accélération est g⃗, vers le bas, même quand la balle monte. Seule la vitesse garde la mémoire du lancer.
:::

::: propriete
**Accélération d'un projectile** — a⃗ = g⃗ à chaque instant : direction verticale, sens vers le bas, valeur g, quelles que soient la masse du projectile, sa vitesse et la forme de sa trajectoire.

Cas limite : au sommet de la trajectoire, où la vitesse peut être très petite, l'accélération vaut toujours g.
:::

::: verifie À toi : un galet et une bille
Un galet de 0,20 kg et une bille de 0,040 kg sont lancés dans le champ de pesanteur, l'air étant négligé. Quelle est l'accélération de chacun en vol ?

---

Pour chacun, le poids est la seule force : m g⃗ = m a⃗, donc a⃗ = g⃗, de valeur 9,8 m/s², vers le bas. La masse (0,20 kg ou 0,040 kg) se simplifie : les deux accélérations sont identiques.
:::

::: retenir
Un projectile en chute libre n'a que son poids pour force : a⃗ = g⃗, constante, verticale vers le bas, indépendante de la masse.
:::

## 📐 Les équations horaires d'un lancer oblique

Pour savoir où se trouve la balle à chaque instant, il faut des formules en fonction du temps. On lance la balle à t = 0 depuis un point O, avec une vitesse v⃗₀ qui fait un angle α avec l'horizontale.
Comment passer de a⃗ = g⃗ aux coordonnées x(t) et z(t) ?

::: definition
**Repère et conditions initiales** — On choisit un repère (O, x, z) : O est le point de lancement, l'axe z est vertical vers le haut, l'axe x est horizontal, et le plan (x, z) contient v⃗₀. À t = 0 :

$$ v_x(0) = v₀ cos α ; v_z(0) = v₀ sin α ; x(0) = 0 ; z(0) = 0 $$

L'accélération a⃗ = g⃗ se projette en a_x = 0 et a_z = −g (z vers le haut).
:::

::: figure Le vecteur vitesse initiale v₀ fait l'angle α avec l'axe horizontal x ; ses composantes sont v₀ cos α sur x et v₀ sin α sur z
<svg viewBox="0 0 340 205"><title>Vitesse initiale v₀ faisant l'angle α avec l'horizontale, dans le repère (O, x, z), avec ses composantes v₀ cos α sur x et v₀ sin α sur z</title><line x1="20" y1="170" x2="222" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="230,170 222,173.2 222,166.8" fill="#0f172a"/><line x1="60" y1="200" x2="60" y2="38" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,30 63.2,38 56.8,38" fill="#0f172a"/><text x="236" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="48" y="38" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><text x="48" y="186" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="164" y1="92" x2="164" y2="170" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="164" y1="92" x2="60" y2="92" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="170" x2="156" y2="170" stroke="#0f6e56" stroke-width="2.4"/><polygon points="164,170 156,173.4 156,166.6" fill="#0f6e56"/><line x1="60" y1="170" x2="60" y2="100" stroke="#0f6e56" stroke-width="2.4"/><polygon points="60,92 63.4,100 56.6,100" fill="#0f6e56"/><line x1="60" y1="170" x2="157.6" y2="96.8" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="164,92 159.6,99.5 155.6,94.1" fill="#1d4ed8"/><path d="M100 170 A40 40 0 0 0 92 146" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="110" y="162" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="170" y="84" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><text x="112" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ cos α</text><text x="54" y="135" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ sin α</text></svg>
:::

Sur la figure, v⃗₀ est la diagonale d'un rectangle dont les côtés sont ses composantes : v₀ cos α est la composante sur x et v₀ sin α la composante sur z, car α est mesuré depuis l'horizontale.

::: exemple Les équations horaires d'un lancer à 10 m/s

Valeurs d'illustration : v₀ = 10 m/s, avec cos α = 0,80 et sin α = 0,60 (α ≈ 37°) ; g = 9,8 m/s² ; le sol est horizontal et O est au sol.

1. Conditions initiales : v₀ cos α = 10 × 0,80 = 8,0 m/s et v₀ sin α = 10 × 0,60 = 6,0 m/s. Accélération : a_x = 0 et a_z = −9,8 m/s².
2. Vitesse : comme a = dv/dt, v_x est constante et égale à 8,0 m/s ; v_z = −9,8 t + C, et C est la valeur de v_z à t = 0, soit 6,0 : v_z = −9,8 t + 6,0.
3. Position : comme v = dOG/dt, x = 8,0 t (x(0) = 0) et z = −4,9 t² + 6,0 t (z(0) = 0), puisque la primitive de −9,8 t est −4,9 t².
4. À t = 0,40 s : v_x = 8,0 m/s ; v_z = −9,8 × 0,40 + 6,0 = 2,1 m/s ; x = 8,0 × 0,40 = 3,2 m ; z = −4,9 × 0,16 + 6,0 × 0,40 = 1,6 m.
5. Vérification : la valeur de la vitesse à cet instant est √(8,0² + 2,1²) = 8,3 m/s, plus petite que v₀ = 10 m/s : normal, la balle a pris de la hauteur et a ralenti.

:::

::: piege
**Erreur : inverser sinus et cosinus dans la projection de v⃗₀.** L'erreur tente parce qu'on retient « sin pour la hauteur » sans regarder d'où l'angle est mesuré. Ici α part de l'horizontale : la composante sur x est v₀ cos α, et celle sur z est v₀ sin α. Test rapide : pour α = 0° (tir horizontal), la vitesse doit être entièrement sur x, et cos 0° = 1.
:::

::: propriete
**Équations horaires d'un lancer oblique depuis O**

$$ x = (v₀ cos α) t ; z = −½ g t² + (v₀ sin α) t ; y = 0 $$

La vitesse a pour composantes v_x = v₀ cos α (constante) et v_z = −g t + v₀ sin α. Le mouvement reste dans le plan vertical qui contient v⃗₀, puisque aucune force ni vitesse initiale n'a de composante sur y.

Cas limites : α = 0° (tir horizontal) donne v_z(0) = 0 ; α = 90° (tir vertical) donne x = 0 à tout instant.
:::

::: verifie À toi : le même lancer à 0,80 s
Avec les mêmes données (v₀ = 10 m/s, cos α = 0,80, sin α = 0,60, g = 9,8 m/s²), que valent x, z et v_z à t = 0,80 s ?

---

On applique les équations horaires : x = 8,0 × 0,80 = 6,4 m (v_x reste constante), z = −4,9 × 0,64 + 6,0 × 0,80 = −3,1 + 4,8 = 1,7 m, et v_z = −9,8 × 0,80 + 6,0 = −1,8 m/s. Le signe négatif de v_z dit que la balle est déjà en train de redescendre.
:::

::: retenir
Lancer oblique depuis O : x = (v₀ cos α) t et z = −½ g t² + (v₀ sin α) t ; v_x est constante, v_z = −g t + v₀ sin α.
:::

## 🌈 L'équation de la trajectoire : une parabole

Les équations horaires disent à quel instant la balle passe quelque part. Une photographie à pose longue, elle, ne montre que la courbe parcourue, sans les dates.
Peut-on écrire cette courbe, c'est-à-dire z en fonction de x seulement ?

::: definition
**Équation cartésienne de la trajectoire** — C'est la relation entre z et x, obtenue en éliminant le temps t entre x(t) et z(t). Elle ne contient plus t : elle dit par où passe le projectile, pas à quelle date.
:::

Pour le lancer de l'exemple précédent, on peut calculer les positions toutes les 0,2 s avec les équations horaires :

| t (s) | 0 | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 | 1,2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x (m) | 0 | 1,6 | 3,2 | 4,8 | 6,4 | 8,0 | 9,6 |
| z (m) | 0 | 1,00 | 1,62 | 1,84 | 1,66 | 1,10 | 0,14 |

::: figure Positions du projectile toutes les 0,2 s (la date en secondes est écrite au-dessus de chaque point) : elles se placent sur une parabole
<svg viewBox="0 0 340 172"><title>Positions d'un projectile toutes les 0,2 s sur sa trajectoire parabolique, de t = 0 à t = 1,2 s</title><line x1="20" y1="150" x2="330" y2="150" stroke="#94a3b8" stroke-width="1.2"/><polyline points="40,150 44.6,146.6 49.1,143.4 53.7,140.2 58.3,137.2 62.9,134.3 67.4,131.5 72,128.8 76.6,126.2 81.1,123.8 85.7,121.4 90.3,119.2 94.9,117.1 99.4,115.1 104,113.2 108.6,111.4 113.1,109.8 117.7,108.2 122.3,106.8 126.9,105.5 131.4,104.3 136,103.2 140.6,102.2 145.1,101.4 149.7,100.6 154.3,100 158.9,99.5 163.4,99.1 168,98.8 172.6,98.6 177.1,98.6 181.7,98.6 186.3,98.8 190.9,99.1 195.4,99.5 200,100 204.6,100.6 209.1,101.4 213.7,102.2 218.3,103.2 222.9,104.3 227.4,105.5 232,106.8 236.6,108.2 241.1,109.8 245.7,111.4 250.3,113.2 254.9,115.1 259.4,117.1 264,119.2 268.6,121.4 273.1,123.8 277.7,126.2 282.3,128.8 286.9,131.5 291.4,134.3 296,137.2 300.6,140.2 305.1,143.4 309.7,146.6 314.3,150" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="40" cy="150" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="40" y="141" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t = 0</text><circle cx="84.8" cy="121.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="84.8" y="112.9" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2</text><circle cx="129.6" cy="104.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="129.6" y="95.8" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><circle cx="174.4" cy="98.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="174.4" y="89.6" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><circle cx="219.2" cy="103.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="219.2" y="94.4" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8</text><circle cx="264" cy="119.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="264" y="110.2" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><circle cx="308.8" cy="146" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="308.8" y="137" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,2</text></svg>
:::

Sur la figure, chaque point correspond à une colonne du tableau : on lit sa date au-dessus du point, et la courbe qui les relie est la trajectoire.

::: exemple Éliminer le temps

Mêmes données : x = 8,0 t et z = −4,9 t² + 6,0 t.

1. On isole t dans l'équation de x, la plus simple : t = x / 8,0.
2. On remplace t dans z : z = −4,9 (x / 8,0)² + 6,0 (x / 8,0), car il faut que z ne dépende plus que de x.
3. On calcule : 4,9 / 64 = 0,0766 et 6,0 / 8,0 = 0,75, donc z = −0,0766 x² + 0,75 x.
4. Vérification avec le tableau : pour x = 3,2 m, z = −0,0766 × 10,24 + 0,75 × 3,2 = −0,78 + 2,40 = 1,62 m, la valeur du tableau.

:::

::: piege
**Erreur : prendre l'équation de la trajectoire pour une équation horaire.** L'erreur tente parce que z = −0,0766 x² + 0,75 x ressemble à une formule qu'on peut évaluer avec « le temps ». Mais x y est une abscisse en mètres, pas une date : x = 3,2 m ne veut pas dire t = 3,2 s. Pour la date, il faut revenir à x = 8,0 t : t = 3,2 / 8,0 = 0,40 s.
:::

::: propriete
**Trajectoire d'un projectile** — Dans le plan vertical qui contient v⃗₀, la trajectoire est un arc de parabole :

$$ z = −(g / (2 v₀² cos² α)) x² + (tan α) x $$

Elle ne dépend pas de la masse. Cas limites : pour α = 0°, z = −g x² / (2 v₀²), arc de parabole qui part horizontalement de O ; pour α = 90°, cos α = 0 et la formule n'a plus de sens, car le mouvement est une droite verticale.
:::

::: verifie À toi : un lancer à 53°
v₀ = 10 m/s, cos α = 0,60, sin α = 0,80, g = 9,8 m/s². Donne l'équation z(x) en calculant ses deux coefficients.

---

Coefficient de x² : −g / (2 v₀² cos² α) = −9,8 / (2 × 100 × 0,36) = −9,8 / 72 = −0,136. Coefficient de x : tan α = 0,80 / 0,60 = 1,33. D'où z = −0,136 x² + 1,33 x : parabole tournée vers le bas, comme toujours pour un projectile.
:::

::: retenir
En éliminant t : z = −(g / (2 v₀² cos² α)) x² + (tan α) x, un arc de parabole indépendant de la masse.
:::

## ⛰️ Le sommet et la flèche

Un ballon de handball lancé en cloche, un lob au football : plus on lance vers le haut, plus le ballon monte avant de redescendre.
Jusqu'à quelle hauteur monte-t-il, et à quelle date atteint-il le point le plus haut ?

::: definition
**Sommet S et flèche** — Le sommet S est le point le plus haut de la trajectoire. La **flèche** est la hauteur maximale atteinte par rapport au sol : c'est z_S quand O est au niveau du sol. En S, le vecteur vitesse est horizontal : v_z = 0.
:::

::: figure Au sommet S, le vecteur vitesse v est horizontal et le vecteur g vertical vers le bas ; z_S est la hauteur de S et x_S son abscisse
<svg viewBox="0 0 340 176"><title>Sommet S de la trajectoire : le vecteur vitesse v est horizontal, le vecteur g reste vertical vers le bas ; z_S est la hauteur de S et x_S son abscisse</title><line x1="20" y1="150" x2="330" y2="150" stroke="#94a3b8" stroke-width="1.2"/><polyline points="40,150 44.6,146.6 49.1,143.4 53.7,140.2 58.3,137.2 62.9,134.3 67.4,131.5 72,128.8 76.6,126.2 81.1,123.8 85.7,121.4 90.3,119.2 94.9,117.1 99.4,115.1 104,113.2 108.6,111.4 113.1,109.8 117.7,108.2 122.3,106.8 126.9,105.5 131.4,104.3 136,103.2 140.6,102.2 145.1,101.4 149.7,100.6 154.3,100 158.9,99.5 163.4,99.1 168,98.8 172.6,98.6 177.1,98.6 181.7,98.6 186.3,98.8 190.9,99.1 195.4,99.5 200,100 204.6,100.6 209.1,101.4 213.7,102.2 218.3,103.2 222.9,104.3 227.4,105.5 232,106.8 236.6,108.2 241.1,109.8 245.7,111.4 250.3,113.2 254.9,115.1 259.4,117.1 264,119.2 268.6,121.4 273.1,123.8 277.7,126.2 282.3,128.8 286.9,131.5 291.4,134.3 296,137.2 300.6,140.2 305.1,143.4 309.7,146.6 314.3,150" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="177.1" y1="98.6" x2="177.1" y2="150" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="177.1" y1="98.6" x2="40" y2="98.6" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="173.1" y1="98.6" x2="221.1" y2="98.6" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="229.1,98.6 221.1,102 221.1,95.2" fill="#1d4ed8"/><text x="227.1" y="90.6" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="177.1" y1="101.6" x2="177.1" y2="132.6" stroke="#c2410c" stroke-width="2.6"/><polygon points="177.1,140.6 173.7,132.6 180.5,132.6" fill="#c2410c"/><text x="187.1" y="134.6" text-anchor="start" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text><circle cx="40" cy="150" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="177.1" cy="98.6" r="4.6" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="173.1" y="86.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="34" y="102.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z_S</text><text x="177.1" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_S</text><text x="40" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur la figure, au sommet S la flèche bleue v est horizontale, alors que la flèche orange g reste verticale : seule la composante v_z est nulle en S, l'accélération ne l'est pas.

::: exemple Hauteur et date du sommet

Même lancer : v_x = 8,0 m/s, v_z = −9,8 t + 6,0, z = −4,9 t² + 6,0 t.

1. À t_S, v_z = 0 : −9,8 t_S + 6,0 = 0, donc t_S = 6,0 / 9,8 = 0,61 s (0,612 s avant arrondi).
2. On reporte dans z, avec t_S = 0,612 s : z_S = −4,9 × 0,612² + 6,0 × 0,612 = −1,84 + 3,67 = 1,8 m.
3. Contrôle par la formule générale z_S = v₀² sin² α / (2 g) = 100 × 0,36 / 19,6 = 1,8 m.
4. Au sommet, v_x = 8,0 m/s et v_z = 0 : la vitesse vaut 8,0 m/s, jamais zéro, et c'est sa valeur minimale sur le trajet.

:::

::: piege
**Erreur : croire que la vitesse et l'accélération s'annulent au sommet.** L'erreur tente parce que la balle « s'arrête de monter » en S. Mais seule la composante verticale v_z s'annule ; v_x = 8,0 m/s subsiste. Et l'accélération reste g, vers le bas : c'est justement parce qu'elle est non nulle que la balle redescend ensuite.
:::

::: propriete
**Sommet et flèche** — t_S = v₀ sin α / g et z_S = v₀² sin² α / (2 g). Au sommet, v⃗ est horizontal, de valeur v₀ cos α, minimale, et a⃗ = g⃗.

Cas limite : pour α = 90°, z_S = v₀² / (2 g) est la flèche maximale, et v_x = 0 : la vitesse est alors nulle au sommet.
:::

::: verifie À toi : un lancer à 30°
Une balle est lancée du sol à v₀ = 14 m/s avec α = 30° (sin α = 0,50, cos α = 0,87). Quelle est sa flèche, et quelle est la valeur de sa vitesse au sommet ?

---

Flèche : z_S = v₀² sin² α / (2 g) = 196 × 0,25 / 19,6 = 2,5 m. Au sommet, il reste la composante horizontale : v = v₀ cos α = 14 × 0,87 = 12 m/s, et non 0 (v_z seule s'annule).
:::

::: retenir
Au sommet, v_z = 0 mais v_x ≠ 0 ; z_S = v₀² sin² α / (2 g) et l'accélération vaut toujours g.
:::

## 🥏 La portée et la durée du vol

Un joueur de football dégage le ballon depuis la pelouse : où retombe-t-il, et combien de temps reste-t-il en l'air ?
Peut-on prévoir ce point d'impact avec seulement v₀ et α ?

::: definition
**Portée** — La portée est l'abscisse x_P du point d'impact P quand l'impact se fait au niveau du lancement (z = 0). La **durée du vol** t_P est la date de cet impact.
:::

::: figure De O à P : le sommet S est à l'abscisse x_S et la portée x_P est la distance OP
<svg viewBox="0 0 340 184"><title>Trajectoire de O au point d'impact P sur le sol, avec son sommet S : x_S est l'abscisse de S et x_P la portée, distance de O à P</title><line x1="15" y1="130" x2="325" y2="130" stroke="#94a3b8" stroke-width="1.2"/><polyline points="30,130 34.7,126.5 39.5,123.1 44.2,119.9 48.9,116.7 53.7,113.7 58.4,110.8 63.1,108 67.9,105.4 72.6,102.8 77.3,100.4 82.1,98.1 86.8,95.9 91.6,93.8 96.3,91.9 101,90.1 105.8,88.3 110.5,86.7 115.2,85.3 120,83.9 124.7,82.7 129.4,81.5 134.2,80.5 138.9,79.6 143.6,78.9 148.4,78.2 153.1,77.7 157.8,77.3 162.6,77 167.3,76.8 172,76.7 176.8,76.8 181.5,77 186.2,77.3 191,77.7 195.7,78.2 200.4,78.9 205.2,79.6 209.9,80.5 214.7,81.5 219.4,82.7 224.1,83.9 228.9,85.3 233.6,86.7 238.3,88.3 243.1,90.1 247.8,91.9 252.5,93.8 257.3,95.9 262,98.1 266.7,100.4 271.5,102.8 276.2,105.4 280.9,108 285.7,110.8 290.4,113.7 295.1,116.7 299.9,119.9 304.6,123.1 309.3,126.5 314.1,130" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="172" y1="76.7" x2="172" y2="130" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="30" cy="130" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="172" cy="76.7" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="314.1" cy="130" r="4.6" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="30" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="314.1" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="172" y="67.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="172" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_S</text><line x1="30" y1="158" x2="314.1" y2="158" stroke="#0f172a" stroke-width="1.2"/><line x1="30" y1="154" x2="30" y2="162" stroke="#0f172a" stroke-width="1.2"/><line x1="314.1" y1="154" x2="314.1" y2="162" stroke="#0f172a" stroke-width="1.2"/><text x="172" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_P</text></svg>
:::

Sur la figure, x_P est la distance de O à P ; le sommet S est à la verticale du milieu de OP, ce qui annonce t_P = 2 t_S.

::: exemple Où retombe la balle ?

Même lancer : x = 8,0 t et z = −4,9 t² + 6,0 t.

1. À l'impact, z = 0 : t (−4,9 t + 6,0) = 0. La solution t = 0 est le lancement ; l'autre est t_P = 6,0 / 4,9 = 1,22 s.
2. On reporte dans x : x_P = 8,0 × 1,22 = 9,8 m.
3. Contrôle par la formule x_P = v₀² sin 2α / g = 100 × 0,96 / 9,8 = 9,8 m (sin 2α = 2 × 0,60 × 0,80 = 0,96).
4. Vérification de la symétrie : t_P = 1,22 s est le double de t_S = 0,61 s, et à l'impact v_x = 8,0 m/s et v_z = −9,8 × 1,22 + 6,0 = −6,0 m/s : la vitesse vaut √(8,0² + 6,0²) = 10 m/s, comme au départ.

:::

::: piege
**Erreur : croire que la portée est maximale pour un tir vertical, ou qu'elle augmente toujours avec α.** L'erreur tente parce que « plus on lance haut, plus on va loin ». Mais pour α = 90° le projectile retombe au point de départ : x_P = v₀² sin 180° / g = 0. La flèche augmente avec α, pas la portée.
:::

::: figure Deux tirs de même v₀, l'un à 37° (courbe verte), l'autre à 53° (courbe bleue) : ils retombent au même point P
<svg viewBox="0 0 340 182"><title>Deux tirs de même vitesse initiale, l'un à 37° (vert), l'autre à 53° (bleu) : ils retombent au même point P, à la distance x_P de O</title><line x1="15" y1="132" x2="325" y2="132" stroke="#94a3b8" stroke-width="1.2"/><polyline points="30,132 34.7,128.5 39.5,125.1 44.2,121.9 48.9,118.7 53.7,115.7 58.4,112.8 63.1,110 67.9,107.4 72.6,104.8 77.3,102.4 82.1,100.1 86.8,97.9 91.6,95.8 96.3,93.9 101,92.1 105.8,90.3 110.5,88.7 115.2,87.3 120,85.9 124.7,84.7 129.4,83.5 134.2,82.5 138.9,81.6 143.6,80.9 148.4,80.2 153.1,79.7 157.8,79.3 162.6,79 167.3,78.8 172,78.7 176.8,78.8 181.5,79 186.2,79.3 191,79.7 195.7,80.2 200.4,80.9 205.2,81.6 209.9,82.5 214.7,83.5 219.4,84.7 224.1,85.9 228.9,87.3 233.6,88.7 238.3,90.3 243.1,92.1 247.8,93.9 252.5,95.8 257.3,97.9 262,100.1 266.7,102.4 271.5,104.8 276.2,107.4 280.9,110 285.7,112.8 290.4,115.7 295.1,118.7 299.9,121.9 304.6,125.1 309.3,128.5 314.1,132" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="30,132 34.7,125.8 39.5,119.8 44.2,114 48.9,108.4 53.7,103.1 58.4,97.9 63.1,93 67.9,88.2 72.6,83.7 77.3,79.4 82.1,75.3 86.8,71.4 91.6,67.7 96.3,64.2 101,61 105.8,57.9 110.5,55.1 115.2,52.5 120,50 124.7,47.8 129.4,45.8 134.2,44 138.9,42.5 143.6,41.1 148.4,39.9 153.1,39 157.8,38.3 162.6,37.7 167.3,37.4 172,37.3 176.8,37.4 181.5,37.7 186.2,38.3 191,39 195.7,39.9 200.4,41.1 205.2,42.5 209.9,44 214.7,45.8 219.4,47.8 224.1,50 228.9,52.5 233.6,55.1 238.3,57.9 243.1,61 247.8,64.2 252.5,67.7 257.3,71.4 262,75.3 266.7,79.4 271.5,83.7 276.2,88.2 280.9,93 285.7,97.9 290.4,103.1 295.1,108.4 299.9,114 304.6,119.8 309.3,125.8 314.1,132" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="30" cy="132" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="314.1" cy="132" r="4.6" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="30" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="314.1" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="30" y1="158" x2="314.1" y2="158" stroke="#0f172a" stroke-width="1.2"/><text x="172" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_P</text><text x="172" y="70.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">37°</text><text x="172" y="29.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">53°</text></svg>
:::

Sur la figure, les deux courbes partent de O et arrivent en P : la portée ne distingue pas 37° de 53°, alors que la flèche, elle, les distingue.

::: propriete
**Portée et durée du vol** — x_P = v₀² sin 2α / g et t_P = 2 v₀ sin α / g, pour une retombée au niveau du lancement.

La portée est maximale pour α = 45° (ici v₀² / g = 10,2 m). Deux angles complémentaires, α et 90° − α, donnent la même portée : sur la figure ci-dessus, 37° et 53° retombent en P, le tir à 53° montant plus haut.

Cas limites : α = 0° ou 90° donnent x_P = 0.
:::

::: verifie À toi : le tir à 30° avec v₀ = 14 m/s
Quelle est la portée d'un tir du sol à v₀ = 14 m/s sous α = 30° (g = 9,8 m/s²) ? Quel autre angle donne la même portée ?

---

x_P = v₀² sin 2α / g = 196 × sin 60° / 9,8 = 20 × 0,866 ≈ 17 m. La même portée s'obtient avec l'angle complémentaire : 90° − 30° = 60°, car sin 120° = sin 60°.
:::

::: retenir
x_P = v₀² sin 2α / g et t_P = 2 v₀ sin α / g ; portée maximale à 45°, et même portée pour α et 90° − α.
:::

## 🏀 Le tir horizontal et le lancer depuis une hauteur

Une bille roule au bord d'une table et la quitte horizontalement ; au même instant, une autre bille est simplement lâchée du même bord. Laquelle touche le sol la première ?
Et que change-t-il quand le lancer ne part pas du sol mais d'une hauteur h ?

::: definition
**Lancer depuis la hauteur h** — Quand O est au sol et que le projectile part du point (0 ; h), la condition initiale devient z(0) = h. Un **tir horizontal** est le cas α = 0° : v_x(0) = v₀ et v_z(0) = 0.
:::

::: figure Positions toutes les 0,2 s d'une bille A lâchée (points bleus) et d'une bille B lancée horizontalement (points verts) : les lignes pointillées relient les positions de même date
<svg viewBox="0 0 340 176"><title>Une bille A lâchée sans vitesse (bleu) et une bille B lancée horizontalement (vert) depuis le même point, positions toutes les 0,2 s : à chaque date, elles sont à la même hauteur</title><line x1="20" y1="150" x2="330" y2="150" stroke="#94a3b8" stroke-width="1.2"/><polyline points="46,22.6 48.6,22.6 51.2,22.7 53.8,22.9 56.4,23.2 59,23.5 61.6,23.9 64.2,24.3 66.8,24.9 69.4,25.5 72,26.1 74.6,26.9 77.2,27.7 79.8,28.6 82.4,29.5 85,30.6 87.6,31.7 90.2,32.8 92.8,34.1 95.4,35.4 98,36.8 100.6,38.2 103.2,39.7 105.8,41.3 108.4,43 111,44.7 113.6,46.5 116.2,48.4 118.8,50.3 121.4,52.4 124,54.4 126.6,56.6 129.2,58.8 131.8,61.1 134.4,63.5 137,66 139.6,68.5 142.2,71 144.8,73.7 147.4,76.4 150,79.2 152.6,82.1 155.2,85 157.8,88 160.4,91.1 163,94.3 165.6,97.5 168.2,100.8 170.8,104.1 173.4,107.6 176,111.1 178.6,114.6 181.2,118.3 183.8,122 186.4,125.8 189,129.7 191.6,133.6 194.2,137.6 196.8,141.6 199.4,145.8 202,150" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="46" cy="22.6" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="46" cy="22.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="46" y1="27.7" x2="77.2" y2="27.7" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><circle cx="46" cy="27.7" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="77.2" cy="27.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="46" y1="43" x2="108.4" y2="43" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><circle cx="46" cy="43" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="108.4" cy="43" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="46" y1="68.5" x2="139.6" y2="68.5" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><circle cx="46" cy="68.5" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="139.6" cy="68.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="46" y1="104.1" x2="170.8" y2="104.1" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><circle cx="46" cy="104.1" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="170.8" cy="104.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="46" y1="150" x2="202" y2="150" stroke="#94a3b8" stroke-width="1.0" stroke-dasharray="3 3"/><circle cx="46" cy="150" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="202" cy="150" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="54" y1="12.6" x2="93" y2="12.6" stroke="#0f6e56" stroke-width="2.2"/><polygon points="100,12.6 93,15.6 93,9.6" fill="#0f6e56"/><text x="112" y="16.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><text x="36" y="154" text-anchor="end" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="212" y="166" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, aux mêmes dates, les points A et B sont sur les mêmes lignes pointillées horizontales : la composante verticale du mouvement est la même pour les deux billes.

::: exemple Deux billes au bord d'une table

Valeurs d'illustration : h = 4,9 m, v₀ = 6,0 m/s pour la bille B (horizontale), la bille A est lâchée sans vitesse ; g = 9,8 m/s².

1. Équations de B : x = 6,0 t et z = −4,9 t² + 4,9 (la vitesse verticale initiale est nulle, la hauteur initiale vaut h).
2. Impact : z = 0 donne 4,9 t² = 4,9, soit t = 1,0 s ; alors x = 6,0 × 1,0 = 6,0 m.
3. La bille A a pour équation z = −4,9 t² + 4,9 : même formule, même instant d'arrivée, 1,0 s.
4. Vitesse de B à l'impact : v_x = 6,0 m/s, v_z = −9,8 × 1,0 = −9,8 m/s, donc v = √(6,0² + 9,8²) = 11,5 m/s.

:::

::: piege
**Erreur : croire que la durée de chute dépend de la vitesse horizontale.** L'erreur tente parce que la bille lancée « fait un grand chemin » et semble en l'air plus longtemps. Mais la verticale ne dépend que de g et de h : t = √(2 h / g), égale pour les deux billes, quelle que soit v₀. Une vitesse plus grande allonge seulement la distance x = v₀ t.
:::

> ⚠️ Avec une hauteur initiale non nulle, ne pas oublier z(0) = h : écrire z = −½ g t² + (v₀ sin α) t comme si le lancer partait du sol décale toutes les hauteurs de h. Les formules de portée et de flèche établies pour un départ au sol ne s'appliquent plus à l'identique : on résout z = 0.

::: propriete
**Tir horizontal et hauteur initiale** — Pour un lancer depuis la hauteur h :

$$ z = −(g / (2 v₀² cos² α)) x² + (tan α) x + h $$

Pour un tir horizontal, z = h − g x² / (2 v₀²), et la durée de chute t = √(2 h / g) ne dépend pas de v₀.

Si la hauteur de chute z est comptée vers le bas depuis le point de départ, z = g x² / (2 v₀²) : la courbe z = f(x²) est une droite de pente g / (2 v₀²), ce qui permet de mesurer v₀.

Cas limite : si h = 0, on retrouve la trajectoire d'un lancer depuis le sol.
:::

::: verifie À toi : une bille sur une table
Une bille quitte horizontalement le bord d'une table de hauteur 0,80 m avec v₀ = 2,0 m/s (g = 9,8 m/s²). Quelle est la durée de chute, et à quelle distance horizontale du bord touche-t-elle le sol ?

---

La durée vient de la verticale : t = √(2 h / g) = √(2 × 0,80 / 9,8) = 0,404 s ≈ 0,40 s, indépendante de v₀. La distance vient de la composante horizontale uniforme : x = v₀ t = 2,0 × 0,404 = 0,81 m (0,404 s avant arrondi).
:::

::: retenir
Depuis la hauteur h : z(0) = h ; en tir horizontal, t = √(2 h / g), indépendant de v₀, et x = v₀ t.
:::

## ⬆️ La chute libre verticale

Une pierre lancée droit vers le haut monte, s'arrête un instant, puis retombe sur la main qui l'a lancée.
Comment le même poids, toujours dirigé vers le bas, explique-t-il à la fois la montée et la descente ?

::: definition
**Chute libre verticale** — C'est le cas α = 90° : le mouvement se fait sur l'axe vertical z (vers le haut), avec a⃗ = −g k⃗ où k⃗ est le vecteur unitaire de l'axe z. Vers le haut, la vitesse initiale est v₀ > 0 ; vers le bas, elle est −v₀.
:::

::: figure Lancer vertical vers le haut : montée à gauche, descente à droite ; flèches bleues pour les vitesses (en m/s), flèche orange pour g au sommet S
<svg viewBox="0 0 340 222"><title>Lancer vertical vers le haut : aux mêmes hauteurs, les vecteurs vitesse (bleu, valeurs en m/s) ont même longueur à la montée et à la descente, nuls en S ; le vecteur g est constant</title><line x1="40" y1="150" x2="300" y2="150" stroke="#94a3b8" stroke-width="1.2"/><circle cx="110" cy="150" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="110" y1="146" x2="110" y2="111" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,104 113,111 107,111" fill="#1d4ed8"/><text x="92" y="154" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><circle cx="230" cy="150" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="230" y1="154" x2="230" y2="189" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="230,196 227,189 233,189" fill="#1d4ed8"/><text x="248" y="154" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><circle cx="110" cy="74.9" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="110" y1="70.9" x2="110" y2="50.6" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,43.6 113,50.6 107,50.6" fill="#1d4ed8"/><text x="92" y="78.9" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9,1</text><circle cx="230" cy="74.9" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="230" y1="78.9" x2="230" y2="99.2" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="230,106.2 227,99.2 233,99.2" fill="#1d4ed8"/><text x="248" y="78.9" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9,1</text><circle cx="110" cy="31.7" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="110" y1="27.7" x2="110" y2="22.1" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,15.1 113,22.1 107,22.1" fill="#1d4ed8"/><text x="92" y="35.7" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,2</text><circle cx="230" cy="31.7" r="4.4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="230" y1="35.7" x2="230" y2="41.3" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="230,48.3 227,41.3 233,41.3" fill="#1d4ed8"/><text x="248" y="35.7" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,2</text><circle cx="110" cy="20" r="4.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="230" cy="20" r="4.8" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="110" y1="20" x2="230" y2="20" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="170" y1="22" x2="170" y2="52" stroke="#c2410c" stroke-width="2.4"/><polygon points="170,60 166.8,52 173.2,52" fill="#c2410c"/><text x="182" y="56" text-anchor="start" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text><text x="170" y="12" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="110" y="212" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">montée</text><text x="230" y="212" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">descente</text></svg>
:::

Sur la figure, à même hauteur, les flèches de vitesse ont même longueur en montée et en descente, mais des sens opposés ; en S la flèche de vitesse a disparu, la flèche g, elle, est là.

::: exemple Une pierre lancée vers le haut

Valeurs d'illustration : v₀ = 14 m/s vers le haut depuis le sol (z = 0) ; g = 9,8 m/s².

1. Accélération : a_z = −9,8 m/s², à toute date. Vitesse : v_z = −9,8 t + 14. Position : z = −4,9 t² + 14 t.
2. Le sommet est atteint quand v_z = 0 : t_S = 14 / 9,8 = 1,43 s, et z_S = −4,9 × 1,43² + 14 × 1,43 = 10 m.
3. Le retour au sol arrive à z = 0 : t (−4,9 t + 14) = 0, donc t = 14 / 4,9 = 2,86 s, double de t_S ; alors v_z = −9,8 × 2,86 + 14 = −14 m/s.
4. Phases : à la montée, v⃗ et a⃗ sont de sens opposés, le mouvement est uniformément retardé ; à la descente, ils sont de même sens, le mouvement est uniformément accéléré.

:::

::: piege
**Erreur : croire que l'accélération est nulle quand la pierre s'arrête en haut.** L'erreur tente parce que la vitesse y est nulle. Mais v_z = 0 n'est qu'un instant de passage : l'accélération vaut encore a_z = −g, comme à tout autre instant, et c'est elle qui change le signe de la vitesse. Sans elle, la pierre resterait suspendue en S.
:::

::: propriete
**Équations de la chute libre verticale** — Vers le haut : v_z = −g t + v₀, z = −½ g t² + v₀ t, t_S = v₀ / g et z_S = v₀² / (2 g). Vers le bas : v_z = −g t − v₀ et z = −½ g t² − v₀ t, mouvement rectiligne uniformément accéléré.

Cas limite : pour v₀ = 0 (chute sans vitesse initiale), z = −½ g t².
:::

::: verifie À toi : une pierre lancée vers le bas
Du haut d'un pont (O), une pierre est lancée vers le bas à v₀ = 4,0 m/s (g = 9,8 m/s²). Quelle distance a-t-elle parcourue, et quelle est sa vitesse, 1,5 s après le lancer ?

---

Vers le bas : z = −½ g t² − v₀ t = −4,9 × 2,25 − 4,0 × 1,5 = −11,0 − 6,0 = −17,0 m, soit 17 m parcourus ; v_z = −g t − v₀ = −9,8 × 1,5 − 4,0 = −18,7 m/s, soit 18,7 m/s vers le bas. Le signe moins vient de l'axe z orienté vers le haut.
:::

::: retenir
Chute libre verticale : a_z = −g à toute date, y compris au sommet ; vers le haut, t_S = v₀ / g et z_S = v₀² / (2 g).
:::

## 📈 Lire les graphes v_x(t) et v_z(t)

Un entraîneur n'a pour tout document que deux graphes enregistrés pendant un lancer : v_x en fonction du temps, v_z en fonction du temps.
Que peut-il en tirer, sans rien d'autre : la vitesse initiale, l'angle, l'instant du sommet ?

::: methode
**Exploiter les graphes de vitesse** — (1) Lire v_x : une droite horizontale, valeur v₀ cos α. (2) Lire v_z à t = 0 : v₀ sin α. (3) Calculer v₀ = √(v_x² + v_z(0)²) et tan α = v_z(0) / v_x. (4) L'instant où v_z coupe l'axe des temps est t_S. (5) La pente de v_z vaut −g.
:::

::: figure Graphes de v_x (vert) et de v_z (bleu) en fonction du temps ; le point bleu marque la date où v_z s'annule
<svg viewBox="0 0 340 244"><title>Graphes des composantes de la vitesse en fonction du temps : v_x constante égale à 10 m/s, v_z qui décroît de 9,8 m/s à −9,8 m/s en s'annulant à t = 1,0 s</title><line x1="110" y1="20" x2="110" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="160" y1="20" x2="160" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="210" y1="20" x2="210" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="260" y1="20" x2="260" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="220" x2="270" y2="220" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="170" x2="270" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="70" x2="270" y2="70" stroke="#e2e8f0" stroke-width="1"/><line x1="60" y1="20" x2="270" y2="20" stroke="#e2e8f0" stroke-width="1"/><line x1="54" y1="120" x2="277" y2="120" stroke="#0f172a" stroke-width="1.6"/><polygon points="285,120 277,123.2 277,116.8" fill="#0f172a"/><line x1="60" y1="232" x2="60" y2="14" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,6 63.2,14 56.8,14" fill="#0f172a"/><line x1="110" y1="117" x2="110" y2="123" stroke="#0f172a" stroke-width="1.4"/><text x="110" y="136" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text><line x1="160" y1="117" x2="160" y2="123" stroke="#0f172a" stroke-width="1.4"/><text x="160" y="136" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="210" y1="117" x2="210" y2="123" stroke="#0f172a" stroke-width="1.4"/><text x="210" y="136" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text><line x1="260" y1="117" x2="260" y2="123" stroke="#0f172a" stroke-width="1.4"/><text x="260" y="136" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0</text><line x1="57" y1="220" x2="63" y2="220" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="224" text-anchor="end" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−10</text><line x1="57" y1="170" x2="63" y2="170" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="174" text-anchor="end" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−5</text><line x1="57" y1="70" x2="63" y2="70" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="74" text-anchor="end" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="57" y1="20" x2="63" y2="20" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="24" text-anchor="end" font-size="10.5" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="289" y="136" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="66" y="14" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><line x1="60" y1="20" x2="260" y2="20" stroke="#0f6e56" stroke-width="2.6"/><line x1="60" y1="22" x2="260" y2="218" stroke="#1d4ed8" stroke-width="2.6"/><circle cx="160" cy="120" r="4.4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="264" y="24" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v_x</text><text x="264" y="222" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v_z</text></svg>
:::

Sur la figure, la droite verte est v_x et la droite bleue est v_z ; le point sur l'axe des temps marque t_S, l'instant où v_z s'annule.

::: exemple Reconstruire un lancer à partir de ses graphes

Valeurs d'illustration : sur les graphes, v_x = 10 m/s constante, v_z(0) = 9,8 m/s et v_z s'annule à t = 1,0 s ; g = 9,8 m/s², le sol est horizontal.

1. Composantes initiales : v₀ cos α = 10 m/s (v_x est constante) et v₀ sin α = 9,8 m/s (valeur de v_z à t = 0).
2. Valeur de v₀ : √(10² + 9,8²) = √196,04 = 14,0 m/s, hypoténuse du triangle des composantes.
3. Angle : tan α = 9,8 / 10 = 0,98, donc α = 44°.
4. Sommet : t_S = 1,0 s, instant où v_z = 0. Contrôle par la pente : (0 − 9,8) / 1,0 = −9,8 m/s², soit −g.
5. Flèche et portée : z_S = v₀² sin² α / (2 g) = 9,8² / 19,6 = 4,9 m ; x_S = 10 × 1,0 = 10 m, donc, pour une retombée au niveau du lancement, x_P = 2 x_S = 20 m et t_P = 2,0 s.

:::

::: piege
**Erreur : additionner les composantes pour avoir la vitesse initiale.** L'erreur tente parce qu'on a deux nombres à « combiner » : 10 + 9,8 = 19,8 m/s. Mais les composantes sont les côtés d'un triangle rectangle et v₀ en est l'hypoténuse : √(10² + 9,8²) = 14 m/s, bien plus petit que la somme.
:::

::: propriete
**Ce que disent les graphes** — Pour un projectile : v_x est une droite horizontale (a_x = 0) ; v_z est une droite de pente −g, positive avant t_S et négative après.

Cas limite : un tir horizontal a v_z(0) = 0, donc une droite v_z qui part de l'origine et descend.
:::

::: verifie À toi : d'autres graphes
Sur d'autres graphes, v_x = 6,0 m/s constante et v_z(0) = 8,0 m/s. Que valent v₀ et α ?

---

Les composantes sont les côtés d'un triangle rectangle : v₀ = √(6,0² + 8,0²) = 10 m/s (et non 6,0 + 8,0 = 14 m/s), et tan α = 8,0 / 6,0 = 1,33, donc α = 53°.
:::

::: retenir
Graphes d'un projectile : v_x constante, v_z de pente −g ; v₀ = √(v_x² + v_z(0)²), tan α = v_z(0) / v_x, et v_z = 0 en t_S.
:::

> 🏆 Tu sais maintenant prédire le vol d'un projectile à partir de son seul poids : accélération g, équations horaires, parabole, flèche et portée. Prochaine étape : un champ qui accélère ou dévie les particules chargées.
